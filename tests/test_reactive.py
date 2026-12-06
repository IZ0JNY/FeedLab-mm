"""Faster interface: OpenCascade meshes kept for the geometries already seen, cached translations, and
fragments (widgets that rerun only their part of the page) still working in the app."""
import time
from pathlib import Path

import pytest

from feedlab_core import cad, geometry, i18n

ROOT = Path(__file__).resolve().parent.parent


def test_mesh_cache():
    pytest.importorskip("cadquery")
    g = geometry.build("w2imu", 24.048, fD=0.6)
    g.params["base_square"] = 22.41
    t = time.time()
    v1, f1 = cad.mesh(g)
    t1 = time.time() - t
    t = time.time()
    v2, f2 = cad.mesh(g)
    assert v2 is v1 and f2 is f1 and time.time() - t < max(0.05, t1 / 5)
    g2 = geometry.build("w2imu", 24.048, fD=0.6)
    g2.params["base_square"] = 25.0                     # another geometry: computed again
    assert cad.mesh(g2)[0] is not v1
    assert cad.mesh(g, cut=True)[0] is not v1
    assert len(cad._MESH_CACHE) <= cad.MESH_CACHE_SIZE


def test_translation_cache():
    i18n.set_lang("en")
    try:
        assert i18n.tr("Banda") == i18n.tr("Banda") == "Band"
        assert i18n._tr_cached.cache_info().hits >= 1
        long = "Banda " * 1000                          # long texts are not cached but still translated
        assert i18n.tr(long).startswith("Band")
    finally:
        i18n.set_lang("it")


def test_fragments_in_app(tmp_path, monkeypatch):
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
    next(c for c in at.checkbox if c.label.startswith("Sezione a quarto")).uncheck().run()      # Modello 3D
    assert not at.exception, _errors(at)
    at.slider(key="tol_s11").set_value(-20).run()                                              # Laboratorio
    assert not at.exception, _errors(at)
    next(s for s in at.slider if s.label == "Banda ± %").set_value(12).run()                    # script export
    assert not at.exception, _errors(at)
    assert any(s.value == "📊 Confronta progetti" for s in at.subheader)
