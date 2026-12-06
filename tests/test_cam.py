"""Workshop files (feedlab_core.cam): DXF readable and in mm, G-code that stays inside the part, advice per band."""
import io
import math
import re

import pytest

from feedlab_core import cam, geometry, i18n, plate

ezdxf = pytest.importorskip("ezdxf")
MAT = "Ottone CuZn39Pb3"

CASES = [("w2imu", 10.368, "WR-90"), ("ve4ma", 24.048, "WR-42"), ("pickett_potter", 47.088, "WR-19"),
         ("chaparral", 47.088, "WR-19"), ("skobelev", 76.032, "WR-12"), ("iz0jny", 76.032, "WR-12"),
         ("axial_corrugated", 24.048, "WR-42"), ("skobelev", 122.25, "WR-8"), ("w2imu", 134.928, "WR-8")]


def _feed(kind, f):
    return geometry.build(kind, f, fD=0.6 if kind == "w2imu" else 0.4)


def _plate(f, wg, geo, **kw):
    return plate.design_plate(f, wg, 2 * geo.r_input, "V", holes="metric", **kw)


def _moves(gcode):
    """[(cmd, {axis: value})] of the motion lines."""
    out = []
    for line in gcode.splitlines():
        line = re.sub(r"\(.*?\)", "", line).strip()
        m = re.match(r"(G0[0-3])\b(.*)", line.replace("G42 ", "").replace("G41 ", "").replace("G40 ", ""))
        if m:
            out.append((m.group(1), {k: float(v) for k, v in re.findall(r"([XYZIJU])(-?[\d.]+)", m.group(2))}))
    return out


@pytest.mark.parametrize("kind,f,wg", CASES)
def test_dxf_files_open_in_mm(kind, f, wg):
    geo = _feed(kind, f)
    p = _plate(f, wg, geo)
    for data in (cam.feed_dxf(geo, kind), cam.plate_dxf(p, kind)):
        doc = ezdxf.read(io.StringIO(data.decode("ascii")))
        assert doc.units == ezdxf.units.MM
        assert len(doc.modelspace()) > 3
    doc = ezdxf.read(io.StringIO(cam.feed_dxf(geo).decode()))
    sec = doc.modelspace().query('LWPOLYLINE[layer=="SECTION"]')
    assert len(sec) == len(geo.polygons)
    zmax = max(v[0] for e in sec for v in e.get_points())
    assert zmax == pytest.approx(geo.z_aperture, abs=1e-6)


@pytest.mark.parametrize("kind,f,wg", CASES)
def test_lathe_gcode_never_cuts_into_the_metal(kind, f, wg):
    """Every point of the OD path is on or outside the metal, every point of the bore path on or inside it."""
    geo = _feed(kind, f)
    lp = cam.lathe_profile(geo)
    L = lp.z_len
    g = cam.feed_gcode(geo, MAT, kind)
    assert g.startswith("%") and g.rstrip().endswith("%") and "M30" in g
    assert all(ord(c) < 128 for c in g)
    def ok(z, r, outside):
        """the tool point is clear of the metal on at least one side of z (a point on a shoulder face is fine)"""
        for zz in (z - 1e-4, z + 1e-4):
            if not 0 < zz < L:
                return True
            sec = cam._section(geo.polygons, zz)
            if not sec or (r >= sec[-1][1] - 1e-3 if outside else r <= sec[0][0] + 1e-3):
                return True
        return False

    for part, outside in ((g.split("(OP2")[0], True), (g.split("(OP2")[1], False)):
        prev = None
        for cmd, a in _moves(part):
            if cmd != "G01" or "X" not in a or "Z" not in a:
                prev = None if cmd == "G00" else prev
                continue
            cur = (a["Z"] + L, a["X"] / 2)
            if prev is not None:
                for t in (0.01, 0.25, 0.5, 0.75, 0.99):
                    z, r = prev[0] + t * (cur[0] - prev[0]), prev[1] + t * (cur[1] - prev[1])
                    assert ok(z, r, outside), (kind, f, outside, z, r)
            prev = cur


def test_choke_and_corrugations_are_listed_for_a_grooving_tool():
    lp = cam.lathe_profile(_feed("chaparral", 47.088))
    assert sum(e[0] == "face_groove" for e in lp.extra) == 3
    lp = cam.lathe_profile(_feed("axial_corrugated", 24.048))
    assert sum(e[0] == "face_groove" for e in lp.extra) >= 6
    lp = cam.lathe_profile(_feed("w2imu", 10.368))
    assert not [e for e in lp.extra if e[0] == "face_groove"]


@pytest.mark.parametrize("kind,f,wg", CASES)
def test_plate_gcode_window_stays_inside_the_window(kind, f, wg):
    geo = _feed(kind, f)
    p = _plate(f, wg, geo)
    D = cam.end_mill_for(p)
    assert D <= 2 * p.corner_r + 1e-9
    g = cam.plate_gcode(p, MAT, kind)
    assert all(ord(c) < 128 for c in g)
    win = g.split("LAMBDA/4 WINDOW)")[1].split("OUTLINE")[0]
    ha, hb = p.a / 2 - D / 2, p.b / 2 - D / 2
    x = y = 0.0
    for cmd, a in _moves(win):
        if cmd in ("G02", "G03"):
            cx, cy = x + a.get("I", 0), y + a.get("J", 0)
            r0, r1 = math.hypot(x - cx, y - cy), math.hypot(a["X"] - cx, a["Y"] - cy)
            assert r0 == pytest.approx(r1, abs=2e-4)           # arc end on its circle
        x, y = a.get("X", x), a.get("Y", y)
        assert abs(x) <= ha + 2e-4 and abs(y) <= hb + 2e-4, (x, y, ha, hb)
    zs = [a["Z"] for c, a in _moves(win) if "Z" in a and c == "G01"]
    assert min(zs) == pytest.approx(-(p.thickness + (0.05 if p.pocket_depth <= 0.01 else 0)), abs=1e-3)


