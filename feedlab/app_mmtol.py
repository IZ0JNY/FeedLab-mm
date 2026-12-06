# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Ivan De Cesaris, IZ0JNY
"""Laboratory, 122/134/241 GHz only: Monte Carlo of the whole feed (feed + plate + flange) and the return loss of
the flange misalignment, with UG-387 or IEEE 1785.2 pins. The engine is feedlab.mmtol."""
from __future__ import annotations

import numpy as np
import plotly.graph_objects as go
import streamlit as _st

from feedlab import mmtol

from feedlab_core import i18n, plate, product

st = i18n.wrap(_st)

# interface texts of this section (italiano, English)
TEXTS = [
    ("📏 Tolleranze in banda millimetrica: feed + piastrina + flangia",
     "📏 Millimetre-wave tolerances: feed + plate + flange"),
    ("A {f:g} GHz pochi µm contano: mm-FeedLab fa variare ogni quota lavorata del feed e della piastrina dentro ±t, "
     "sposta la flangia {wg} dentro il gioco delle spine e mostra come si distribuiscono S11 dell'insieme "
     "(guida → piastrina → feed) e guadagno dei pezzi prodotti (Monte Carlo).",
     "At {f:g} GHz a few µm matter: mm-FeedLab varies every machined dimension of the feed and of the plate within ±t, "
     "shifts the {wg} flange within the play of the pins and shows how the S11 of the assembly "
     "(waveguide → plate → feed) and the gain of the parts produced are spread (Monte Carlo)."),
    ("Tolleranza di lavorazione ± (µm)", "Machining tolerance ± (µm)"),
    ("Distribuzione delle quote", "Distribution of the dimensions"),
    ("Normale, ±t = 3σ (CNC capace)", "Normal, ±t = 3σ (capable CNC)"),
    ("Allineamento della flangia", "Flange alignment"),
    ("UG-387 con spine standard (gioco tipico 71 µm, Kerr)", "UG-387 with standard pins (typical play 71 µm, Kerr)"),
    ("UG-387 al limite delle tolleranze MIL (152 µm)", "UG-387 at the limit of the MIL tolerances (152 µm)"),
    ("IEEE 1785.2 con spine di precisione (≈ 25 µm)", "IEEE 1785.2 with precision dowels (≈ 25 µm)"),
    ("Spostamento massimo della flangia (µm)", "Largest flange offset (µm)"),
    ("lo spostamento laterale tra la guida e la piastrina può arrivare fin qui, in qualsiasi direzione",
     "the lateral offset between the waveguide and the plate can reach this value, in any direction"),
    ("S11 nominale dell'insieme (dB)", "Nominal S11 of the assembly (dB)"),
    ("S11 della piastrina ottimizzata insieme al feed (openEMS); la sua fase non è nota e nel Monte Carlo è casuale",
     "S11 of the plate optimised with the feed (openEMS); its phase is not known and is random in the Monte Carlo"),
    ("Perdita di guadagno ammessa (dB)", "Accepted gain loss (dB)"),
    ("🎲 Analizza feed + piastrina + flangia", "🎲 Analyse feed + plate + flange"),
    ("modello delle tolleranze…", "tolerance model…"),
    ("simulazione {i}/{n}", "simulation {i}/{n}"),
    ("La piastrina WR non è disponibile per questo feed: {e}", "The WR plate is not available for this feed: {e}"),
    ("Resa", "Yield"),
    ("pezzi con S11 ≤ {s} dB e guadagno al massimo {g} dB sotto il nominale",
     "parts with S11 ≤ {s} dB and gain at most {g} dB below nominal"),
    ("S11 tipico (50%)", "Typical S11 (50%)"),
    ("S11 peggiore (95%)", "Worst S11 (95%)"),
    ("Guadagno dBi (5–95%)", "Gain dBi (5–95%)"),
    ("con la perdita di disadattamento", "including the mismatch loss"),
    ("Chi pesa di più sull'S11", "What weighs most on the S11"),
    ("Parte", "Part"),
    ("Riflessione aggiunta (95% dei pezzi)", "Added reflection (95% of the parts)"),
    ("Quote del feed (profilo della guida circolare)", "Feed dimensions (circular-guide profile)"),
    ("Quote della piastrina (a, b, raggio, profondità)", "Plate dimensions (a, b, radius, depth)"),
    ("Spostamento della flangia {wg}", "{wg} flange offset"),
    ("Spostamento tra le piastrine impilate", "Offset between the stacked plates"),
    ("pezzi", "parts"),
    ("S11 dell'insieme (dB)", "S11 of the assembly (dB)"),
    ("{n} simulazioni rapide del feed (modello quadratico, come nelle tolleranze qui sopra) · piastrina con un "
     "modello a linee calibrato sul progetto nominale (vale per le variazioni, non per la piastrina nominale) · "
     "flangia con mode matching delle due guide rettangolari. Lo spostamento tra piastrina e feed non è nel modello.",
     "{n} fast simulations of the feed (quadratic model, as in the tolerances above) · plate with a line model "
     "calibrated on the nominal design (valid for the changes, not for the nominal plate) · flange with mode "
     "matching of the two rectangular guides. The offset between plate and feed is not in the model."),
    ("🔩 Disallineamento della flangia: return loss", "🔩 Flange misalignment: return loss"),
    ("Return loss del solo spostamento tra la flangia {wg} e la finestra della piastrina "
     "({a:.3f} × {b:.3f} mm), a {f:g} GHz. Il return loss più basso tra quelli delle due direzioni è il caso peggiore.",
     "Return loss of the offset alone between the {wg} flange and the plate window ({a:.3f} × {b:.3f} mm), "
     "at {f:g} GHz. The lower of the two directions is the worst case."),
    ("lungo b (piano E)", "along b (E plane)"),
    ("lungo a (piano H)", "along a (H plane)"),
    ("Spostamento laterale (µm)", "Lateral offset (µm)"),
    ("Return loss (dB)", "Return loss (dB)"),
    ("Flangia", "Flange"),
    ("Spostamento massimo", "Largest offset"),
    ("Return loss {wg} → {wg}, lungo b", "Return loss {wg} → {wg}, along b"),
    ("Return loss del solo disallineamento al massimo spostamento, direzione peggiore: **{rl:.1f} dB**; "
     "con lo spostamento a caso dentro il gioco: 95% dei montaggi sopra **{p:.1f} dB**.",
     "Return loss of the misalignment alone at the largest offset, worst direction: **{rl:.1f} dB**; "
     "with a random offset within the play: 95% of the assemblies above **{p:.1f} dB**."),
    ("Riferimenti: A. R. Kerr, *The Ring-Centered Waveguide Flange for Submillimeter Wavelengths*, ISSTT 2009 "
     "(71 µm in WR-3 → circa 19 dB; questo modello: 18.4 dB a 330 GHz) · IEEE Std 1785.2: interfacce compatibili "
     "UG-387 con spine di precisione; il limite esatto dello spostamento è nella norma, qui ≈ 25 µm.",
     "References: A. R. Kerr, *The Ring-Centered Waveguide Flange for Submillimeter Wavelengths*, ISSTT 2009 "
     "(71 µm in WR-3 → about 19 dB; this model: 18.4 dB at 330 GHz) · IEEE Std 1785.2: UG-387 compatible "
     "interfaces with precision dowels; the exact offset limit is in the standard, here ≈ 25 µm."),
    ("Calcola il return loss del disallineamento", "Compute the return loss of the misalignment"),
]


