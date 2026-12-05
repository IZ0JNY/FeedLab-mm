"""Whole stack WR-90 | λ/4 matching plate | Skobelev horn at 10.368 GHz, 100 cells/λ, against the horn alone
(circular TE11 port): S11 seen from the WR and dish efficiency (f/D 0.6) -> fdtd/results/plate_verify_100cpl.json.
Checks the openEMS model of FeedLab's 'Include λ/4 plate + WR waveguide' option (0.4.34).
PLATE_SYM=4 (default): quarter model, the same for both runs, so the comparison is like for like."""
import json
import os
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import feedlab  # noqa: F401,E402  (FeedLab-core on the path, program = mm-FeedLab)
from feedlab_core import plate  # noqa: E402
from feedlab_core import efficiency, geometry, openems_sim

HERE = Path(__file__).resolve().parent
F0, FD = 10.368, 0.6
SYM = int(os.environ.get("PLATE_SYM", "4"))
CPL = int(os.environ.get("PLATE_CPL", "100"))
geo = geometry.build("skobelev", F0, fD=FD)
pl = openems_sim.plate_payload(plate.design_plate(F0, "WR-90", 2 * geo.r_input, "V"))
out_p = HERE / "results" / "plate_verify_100cpl.json"
out = json.loads(out_p.read_text()) if out_p.exists() else {}
for tag, p in (("plate_wr90", pl), ("horn_only", {})):
    cfg = openems_sim.DeepConfig(f_lo=0.95 * F0, f_hi=1.05 * F0, cells_per_lambda=CPL, symmetry=SYM, sphere=False,
                                 ff_freqs=[F0], n_freq=41, plate=p, label=tag)
    print(tag, "estimate", openems_sim.mesh_estimate(geo, cfg), flush=True)
    d = HERE / "runs" / f"{tag}_{CPL}cpl_sym{SYM}"
    d.mkdir(parents=True, exist_ok=True)
    s = openems_sim.make_deep_script(geo, d, cfg, name="sim.py")
    t0 = time.time()
    with open(d / "sim.log", "w") as fh:
        subprocess.run([sys.executable, "-u", s.name], cwd=d, stdout=fh, stderr=subprocess.STDOUT, check=True)
    r = openems_sim.load_results(d / "results.json")
    e = efficiency.dish_efficiency(r["pattern"], FD)
    import numpy as np
    s11 = 20 * np.log10(np.abs(r["s11"]) + 1e-15)
    out[f"{tag} {CPL}cpl sym{SYM}"] = dict(minutes=(time.time() - t0) / 60, freq_ghz=r["freq_ghz"].tolist(), s11_db=s11.tolist(),
                                  s11_f0_db=float(np.interp(F0, r["freq_ghz"], s11)), s11_max_db=float(s11.max()),
                                  eta=float(e.total), spillover=float(e.spillover), illumination=float(e.illumination),
                                  Dmax_dbi=float(r["Dmax_dbi"]), plate=p)
    out_p.parent.mkdir(exist_ok=True)
    out_p.write_text(json.dumps(out, indent=1, default=float))
    print(tag, {k: v for k, v in out[f"{tag} {CPL}cpl sym{SYM}"].items() if k not in ("freq_ghz", "s11_db", "plate")}, flush=True)
