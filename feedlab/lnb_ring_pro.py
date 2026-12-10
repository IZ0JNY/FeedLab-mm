# SPDX-License-Identifier: GPL-3.0-or-later
"""Adapter ring for the LNB holder, mm-FeedLab PRO only (Ivan 9/12/2026).

The free editions use feedlab_core.lnb_ring as it is. The PRO edition adds, on top of the same ring (same halves,
screws, STEP/STL):

- **where the ring goes**: every cylindrical stretch of the feed's outside is a possible seat, not only the thinnest
  one. A Dual-Flare has a neck of 2–3 mm above the base and a long cylindrical body: the ring goes on the body. The
  app picks the thinnest stretch long enough for the screws (else the longest one); the user can pick another;
- **suggested height**: the free length of that stretch (capped at a holder collar's usual width), still editable;
- **standard collars**: a menu with the LNB holder collars found on the market (40 mm, 23 mm) or a custom value.
"""
from __future__ import annotations

import math
from pathlib import Path

import numpy as np

from feedlab_core import lnb_ring as L

MIN_SEAT = 10.0            # mm: a stretch shorter than this cannot hold an M3 ring (head counterbore + plastic)
H_MAX_SUGGEST = 30.0       # mm: an LNB holder collar is about 20–30 mm wide along the LNB
# LNB holder collars on the market: 40 mm is the European standard (Gibertini, Fracarro, TechniSat, Televes, …:
# «40 mm LNB holder»; Gibertini multifeed holders «23–40 mm»), 23 mm the small collar of some LNBs (23/40 mm adapters)
COLLARS = (40.0, 23.0)


def seats(geo, lam: float = 0.0, with_neck: bool = False) -> list[L.Neck]:
    """Cylindrical stretches of the feed's outside (constant outer radius), back to front, with their free parts
    (away from the connectors and at least one wavelength behind the mouth). The base plate at z = 0 is left out."""
    zap = float(geo.z_aperture)
    zs = np.linspace(0.0, zap, max(800, int(zap / 0.05) + 1))
    env = L._envelope(geo.polygons, zs)
    out, s = [], 0
    for i in range(1, len(zs) + 1):
        if i == len(zs) or abs(env[i] - env[s]) > 0.02 or env[i] <= 0:
            z0, z1 = float(zs[s]), float(zs[i - 1])
            if env[s] > 0 and z1 - z0 > 1.0 and z0 > 0.01 * zap:
                nk = L.Neck(d=round(2 * float(env[s]), 2), z0=z0, z1=z1)
                keep = list(L.keepouts(geo))
                if lam > 0 and z1 > zap - lam:                    # the mouth: plastic stays out of the field
                    keep.append((zap - lam, zap + 1.0))
                nk.free = L._free(nk, keep)
                if nk.free:
                    out.append(nk)
            s = i
    # the base plate (z = 0) is the first stretch when its outside is round: never a seat
    if out and out[0].z0 < 0.5:
        out = out[1:]
    # the steps of a tapered outside (Pickett-Potter) are no seats: stretches under 3 mm only when nothing else is
    longer = [s for s in out if free_len(s) >= 3.0]
    res = longer or out
    # with_neck: the thin stretch at the back stays in the list even when it is too short, so that the choice
    # «Sul collo / Sul corpo del feed» is always in sight with the reason next to it (Ivan 10/12/2026)
    if with_neck and out and out[0] not in res and len(out) > 1 and out[0].d < min(x.d for x in out[1:]):
        res = [out[0]] + res
    return res


def free_len(nk: L.Neck) -> float:
    return max((hi - lo for lo, hi in nk.free), default=0.0)


def best_seat(ss: list[L.Neck]) -> int:
    """Index of the seat the app proposes: the thinnest one long enough for the screws, else the longest."""
    if not ss:
        return -1
    ok = [i for i, s in enumerate(ss) if free_len(s) >= MIN_SEAT]
    if ok:
        return min(ok, key=lambda i: (ss[i].d, -free_len(ss[i])))
    return max(range(len(ss)), key=lambda i: free_len(ss[i]))


def seat_name(ss: list[L.Neck], i: int, lang: str | None = None) -> str:
    """«Sul collo» for the thin stretch at the back, «Sul corpo del feed» for the wider ones in front."""
    neck = len(ss) > 1 and ss[0].d < min(s.d for s in ss[1:])
    if neck and i == 0:
        return text("on_neck", lang)
    body = [k for k in range(len(ss)) if not (neck and k == 0)]
    return text("on_body", lang) + (f" ({body.index(i) + 1})" if len(body) > 1 else "")