def _register_texts():
    """This section's texts join the program's own ones (feedlab_core.product.TEXTS)."""
    have = {e[0] for e in product.TEXTS}
    new = [e for e in TEXTS if e[0] not in have]
    if new:
        product.TEXTS.extend(new)
        i18n._tables.clear()
        i18n._tr_cached.cache_clear()
        if i18n.get_lang() != "it":
            i18n.set_lang(i18n.get_lang())


_register_texts()


def _T(tpl: str, **kw) -> str:
    return i18n.tr(tpl).format(**kw)


def _plate_now(S, f_ghz, wg):
    rf = S.get("plate_rf")
    if not rf:
        raise ValueError("Ø")
    pol, dcirc, rr, opt = rf
    return plate.design_plate(f_ghz, wg, dcirc, pol, rr, opt)


def render(S, kind, sc, lab_over, _fdd):
    """The section in the Laboratory (only at 122, 134 and 241 GHz)."""
    f = float(S.f_ghz)
    if not mmtol.is_mm_band(f) or kind not in mmtol.tolerance.TOL_KEYS:
        return
    wg = S.get("wr_wg") or mmtol.default_wr(f)
    st.divider()
    st.subheader("📏 Tolleranze in banda millimetrica: feed + piastrina + flangia")
    st.caption(_T("A {f:g} GHz pochi µm contano: mm-FeedLab fa variare ogni quota lavorata del feed e della piastrina "
                  "dentro ±t, sposta la flangia {wg} dentro il gioco delle spine e mostra come si distribuiscono S11 "
                  "dell'insieme (guida → piastrina → feed) e guadagno dei pezzi prodotti (Monte Carlo).", f=f, wg=wg))
    try:
        pl = _plate_now(S, f, wg)
    except Exception as e:                     # noqa: BLE001
        st.info(_T("La piastrina WR non è disponibile per questo feed: {e}", e=e))
        return
    c = st.columns(3, vertical_alignment="bottom")
    tol_um = c[0].number_input("Tolleranza di lavorazione ± (µm)", 1.0, 100.0,
                               float(round(1000 * mmtol.tolerance_mm(f), 1)), 1.0, format="%.0f", key="mmt_tol")
    dist = c[1].selectbox("Distribuzione delle quote", ["uniform", "normal"], key="mmt_dist",
                          format_func=lambda d: i18n.tr({"uniform": "Uniforme in ±t (prudente)",
                                                         "normal": "Normale, ±t = 3σ (CNC capace)"}[d]))
    fl = c[2].selectbox("Allineamento della flangia", list(mmtol.FLANGE_PRESETS), key="mmt_flange",
                        format_func=lambda k: i18n.tr(mmtol.FLANGE_PRESETS[k][1]))
    c = st.columns(4, vertical_alignment="bottom")
    r_um = c[0].number_input("Spostamento massimo della flangia (µm)", 0.0, 300.0,
                             float(mmtol.FLANGE_PRESETS[fl][0]), 1.0, format="%.0f", key=f"mmt_r_{fl}",
                             help="lo spostamento laterale tra la guida e la piastrina può arrivare fin qui, in qualsiasi direzione")
    s11n = c[1].number_input("S11 nominale dell'insieme (dB)", -60.0, -10.0, -30.0, 1.0, key="mmt_s11n",
                             help="S11 della piastrina ottimizzata insieme al feed (openEMS); la sua fase non è nota e nel Monte Carlo è casuale")
    s11lim = c[2].slider("S11 massimo accettato (dB)", -35, -10, -20, key="mmt_s11lim")
    gbud = c[3].number_input("Perdita di guadagno ammessa (dB)", 0.01, 1.0, 0.1, 0.01, key="mmt_gbud")
    if st.button("🎲 Analizza feed + piastrina + flangia", key="mmt_go"):
        bar = st.progress(0.0, i18n.tr("modello delle tolleranze…"))
        rep = mmtol.analyse_system(kind, f, sc, lab_over, pl, wg, tol_um, dist, fl, r_um, s11n,
                                   gain_budget_db=gbud, s11_limit_db=s11lim, wall=S.wall, fD_design=_fdd,
                                   progress=lambda i, n: bar.progress(min(i / n, 1.0), _T("simulazione {i}/{n}", i=i, n=n)))
        bar.empty()
        S["mmt_rep"] = (kind, f, wg, rep)
    if S.get("mmt_rep") and S["mmt_rep"][:3] == (kind, f, wg):
        _show_system(S["mmt_rep"][3])
    _flange_section(S, f, wg, pl, r_um)


