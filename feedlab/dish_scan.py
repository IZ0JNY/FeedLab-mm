# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Ivan De Cesaris, IZ0JNY
"""Scan of a real dish: best-fit paraboloid, surface error and Ruze loss.

Input
    The points measured on the reflecting surface by a 3D scanner, a laser or a measuring arm:
    STL (binary or ASCII: its vertices), PLY (ASCII or binary), OBJ (the «v» lines), or a text file of
    points XYZ / CSV / TXT / ASC / PTS (three numbers per line: comma, semicolon, space or tab; with a
    semicolon the decimal comma is accepted). The unit is chosen by the user (mm by default, guessed from the size).

Best-fit paraboloid (any orientation: prime focus or offset)
    z' = (x'² + y'²) / (4 f) in a frame whose z' axis is the paraboloid axis, with the vertex at the origin:
    6 unknowns (two angles of the axis, the vertex, f). For every trial axis the vertex and f come from a linear
    least-squares fit of z' = A (x'² + y'²) + B x' + C y' + D; the best trial axes are then refined on the normal
    distance from the surface (scipy least_squares, robust loss), the points beyond 4 robust sigmas dropped
    (stray points, hardware, the rim of a plastic cover) and the fit repeated.

Surface error and Ruze
    For every point: the axial error δz, the normal error δn = δz cos(ψ/2) and the half-path-length error
    δhpl = δn cos(ψ/2) (ψ: angle of the point seen from the focus). The path error of the ray is 2 δhpl, so
    the Ruze loss uses the RMS of δhpl: η = exp(−(4π·rms/λ)²) (Ruze 1966). The RMS is taken over the aperture
    area (each point weighted by the projected area it represents, so a scan denser in one zone does not
    count that zone twice).

Aperture and feed position
    The projected rim is a circle on the plane normal to the axis: centre at distance H from the axis, diameter
    D. H ≈ 0: prime focus, f/D = f/D. Otherwise offset: lower rim at h = H − D/2 from the axis and the f/D
    equivalent seen by the feed (reflector.offset_geometry). The focus is given in the scanner coordinates and
    as distances from the vertex and the rim, which can be measured on the real dish.
"""
from __future__ import annotations

import io
import math
import re
import struct
from dataclasses import dataclass, field, replace

import numpy as np

import feedlab  # noqa: F401  (puts FeedLab-core on the path)
from feedlab_core import i18n, reflector

MIN_BAND_GHZ = 0.0                  # every band, 10 and 24 GHz too (Ivan, 2026-12-06 08:24)
FORMATS = ("stl", "ply", "obj", "xyz", "csv", "txt", "asc", "pts")
UNITS = {"mm": 1.0, "cm": 10.0, "m": 1000.0, "inch": 25.4}
MAX_FIT_POINTS = 60_000             # points used by the non-linear fit (all of them are used for the error)
MAX_VIEW_POINTS = 25_000            # points drawn in the 3D view


class ScanError(ValueError):
    """A file that is not a scan we can read (the message is an interface text)."""


# ------------------------------------------------------------------------------------------------ readers
def _stl(data: bytes) -> np.ndarray:
    if len(data) >= 84:
        n = struct.unpack("<I", data[80:84])[0]
        if 84 + 50 * n == len(data) and n > 0:
            rec = np.frombuffer(data, dtype=np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")]),
                                count=n, offset=84)
            return rec["v"].reshape(-1, 3).astype(float)
    txt = data.decode("latin-1")
    v = re.findall(r"vertex\s+(\S+)\s+(\S+)\s+(\S+)", txt)
    return np.array(v, dtype=float) if v else np.empty((0, 3))


_PLY_TYPES = {"char": "i1", "int8": "i1", "uchar": "u1", "uint8": "u1", "short": "i2", "int16": "i2",
              "ushort": "u2", "uint16": "u2", "int": "i4", "int32": "i4", "uint": "u4", "uint32": "u4",
              "float": "f4", "float32": "f4", "double": "f8", "float64": "f8"}


