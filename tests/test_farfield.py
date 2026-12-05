"""Patterns exported by CST, HFSS (.csv, .ffd) and GRASP (.cut) read back into the same FeedLab pattern."""
import numpy as np
import pytest

from feedlab_core import efficiency, farfield, patterns

REF = patterns.circular_aperture_pattern(1.6, {"TE11": 1.0, "TM11": 0.4}, slant_radius_lambda=4.0, n_theta=181)


def _field(theta):
    """(Eθ on φ=0, Eφ on φ=90) of REF at the angles θ ≥ 0 (amplitude and phase in degrees)."""
    e = np.interp(theta, REF.theta_deg, np.abs(REF.E)) * np.exp(1j * np.interp(theta, REF.theta_deg, np.unwrap(np.angle(REF.E))))
    h = np.interp(theta, REF.theta_deg, np.abs(REF.H)) * np.exp(1j * np.interp(theta, REF.theta_deg, np.unwrap(np.angle(REF.H))))
    return e, h


def _cst(ludwig=False):
    head = ("Theta [deg.]  Phi   [deg.]  Abs(Dir.)[dBi   ]   " +
            ("Abs(Copol)[dBi   ]  Phase(Copol)[deg.]  Abs(Cross)[dBi   ]  Phase(Cross)[deg.]" if ludwig else
             "Abs(Theta)[dBi   ]  Phase(Theta)[deg.]  Abs(Phi  )[dBi   ]  Phase(Phi  )[deg.]") + "  Ax.Ratio[dB    ]")
    out = [head, "-" * 150]
    for phi in (0, 90, 180, 270):
        for t in range(0, 181):
            e, h = _field(np.array([float(t)]))
            v = e[0] if phi in (0, 180) else h[0]
            db = 20 * np.log10(abs(v) + 1e-12) + 10
            ph = np.degrees(np.angle(v))
            if ludwig:
                out.append(f"{t:12.3f} {phi:12.3f} {db:16.6e} {db:16.6e} {ph:16.3f} {-60:16.6e} {0:16.3f} {40:16.6e}")
            else:
                th_, pp_ = (v, 1e-6) if phi in (0, 180) else (1e-6, v)
                out.append(f"{t:12.3f} {phi:12.3f} {db:16.6e} {20*np.log10(abs(th_)+1e-12)+10:16.6e} "
                           f"{np.degrees(np.angle(th_)):16.3f} {20*np.log10(abs(pp_)+1e-12)+10:16.6e} "
                           f"{np.degrees(np.angle(pp_)):16.3f} {40:16.6e}")
    return "\n".join(out) + "\n"


def _hfss_wide(phase=True):
    t = np.arange(-180, 181, 1.0)
    e, h = _field(np.abs(t))
    cols = ["Theta [deg]", "dB(rETheta) [] - Freq='10.368GHz' Phi='0deg'", "dB(rEPhi) [] - Freq='10.368GHz' Phi='90deg'"]
    if phase:
        cols += ["ang_deg(rETheta) [deg] - Freq='10.368GHz' Phi='0deg'", "ang_deg(rEPhi) [deg] - Freq='10.368GHz' Phi='90deg'"]
    rows = [",".join(f'"{c}"' for c in cols)]
    for k, tt in enumerate(t):
        v = [tt, 20 * np.log10(abs(e[k])), 20 * np.log10(abs(h[k]))]
        if phase:
            v += [np.degrees(np.angle(e[k])), np.degrees(np.angle(h[k]))]
        rows.append(",".join(f"{x:.6f}" for x in v))
    return "\n".join(rows) + "\n"


def _hfss_long():
    rows = ['"Phi [deg]","Theta [deg]","dB(rETheta) []","dB(rEPhi) []","ang_deg(rETheta) [deg]","ang_deg(rEPhi) [deg]"']
    for phi in (0, 90):
        for t in range(0, 181, 2):
            e, h = _field(np.array([float(t)]))
            et, ep = (e[0], 1e-6) if phi == 0 else (1e-6, h[0])
            rows.append(f"{phi},{t},{20*np.log10(abs(et))},{20*np.log10(abs(ep))},{np.degrees(np.angle(et))},{np.degrees(np.angle(ep))}")
    return "\n".join(rows)


def _ffd():
    th, ph = np.arange(0, 181, 1.0), np.arange(0, 360, 5.0)
    out = ["0 180 181", "0 355 72", "Frequencies 1", "Frequency 10368000000"]
    for t in th:
        e, h = _field(np.array([t]))
        for p in ph:
            # x-polarised feed: Eθ = E(θ) cos φ, Eφ = −H(θ) sin φ  (Ludwig-3 co-pol on both main planes)
            et = e[0] * np.cos(np.radians(p))
            ep = -h[0] * np.sin(np.radians(p)) * -1
            out.append(f"{et.real:.6e} {et.imag:.6e} {ep.real:.6e} {ep.imag:.6e}")
    return "\n".join(out) + "\n"


