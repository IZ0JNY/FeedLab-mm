"""Scripts for other simulators: stand-alone openEMS script and CST Studio Suite VBA macro."""
import io
import os
import re
import subprocess
import sys
import zipfile
from pathlib import Path

import pytest

from feedlab_core import geometry, sim_export

FAKE = Path(__file__).resolve().parent / "fake_openems"
KINDS = ["w2imu", "pickett_potter", "ve4ma", "chaparral", "conical", "axial_corrugated", "iz0jny"]


def _geo(kind, f=10.368):
    return geometry.build(kind, f, fD=0.6)


def test_openems_zip_runs_without_feedlab(tmp_path):
    """the exported script needs only openEMS (here the fake bindings), not FeedLab"""
    z = zipfile.ZipFile(io.BytesIO(sim_export.openems_zip(_geo("w2imu"), band_pct=5, cells_per_lambda=12, n_ff=3)))
    names = z.namelist()
    script = [n for n in names if n.startswith("sim_") and n.endswith(".py")]
    assert script and "feed.json" in names and "LEGGIMI_README.txt" in names
    z.extractall(tmp_path)
    env = {k: v for k, v in os.environ.items() if k != "PYTHONPATH"}
    env.update(PYTHONPATH=str(FAKE), FEEDLAB_HOME=str(tmp_path / "h"), FAKE_PC_MM="2.5")
    r = subprocess.run([sys.executable, "-u", script[0]], cwd=tmp_path, env=env,
                       capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, r.stdout + r.stderr
    assert (tmp_path / "results.json").exists()


@pytest.mark.parametrize("sym", [1, 2, 4])
def test_openems_zip_with_plate_and_wr(tmp_path, sym):
    """whole stack WR | λ/4 plate | feed: rectangular TE10 port in the WR (TE01 in openEMS axes, E along x),
    plate box and the λ/4 aperture cut out; the guide in front of the port is long enough"""
    import json
    from feedlab_core import openems_sim, plate
    geo = geometry.build("skobelev", 10.368, fD=0.6)
    pl = openems_sim.plate_payload(plate.design_plate(10.368, "WR-90", 2 * geo.r_input, "V"))
    assert pl["wg"] == "WR-90" and pl["wr_a"] == pytest.approx(22.86) and 0 < pl["thickness"] <= pl["body_t"]
    z = zipfile.ZipFile(io.BytesIO(sim_export.openems_zip(geo, band_pct=5, cells_per_lambda=12, n_ff=1, plate=pl)))
    assert "WR-90" in z.read("LEGGIMI_README.txt").decode()
    z.extractall(tmp_path)
    script = next(n for n in z.namelist() if n.startswith("sim_"))
    cfg = json.loads((tmp_path / "feed.json").read_text())["config"]
    cfg["symmetry"] = sym
    src = (tmp_path / script).read_text(encoding="utf-8")
    (tmp_path / script).write_text(src.replace('"symmetry": 1', f'"symmetry": {sym}'), encoding="utf-8")
    env = {k: v for k, v in os.environ.items() if k != "PYTHONPATH"}
    env.update(PYTHONPATH=str(FAKE), FEEDLAB_HOME=str(tmp_path / "h"), FAKE_PC_MM="2.5")
    r = subprocess.run([sys.executable, "-u", script], cwd=tmp_path, env=env, capture_output=True, text=True,
                       timeout=120)
    assert r.returncode == 0, r.stdout + r.stderr
    res = json.loads((tmp_path / "results.json").read_text())
    assert res["config"]["plate"]["wg"] == "WR-90" and res["config"]["symmetry"] == sym
    # the estimate grows with the plate and the longer guide behind it
    c0 = openems_sim.DeepConfig(f_lo=10.0, f_hi=10.7, cells_per_lambda=40)
    c1 = openems_sim.DeepConfig(f_lo=10.0, f_hi=10.7, cells_per_lambda=40, plate=pl)
    assert openems_sim.mesh_estimate(geo, c1)["cells"] > openems_sim.mesh_estimate(geo, c0)["cells"]


def _blocks(macro):
    """the command blocks the macro adds to the History List: (caption, VBA lines)"""
    out, cur = [], []
    for ln in macro.splitlines():
        ln = ln.strip()
        m = re.fullmatch(r'sCmd = sCmd & "(.*)" & vbLf', ln)
        if m:
            body = m.group(1)
            assert '"' not in body.replace('""', ""), ln          # every quote doubled inside the VBA string
            cur.append(body.replace('""', '"'))
        elif ln.startswith("AddToHistory"):
            out.append((re.match(r'AddToHistory "([^"]*)", sCmd', ln).group(1), cur))
            cur = []
    return out


@pytest.mark.parametrize("kind", KINDS)
def test_cst_macro_structure(kind):
    geo = _geo(kind)
    m = sim_export.cst_macro(geo, band_pct=10, cells_per_lambda=20, n_ff=3)
    m.encode("ascii")
    assert "Sub Main ()" in m and m.rstrip().endswith("End Sub")
    blocks = _blocks(m)
    caps = [c for c, _ in blocks]
    assert len(caps) == len(set(caps))                             # History List captions are unique
    for _, lines in blocks:
        assert sum(x.startswith("With ") for x in lines) == sum(x == "End With" for x in lines)
        for x in lines:
            assert not re.search(r'"\d+,\d+"', x)                  # decimal point, never comma
    rot = [ls for c, ls in blocks if c.startswith("define rotate")]
    assert len(rot) == 1 + len(geo.polygons)
    for ls in rot:
        pts = [tuple(map(float, re.findall(r'"([-\d.]+)"', x))) for x in ls if x.strip().startswith((".Point", ".LineTo"))]
        assert len(pts) >= 4 and pts[0] == pts[-1]                 # closed profile
        assert all(a != b for a, b in zip(pts, pts[1:]))           # no zero-length edge
        assert min(p[0] for p in pts) >= 0                         # r >= 0: right of the axis
    assert sum(c.startswith("boolean add") for c in caps) == len(geo.polygons)
    port = dict(blocks)["define port: 1"]
    assert any("zmin" in x for x in port)
    ff = [c for c in caps if c.startswith("define farfield monitor")]
    assert len(ff) == 3 and any("f=10.368" in c for c in ff)
    fr = dict(blocks)["define frequency range"][0]
    lo, hi = map(float, re.findall(r'"([\d.]+)"', fr))
    assert lo == pytest.approx(10.368 * 0.9, rel=1e-5) and hi == pytest.approx(10.368 * 1.1, rel=1e-5)


def test_cst_zip_contents():
    z = zipfile.ZipFile(io.BytesIO(sim_export.cst_zip(_geo("axial_corrugated"), name="mio_feed")))
    assert set(z.namelist()) == {"mio_feed.bas", "mio_feed_assieme_assembly.stp", "PORTA_PORT.txt",
                                 "LEGGIMI_README.txt", "feed.json", "stl/feed.stl", "stl/input_guide.stl"}


def _plate_pl(geo, f=10.368, wg="WR-90"):
    from feedlab_core import openems_sim, plate
    return openems_sim.plate_payload(plate.design_plate(f, wg, 2 * geo.r_input, "V"))


def test_cst_boundary_keeps_port_on_zmin():
    """Zmin plain "open": with "expanded open" CST added space behind the guide and moved the port off it"""
    b = dict(_blocks(sim_export.cst_macro(_geo("pickett_potter"))))["define boundaries"]
    assert any(x.strip() == '.Zmin "open"' for x in b) and not any('Zmin "expanded open"' in x for x in b)


def test_cst_macro_with_plate_and_wr():
    """whole stack WR | λ/4 plate | feed: plate, WR flange and walls, window cut, TE10 port at the guide's back"""
    geo = _geo("pickett_potter")
    pl = _plate_pl(geo)
    m = sim_export.cst_macro(geo, cells_per_lambda=20, plate=pl)
    m.encode("ascii")
    blocks = _blocks(m)
    caps = [c for c, _ in blocks]
    assert len(caps) == len(set(caps))
    for _, lines in blocks:
        assert sum(x.startswith("With ") for x in lines) == sum(x == "End With" for x in lines)
    assert not any("input_guide" in c for c in caps)
    assert any(c.endswith("plate:plate") for c in caps) and any("wr_guide:walls" in c for c in caps)
    assert any(c.startswith("boolean subtract shapes: plate:plate, plate:window_1") for c in caps)
    lay = sim_export.stack_layout(geo, pl)
    port = dict(blocks)["define port: 1"]
    x = [float(v) for v in re.findall(r'"([-\d.]+)"', next(s for s in port if ".Xrange" in s))]
    y = [float(v) for v in re.findall(r'"([-\d.]+)"', next(s for s in port if ".Yrange" in s))]
    zr = [float(v) for v in re.findall(r'"([-\d.]+)"', next(s for s in port if ".Zrange" in s))]
    assert x[1] - x[0] == pytest.approx(pl["wr_b"]) and y[1] - y[0] == pytest.approx(pl["wr_a"])   # E along x
    assert zr[0] == zr[1] == pytest.approx(lay["port"]["z"], abs=1e-5) and zr[0] < -pl["body_t"] - pl["flange_t"]
    walls = dict(blocks)["define brick: wr_guide:walls"]
    zw = [float(v) for v in re.findall(r'"([-\d.]+)"', next(s for s in walls if ".Zrange" in s))]
    assert zw[0] == pytest.approx(zr[0], abs=1e-5)                 # the guide starts on the port plane (zmin)


def test_stack_layout_windows_fill_the_plate():
    geo = geometry.build("skobelev", 47.088, fD=0.6)
    from feedlab_core import openems_sim, plate
    p = plate.design_plate(47.088, "WR-22", 2 * geo.r_input, "V", steps=2)
    pl = openems_sim.plate_payload(p)
    lay = sim_export.stack_layout(geo, pl)["plate"]
    w = lay["windows"]
    assert len(w) == 2 and w[0]["z0"] == pytest.approx(-lay["T"])
    assert w[-1]["z1"] == pytest.approx(-(lay["T"] - lay["t_ap"]))
    assert all(a["z1"] == pytest.approx(b["z0"]) for a, b in zip(w, w[1:]))


def test_assembly_step_parts_and_port_txt():
    geo = _geo("pickett_potter")
    pl = _plate_pl(geo)
    dish = {"D_mm": 600.0, "fD": 0.6, "z_focus": float(geo.z_aperture) + 3.0}
    b = sim_export.assembly_step(geo, pl, dish)
    names = set(re.findall(rb"PRODUCT\('([^']*)'", b))
    assert {b"feed", b"matching_plate", b"wr_guide", b"port", b"dish"} <= names
    parts = sim_export.assembly_parts(geo, pl, dish)
    bb = parts["dish"].val().BoundingBox()
    assert bb.xlen == pytest.approx(600.0 + 0.0, abs=0.5)
    assert bb.zmax == pytest.approx(dish["z_focus"] + 360.0 + sim_export.stack_layout(geo, pl, dish)["dish"]["t"], abs=0.01)
    pb = parts["port"].val().BoundingBox()
    assert pb.zlen == pytest.approx(0.0, abs=1e-6) and pb.xlen == pytest.approx(pl["wr_b"], abs=1e-3)
    gb = parts["wr_guide"].val().BoundingBox()
    assert gb.zmin == pytest.approx(pb.zmin, abs=1e-6) and gb.zmax == pytest.approx(-pl["body_t"], abs=1e-6)
    t = sim_export.port_txt(geo, pl, dish)
    assert "TE10" in t and "Integral Equation" in t and "z = 0" in t
    t0 = sim_export.port_txt(geo)
    assert "TE11" in t0 and "dish" not in t0


def test_cst_zip_with_plate_and_dish():
    geo = _geo("w2imu")
    pl = _plate_pl(geo)
    z = zipfile.ZipFile(io.BytesIO(sim_export.cst_zip(geo, plate=pl, name="x",
                                                      dish={"D_mm": 900.0, "fD": 0.45, "z_focus": 30.0})))
    rd = z.read("LEGGIMI_README.txt").decode()
    assert "WR-90" in rd and "Integral Equation" in rd
    m = z.read("x.bas").decode()
    assert "define rotate: dish:reflector" in m
    stl = {n for n in z.namelist() if n.startswith("stl/")}
    assert stl == {"stl/feed.stl", "stl/matching_plate.stl", "stl/wr_guide.stl", "stl/dish.stl"}   # FEKO: no port sheet


def test_rect_horn_refused():
    g = geometry.build_rect(10.368, 0.6, "WR-90")
    assert not sim_export.supported(g)
    with pytest.raises(ValueError):
        sim_export.cst_macro(g)
    with pytest.raises(ValueError):
        sim_export.openems_zip(g)
