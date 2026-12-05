"""📊 Confronta progetti: table, deltas, curves from the project files, and the section in the app."""
from pathlib import Path

import pytest

from feedlab_core import compare, i18n

ROOT = Path(__file__).resolve().parent.parent
P = ROOT / "projects" / "fD0.40"
A = P / "chaparral_fD0.40_10.368GHz_3m.feedlab.json"
B = P / "chaparral_fD0.40_24.048GHz_3m.feedlab.json"


def _two():
    return compare.unique_names([compare.entry(A.read_text(encoding="utf-8"), A.name),
                                 compare.entry(B.read_bytes(), B.name)])


def test_entries_and_table():
    i18n.set_lang("it")
    a, b = _two()
    assert a.name == "chaparral_fD0.40_10.368GHz_3m" and b.f_ghz == pytest.approx(24.048)
    head, rows, marks = compare.table([a, b])
    assert head[2:] == [a.name, b.name]
    labels = [r[0] for r in rows]
    for lab in ("Guadagno", "G/T", "Efficienza d'apertura", "Spillover", "S11 a f0", "Frequenza (GHz)"):
        assert lab in labels
    g = rows[labels.index("Guadagno")]
    assert float(g[2]) == pytest.approx(a.results["gain_dbi"], abs=0.01)
    # 24 GHz on the same 3 m dish has more gain: best mark on the second column
    assert marks[labels.index("Guadagno")] == [-1, 1]
    assert all(len(r) == 4 for r in rows) and len(rows) == len(marks)


def test_deltas_curves_csv():
    i18n.set_lang("it")                      # other tests may leave the interface in English
    a, b = _two()
    d = compare.deltas([a, b])
    assert len(d) == 1 and d[0].startswith(f"{b.name} vs {a.name}: guadagno +")
    th, E, H = compare.pattern(a)
    assert len(th) == len(E) == len(H) > 20 and max(E) == pytest.approx(0, abs=0.5)
    fac = compare.efficiency_factors(a)
    assert set(fac) == {"Spillover", "Illuminazione", "Fase", "Cross-pol", "Blocking"}
    assert all(50 < v <= 100 for v in fac.values())
    csv = compare.csv_text([a, b])
    assert csv.splitlines()[0].startswith(";unit;") and "Guadagno;dBi;" in csv
    i18n.set_lang("en")
    try:
        assert "gain +" in compare.deltas([a, b])[0]
        assert i18n.tr("📊 Confronta progetti") == "📊 Compare projects"
    finally:
        i18n.set_lang("it")


def test_same_file_twice_and_bad_file():
    a1 = compare.entry(A.read_text(encoding="utf-8"), A.name)
    a2 = compare.entry(A.read_text(encoding="utf-8"), A.name)
    assert [e.name for e in compare.unique_names([a1, a2])] == [a1.name, a1.name.replace(" #2", "") + " #2"]
    with pytest.raises(ValueError):
        compare.entry('{"format": "altro"}', "x.json")


def test_missing_values_are_dashes():
    e = compare.entry({"format": "FeedLab project", "inputs": {"f_ghz": 10.368, "feed_name": "W2IMU"},
                       "results": {"gain_dbi": 30.0}}, "")
    assert e.name == "W2IMU 10.368 GHz"
    _, rows, _ = compare.table([e, e])
    assert compare.pattern(e) is None and compare.s11_curve(e) is None
    assert [r[0] for r in rows][-1] == "Guadagno"


def test_compare_section_in_app(tmp_path, monkeypatch):
    pytest.importorskip("streamlit")
    from streamlit.testing.v1 import AppTest
    from test_app_smoke import _errors, _start
    monkeypatch.setenv("FEEDLAB_CONFIG", str(tmp_path / "cfg"))
    monkeypatch.setenv("FEEDLAB_HOME", str(tmp_path / "home"))
    monkeypatch.setenv("FEEDLAB_LANG", "it")
    monkeypatch.setenv("FEEDLAB_NO_UPDATE_CHECK", "1")
    monkeypatch.chdir(ROOT)
    at = AppTest.from_file(str(ROOT / "feedlab_main.py"), default_timeout=600)
    at.run()
    _start(at)
    at.session_state["cmp_extra"] = {A.name: A.read_bytes(), B.name: B.read_bytes()}
    at.run()
    assert not at.exception, _errors(at)
    assert any(s.value == "📊 Confronta progetti" for s in at.subheader)
    assert any("vs Progetto aperto" in m.value for m in at.markdown)          # open project + 2 files
