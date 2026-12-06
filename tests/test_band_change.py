"""Quick band changes (76 → 122 → 24 GHz): the λ/4 plate and the mounting follow the band shown, never the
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
    _band(at, "122.25")
    _band(at, "24.048")
    msgs = _texts(at)
    assert not any("cutoff" in m for m in msgs), msgs
    rf = at.session_state["plate_rf"]
    assert abs(rf[1] - at.session_state["plate_w_dcirc_src"]) < 1e-6 and rf[1] > 7.3, rf           # 24 GHz feed Ø, above TE11 cutoff
    br = at.session_state["band_reset"]
    assert br["to"] == pytest.approx(24.048), br
    assert any("24.048" in w.value for w in at.warning if "Banda cambiata" in w.value)
    assert not any("122.25 GHz" in w.value for w in at.warning if "Banda cambiata" in w.value)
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