def suggested_height(nk: L.Neck) -> float:
    """The free length of the seat, whole mm, between the smallest ring and a holder collar's usual width."""
    return float(min(max(math.floor(free_len(nk)), L.MIN_HEIGHT), H_MAX_SUGGEST))


# Screws the user can pick (Ivan 9/12): (size, with nut). The ring's outer Ø is the collar's, so the wall is fixed;
# the suggested screw is the largest that fits in it.
SCREW_CHOICES = (("M3", True), ("M2.5", True), ("M2", False))


def wall_need(size: str, nut: bool) -> float:
    """Minimum wall (and height) for this screw: head counterbore and nut pocket with plastic around them; no nut,
    1 mm each side of the counterbore (as in the core)."""
    sp = L.SCREWS[size]
    if nut:
        return max(sp["head"], sp["nut_af"] * 2 / math.sqrt(3)) + 2 * L.MIN_MEAT
    return sp["head"] + 2 * 1.0


def suggested_screw(d_in: float, d_out: float) -> int:
    """Index in SCREW_CHOICES of the largest screw whose wall fits, else the last (the smallest)."""
    for k, (size, nut) in enumerate(SCREW_CHOICES):
        if _fit(size, nut, d_in, d_out, 200.0):
            return k
    return len(SCREW_CHOICES) - 1


def _fit(size: str, nut: bool, d_in: float, d_out: float, h: float):
    """(length, seat distance s) of this screw in this ring, or None when the wall is too thin."""
    sp = L.SCREWS[size]
    ri, ro = d_in / 2, d_out / 2
    w = ro - ri
    rm = (ri + ro) / 2
    c = math.sqrt(max(ro * ro - rm * rm, 0.0))
    need = wall_need(size, nut)
    if w < need or h < need:
        return None
    if nut:
        s_max = c - max(sp["head_h"], sp["nut_h"]) - 0.5
        ok = [n for n in L.SCREW_LENGTHS if max(L.MIN_MEAT + L.KERF / 2, 2.0) <= (n - sp["nut_h"]) / 2 <= s_max]
        return (L._pick(ok), (L._pick(ok) - sp["nut_h"]) / 2) if ok else None
    d = float(size.lstrip("M"))
    s = min(c - sp["head_h"] - 0.5, max(2.0, 0.45 * c))
    ok = [n for n in L.SCREW_LENGTHS if max(2.5 * d, 4.0) <= n - s <= c - 1.0]
    return (L._pick(ok), s) if s >= 2.0 and ok else None


def design(nk: L.Neck, d_out: float, height: float, choice: int | None = None) -> L.Ring:
    """The core ring (same halves and files) on this seat, with the screw picked by the user (None: suggested).
    The height rises by itself to the minimum the screw needs."""
    if choice is None:
        choice = suggested_screw(nk.d, float(d_out))
    size, nut = SCREW_CHOICES[choice]
    if (float(d_out) - nk.d) / 2 >= wall_need(size, nut):
        height = max(float(height), wall_need(size, nut))
    height = float(min(max(height, L.MIN_HEIGHT), L.MAX_HEIGHT))
    z, fits = L.place(nk, height)
    r = L.Ring(d_in=nk.d, d_out=float(d_out), height=height, z=z)
    if r.wall < 1.0:
        r.warnings.append(("too_thin", dict(d=nk.d, m=nk.d + 2.0)))
        return r
    if r.wall < 2.0:
        r.warnings.append(("thin", dict(w=r.wall)))
    if not fits:
        r.warnings.append(("too_tall_pro", dict(L=free_len(nk), h=height)))
    got = _fit(size, nut, nk.d, r.d_out, height)
    if got:
        r.screw, r.nut = size, nut
        r.screw_len, r.s = got
    else:
        need = wall_need(size, nut)
        r.warnings.append(("screw_wall_nut" if nut else "screw_wall_tap",
                           dict(s=size, n=need, w=r.wall, d=math.ceil((nk.d + 2 * need) * 10) / 10)))
    return r


