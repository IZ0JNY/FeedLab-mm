"""📦 Project outputs: the «Lavorazione CNC» check boxes make the DXF / G-code / advice files."""
import pytest

pytest.importorskip("streamlit")
from streamlit.testing.v1 import AppTest  # noqa: E402

from test_app_smoke import ROOT, _errors, _start, isolated  # noqa: E402,F401


def test_cnc_check_boxes_make_the_files(isolated):  # noqa: F811
    at = AppTest.from_file(str(ROOT / "feedlab_main.py"), default_timeout=600)
    at.run()
    _start(at)
    assert not at.exception, _errors(at)
    at.checkbox(key="out_full").uncheck()
    at.checkbox(key="out_json").uncheck()
    for k in ("lathe_dxf", "lathe_nc", "mill_dxf", "mill_nc", "cnc_sheet"):
        assert at.checkbox(key=f"out_{k}").value is False           # off by default
        at.checkbox(key=f"out_{k}").check()
    at.run()
    next(b for b in at.button if b.key == "out_go").click().run()
    assert not at.exception, _errors(at)
    names = sorted(at.session_state["outputs"])
    assert names == sorted(["mm-FeedLab_w2imu_24.048GHz_tornio.dxf", "mm-FeedLab_w2imu_24.048GHz_tornio.nc",
                            "mm-FeedLab_w2imu_24.048GHz_piastrina_fresa.dxf", "mm-FeedLab_w2imu_24.048GHz_piastrina_fresa.nc",
                            "mm-FeedLab_w2imu_24.048GHz_cnc_consigli.txt"]), names
