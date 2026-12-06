"""122/134/241 GHz: Monte Carlo of feed + plate + flange and the return loss of the flange misalignment."""
import types

import numpy as np
import pytest

from feedlab import mmtol
from feedlab_core import explore, plate


def test_aligned_joint_reflects_nothing():
    assert abs(mmtol.junction_s11(0.864, 0.432, 0.864, 0.432, 0, 0, 300)) < 1e-9


@pytest.mark.parametrize("a,b,f,lo,hi", [(0.864, 0.432, 330.0, 17.5, 19.5),     # Kerr ISSTT 2009: 19 dB
                                         (2.54, 1.27, 110.0, 35.5, 39.0)])     # Kerr: 37 dB in WR-10
def test_offset_71um_matches_kerr(a, b, f, lo, hi):
    rl = mmtol.rl_db(mmtol.junction_s11(a, b, a, b, 0.0, 0.0711, f))
    assert lo < rl < hi


def test_offset_along_b_is_the_worst():
    e = mmtol.rl_db(mmtol.junction_s11(0.864, 0.432, 0.864, 0.432, 0, 0.05, 280))
    h = mmtol.rl_db(mmtol.junction_s11(0.864, 0.432, 0.864, 0.432, 0.05, 0, 280))
    assert e < h


def test_bands():
    assert all(mmtol.is_mm_band(f) for f in (122.25, 134.928, 241.92))
    assert not any(mmtol.is_mm_band(f) for f in (10.368, 24.048, 47.088, 76.032))
    assert mmtol.wr_dims("WR-3") == (0.864, 0.432)


def _plate(f, wg="WR-8", kind="w2imu"):
    geo = explore._geo(kind, f, explore.Scenario().fD, {}, None)
    return plate.design_plate(f, wg, 2 * geo.r_input)


def test_plate_model_is_matched_and_its_length_is_the_optimised_quarter_wave():
    pl = _plate(122.25)
    m = mmtol.PlateModel(122.25, "WR-8", mmtol.plate_steps(pl), pl.circ_diam)
    assert abs(m.gamma()[0]) < 1e-5
    assert m.ct == pytest.approx(1 / 0.828, rel=0.01)       # HB9PZK: optimised plate = 0.828 λg/4
    assert mmtol.rl_db(m.gamma(da=np.array([[0.01]]))[0]) < 60


def test_system_monte_carlo_122():
    sc = explore.Scenario()
    rep = mmtol.analyse_system("w2imu", 122.25, sc, {}, _plate(122.25), "WR-8", tol_um=10, n_samples=1500)
    s = rep.stats["s11_db"]
    assert s["p05"] < s["p50"] < s["p95"] < -15
    assert 0.0 <= rep.yield_frac <= 1.0
    assert set(rep.share) == {"feed", "plate", "flange"}
    assert rep.stats["gain_eff_dbi"]["mean"] <= rep.stats["gain_dbi"]["mean"]


def test_precision_dowels_beat_ug387_at_241():
    sc = explore.Scenario()
    pl = _plate(241.92, "WR-5")
    ug = mmtol.analyse_system("w2imu", 241.92, sc, {}, pl, "WR-4", tol_um=5, flange="ug387", n_samples=1500)
    ie = mmtol.analyse_system("w2imu", 241.92, sc, {}, pl, "WR-4", tol_um=5, flange="ieee1785", n_samples=1500)
    assert ie.share["flange"] < ug.share["flange"] - 10
    assert ie.stats["s11_db"]["p95"] < ug.stats["s11_db"]["p95"]


def test_stacked_plates():
    """Stepped transformer (several plates): every step varies and the plates can shift between them."""
    pl0 = _plate(134.928, "WR-6")
    secs = [(1.55, 0.80, 0.1, 0.30), (1.50, 0.85, 0.1, 0.30), (pl0.a, pl0.b, pl0.corner_r, pl0.thickness)]
    pl = types.SimpleNamespace(sections=secs, circ_diam=pl0.circ_diam)
    assert len(mmtol.plate_steps(pl)) == 3
    as_dicts = types.SimpleNamespace(sections=[dict(a=x[0], b=x[1], corner_r=x[2], thickness=x[3]) for x in secs])
    assert mmtol.plate_steps(as_dicts) == mmtol.plate_steps(pl)
    rep = mmtol.analyse_system("w2imu", 134.928, explore.Scenario(), {}, pl, "WR-6", tol_um=10, n_samples=800)
    assert np.isfinite(rep.stats["s11_db"]["p95"])


def test_flange_report():
    fr = mmtol.flange_misalignment("WR-3", 241.92, 71)
    assert fr.rl_e[0] > 200 and np.all(np.diff(fr.rl_e) < 0)
    assert fr.presets["ieee1785"] > fr.presets["ug387"] > fr.presets["ug387_max"]
    assert fr.rl_worst_at_max <= np.percentile(fr.rl_mc, 5) + 0.5


def test_texts_are_translated():
    from feedlab import app_mmtol
    from feedlab_core import i18n, i18n_catalog, product
    from tests.test_language_consistency import EN_WORDS, IT_WORDS, _rx, _strip
    en_rx, it_rx = _rx(EN_WORDS), _rx(IT_WORDS)
    for it, en in app_mmtol.TEXTS:
        assert it != en or it in ("Return loss (dB)",)
        assert not en_rx.search(_strip(it)), it
        assert not it_rx.search(_strip(en)), en
    have = {e[0] for e in i18n_catalog.ENTRIES}
    assert {it for it, _ in app_mmtol.TEXTS} <= {e[0] for e in product.TEXTS} | have
    assert i18n.tr("Spostamento laterale (µm)", "en") == "Lateral offset (µm)"
    for it in ("Uniforme in ±t (prudente)", "S11 massimo accettato (dB)", "Normale, ±t = 3σ (CNC capace)"):
        assert it in have