def _show_system(rep):
    s, g = rep.stats["s11_db"], rep.stats["gain_eff_dbi"]
    m = st.columns(4)
    m[0].metric("Resa", f"{100 * rep.yield_frac:.1f} %",
                help=_T("pezzi con S11 ≤ {s} dB e guadagno al massimo {g} dB sotto il nominale",
                        s=rep.spec["s11_limit_db"], g=rep.spec["gain_budget_db"]))
    m[1].metric("S11 tipico (50%)", f"{s['p50']:.1f} dB")
    m[2].metric("S11 peggiore (95%)", f"{s['p95']:.1f} dB")
    m[3].metric("Guadagno dBi (5–95%)", f"{g['p05']:.2f}–{g['p95']:.2f}", help="con la perdita di disadattamento")
    fig = go.Figure()
    fig.add_trace(go.Histogram(x=rep.samples["s11_db"], nbinsx=60))
    fig.add_vline(x=rep.spec["s11_limit_db"], line_dash="dot")
    fig.update_layout(height=250, xaxis_title=i18n.tr("S11 dell'insieme (dB)"), yaxis_title=i18n.tr("pezzi"),
                      margin=dict(t=20, b=30), showlegend=False)
    st.plotly_chart(fig, width="stretch")
    st.markdown(i18n.tr("**Chi pesa di più sull'S11**"))
    rows = [(i18n.tr("Quote del feed (profilo della guida circolare)"), rep.share["feed"]),
            (i18n.tr("Quote della piastrina (a, b, raggio, profondità)"), rep.share["plate"]),
            (_T("Spostamento della flangia {wg}", wg=rep.wg), rep.share["flange"])]
    st.dataframe([{i18n.tr("Parte"): p, i18n.tr("Riflessione aggiunta (95% dei pezzi)"): f"{v:.1f} dB"}
                  for p, v in sorted(rows, key=lambda r: -r[1])], hide_index=True, width="stretch")
    st.caption(_T("{n} simulazioni rapide del feed (modello quadratico, come nelle tolleranze qui sopra) · piastrina "
                  "con un modello a linee calibrato sul progetto nominale (vale per le variazioni, non per la piastrina "
                  "nominale) · flangia con mode matching delle due guide rettangolari. Lo spostamento tra piastrina e "
                  "feed non è nel modello.", n=rep.n_runs))


