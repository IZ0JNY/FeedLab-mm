"""241 GHz band (FeedLab-mm): selectable, WR-4/WR-3 on the round UG-387 flange, tolerance and openEMS mesh."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_production import _build, _no_mount  # noqa: E402,F401  (fixture reused)

from feedlab import drawing, flanges, geometry, waveguide  # noqa: E402

F = 241.92


def test_band_and_guides():
    assert waveguide.HAM_BANDS_GHZ["1.2mm"] == F and geometry.band_label(F) == "241"
    assert waveguide.suggest_rect_wg(F) == ["WR-4", "WR-3"]
    for wg in ("WR-4", "WR-3"):
        fl = flanges.FLANGES[wg]
        assert fl.shape == "round" and fl.name.startswith("UG-387")      # round MIL flanges from 47 GHz (Ivan)
        assert waveguide.RECT_WG[wg].fc_te10_ghz < F


def test_band_selectable_in_app():
    src = (Path(__file__).resolve().parent.parent / "feedlab" / "app.py").read_text(encoding="utf-8")
    assert "if v <= 140" not in src and "10–241 GHz" in src


def test_tolerance_241():
    assert drawing.tolerance_mm(F) == 0.005 and drawing.tolerance_mm(134.928) == 0.01


@pytest.mark.parametrize("kind", ["ve4ma", "chaparral"])
def test_choke_rings_follow_the_lengthened_input(kind):
    """At 241 GHz the base is longer than the whole choke feed: the input guide is lengthened and the rings must move
    with the horn, open at the front (they were left buried in the base)."""
    _, g = _build(kind, F, "WR-4", "round_guide_side")
    assert any("allungata" in n for n in g.notes)
    z_end = g.profile[-1][0]
    assert len(g.polygons) > 1
    for poly in g.polygons[1:]:                     # wall first, then the ring cups ((r, z) points)
        z_open = max(z for _, z in poly)
        assert z_end - 0.5 < z_open <= z_end + 1e-9, (z_open, z_end)
