"""Quick band changes (76 → 122 → 24 GHz): the program starts again from the guided procedure, and the λ/4 plate
and the mounting follow the band shown, never the circular-guide Ø of an earlier one ("frequency below the cutoff"
at 24 GHz, Ivan 2026-12-03)."""
from pathlib import Path

import pytest

from test_app_smoke import _errors, _start, isolated  # noqa: F401  (fixture)

from feedlab_core import plate


def _band(at, band):
    b = next(s for s in at.selectbox if s.label == "Banda")
    b.select(next(o for o in b.options if o.startswith(band))).run()
    assert not at.exception, _errors(at)


def _texts(at):
    return [e.value for e in at.error] + [w.value for w in at.warning]


def test_quick_band_changes(isolated):  # noqa: F811
    """A band change starts again from the guided procedure (Ivan, 2026-12-05): the feed and the candidates of the
    old band are dropped, the sidebar says so until a feed is chosen, and the feed then chosen at 24 GHz gets the
    plate and mounting of 24 GHz."""
    pytest.importorskip("streamlit")
    from streamlit.testing.v1 import AppTest
    at = AppTest.from_file(str(Path(__file__).resolve().parent.parent / "feedlab_main.py"), default_timeout=900)
    at.run()
    _start(at, band="76.032", feed="skobelev")
    at.session_state["wall"] = 2.5                    # a user edit at 76 GHz
    at.session_state["cands"] = ["old"]               # candidates found for 76 GHz
    at.run()
    assert "wizard_restart" not in at.session_state   # choosing the first band is not a change
    _band(at, "122.25")
    tok = at.session_state["wizard_restart"]
    _band(at, "24.048")
    assert at.session_state["feed_kind"] is None and at.session_state["cands"] is None
    assert at.session_state["wizard_restart"] != tok  # every change sends the page back to the guided procedure
    assert at.session_state["dish"] is not None and at.session_state["material_sel"]   # dish and material stay
    w = [w.value for w in at.warning if "Banda cambiata" in w.value]
    assert len(w) == 1 and "a 24.048 GHz" in w[0] and "Procedura guidata" in w[0], w
    next(s for s in at.selectbox if s.label == "Tipo di feed").select("skobelev").run()
    assert not at.exception, _errors(at)
    msgs = _texts(at)
    assert not any("cutoff" in m for m in msgs), msgs
    assert not any("Banda cambiata" in w.value for w in at.warning)   # a feed is chosen: no notice
    rf = at.session_state["plate_rf"]
    assert abs(rf[1] - at.session_state["plate_w_dcirc_src"]) < 1e-6 and rf[1] > 7.3, rf           # 24 GHz feed Ø, above TE11 cutoff


def test_cutoff_message_names_guide():
    with pytest.raises(plate.CutoffError) as e:
        plate.design_plate(24.048, "WR-42", 2.5)
    t = e.value.text()
    assert "Ø2.50 mm (0.098\")" in t and "70.27 GHz" in t and "7.31 mm" in t
    assert e.value.text(imperial=True).count('0.098" (2.50 mm)') == 1
    with pytest.raises(plate.CutoffError) as e:
        plate.design_plate(10.368, "WR-42", 20.0)
    assert "WR-42" in str(e.value) and "14.05 GHz" in str(e.value)