TEXTS = {
    "intro": {
        "it": "Un anello stampato in 3D che si chiude attorno a un tratto cilindrico del feed, così il feed si fissa "
              "nel porta LNB della parabola come un normale LNB. Scegli il collare del porta LNB (40 mm nelle "
              "parabole satellitari) e l'altezza, che l'app ti suggerisce in base al tratto libero; il diametro "
              "interno è quello del feed. L'anello è **apribile**: due metà che si chiudono con due viti, con il dado o "
              "avvitate nella plastica secondo la vite scelta qui sotto.",
        "en": "A 3D-printed ring that closes around a cylindrical stretch of the feed, so the feed is clamped in the "
              "dish's LNB holder like an ordinary LNB. Pick the LNB holder's collar (40 mm on satellite dishes) and "
              "the height, which the app suggests from the free stretch; the inner diameter is the feed's. The ring "
              "**opens**: two halves closed with two screws, with nuts or driven into the plastic, depending on the "
              "screw chosen below.",
    },
    "seat": {"it": "Dove si monta l'anello", "en": "Where the ring goes"},
    "seat_help": {"it": "I tratti cilindrici del feed. L'app propone il più sottile abbastanza lungo per le viti; "
                        "la bocca e i connettori restano liberi.",
                  "en": "The cylindrical stretches of the feed. The app proposes the thinnest one long enough for "
                        "the screws; the mouth and the connectors stay clear."},
    "seat_opt": {"it": "Ø {d:.2f} mm, z = {z0:.0f}–{z1:.0f} mm (libero {L:.0f} mm)",
                 "en": "Ø {d:.2f} mm, z = {z0:.0f}–{z1:.0f} mm ({L:.0f} mm free)"},
    "seat_best": {"it": " ✓ consigliato", "en": " ✓ suggested"},
    "no_neck": {"it": "questo feed non ha un collo cilindrico", "en": "this feed has no cylindrical neck"},
    "too_short": {"it": "troppo corto: {L:.1f} mm, ne servono {m:.0f}", "en": "too short: {L:.1f} mm, {m:.0f} needed"},
    "seat_no": {"it": "Qui l'anello non si può montare ({why}). Scegli il tratto ✓ consigliato.",
                "en": "The ring cannot go here ({why}). Pick the ✓ suggested stretch."},
    "on_neck": {"it": "Sul collo", "en": "On the neck"},
    "on_body": {"it": "Sul corpo del feed", "en": "On the feed body"},
    "no_seat": {"it": "Questo feed non ha un tratto cilindrico dove stringere l'anello.",
                "en": "This feed has no cylindrical stretch to clamp the ring on."},
    "short_seat": {"it": "Il tratto cilindrico più lungo è di soli {L:.0f} mm: l'anello viene basso. **Allunga il "
                         "collo del feed** (guida d'ingresso, scheda 📐 Progetto feed) per un anello più robusto.",
                   "en": "The longest cylindrical stretch is only {L:.0f} mm: the ring comes out short. **Make the "
                         "feed neck longer** (input guide, 📐 Feed design tab) for a sturdier ring."},
    "collar": {"it": "Collare del porta LNB", "en": "LNB holder collar"},
    "collar_help": {"it": "Ø interno del collare del porta LNB. 40 mm è lo standard europeo (Gibertini, Fracarro, "
                          "TechniSat, Televes…); 23 mm il collare piccolo di alcuni LNB. Se il tuo è diverso, "
                          "scegli «Altro» e misuralo col calibro.",
                    "en": "Inner Ø of the LNB holder's collar. 40 mm is the European standard (Gibertini, Fracarro, "
                          "TechniSat, Televes…); 23 mm is the small collar of some LNBs. If yours is different, "
                          "pick «Other» and measure it with a caliper."},
    "collar_40": {"it": "40 mm (standard europeo)", "en": "40 mm (European standard)"},
    "collar_23": {"it": "23 mm (collare piccolo)", "en": "23 mm (small collar)"},
    "collar_other": {"it": "Altro…", "en": "Other…"},
    "height_help": {"it": "Suggerita: il tratto libero del feed ({L:.0f} mm), al massimo {m:.0f} mm (un collare di "
                          "porta LNB è largo circa 20–30 mm). Puoi cambiarla.",
                    "en": "Suggested: the free stretch of the feed ({L:.0f} mm), at most {m:.0f} mm (an LNB holder "
                          "collar is about 20–30 mm wide). You can change it."},
    "d_in": {"it": "Diametro interno = feed: **{d:.2f} mm**", "en": "Inner diameter = feed: **{d:.2f} mm**"},
    "too_tall_pro": {"it": "Il tratto libero è lungo {L:.0f} mm e l'anello è alto {h:.0f} mm: così tocca la tromba, "
                           "la bocca o un connettore. Abbassalo ad almeno {L:.0f} mm.",
                     "en": "The free stretch is {L:.0f} mm long and the ring is {h:.0f} mm tall: it touches the "
                           "horn, the mouth or a connector. Make it {L:.0f} mm or less."},
    "placed": {"it": "Nel 3D l'anello è al centro del tratto libero (z = {z0:.0f}–{z1:.0f} mm). Nella parabola lo fai "
                     "scorrere finché il centro di fase del feed è nel fuoco.",
               "en": "In the 3D the ring is in the middle of the free stretch (z = {z0:.0f}–{z1:.0f} mm). On the "
                     "dish you slide it until the feed's phase centre is at the focus."},
    "screw_pick": {"it": "Viti", "en": "Screws"},
    "screw_M3_nut": {"it": "M3 con dado", "en": "M3 with nut"},
    "screw_M2.5_nut": {"it": "M2.5 con dado", "en": "M2.5 with nut"},
    "screw_M2_tap": {"it": "M2 avvitata nella plastica", "en": "M2 driven into the plastic"},
    "screw_best": {"it": " (consigliata)", "en": " (suggested)"},
    "screw_wall_nut": {"it": "Con {s} e dado la parete deve essere almeno {n:.1f} mm: qui è {w:.1f} mm. Scegli un "
                             "collare più grande (Altro, almeno {d:.1f} mm) o un'altra vite.",
                       "en": "With {s} and nut the wall must be at least {n:.1f} mm: here it is {w:.1f} mm. Pick a "
                             "larger collar (Other, at least {d:.1f} mm) or another screw."},
    "screw_wall_tap": {"it": "Con {s} avvitata nella plastica la parete deve essere almeno {n:.1f} mm: qui è "
                             "{w:.1f} mm. Scegli un collare più grande (Altro, almeno {d:.1f} mm) o un'altra vite.",
                       "en": "With {s} driven into the plastic the wall must be at least {n:.1f} mm: here it is "
                             "{w:.1f} mm. Pick a larger collar (Other, at least {d:.1f} mm) or another screw."},
    "fig_title": {"it": "Anello adattatore sul feed", "en": "Adapter ring on the feed"},
}


