"""Convergence of the optimised plate+feed: the best run of plate_joint_<kind>_<f>_100cpl.json done again at
100 cells/λ with a lower end energy (END_DB, default 60 dB instead of 40) to check that its S11 at f0 holds.
Usage (from fdtd/RUN.txt):  verify_converge.py pickett_potter:76.032:WR-12 [END_DB] [SYM]
-> fdtd/results/converge_<kind>_<f>_<END_DB>db.json (S11 at f0, ±0.5 %, ±2 %; the same of the 40 dB run)"""
import json
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import feedlab  # noqa: F401,E402
from feedlab_core import geometry, openems_sim, plate  # noqa: E402

HERE = Path(__file__).resolve().parent
kind, f0, wg = sys.argv[1].split(":")
f0 = float(f0)
END = float(sys.argv[2]) if len(sys.argv) > 2 else 60.0
SYM = int(sys.argv[3]) if len(sys.argv) > 3 else 4
ref = json.loads((HERE / "results" / f"plate_joint_{kind}_{f0:g}_100cpl.json").read_text())
best = min((r for r in ref["runs"] if r.get("s11_db")), key=lambda r: r["s11_f0_db"])
geo = geometry.build(kind, f0, fD=0.6)
std = plate.design_plate(f0, wg, 2 * geo.r_input, "V")
pl = openems_sim.plate_payload(std)
pl["a"], pl["thickness"] = float(best["a"]), float(best["t"])
pl["body_t"] = float(best["t"])  # as plate_opt (body_min 0)
cfg = openems_sim.DeepConfig(f_lo=0.97 * f0, f_hi=1.03 * f0, cells_per_lambda=100, symmetry=SYM, sphere=False,
                             ff_freqs=[f0], n_freq=61, plate=pl, label="plate+feed", end_db=END)
jd = HERE / "runs" / f"converge_{kind}_{f0:g}_{END:g}"
s = openems_sim.make_deep_script(geo, jd, cfg, name="sim.py")
t0 = time.time()
rc = subprocess.run([sys.executable, "-u", s.name], cwd=jd).returncode
if rc:
    sys.exit(rc)
r = json.loads((jd / "results.json").read_text())
fq = np.array(r["freq_ghz"])
g = np.array(r["s11_re"]) + 1j * np.array(r["s11_im"])
db = 20 * np.log10(np.abs(g) + 1e-15)
g0 = complex(np.interp(f0, fq, g.real), np.interp(f0, fq, g.imag))


def band(fq_, db_, h):
    fq_, db_ = np.asarray(fq_), np.asarray(db_)
    return float(db_[np.abs(fq_ / f0 - 1) <= h + 1e-9].max())


diff = abs(g0 - complex(best["s11_re"], best["s11_im"]))
out = dict(kind=kind, f0_ghz=f0, wg=wg, end_db=END, a=best["a"], t=best["t"], hours=(time.time() - t0) / 3600,
           s11_f0_db=20 * np.log10(abs(g0) + 1e-15), s11_05pct_db=band(fq, db, 0.005), s11_2pct_db=band(fq, db, 0.02),
           ref_end_db=40.0, ref_s11_f0_db=best["s11_f0_db"], ref_s11_05pct_db=band(best["freq_ghz"], best["s11_db"], 0.005),
           ref_s11_2pct_db=band(best["freq_ghz"], best["s11_db"], 0.02), diff_complex_db=20 * np.log10(diff + 1e-15),
           freq_ghz=fq.tolist(), s11_db=db.tolist())
p = HERE / "results" / f"converge_{kind}_{f0:g}_{END:g}db.json"
p.write_text(json.dumps(out, indent=1))
print({k: v for k, v in out.items() if not isinstance(v, list)}, flush=True)
