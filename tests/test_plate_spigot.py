"""Centring step of the matching plate on the WR side (Ivan 2026-12-06, his 47 GHz plate: Ø12.70 × 0.50 on a
1.30 mm disc, window 5.54 × 3.60 R1.50 through both, 1.80 mm long): from 47 GHz, Ø = the flange's contact boss."""
import pytest

from feedlab_core import cam, flanges, plate, project


def test_only_round_flanges_from_47_ghz():
    assert not plate.spigot_allowed(10.368, "WR-90") and not plate.spigot_allowed(24.048, "WR-42")
    for f, wg in ((47.088, "WR-22"), (47.088, "WR-19"), (76.032, "WR-12"), (122.25, "WR-8"), (241.92, "WR-4")):
        assert plate.spigot_allowed(f, wg)
    assert plate.design_plate(24.048, "WR-42", 9.0, spigot_h=0.5).spigot_h == 0.0


def test_diameter_is_the_flange_boss():
    assert flanges.FLANGES["WR-22"].boss == flanges.FLANGES["WR-19"].boss == 12.70        # UG-383: 0.500"
    assert all(flanges.FLANGES[w].boss == 9.53 for w in ("WR-15", "WR-12", "WR-10", "WR-8", "WR-6", "WR-5",
                                                         "WR-4", "WR-3"))                   # UG-385/387: 0.375"


def test_ivan_47ghz_plate():
    """The formula at 47 GHz gives Ivan's plate: window ≈ 1.81 long, b ≈ 3.60, disc 1.31 with a 0.50 step."""
    p = plate.design_plate(47.088, "WR-22", 4.85, "V", 1.5, True, holes="metric", spigot_h=0.5)
    assert p.spigot_d == 12.70 and p.spigot_h == 0.5
    assert p.b == pytest.approx(3.60, abs=0.01)
    assert p.body_t == pytest.approx(p.thickness, abs=0.01) and p.pocket_depth < 0.01
    assert p.disc_t == pytest.approx(1.31, abs=0.01)
    s = plate.plate_solid(p).val()
    bb = s.BoundingBox()
    assert bb.zlen == pytest.approx(p.body_t, abs=1e-3)
    s = plate.plate_solid(plate.design_plate(47.088, "WR-22", 4.85, "V", 1.5, True, spigot_h=0.5)).val()
    no = plate.plate_solid(plate.design_plate(47.088, "WR-22", 4.85, "V", 1.5, True)).val()
    import math
    ring = math.pi / 4 * (p.outer ** 2 - p.spigot_d ** 2) * p.spigot_h        # the ring milled away round the step
    assert no.Volume() - s.Volume() == pytest.approx(ring, rel=0.02)


def test_thin_band_keeps_a_flat_disc():
    """241 GHz: λ/4 ≈ 0.37 mm, a 0.5 mm step leaves the band's thinnest disc and a feed-side pocket."""
    p = plate.design_plate(241.92, "WR-4", 0.9, "V", 0.1, True, spigot_h=0.5)
    assert p.disc_t == pytest.approx(plate.machining(241.92)["t_min"], abs=0.01)
    assert p.pocket_depth > 0.2
    assert plate.body_min(241.92, None, 0.5) == pytest.approx(p.body_t, abs=0.01)


def test_drawing_dxf_gcode(tmp_path):
    p = plate.design_plate(47.088, "WR-22", 4.85, "V", 1.5, True, holes="metric", spigot_h=0.5)
    plate.drawing_pdf(p, tmp_path / "p.pdf")
    g = cam.plate_gcode(p, "Ottone CuZn39Pb3")
    assert "CENTRING STEP D12.70 HEIGHT 0.50" in g
    assert g.index("CENTRING STEP") < g.index("SPOT DRILL")


def test_project_keys():
    S = {"wr_wg": "WR-22", "plate_w_spigot": True, "plate_w_spigot_h": 0.8}
    assert project.plate_spigot(S, 47.088) == 0.8
    assert project.plate_spigot({**S, "wr_wg": "WR-42"}, 24.048) == 0.0
    assert "plate_w_spigot" in project.INPUT_KEYS and "plate_w_spigot_h" in project.INPUT_KEYS
    assert project.joint_sig(S, 47.088)[-2:] == ["spigot", 0.8]