def _ply(data: bytes) -> np.ndarray:
    end = data.find(b"end_header")
    if end < 0:
        raise ScanError("file PLY senza intestazione")
    head = data[:end].decode("latin-1").splitlines()
    body = data[data.index(b"\n", end) + 1:]
    fmt, elements = "ascii", []
    for line in head:
        w = line.split()
        if not w:
            continue
        if w[0] == "format":
            fmt = w[1]
        elif w[0] == "element":
            elements.append([w[1], int(w[2]), []])
        elif w[0] == "property" and elements:
            elements[-1][2].append(w[1:])
    names = [e[0] for e in elements]
    if "vertex" not in names:
        raise ScanError("file PLY senza vertici")
    if names.index("vertex") != 0 and fmt != "ascii":
        before = elements[:names.index("vertex")]
        if any(p[0] == "list" for e in before for p in e[2]):
            raise ScanError("file PLY con i vertici dopo altri elementi: salvalo con i vertici per primi")
    if fmt == "ascii":
        lines = body.decode("latin-1").split("\n")
        i = sum(e[1] for e in elements[:names.index("vertex")])
        _, n, props = elements[names.index("vertex")]
        cols = [p[-1] for p in props]
        ix = [cols.index(c) for c in ("x", "y", "z")]
        arr = np.array([lines[i + k].split() for k in range(n)], dtype=object)
        return arr[:, ix].astype(float)
    endian = "<" if "little" in fmt else ">"
    off = 0
    for name, n, props in elements:
        if any(p[0] == "list" for p in props):
            if name == "vertex":
                raise ScanError("file PLY con liste nei vertici")
            break
        dt = np.dtype([(p[-1], endian + _PLY_TYPES[p[0]]) for p in props])
        if name == "vertex":
            v = np.frombuffer(body, dtype=dt, count=n, offset=off)
            return np.column_stack([v["x"], v["y"], v["z"]]).astype(float)
        off += dt.itemsize * n
    raise ScanError("file PLY senza vertici")


def _obj(data: bytes) -> np.ndarray:
    v = re.findall(rb"^v\s+(\S+)\s+(\S+)\s+(\S+)", data, re.M)
    return np.array(v, dtype=float) if v else np.empty((0, 3))


_NUM = re.compile(r"^[+-]?(\d+\.?\d*|\.\d+)([eE][+-]?\d+)?$")


def _text(data: bytes) -> np.ndarray:
    out = []
    for line in data.decode("utf-8", "replace").splitlines():
        s = line.strip()
        if not s or s[0] in "#/%;!":
            continue
        if ";" in s:
            s = s.replace(",", ".")
            parts = s.split(";")
        else:
            parts = re.split(r"[,\s\t]+", s)
        nums = [p.strip() for p in parts if p.strip()]
        if len(nums) < 3 or not all(_NUM.match(p) for p in nums[:3]):
            continue                    # header, point count (PTS), comments
        out.append((float(nums[0]), float(nums[1]), float(nums[2])))
    return np.array(out, dtype=float) if out else np.empty((0, 3))


def read_points(data: bytes, name: str) -> np.ndarray:
    """Points (N, 3) of a scan file, in the file's own unit. Duplicate vertices (STL, meshes) removed."""
    ext = name.rsplit(".", 1)[-1].lower() if "." in name else ""
    if ext == "stl":
        pts = _stl(data)
    elif ext == "ply":
        pts = _ply(data)
    elif ext == "obj":
        pts = _obj(data)
    elif ext in FORMATS:
        pts = _text(data)
    else:
        raise ScanError("formato non riconosciuto: usa STL, PLY, OBJ, XYZ, CSV, TXT, ASC o PTS")
    pts = pts[np.all(np.isfinite(pts), axis=1)]
    if len(pts):
        pts = np.unique(np.round(pts, 6), axis=0)
    if len(pts) < 50:
        raise ScanError("troppo pochi punti nello scan (ne servono almeno 50)")
    return pts


def guess_unit(pts: np.ndarray) -> str:
    """Unit of the file from the size of the dish (at mm-waves 0.15…3 m): under 5 → metres, under 150 →
    centimetres, otherwise mm. Inches are never guessed: the user chooses them."""
    ext = float(np.max(np.ptp(pts, axis=0)))
    if ext < 5:
        return "m"
    if ext < 150:
        return "cm"
    return "mm"


# ------------------------------------------------------------------------------------------------ fit
def _frame(axis: np.ndarray) -> np.ndarray:
    """Rows u, v, w: orthonormal frame with w along the axis."""
    w = axis / np.linalg.norm(axis)
    t = np.array([1.0, 0, 0]) if abs(w[0]) < 0.9 else np.array([0, 1.0, 0])
    u = np.cross(t, w); u /= np.linalg.norm(u)
    return np.array([u, np.cross(w, u), w])


