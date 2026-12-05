"""Plate and feed as ONE system at 100 cells/λ: the same job FeedLab runs for «Plate optimised with the feed»
(feedlab_core.plate_opt driver: WR | plate | feed in openEMS, Newton/Broyden on aperture a and thickness t until the
total S11 at f0 is below −40 dB). Run 1 is the standard plate (formula), the last the optimised one.
Usage (from fdtd/RUN.txt):  verify_plate_joint.py skobelev:10.368:WR-90 [CPL] [SYM]
-> fdtd/results/plate_joint_<kind>_<f>_<CPL>cpl.json (every run: a, t, S11 sweep ±3 %, efficiency on f/D 0.6)"""
import json
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import feedlab  # noqa: F401,E402  (FeedLab-core on the path, program = FeedLab mm)
from feedlab_core import plate_opt  # noqa: E402
from feedlab_core import efficiency, geometry, openems_sim, plate

HERE = Path(__file__).resolve().parent
FD = 0.6
kind, f0, wg = sys.argv[1].split(":")
f0 = float(f0)
CPL = int(sys.argv[2]) if len(sys.argv) > 2 else 100
SYM = int(sys.argv[3]) if len(sys.argv) > 3 else 4
geo = geometry.build(kind, f0, fD=FD)
std = plate.design_plate(f0, wg, 2 * geo.r_input, "V")
pl = openems_sim.plate_payload(std)
cfg = openems_sim.DeepConfig(f_lo=0.97 * f0, f_hi=1.03 * f0, cells_per_lambda=CPL, symmetry=SYM, sphere=False,
                             ff_freqs=[f0], n_freq=61, plate=pl, label="plate+feed")
print("estimate per run", openems_sim.mesh_estimate(geo, cfg), flush=True)
jd = HERE / "runs" / f"joint_{kind}_{f0:g}_{CPL}cpl"
jd.mkdir(parents=True, exist_ok=True)
s = openems_sim.make_deep_script(geo, jd, cfg, name="sim.py")
drv = plate_opt.driver_script(jd, s, f0, pl)
t0 = time.time()
subprocess.run([sys.executable, "-u", drv.name], cwd=jd, check=True)
res = plate_opt.result(jd)
runs = []
for r in res["runs"]:
    d = openems_sim.load_results(Path(r["dir"]) / "results.json")
    e = efficiency.dish_efficiency(d["pattern"], FD)
    s11 = 20 * np.log10(np.abs(d["s11"]) + 1e-15)
    fq = d["freq_ghz"]
    runs.append(dict(n=r["n"], a=r["a"], t=r["t"], s11_f0_db=r["s11_db"], freq_ghz=fq.tolist(), s11_db=s11.tolist(),
                     s11_max_02pct_db=float(s11[np.abs(fq / f0 - 1) <= 0.002].max()),
                     s11_max_1pct_db=float(s11[np.abs(fq / f0 - 1) <= 0.01].max()),
                     eta=float(e.total), Dmax_dbi=float(d["Dmax_dbi"])))
out = dict(kind=kind, f0_ghz=f0, wg=wg, cells_per_lambda=CPL, symmetry=SYM, hours=(time.time() - t0) / 3600,
           standard=dict(a=std.a, thickness=std.thickness, b=std.b, corner_r=std.corner_r, circ_diam=std.circ_diam),
           optimised=dict(a=res["a"], thickness=res["thickness"], s11_f0_db=res["s11_f0_db"]), runs=runs)
p = HERE / "results" / f"plate_joint_{kind}_{f0:g}_{CPL}cpl.json"
p.parent.mkdir(exist_ok=True)
p.write_text(json.dumps(out, indent=1))
for r in runs:
    print(r["n"], f"a {r['a']:.4f} t {r['t']:.4f}  S11 f0 {r['s11_f0_db']:.1f} dB  max ±1% {r['s11_max_1pct_db']:.1f} dB  "
          f"eta {100 * r['eta']:.2f} %", flush=True)
