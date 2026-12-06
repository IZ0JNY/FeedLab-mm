"""Stepped transformer alone, 100 cells/λ: WR port | windows of the plate | circular guide ending in a matched TE11
port (no feed: the transition by itself, a few minutes per run instead of the ~12 h of plate+feed at 241 GHz).
Quarter model, both guides ending in PML (PEC at x = 0, PMC at y = 0: TE10 of the WR along x, as the TE11 it feeds).
Usage: verify_steps_guide.py F_GHZ WG CIRC_D [STEPS ...]   e.g. 241.92 WR-4 0.942 1 2 3
-> fdtd/results/steps_guide_<f>_<wg>.json  (S11 sweep f0 ± 6 % for every number of steps)"""
import json
import os
import sys
import tempfile
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import feedlab  # noqa: E402,F401  (puts core/ on the path)
from feedlab_core import plate  # noqa: E402
from feedlab_core.waveguide import RECT_WG  # noqa: E402

from CSXCAD import ContinuousStructure  # noqa: E402
from openEMS import openEMS  # noqa: E402
from openEMS.physical_constants import C0  # noqa: E402

CPL = 100


def run(p, f0, bw=0.06, n_freq=121, complex_out=False):
    unit = 1e-3
    w = RECT_WG[p.wg]
    WA, WB = w.a_mm, w.b_mm
    f_lo, f_hi = f0 * (1 - bw), f0 * (1 + bw)
    lam0 = C0 / (f0 * 1e9) / unit
    lam_min = C0 / (f_hi * 1e9) / unit
    res = lam_min / CPL
    T = p.thickness
    secs = p.sections
    L_wr, L_c = max(1.5 * lam0, 4 * WA), max(1.5 * lam0, 4 * p.circ_diam)
    z0, z1 = -T - L_wr, L_c                        # windows from -T (WR side) to 0 (circular guide)
    X = 0.5 * max([WB, p.circ_diam] + [q["b"] for q in secs]) + 2 * res
    Y = 0.5 * max([WA, p.circ_diam] + [q["a"] for q in secs]) + 2 * res
    FDTD = openEMS(NrTS=300000, EndCriteria=10 ** (-50 / 10.0))
    FDTD.SetGaussExcite(0.5e9 * (f_lo + f_hi), 0.5e9 * (f_hi - f_lo))
    FDTD.SetBoundaryCond(["PEC", "PEC", "PMC", "PEC", "PML_8", "PML_8"])   # guides end in PML (ports do not absorb)
    CSX = ContinuousStructure()
    FDTD.SetCSX(CSX)
    mesh = CSX.GetGrid()
    mesh.SetDeltaUnit(unit)
    from CSXCAD.SmoothMeshLines import SmoothMeshLines
    xs = [0, X, 0.5 * WB, 0.5 * p.circ_diam] + [0.5 * q["b"] for q in secs]
    ys = [0, Y, 0.5 * WA, 0.5 * p.circ_diam] + [0.5 * q["a"] for q in secs]
    zs = [z0, z1, -T, 0.0]
    zz = -T
    for q in secs:
        zz += q["t"]; zs.append(zz)
    def merged(v):
        """lines closer than 0.3 cells merged: tiny cells shrink the time step (and the run grows tenfold)"""
        out = []
        for x in sorted(set(float(a) for a in v)):
            if out and x - out[-1] < 0.3 * res:
                out[-1] = 0.5 * (out[-1] + x)
                continue
            out.append(x)
        return np.array(out)
    for ax_, v_ in (("x", xs), ("y", ys), ("z", zs)):
        mesh.SetLines(ax_, SmoothMeshLines(merged(v_), res, 1.3))
    for ax_, keep in (("x", 0.0), ("y", 0.0)):           # the symmetry planes must stay on a line
        ln = mesh.GetLines(ax_)
        assert abs(ln[0] - keep) < 1e-9
    metal = CSX.AddMetal("wall")
    air = CSX.AddMaterial("air", epsilon=1.0)
    metal.AddBox([0, 0, z0], [X, Y, z1], priority=1)
    air.AddBox([0, 0, z0], [0.5 * WB, 0.5 * WA, -T], priority=10)            # WR (b along x, a along y)
    zz = -T
    for q in secs:
        hx, hy = 0.5 * q["b"], 0.5 * q["a"]
        rc = min(q["r"], 0.99 * hx, 0.99 * hy)
        pts = []
        for sx, sy, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)):
            for k in range(9 if rc > 0 else 1):
                ang = np.radians(a0 + 90.0 * k / 8)
                pts.append((sx * (hx - rc) + rc * np.cos(ang), sy * (hy - rc) + rc * np.sin(ang)))
        air.AddLinPoly(points=np.array(pts).T, norm_dir="z", elevation=zz, length=q["t"], priority=10)
        zz += q["t"]
    air.AddCylinder([0, 0, 0], [0, 0, z1], 0.5 * p.circ_diam, priority=10)
    zl = mesh.GetLines("z")
    p1 = FDTD.AddRectWaveGuidePort(0, [0, 0, zl[14]], [0.5 * WB, 0.5 * WA, zl[14] + 0.25 * lam0], "z", WB * unit,
                                   WA * unit, "TE01", 1, local_origin=[-0.5 * WB, -0.5 * WA, zl[14]])
    p2 = FDTD.AddCircWaveGuidePort(1, [0, 0, zl[-15]], [0.5 * p.circ_diam, 0.5 * p.circ_diam, zl[-15] - 0.25 * lam0],
                                   "z", 0.5 * p.circ_diam * unit, "TE11", 0, 0, local_origin=[0, 0, zl[-15]])
    cells = len(mesh.GetLines("x")) * len(mesh.GetLines("y")) * len(zl)
    d = tempfile.mkdtemp(prefix="stepsg_")
    t0 = time.time()
    FDTD.Run(d, cleanup=True, verbose=0)
    f = np.linspace(f_lo, f_hi, n_freq) * 1e9
    for pt in (p1, p2):
        pt.CalcPort(d, f)
    s11 = p1.uf_ref / p1.uf_inc
    s21 = p2.uf_inc / p1.uf_inc
    return dict(freq_ghz=(f / 1e9).tolist(), s11_db=(20 * np.log10(np.abs(s11) + 1e-15)).tolist(),
                s21_db=(20 * np.log10(np.abs(s21) + 1e-15)).tolist(), cells=cells, res_mm=res,
                minutes=(time.time() - t0) / 60,
                **({"s11_re": s11.real.tolist(), "s11_im": s11.imag.tolist()} if complex_out else {}))


