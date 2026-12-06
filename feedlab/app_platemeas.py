# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Ivan De Cesaris, IZ0JNY
"""WR plate tab: the plate corrected from the measured S11 (Touchstone with phase, at the WR flange, feed with the
plate milled before). The engine is feedlab.plate_meas; the sensitivity comes from the openEMS plate-and-feed job
(S["plate_joint"]["sens"]). The correction lives in S["plate_joint"]["measure"], saved with the project."""
from __future__ import annotations

import numpy as np
import plotly.graph_objects as go
import streamlit as _st

from feedlab import plate_meas
from feedlab_core import i18n, measure, product

st = i18n.wrap(_st)

TEXTS = [
    ("📡 Correggi la piastrina con l'S11 misurato", "📡 Correct the plate from the measured S11"),
    ("1. Monta il feed con la piastrina indicata qui sopra e calibra il VNA sulla flangia {wg}.  \n"
     "2. Misura l'S11 complesso (modulo **e fase**) e salva il file Touchstone .s1p.  \n"
     "3. Caricalo qui: mm-FeedLab calcola la nuova apertura e il nuovo spessore che annullano l'S11 a {f:g} GHz, "
     "con la sensibilità trovata da openEMS per questo feed.  \n"
     "4. Fresa la nuova piastrina, rimisura e, se serve, ripeti: ogni passaggio corregge anche gli errori di "
     "lavorazione e di montaggio.",
     "1. Mount the feed with the plate shown above and calibrate the VNA at the {wg} flange.  \n"
     "2. Measure the complex S11 (magnitude **and phase**) and save the Touchstone .s1p file.  \n"
     "3. Load it here: mm-FeedLab computes the new aperture and thickness that cancel S11 at {f:g} GHz, "
     "with the sensitivity found by openEMS for this feed.  \n"
     "4. Mill the new plate, measure again and repeat if needed: every pass also corrects the machining and "
     "mounting errors."),
    ("File della misura S11 con la fase (Touchstone .s1p/.s2p)",
     "S11 measurement file with phase (Touchstone .s1p/.s2p)"),
    ("Apertura a della piastrina misurata (mm)", "Aperture a of the measured plate (mm)"),
    ("Spessore della piastrina misurata (mm)", "Thickness of the measured plate (mm)"),
    ("Il file non ha la fase (CSV o solo dB): per la correzione serve l'S11 complesso, salva la misura in Touchstone.",
     "The file has no phase (CSV or dB only): the correction needs the complex S11, save the measurement as Touchstone."),
    ("La misura non arriva a {f:g} GHz.", "The measurement does not reach {f:g} GHz."),
    ("File non leggibile: {e}", "File not readable: {e}"),
    ("Serve la sensibilità di apertura e spessore: rifai il calcolo «Piastrina ottimizzata con il feed» nella scheda "
     "🖥️ Full-wave openEMS (almeno 3 simulazioni).",
     "The sensitivity to aperture and thickness is needed: run «Plate optimised with the feed» again in the "
     "🖥️ Full-wave openEMS tab (at least 3 simulations)."),
    ("S11 misurato a f0", "Measured S11 at f0"),
    ("Nuova apertura a", "New aperture a"),
    ("Nuovo spessore", "New thickness"),
    ("S11 previsto a f0", "Expected S11 at f0"),
    ("Correzione grande: limitata al 15 % di apertura e spessore. Fresa questa piastrina, rimisura e ripeti.",
     "Large correction: limited to 15 % of aperture and thickness. Mill this plate, measure again and repeat."),
    ("Misura", "Measurement"),
    ("Previsto con la piastrina corretta", "Expected with the corrected plate"),
    ("S11 nella banda EME: misura e piastrina corretta", "S11 over the EME band: measurement and corrected plate"),
    ("Banda", "Band"),
    ("±0,5 %", "±0.5 %"),
    ("Misura (dB)", "Measurement (dB)"),
    ("Previsto (dB)", "Expected (dB)"),
    ("Usa questa piastrina (passaggio {n})", "Use this plate (pass {n})"),
    ("Usa la piastrina corretta dalla misura (passaggio {n})", "Use the plate corrected from the measurement (pass {n})"),
    ("spento: la piastrina ottimizzata con il feed da openEMS",
     "off: the plate optimised with the feed by openEMS"),
    ("Togli la correzione dalla misura", "Remove the correction from the measurement"),
    ("**Piastrina corretta dalla misura (passaggio {n}):** S11 misurato {m:.1f} dB a {f:g} GHz, previsto "
     "**{p} dB** con apertura a {a0:.3f} → {a1:.3f} mm e spessore {t0:.3f} → {t1:.3f} mm. Fresala, rimisura e, "
     "se serve, carica la nuova misura qui sotto.",
     "**Plate corrected from the measurement (pass {n}):** measured S11 {m:.1f} dB at {f:g} GHz, expected "
     "**{p} dB** with aperture a {a0:.3f} → {a1:.3f} mm and thickness {t0:.3f} → {t1:.3f} mm. Mill it, measure "
     "again and, if needed, load the new measurement below."),
    ("Previsione al primo ordine (sensibilità openEMS a f0), non più bassa di {fl:.0f} dB, il limite di "
     "precisione della sensibilità: la misura successiva dice quanto vale davvero.",
     "First-order prediction (openEMS sensitivity at f0), not below {fl:.0f} dB, the accuracy limit of the "
     "sensitivity: the next measurement tells the real value."),
]


