# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Ivan De Cesaris, IZ0JNY
"""Tolerances of the whole feed at 122, 134 and 241 GHz: machining errors of a few µm and flange misalignment.

At these bands a few µm are a sizeable part of the wavelength (λ = 1.24 mm at 241 GHz), and the joint between
the waveguide flange and the plate becomes a part of the design. This module answers two questions:

1. **Machining tolerances (Monte Carlo).** Every machined dimension of the feed (its circular-guide profile) and
   of the λ/4 plate (aperture a, b, corner radius, depth of every step) varies within ±t. FeedLab gives the
   spread of the total S11 (WR → plate → feed, one system) and of the dish gain, with the mismatch loss.
   - Feed: fast mode-matching solver, complex S11 and gain, on a quadratic model fitted to 1 + 2N + N(N-1)/2
     runs (as `tolerance.py`).
   - Plate: line model of its rectangular steps (TE10 impedance with the height b/a, corner radius by the
     equal-area width of Brady 1969). No closed form gets the nominal plate right (openEMS sizes it with the
     feed, PR #3), so the line model is used only for the *changes* from the nominal plate: it is calibrated so
     that the nominal plate is matched, and the nominal S11 of the system is a separate input.

2. **Flange misalignment.** The return loss of a lateral offset between the WR flange and the plate window
   (and between stacked plates), by mode matching of the two rectangular guides through their common window
   (TE and TM modes, generalised scattering matrices). Checked against Kerr (NRAO, ISSTT 2009): a 71 µm offset
   along b gives 18.4 dB in WR-3 at 330 GHz (Kerr: 19 dB) and 37 dB in WR-10 at 110 GHz (Kerr: 37 dB).
   The offset allowed by the pins: UG-387 as specified (MIL-DTL-3922/67) up to 152 µm, 71 µm in practice
   with pins that do not bind (Kerr); IEEE 1785.2 precision dowels about 25 µm (order of magnitude: the
   exact limits are in the standard; Kerr's ring-centred flange < 25 µm, VDI inner pins 15 µm diametral play,
   Ridler & Clarke ARFTG 2014).
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field

import numpy as np

try:                                   # FeedLab mm with the shared engine (FeedLab-core)
    from feedlab_core import explore, geometry, modematch, tolerance
    from feedlab_core.drawing import tolerance_mm
    from feedlab_core.waveguide import RECT_WG, wavelength_mm
except ImportError:                    # engine still inside this package
    from feedlab import explore, geometry, modematch, tolerance
    from feedlab.drawing import tolerance_mm
    from feedlab.waveguide import RECT_WG, wavelength_mm

C0 = 299792458.0
MM_BANDS_GHZ = (122.25, 134.928, 241.92)          # the bands where this analysis is offered
EXTRA_WR = {"WR-4": (1.092, 0.546), "WR-3": (0.864, 0.432)}     # if the engine does not list them yet
DEFAULT_WR = {122.25: "WR-8", 134.928: "WR-6", 241.92: "WR-4"}

# lateral play of the flange joint: preset -> (max offset µm, label)
FLANGE_PRESETS = {
    "ug387": (71.0, "UG-387 con spine standard (gioco tipico 71 µm, Kerr)"),
    "ug387_max": (152.0, "UG-387 al limite delle tolleranze MIL (152 µm)"),
    "ieee1785": (25.0, "IEEE 1785.2 con spine di precisione (≈ 25 µm)"),
}


def is_mm_band(f_ghz: float) -> bool:
    return any(abs(f_ghz - b) / b < 0.08 for b in MM_BANDS_GHZ)


def wr_dims(wg: str) -> tuple[float, float]:
    if wg in RECT_WG:
        return float(RECT_WG[wg].a_mm), float(RECT_WG[wg].b_mm)
    return EXTRA_WR[wg]


def default_wr(f_ghz: float) -> str:
    return DEFAULT_WR[min(MM_BANDS_GHZ, key=lambda b: abs(b - f_ghz))]


# ------------------------------------------------------------------ offset junction of two rectangular guides
def _rect_modes(a, b, kmax):
    out = []
    for m in range(int(kmax * a / math.pi) + 2):
        for n in range(int(kmax * b / math.pi) + 2):
            kc = math.hypot(m * math.pi / a, n * math.pi / b)
            if kc > kmax:
                continue
            if (m, n) != (0, 0):
                out.append(("TE", m, n, kc))
            if m >= 1 and n >= 1:
                out.append(("TM", m, n, kc))
    out.sort(key=lambda t: t[3])
    return out


def _gl(n, lo, hi):
    x, w = np.polynomial.legendre.leggauss(n)
    return 0.5 * (hi - lo) * x + 0.5 * (hi + lo), 0.5 * (hi - lo) * w


def _parts(ml, a, b, x, y):
    """Separable transverse E of each mode: ex = kx·cos(mπx/a)·sin(nπy/b), ey = ky·sin(mπx/a)·cos(nπy/b)."""
    m = np.array([t[1] for t in ml])[:, None]
    n = np.array([t[2] for t in ml])[:, None]
    te = np.array([t[0] == "TE" for t in ml])[:, None]
    kx = np.where(te, n * np.pi / b, m * np.pi / a)
    ky = np.where(te, -m * np.pi / a, n * np.pi / b)
    return (kx * np.cos(m * np.pi * x / a), np.sin(n * np.pi * y / b),
            ky * np.sin(m * np.pi * x / a), np.cos(n * np.pi * y / b))


def _coupling(mA, a, b, mC, c, d, x0, y0, nq=80):
    """X_ij = ∫ eA_i · eC_j over the window C = [x0, x0+c] × [y0, y0+d] (inside A), normalised modes."""
    xs, wx = _gl(nq, x0, x0 + c)
    ys, wy = _gl(nq, y0, y0 + d)

    def norms(ml, aa, bb):
        xq, wq = _gl(nq, 0, aa)
        yq, wyq = _gl(nq, 0, bb)
        p = _parts(ml, aa, bb, xq, yq)
        return np.sqrt((p[0] ** 2 @ wq) * (p[1] ** 2 @ wyq) + (p[2] ** 2 @ wq) * (p[3] ** 2 @ wyq))
    A = _parts(mA, a, b, xs, ys)
    C = _parts(mC, c, d, xs - x0, ys - y0)
    X = ((A[0] * wx) @ C[0].T) * ((A[1] * wy) @ C[1].T) + ((A[2] * wx) @ C[2].T) * ((A[3] * wy) @ C[3].T)
    return X / np.outer(norms(mA, a, b), norms(mC, c, d))


def _admittance(ml, k):
    kc = np.array([t[3] for t in ml])
    kz = np.sqrt((k * k - kc * kc).astype(complex))
    kz = np.where(kz.imag > 0, -kz, kz)
    kz = np.where(np.abs(kz) < 1e-9, 1e-9, kz)
    te = np.array([t[0] == "TE" for t in ml])
    return np.where(te, kz / k, k / kz)


def _step(X, YA, YC):
    """GSM of the step from guide A to a smaller guide C inside it (E matched on C, H tested on C)."""
    F = (X.T * YA[None, :]) / YC[:, None]
    I = np.eye(X.shape[1])
    M = np.linalg.inv(I + F @ X)
    S21 = 2 * M @ F
    S22 = M @ (I - F @ X)
    return X @ S21 - np.eye(X.shape[0]), X @ (I + S22), S21, S22


def _star(A, B):
    A11, A12, A21, A22 = A
    B11, B12, B21, B22 = B
    I = np.eye(A22.shape[0])
    X = np.linalg.inv(I - B11 @ A22)
    Y = np.linalg.inv(I - A22 @ B11)
    return A11 + A12 @ X @ B11 @ A21, A12 @ X @ B12, B21 @ Y @ A21, B22 + B21 @ Y @ A22 @ B12


def junction_s11(a1, b1, a2, b2, dx, dy, f_ghz, n_modes=40) -> complex:
    """TE10 reflection, seen from guide 1, of the joint with guide 2 shifted by (dx, dy) mm (dx along a, dy along b).
    Both guides centred on the axis when dx = dy = 0; the field passes through their common window."""
    k = 2 * np.pi * f_ghz * 1e9 / C0 * 1e-3
    x1, y1, x2, y2 = -a1 / 2, -b1 / 2, dx - a2 / 2, dy - b2 / 2
    cx0, cx1 = max(x1, x2), min(x1 + a1, x2 + a2)
    cy0, cy1 = max(y1, y2), min(y1 + b1, y2 + b2)
    c, d = cx1 - cx0, cy1 - cy0
    if c <= 0 or d <= 0:
        return complex(-1.0)
    kmax = math.sqrt(4 * math.pi * n_modes / max(a1 * b1, a2 * b2))
    m1, m2, mc = _rect_modes(a1, b1, kmax), _rect_modes(a2, b2, kmax), _rect_modes(c, d, kmax)
    S1 = _step(_coupling(m1, a1, b1, mc, c, d, cx0 - x1, cy0 - y1), _admittance(m1, k), _admittance(mc, k))
    S2 = _step(_coupling(m2, a2, b2, mc, c, d, cx0 - x2, cy0 - y2), _admittance(m2, k), _admittance(mc, k))
    S = _star(S1, (S2[3], S2[2], S2[1], S2[0]))
    i = next(j for j, t in enumerate(m1) if t[:3] == ("TE", 1, 0))
    return complex(S[0][i, i])


def rl_db(g) -> float:
    return float(-20 * np.log10(np.abs(g) + 1e-15))


@dataclass
class OffsetMap:
    """ΔS11 (complex) of a lateral offset on a grid of |dx|, |dy| (the joint is symmetric in their signs)."""
    r_max: float
    grid: np.ndarray
    dg: np.ndarray            # [i, j] -> ΔS11 at (grid[i], grid[j])

    def __call__(self, dx, dy):
        x = np.clip(np.abs(np.asarray(dx, float)), 0, self.grid[-1])
        y = np.clip(np.abs(np.asarray(dy, float)), 0, self.grid[-1])
        h = self.grid[1] - self.grid[0]
        i = np.minimum((x / h).astype(int), len(self.grid) - 2)
        j = np.minimum((y / h).astype(int), len(self.grid) - 2)
        u, v = x / h - i, y / h - j
        g = self.dg
        return ((1 - u) * (1 - v) * g[i, j] + u * (1 - v) * g[i + 1, j] + (1 - u) * v * g[i, j + 1] + u * v * g[i + 1, j + 1])


def offset_map(a1, b1, a2, b2, f_ghz, r_max_mm, n=7, n_modes=30) -> OffsetMap:
    grid = np.linspace(0.0, max(r_max_mm, 1e-4), n)
    g0 = junction_s11(a1, b1, a2, b2, 0.0, 0.0, f_ghz, n_modes)
    dg = np.array([[junction_s11(a1, b1, a2, b2, x, y, f_ghz, n_modes) - g0 for y in grid] for x in grid])
    return OffsetMap(r_max_mm, grid, dg)


@dataclass
class FlangeReport:
    wg: str
    f_ghz: float
    window: tuple                  # (a, b) of the plate window the WR faces
    r_max_um: float
    offsets_um: np.ndarray
    rl_e: np.ndarray               # return loss (dB) of the offset alone, along b (E plane)
    rl_h: np.ndarray               # along a (H plane)
    rl_worst_at_max: float         # worst direction at the largest offset
    rl_mc: np.ndarray              # Monte Carlo: offset uniform in the disc of radius r_max
    presets: dict = field(default_factory=dict)    # preset -> return loss along b at its offset (WR to WR)


def flange_misalignment(wg: str, f_ghz: float, r_max_um: float, window: tuple | None = None, n_samples=4000,
                        seed=1) -> FlangeReport:
    """Return loss of the offset WR flange → plate window (or WR → WR when window is None)."""
    a, b = wr_dims(wg)
    a2, b2 = window or (a, b)
    r = r_max_um / 1000.0
    offs = np.linspace(0.0, 1.5 * r, 13)
    g0 = junction_s11(a, b, a2, b2, 0, 0, f_ghz)
    rl_e = np.array([rl_db(junction_s11(a, b, a2, b2, 0, o, f_ghz) - g0) for o in offs])
    rl_h = np.array([rl_db(junction_s11(a, b, a2, b2, o, 0, f_ghz) - g0) for o in offs])
    mp = offset_map(a, b, a2, b2, f_ghz, r)
    worst = min(rl_db(mp(r * math.cos(t), r * math.sin(t))) for t in np.linspace(0, math.pi / 2, 13))
    rng = np.random.default_rng(seed)
    rr, th = r * np.sqrt(rng.uniform(0, 1, n_samples)), rng.uniform(0, 2 * np.pi, n_samples)
    rl_mc = -20 * np.log10(np.abs(mp(rr * np.cos(th), rr * np.sin(th))) + 1e-15)
    pre = {k: rl_db(junction_s11(a, b, a, b, 0, v / 1000.0, f_ghz)) for k, (v, _) in FLANGE_PRESETS.items()}
    return FlangeReport(wg, f_ghz, (a2, b2), r_max_um, offs * 1000, rl_e, rl_h, worst, rl_mc, pre)


# ------------------------------------------------------------------ plate: line model of its rectangular steps
@dataclass
class Step:
    a: float
    b: float
    r: float
    t: float


def plate_steps(pl) -> list[Step]:
    """The rectangular steps of a plate, WR side first: MatchingPlate.sections when the plate has several
    (stepped transformer), otherwise its one window."""
    secs = getattr(pl, "sections", None)
    if secs:
        out = []
        for s in secs:
            if isinstance(s, (tuple, list)):
                out.append(Step(*map(float, s[:4])))
            elif isinstance(s, dict):
                g = (lambda *n: next(float(s[k]) for k in n if k in s))
                out.append(Step(g("a"), g("b"), g("r", "corner_r"), g("t", "thickness", "depth")))
            else:
                g = (lambda *n: next(float(getattr(s, k)) for k in n if hasattr(s, k)))
                out.append(Step(g("a"), g("b"), g("r", "corner_r"), g("t", "thickness", "depth")))
        return out
    return [Step(float(pl.a), float(pl.b), float(pl.corner_r), float(pl.thickness))]


def _beta(k, kc):
    return np.sqrt((k * k - kc * kc).astype(complex) if isinstance(kc, np.ndarray) else complex(k * k - kc * kc))


def _z_rect(k, a, b, r):
    a_eq = a - (4 - math.pi) * r * r / np.maximum(b, 1e-6)        # Brady: same area, same height
    return (k / _beta(k, np.pi / a_eq)) * (b / a_eq), _beta(k, np.pi / a_eq)


class PlateModel:
    """Γ at the WR flange of WR | steps | circular guide Ø D | load Γ_feed (vectorised over samples)."""

    def __init__(self, f_ghz, wg, steps: list[Step], d_circ):
        self.k = 2 * np.pi * f_ghz * 1e9 / C0 * 1e-3
        self.wr = wr_dims(wg)
        self.steps, self.d = steps, float(d_circ)
        self.K, self.ct = 1.0, 1.0
        self._calibrate()

    def _zc(self, d):
        kc = 1.8412 * 2 / d
        return self.K * self.k / _beta(self.k, kc)

    def gamma(self, da=None, db=None, dr=None, dt=None, dd=0.0, g_load=0.0, shunts=None):
        """da… arrays (n_samples, n_steps) of changes in mm; shunts: list (per plane: 0 = WR flange, i = after
        step i) of complex ΔS11 arrays of an offset at that plane, as shunt elements."""
        n_st = len(self.steps)
        arrs = [x for x in (da, db, dr, dt, g_load) if x is not None and np.ndim(x)]
        arrs += [x for x in (shunts or []) if x is not None and np.ndim(x)]
        ns = len(arrs[0]) if arrs else 1

        def col(x, i):
            if x is None:
                return 0.0
            x = np.asarray(x, float)
            return x[:, i] if x.ndim == 2 else x
        a_wr, b_wr = self.wr
        z_wr, _ = _z_rect(self.k, a_wr, b_wr, 0.0)
        gl = np.broadcast_to(np.asarray(g_load, complex), (ns,))
        zc = self._zc(self.d + dd) * np.ones(ns)
        A = np.ones(ns, complex); B = np.zeros(ns, complex); C = np.zeros(ns, complex); D = np.ones(ns, complex)
        z_prev = z_wr
        for i, s in enumerate(self.steps):
            if shunts and shunts[i] is not None:
                y = -2 * shunts[i] / (1 + shunts[i]) / z_prev
                A, B, C, D = A + B * y, B, C + D * y, D
            z, be = _z_rect(self.k, s.a + col(da, i), s.b + col(db, i), max(s.r, 0.0) + col(dr, i))
            th = self.ct * be * (s.t + col(dt, i))
            c_, s_ = np.cos(th), np.sin(th)
            A, B, C, D = A * c_ + B * 1j * s_ / z, A * 1j * z * s_ + B * c_, C * c_ + D * 1j * s_ / z, C * 1j * z * s_ + D * c_
            z_prev = z
        if shunts and len(shunts) > n_st and shunts[n_st] is not None:
            y = -2 * shunts[n_st] / (1 + shunts[n_st]) / z_prev
            A, B, C, D = A + B * y, B, C + D * y, D
        zl = zc * (1 + gl) / (1 - gl)
        zin = (A * zl + B) / (C * zl + D)
        return (zin - z_wr) / (zin + z_wr)

    def _calibrate(self):
        """K (equivalent height of the circular guide) and ct (electrical length) so that the nominal plate,
        on a perfect circular guide, is matched: the model stands for the changes, not for the nominal plate."""
        from scipy.optimize import minimize
        f = lambda p: float(np.abs(self._g(p))[0] ** 2)
        # ct stays near 1 (the plate is about λg/4 deep): a zero-length plate would also be "matched"
        best = min((minimize(f, [K0, 1.0], method="Powell", bounds=[(0.05, 20.0), (0.6, 1.6)],
                             options={"xtol": 1e-8, "ftol": 1e-14}) for K0 in (0.5, 1.0, 2.0)), key=lambda r: r.fun)
        self.K, self.ct = map(float, best.x)

    def _g(self, p):
        self.K, self.ct = p
        return self.gamma()


# ------------------------------------------------------------------ the whole feed: Monte Carlo
def _feed_point(kind, f, sc, over, wall, fD):
    geo = explore._geo(kind, f, fD or sc.fD, over, wall)
    lam = wavelength_mm(f)
    r = modematch.simulate(geo.staircase(lam / 20), [f], n_modes=10)
    pat = modematch.aperture_pattern(r, 0, f, n_rho=28, n_phi=32, n_theta=181)
    perf = explore.performance(kind, f, sc, geo, pat, float(r.s11_db[0]), r.aperture_modes[0])
    g = complex(r.s11[0])
    return {"gain_dbi": perf.gain_dbi, "eta": perf.eta, "re": g.real, "im": g.imag}


@dataclass
class SystemReport:
    f_ghz: float
    wg: str
    tol_um: float
    dist: str
    flange: str
    r_max_um: float
    s11_nom_db: float
    samples: dict                  # s11_db, gain_dbi, gain_eff_dbi (with the mismatch loss)
    stats: dict
    nominal: dict
    share: dict                    # reflection added by each group alone: feed / plate / flange (dB, 95th percentile)
    yield_frac: float
    spec: dict
    n_runs: int
    steps: list


def analyse_system(kind, f_ghz, sc, over, pl, wg, tol_um=None, dist="uniform", flange="ug387", r_max_um=None,
                   s11_nom_db=-30.0, n_samples=4000, gain_budget_db=0.1, s11_limit_db=-20.0, stack_um=None,
                   wall=None, fD_design=None, seed=1, progress=None) -> SystemReport:
    """Monte Carlo of the feed as built: feed profile and plate steps within ±tol, flange offset within the play
    of the pins. The nominal system S11 (plate sized with the feed by openEMS) is s11_nom_db with unknown phase."""
    tol = (tol_um / 1000.0) if tol_um else tolerance_mm(f_ghz)
    r_max = (r_max_um if r_max_um is not None else FLANGE_PRESETS[flange][0]) / 1000.0
    rng = np.random.default_rng(seed)
    draw = (lambda *s: rng.normal(0, 1 / 3, s)) if dist == "normal" else (lambda *s: rng.uniform(-1, 1, s))
    # feed: quadratic model of gain and complex S11 (the same plan as tolerance.fit_surrogate)
    dims = tolerance.dims_for(kind, f_ghz, sc, over, tol, wall, fD_design)
    n = len(dims)
    plan = [np.zeros(n)]
    for i in range(n):
        for s in (1, -1):
            u = np.zeros(n); u[i] = s; plan.append(u)
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    for i, j in pairs:
        u = np.zeros(n); u[i] = u[j] = 1; plan.append(u)
    res = []
    for kk, u in enumerate(plan):
        o = dict(over)
        for d, ui in zip(dims, u):
            o[d.key] = d.nominal + ui * d.tol
        res.append(_feed_point(kind, f_ghz, sc, o, wall, fD_design))
        if progress:
            progress(kk + 1, len(plan) + 2)
    U = draw(n_samples, n)
    feed = {}
    for m in ("gain_dbi", "eta", "re", "im"):
        c = res[0][m]
        g, H = np.zeros(n), np.zeros((n, n))
        for i in range(n):
            yp, ym = res[1 + 2 * i][m], res[2 + 2 * i][m]
            g[i], H[i, i] = (yp - ym) / 2, yp - 2 * c + ym
        for p, (i, j) in enumerate(pairs):
            H[i, j] = H[j, i] = res[1 + 2 * n + p][m] - res[1 + 2 * i][m] - res[1 + 2 * j][m] + c
        feed[m] = c + U @ g + 0.5 * np.einsum("ni,ij,nj->n", U, H, U)
    g_feed0 = complex(res[0]["re"], res[0]["im"])
    g_feed = feed["re"] + 1j * feed["im"]
    # plate
    steps = plate_steps(pl)
    model = PlateModel(f_ghz, wg, steps, float(pl.circ_diam))
    ns = len(steps)
    pdims = {k: draw(n_samples, ns) * tol for k in ("a", "b", "r", "t")}
    # flange (WR → first step) and stacked plates (step i → step i+1): offset uniform in the disc of the play
    a_wr, b_wr = wr_dims(wg)
    planes = [((a_wr, b_wr), (steps[0].a, steps[0].b), r_max)]
    st_r = (stack_um / 1000.0) if stack_um is not None else 2 * tol
    planes += [((steps[i].a, steps[i].b), (steps[i + 1].a, steps[i + 1].b), st_r) for i in range(ns - 1)]
    shunts = []
    for (w1, w2, rm) in planes:
        mp = offset_map(w1[0], w1[1], w2[0], w2[1], f_ghz, rm)
        rr, th = rm * np.sqrt(rng.uniform(0, 1, n_samples)), rng.uniform(0, 2 * np.pi, n_samples)
        shunts.append(mp(rr * np.cos(th), rr * np.sin(th)))
    if progress:
        progress(len(plan) + 1, len(plan) + 2)
    g_nom_model = model.gamma(g_load=g_feed0)[0]
    gam0 = 10 ** (s11_nom_db / 20) * np.exp(1j * rng.uniform(0, 2 * np.pi, n_samples))

    def total(feed_on=True, plate_on=True, flange_on=True):
        gl = g_feed if feed_on else np.full(n_samples, g_feed0)
        kw = {k: (pdims[k] if plate_on else None) for k in ("a", "b", "r", "t")}
        sh = [s if flange_on else None for s in shunts] + [None]
        g = model.gamma(da=kw["a"], db=kw["b"], dr=kw["r"], dt=kw["t"], g_load=gl, shunts=sh)
        return gam0 + (g - g_nom_model)
    gt = total()
    s11 = 20 * np.log10(np.abs(gt) + 1e-15)
    mm_loss = -10 * np.log10(np.maximum(1 - np.abs(gt) ** 2, 1e-6))
    samples = {"s11_db": s11, "gain_dbi": feed["gain_dbi"], "gain_eff_dbi": feed["gain_dbi"] - mm_loss}
    stats = {m: {"mean": float(np.mean(v)), "std": float(np.std(v)), "p05": float(np.percentile(v, 5)),
                 "p50": float(np.percentile(v, 50)), "p95": float(np.percentile(v, 95))} for m, v in samples.items()}
    share = {}
    for name, flags in (("feed", (True, False, False)), ("plate", (False, True, False)), ("flange", (False, False, True))):
        share[name] = float(np.percentile(20 * np.log10(np.abs(total(*flags) - gam0) + 1e-15), 95))
    g_nom = res[0]["gain_dbi"] - (-10 * np.log10(1 - 10 ** (s11_nom_db / 10)))
    ok = (samples["gain_eff_dbi"] >= g_nom - gain_budget_db) & (s11 <= s11_limit_db)
    if progress:
        progress(len(plan) + 2, len(plan) + 2)
    return SystemReport(f_ghz, wg, tol * 1000, dist, flange, r_max * 1000, s11_nom_db, samples, stats,
                        {"gain_dbi": res[0]["gain_dbi"], "gain_eff_dbi": g_nom, "s11_feed_db": rl_db(g_feed0) * -1},
                        share, float(np.mean(ok)),
                        {"gain_budget_db": gain_budget_db, "s11_limit_db": s11_limit_db}, len(plan), steps)
