"""Fine mesh only in the air the field fills (mm bands, DeepConfig.fine_zone "inner") against the fine mesh through
the whole feed ("feed"), both at 100 cells/λ in the feed: same stack WR | standard plate | feed, quarter model.
Usage (from fdtd/RUN.txt):  verify_fine_zone.py pickett_potter:122.25:WR-8 [CPL]
-> fdtd/results/fine_zone_<kind>_<f>_<CPL>cpl.json (S11 sweep, complex S11 at f0, efficiency on f/D 0.6, duration)"""
import json
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import feedlab  # noqa: F401,E402  (FeedLab-core on the path, program = mm-FeedLab)
from feedlab_core import efficiency, geometry, openems_sim, plate  # noqa: E402

HERE = Path(__file__).resolve().parent
FD = 0.6
kind, f0, wg = sys.argv[1].split(":")
f0 = float(f0)
CPL = int(sys.argv[2]) if len(sys.argv) > 2 else 100
geo = geometry.build(kind, f0, fD=FD)
pl = openems_sim.plate_payload(plate.design_plate(f0, wg, 2 * geo.r_input, "V"))
out = dict(kind=kind, f0_ghz=f0, wg=wg, cells_per_lambda=CPL, r_fine=openems_sim.fine_radius(geo),
           outer_radius=geo.outer_radius, runs={})
for zone in ("inner", "feed"):
    cfg = openems_sim.DeepConfig(f_lo=0.97 * f0, f_hi=1.03 * f0, cells_per_lambda=CPL, symmetry=4, sphere=False,
                                 ff_freqs=[f0], n_freq=61, plate=pl, fine_zone=zone, label=zone)
    est = openems_sim.mesh_estimate(geo, cfg)
    print(zone, "estimate", est, flush=True)
    jd = HERE / "runs" / f"fz_{zone}_{kind}_{f0:g}"
    s = openems_sim.make_deep_script(geo, jd, cfg, name="sim.py")
    t0 = time.time()
    subprocess.run([sys.executable, "-u", s.name], cwd=jd, check=True)
    d = openems_sim.load_results(jd / "results.json")
    fq, g = d["freq_ghz"], np.asarray(d["s11"])
    i = int(np.argmin(np.abs(fq - f0)))
    s11 = 20 * np.log10(np.abs(g) + 1e-15)
    out["runs"][zone] = dict(minutes=(time.time() - t0) / 60, estimate=est, freq_ghz=fq.tolist(), s11_db=s11.tolist(),
                             s11_f0=[float(g[i].real), float(g[i].imag)], s11_f0_db=float(s11[i]),
                             eta=float(efficiency.dish_efficiency(d["pattern"], FD).total),
                             Dmax_dbi=float(d["Dmax_dbi"]))
    print(zone, f"S11 f0 {s11[i]:.2f} dB  eta {100 * out['runs'][zone]['eta']:.2f} %  "
          f"{out['runs'][zone]['minutes']:.0f} min", flush=True)
a, b = (complex(*out["runs"][z]["s11_f0"]) for z in ("inner", "feed"))
out["diff_s11_f0_db"] = float(20 * np.log10(abs(a - b) + 1e-15))   # level of the difference vector
p = HERE / "results" / f"fine_zone_{kind}_{f0:g}_{CPL}cpl.json"
p.parent.mkdir(exist_ok=True)
p.write_text(json.dumps(out, indent=1))
print("difference of the complex S11 at f0:", f"{out['diff_s11_f0_db']:.1f} dB", flush=True)
