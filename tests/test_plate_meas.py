"""Plate corrected from the measured S11 (feedlab.plate_meas, app_platemeas): with the sensitivity of a plate-and-feed
job, one correction from the plate of the formula lands where the openEMS Newton step went."""
import numpy as np
import pytest

from feedlab import app_platemeas, plate_meas
from feedlab_core import i18n, measure



def _runs():
    a0, t0, g0 = 3.3279, 1.0271, complex(0.0394, 0.0208)
    sa, st = complex(0.35, -0.12), complex(-0.05, 0.78)          # per mm
    pts = [(a0, t0), (a0 + 0.066, t0), (a0, t0 + 0.041), (3.20, 1.06)]
    return [dict(a=a, t=t, s11_re=(g0 + sa * (a - a0) + st * (t - t0)).real,
                 s11_im=(g0 + sa * (a - a0) + st * (t - t0)).imag) for a, t in pts], (sa, st), g0, a0, t0


def test_sensitivity_and_one_step_correction():
    runs, (sa, st), g0, a0, t0 = _runs()
    s = plate_meas.sensitivity(runs)
    assert abs(s[0] - sa) < 1e-9 and abs(s[1] - st) < 1e-9
    r = plate_meas.correct(g0, a0, t0, s, floor=-45.0)
    assert abs(g0 + sa * r["da"] + st * r["dt"]) < 1e-9
    assert r["pred_f0_db"] == -45.0 and not r["cut"]
    assert plate_meas.sensitivity(runs[:2]) is None              # 2 runs: no plane


def test_large_step_is_cut():
    runs, s, g0, a0, t0 = _runs()
    r = plate_meas.correct(complex(0.5, 0.3), a0, t0, s)
    assert r["cut"] and abs(r["da"]) <= 0.15 * a0 + 1e-12 and abs(r["dt"]) <= 0.15 * t0 + 1e-12


def test_measurement_at_f0_and_band():
    f = np.linspace(75, 77, 21)
    g = 0.05 * np.exp(1j * f)
    assert abs(plate_meas.at_f0(f, g, 76.0) - 0.05 * np.exp(1j * 76.0)) < 1e-3
    with pytest.raises(ValueError):
        plate_meas.at_f0(f, g, 80.0)
    assert plate_meas.band_max_db(f, np.zeros(21), 76.0, 0.005, floor=-45.0) == -45.0


def test_touchstone_without_phase_is_refused_by_the_check():
    d = measure.parse_touchstone("f,s11\n75,-20\n76,-25\n77,-20\n")
    assert d["s11"] is None


def test_apply_switches_between_measurement_and_job():
    S = {"plate_joint": {"a": 3.04, "thickness": 1.09, "s11_f0_db": -45.0}}
    app_platemeas.apply(S)
    assert S["plate_joint"]["a"] == 3.04
    S["plate_joint"]["measure"] = {"a": 2.99, "thickness": 1.10, "pred_f0_db": -45.0, "on": True}
    app_platemeas.apply(S)
    assert (S["plate_joint"]["a"], S["plate_joint"]["thickness"]) == (2.99, 1.10)
    S["plate_joint"]["measure"]["on"] = False
    app_platemeas.apply(S)
    assert (S["plate_joint"]["a"], S["plate_joint"]["thickness"]) == (3.04, 1.09)


def test_english_texts():
    i18n.set_lang("en") if hasattr(i18n, "set_lang") else None
    for it, en in app_platemeas.TEXTS:
        assert en and en != it or it.startswith(("±", "f0"))
