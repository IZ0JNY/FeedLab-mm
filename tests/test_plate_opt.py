"""Plate and feed as ONE system (feedlab_core.plate_opt): the Newton/Broyden solver, the stand-alone openEMS driver
(run with the fake openEMS of tests/fake_openems), finding the finished job and using its plate."""
import cmath
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from feedlab_core import geometry, openems_local, openems_sim, plate, plate_opt, project

ROOT = Path(__file__).resolve().parent.parent
FAKE = Path(__file__).resolve().parent / "fake_openems"


def _stack(a, t):
    """A plate + feed whose S11 behaves like the openEMS runs (Skobelev 10 GHz, 30 c/λ): zero near a 21, t 7.3."""
    return (0.13 * cmath.exp(3.1j) + (a - 21.0) * 0.045 * cmath.exp(0.4j) + (t - 7.3) * 0.075 * cmath.exp(-1.3j)
            + 0.004 * (a - 21.0) ** 2 + 0.01j * (t - 7.3) ** 2)


def test_solve_cancels_the_reflection():
    a, t, g, hist = plate_opt.solve(_stack, 24.05, 7.52, log=lambda *x: None)
    assert 20 * cmath.log10(abs(g)).real < -40
    assert len(hist) <= 10
    assert abs(_stack(a, t) - g) < 1e-12 and 20 < a < 26 and 6 < t < 9
    assert hist[0][:2] == (24.05, 7.52)                            # run 1 = the standard plate


def test_solve_stops_at_once_when_already_matched():
    a, t, g, hist = plate_opt.solve(lambda a, t: 1e-3, 24.0, 7.5, log=lambda *x: None)
    assert len(hist) == 1 and (a, t) == (24.0, 7.5)


def test_design_plate_joint_overrides_a_and_thickness():
    std = plate.design_plate(10.368, "WR-90", 29.378, "V")
    pj = plate.design_plate(10.368, "WR-90", 29.378, "V", joint={"a": 21.03, "thickness": 7.27})
    assert std.std is None and pj.std == pytest.approx({"a": std.a, "thickness": std.thickness})
    assert (pj.a, pj.thickness, pj.b, pj.corner_r) == (21.03, 7.27, std.b, std.corner_r)
    assert pj.body_t == pytest.approx(7.27)


def test_driver_job_with_fake_openems(tmp_path, monkeypatch):
    monkeypatch.setenv("FEEDLAB_CONFIG", str(tmp_path / "cfg"))
    monkeypatch.setenv("FEEDLAB_HOME", str(tmp_path / "home"))
    geo = geometry.build("pickett_potter", 47.088, fD=0.7)
    std = plate.design_plate(47.088, "WR-22", 2 * geo.r_input, "V")
    pl = openems_sim.plate_payload(std)
    cfg = openems_sim.DeepConfig(cells_per_lambda=15, sphere=False, ff_freqs=[47.088], plate=pl)
    jd = openems_local.create_job(geo, cfg, label="pf", study="piastrina + feed", plate_opt={"body_min": 0.0})
    meta = json.loads((jd / "job.json").read_text())
    assert meta["script"] == "plate_opt.py" and meta["plate_opt"]["a0"] == pytest.approx(std.a)
    src = (jd / "plate_opt.py").read_text()
    compile(src, "plate_opt.py", "exec")
    assert "@@PARAMS@@" not in src and "@@SOLVE@@" not in src and "def solve(" in src
    env = dict(os.environ, PYTHONPATH=os.pathsep.join([str(FAKE)]), FAKE_RUN_SECONDS="0")
    r = subprocess.run([sys.executable, "-u", "plate_opt.py"], cwd=jd, capture_output=True, text=True, env=env,
                       timeout=600)
    assert r.returncode == 0, r.stdout[-3000:] + r.stderr[-3000:]
    res = plate_opt.result(jd)
    assert res and res["done"] and 1 <= len(res["runs"]) <= 10 and (jd / "results.json").exists()
    assert res["runs"][0]["a"] == pytest.approx(std.a) and res["runs"][0]["t"] == pytest.approx(std.thickness)
    # each run really used its own plate
    a_run2 = json.loads((Path(res["runs"][1]["dir"]) / "feed.json").read_text()) if \
        (Path(res["runs"][1]["dir"]) / "feed.json").exists() else None
    src2 = (Path(res["runs"][1]["dir"]) / "sim.py").read_text()
    assert f'"a": {res["runs"][1]["a"]!r}'.replace("'", "") in src2 or str(round(res["runs"][1]["a"], 6))[:6] in src2
    assert a_run2 is None or a_run2
    (jd / "runner.json").write_text(json.dumps({"state": "done"}))
    found = openems_local.plate_opt_jobs(geo.kind, 47.088, geo.params, pl)
    assert len(found) == 1 and found[0]["a"] == pytest.approx(res["a"])
    # another feed geometry or another standard plate: not this job
    assert not openems_local.plate_opt_jobs(geo.kind, 47.088, dict(geo.params, length=1.0), pl)
    assert not openems_local.plate_opt_jobs(geo.kind, 47.088, geo.params, dict(pl, a=pl["a"] + 0.1))
    # the base of the mounting (sidebar / assembly tab) does not change the RF model: still this job
    assert openems_local.plate_opt_jobs(geo.kind, 47.088, dict(geo.params, flange_diam=30.0, base_square=30.0), pl)


def test_project_uses_the_joint_plate_only_when_it_fits():
    S = {"wr_wg": "WR-90", "plate_rf": ("V", 29.378, 2.0, True), "mount_ui": {}}
    S["plate_joint"] = {"a": 21.03, "thickness": 7.27, "s11_f0_db": -45.0, "std_s11_f0_db": -22.6,
                        "sig": ["WR-90", 10.368, 29.378, 2.0, True, 0.0]}
    assert project.plate_obj(S, 10.368).a == pytest.approx(21.03)
    assert project.plate_obj(S, 10.368, standard=True).std is None
    d = project.plate_of(S, 10.368)
    assert d["sized_with_feed"]["s11_f0_db"] == -45.0 and d["standard"]["a"] > 21.03
    S["plate_w_joint"] = False                                     # switched off in the plate tab
    assert project.plate_obj(S, 10.368).std is None
    S["plate_w_joint"] = True
    S["plate_rf"] = ("V", 29.378, 1.5, True)                       # another corner radius: another plate
    assert project.plate_obj(S, 10.368).std is None
    S["plate_rf"] = ("V", 29.378, 2.0, True)
    assert project.plate_obj(S, 10.45).std is None                 # another frequency
