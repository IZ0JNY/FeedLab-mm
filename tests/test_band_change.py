"""Band changes. Once a feed is being designed the band belongs to the project: a change in the sidebar is refused
and put back, with a notice and a button to start again from the guided procedure (Ivan, 2026-12-05). After that,
quick band changes (76 → 122 → 24 GHz): the λ/4 plate and the mounting follow the band shown, never the
circular-guide Ø of an earlier one ("frequency below the cutoff" at 24 GHz, Ivan 2026-12-03), and the sidebar
notice names the band shown now."""
from pathlib import Path

import pytest

from test_app_smoke import _errors, _start, isolated  # noqa: F401  (fixture)

from feedlab_core import plate


def _band(at, band):
    b = next(s for s in at.selectbox if s.label == "Banda")
    b.select(next(o for o in b.options if o.startswith(band))).run()
    assert not at.exception, _errors(at)


def _restart(at):
    next(b for b in at.button if b.label == "🧭 Riparti dalla procedura guidata").click().run()
    assert not at.exception, _errors(at)
    assert at.session_state["feed_kind"] is None


def _refused(at, band, f_now):
    _band(at, band)
    assert at.session_state["f_ghz"] == pytest.approx(f_now)
    assert at.selectbox(key="band_sel").value.startswith(f"{f_now:g}")
    assert any("Cambio banda non ammesso" in w.value and f"{f_now:g} GHz" in w.value for w in at.warning)


def test_band_locked_once_the_feed_is_chosen(isolated):  # noqa: F811
    pytest.importorskip("streamlit")
    from streamlit.testing.v1 import AppTest
    at = AppTest.from_file(str(Path(__file__).resolve().parent.parent / "feedlab_main.py"), default_timeout=900)
    at.run()
    _start(at, band="24.048", feed=None)
    _band(at, "47.088")                               # no feed yet: the band is still free
    assert at.session_state["f_ghz"] == pytest.approx(47.088)
    next(s for s in at.selectbox if s.label == "Tipo di feed").select("w2imu").run()
    _refused(at, "76.032", 47.088)
    _refused(at, "Altra frequenza", 47.088)
    _restart(at)
    _band(at, "76.032")
    assert at.session_state["f_ghz"] == pytest.approx(76.032)
    assert not any("Cambio banda non ammesso" in w.value for w in at.warning)


def _texts(at):
    return [e.value for e in at.error] + [w.value for w in at.warning]


def test_quick_band_changes(isolated):  # noqa: F811
    pytest.importorskip("streamlit")
    from streamlit.testing.v1 import AppTest
    at = AppTest.from_file(str(Path(__file__).resolve().parent.parent / "feedlab_main.py"), default_timeout=900)
    at.run()
    _start(at, band="76.032", feed="skobelev")
    at.session_state["wall"] = 2.5                    # a user edit at 76 GHz: the band notice must appear
    at.run()
    _refused(at, "122.25", 76.032)
    _restart(at)
    _band(at, "122.25")
    _band(at, "24.048")
    next(s for s in at.selectbox if s.label == "Tipo di feed").select("skobelev").run()
    msgs = _texts(at)
    assert not any("cutoff" in m for m in msgs), msgs
    rf = at.session_state["plate_rf"]
    assert abs(rf[1] - at.session_state["plate_w_dcirc_src"]) < 1e-6 and rf[1] > 7.3, rf           # 24 GHz feed Ø, above TE11 cutoff
    br = at.session_state["band_reset"]
    assert br["to"] == pytest.approx(24.048), br
    assert any("24.048" in w.value for w in at.warning if "Banda cambiata" in w.value)
    assert not any("122.25 GHz" in w.value for w in at.warning if "Banda cambiata" in w.value)
    _refused(at, "76.032", 24.048)
    _restart(at)
    _band(at, "76.032")                               # back to the band of the edits: no stale notice
    assert "band_reset" not in at.session_state or at.session_state["band_reset"] is None


def test_cutoff_message_names_guide():
    with pytest.raises(plate.CutoffError) as e:
        plate.design_plate(24.048, "WR-42", 2.5)
    t = e.value.text()
    assert "Ø2.50 mm (0.098\")" in t and "70.27 GHz" in t and "7.31 mm" in t
    assert e.value.text(imperial=True).count('0.098" (2.50 mm)') == 1
    with pytest.raises(plate.CutoffError) as e:
        plate.design_plate(10.368, "WR-42", 20.0)
    assert "WR-42" in str(e.value) and "14.05 GHz" in str(e.value)