def _tilt(axis0: np.ndarray, a: float, b: float) -> np.ndarray:
    """axis0 tilted by the small angles a (towards u) and b (towards v)."""
    ax = np.array([math.tan(a), math.tan(b), 1.0]) @ _frame(axis0)
    return ax / np.linalg.norm(ax)


def _linear(P: np.ndarray, axis: np.ndarray):
    """Vertex and f for a given axis (linear least squares on z' = A r² + B x + C y + D)."""
    F = _frame(axis)
    L = P @ F.T
    x, y, z = L[:, 0], L[:, 1], L[:, 2]
    M = np.column_stack([x * x + y * y, x, y, np.ones_like(x)])
    (A, B, C, D), *_ = np.linalg.lstsq(M, z, rcond=None)
    if A < 0:
        return None
    x0, y0 = -B / (2 * A), -C / (2 * A)
    z0 = D - A * (x0 * x0 + y0 * y0)
    vertex = np.array([x0, y0, z0]) @ F
    rms = float(np.sqrt(np.mean((M @ [A, B, C, D] - z) ** 2)))
    return vertex, 1 / (4 * A), rms


def _normal_res(P, axis, vertex, f):
    F = _frame(axis)
    L = (P - vertex) @ F.T
    r2 = L[:, 0] ** 2 + L[:, 1] ** 2
    dz = L[:, 2] - r2 / (4 * f)
    return dz / np.sqrt(1 + r2 / (4 * f * f))


def _refine(P, axis0, vertex0, f0):
    from scipy.optimize import least_squares
    scale = max(float(np.max(np.ptp(P, axis=0))), 1e-9)

    def unpack(q):
        ax = _tilt(axis0, q[0], q[1])
        return ax, vertex0 + q[2:5] * scale, f0 * math.exp(q[5])

    def fun(q):
        ax, v, f = unpack(q)
        return _normal_res(P, ax, v, f)

    s0 = np.std(fun(np.zeros(6))) or 1e-6
    sol = least_squares(fun, np.zeros(6), loss="soft_l1", f_scale=2 * s0, x_scale="jac", max_nfev=400)
    ax, v, f = unpack(sol.x)
    return ax, v, f, float(np.sqrt(np.mean(sol.fun ** 2)))


