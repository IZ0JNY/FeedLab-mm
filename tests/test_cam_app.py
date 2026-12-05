"""📦 Project outputs: the CNC box shows the advice and makes the DXF / G-code files."""
import pytest

pytest.importorskip("streamlit")
from streamlit.testing.v1 import AppTest  # noqa: E402

from test_app_smoke import ROOT, _errors, _start, isolated  # noqa: E402,F401


def test_cnc_box_makes_the_files(isolated):  # noqa: F811
    at = AppTest.from_file(str(ROOT / "feedlab_main.py"), default_timeout=600)
    at.run()
    _start(at)
    assert not at.exception, _errors(at)
    assert any("Lavorazione CNC" in s.value for s in at.subheader)
    assert any("Tornio: feed" in m.value for m in at.markdown)
    next(b for b in at.button if b.key == "cam_make").click().run()
    assert not at.exception, _errors(at)
    files = at.session_state["cam_files"][1]
    assert any(n.endswith("_lathe.nc") for n in files) and any(n.endswith("_mill.dxf") for n in files)
