"""Plate and feed as ONE system at 100 cells/λ: the same job FeedLab runs for «Plate optimised with the feed»
(feedlab_core.plate_opt driver: WR | plate | feed in openEMS, Newton/Broyden on aperture a and thickness t until the
total S11 at f0 is below −40 dB). Run 1 is the standard plate (formula), the last the optimised one.
Usage (from fdtd/RUN.txt):  verify_plate_joint.py skobelev:10.368:WR-90[:STEPS] [CPL] [SYM] [BUDGET_H] [FEED_FD] [NECK_MM]
FEED_FD: f/D the feed is designed for (under-illumination, e.g. 0.75 on a f/D 0.6 dish); efficiency always on f/D 0.6; NECK_MM: length of the input circular guide (neck)
-> fdtd/results/plate_joint_<kind>_<f>_<CPL>cpl[_<STEPS>st].json (STEPS 2 or 3: stepped transformer, zero S11 at
STEPS frequencies over f0 ± 2 %) (every run: a, t, S11 sweep ±3 %, efficiency on f/D 0.6)
Long jobs (mm bands): no new run starts after BUDGET_H hours (default 5, the CI job stops at 6); the runs made so far
go to ..._partial.json, and the next push of RUN.txt with the same feed replays them and goes on."""
import json
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import feedlab  # noqa: F401,E402  (FeedLab-core on the path, program = mm-FeedLab)
from feedlab_core import efficiency, geometry, openems_sim, plate, plate_opt  # noqa: E402

HERE = Path(__file__).resolve().parent
FD = 0.6
kind, f0, wg, *_st = sys.argv[1].split(":")
f0 = float(f0)
STEPS = int(_st[0]) if _st else 1
CPL = int(sys.argv[2]) if len(sys.argv) > 2 else 100
SYM = int(sys.argv[3]) if len(sys.argv) > 3 else 4
BUDGET_H = float(sys.argv[4]) if len(sys.argv) > 4 else 5.0
FEED_FD = float(sys.argv[5]) if len(sys.argv) > 5 else FD
NECK = float(sys.argv[6]) if len(sys.argv) > 6 else None
geo = geometry.build(kind, f0, fD=FEED_FD, **({"input_length": NECK} if NECK else {}))
std = plate.design_plate(f0, wg, 2 * geo.r_input, "V", steps=STEPS)
pl = openems_sim.plate_payload(std)
cfg = openems_sim.DeepConfig(f_lo=0.97 * f0, f_hi=1.03 * f0, cells_per_lambda=CPL, symmetry=SYM, sphere=False,
                             ff_freqs=[f0], n_freq=61, plate=pl, label="plate+feed")
print("estimate per run", openems_sim.mesh_estimate(geo, cfg), flush=True)
SUF = (f"_{STEPS}st" if STEPS > 1 else "") + (f"_fd{FEED_FD:g}" if FEED_FD != FD else "") + (f"_neck{NECK:g}" if NECK else "")
jd = HERE / "runs" / f"joint_{kind}_{f0:g}_{CPL}cpl{SUF}"
jd.mkdir(parents=True, exist_ok=True)
p = HERE / "results" / f"plate_joint_{kind}_{f0:g}_{CPL}cpl{SUF}.json"
p_part = p.with_name(p.stem + "_partial.json")
old = json.loads(p_part.read_text()) if p_part.exists() else {}
def _key(r):
    return tuple(r["x"]) if r.get("x") else (r["a"], r["t"])


old_runs = {_key(r): r for r in old.get("runs", [])}
cache = [dict(a=r["a"], t=r["t"], s11_re=r["s11_re"], s11_im=r["s11_im"], s11_db=r["s11_f0_db"],
              **({"x": r["x"]} if r.get("x") else {})) for r in old.get("runs", [])]
if cache:
    print(f"resume: {len(cache)} runs from {p_part.name}", flush=True)
s = openems_sim.make_deep_script(geo, jd, cfg, name="sim.py")
t0 = time.time()
drv = plate_opt.driver_script(jd, s, f0, pl, cache=cache, deadline=t0 + 3600 * BUDGET_H)
rc = subprocess.run([sys.executable, "-u", drv.name], cwd=jd).returncode
if rc not in (0, 3):
    sys.exit(rc)
res = json.loads((jd / "plate_opt.json").read_text())
runs = []
for r in res["runs"]:
    if r.get("cached"):
        runs.append(dict(old_runs[_key(r)], n=r["n"]))
        continue
    d = openems_sim.load_results(Path(r["dir"]) / "results.json")
    e = efficiency.dish_efficiency(d["pattern"], FD)
    s11 = 20 * np.log10(np.abs(d["s11"]) + 1e-15)
    fq = d["freq_ghz"]
    runs.append(dict(n=r["n"], a=r["a"], t=r["t"], s11_f0_db=r["s11_db"], s11_re=r["s11_re"], s11_im=r["s11_im"],
                     **({"x": r["x"]} if r.get("x") else {}),
                     freq_ghz=fq.tolist(), s11_db=s11.tolist(),
                     s11_max_02pct_db=float(s11[np.abs(fq / f0 - 1) <= 0.002].max()),
                     s11_max_1pct_db=float(s11[np.abs(fq / f0 - 1) <= 0.01].max()),
                     s11_max_2pct_db=float(s11[np.abs(fq / f0 - 1) <= 0.02].max()),
                     eta=float(e.total), Dmax_dbi=float(d["Dmax_dbi"])))
hours = old.get("hours", 0.0) + (time.time() - t0) / 3600
out = dict(kind=kind, f0_ghz=f0, wg=wg, feed_fd=FEED_FD, dish_fd=FD, cells_per_lambda=CPL, symmetry=SYM, hours=hours,
           fine_zone=openems_sim.fine_zone_of(cfg, f0), mesh=openems_sim.mesh_estimate(geo, cfg),
           standard=dict(a=std.a, thickness=std.thickness, b=std.b, corner_r=std.corner_r, circ_diam=std.circ_diam,
                         steps=STEPS, build=std.build, sections=std.sections),
           runs=runs)
p.parent.mkdir(exist_ok=True)
if not res.get("done"):
    p_part.write_text(json.dumps(out, indent=1))
    print(f"partial: {len(runs)} runs in {p_part.name}; push RUN.txt again to go on", flush=True)
else:
    out["optimised"] = dict(a=res["a"], thickness=res["thickness"], s11_f0_db=res["s11_f0_db"],
                            **({"sections": res["sections"], "freqs": res["freqs"]} if res.get("sections") else {}))
    p.write_text(json.dumps(out, indent=1))
    p_part.unlink(missing_ok=True)
for r in runs:
    print(r["n"], f"a {r['a']:.4f} t {r['t']:.4f}  S11 f0 {r['s11_f0_db']:.1f} dB  max ±1% {r['s11_max_1pct_db']:.1f} dB  "
          f"eta {100 * r['eta']:.2f} %", flush=True)
