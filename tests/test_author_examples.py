"""«Progettato da» (name and callsign, FeedLab-core author) in drawings, DXF and project files, and the examples of
«📘 Apri esempio» (esempi/ of the public repository): one feed per band, 10 to 241 GHz."""
import json
from pathlib import Path

import pytest

import feedlab  # noqa: F401  (FeedLab-core on the path)
from feedlab_core import author, examples

ROOT = Path(__file__).resolve().parents[1]
EX = ROOT / "esempi"
BANDS_GHZ = [10.368, 24.048, 47.088, 76.032, 122.25, 134.928, 241.92]


@pytest.fixture
def mario(tmp_path, monkeypatch):
    monkeypatch.setenv("FEEDLAB_CONFIG", str(tmp_path))
    author.save("Mario Rossi", "iz0abc")
    return "Mario Rossi IZ0ABC"


def _pdf_text(data: bytes) -> str:
    import io

    from pypdf import PdfReader
    return " ".join(" ".join(p.extract_text() for p in PdfReader(io.BytesIO(data)).pages).split())


def test_feed_drawing_title_block(mario, tmp_path):
    from feedlab_core import drawing, geometry
    drawing.drawing_pdf(geometry.build("w2imu", 241.92, fD=0.6), tmp_path / "d.pdf")
    t = _pdf_text((tmp_path / "d.pdf").read_bytes())
    assert "Progettato da" in t and mario in t


def test_dxf(mario):
    from feedlab_core import cam, geometry
    assert b"Progettato da: Mario Rossi IZ0ABC" in cam.feed_dxf(geometry.build("w2imu", 47.088, fD=0.6))


def test_examples_one_per_band():
    from feedlab_core import geometry
    idx = json.loads((EX / "index.json").read_text(encoding="utf-8"))["examples"]
    assert sorted(e["f_mhz"] / 1000 for e in idx) == BANDS_GHZ
    for e in idx:
        p = json.loads((EX / e["file"]).read_text(encoding="utf-8"))
        assert p["format"] == "FeedLab project" and p["app"] == "mm-FeedLab"
        assert abs(p["inputs"]["f_ghz"] * 1000 - e["f_mhz"]) < 1e-6
        assert p["inputs"]["feed_kind"] in geometry.feeds_for(p["inputs"]["f_ghz"])
        assert p["designer"] == {"name": "Ivan", "callsign": "IZ0JNY"} and e["callsign"] == "IZ0JNY"
        assert p["inputs"]["wr_wg"] and "error" not in (p.get("plate") or {})
        assert e["title"]["it"] and e["title"]["en"] and e["description"]["it"] and e["description"]["en"]
        assert "openems" not in p                                  # no simulations of the PC that built them
    big = [e for e in idx if e["f_mhz"] > 200000]
    assert [e["feed_kind"] for e in big] in (["w2imu"], ["skobelev"])   # 241 GHz: only W2IMU or Skobelev (Ivan)


def test_examples_from_raw_github(monkeypatch):
    """The app reads the same files from raw.githubusercontent.com of IZ0JNY/FeedLab-mm (fetch = local folder)."""
    import feedlab_core.product as product
    assert product.REPO == "IZ0JNY/FeedLab-mm"
    pre = "https://raw.githubusercontent.com/IZ0JNY/FeedLab-mm/main/esempi/"

    def fetch(url, timeout):
        assert url.startswith(pre)
        return (EX / url[len(pre):]).read_bytes()
    ex = examples.list_examples(fetch=fetch)
    assert [e["band"] for e in ex] == ["3 cm", "1.2 cm", "6 mm", "4 mm", "2.5 mm", "2 mm", "1.2 mm"]
    from feedlab_core import project
    for e in ex:
        assert project.load(examples.download(e, fetch=fetch))["designer"]["callsign"] == "IZ0JNY"