def test_plate_gcode_square_outline_arcs_close():
    geo = _feed("w2imu", 10.368)
    p = _plate(10.368, "WR-90", geo, outer_r=2.0)
    g = cam.plate_gcode(p, MAT)
    out = g.split("OUTLINE")[1]
    x = y = 0.0
    n = 0
    for cmd, a in _moves(out):
        if cmd == "G02":
            cx, cy = x + a.get("I", 0), y + a.get("J", 0)
            assert math.hypot(x - cx, y - cy) == pytest.approx(math.hypot(a.get("X", x) - cx, a.get("Y", y) - cy), abs=2e-4)
            n += 1
        x, y = a.get("X", x), a.get("Y", y)
    assert n >= 4


def test_holes_drilled_where_the_flange_wants_them():
    geo = _feed("skobelev", 122.25)
    p = _plate(122.25, "WR-8", geo)
    g = cam.plate_gcode(p, MAT)
    for h in p.mount.plate_holes:
        assert f"X{cam._n(h.x)} Y{cam._n(h.y)}" in g
    assert "INCH" not in g and "IN]" in g                    # mm and inch only on the holes


def test_advice_per_band(monkeypatch):
    from feedlab_core import drawing
    monkeypatch.setitem(drawing.TOLERANCE, "general", None)       # the app tests may have set one
    lo = cam.advice(_feed("w2imu", 10.368), None, MAT, 10.368)
    hi = cam.advice(_feed("skobelev", 122.25), _plate(122.25, "WR-8", _feed("skobelev", 122.25)), MAT, 122.25)
    txt_lo = " ".join(" ".join(a.lines) for a in lo)
    txt_hi = " ".join(" ".join(a.lines) for a in hi)
    assert "± 0.1 mm" in txt_lo and "± 0.01 mm" in txt_hi
    assert cam.nose_radius(10.368) == 0.4 and cam.nose_radius(241.92) == 0.02
    assert cam.ra_target(241.92, 5.8e7) < cam.ra_target(10.368, 5.8e7)
    assert "diamante" in txt_hi
    assert "Fresa a candela" in txt_hi


def test_advice_texts_are_english_in_english():
    from test_language_consistency import IT_WORDS, _rx, _strip
    geo = _feed("chaparral", 47.088)
    p = _plate(47.088, "WR-19", geo)
    i18n.set_lang("en")
    try:
        items = cam.advice(geo, p, MAT, 47.088)
        files = cam.package(geo, p, MAT, 47.088, "feed", "plate", "Chaparral")
    finally:
        i18n.set_lang("it")
    rx = _rx(IT_WORDS)
    for a in items:
        for t in [a.title] + a.lines:
            t = t.replace(MAT, "")
            assert not rx.search(_strip(t)), t
    assert set(files) == {"feed_lathe.dxf", "feed_lathe.nc", "plate_mill.dxf", "plate_mill.nc", "feed_cnc_advice.txt"}
    for n in ("feed_lathe.nc", "plate_mill.nc"):
        assert not rx.search(files[n].decode().lower().replace(MAT.lower(), "")), n


def test_stepped_plate_sections_are_read():
    """A plate with p.sections (stepped transformer) gets one window per step; two_sides splits them."""
    geo = _feed("pickett_potter", 47.088)
    p = _plate(47.088, "WR-19", geo)
    p.sections = [dict(a=p.a, b=p.b, r=p.corner_r, t=p.thickness / 2), dict(a=p.a * 0.9, b=p.b * 0.9, r=p.corner_r, t=p.thickness / 2)]
    assert [w["side"] for w in cam.windows(p)] == ["wr", "wr"]
    p.build = "two_sides"
    assert [w["side"] for w in cam.windows(p)] == ["wr", "feed"]
    g = cam.plate_gcode(p, MAT)
    assert "SET-UP 2" in g and "FEED-SIDE WINDOWS" in g
    doc = ezdxf.read(io.StringIO(cam.plate_dxf(p).decode()))
    assert len(doc.modelspace().query('LWPOLYLINE[layer=="WINDOW_FEED_SIDE"]')) == 1


def test_rectangular_horn_has_only_plate_files():
    rg = geometry.build_rect_kind("pyramidal", 24.048, 0.4, "WR-42") if "pyramidal" in geometry.RECT_KINDS else None
    files = cam.package(rg if rg is not None and getattr(rg, "polygons", None) else None,
                        _plate(24.048, "WR-42", _feed("ve4ma", 24.048)), MAT, 24.048, "f", "p")
    assert not any(n.startswith("f_lathe") for n in files)
    assert "p_mill.nc" in files


def test_stacked_plate_gets_one_program_and_view_per_plate():
    geo = _feed("pickett_potter", 47.088)
    p = _plate(47.088, "WR-19", geo)
    p.sections = [dict(a=p.a, b=p.b, r=p.corner_r, t=1.0), dict(a=p.a * 0.95, b=p.b * 0.95, r=p.corner_r, t=1.1),
                  dict(a=p.a * 0.9, b=p.b * 0.9, r=p.corner_r, t=1.2)]
    p.build = "stack"
    g = cam.plate_gcode(p, MAT)
    assert g.count("M30") == 3 and "O2001" in g and "O2003" in g and "PLATE 3 OF 3" in g
    doc = ezdxf.read(io.StringIO(cam.plate_dxf(p).decode()))
    assert len(doc.modelspace().query('LWPOLYLINE[layer=="WINDOW_WR_SIDE"]')) == 3
