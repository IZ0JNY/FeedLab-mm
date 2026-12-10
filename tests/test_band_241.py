"""241 GHz band (FeedLab-mm): selectable, WR-4/WR-3 on the round UG-387 flange, tolerance and openEMS mesh."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_production import _build, _no_mount  # noqa: E402,F401  (fixture reused)

from feedlab import waveguide  # noqa: E402
from feedlab_core import drawing, flanges, geometry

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
    assert "if v <= 140" not in src and "feedlab.BAND_TEXT" in src     # the band text now lives in feedlab/__init__.py
    import feedlab
    assert feedlab.BAND_TEXT.endswith("241 GHz")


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


def test_only_w2imu_and_skobelev_at_241():
    """Ivan, 2026-12-05: «per ora a 241 GHz metti solo W2IMU e Skobelev»."""
    assert set(geometry.feeds_for(F)) == {"w2imu", "w2imu_oe2igl", "large_w2imu", "skobelev"}
    assert geometry.feeds_for(134.928) == list(geometry.FEED_TYPES)
    from feedlab_core import wizard
    assert wizard.recommend(wizard.dish_from_prime(300, 0.4), F, quick_sim=False) == []   # deep dish: none
    d = wizard.dish_from_prime(300, 0.7)
    kinds = {c.kind for c in wizard.recommend(d, F, quick_sim=False)}
    assert kinds and kinds <= set(geometry.feeds_for(F))


def test_app_feed_list_at_241(tmp_path, monkeypatch):
    from streamlit.testing.v1 import AppTest
    from test_app_smoke import ROOT, _start
    for k, v in {"FEEDLAB_CONFIG": "cfg", "FEEDLAB_HOME": "home", "FEEDLAB_DOWNLOADS": "dl"}.items():
        monkeypatch.setenv(k, str(tmp_path / v))
    monkeypatch.setenv("FEEDLAB_LANG", "it")
    monkeypatch.setenv("FEEDLAB_NO_UPDATE_CHECK", "1")
    monkeypatch.delenv("OPENEMS_INSTALL_PATH", raising=False)
    monkeypatch.chdir(ROOT)
    at = AppTest.from_file(str(ROOT / "feedlab_main.py"), default_timeout=600)
    at.run()
    _start(at, "24.048", "ve4ma")
    assert at.session_state["feed_kind"] == "ve4ma"
    b = next(s for s in at.selectbox if s.label == "Banda")
    b.select(next(o for o in b.options if o.startswith("241.92"))).run()
    assert not at.exception
    assert at.session_state["f_ghz"] == 24.048                          # band locked with a feed (Ivan, 2026-12-05)
    next(b_ for b_ in at.button if b_.label == "🧭 Riparti dalla procedura guidata").click().run()
    b = next(s for s in at.selectbox if s.label == "Banda")
    b.select(next(o for o in b.options if o.startswith("241.92"))).run()
    assert not at.exception
    assert at.session_state["feed_kind"] is None
    feeds = next(s for s in at.selectbox if s.label == "Tipo di feed")
    # the designed feeds of 241 GHz, plus «Feed importato da file STEP» (the user's own file, offered on every band)
    assert set(feeds.options) == {geometry.FEED_TYPES[k] for k in geometry.feeds_for(F)} | {geometry.feed_name("step_import")}


def test_band_menu_order():
    """Ivan, 2026-12-05: all bands in frequency order, 10 GHz first as «10.368 GHz (3 cm)» like the others."""
    src = (Path(__file__).resolve().parent.parent / "feedlab" / "app.py").read_text(encoding="utf-8")
    order = [v for _, v in sorted(waveguide.HAM_BANDS_GHZ.items(), key=lambda kv: kv[1])]
    assert order[0] == 10.368 and order[1] == 24.048 and order[-1] == F
    assert "not mm-band" not in src