def _on_feed(s: str) -> str:
    """The free ring texts say «collo»/«neck»; in the PRO the ring may sit on the body too (Ivan 9/12)."""
    for a, b in (("serra il collo", "serra il feed"), ("clamps the ring on the neck", "clamps the ring on the feed"),
                 ("come stanno sul collo", "come stanno sul feed"), ("sit on the neck", "sit on the feed")):
        s = s.replace(a, b)
    return s


def text(key: str, lang: str | None = None, **kw) -> str:
    if key not in TEXTS:
        return L.text(key, lang, **kw)
    if lang is None:
        try:
            from feedlab_core.i18n import get_lang
            lang = get_lang()
        except Exception:
            lang = "it"
    t = TEXTS[key].get(lang) or TEXTS[key]["it"]
    return t.format(**kw) if kw else t


def render(st, geo, f_ghz: float, feed_mesh, workdir: str | Path, file_base: str = "anello_lnb", key: str = "lnbp",
           feed_color: str = "#b5a642", file_name=None, lang=None) -> L.Ring | None:
    """The «Anello porta LNB» tab of the PRO edition."""
    st.header(L.text("header", lang))
    st.markdown(text("intro", lang))
    if not L.is_round(geo):
        st.info(L.text("not_round", lang))
        return None
    ss = seats(geo, lam=299.792458 / float(f_ghz) if f_ghz else 0.0, with_neck=True)
    if not ss:
        st.info(text("no_seat", lang))
        return None
    b = best_seat(ss)

    def bad(k):                           # why this seat cannot take the ring ("" = it can)
        if k < 0:
            return text("no_neck", lang)
        if k != b and free_len(ss[k]) < MIN_SEAT:
            return text("too_short", lang, L=free_len(ss[k]), m=MIN_SEAT)
        return ""

    labels = {k: seat_name(ss, k, lang) + " · " + text("seat_opt", lang, d=s.d, z0=s.z0, z1=s.z1, L=free_len(s))
              + (text("seat_best", lang) if k == b else "") + (" · ✗ " + bad(k) if bad(k) else "")
              for k, s in enumerate(ss)}
    keys = list(range(len(ss)))
    if not (len(ss) > 1 and ss[0].d < min(x.d for x in ss[1:])):     # no neck: the choice is still in sight
        labels[-1] = text("on_neck", lang) + " · ✗ " + bad(-1)
        keys = [-1] + keys
    sig_geo = "_".join(f"{s.d:.2f}" for s in ss)
    # Ivan 9-10/12: the choice neck / feed body always in plain sight; a seat that cannot take the ring says why
    i = st.radio(text("seat", lang), keys, index=keys.index(b), format_func=lambda k: labels[k],
                 key=f"{key}_seat_{sig_geo}", help=text("seat_help", lang))
    if bad(i):
        st.warning(text("seat_no", lang, why=bad(i)))
        return None
    nk = ss[i]
    if free_len(nk) < MIN_SEAT:
        st.warning(text("short_seat", lang, L=free_len(nk)))
    c = st.columns(3, vertical_alignment="bottom")
    opts = [d for d in COLLARS if d >= nk.d + 4.0] + [None]
    names = {40.0: text("collar_40", lang), 23.0: text("collar_23", lang), None: text("collar_other", lang)}
    pick = c[0].selectbox(text("collar", lang), opts, format_func=lambda d: names[d], key=f"{key}_col_{nk.d:.2f}",
                          help=text("collar_help", lang))
    if pick is None:
        d_out = c[0].number_input(L.text("d_out", lang), min_value=float(math.floor(nk.d)) + 1.0, max_value=1000.0,
                                  value=float(L.default_d_out(nk.d)), step=0.5, format="%.1f",
                                  key=f"{key}_dout_{nk.d:.2f}")
    else:
        d_out = pick
    h_sug = suggested_height(nk)
    height = c[1].number_input(L.text("height", lang), min_value=L.MIN_HEIGHT, max_value=L.MAX_HEIGHT, value=h_sug,
                               step=1.0, format="%.0f", key=f"{key}_h_{nk.d:.2f}_{nk.z0:.1f}_{h_sug:.0f}",
                               help=text("height_help", lang, L=free_len(nk), m=H_MAX_SUGGEST))
    c[2].markdown(text("d_in", lang, d=nk.d))
    best = suggested_screw(nk.d, float(d_out))
    names_s = [text(f"screw_{sz}_{'nut' if nut else 'tap'}", lang) + (text("screw_best", lang) if k == best else "")
               for k, (sz, nut) in enumerate(SCREW_CHOICES)]
    choice = st.radio(text("screw_pick", lang), range(len(SCREW_CHOICES)), index=best,
                      format_func=lambda k: names_s[k], horizontal=True, key=f"{key}_scr_{nk.d:.2f}_{d_out:.1f}")
    r = design(nk, d_out, height, choice)
    for k, kw in r.warnings:
        (st.error if k == "too_thin" else st.warning)(text(k, lang, **kw))
    if r.wall < 1.0:
        return r
    if r.screw:
        st.success(_on_feed(L.text("screws", lang, s=r.screw, L=r.screw_len, k=L.KERF) if r.nut else
                   L.text("screws_tap", lang, s=r.screw, L=r.screw_len, k=L.KERF, p=L.SCREWS[r.screw]["pilot"])))
    st.caption(text("placed", lang, z0=r.z, z1=r.z + r.height))
    opened = st.toggle(L.text("open", lang), False, key=f"{key}_open")
    try:
        v, f = feed_mesh()
        fig = L.figure(v, f, r, opened=max(12.0, 0.4 * r.d_out) if opened else 0.0, feed_color=feed_color,
                       lang=lang)
        fig.update_layout(title=text("fig_title", lang))
        st.plotly_chart(fig, width="stretch", key=f"{key}_fig")
    except Exception as e:                                          # the 3D is a help: the files work anyway
        st.warning(f"3D: {e}")
    st.markdown(_on_feed(L.text("files", lang)))
    base = file_name(st, file_base) if file_name else file_base
    wd = Path(workdir)
    wd.mkdir(parents=True, exist_ok=True)
    sig = f"{r.d_in:.2f}_{r.d_out:.2f}_{r.height:.2f}"
    c = st.columns(2, vertical_alignment="bottom")
    if c[0].button(L.text("gen_step", lang), key=f"{key}_gstep"):
        with st.spinner("OpenCascade…"):
            st.session_state[f"{key}_step"] = (sig, L.export_step(r, wd / "lnb_ring.step").read_bytes())
    got = st.session_state.get(f"{key}_step")
    if got and got[0] == sig:
        c[0].download_button(L.text("dl_step", lang), got[1], file_name=base + ".stp", mime="model/step",
                             key=f"{key}_dstep")
    if c[1].button(L.text("gen_stl", lang), key=f"{key}_gstl"):
        with st.spinner("OpenCascade…"):
            st.session_state[f"{key}_stl"] = (sig, L.export_stl(r, wd / "lnb_ring.stl").read_bytes())
    got = st.session_state.get(f"{key}_stl")
    if got and got[0] == sig:
        c[1].download_button(L.text("dl_stl", lang), got[1], file_name=base + ".stl", mime="model/stl",
                             key=f"{key}_dstl")
    with st.expander(L.text("mat_title", lang), expanded=True):
        st.markdown(L.text("mat_body", lang))
    return r