def _candidate_axes(P):
    c = P - P.mean(axis=0)
    _, _, Vt = np.linalg.svd(c[:: max(1, len(c) // 20000)], full_matrices=False)
    n = Vt[2]
    out = [n, -n]
    F = _frame(n)
    for t in (10, 20, 30, 40, 50, 60):
        for k in range(8):
            b = 2 * math.pi * k / 8
            d = np.array([math.sin(math.radians(t)) * math.cos(b), math.sin(math.radians(t)) * math.sin(b),
                          math.cos(math.radians(t))])
            out += [d @ F, -(d @ F)]
    return out


@dataclass
class ScanFit:
    n_points: int
    n_used: int
    f_mm: float
    vertex: np.ndarray               # in the scanner frame (mm)
    axis: np.ndarray                 # unit vector, vertex → focus
    focus: np.ndarray                # in the scanner frame (mm)
    D_mm: float                      # projected aperture diameter
    H_mm: float                      # distance of the aperture centre from the axis
    kind: str                        # prime | offset
    fD: float                        # prime f/D or f/D equivalent seen by the feed (offset)
    rms_axial_mm: float
    rms_normal_mm: float
    rms_hpl_mm: float                # half-path-length RMS: the one that goes into Ruze
    peak_mm: float                   # largest |normal error| (points kept)
    local: np.ndarray = field(repr=False)        # (N, 3) points in the paraboloid frame (kept points)
    err_n_mm: np.ndarray = field(repr=False)     # normal error of the kept points (+ = towards the focus)
    err_hpl_mm: np.ndarray = field(repr=False)
    weight: np.ndarray = field(repr=False)       # projected-area weight of each kept point
    ap_centre: tuple = (0.0, 0.0)                # aperture centre in the paraboloid frame (x', y'); offset: on +x'
    offset_dir: tuple = (1.0, 0.0)
    psi_l_deg: float = 0.0
    psi_u_deg: float = 0.0
    feed_tilt_deg: float = 0.0                   # feed axis from the paraboloid axis (offset, 10 dB taper)
    focus_to_rim_low_mm: float = 0.0
    focus_to_rim_high_mm: float = 0.0
    depth_mm: float = 0.0
    smooth_mm: float = 0.0                       # cell of the local average (0 = raw points)

    @property
    def fd_parent(self) -> float:
        return self.f_mm / self.D_mm

    def ruze_db(self, f_ghz: float) -> float:
        lam = 299.792458 / f_ghz
        return 10 * math.log10(reflector.ruze(self.rms_hpl_mm, lam))

    def rms_over_lambda(self, f_ghz: float) -> float:
        return self.rms_hpl_mm / (299.792458 / f_ghz)

    def smoothed(self, cell_mm: float) -> "ScanFit":
        """The same fit with the error averaged over square cells of the aperture (cell_mm wide): it takes away
        the noise of the scanner, which is not a defect of the dish and has no correlation length for Ruze."""
        k = np.floor(self.local[:, :2] / cell_mm).astype(np.int64)
        _, inv = np.unique(k, axis=0, return_inverse=True)
        inv = inv.ravel()
        def avg(a):
            return (np.bincount(inv, self.weight * a) / np.bincount(inv, self.weight))[inv]
        en, eh = avg(self.err_n_mm), avg(self.err_hpl_mm)
        r2 = self.local[:, 0] ** 2 + self.local[:, 1] ** 2
        dz = en * np.sqrt(1 + r2 / (4 * self.f_mm ** 2))
        w = self.weight
        def wrms(a):
            return math.sqrt(float(np.sum(w * a * a) / np.sum(w)))
        return replace(self, err_n_mm=en, err_hpl_mm=eh, rms_axial_mm=wrms(dz), rms_normal_mm=wrms(en),
                       rms_hpl_mm=wrms(eh), peak_mm=float(np.max(np.abs(en))), smooth_mm=cell_mm)

    def zones(self, f_ghz: float, n_rings: int = 3, n_sectors: int = 4) -> list[dict]:
        """RMS and share of the Ruze loss of each zone of the aperture: rings around the aperture centre
        (0 = centre … n_rings−1 = rim) and sectors centred on +x, +y, −x, −y of the 3D view (offset: +x is the
        rim far from the axis, −x the rim near it). Share = the zone's part of Σ w·δhpl²."""
        x = self.local[:, 0] - self.ap_centre[0]
        y = self.local[:, 1] - self.ap_centre[1]
        r = np.hypot(x, y) / (self.D_mm / 2)
        ang = (np.degrees(np.arctan2(y, x)) + 360 + 180 / n_sectors) % 360
        ring = np.minimum((r * n_rings).astype(int), n_rings - 1)
        sec = (ang // (360 / n_sectors)).astype(int) % n_sectors
        w = self.weight
        e2 = w * self.err_hpl_mm ** 2
        tot = float(e2.sum()) or 1.0
        out = []
        for i in range(n_rings):
            for j in range(n_sectors):
                m = (ring == i) & (sec == j)
                if not m.any():
                    continue
                rms = math.sqrt(float(e2[m].sum() / w[m].sum()))
                out.append({"ring": i, "sector": j, "rms_mm": rms, "share": float(e2[m].sum()) / tot,
                            "area": float(w[m].sum() / w.sum()), "mean_mm": float(np.average(self.err_n_mm[m], weights=w[m]))})
        return sorted(out, key=lambda d: -d["share"])


def _area_weights(xy: np.ndarray, cell: float) -> np.ndarray:
    """Projected area represented by each point: points in the same cell of a square grid share its area."""
    k = np.floor(xy / cell).astype(np.int64)
    _, inv, cnt = np.unique(k, axis=0, return_inverse=True, return_counts=True)
    return 1.0 / cnt[inv.ravel()]


def _circle(xy: np.ndarray):
    """Least-squares circle (Kåsa) through the outline of the projected points."""
    from scipy.spatial import ConvexHull
    try:
        h = xy[ConvexHull(xy).vertices]
    except Exception:
        h = xy
    A = np.column_stack([2 * h[:, 0], 2 * h[:, 1], np.ones(len(h))])
    b = (h ** 2).sum(axis=1)
    (cx, cy, c), *_ = np.linalg.lstsq(A, b, rcond=None)
    return cx, cy, math.sqrt(max(c + cx * cx + cy * cy, 0.0))


def fit(points_mm: np.ndarray, trim_sigma: float = 4.0, seed: int = 0) -> ScanFit:
    """Best-fit paraboloid of a scan (points in mm, any orientation)."""
    P = np.asarray(points_mm, dtype=float)
    rng = np.random.default_rng(seed)
    sub = P if len(P) <= MAX_FIT_POINTS else P[rng.choice(len(P), MAX_FIT_POINTS, replace=False)]
    quick = sub if len(sub) <= 4000 else sub[rng.choice(len(sub), 4000, replace=False)]
    trials = []
    for ax in _candidate_axes(quick):
        r = _linear(quick, ax)
        if r is not None and r[1] > 0:
            trials.append((r[2], ax, r[0], r[1]))
    if not trials:
        raise ScanError("nessun paraboloide trovato: lo scan non sembra una parabola")
    trials.sort(key=lambda t: t[0])
    best = None
    for _, ax, v, f in trials[:4]:
        try:
            res = _refine(quick, ax, v, f)
        except Exception:
            continue
        if best is None or res[3] < best[3]:
            best = res
    ax, v, f, _ = best
    keep = np.ones(len(sub), bool)
    for _ in range(3):                                # robust refit on the larger sample, outliers dropped
        ax, v, f, _ = _refine(sub[keep], ax, v, f)
        e = _normal_res(sub, ax, v, f)
        med = np.median(e[keep])
        sig = 1.4826 * np.median(np.abs(e[keep] - med)) or 1e-9
        new = np.abs(e - med) <= trim_sigma * max(sig, 1e-6)
        if (new == keep).all():
            break
        keep = new
    # all the points, outliers dropped with the final threshold
    e_all = _normal_res(P, ax, v, f)
    med = np.median(e_all)
    sig = 1.4826 * np.median(np.abs(e_all - med)) or 1e-9
    ok = np.abs(e_all - med) <= trim_sigma * max(sig, 1e-6)
    F = _frame(ax)
    L = (P[ok] - v) @ F.T
    if np.median(L[:, 2]) < 0:                        # never: f > 0 keeps the dish on the focus side
        raise ScanError("nessun paraboloide trovato: lo scan non sembra una parabola")
    r2 = L[:, 0] ** 2 + L[:, 1] ** 2
    dz = L[:, 2] - r2 / (4 * f)
    c2 = 1 / (1 + r2 / (4 * f * f))                   # cos²(ψ/2)
    en = dz * np.sqrt(c2)
    eh = en * np.sqrt(c2)
    cx, cy, R = _circle(L[:, :2])
    D = 2 * R
    if f > 50 * D or math.sqrt(float(np.mean(e_all[ok] ** 2))) > D / 50:     # flat, or not a surface at all
        raise ScanError("nessun paraboloide trovato: lo scan non sembra una parabola")
    w = _area_weights(L[:, :2], max(D / 150, 1e-6))
    def wrms(a):
        return math.sqrt(float(np.sum(w * a * a) / np.sum(w)))
    H = math.hypot(cx, cy)
    kind = "offset" if H > 0.25 * R else "prime"
    if kind == "offset":                              # x' from the axis towards the aperture centre
        c, s_ = cx / H, cy / H
        L = np.column_stack([L[:, 0] * c + L[:, 1] * s_, -L[:, 0] * s_ + L[:, 1] * c, L[:, 2]])
        cx, cy = H, 0.0
    od = (1.0, 0.0)
    if kind == "offset":
        g = reflector.offset_geometry(f, D, max(H - R, 0.0))
        fD, pl, pu, tilt = g.fD_equiv, g.psi_L, g.psi_U, g.feed_pointing()
        rl, rh = H - R, H + R
    else:
        fD, pl, pu, tilt = f / D, 0.0, 2 * math.degrees(math.atan(R / (2 * f))), 0.0
        rl = rh = R
    dist = lambda r: math.hypot(r, r * r / (4 * f) - f)     # focus → rim point at distance r from the axis
    depth = float(np.max(L[:, 2]) - np.min(L[:, 2]))
    return ScanFit(len(P), int(ok.sum()), float(f), v, ax, v + f * ax, D, H, kind, float(fD),
                   wrms(dz), wrms(en), wrms(eh), float(np.max(np.abs(en))), L, en, eh, w,
                   (cx, cy), od, pl, pu, tilt, dist(rl), dist(rh), depth)


def make_test_scan(D=500.0, f=300.0, h=0.0, n=20_000, rms_um=40.0, bumps=((0.3, 0.2, 0.15, 120.0),),
                   tilt_deg=(25.0, 10.0), shift=(120.0, -40.0, 900.0), seed=1) -> np.ndarray:
    """Synthetic scan for tests and examples: paraboloid of focal length f, aperture D, offset h (0 = prime
    focus), random error of rms_um, bumps (x/D, y/D, radius/D, height µm), rotated and moved like a scanner
    would see it. Returns points in mm."""
    rng = np.random.default_rng(seed)
    H = h + D / 2 if h > 0 else 0.0
    r = D / 2 * np.sqrt(rng.random(n))
    t = rng.random(n) * 2 * math.pi
    x = H + r * np.cos(t)
    y = r * np.sin(t)
    z = (x * x + y * y) / (4 * f)
    err = rng.normal(0, rms_um / 1000, n)
    for bx, by, br, bh in bumps:
        err += bh / 1000 * np.exp(-((x - H - bx * D) ** 2 + (y - by * D) ** 2) / (2 * (br * D) ** 2))
    nrm = np.column_stack([-x / (2 * f), -y / (2 * f), np.ones(n)])
    nrm /= np.linalg.norm(nrm, axis=1)[:, None]
    P = np.column_stack([x, y, z]) + err[:, None] * nrm
    a, b = np.radians(tilt_deg)
    Rx = np.array([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]])
    Rz = np.array([[math.cos(b), -math.sin(b), 0], [math.sin(b), math.cos(b), 0], [0, 0, 1]])
    return P @ (Rz @ Rx).T + np.asarray(shift)


def to_ply(points: np.ndarray) -> bytes:
    """Binary PLY of the points (what many scanners save)."""
    head = ("ply\nformat binary_little_endian 1.0\ncomment mm-FeedLab test scan, mm\n"
            f"element vertex {len(points)}\nproperty float x\nproperty float y\nproperty float z\nend_header\n")
    return head.encode() + np.asarray(points, "<f4").tobytes()


def to_xyz(points: np.ndarray) -> bytes:
    buf = io.StringIO()
    buf.write("# x y z (mm)\n")
    np.savetxt(buf, points, fmt="%.4f")
    return buf.getvalue().encode()


# ------------------------------------------------------------------------------------------------ 3D view
def figure(sf: ScanFit, f_ghz: float, unit: str = "µm", exaggerate: float = 0.0, max_points: int = MAX_VIEW_POINTS):
    """Rotatable 3D view of the scanned surface (paraboloid frame, axis up), coloured with the normal error.
    exaggerate: the error drawn N times larger along the normal (0 = true shape)."""
    import plotly.graph_objects as go
    from scipy.spatial import Delaunay
    L, e = sf.local, sf.err_n_mm
    if len(L) > max_points:
        idx = np.random.default_rng(0).choice(len(L), max_points, replace=False)
        L, e = L[idx], e[idx]
    k = 1000.0 if unit == "µm" else 1.0
    lim = float(np.percentile(np.abs(e), 99)) * k or 1.0
    z = L[:, 2] + exaggerate * e
    tri = Delaunay(L[:, :2]).simplices
    # drop the long triangles that close concave outlines and holes
    p = L[:, :2]
    edge = np.max(np.stack([np.linalg.norm(p[tri[:, i]] - p[tri[:, (i + 1) % 3]], axis=1) for i in range(3)]), axis=0)
    tri = tri[edge < 6 * np.median(edge)]
    fig = go.Figure(go.Mesh3d(x=L[:, 0], y=L[:, 1], z=z, i=tri[:, 0], j=tri[:, 1], k=tri[:, 2],
                              intensity=e * k, colorscale="RdBu_r", cmin=-lim, cmax=lim,
                              colorbar=dict(title=i18n.tr("errore ({u})").format(u=unit)),
                              hovertemplate=i18n.tr("x {x} mm<br>y {y} mm<br>errore {e} {u}").format(
                                  x="%{x:.1f}", y="%{y:.1f}", e="%{intensity:.1f}", u=unit) + "<extra></extra>",
                              lighting=dict(ambient=0.75, diffuse=0.5, specular=0.1), name="scan"))
    fig.add_trace(go.Scatter3d(x=[0], y=[0], z=[sf.f_mm], mode="markers+text", text=[i18n.tr("fuoco")],
                               marker=dict(size=5, color="black", symbol="diamond"), name="fuoco"))
    fig.add_trace(go.Scatter3d(x=[0, 0], y=[0, 0], z=[0, sf.f_mm], mode="lines", line=dict(color="gray", dash="dash"),
                               name="asse"))
    fig.update_layout(height=620, margin=dict(l=0, r=0, t=40, b=0), showlegend=False,
                      title=i18n.tr("Errore della superficie rispetto al paraboloide ideale (rosso: verso il fuoco, "
                                    "blu: dietro)"),
                      scene=dict(aspectmode="data", xaxis_title="x (mm)", yaxis_title="y (mm)", zaxis_title="asse (mm)"))
    return fig