def _register_texts():
    have = {e[0] for e in product.TEXTS}
    new = [e for e in TEXTS if e[0] not in have]
    if new:
        product.TEXTS.extend(new)
        i18n._tables.clear()
        i18n._tr_cached.cache_clear()


_register_texts()


def _T(tpl: str, **kw) -> str:
    return i18n.tr(tpl).format(**kw)


def _sens(pj):
    s = (pj or {}).get("sens")
    return (complex(s[0], s[1]), complex(s[2], s[3])) if s and len(s) == 4 else None


def apply(S) -> None:
    """Put the corrected plate (when on) in S["plate_joint"]; the openEMS one stays in ["job"]."""
    pj = S.get("plate_joint")
    if not pj:
        return
    if "job" not in pj:
        pj["job"] = {k: pj[k] for k in ("a", "thickness", "s11_f0_db") if k in pj}
    m = pj.get("measure")
    src = m if m and m.get("on", True) else pj["job"]
    pj["a"], pj["thickness"] = float(src["a"]), float(src["thickness"])
    pj["s11_f0_db"] = float(src.get("pred_f0_db", src.get("s11_f0_db", pj.get("s11_f0_db", 0.0))))


def active(S) -> bool:
    m = (S.get("plate_joint") or {}).get("measure")
    return bool(m and m.get("on", True))


def success(S, pl) -> None:
    m = S["plate_joint"]["measure"]
    st.success(_T("**Piastrina corretta dalla misura (passaggio {n}):** S11 misurato {m:.1f} dB a {f:g} GHz, previsto "
                  "**{p} dB** con apertura a {a0:.3f} → {a1:.3f} mm e spessore {t0:.3f} → {t1:.3f} mm. Fresala, "
                  "rimisura e, se serve, carica la nuova misura qui sotto.",
                  n=m.get("n", 1), m=m["meas_f0_db"], f=S.f_ghz,
                  p=("≤ " if m["pred_f0_db"] <= m.get("floor_db", -300.0) else "") + f"{m['pred_f0_db']:.1f}", a0=m["a_meas"], a1=m["a"],
                  t0=m["t_meas"], t1=m["thickness"]))


