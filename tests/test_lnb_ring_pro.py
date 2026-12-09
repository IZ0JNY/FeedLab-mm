# SPDX-License-Identifier: GPL-3.0-or-later
"""PRO adapter ring: seat on the right cylindrical stretch, suggested height, standard collars."""
import pytest

from feedlab import lnb_ring_pro as P
from feedlab_core import geometry


def test_dual_flare_ring_goes_on_the_body_not_on_the_short_neck():
    g = geometry.build("iz0jny", 24.048, fD=0.55)
    ss = P.seats(g, 299.792458 / 24.048)
    nk = ss[P.best_seat(ss)]
    assert nk.d > 20                                     # the body, not the 2–3 mm neck Ø 13.47
    h = P.suggested_height(nk)
    assert 10 <= h <= P.free_len(nk)
    r = P.design(nk, 40, h)
    assert not [w for w in r.warnings if w[0] == "too_tall_pro"] and r.screw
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
    assert r.warnings[0][0] == "too_tall_pro"
    assert "Make it" in P.text("too_tall_pro", "en", **r.warnings[0][1])
