"""Real wall losses and the dish + feed system budget (feedlab.dish_system)."""
import math

import pytest

from feedlab import dish_system as ds
from feedlab_core import patterns


def test_smooth_copper_wr10_matches_handbook():
    # WR-10 copper at 94 GHz: theoretical TE10 loss ≈ 2.6 dB/m (Pozar formula, smooth wall)
    rs = ds.surface_resistance(94.0, 5.8e7)
    a = ds.te10_db_per_mm(2.54, 1.27, 94.0, rs) * 1000
    assert 2.4 < a < 2.9


def test_roughness_factor_limits():
    assert ds.roughness_factor(0.0, 5.8e7, 24) == pytest.approx(1.0)
    assert 1.95 < ds.roughness_factor(3.0, 5.8e7, 241) <= 2.0
    # polishing helps more at 24 GHz than at 241 GHz for the same Ra
    assert ds.roughness_factor(0.25, 5.8e7, 24) < ds.roughness_factor(0.25, 5.8e7, 241)


def test_thick_plating_equals_plating_metal_and_thin_plating_shows_the_base():
    f = 122.25
    silver = ds.surface_resistance(f, ds.SIGMA_SILVER)
    brass = ds.surface_resistance(f, 1.5e7)
    thick = ds.surface_resistance(f, 1.5e7, plating_sigma=ds.SIGMA_SILVER, plating_um=5.0)
    thin = ds.surface_resistance(f, 1.5e7, plating_sigma=ds.SIGMA_SILVER, plating_um=0.02)
    assert thick == pytest.approx(silver, rel=1e-3)
    assert silver < thin < brass * 1.05


def test_wall_for_finish_and_plating():
    w = ds.wall_for("Ottone argentato", "Lucidato (Ra 0.2 µm)", 2.0)
    assert w.plating == "Ag" and w.plating_um == 2.0 and w.rq_um == pytest.approx(0.25)
    w2 = ds.wall_for("Ottone CuZn39Pb3")
    assert w2.plating == "" and w2.rq_um == 0.4
    assert set(ds.FINISHES) >= {"Come da materiale"}


@pytest.mark.parametrize("f", [24.048, 76.032, 122.25, 241.92])
def test_budget_all_bands(f):
    p = patterns.gaussian_pattern(10.0, 60.0)
    w = ds.wall_for("Ottone CuZn39Pb3", "Fresato di serie (Ra 1.6 µm)")
    wg = ds.suggest_wg(f)[0]
    b = ds.budget(p, f, 300.0, 0.5, "prime", w, sections=[(ds.wavelength_mm(f) * 0.4, 10.0)], block_diam_mm=20.0,
                  surface_rms_mm=ds.default_surface_rms_mm(f), wg=wg, guide_mm=20.0, s11_db=-20.0)
    assert 0.3 < b.eta < 0.85
    assert b.feed_loss_db > 0 and b.guide_loss_db > 0
    assert b.feed_loss_db > b.feed_loss_smooth_db and b.guide_loss_db > b.guide_loss_smooth_db
    assert b.t_ant > b.t_ant_ext * 10 ** (-(b.feed_loss_db + b.guide_loss_db) / 10)
    assert b.g_over_t == pytest.approx(b.gain_dbi - 10 * math.log10(b.t_sys))
    assert math.prod(b.factors.values()) == pytest.approx(b.eta)


def test_241_ghz_guide_is_wr4_or_wr3_and_losses_grow_with_frequency():
    assert {"WR-4", "WR-3"} & set(ds.suggest_wg(241.92))
    w = ds.wall_for("Rame OFHC (Cu-ETP)")
    l76 = ds.guide_loss_db("WR-10", 50, 76.032, w)
    l241 = ds.guide_loss_db("WR-4", 50, 241.92, w)
    assert l241 > 2 * l76


def test_cassegrain_spillover_sees_sky():
    p = patterns.gaussian_pattern(6.0, 60.0)            # wide feed: lots of spillover
    tsky = 20.0
    t_prime = ds.antenna_temp(p, 0.5, 30, tsky, looks_up=False)
    t_cass = ds.antenna_temp(p, 0.5, 30, tsky, looks_up=True)
    assert t_cass < t_prime


def test_atmosphere_defaults():
    assert ds.default_zenith_atten_db(24.048) == pytest.approx(0.38)
    assert ds.default_zenith_atten_db(122.25) > ds.default_zenith_atten_db(76.032)
    assert ds.default_zenith_atten_db(241.92) > ds.default_zenith_atten_db(134.928)


# ---------------------------------------------------------------- in the app (Simulation tab)
def test_system_panel_in_the_app(tmp_path, monkeypatch):
    pytest.importorskip("streamlit")
    from pathlib import Path

    from streamlit.testing.v1 import AppTest
    root = Path(__file__).resolve().parent.parent
    for k, v in (("FEEDLAB_CONFIG", "cfg"), ("FEEDLAB_HOME", "home"), ("FEEDLAB_DOWNLOADS", "dl")):
        monkeypatch.setenv(k, str(tmp_path / v))
    monkeypatch.delenv("OPENEMS_INSTALL_PATH", raising=False)
    monkeypatch.setenv("FEEDLAB_LANG", "it")
    monkeypatch.setenv("FEEDLAB_NO_UPDATE_CHECK", "1")
    monkeypatch.chdir(root)
    at = AppTest.from_file(str(root / "feedlab_main.py"), default_timeout=600)
    at.run()
    b = next(s for s in at.selectbox if s.label == "Banda")
    b.select(next(o for o in b.options if o.startswith("24.048"))).run()
    at.selectbox(key="material_sel").select("Ottone argentato").run()
    at.selectbox(key="dish_maker").select("Channel Master").run()
    m = at.selectbox(key="dish_model_Channel Master")
    m.select(next(o for o in m.options if "243" in o)).run()
    next(s for s in at.selectbox if s.label == "Tipo di feed").select("w2imu").run()
    assert not at.exception, [e.value for e in at.exception]
    assert any(mt.label == "G/T" for mt in at.metric)
    assert at.number_input(key="sys_plating_Ottone argentato").value == 3.0
    at.selectbox(key="sys_cfg").select("Cassegrain").run()
    at.selectbox(key="sys_finish").select("Fresato grezzo (Ra 3.2 µm)").run()
    assert not at.exception, [e.value for e in at.exception]
    cap = " ".join(c.value for c in at.caption)
    assert "Perdite reali" in cap and "Tsys" in cap


def test_w2imu_on_a_deep_prime_focus_dish_warns_instead_of_crashing():
    from feedlab_core import geometry, i18n
    g = geometry.build("w2imu", 122.25, fD=0.38)
    warn = [n for n in g.notes if n.startswith("ATTENZIONE")]
    assert warn and "TM11" in warn[0]
    assert g.params["B_aperture"] == pytest.approx(1.22 * ds.wavelength_mm(122.25), rel=1e-6)
    assert i18n.tr(warn[0], "en").startswith("WARNING: the classic W2IMU")
    g6 = geometry.build("w2imu", 10.368, fD=0.6)          # normal case unchanged: no warning
    assert not any(n.startswith("ATTENZIONE") for n in g6.notes)