def render(S, pl) -> None:
    pj = S.get("plate_joint") or {}
    f0, wg = float(S.f_ghz), S.get("wr_wg")
    m_old = pj.get("measure")
    with st.expander(i18n.tr("📡 Correggi la piastrina con l'S11 misurato"), expanded=bool(m_old)):
        if m_old:
            on = st.checkbox(_T("Usa la piastrina corretta dalla misura (passaggio {n})", n=m_old.get("n", 1)),
                             bool(m_old.get("on", True)), key="plate_w_meas",
                             help="spento: la piastrina ottimizzata con il feed da openEMS")
            if on != bool(m_old.get("on", True)):
                m_old["on"] = on
                apply(S)
                st.rerun()
            if st.button("Togli la correzione dalla misura", key="plate_meas_del"):
                pj.pop("measure", None)
                apply(S)
                st.rerun()
        st.markdown(_T("1. Monta il feed con la piastrina indicata qui sopra e calibra il VNA sulla flangia {wg}.  \n"
                       "2. Misura l'S11 complesso (modulo **e fase**) e salva il file Touchstone .s1p.  \n"
                       "3. Caricalo qui: mm-FeedLab calcola la nuova apertura e il nuovo spessore che annullano l'S11 "
                       "a {f:g} GHz, con la sensibilità trovata da openEMS per questo feed.  \n"
                       "4. Fresa la nuova piastrina, rimisura e, se serve, ripeti: ogni passaggio corregge anche gli "
                       "errori di lavorazione e di montaggio.", wg=wg, f=f0))
        sens = _sens(pj)
        if sens is None:
            st.info("Serve la sensibilità di apertura e spessore: rifai il calcolo «Piastrina ottimizzata con il feed» "
                    "nella scheda 🖥️ Full-wave openEMS (almeno 3 simulazioni).")
            return
        up = st.file_uploader("File della misura S11 con la fase (Touchstone .s1p/.s2p)", type=["s1p", "s2p"],
                              key=f"plate_meas_file_{S.get('plate_meas_n', 0)}")
        c1, c2 = st.columns(2)
        a_m = c1.number_input("Apertura a della piastrina misurata (mm)", 0.05, 100.0, float(pl.a), 0.001,
                              format="%.3f", key=f"plate_meas_a_{S.get('plate_meas_n', 0)}")
        t_m = c2.number_input("Spessore della piastrina misurata (mm)", 0.05, 100.0, float(pl.thickness), 0.001,
                              format="%.3f", key=f"plate_meas_t_{S.get('plate_meas_n', 0)}")
        if up is None:
            return
        try:
            d = measure.parse_touchstone(up.getvalue().decode("utf-8", errors="replace"))
        except Exception as e:  # noqa: BLE001
            st.error(_T("File non leggibile: {e}", e=e))
            return
        if d.get("s11") is None:
            st.error("Il file non ha la fase (CSV o solo dB): per la correzione serve l'S11 complesso, salva la "
                     "misura in Touchstone.")
            return
        f, g = np.asarray(d["f_ghz"], float), np.asarray(d["s11"], complex)
        try:
            g0 = plate_meas.at_f0(f, g, f0)
        except ValueError:
            st.error(_T("La misura non arriva a {f:g} GHz.", f=f0))
            return
        floor = float(pj.get("sens_floor_db", -40.0))
        res = plate_meas.correct(g0, a_m, t_m, sens, floor=floor)
        k1, k2, k3, k4 = st.columns(4)
        k1.metric("S11 misurato a f0", f"{res['meas_f0_db']:.1f} dB")
        k2.metric("Nuova apertura a", f"{res['a']:.3f} mm", f"{res['da']:+.3f} mm", delta_color="off")
        k3.metric("Nuovo spessore", f"{res['thickness']:.3f} mm", f"{res['dt']:+.3f} mm", delta_color="off")
        k4.metric("S11 previsto a f0", ("≤ " if res["pred_f0_db"] <= floor else "") + f"{res['pred_f0_db']:.1f} dB")
        if res["cut"]:
            st.warning("Correzione grande: limitata al 15 % di apertura e spessore. Fresa questa piastrina, "
                       "rimisura e ripeti.")
        gp = plate_meas.predicted(f, g, res, sens)
        sel = np.abs(f / f0 - 1) <= 0.03
        fig = go.Figure()
        fig.add_scatter(x=f[sel], y=20 * np.log10(np.abs(g[sel]) + 1e-15), name=i18n.tr("Misura"))
        fig.add_scatter(x=f[sel], y=plate_meas.clip_db(gp[sel], floor), name=i18n.tr("Previsto con la piastrina corretta"))
        for h, dash in ((0.005, "dot"), (0.02, "dash")):
            for s_ in (-1, 1):
                fig.add_vline(x=f0 * (1 + s_ * h), line_dash=dash, line_color="grey")
        fig.update_layout(title=i18n.tr("S11 nella banda EME: misura e piastrina corretta"), xaxis_title="GHz",
                          yaxis_title="dB", yaxis_range=[min(-50.0, floor - 5), 0], height=360, margin=dict(l=40, r=20, t=50, b=40))
        st.plotly_chart(fig, width="stretch")
        rows = [{i18n.tr("Banda"): "f0", i18n.tr("Misura (dB)"): f"{res['meas_f0_db']:.1f}",
                 i18n.tr("Previsto (dB)"): ("≤ " if res["pred_f0_db"] <= floor else "") + f"{res['pred_f0_db']:.1f}"}]
        rows += [{i18n.tr("Banda"): i18n.tr(lab), i18n.tr("Misura (dB)"): f"{plate_meas.band_max_db(f, g, f0, h):.1f}",
                  i18n.tr("Previsto (dB)"): f"{plate_meas.band_max_db(f, gp, f0, h, floor):.1f}"}
                 for lab, h in (("±0,5 %", 0.005), ("±2 %", 0.02))]
        st.dataframe(rows, hide_index=True)
        st.caption(_T("Previsione al primo ordine (sensibilità openEMS a f0), non più bassa di {fl:.0f} dB, il limite "
                      "di precisione della sensibilità: la misura successiva dice quanto vale davvero.", fl=floor))
        n = int((m_old or {}).get("n", 0)) + 1
        if st.button(_T("Usa questa piastrina (passaggio {n})", n=n), type="primary", key="plate_meas_use"):
            pj["measure"] = {"a": res["a"], "thickness": res["thickness"], "pred_f0_db": res["pred_f0_db"],
                             "meas_f0_db": res["meas_f0_db"], "a_meas": float(a_m), "t_meas": float(t_m), "n": n,
                             "floor_db": floor, "file": getattr(up, "name", ""), "on": True}
            S["plate_meas_n"] = S.get("plate_meas_n", 0) + 1
            S.pop("plate_w_meas", None)                 # new keys of the inputs: the next pass starts from this plate
            apply(S)
            for k in ("plate_pdf", "plate_step"):
                S.pop(k, None)
            st.rerun()