def _flange_section(S, f, wg, pl, r_um):
    st.markdown(i18n.tr("**🔩 Disallineamento della flangia: return loss**"))
    key = (f, wg, round(pl.a, 4), round(pl.b, 4), r_um)
    if st.button("Calcola il return loss del disallineamento", key="mmt_fl_go"):
        S["mmt_fl"] = (key, mmtol.flange_misalignment(wg, f, max(r_um, 1.0), window=(pl.a, pl.b)))
    if not (S.get("mmt_fl") and S["mmt_fl"][0] == key):
        return
    fr = S["mmt_fl"][1]
    st.caption(_T("Return loss del solo spostamento tra la flangia {wg} e la finestra della piastrina "
                  "({a:.3f} × {b:.3f} mm), a {f:g} GHz. Il return loss più basso tra quelli delle due direzioni è il "
                  "caso peggiore.", wg=wg, a=fr.window[0], b=fr.window[1], f=f))
    fig = go.Figure()
    x = fr.offsets_um[1:]
    fig.add_trace(go.Scatter(x=x, y=fr.rl_e[1:], name=i18n.tr("lungo b (piano E)"), mode="lines+markers"))
    fig.add_trace(go.Scatter(x=x, y=fr.rl_h[1:], name=i18n.tr("lungo a (piano H)"), mode="lines+markers"))
    for k, (v, _) in mmtol.FLANGE_PRESETS.items():
        if v <= x[-1]:
            fig.add_vline(x=v, line_dash="dot", annotation_text={"ug387": "UG-387", "ug387_max": "MIL max",
                                                                  "ieee1785": "IEEE 1785.2"}[k])
    fig.update_layout(height=300, xaxis_title=i18n.tr("Spostamento laterale (µm)"),
                      yaxis_title=i18n.tr("Return loss (dB)"), margin=dict(t=30, b=30))
    st.plotly_chart(fig, width="stretch")
    st.markdown(_T("Return loss del solo disallineamento al massimo spostamento, direzione peggiore: **{rl:.1f} dB**; "
                   "con lo spostamento a caso dentro il gioco: 95% dei montaggi sopra **{p:.1f} dB**.",
                   rl=fr.rl_worst_at_max, p=float(np.percentile(fr.rl_mc, 5))))
    st.dataframe([{i18n.tr("Flangia"): i18n.tr(lbl), i18n.tr("Spostamento massimo"): f"{v:.0f} µm",
                   _T("Return loss {wg} → {wg}, lungo b", wg=wg): f"{fr.presets[k]:.1f} dB"}
                  for k, (v, lbl) in mmtol.FLANGE_PRESETS.items()], hide_index=True, width="stretch")
    st.caption(i18n.tr("Riferimenti: A. R. Kerr, *The Ring-Centered Waveguide Flange for Submillimeter Wavelengths*, "
                       "ISSTT 2009 (71 µm in WR-3 → circa 19 dB; questo modello: 18.4 dB a 330 GHz) · IEEE Std 1785.2: "
                       "interfacce compatibili UG-387 con spine di precisione; il limite esatto dello spostamento è "
                       "nella norma, qui ≈ 25 µm."))
