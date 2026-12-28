# SPDX-License-Identifier: GPL-3.0-or-later
"""Adapter ring of mm-FeedLab: seat on the right cylindrical stretch, suggested height, standard collars."""
import pytest

from feedlab import lnb_ring_tab as P
from feedlab_core import geometry


def test_dual_flare_ring_goes_on_the_body_not_on_the_short_neck():
    g = geometry.build("iz0jny", 24.048, fD=0.55)
    ss = P.seats(g, 299.792458 / 24.048)
    nk = ss[P.best_seat(ss)]
    assert nk.d > 20                                     # the body, not the 2–3 mm neck Ø 13.47
    h = P.suggested_height(nk)
    assert 10 <= h <= P.free_len(nk)
    r = P.design(nk, 40, h)
    assert not [w for w in r.warnings if w[0] == "too_tall_free"] and r.screw
    assert r.z + r.height <= g.z_aperture - 299.792458 / 24.048 + 1e-6      # mouth kept clear


@pytest.mark.parametrize("kind,f", [("w2imu", 10.368), ("chaparral", 24.048)])
def test_long_neck_keeps_the_neck_and_height_capped(kind, f):
    g = geometry.build(kind, f, fD=0.6)
    ss = P.seats(g, 299.792458 / f)
    nk = ss[P.best_seat(ss)]
    assert nk.d == min(s.d for s in ss)
    assert P.suggested_height(nk) <= P.H_MAX_SUGGEST


def test_too_tall_warns():
    g = geometry.build("w2imu", 24.048, fD=0.6)
    nk = P.seats(g, 12.5)[0]
    r = P.design(nk, 40, P.free_len(nk) + 10)
    assert r.warnings[0][0] == "too_tall_free"
    assert "Make it" in P.text("too_tall_free", "en", **r.warnings[0][1])


def test_screw_choice_suggested_and_wall_warning():
    nk = P.L.Neck(d=26.19, z0=0.0, z1=60.0, free=[(0.0, 60.0)])          # body Ø 26.19 in a 40 mm collar: 6.9 mm wall
    k = P.suggested_screw(nk.d, 40)
    assert P.SCREW_CHOICES[k] == ("M2", False)
    r = P.design(nk, 40, 20)                                            # suggested: M2 into the plastic
    assert r.screw == "M2" and not r.nut and r.screw_len
    r = P.design(nk, 40, 20, 0)                                         # M3 + nut: does not fit, says what is missing
    assert r.screw is None and r.warnings[-1][0] == "screw_wall_nut"
    kw = r.warnings[-1][1]
    assert abs(kw["n"] - 9.1) < 0.05 and abs(kw["d"] - 44.4) < 0.05
    assert "44.4" in P.text("screw_wall_nut", "en", **kw)
    r = P.design(nk, 46, 20, 0)                                         # larger collar: M3 + nut
    assert r.screw == "M3" and r.nut
    assert P.SCREW_CHOICES[P.suggested_screw(nk.d, 46)] == ("M3", True)


def test_screw_choice_raises_the_height():
    nk = P.L.Neck(d=10.0, z0=0.0, z1=60.0, free=[(0.0, 60.0)])
    r = P.design(nk, 40, 5, 0)
    assert r.screw == "M3" and r.height >= P.wall_need("M3", True)


@pytest.mark.parametrize("k", [0, 1, 2])
def test_screw_choice_cad(k, tmp_path):
    pytest.importorskip("cadquery")
    nk = P.L.Neck(d=20.0, z0=0.0, z1=60.0, free=[(0.0, 60.0)])
    r = P.design(nk, 40, 15, k)
    assert r.screw == P.SCREW_CHOICES[k][0]
    assert P.L.export_step(r, tmp_path / "r.step").stat().st_size > 1000