def _grasp(icomp=3):
    out = []
    t = np.arange(-180, 181, 1.0)
    e, h = _field(np.abs(t))
    for phi, v in ((0.0, e), (45.0, e), (90.0, h)):
        out.append(f"Field data in cuts, phi = {phi}")
        out.append(f"-180.0 1.0 {t.size} {phi} {icomp} 1 2")
        for k in range(t.size):
            c1, c2 = (v[k], 1e-6) if (icomp == 3 or phi == 0) else (1e-6, v[k])
            out.append(f" {c1.real: .8E} {c1.imag: .8E} {np.real(c2): .8E} {np.imag(c2): .8E}")
    return "\n".join(out) + "\n"


def _close(p, phase=True):
    re_, rh = REF.db()
    pe, ph = p.db()
    m = REF.theta_deg <= 90
    assert np.max(np.abs(np.interp(REF.theta_deg[m], p.theta_deg, pe) - re_[m])) < 0.3
    assert np.max(np.abs(np.interp(REF.theta_deg[m], p.theta_deg, ph) - rh[m])) < 0.3
    e_ref = efficiency.dish_efficiency(REF, 0.4)
    e_p = efficiency.dish_efficiency(p, 0.4)
    assert e_p.spillover * e_p.illumination == pytest.approx(e_ref.spillover * e_ref.illumination, abs=0.005)
    if phase:
        assert e_p.total == pytest.approx(e_ref.total, abs=0.01)


@pytest.mark.parametrize("make, fmt, phase", [
    (lambda: _cst(), "cst", True), (lambda: _cst(True), "cst", True),
    (lambda: _hfss_wide(), "hfss_csv", True), (lambda: _hfss_wide(False), "hfss_csv", False),
    (_hfss_long, "hfss_csv", True), (_ffd, "hfss_ffd", True),
    (lambda: _grasp(3), "grasp", True), (lambda: _grasp(1), "grasp", True)])
def test_formats(make, fmt, phase):
    txt = make()
    assert farfield.detect(txt) == fmt
    p = farfield.read(txt.encode("utf-8"), "x")
    assert p.meta["format"] == fmt and p.meta["phase"] is phase
    assert p.theta_deg[0] == 0 and p.theta_deg[-1] == pytest.approx(180)
    _close(p, phase)


def test_swap_width_and_errors():
    p = farfield.read(_cst())
    s = farfield.swap_planes(p)
    assert np.allclose(s.E, p.H)
    we, wh = farfield.width_at(p, -10)
    re_, rh = farfield.width_at(REF, -10)
    assert we == pytest.approx(re_, abs=1) and wh == pytest.approx(rh, abs=1)
    with pytest.raises(farfield.FarFieldError):
        farfield.read("hello\nworld\n")
    with pytest.raises(farfield.FarFieldError):
        farfield.read(_cst().replace("    90.000 ", "    91.000 "))       # no φ = 90° cut


def _ui_script():
    import streamlit as st
    from pathlib import Path
    from feedlab import app_measure
    from feedlab_core import geometry, wizard, patterns
    data = Path(st.session_state["ff_path"]).read_bytes()

    class Up:
        name, size = "feed_cst.txt", len(data)

        def getvalue(self):
            return data
    from streamlit.delta_generator import DeltaGenerator
    orig = DeltaGenerator.file_uploader
    DeltaGenerator.file_uploader = lambda *a, **k: Up()           # columns' uploader: no real upload in AppTest
    geo = geometry.build("w2imu", 10.368, fD=0.6)
    dish = wizard.dish_from_prime(3000, 0.4)
    pat = patterns.circular_aperture_pattern(1.6, {"TE11": 1.0, "TM11": 0.4}, slant_radius_lambda=4.0)
    try:
        st.session_state["out"] = app_measure._external_section(st.session_state, geo, dish, 10.368,
                                                               lambda: (pat, "FeedLab rapido"))
    finally:
        DeltaGenerator.file_uploader = orig


def test_external_section_ui(tmp_path):
    pytest.importorskip("streamlit")
    from streamlit.testing.v1 import AppTest
    f = tmp_path / "feed_cst.txt"
    f.write_text(_cst())
    at = AppTest.from_function(_ui_script, default_timeout=120)
    at.session_state["ff_path"] = str(f)
    at.run()
    assert not at.exception, [e.value for e in at.exception]
    out = at.session_state["out"]
    assert out["format"] == "cst" and 0.5 < out["eta"] < 0.9
    assert out["eta"] == pytest.approx(out["eta_feedlab"], abs=0.01)     # same pattern as the simulation
    assert any("Letto come CST Studio (ASCII)" in c.value for c in at.caption)