def optimise(f0, wg, dc, n, half_band=0.03, max_runs=None):
    """The transition alone sized by openEMS: a and depth of every window so that S11 is zero at n frequencies over
    f0 ± half_band (feedlab_core.plate_opt.solve_steps, the same solver as plate + feed). Returns the plate and its runs."""
    from feedlab_core import plate_opt
    p0 = plate.design_plate(f0, wg, dc, "V", corner_r_mm=plate.machining(f0)["tool_r"], steps=n)
    fs = plate_opt.step_freqs(f0, n, half_band)

    def ev(x):
        secs = [{"a": x[k], "t": x[n + k]} for k in range(n)]
        p = plate.design_plate(f0, wg, dc, "V", corner_r_mm=plate.machining(f0)["tool_r"], steps=n,
                               joint={"sections": secs} if n > 1 else {"a": x[0], "thickness": x[1]})
        r = run(p, f0, complex_out=True)
        fq = np.array(r["freq_ghz"])
        g = np.array(r["s11_re"]) + 1j * np.array(r["s11_im"])
        return [complex(np.interp(f, fq, g.real), np.interp(f, fq, g.imag)) for f in fs]
    x0 = [q["a"] for q in p0.sections] + [q["t"] for q in p0.sections]
    x, g, hist = plate_opt.solve_steps(ev, x0, -40.0, max_runs or (2 * n + 1 + 4 * n))
    secs = [{"a": x[k], "t": x[n + k]} for k in range(n)]
    p = plate.design_plate(f0, wg, dc, "V", corner_r_mm=plate.machining(f0)["tool_r"], steps=n,
                           joint={"sections": secs} if n > 1 else {"a": x[0], "thickness": x[1]})
    return p, fs, len(hist)


if __name__ == "__main__":
    f0, wg, dc = float(sys.argv[1]), sys.argv[2], float(sys.argv[3])
    OPT = "--opt" in sys.argv
    steps = [int(x) for x in sys.argv[4:] if x != "--opt"] or [1, 2, 3]
    out_p = Path(__file__).resolve().parent / "results" / f"steps_guide_{f0:g}_{wg}.json"
    out = json.loads(out_p.read_text()) if out_p.exists() else {"f0_ghz": f0, "wg": wg, "circ_diam": dc,
                                                                  "cells_per_lambda": CPL, "runs": {}}
    for n in steps:
        p = plate.design_plate(f0, wg, dc, "V", corner_r_mm=plate.machining(f0)["tool_r"], steps=n)
        fs, nruns = None, 1
        if OPT:
            p, fs, nruns = optimise(f0, wg, dc, n)
        r = run(p, f0, bw=0.10, n_freq=201)
        fq, s = np.array(r["freq_ghz"]), np.array(r["s11_db"])
        bw = {}
        for lim in (-20, -25, -30):
            ok = s <= lim
            i0 = int(np.argmin(np.abs(fq - f0)))
            if ok[i0]:
                a = i0
                while a > 0 and ok[a - 1]:
                    a -= 1
                b = i0
                while b < len(ok) - 1 and ok[b + 1]:
                    b += 1
                bw[str(lim)] = [float(fq[a]), float(fq[b]), float(100 * (fq[b] - fq[a]) / f0)]
            else:
                bw[str(lim)] = None
        r.update(sections=p.sections, build=p.build, zeros_ghz=fs, opt_runs=nruns, s11_f0_db=float(np.interp(f0, fq, s)),
                 s11_max_2pct_db=float(s[np.abs(fq / f0 - 1) <= 0.02].max()), bw=bw)
        out["runs"][str(n) + ("_opt" if OPT else "")] = r
        out_p.parent.mkdir(exist_ok=True)
        out_p.write_text(json.dumps(out, indent=1))
        print(n, "steps%s: S11" % (" opt" if OPT else ""), " f0 %.1f dB, max ±2%% %.1f dB, band -25 dB %s, %d cells, %.1f min"
              % (r["s11_f0_db"], r["s11_max_2pct_db"], bw["-25"], r["cells"], r["minutes"]), flush=True)

