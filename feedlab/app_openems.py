"""Tab "Full-wave openEMS" of the mm-FeedLab app: optional deep analysis with openEMS on this PC.

Four parts: guided installation of openEMS, new analysis (single run, mesh convergence, parameter sweep),
background simulations with progress, results (deep analysis, comparisons, report and exports).
"""
from __future__ import annotations

import contextlib
import io
import json
import os
import re
import sys
import time
import zipfile
from pathlib import Path

import numpy as np
import plotly.graph_objects as go
import streamlit as _st

from feedlab_core import filenames as _filenames
import feedlab
from feedlab import diagnostics as _diag
from feedlab_core import i18n
from feedlab_core import deep_analysis, explore, geometry, materials, openems_local, openems_sim, openems_why, spacemap, wizard
from feedlab_core.waveguide import wavelength_mm

st = i18n.wrap(_st)

LUDWIG3_HELP = ("**Ludwig-3** è la definizione standard di co-polare e cross-polare (A. C. Ludwig, 1973). Equivale a una "
                "misura in camera anecoica con una sonda lineare allineata alla polarizzazione del feed e spostata "
                "attorno al feed senza ruotarla: il **co-polare** è quello che la sonda riceve allineata, il "
                "**cross-polare** quello che riceve ruotata di 90°.\n\n"
                "- φ = 0° e φ = 90° sono i piani E e H; il piano a **45°** è il caso peggiore per il cross-polare.\n"
                "- Un cross-polare intorno a **−40 dB** sotto il massimo vuol dire un feed molto pulito; verso −20 dB "
                "si perde guadagno e isolamento tra le polarizzazioni.")

STATE_IT = {"done": "✅ completata", "running": "⏳ in corso", "queued": "🕒 in coda", "error": "❌ errore",
            "pending": "📋 coda da avviare",
            "stopped": "⏹️ fermata", "interrotto": "⚠️ interrotta", "nuovo": "📝 solo script",
            "reconnect": "🔄 sul server, ricollego…"}

OLD_OPENEMS = ("Questa versione di openEMS è troppo vecchia: manca AddCircWaveGuidePort (porta in guida circolare), "
               "che serve ai feed tondi. Aggiorna openEMS all'ultima versione dalla sezione ① Installazione openEMS.")

_fragment = getattr(_st, "fragment", None)


def _auto(run_every):
    """st.fragment(run_every=...) when available (auto refresh of a part of the page)."""
    def deco(fn):
        if _fragment is None:
            return fn
        return _fragment(run_every=run_every)(fn)
    return deco


def _key(path):
    p = Path(path)
    p = p / "results.json" if p.is_dir() else p
    return str(p), p.stat().st_mtime


@_st.cache_data(show_spinner=False, max_entries=64)
def _analyze_c(path: str, mtime: float, spec: tuple):
    return deep_analysis.analyze(deep_analysis.load(path), deep_analysis.DishSpec(*spec))


def _analyze_cached(path: str, mtime: float, spec: tuple):
    # the spinner text of st.cache_data is fixed when the module loads: never translated (Ivan 11/12/2026)
    with _st.spinner(i18n.tr("Analisi dei risultati…")):
        return _analyze_c(path, mtime, spec)


@_st.cache_data(show_spinner=False, max_entries=64)
def _fast_cached(path: str, mtime: float):
    return deep_analysis.compare_fast_model(deep_analysis.load(path))


@_st.cache_data(show_spinner=False, max_entries=256)
def _dish_cached(path: str, mtime: float, f_ghz: float, spec: tuple):
    r = deep_analysis.load(path)
    return deep_analysis.dish_performance(r.ff_at(f_ghz).pattern(), f_ghz, deep_analysis.DishSpec(*spec))


@_st.cache_data(show_spinner=False, max_entries=32)
def _compare_c(items: tuple, spec: tuple):
    return deep_analysis.compare([(lab, deep_analysis.load(p)) for lab, p, _ in items], deep_analysis.DishSpec(*spec))


def _compare_cached(items: tuple, spec: tuple):
    with _st.spinner(i18n.tr("Confronto delle simulazioni…")):
        return _compare_c(items, spec)


def _spec_tuple(spec):
    from dataclasses import astuple
    return astuple(spec)


def _fmt_time(s):
    if s is None:
        return "—"
    s = float(s)
    return f"{s / 3600:.1f} h" if s > 5400 else f"{s / 60:.0f} min" if s > 90 else f"{s:.0f} s"


def _env_state(S, refresh=False):
    if refresh or "oems_env" not in S:
        inst = openems_local.find_install()
        py = openems_local.find_working_python(inst) if inst.found else None
        own = openems_local.own_python()
        info = openems_local.py_info(own) if own else {}
        env = {"inst": inst, "py": py, "own_tag": info.get("tag", ""), "own_support": None, "others": []}
        if inst.found and not py and own:
            env["own_support"] = openems_local.python_support(info, inst)
            if not env["own_support"]["ok"]:
                env["others"] = [p for p in openems_local.supported_pythons(inst) if p != own]
            elif openems_local.matching_wheels(inst, info.get("tag", "")) and not S.get("oems_auto_bind_tried"):
                # every new version of mm-FeedLab comes with a fresh Python: the openEMS bindings that were
                # pip-installed into the old one are gone. openEMS is there and its wheels fit: put them back by
                # themselves, once, without asking (Ivan 9/12/2026)
                S["oems_auto_bind_tried"] = True
                with st.spinner(i18n.tr("Collego openEMS a mm-FeedLab (binding Python, una volta dopo ogni "
                                        "aggiornamento)...")):
                    if openems_local.install_bindings(own, inst, log=lambda m: None):
                        py = openems_local.find_working_python(inst)
                        env["py"] = py
        S["oems_env"] = env
    return S["oems_env"]


# ================================================================== 1. installation
def _install_section(S):
    if feedlab.EDITION:                      # FeedLab PRO: openEMS also on the server connected for Palace (optional)
        from feedlab_core import app_openems_remote
        if app_openems_remote.render_where(S) == "remote":
            return
        st.divider()
    env = _env_state(S)
    inst, py = env["inst"], env["py"]
    c = st.columns([3, 1])
    with c[0]:
        if inst.found:
            st.success(f"openEMS trovato in `{inst.root}`" + (f" (versione {inst.version})" if inst.version else "")
                       + f" — {inst.source}")
        else:
            st.warning("openEMS non è installato su questo PC.")
        if py:
            st.success(f"Binding Python funzionanti: openEMS {py['openems']}, CSXCAD {py['csxcad']} · Python `{py['python']}`")
            if not py.get("circ_port", True):
                _old_openems_box(S)
        elif inst.found:
            st.warning("I binding Python di openEMS non si importano ancora.")
        _new = openems_local.newer_release((py or {}).get("openems") or inst.version) if inst.found else None
        if _new and not (py and not py.get("circ_port", True)):
            st.info(i18n.tr("È uscita una nuova versione di openEMS: **{tag}** del {d}. [Scarica]({url}) · [note di rilascio]({page}) "
                       "— oppure aggiornala da qui con «Reinstalla o aggiorna openEMS».").format(tag=_new["tag"],
                       d=_new.get("published", "")[:10], url=_new["url"], page=_new["page"]))
    if c[1].button("🔄 Verifica di nuovo", key="oems_recheck"):
        _env_state(S, refresh=True)
        st.rerun()

    if S.get("oems_install_status"):
        _install_progress(S)
        return

    if inst.found and py:
        with st.expander("Reinstalla o aggiorna openEMS"):
            _install_form(S, inst)
        return

    if inst.found and not py:
        st.markdown(f"Wheel Python incluse in openEMS: **{', '.join(inst.wheel_tags()) or 'nessuna'}** · "
                    f"Python di mm-FeedLab: **{env['own_tag'] or '—'}**")
        _python_support_box(env, inst)
        if st.button("Installa i binding Python in mm-FeedLab", type="primary"):
            log = []
            with st.spinner("pip install delle wheel di openEMS…"):
                ok = openems_local.install_bindings(openems_local.own_python(), inst, log.append)
            st.code("\n".join(log)[-3000:])
            if ok:
                _env_state(S, refresh=True)
                st.rerun()
            else:
                st.error("Installazione non riuscita: aggiorna openEMS con la procedura qui sotto (le versioni recenti "
                         "includono le wheel per Python 3.13).")
    _install_form(S, inst)


def _python_support_box(env, inst):
    """Is mm-FeedLab's Python one openEMS' wheels can go into? If not: why (too old / too new / 32 bit) and what to do."""
    sup = env.get("own_support")
    if not sup or sup["status"] == "no_wheels":
        return
    msg = openems_local.support_message(sup, inst.version)
    if sup["ok"]:
        st.success("✅ " + msg)
        return
    st.error("⚠️ " + msg)
    if env.get("others"):
        st.info(i18n.tr("Python adatti già presenti su questo PC (la procedura guidata li usa da sola):") + " "
                + ", ".join(f"`{p}`" for p in env["others"]))


def _latest_release_cached(S):
    """Latest openEMS release (once per session; None offline)."""
    if "oems_latest" not in S:
        try:
            S["oems_latest"] = openems_local.latest_release(timeout=8)
        except Exception:
            S["oems_latest"] = None
    return S["oems_latest"]


def _old_openems_box(S):
    """openEMS too old for mm-FeedLab's scripts: name the latest release and update to it with one click."""
    rel = _latest_release_cached(S)
    page = (rel or {}).get("page") or openems_local.RELEASES_PAGE
    st.error(i18n.tr("Questa versione di openEMS è troppo vecchia: manca AddCircWaveGuidePort (porta in guida "
                     "circolare), che serve ai feed tondi. mm-FeedLab usa l'ultima versione di openEMS: {v}.").format(
             v=f"**{rel['tag']}**" if rel else i18n.tr("vedi la pagina delle release")) + f" [{i18n.tr('Release openEMS')}]({page})")
    if S.get("oems_install_status"):
        return
    if openems_local.IS_WIN:
        if st.button(i18n.tr("⬆️ Aggiorna openEMS all'ultima versione"), type="primary", key="oems_upgrade"):
            S["oems_install_status"] = str(openems_local.start_guided_install(openems_local.default_install_dir(), None, True))
            st.rerun()
    else:
        st.info("Su Linux/macOS installa l'ultima versione dal gestore di pacchetti o compilala "
                "(https://docs.openems.de/install/), poi indica qui sotto la cartella.")


def _install_form(S, inst):
    st.markdown("#### Procedura guidata di installazione")
    st.markdown(
        "1. **Scarico** l'ultima versione ufficiale per Windows dal repository di openEMS su GitHub (~100 MB).\n"
        "2. **Estraggo** i file in una cartella dell'utente (non servono permessi di amministratore).\n"
        "3. **Imposto** la variabile `OPENEMS_INSTALL_PATH`.\n"
        "4. **Installo i binding Python** di openEMS nel Python di mm-FeedLab (più `h5py`).\n"
        "5. **Verifico** l'importazione e lancio una **simulazione di prova** di pochi secondi.")
    if not openems_local.IS_WIN:
        st.info("Il download automatico riguarda Windows. Su Linux/macOS installa openEMS dal gestore di pacchetti o "
                "compilalo (https://docs.openems.de/install/), poi indica qui sotto la cartella.")
    c = st.columns([3, 2], vertical_alignment="bottom")
    target = c[0].text_input("Cartella di installazione", str(openems_local.default_install_dir()), key="oems_target")
    mode = c[1].radio("Sorgente", ["Scarica da GitHub", "Zip già scaricato", "Già installato in una cartella"],
                      key="oems_src", horizontal=False)
    zip_path = None
    if mode == "Zip già scaricato":
        zip_path = st.text_input("Percorso dello zip openEMS_win…zip", key="oems_zip")
    if mode == "Già installato in una cartella":
        folder = st.text_input("Cartella che contiene openEMS.exe", inst.root or "", key="oems_existing")
        if st.button("Usa questa cartella"):
            i2 = openems_local.find_install(folder)
            if i2.found:
                openems_local.save_settings(openems_root=i2.root)
                openems_local.set_user_env("OPENEMS_INSTALL_PATH", i2.root)
                _env_state(S, refresh=True)
                st.rerun()
            else:
                st.error("openEMS.exe non trovato in quella cartella.")
        return
    test = st.checkbox("Esegui la simulazione di prova al termine", True, key="oems_test")
    if mode == "Scarica da GitHub" and st.button("🔎 Mostra l'ultima versione disponibile"):
        try:
            rel = openems_local.latest_release()
            st.info(f"**{rel['tag']}** — `{rel['name']}` ({rel['size'] / 1e6:.0f} MB), pubblicata {rel['published'][:10]}")
        except Exception as e:
            _diag.log_exc("latest openEMS release")
            st.error(f"GitHub non raggiungibile: {e}. Scarica lo zip a mano da {openems_local.RELEASES_PAGE}")
    if st.button("⬇️ Installa openEMS", type="primary", disabled=bool(mode == "Zip già scaricato" and not zip_path)):
        S["oems_install_status"] = str(openems_local.start_guided_install(target, zip_path or None, test))
        st.rerun()
    st.caption(f"Pagina ufficiale delle release: {openems_local.RELEASES_PAGE} · documentazione: https://docs.openems.de")


@_auto("2s")
def _install_progress(S):
    d = openems_local.read_status(S["oems_install_status"]) or {"state": "running", "step": "avvio", "progress": 0.0,
                                                               "log": [], "steps_done": []}
    st.progress(min(1.0, float(d.get("progress", 0))), text=openems_local.STEP_LABELS.get(d.get("step"), d.get("step", "")))
    lines = []
    for s in openems_local.INSTALL_STEPS:
        mark = "✅" if s in d.get("steps_done", []) else ("⏳" if s == d.get("step") and d["state"] == "running" else "▫️")
        lines.append(f"{mark} {openems_local.STEP_LABELS[s]}")
    st.markdown("  \n".join(lines))
    if d.get("total_mb"):
        st.caption(f"Scaricati {d.get('downloaded_mb', 0):.0f} / {d['total_mb']:.0f} MB")
    with st.expander("Dettagli", expanded=d["state"] == "error"):
        st.code("\n".join(d.get("log", []))[-4000:] or "…")
    if d["state"] == "done":
        st.success("openEMS è installato e funzionante. Passa a **Nuova analisi**.")
        if st.button("Chiudi", key="oems_inst_close"):
            S.pop("oems_install_status", None)
            _env_state(S, refresh=True)
            st.rerun()
    elif d["state"] == "error":
        st.error(d.get("error", "errore"))
        if st.button("Riprova", key="oems_inst_retry"):
            S.pop("oems_install_status", None)
            st.rerun()


# ================================================================== 2. new analysis
def _plate_option(S, f0, key: str = "oems_plate") -> dict:
    """Checkbox 'λ/4 plate + WR guide': the whole stack WR | plate | feed instead of the feed alone. Uses the plate
    designed in the WR plate tab; {} when off or not designed."""
    from feedlab_core import project
    try:
        pl = project.plate_obj(S, f0)
    except Exception:
        pl = None
    on = st.checkbox("Includi piastrina λ/4 + guida WR (assieme completo)", False, key=key,
                     disabled=pl is None,
                     help="simula tutto lo stack: guida rettangolare con porta TE10, piastrina λ/4 progettata nella "
                          "scheda 🔲 Piastrina WR, base e feed. S11 è quello visto dalla guida WR. Spento: solo il feed, "
                          "alimentato dalla sua guida circolare (porta TE11)")
    if pl is None:
        st.caption(i18n.tr("Per includere la piastrina scegli la guida d'onda nella barra laterale."))
        return {}
    if not on:
        return {}
    src = st.radio("Piastrina", ["design", "step"], horizontal=True, key=f"{key}_src",
                   format_func={"design": i18n.tr("progettata da mm-FeedLab (scheda 🔲 Piastrina WR)"),
                                "step": i18n.tr("importata da file STEP")}.get)
    if src == "step":
        return _plate_step(S, pl, key)
    if pl.steps > 1:
        st.caption(i18n.tr("Trasformatore a {n} gradini per {wg}: spessore totale {t:.2f} mm, Ø guida circolare {d:.2f} mm."
                           ).format(n=pl.steps, wg=pl.wg, t=pl.thickness, d=pl.circ_diam))
    else:
        st.caption(i18n.tr("Piastrina per {wg}: apertura {a:.2f} × {b:.2f} mm, spessore λ/4 {t:.2f} mm, Ø guida circolare "
                           "{d:.2f} mm.").format(wg=pl.wg, a=pl.a, b=pl.b, t=pl.thickness, d=pl.circ_diam))
    return openems_sim.plate_payload(pl)


def _plate_step(S, pl, key: str) -> dict:
    """λ/4 plate imported from a STEP file, on the WR guide chosen in the sidebar: window a × b, corner radius and its
    whole length (a boss around the window counts), for comparing the user's plate with the one mm-FeedLab sizes
    together with the feed."""
    from feedlab_core import step_import
    up = st.file_uploader("Importa il file STEP della piastrina", type=["stp", "step"], key=f"{key}_up")
    if up is not None:
        S[f"{key}_stepdata"] = (up.getvalue(), up.name)
    data = S.get(f"{key}_stepdata")
    if not data:
        st.info(i18n.tr("Importa un file .stp / .step per continuare."))
        return {}
    try:
        sp = _plate_cached(data[0], data[1])
    except step_import.StepImportError as e:
        st.error("❌ " + i18n.tr(e.msg).format(**e.fmt))
        return {}
    if len(sp.sections) > 1:
        win = " · ".join(f"{q['a']:.3f} × {q['b']:.3f} R{q['corner_r']:.2f} × {q['thickness']:.3f}" for q in sp.sections)
        st.caption(i18n.tr("Piastrina importata ({name}) per {wg}: finestre dal lato WR {win} mm.").format(
            name=sp.name, wg=pl.wg, win=win))
    else:
        st.caption(i18n.tr("Piastrina importata ({name}) per {wg}: finestra {a:.3f} × {b:.3f} mm, raggio {r:.2f} mm, "
                           "lunga {t:.3f} mm.").format(name=sp.name, wg=pl.wg, a=sp.a, b=sp.b, r=sp.corner_r,
                                                       t=sp.thickness))
    for msg, kw in sp.notes:
        st.caption("• " + i18n.tr(msg).format(**kw))
    return step_import.plate_payload(sp, pl.wg, pl.circ_diam, openems_sim.WR_FLANGE_T)


@_st.cache_data(show_spinner=False, max_entries=8)
def _plate_cached(data: bytes, name: str):
    from feedlab_core import step_import
    return step_import.import_plate(data, name)


def _plate_joint_option(S, f0) -> dict:
    """The plate of the WR plate tab as the starting point of the plate-and-feed optimisation ({} if none)."""
    from feedlab_core import project
    try:
        pl = project.plate_obj(S, f0, standard=True)
    except Exception:
        pl = None
    if pl is None:
        st.warning(i18n.tr("Per ottimizzare la piastrina con il feed scegli la guida d'onda nella barra laterale."))
        return {}
    if pl.steps > 1:
        st.info(i18n.tr("Si parte dal trasformatore a {n} gradini per {wg} (spessore totale {t:.2f} mm, Ø guida circolare "
                        "{d:.2f} mm). openEMS cambia larghezza a e profondità di ogni gradino, per avere S11 nullo in {n} "
                        "frequenze della banda; b, raggi degli angoli e lavorazione restano quelli della scheda 🔲 "
                        "Piastrina WR. Durata: da {r0} a {r1} simulazioni dell'assieme completo."
                        ).format(n=pl.steps, wg=pl.wg, t=pl.thickness, d=pl.circ_diam, r0=2 * pl.steps + 3,
                                 r1=6 * pl.steps + 1))
        return openems_sim.plate_payload(pl)
    st.info(i18n.tr("Si parte dalla piastrina standard per {wg} (apertura {a:.2f} × {b:.2f} mm, spessore λ/4 {t:.2f} mm, "
                    "Ø guida circolare {d:.2f} mm). openEMS cambia solo apertura a e spessore; b, raggio degli angoli e "
                    "forma restano quelli della scheda 🔲 Piastrina WR. Durata: da 5 a 10 simulazioni dell'assieme completo."
                    ).format(wg=pl.wg, a=pl.a, b=pl.b, t=pl.thickness, d=pl.circ_diam))
    return openems_sim.plate_payload(pl)


def _plate_joint_option(S, f0) -> dict:
    """The plate of the WR plate tab as the starting point of the plate-and-feed optimisation ({} if none)."""
    from feedlab_core import project
    try:
        pl = project.plate_obj(S, f0, standard=True)
    except Exception:
        pl = None
    if pl is None:
        st.warning(i18n.tr("Per ottimizzare la piastrina con il feed scegli la guida d'onda nella barra laterale."))
        return {}
    st.info(i18n.tr("Si parte dalla piastrina standard per {wg} (apertura {a:.2f} × {b:.2f} mm, spessore λ/4 {t:.2f} mm, "
                    "Ø guida circolare {d:.2f} mm). openEMS cambia solo apertura a e spessore; b, raggio degli angoli e "
                    "forma restano quelli della scheda 🔲 Piastrina WR. Durata: da 5 a 10 simulazioni dell'assieme completo."
                    ).format(wg=pl.wg, a=pl.a, b=pl.b, t=pl.thickness, d=pl.circ_diam))
    return openems_sim.plate_payload(pl)


def _new_section(S, geo, dish):
    env = _env_state(S)
    if isinstance(geo, geometry.RectHornGeometry):
        st.warning("L'analisi full-wave automatica copre i feed a simmetria di rotazione (non le trombe rettangolari e diagonali).")
        return
    f0 = geo.f_ghz
    st.markdown(i18n.tr("**Feed:** {name} a {f:g} GHz · apertura Ø{d:.2f} mm · lunghezza {l:.1f} mm — quote dal "
                        "file STEP importato ({file}).").format(file=geo.params.get("source_file", ""),
                                                                 name=i18n.tr(geometry.feed_name(geo.kind)),
                                                                 f=f0, d=2 * geo.r_aperture, l=geo.z_aperture)
                if geo.kind == "step_import" else
                i18n.tr("**Feed:** {name} a {f:g} GHz · apertura Ø{d:.2f} mm · lunghezza {l:.1f} mm — quote dalla "
                        "scheda *Progetto feed* / *Laboratorio*.").format(name=i18n.tr(geometry.feed_name(geo.kind)),
                                                                        f=f0, d=2 * geo.r_aperture, l=geo.z_aperture))
    with (st.expander(i18n.tr("⚙️ Opzioni: tipo di analisi, banda, celle per λ, simmetria, piastrina"))
          if feedlab.EDITION else contextlib.nullcontext()):
        r = _new_options(S, geo, dish, f0)
    if r is None:
        return
    mode, bw, nff, end_db, threads, cells_list, sphere, dump, pad, user_label, air, grading, sym, pl_cfg, sweep = r
    if feedlab.EDITION:                            # what goes, in one line, without opening the box
        st.caption(i18n.tr("{a} · {c} celle/λ · banda ±{b} % · {s}").format(
            a=i18n.tr(mode), c=", ".join(str(x) for x in cells_list), b=bw,
            s=i18n.tr({1: "modello intero", 2: "mezzo modello", 4: "quarto di modello"}[sym])))
    _new_plan(S, geo, dish, env, f0, r)


def _new_options(S, geo, dish, f0):
    """The settings of ② (in a closed box in FeedLab PRO). None when nothing can start."""
    mode = st.radio("Tipo di analisi", ["Singola simulazione", "Convergenza della mesh", "Sweep di un parametro",
                                        "Piastrina ottimizzata con il feed"],
                    horizontal=True, key="oems_mode",
                    help="Piastrina ottimizzata con il feed: piastrina λ/4 e feed come un unico sistema. openEMS simula "
                         "guida WR + piastrina + feed più volte (di solito 5-7, al massimo 10) e corregge apertura a e "
                         "spessore della piastrina finché l'S11 totale a f0 scende sotto −40 dB: il riflesso della "
                         "piastrina compensa quello del feed. La piastrina trovata compare nella scheda 🔲 Piastrina WR")
    c = st.columns(4, vertical_alignment="bottom")
    bw = c[0].slider("Banda ± %", 2, 25, 10, key="oems_bw2")
    nff = c[1].select_slider("Frequenze del lobo", [1, 3, 5, 7], 3, key="oems_nff")
    end_db = c[2].select_slider("Fine simulazione (energia −dB)", [30, 40, 50, 60], 40, key="oems_end")
    threads = c[3].number_input("Thread CPU (0 = tutti)", 0, 128, 0, key="oems_thr")
    c = st.columns(4, vertical_alignment="bottom")
    if mode == "Convergenza della mesh":
        cells_list = c[0].multiselect("Celle per λ", openems_sim.CELL_PRESETS, openems_sim.convergence_cells(f0),
                                      key=f"oems_cl_{f0:g}")
    else:
        cells_list = [c[0].select_slider("Celle per λ", openems_sim.CELL_PRESETS, openems_sim.suggested_cells(f0),
                                         key=f"oems_cells_{f0:g}", help=_cells_help(f0))]
    sphere = c[1].checkbox("Sfera completa a f0", True, help="direttività vera, potenza irradiata, verifica BOR1", key="oems_sph")
    dump = c[2].checkbox("Salva il campo E (ParaView)", False, key="oems_dump")
    pad = c[3].select_slider("Aria attorno al feed (λ)", [0.25, 0.5, 0.75, 1.0], 0.5, key="oems_pad")
    user_label = st.text_input("Etichetta (facoltativa)", key="oems_ulabel", placeholder="es. DRI-FEED_v1",
                               help="compare nel nome di ogni simulazione, insieme al tipo di analisi e alle celle per λ")
    c = st.columns(3, vertical_alignment="bottom")
    air = c[0].select_slider("Celle per λ in aria", [10, 15, 20, 30, 40, 60, "come nel feed"], 20, key="oems_air",
                             help="fuori dal feed la mesh si allarga gradualmente fino a questo valore: "
                                  "le quote del feed restano a piena risoluzione, RAM e tempo scendono molto")
    grading = c[1].select_slider("Gradazione mesh (rapporto tra celle vicine)", [1.2, 1.3, 1.4, 1.5], 1.4,
                                 key="oems_grad", help="più basso = transizione più dolce, più celle")
    sym = c[2].selectbox("Simmetria", [1, 2, 4], 0, key="oems_sym",
                         format_func={1: "modello intero", 2: "mezzo modello (parete PEC x = 0)",
                                      4: "quarto di modello (PEC + PMC, approssimato)"}.get,
                         help="feed a simmetria di rotazione eccitati in TE11: il mezzo modello dimezza RAM e tempo "
                              "con lo stesso risultato (entro 0.1 punti di efficienza); il quarto li divide per 4 ma "
                              "la parete PMC sposta il risultato di circa mezzo punto")
    if mode == "Piastrina ottimizzata con il feed":
        pl_cfg = _plate_joint_option(S, f0)
        if not pl_cfg:
            return
    else:
        pl_cfg = _plate_option(S, f0)
    sweep = None
    if mode == "Sweep di un parametro":
        tun = explore.TUNABLE.get(geo.kind)
        if not tun:
            st.info("Per questo feed lo sweep parametrico non è disponibile.")
            return
        labels = {k: lab for k, lab, _ in tun}
        key = st.selectbox("Parametro", list(labels), format_func=lambda k: labels[k], key="oems_par")
        base = float(geo.params[explore.PARAM_FROM_GEOM[key]])
        span = dict((k, s) for k, _, s in tun)[key]
        c = st.columns(3, vertical_alignment="bottom")
        lo = c[0].number_input("Da", value=round(base * (1 - span / 2), 3), key="oems_lo")
        hi = c[1].number_input("A", value=round(base * (1 + span / 2), 3), key="oems_hi")
        n = c[2].number_input("Valori", 2, 15, 5, key="oems_n")
        sweep = (key, labels[key], list(np.linspace(lo, hi, int(n))))
    return mode, bw, nff, end_db, threads, cells_list, sphere, dump, pad, user_label, air, grading, sym, pl_cfg, sweep


def _new_plan(S, geo, dish, env, f0, r):
    mode, bw, nff, end_db, threads, cells_list, sphere, dump, pad, user_label, air, grading, sym, pl_cfg, sweep = r
    f_lo, f_hi = f0 * (1 - bw / 100), f0 * (1 + bw / 100)
    ffs = list(np.linspace(f_lo, f_hi, nff)) if nff > 1 else [f0]

    def cfg_for(cells):
        return openems_sim.DeepConfig(f_lo=f_lo, f_hi=f_hi, cells_per_lambda=int(cells), end_db=float(end_db),
                                      ff_freqs=[float(x) for x in ffs], sphere=sphere, dump_fields=dump,
                                      threads=int(threads), pad_lambda=float(pad),
                                      air_cells_per_lambda=0 if air == "come nel feed" else int(air),
                                      grading=float(grading), symmetry=int(sym), plate=dict(pl_cfg))

    plan = []                     # (label, geometry, config)
    if mode == "Sweep di un parametro" and sweep:
        k, lab, vals = sweep
        ov = dict(S.overrides.get(geo.kind, {}))
        for v in vals:
            g = geometry.build(geo.kind, f0, fD=float(S.get("fd_design") or dish.fD), wall=S.wall, **{**ov, k: float(v)})
            plan.append((f"{k}={v:.3f}", g, cfg_for(cells_list[0])))
    else:
        for cl in sorted(cells_list):
            plan.append((f"{cl} {i18n.tr('celle/λ')}" if mode != "Singola simulazione" else "", geo, cfg_for(cl)))
    if pl_cfg:                                   # the stack WR | plate | feed: say it in the name of every run
        tag = f"{pl_cfg['wg']} + λ/4" + (" " + i18n.tr("ottimizzata con il feed") if mode == "Piastrina ottimizzata con il feed" else "") \
            + (f" ({pl_cfg['source_file']})" if pl_cfg.get("source_file") else "")
        plan = [(" · ".join(x for x in (lab, tag) if x), g, cf) for lab, g, cf in plan]
    ul = (user_label or "").strip()
    if ul:
        plan = [(" · ".join(x for x in (ul, lab) if x), g, cf) for lab, g, cf in plan]
    if not plan:
        return
    where, srv = "pc", None
    if feedlab.EDITION:                            # PC or server, here (Ivan 10/12/2026: «dove lo metto il server?»)
        from feedlab_core import app_servers
        where, srv = app_servers.where_line("openems")
    est = [openems_sim.mesh_estimate(g, cf) for _, g, cf in plan]
    k_time, n_cal = openems_local.time_calibration()
    on_srv = ""
    if where == "remote" and srv:                  # the estimate for that server: its own runs, else by its cores
        from feedlab_core import servers as _servers
        sname = _servers.name(srv).split(" · ")[0]
        mine = [j for j in openems_local.list_jobs() if j.get("where") == "remote"
                and (j.get("server") or "").split(" · ")[0] == sname and (j.get("solver") or "openems") == "openems"]
        k_srv, n_srv = openems_local.time_calibration(mine)
        if n_srv:
            k_time, n_cal = k_srv, n_srv
        else:
            cores = _servers.latest(srv, wait=0).get("cores") or 0
            if cores:
                k_time *= min(4.0, max(0.25, (os.cpu_count() or 4) / float(cores)))
        on_srv = sname
    n_runs = openems_local.PLATE_OPT_RUNS if mode == "Piastrina ottimizzata con il feed" else 1
    for e in est:
        e["time_min"] *= k_time * n_runs         # plate + feed: the whole stack ~7 times
    rows = [{"Simulazione": lab or "singola", "Celle (M)": f"{e['cells'] / 1e6:.2f}", "RAM ~": f"{e['ram_mb']:.0f} MB",
             "Durata stimata": _fmt_time(e["time_min"] * 60)} for (lab, _, _), e in zip(plan, est)]
    st.dataframe(rows, hide_index=True, width="stretch")
    tot = sum(e["time_min"] for e in est) * 60
    calib = (i18n.tr("stima per {s}, indicativa").format(s=on_srv) if on_srv else
             i18n.tr("stima calibrata su {n} simulazioni già fatte su questo PC (×{k:.2f}), sempre indicativa").format(
             n=n_cal, k=k_time) if n_cal else
             i18n.tr("su un PC desktop tipico (stima indicativa: dipende da CPU e memoria; si calibra da sola dopo le prime simulazioni)"))
    st.caption(f"Totale stimato ≈ {_fmt_time(tot)}, {calib}. "
               "Le simulazioni girano una dopo l'altra in background: puoi continuare a usare mm-FeedLab o chiuderlo.")
    if n_runs > 1:
        st.caption(i18n.tr("Durata per circa {n} simulazioni dell'assieme guida WR + piastrina + feed (da 5 a 10, si "
                           "ferma appena l'S11 totale a f0 è sotto −40 dB).").format(n=n_runs))
    study = {"Singola simulazione": "", "Convergenza della mesh": "convergenza",
             "Sweep di un parametro": f"sweep {sweep[0] if sweep else ''}",
             "Piastrina ottimizzata con il feed": "piastrina + feed"}[mode]
    from feedlab_core import project as _prj
    popt = {"body_min": float(_prj.plate_body_min(S, f0))} \
        if mode == "Piastrina ottimizzata con il feed" else None
    project = {"dish": {"kind": dish.kind, "D_mm": dish.D_mm, "fD": dish.fD}, "material": S.get("material"),
               "scenario": _scenario(S, None)}
    c = st.columns([1.15, 1.15, 1.35, 1.6])
    old_oems = bool(env["py"]) and not env["py"].get("circ_port", True)
    if old_oems:
        st.error(OLD_OPENEMS)
    remote = where == "remote" and _on_server()
    can_run = remote or (bool(env["py"]) and not old_oems)
    if remote:                                     # the buttons say where the work goes (Ivan 10/12/2026)
        from feedlab_core import servers as _servers
        on = (i18n.tr("su {s}").format(s=_servers.name(srv).split(" · ")[0]) if srv and _servers.chosen("openems")
              else i18n.tr("sul primo server libero"))
    else:
        on = i18n.tr("sul PC")
    if c[0].button(i18n.tr("▶️ Avvia {on}").format(on=on), type="primary", disabled=not can_run, key="oems_go"):
        jobs = [openems_local.create_job(g, cf, label=lab, study=study, project=project, plate_opt=popt)
                for lab, g, cf in plan]
        with st.spinner(i18n.tr("Mando le simulazioni al server...") if remote else "…"):
            openems_local.start_batch(jobs, _py(env), env["inst"])
        st.success(i18n.tr("Avviate {n} simulazioni sul server: puoi anche spegnere il PC. Seguile in **Simulazioni**.")
                   .format(n=len(jobs)) if remote else f"Avviate {len(jobs)} simulazioni. Seguile in **Simulazioni**.")
    if not can_run and not old_oems:
        c[0].caption("Prima installa openEMS (riquadro «Installazione openEMS» qui sotto)." if feedlab.EDITION
                     else "Prima installa openEMS (sezione ①).")
    if c[1].button(i18n.tr("➕ Metti in lista, la avvii dopo"), key="oems_qadd",
                   help="La variante non parte subito: va nella lista di ③ Simulazioni insieme alle altre che "
                        "aggiungi (cambia feed, quote o impostazioni e aggiungi ancora). Poi avvii la coda, subito o "
                        "a un'ora scelta (es. di notte): le varianti girano una dopo l'altra e alla fine i risultati "
                        "si confrontano in ④ Risultati."):
        n0 = len(openems_local.pending())
        jobs = [openems_local.create_job(g, cf, label=" · ".join(x for x in (f"V{n0 + i + 1}", lab) if x),
                                         study=study, project=project, plate_opt=popt)
                for i, (lab, g, cf) in enumerate(plan)]
        n = openems_local.queue_add(jobs)
        st.success(i18n.tr("Aggiunte {k} varianti alla lista (in tutto {n}). Le avvii da **③ Simulazioni**: partiranno "
                           "{on}.").format(k=len(jobs), n=n, on=on))
    if c[2].button("📦 Solo script (per un altro PC)", key="oems_scripts"):
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
            for i, (lab, g, cf) in enumerate(plan):
                jd = openems_local.create_job(g, cf, label=lab, study=study, project=project, plate_opt=popt)
                for f in ("feed.json", "job.json", json.loads((jd / "job.json").read_text(encoding="utf-8"))["script"]) + \
                        (("_sim_template.py",) if popt is not None else ()):
                    z.write(jd / f, f"{jd.name}/{f}")
            z.writestr("LEGGIMI_README.txt",
                       "Per ogni cartella: python -u sim_<feed>.py  (serve openEMS con i binding Python).\n"
                       "Poi carica results.json in mm-FeedLab, scheda Full-wave openEMS > Risultati.\n\n"
                       "For each folder: python -u sim_<feed>.py  (needs openEMS with the Python bindings).\n"
                       "Then load results.json in mm-FeedLab, tab Full-wave openEMS > Results.\n")
        S["oems_zip"] = buf.getvalue()
    if S.get("oems_zip"):
        with c[2]:
            _zn = _filenames.pick(st, f"openems_{geo.kind}_{f0:g}GHz", "oems_zip")
        c[2].download_button("Scarica gli script (.zip)", S["oems_zip"], file_name=f"{_zn}.zip")
    if can_run and c[3].button("🧊 Anteprima geometria (AppCSXCAD)", key="oems_prev"):
        d = openems_local.work_dir() / "_preview"
        p = openems_sim.make_deep_script(geo, d, plan[0][2])
        with st.spinner("Preparo il modello…"):
            S["oems_preview"] = openems_local.preview_geometry(p, env["py"]["python"], env["inst"])
    pv = S.get("oems_preview")
    if pv:
        if pv["ok"]:
            st.info("Si apre AppCSXCAD con il modello (nessuna simulazione).")
        else:
            st.error(i18n.tr("Anteprima non riuscita: {e}").format(e=pv["error"]))
            with st.expander("Log completo dell'anteprima"):
                st.caption(f"`{pv['log_path']}`")
                st.code(pv["log"][-6000:] or "…")


def _on_server() -> bool:
    """FeedLab PRO with openEMS on the server, installed there."""
    if not feedlab.EDITION:
        return False
    from feedlab_core import app_openems_remote
    return app_openems_remote.ready()


def _py(env) -> str:
    return env["py"]["python"] if env.get("py") else (openems_local.own_python() or sys.executable)


# ================================================================== 3. jobs
def _queue_section(S):
    """The queue of variants: built from ② Nuova analisi with ➕ Aggiungi alla coda, started now or at a set time
    (e.g. the night), run one after the other; at the end their results are compared in ④ Risultati."""
    env = _env_state(S)
    pend = [openems_local.job_state(j) for j in openems_local.pending()]
    if pend:
        st.markdown(i18n.tr("#### 📋 Coda da avviare ({n} varianti)").format(n=len(pend)))
        k_time, _ = openems_local.time_calibration()
        for i, j in enumerate(pend):
            est = openems_local.read_json(Path(j["dir"]) / "job.json").get("est_time_s")
            c = st.columns([1, 9, 3, 1, 1, 1], vertical_alignment="center")
            c[0].markdown(f"**{i + 1}.**")
            c[1].markdown(f"**{i18n.tr(geometry.feed_name(j['kind']))} {j['f_ghz']:g} GHz · {j['cells_per_lambda']} celle/λ** · {j['label']}"
                          + (f" · _{i18n.tr(j['study'])}_" if j["study"] else ""))
            c[2].markdown(i18n.tr("circa {t}").format(t=_fmt_time(float(est) * k_time if est else None)))
            if c[3].button("↑", key="qup" + j["name"], disabled=i == 0, help="Sposta su"):
                openems_local.queue_move(j["dir"], -1)
                st.rerun()
            if c[4].button("↓", key="qdn" + j["name"], disabled=i == len(pend) - 1, help="Sposta giù"):
                openems_local.queue_move(j["dir"], +1)
                st.rerun()
            if c[5].button("🗑️", key="qdel" + j["name"], help="Togli dalla coda"):
                openems_local.queue_remove(j["dir"])
                st.rerun()
        tot = openems_local.queue_estimate_s()
        busy = any(q["active"] for q in openems_local.queues())
        c = st.columns([3, 2, 3], vertical_alignment="bottom")
        when = c[0].radio("Quando parte", ["Subito", "A un'ora scelta"], horizontal=True, key="oems_q_when")
        at = None
        if when == "A un'ora scelta":
            import datetime as _dt
            t = c[1].time_input("Ora di partenza", _dt.time(23, 0), key="oems_q_time", step=900)
            at = openems_local.next_time(t.hour, t.minute)
        start = at or time.time()
        st.caption(i18n.tr("Durata stimata della coda ≈ {t}: parte {w}, finisce verso le {e}. Le varianti girano una "
                           "dopo l'altra in background: puoi chiudere il programma, ma il PC deve restare acceso.").format(
                   t=_fmt_time(tot), w=time.strftime(i18n.tr("alle %H:%M del %d/%m"), time.localtime(start))
                   if at else i18n.tr("subito"),
                   e=_clock(start + tot)))
        if busy:
            st.caption("Ci sono simulazioni in corso: la coda parte quando finiscono.")
        qwhere, qsrv = "pc", None
        if feedlab.EDITION:                        # where the list goes, said here too (Ivan 10/12/2026)
            from feedlab_core import app_servers
            qwhere, qsrv = app_servers.where_line("openems", key="oems_where_pick_q")
        remote = qwhere == "remote" and _on_server()
        if remote:
            from feedlab_core import servers as _servers
            qon = (i18n.tr("su {s}").format(s=_servers.name(qsrv).split(" · ")[0]) if qsrv and
                   _servers.chosen("openems") else i18n.tr("sul primo server libero"))
            st.caption(i18n.tr("Sui server la lista parte appena può, anche con il PC spento. I risultati arrivano "
                               "quando riapri FeedLab PRO."))
        else:
            qon = i18n.tr("sul PC")
        if c[2].button(i18n.tr("▶️ Avvia la lista {on}").format(on=qon), type="primary",
                       disabled=not (env["py"] or remote), key="oems_q_go"):
            with st.spinner(i18n.tr("Mando le simulazioni al server...") if remote else "…"):
                openems_local.queue_start(_py(env), env["inst"], start_at=None if remote else at)
            st.rerun()
        if not (env["py"] or remote):
            c[2].caption("Prima installa openEMS (sezione ①).")
        if st.button("🗑️ Svuota la lista", key="oems_q_clear"):
            openems_local.queue_clear()
            st.rerun()
        st.divider()
    # only queues still going (Ivan 10/12/2026: an old «Coda del 09/12 · 1/1 completate» above today's runs confused)
    for q in [q for q in openems_local.queues(10) if q.get("name") == "coda" and q["active"]][:3]:
        n, cnt = len(q["jobs"]), q["count"]
        when = time.strftime("%d/%m %H:%M", time.localtime(q.get("start_at") or q.get("created") or 0))
        c = st.columns([6, 3, 3], vertical_alignment="center")
        head = i18n.tr("**Coda del {w}** · {d}/{n} completate").format(w=when, d=cnt.get("done", 0), n=n)
        bad = cnt.get("error", 0) + cnt.get("interrotto", 0) + cnt.get("stopped", 0)
        if bad:
            head += i18n.tr(" · {b} non riuscite").format(b=bad)
        if q["active"] and q.get("start_at") and q["start_at"] > time.time():
            head += " · " + time.strftime(i18n.tr("parte alle %H:%M"), time.localtime(q["start_at"]))
        c[0].markdown(head)
        if q["active"]:
            if c[2].button("⏹️ Ferma la coda", key="qstop" + q["id"]):
                openems_local.stop_queue(q["id"])
                st.rerun()
        if len(q["done"]) >= 2 and c[1].button("📊 Confronta i risultati", key="qcmp" + q["id"],
                                                help="Apre in ④ Risultati il confronto di tutte le varianti "
                                                     "completate della coda"):
            _st.session_state["oems_view_many"] = q["done"]
            st.toast(i18n.tr("Confronto pronto in ④ Risultati."))
            if feedlab.EDITION:
                _st.session_state["_open_results"] = True
                st.rerun()


def _jobs_section(S):
    if st.button("🔄 Aggiorna lo stato", key="oems_jobs_refresh"):
        st.rerun()
    _queue_section(S)
    if feedlab.EDITION:
        _resume()
        _orphans_box()
    jobs = [j for j in openems_local.list_jobs() if j["state"] != "pending"]
    if any(j["state"] in ("running", "queued", "reconnect") for j in jobs):
        _jobs_live(S)
    else:
        _jobs_list(jobs)


def _clock(t: float, now: float | None = None) -> str:
    """«15:15» today, «12/12 15:15» on another day (Ivan 11/12/2026: the end of a queue fell on the next day and
    nothing said so)."""
    now = time.time() if now is None else now
    if time.strftime("%Y%m%d", time.localtime(t)) == time.strftime("%Y%m%d", time.localtime(now)):
        return time.strftime("%H:%M", time.localtime(t))
    return time.strftime("%d/%m %H:%M", time.localtime(t))


def _resume():
    """Jobs on a server whose follower here died (FeedLab closed, updated, PC restarted): followed again. Here too,
    not only at the top of the tab: the live list runs alone every 3 s (Ivan 10/12/2026: «ho cliccato refresh ma
    non è cambiato niente»). At most one try every 2 minutes per job (palace_local)."""
    from feedlab_core import palace_local
    try:
        for name in palace_local.resume_interrupted():
            _st.toast(i18n.tr("Ricollegato alla simulazione sul server ({n})").format(n=name))
    except Exception:                              # noqa: BLE001 - never blocks the list
        pass


@_auto("10s")
def _orphans_box():
    """Simulations on the servers that this PC no longer lists (a line deleted while the server was still working
    on it): shown here and taken back with one button, results included (Ivan 10/12/2026)."""
    from feedlab_core import palace_remote, servers
    found = []
    for cfg in servers.all_servers():
        res = servers.bg(("orphans", cfg.get("id") or cfg["host"]), lambda c=cfg: palace_remote.orphans(c),
                         max_age=60, wait=0, default=[])
        if isinstance(res, list):
            found += [(cfg, o) for o in res]
    if not found:
        return
    with st.container(border=True):
        # not «lines deleted» (Ivan 11/12/2026: he had deleted none, they came from the update)
        st.markdown(i18n.tr("🔎 Sui server ci sono **{n}** simulazioni che questo PC non segue (lanciate da un altro "
                            "PC o da uno script, oppure rimaste fuori dall'elenco). Si possono riprendere, con i loro "
                            "risultati.").format(n=len(found)))
        for cfg, o in found:
            w = o.get("web") or {}
            # when it was launched, from the folder name (20261210-101900_…): two runs of the same feed on the same
            # server told apart from the line already in the list (Ivan 10/12/2026: «is it a duplicate?»)
            _m = re.match(r"(\d{4})(\d{2})(\d{2})-(\d{2})(\d{2})", o["name"])
            _when = i18n.tr("lanciata il {d}").format(d=f"{_m[3]}/{_m[2]} {_m[4]}:{_m[5]}") if _m else ""
            st.caption("• " + " · ".join(x for x in (w.get("title") or o["name"], "Palace" if w.get("solver") == "palace"
                                                     else "openEMS", servers.name(cfg).split(" · ")[0], _when,
                                                     i18n.tr("finita") if o["done"] else i18n.tr("in corso o in coda")) if x))
        if st.button(i18n.tr("↩️ Riprendile nell'elenco"), key="oems_adopt", type="primary"):
            back = []
            for cfg, o in found:
                try:
                    back.append(palace_remote.adopt(cfg, o))
                except Exception as e:             # noqa: BLE001
                    st.error(i18n.tr("Non riesco a riprendere {n}: {e}").format(n=o["name"], e=e))
            servers.bg_forget("orphans")
            if back:
                _st.toast(i18n.tr("Riprese {n} simulazioni: i risultati arrivano qui quando il server ha finito.")
                          .format(n=len(back)))
                _st.rerun(scope="app")


@_auto("3s")
def _jobs_live(S):
    if feedlab.EDITION:
        _resume()
    jobs = [j for j in openems_local.list_jobs() if j["state"] != "pending"]
    busy = sorted(j["name"] for j in jobs if j["state"] in ("running", "queued", "reconnect"))
    was = _st.session_state.get("_oems_busy")
    _st.session_state["_oems_busy"] = busy
    if was is not None and was != busy:          # one ended: the whole page (sidebar, results) follows it
        _st.rerun(scope="app")
    _jobs_list(jobs)


_ROW_CSS = "font-size:1rem;line-height:1.45"


def _job_state(j) -> str:
    """One of: running, queued, done, error, stopped (a job waiting in a server's queue is «queued», not running)."""
    if j["state"] == "running" and j.get("stage") == "server_queue":
        return "queued"
    return j["state"]


def _job_when(j, stt: str) -> str:
    """Start and end on every row (Ivan 10/12/2026: «oltre alla data metti l'ora di partenza e quando è finita»),
    then the rest: «resta 21 min» (running), «S11 … · D …» (done)."""
    def hm(t):
        return time.strftime("%H:%M", time.localtime(t))
    t0 = j.get("started") or j.get("created")
    rest = _job_when_rest(j, stt)
    if stt in ("done", "error", "stopped", "interrotto") and t0:
        t1 = j.get("ended")
        if t1 and t1 < t0:                         # followed again after its end (taken back from a server): the
            tot = (j.get("summary") or {}).get("total_s")     # start is end - its own duration (Ivan 11/12/2026:
            t0 = t1 - float(tot) if tot else None             # «started 23:35» on a run ended at 22:44)
        def hm1(t):                                # the end on another day: with its date (23:35 → 12/12 09:04)
            same = t0 and time.localtime(t)[:3] == time.localtime(t0)[:3]
            return hm(t) if same else time.strftime("%d/%m %H:%M", time.localtime(t))
        head = (f"{hm(t0)} → {hm1(t1)} ({_fmt_time(t1 - t0)})" if t1 and t0 else
                i18n.tr("finita alle {h}").format(h=hm(t1)) if t1 else i18n.tr("partita {h}").format(h=hm(t0)))
    elif stt in ("running", "reconnect") and t0:
        head = i18n.tr("partita {h}").format(h=hm(t0))
    elif stt == "queued" and j.get("created"):
        head = i18n.tr("in coda dalle {h}").format(h=hm(j["created"]))
    else:
        head = ""
    return " · ".join(x for x in (head, rest) if x)


def _job_when_rest(j, stt: str) -> str:
    """The one line of times: «resta 21 min · fine 20:06» (running), «parte 21:06 · fine 21:36» (queued)."""
    now = time.time()
    if stt == "running":
        eta = j.get("eta_s")
        if not eta:
            return i18n.tr("in calcolo")
        r = "~" if j.get("eta_rough") else ""
        return i18n.tr("resta {t} · fine {h}").format(t=r + _fmt_time(eta),
                                                      h=r + _clock(now + eta, now))
    if stt == "queued":
        if j.get("start_in_s") is not None:
            r = "~" if j.get("times_rough") else ""
            return i18n.tr("parte {a} · fine {b}").format(
                a=r + _clock(now + j["start_in_s"], now),
                b=r + _clock(now + j["end_in_s"], now))
        return i18n.tr("in attesa")
    if stt == "done" and not j.get("has_results"):
        return i18n.tr("risultati non ancora sul PC")
    if stt == "done":
        sm = j["summary"]
        return "S11 %.1f dB · D %.1f dBi" % (sm.get("s11_f0_db", float("nan")), sm.get("Dmax_dbi", float("nan")))
    if stt == "error":
        return _why_failed(j)
    if stt == "stopped":
        return i18n.tr("fermata: nessun risultato")
    if stt == "interrotto":
        return i18n.tr("interrotta: nessun risultato")
    if stt == "reconnect":
        return i18n.tr("ancora sul server: i risultati arrivano alla fine")
    return ""


_OOM = __import__("re").compile(r"out of memory|bad_alloc|oom|killed|memoria|cannot allocate|mpi_abort.*memory", 2)


_re = __import__("re")
# the errors the job scripts write in Italian, shown in the language of the app (Ivan 11/12/2026: «Palace è terminato
# con codice 137» in the English app): (pattern, Italian template of the catalogue)
_ERR_TR = [
    (_re.compile(r"Palace è terminato con codice (-?\d+) \(vedi run\.log / palace\.log\)"),
     "Palace è terminato con codice {0} (vedi run.log / palace.log)"),
    (_re.compile(r"la maglia di tetraedri non si riesce a fare per questo feed \((.*)\)\. Prova un'altra maglia o usa openEMS\.", 16),
     "la maglia di tetraedri non si riesce a fare per questo feed ({0}). Prova un'altra maglia o usa openEMS."),
    (_re.compile(r"openEMS non è installato su (.*)"), "openEMS non è installato su {0}"),
    (_re.compile(r"Palace non è installato su (.*)"), "Palace non è installato su {0}"),
    (_re.compile(r"Palace: per ora solo feed a sezione circolare.*"),
     "Palace: per ora solo feed a sezione circolare (non trombe rettangolari o diagonali)"),
    (_re.compile(r"Gmsh si è chiuso di colpo \(codice (-?\d+)\)"), "Gmsh si è chiuso di colpo (codice {0})"),
]


def _err_text(err: str) -> str:
    """An error of a job in the language of the app."""
    err = " ".join(str(err or "").split())
    for rx, tpl in _ERR_TR:
        m = rx.fullmatch(err) or rx.search(err)
        if m:
            return i18n.tr(tpl).format(*m.groups())
    return i18n.tr(err)


def _why_failed(j) -> str:
    """Why an error row has no results, in a few words (Ivan 11/12/2026): memory, or the first line of the error."""
    err = " ".join(str(j.get("error") or "").split())
    tail = str(j.get("log_tail") or "")[-3000:]
    if _OOM.search(err) or _OOM.search(tail) or _re.search(r"codice 137\b|code 137\b", err):
        return i18n.tr("errore: memoria finita")   # 137 = killed by the system, out of memory on a server
    err = _err_text(err)
    if err:
        return i18n.tr("errore: {e}").format(e=err[:70] + ("…" if len(err) > 70 else ""))
    return i18n.tr("errore: vedi ⋯ per il motivo")


JOB_FILTERS = {"all": "Tutte", "done": "Finite", "running": "In corso", "failed": "Fallite o fermate"}   # Ivan 10/12/2026; stopped ones too (0.9.7)
FAILED = ("error", "interrotto", "stopped")


def _jobs_list(jobs):
    """③ Simulazioni, one row per job, same size everywhere (Ivan 9/12/2026: «meno info ma più chiare»): feed and
    frequency, solver in its colour, PC or Server N, state, one line of times; a thin bar only while it runs.
    Ivan 10/12/2026: grouped by day (a title with the date, then that day's list; yesterday first, then today),
    a filter on top (finished / running / failed) and a button that takes the failed ones away."""
    if not jobs:
        st.info("Nessuna simulazione. Avviane una da **Nuova analisi**.")
        return
    openems_local.queue_times(jobs)
    states = {"running": ("🔵", i18n.tr("In corso")), "queued": ("⏳", i18n.tr("In coda")),
              "done": ("✅", i18n.tr("Finita")), "error": ("❌", i18n.tr("Errore")),
              "stopped": ("⏹️", i18n.tr("Fermata")), "interrotto": ("⚠️", i18n.tr("Interrotta")),
              "reconnect": ("🔄", i18n.tr("Sul server, ricollego…"))}
    def _srv(j):
        return (j.get("server") or "Server").split(" · ")[0] if j.get("where") == "remote" else "PC"

    def _day(j):
        return time.strftime("%d/%m/%Y", time.localtime(j["created"]))
    # the filters, on top (Ivan 10/12/2026); one set per language: the browser sends back the label of the old
    # language after a switch, which matched no row (check 0.9.6)
    with st.container(border=True):
        c = st.columns([4.2, 2.2, 3.1, 1.6], vertical_alignment="top")   # «Fallite o fermate» whole (0.9.8)
        flt = c[0].segmented_control("Stato", list(JOB_FILTERS), default="all", key="oems_jf_state_" + i18n.get_lang(),
                                     format_func=lambda k: i18n.tr(JOB_FILTERS[k])) or "all"
        sols = ["all", "palace", "openems"]
        fsol = c[1].segmented_control("Solutore", sols, default="all", key="oems_jf_solver_" + i18n.get_lang(),
                                      format_func=lambda k: {"all": i18n.tr("Tutti"), "palace": "Palace",
                                                             "openems": "openEMS"}[k]) or "all"
        srvs = ["all"] + sorted({_srv(j) for j in jobs}, key=lambda s: (s != "PC", s))
        fsrv = c[2].segmented_control("Dove", srvs, default="all", key="oems_jf_where_" + i18n.get_lang(),
                                      format_func=lambda k: i18n.tr("Tutti") if k == "all" else k) or "all"
        dlist = sorted({time.strftime("%Y-%m-%d", time.localtime(j["created"])) for j in jobs}, reverse=True)
        dnames = {d: time.strftime("%d/%m/%Y", time.strptime(d, "%Y-%m-%d")) for d in dlist}
        fday = c[3].selectbox("Giorno", ["all"] + [dnames[d] for d in dlist], key="oems_jf_day_" + i18n.get_lang(),
                              format_func=lambda k: i18n.tr("Tutti i giorni") if k == "all" else k)
    failed = [j for j in jobs if _job_state(j) in FAILED]
    # tick the rows, then «Confronta» (Ivan 11/12/2026: in place of the chips of ④ by hand)
    ticked = [j["dir"] for j in jobs if _st.session_state.get("oems_cmp_" + j["name"])]
    bc = st.columns([1.7, 1.1, 2.4, 2.8], vertical_alignment="center")
    if bc[0].button(i18n.tr("📊 Confronta le spuntate ({n})").format(n=len(ticked)), key="oems_cmp_go",
                    disabled=len(ticked) < 2, type="primary" if len(ticked) >= 2 else "secondary",
                    help=i18n.tr("Spunta almeno due simulazioni finite nell'elenco")):
        _st.session_state["oems_view_many"] = ticked
        _st.session_state["_open_results"] = True
        _st.rerun(scope="app")
    if ticked and bc[1].button(i18n.tr("Togli le spunte"), key="oems_cmp_none"):
        for j in jobs:
            _st.session_state.pop("oems_cmp_" + j["name"], None)
        _st.rerun()
    if failed and bc[2].button(i18n.tr("🧹 Togli le fallite e le fermate ({n})").format(n=len(failed)), key="oems_jobs_clear"):
        _st.session_state["oems_jobs_clear_ask"] = True
    if _st.session_state.get("oems_jobs_clear_ask") and failed:
        st.warning(i18n.tr("Cancello {n} simulazioni fallite, con le loro cartelle?").format(n=len(failed)))
        cc = st.columns([1, 1, 4])
        if cc[0].button("Sì, cancella", key="oems_jobs_clear_y", type="primary"):
            for j in failed:
                openems_local.delete_job(j["dir"])
            _st.session_state["oems_jobs_clear_ask"] = False
            st.rerun()
        if cc[1].button("Annulla", key="oems_jobs_clear_n"):
            _st.session_state["oems_jobs_clear_ask"] = False
            st.rerun()
    pick = {"all": lambda s: True, "done": lambda s: s == "done", "running": lambda s: s in ("running", "queued", "reconnect"),
            "failed": lambda s: s in FAILED}[flt]
    shown = [j for j in jobs[:200] if pick(_job_state(j)) and fsol in ("all", j.get("solver") or "openems")
             and fsrv in ("all", _srv(j)) and fday in ("all", _day(j))]
    if not shown:
        st.caption(i18n.tr("Nessuna simulazione con questo filtro."))
    days: dict = {}
    for j in shown:
        days.setdefault(time.strftime("%Y-%m-%d", time.localtime(j["created"])), []).append(j)
    today = time.strftime("%Y-%m-%d")
    for day in sorted(days, reverse=True):         # newest on top: today, then yesterday (Ivan 10/12/2026)
        # each day in its box with the arrow: today open, the other days closed (Ivan 11/12/2026: «metti le
        # freccette per minimizzare le simulazioni degli altri giorni»); a day chosen in the filter opens
        with st.expander("📅 " + time.strftime("%d/%m/%Y", time.strptime(day, "%Y-%m-%d")),
                         expanded=day == today or fday != "all", key="oems_day_" + day):
            for j in sorted(days[day], key=lambda x: x["created"], reverse=True):
                _job_row(j, states)
    st.caption(i18n.tr("Cartella: {p}").format(p=openems_local.work_dir()))


def _job_row(j, states):
    if True:
        stt = _job_state(j)
        ok = stt == "done" and j.get("has_results")
        # a tick to compare, the name with dish and f/D, «📊 Risultati» on the row; the runs with no results in grey
        # with the reason (Ivan 11/12/2026: «come visualizzare bene le simulazioni lanciate»)
        c = st.columns([0.25, 4.1, 1.8, 1.4, 3.3, 1.4, 0.45], vertical_alignment="center")
        if ok:
            c[0].checkbox("✓", key="oems_cmp_" + j["name"], label_visibility="collapsed")
        grey = "" if ok or stt in ("running", "queued", "reconnect") else "color:#9a9a9a;"
        full = openems_local.run_name(j, solver=False)
        head_, _, tail_ = full.partition(" · ")
        c[1].markdown(f"<div style='{_ROW_CSS};{grey}'><b>{head_}</b>" + (f" · {tail_}" if tail_ else "")
                      + "</div>", unsafe_allow_html=True)
        sol = j.get("solver") or "openems"
        col = {"palace": "#ff7f0e"}.get(sol, "#1f77b4")
        where = ("🗄️\u00a0" + (j.get("server") or "Server").split(" · ")[0]) if j.get("where") == "remote" \
            else "💻 " + i18n.tr("PC")
        c[2].markdown(f"<div style='{_ROW_CSS}'><b style='color:{col}'>{'Palace' if sol == 'palace' else 'openEMS'}"
                      f"</b> · {where}</div>", unsafe_allow_html=True)
        ic, lab = states.get(stt, ("", STATE_IT.get(stt, stt)))
        c[3].markdown(f"<div style='{_ROW_CSS};{grey}'>{ic} {lab}</div>", unsafe_allow_html=True)
        bar = ""
        if stt == "running":
            pr = min(1.0, max(0.0, float(j.get("progress") or 0)))
            bar = (f"<div style='background:rgba(128,128,128,.22);border-radius:3px;height:6px;margin-top:3px'>"
                   f"<div style='width:{pr * 100:.0f}%;background:{col};height:6px;border-radius:3px'></div></div>")
        c[4].markdown(f"<div style='{_ROW_CSS};{grey}'>{_job_when(j, stt)}{bar}</div>", unsafe_allow_html=True)
        if ok and c[5].button("📊 " + i18n.tr("Risultati"), key="res_" + j["name"]):
            _st.session_state["oems_view"] = j["dir"]
            _st.session_state["_open_results"] = True
            _st.rerun(scope="app")
        with c[6].popover("⋯"):
            st.caption(time.strftime("%d/%m %H:%M", time.localtime(j["created"])) + " · " + (
                i18n.tr("maglia {q}").format(q=i18n.tr(j.get("quality") or "Buona")) if sol == "palace"
                else f"{j['cells_per_lambda']} " + i18n.tr("celle/λ")) + (f" · {j['study']}" if j["study"] else ""))
            if stt == "error" and j.get("error"):
                st.error(_err_text(j["error"])[:400])
            if stt in ("running", "queued", "reconnect") and st.button("⏹️ Ferma", key="stop" + j["name"]):
                openems_local.stop_job(j["dir"])
            if st.button("📂 Apri cartella", key="open" + j["name"]):
                openems_local.open_folder(j["dir"])
            if stt not in ("running", "queued", "reconnect") and st.button("🗑️ Elimina", key="del" + j["name"]):
                _st.session_state["oems_del_ask"] = j["name"]
            if _st.session_state.get("oems_del_ask") == j["name"]:     # always asked first (Ivan 10/12/2026)
                st.warning(i18n.tr("Cancello questa simulazione dal PC e da {s}? Non si può recuperare.").format(
                    s=(j.get("server") or "Server").split(" · ")[0]) if j.get("where") == "remote" else
                    i18n.tr("Cancello questa simulazione e la sua cartella? Non si può recuperare."))
                cc = st.columns(2)
                if cc[0].button(i18n.tr("Sì, cancella"), key="dely" + j["name"], type="primary"):
                    _st.session_state["oems_del_ask"] = None
                    openems_local.delete_job(j["dir"])
                    st.rerun()
                if cc[1].button(i18n.tr("Annulla"), key="deln" + j["name"]):
                    _st.session_state["oems_del_ask"] = None
                    st.rerun()
            st.code(j["log_tail"][-1500:] or i18n.tr("(nessun log)"))


# ================================================================== 4. results
def _scenario(S, saved, f_ghz: float | None = None) -> dict:
    """Receiver and sky for η/G/T: the one kept with the run, else the project's «Scenario d'uso» of the Laboratory,
    else the defaults (Ivan 11/12/2026: NF 3 dB here, 1 dB in his project, two G/T for the same feed)."""
    from feedlab_core import project as _pj
    f = float(f_ghz or S.get("f_ghz") or 10.0)
    # the project's scenario only when the project is at this band (its NF is for its band)
    same_band = S.get("f_ghz") and abs(float(S["f_ghz"]) - f) < 0.01 * f
    out = {**_pj.default_scenario(f), **((S.get("lab_scenario") or {}) if same_band else {})}
    out.update({k: v for k, v in (saved or {}).items() if v is not None})
    return {k: float(v) for k, v in out.items()}


def _dish_inputs(S, dish, geo, expanded: bool = False, scen: dict | None = None, kx: str = ""):
    # kx: the boxes are new widgets whenever the run, the project's dish or its receiver change, so they start again
    # from those values (deleting the keys is not enough: the browser sends the old values back)
    sc = scen or _scenario(S, None, geo.f_ghz)
    with st.expander("Parabola e ricevitore per l'analisi", expanded=expanded):
        c = st.columns(4, vertical_alignment="bottom")
        kind = c[0].selectbox("Tipo", ["offset", "prime"], index=0 if dish.kind == "offset" else 1, key="da_kind" + kx)
        D = c[1].number_input("D (mm)", 50.0, 20000.0, float(dish.D_mm), key="da_D" + kx)
        fD = c[2].number_input("f/D (equivalente per offset)", 0.2, 2.0, float(dish.fD), 0.01, key="da_fD" + kx)
        elev = c[3].slider("Elevazione °", 1, 90, int(round(max(sc["elev_deg"], 1))), key="da_el" + kx)
        c = st.columns(4, vertical_alignment="bottom")
        f = geo.f_ghz
        nf = c[0].number_input("NF LNA (dB)", 0.1, 20.0, sc["nf_db"], 0.1, key="da_nf" + kx)
        azen = c[1].number_input("Att. zenitale (dB)", 0.0, 10.0, sc["zenith_db"], 0.05, key="da_az" + kx)
        rms = c[2].number_input("RMS superficie (mm)", 0.0, 3.0, sc["rms_mm"], 0.01, key="da_rms" + kx)
        line = c[3].number_input("Perdita linea (dB)", 0.0, 10.0, sc["line_loss_db"], 0.05, key="da_line" + kx)
    ohm = 0.0
    if not isinstance(geo, geometry.RectHornGeometry):
        mat = materials.MATERIALS.get(S.get("material", ""), None)
        if mat:
            ohm = materials.feed_ohmic_loss_db(geo.staircase(wavelength_mm(f) / 10), f, mat)
    blk = geo.blockage_diameter() if kind == "prime" else 0.0
    return deep_analysis.DishSpec(kind, D, fD, elev, nf, azen, rms, line + ohm, block_diam_mm=blk)


def _spec_line(spec) -> str:
    """The dish and receiver behind η, G and G/T (Ivan 11/12/2026: G/T 35.16 here, 39.11 in the report)."""
    kind = "offset" if spec.kind == "offset" else "prime focus"
    return i18n.tr("Calcolati con: parabola {k} Ø {D:g} cm f/D {fD:.2f} · NF LNA {nf:.1f} dB · RMS superficie {rms:.2f} mm · "
                   "perdite {ll:.2f} dB · elevazione {el:.0f}° · att. zenitale {az:.2f} dB. Si cambiano in «Parabola e "
                   "ricevitore per l'analisi».").format(k=kind, D=round(spec.D_mm / 10, 1), fD=spec.fD, nf=spec.nf_db,
                                                       rms=spec.rms_mm, ll=spec.line_loss_db, el=spec.elev_deg,
                                                       az=spec.zenith_db)


def _chart(fig, title: str | None = None) -> None:
    """A chart of ④ Risultati in its own box with the arrow, open (Ivan 10/12/2026: «le freccette che se non mi
    interessa la minimizzo»), with only the curves of the sources ticked above it (openEMS, Palace, mode matching)."""
    hide = [h for h in _RES_SOURCES if h not in (_st.session_state.get("res_src") or list(_RES_SOURCES))]
    pref = [_RES_SOURCES[h] for h in hide]
    if pref:
        fig.data = tuple(t for t in fig.data if not any(str(t.name or "").startswith(x) for x in pref))
    import re as _re
    full = str(fig.layout.title.text or "")
    head, _, rest = full.partition("<br>")
    fig.update_layout(title_text=rest)            # the title is on the box: in the chart only its second line, if any
    with st.expander(title or _re.sub(r"<[^>]+>", "", head), expanded=True):
        if not fig.data:
            st.caption(i18n.tr("Curve nascoste dalla scelta in alto."))
        else:
            st.plotly_chart(fig, width="stretch")
            if feedlab.EDITION:                    # for «Esporta in PDF» (the same curves as on screen)
                from feedlab_core import fig_pdf
                fig_pdf.collect(i18n.tr(title or _re.sub(r"<[^>]+>", "", head)), fig)


_RES_SOURCES = {"openEMS": "openEMS", "Palace": "Palace", "FeedLab (mode matching)": f"{feedlab.DISPLAY_NAME} (mode matching)"}


def _results_section(S, geo, dish, polar_fig):
    if not feedlab.EDITION:
        _results_body(S, geo, dish, polar_fig)
        return
    from feedlab_core import fig_pdf
    fig_pdf.start()
    _results_body(S, geo, dish, polar_fig)
    if fig_pdf.collected():
        _pdf_export(S)


def _pdf_export(S):
    """Under the charts: all of them, as on screen, in one colour PDF (Ivan 10/12/2026)."""
    from feedlab_core import fig_pdf
    st.divider()
    c = st.columns([2.2, 1.4, 2.4], vertical_alignment="center")
    if c[0].button(i18n.tr("📄 Esporta le simulazioni in PDF (a colori)"), key="res_pdf_go", type="primary",
                   width="stretch"):
        sel = S.get("oems_sel") or []
        names = [S.get("_res_opts", {}).get(k, k) for k in sel]
        with st.spinner(i18n.tr("Preparo il PDF…")):
            S["res_pdf"] = fig_pdf.pdf_bytes(i18n.tr("Risultati delle simulazioni"),
                                             [i18n.tr("Simulazioni:")] + ["• " + n for n in names],
                                             app=feedlab.DISPLAY_NAME)
            S["res_pdf_sel"] = list(sel)
    if S.get("res_pdf") and S.get("res_pdf_sel") == list(S.get("oems_sel") or []):   # never the PDF of other ones
        _pn = _filenames.pick(st, f"{feedlab.FILE_NAME}_" + ("simulations" if i18n.get_lang() == "en" else
                                                             "simulazioni"), "res_pdf_name")
        c[1].download_button(i18n.tr("⬇️ Scarica il PDF"), S["res_pdf"], file_name=f"{_pn}.pdf",
                             mime="application/pdf", key="res_pdf_dl")
    c[2].caption(i18n.tr("Tutti i grafici qui sopra, con le curve scelte, una pagina per grafico."))


def _job_geometry(j, fD=0.5):
    """The feed of a finished simulation, rebuilt from its type and band (no feed open in FeedLab)."""
    if not j or not j.get("kind") or not j.get("f_ghz"):
        return None
    try:
        if j["kind"] in geometry.RECT_KINDS:
            from feedlab_core import wizard as _wz
            return geometry.build_rect_kind(j["kind"], float(j["f_ghz"]), fD, _wz._wg_for(float(j["f_ghz"])))
        return geometry.build(j["kind"], float(j["f_ghz"]), fD=fD)
    except Exception:                                  # noqa: BLE001
        _diag.log_exc("feed of a simulation")
        return None


def _results_body(S, geo, dish, polar_fig):
    done = [j for j in openems_local.list_jobs() if j["has_results"]]
    with st.expander(i18n.tr("📤 Carica un results.json da un altro PC")):   # closed: rarely used (0.9.9)
        up = st.file_uploader("…oppure carica un results.json (da un altro PC)", type="json", key="oems_up",
                              label_visibility="collapsed")
    if up is not None:
        d = openems_local.work_dir() / "_uploaded" / time.strftime("%Y%m%d-%H%M%S")
        d.mkdir(parents=True, exist_ok=True)
        (d / "results.json").write_bytes(up.getvalue())
        S["oems_uploaded"] = str(d)
    def _where(j):
        return (j.get("server") or "Server").split(" · ")[0] if j.get("where") == "remote" else i18n.tr("PC")
    # the same name as in ③, with the solver, where and when (Ivan 11/12/2026: «più specifici coi nomi»)
    opts = {j["dir"]: " · ".join((openems_local.run_name(j), _where(j),
                                  time.strftime('%d/%m %H:%M', time.localtime(j['created'])))) for j in done}
    S["_res_jobs"] = {j["dir"]: j for j in done}
    if S.get("oems_uploaded"):
        opts = {S["oems_uploaded"]: "results.json caricato", **opts}
    S["_res_opts"] = opts
    if not opts:
        st.info("Nessun risultato ancora. Le simulazioni completate compaiono qui.")
        return
    view = S.pop("oems_view", None)
    _many = {str(Path(k).resolve()) for k in S.pop("oems_view_many", None) or []}
    many = [k for k in opts if str(Path(k).resolve()) in _many]
    if many:
        S["oems_sel"] = many
    elif view in opts:
        S["oems_sel"] = [view]
        st.toast(i18n.tr("Simulazione selezionata in ④ Risultati."))
    elif "oems_sel" in S:
        S["oems_sel"] = [k for k in S["oems_sel"] if k in opts]
    else:
        S["oems_sel"] = list(opts)[:1]
    sel = st.multiselect("Simulazioni da analizzare (più di una = confronto)", list(opts),
                         format_func=lambda k: opts[k], key="oems_sel")
    if not sel:
        return
    if dish is None:
        from feedlab_core import wizard as _wz
        dish = S.get("dish") or _wz.dish_from_prime(1000, 0.5)
    # the dish the simulation was made for, kept with it (Ivan 11/12/2026: G/T 35.16 in ④, 39.11 in the report):
    # it wins over the open project; the boxes of «Parabola e ricevitore» start again from it at every other run
    saved = ((S.get("_res_jobs") or {}).get(sel[0]) or {}).get("project", {}).get("dish") or {}
    no_dish = False
    try:
        dish = wizard.Dish("offset" if saved["kind"] == "offset" else "prime", float(saved["D_mm"]),
                           float(saved["fD"]), float(saved["fD"]) * float(saved["D_mm"]))
    except (KeyError, TypeError, ValueError):
        no_dish = sel[0] in (S.get("_res_jobs") or {})   # a run of this PC without its dish (launched by a script)
    if no_dish and not S.get("dish"):
        # no project open either: the dish last used in ④ for this band, else the newest dish saved with a run of
        # the same band, never «prime focus Ø 100 cm» (Ivan 11/12/2026, PC check of the 1.0)
        f_run = float(next((j.get("f_ghz") for j in done if j["dir"] == sel[0]), 0) or 0)
        def _band_ok(f):
            return f_run > 0 and abs(float(f or 0) - f_run) <= 0.01 * f_run
        cand = None
        last = openems_local.read_json(openems_local.work_dir() / "_last_dish.json") or {}
        if _band_ok(last.get("f_ghz")):
            cand = last
        else:
            for j in sorted(done, key=lambda j: -float(j.get("created") or 0)):
                dd = (j.get("project") or {}).get("dish")
                if dd and _band_ok(j.get("f_ghz")):
                    cand = dd
                    break
        try:
            dish = wizard.Dish("offset" if cand["kind"] == "offset" else "prime", float(cand["D_mm"]),
                               float(cand["fD"]), float(cand["fD"]) * float(cand["D_mm"]))
        except (KeyError, TypeError, ValueError):
            pass
    # the feed of the first simulation chosen, as saved with its results, also with another feed open in the project
    # (any feed: free profile, STEP; Ivan 11/12/2026): losses, blockage and the fast-solver curve are of that feed
    try:
        own = deep_analysis.saved_feed(deep_analysis.load(sel[0]))
    except Exception:                            # noqa: BLE001 - unreadable: the open feed, or said below
        own = None
    j0 = next((j for j in done if j["dir"] == sel[0]), None)
    if own is None and j0 is not None and (geo is None or j0.get("kind") != geo.kind
                                           or abs(float(j0.get("f_ghz") or 0) - float(geo.f_ghz)) > 0.01):
        own = _job_geometry(j0, float(dish.fD))  # a run that kept no geometry: rebuilt from its type and band
    geo = own or geo
    if geo is None:
        if geo is None:
            st.info(i18n.tr("Apri il feed di questa simulazione (o un progetto) per analizzarne i risultati."))
            return
    if no_dish:
        # never a hidden default (Ivan 11/12/2026: «prime focus Ø 100 cm f/D 0.50» gave η 54 % and G/T 26 dB/K on a
        # feed made for a 2.4 m offset): say it, open the box, and keep the dish with the run once chosen
        st.warning(i18n.tr("Questa simulazione non ha la parabola salvata: η, guadagno e G/T dipendono dalla parabola "
                           "scelta qui sotto. Metti la tua parabola e premi «💾 Salva la parabola con la simulazione»."))
    scen = _scenario(S, ((S.get("_res_jobs") or {}).get(sel[0]) or {}).get("project", {}).get("scenario"), geo.f_ghz)
    # the boxes start again from the run's dish and receiver, or from the project's when a project is opened or its
    # dish changes (Ivan 11/12/2026: «prime focus Ø 100 cm» kept from before the project was opened)
    da_for = repr((sel[0], dish.kind, round(float(dish.D_mm), 1), round(float(dish.fD), 4), sorted(scen.items())))
    import hashlib
    kx = "_" + hashlib.md5(da_for.encode("utf-8")).hexdigest()[:8]
    if S.get("_da_for") != da_for:                 # forget the boxes of the other runs and dishes
        for k in [k for k in S.keys() if str(k).startswith("da_") and not str(k).endswith(kx)]:
            S.pop(k, None)
        S["_da_for"] = da_for
    spec = _dish_inputs(S, dish, geo, expanded=no_dish, scen=scen, kx=kx)
    if no_dish and (spec.kind, round(float(spec.D_mm), 1), round(float(spec.fD), 4)) != (
            dish.kind, round(float(dish.D_mm), 1), round(float(dish.fD), 4)):   # typed here: remembered for the
        _ld = {"kind": spec.kind, "D_mm": float(spec.D_mm), "fD": float(spec.fD), "f_ghz": float(geo.f_ghz)}
        _lf = openems_local.work_dir() / "_last_dish.json"
        if (openems_local.read_json(_lf) or {}) != _ld:                     # next run without its dish
            with contextlib.suppress(OSError):
                _lf.write_text(json.dumps(_ld), encoding="utf-8")
    if no_dish and st.button(i18n.tr("💾 Salva la parabola con la simulazione"), key="oems_save_dish", type="primary"):
        jf = Path(sel[0]) / "job.json"
        meta = openems_local.read_json(jf)
        meta["project"] = {**(meta.get("project") or {}),
                           "dish": {"kind": spec.kind, "D_mm": float(spec.D_mm), "fD": float(spec.fD)},
                           "scenario": {**(meta.get("project") or {}).get("scenario", {}),
                                        "nf_db": float(spec.nf_db), "elev_deg": float(spec.elev_deg),
                                        "zenith_db": float(spec.zenith_db), "rms_mm": float(spec.rms_mm)}}
        tmp = jf.with_suffix(".json.tmp")
        tmp.write_text(json.dumps(meta, indent=1, default=str), encoding="utf-8")
        tmp.replace(jf)
        S["_da_for"] = None                        # the boxes start again from the dish just saved
        st.rerun()
    try:
        results = [(opts[k], deep_analysis.load(k)) for k in sel]
    except Exception as e:
        _diag.log_exc("reading openEMS results")
        st.error(f"Risultati non leggibili: {e}")
        return
    if len(results) > 1:
        _compare_view(results, spec)
        return
    label, r = results[0]
    st.markdown(f"#### {label}")                # which run this is, in full (Ivan 11/12/2026)
    rk = _key(r.path)
    st_ = _spec_tuple(spec)
    a = _analyze_cached(*rk, st_)
    for w in a["warnings"]:
        st.warning(w)
    s = a["s11"]
    d0 = a["f0_detail"]
    c = st.columns(3)
    c[0].metric("S11 a f0", f"{s['s11_f0_db']:.1f} dB", help=f"VSWR {s['vswr_f0']:.2f}")
    c[1].metric("Efficienza sulla parabola", f"{100 * d0['eta_total']:.1f} %",
                help=i18n.tr("Con superficie (RMS) e perdite, come nel Laboratorio. Il feed da solo, senza perdite: "
                             "{e:.1f} % (come in «Simulazione & S11»).").format(e=100 * d0["eff"]["total"]))
    sph = a.get("sphere") or {}
    # which directivity it is, said (Ivan 11/12/2026: 10.99 here, 10.6 in the table below)
    c[2].metric("Direttività del feed", f"{sph.get('D_dbi', a['per_freq'][0]['D_bor_dbi']):.2f} dBi",
                help=i18n.tr("Dalla sfera completa a f0, con tutta la potenza irradiata. Nella tabella sotto, «D dBi "
                             "(piani E/H)» è stimata dai soli piani E e H a ogni frequenza: con un feed non perfettamente "
                             "simmetrico le due differiscono di qualche decimo di dB.") if sph else None)
    c = st.columns(3)
    c[0].metric("Guadagno", f"{d0['gain_dbi']:.2f} dBi")
    c[1].metric("G/T", f"{d0['g_over_t_db']:.2f} dB/K")
    c[2].metric("Centro di fase", f"{d0['phase_center']['d_mm']:+.2f} mm", help="+ = davanti all'apertura (verso il riflettore)")
    c = st.columns(3)
    c[0].metric("HPBW della parabola", f"{d0['hpbw_deg']:.3f}°", help="dal lobo full-wave del feed, per integrazione sull'apertura")
    c[1].metric("HPBW piano E / H", f"{d0['hpbw_E_deg']:.3f}° / {d0['hpbw_H_deg']:.3f}°")
    c[2].metric("Primo lobo laterale", f"{d0['sidelobe_db']:.1f} dB")
    st.caption(_spec_line(spec))
    if feedlab.EDITION:
        from feedlab_core import fig_pdf
        fig_pdf.note(i18n.tr("S11 a f0") + f": {s['s11_f0_db']:.1f} dB · " + i18n.tr("Efficienza sulla parabola")
                     + f": {100 * d0['eta_total']:.1f} % · " + i18n.tr("Guadagno") + f": {d0['gain_dbi']:.2f} dBi · "
                     + f"G/T: {d0['g_over_t_db']:.2f} dB/K · " + i18n.tr("Centro di fase")
                     + f": {d0['phase_center']['d_mm']:+.2f} mm")
        fig_pdf.note(i18n.tr("HPBW della parabola") + f": {d0['hpbw_deg']:.3f}° · " + i18n.tr("Primo lobo laterale")
                     + f": {d0['sidelobe_db']:.1f} dB")

    # the other solver on the same feed and frequency (PRO: openEMS and Palace), and FeedLab's mode matching: one
    # curve each, each its own colour (Ivan 9/12/2026: «con Palace un'altra riga, di un altro colore»)
    me = openems_local.read_json(Path(r.path).parent / "job.json", tries=1).get("solver", "openems")
    other = _other_solver(r, me, done)
    SOLV = {"openems": ("openEMS", "#1f77b4"), "palace": ("Palace", "#ff7f0e")}
    fig = go.Figure(go.Scatter(x=r.freq_ghz, y=r.s11_db, name=SOLV[me][0], line=dict(color=SOLV[me][1])))
    if other is not None:
        fig.add_trace(go.Scatter(x=other[1].freq_ghz, y=other[1].s11_db, name=SOLV[other[0]][0],
                                 line=dict(color=SOLV[other[0]][1])))
    fm = _fast_cached(*rk)
    # Palace runs before 0.9.2 kept no profile, and a Palace run at f0 alone has no band: the other solver's run is
    # the same feed, over the band (Ivan 10/12: the mode matching S11 was missing next to a Palace run)
    if other is not None and (fm is None or np.ptp(r.freq_ghz) < np.ptp(other[1].freq_ghz)):
        fm = _fast_cached(*_key(other[1].path)) or fm
    mm_name = f"{feedlab.DISPLAY_NAME} (mode matching)"
    if fm:
        fig.add_trace(go.Scatter(x=fm["freq_ghz"], y=fm["s11_db"], name=mm_name,
                                 line=dict(dash="dash", color="#2ca02c")))
    for lvl in (-15, -20):
        fig.add_hline(y=lvl, line_dash="dot", line_color="gray")
    fig.update_layout(title="S11", xaxis_title="GHz", yaxis_title="dB", height=560)
    st.pills(i18n.tr("Curve da mostrare in tutti i grafici"), list(_RES_SOURCES), selection_mode="multi",
             default=list(_RES_SOURCES), key="res_src",      # Ivan 10/12/2026: hide a source in every chart
             format_func=lambda k: _RES_SOURCES[k])          # the same name as in the legends
    _chart(fig)
    bw = lambda b: "—" if not b else f"{b['f_lo']:.3f}–{b['f_hi']:.3f} GHz ({b['pct']:.1f} %{'+' if b['beyond_sweep'] else ''})"  # noqa: E731
    st.caption(i18n.tr("Banda S11 < −15 dB: {b15} · < −20 dB: {b20} · minimo {m:.1f} dB a {f:.3f} GHz").format(
               b15=bw(s['bw15']), b20=bw(s['bw20']), m=s['s11_min_db'], f=s['f_min_ghz'])
               + (f" · Zin {s['zin_f0'].real:.0f}{s['zin_f0'].imag:+.0f}j Ω" if 'zin_f0' in s else ""))

    _pattern_compare(r, me, other, fm, mm_name, SOLV)

    freqs = [ff.f_ghz for ff in r.ff]
    fsel = st.select_slider("Frequenza del lobo", freqs, value=min(freqs, key=lambda x: abs(x - r.f0)),
                            format_func=lambda x: f"{x:g} GHz", key="oems_fsel")
    ff = r.ff_at(fsel)
    c = [st.container(), st.container()]          # one chart per row, full width (Ivan 10/12/2026)
    pp = ff.pattern()
    sol = SOLV[me][0]                              # the solver in every legend (Ivan 10/12/2026)

    def _tag(fig):
        return fig.for_each_trace(lambda t: t.update(name=f"{sol} · {t.name}") if t.name and t.showlegend is not False
                                  and not str(t.name).startswith(sol) else None)
    with c[0]:
        _chart(_tag(polar_fig(pp, f"Lobo co-polare {fsel:g} GHz").update_layout(height=680)))
    fig = go.Figure()
    ref = max(np.abs(pp.E).max(), np.abs(pp.H).max())
    for ph, col in ((0, "#d62728"), (45, "#2ca02c"), (90, "#1f77b4")):
        co, cr = ff.ludwig3(ph)
        fig.add_trace(go.Scatter(x=ff.theta, y=20 * np.log10(np.abs(co) / ref + 1e-12), name=f"co φ={ph}°", line=dict(color=col)))
        fig.add_trace(go.Scatter(x=ff.theta, y=20 * np.log10(np.abs(cr) / ref + 1e-12), name=f"cross φ={ph}°",
                                 line=dict(color=col, dash="dot")))
    fig.update_layout(title="Co/cross-polare (Ludwig-3)", xaxis_title="θ °", yaxis_title="dB", yaxis_range=[-70, 1],
                      xaxis_range=[0, 180], height=560)                  # θ 0–180° (Ivan 10/12/2026)
    with c[1]:
        _chart(_tag(fig))
    with c[1].popover("❓ Cos'è il Ludwig-3?"):       # Ivan, 2026-12-09: «mi aspetto che mi spieghi cosa è un Ludwig-3»
        st.markdown(LUDWIG3_HELP)
    dp = _dish_cached(*rk, float(fsel), st_)
    ps = pp.shifted(dp["phase_center"]["d_lambda"])
    c = [st.container(), st.container()]
    fig = go.Figure()
    for v, nm, col in ((ps.E, "piano E", "#d62728"), (ps.H, "piano H", "#1f77b4")):
        ph = np.degrees(np.angle(v * np.conj(v[0])))
        x = np.asarray(ps.theta_deg, dtype=float)
        # a break where the phase wraps at ±180°: no vertical lines across the chart
        jump = np.where(np.abs(np.diff(ph)) > 180)[0] + 1
        ph, x = np.insert(ph, jump, np.nan), np.insert(x, jump, np.nan)
        fig.add_trace(go.Scatter(x=x, y=ph, name=nm, line=dict(color=col), connectgaps=False))
    fig.update_layout(title=f"Fase riferita al centro di fase ({dp['phase_center']['d_mm']:+.2f} mm)", xaxis_title="θ °",
                      yaxis_title=i18n.tr("fase (°)"), yaxis_dtick=45, yaxis_range=[-185, 185], xaxis_range=[0, 180],
                      xaxis_dtick=20, height=560)
    with c[0]:
        _chart(_tag(fig))
    cv = dp["curve"]
    fig = go.Figure()
    for k, nm in (("total", "totale"), ("spill", "spillover"), ("illum", "illuminazione"), ("phase", "fase"), ("pol", "polarizz.")):
        fig.add_trace(go.Scatter(x=cv["fD"], y=100 * np.array(cv[k]), name=nm, line=dict(width=3 if k == "total" else 1.5)))
    fig.add_vline(x=spec.fD, line_dash="dash", line_color="gray")
    fig.update_layout(title=f"Efficienza vs f/D (ottimo {dp['best_fD']:.2f})", xaxis_title="f/D", yaxis_title="%",
                      yaxis_range=[40, 101], height=560)
    with c[1]:
        _chart(_tag(fig))
    rows = [{"GHz": x["f_ghz"], "−10 dB E °": round(x["bw10_E"], 1), "−10 dB H °": round(x["bw10_H"], 1),
             "X-pol dB": round(x["xpol_peak_db"], 1), "F/B dB": round(x["fb_db"], 1), i18n.tr("D dBi (piani E/H)"): round(x["D_bor_dbi"], 2),
             "C. fase mm": round(x["pc_mm"], 2), "η %": round(100 * x["eta_total"], 1), "taper dB": round(x["edge_taper_db"], 1),
             "G dBi": round(x["gain_dbi"], 2), "G/T dB/K": round(x["g_over_t_db"], 2)} for x in a["per_freq"]]
    st.dataframe(rows, hide_index=True, width="stretch")
    e = d0["eff"]
    st.caption(f"A f0: spillover {100 * e['spillover']:.1f} % · illuminazione {100 * e['illumination']:.1f} % · fase "
               f"{100 * e['phase']:.1f} % · polarizzazione {100 * e['polarization']:.1f} % · bloccaggio {100 * e['blockage']:.1f} % · "
               f"T antenna {d0['t_ant']:.1f} K (cielo {d0['t_sky']:.1f} K) · spostamento del centro di fase in banda "
               f"{a['pc_spread_mm']:.2f} mm" + (f" · P irr./P acc. {sph['rad_eff']:.3f} · scostamento BOR1 {sph['bor_dev_db']:.2f} dB"
                                                if sph else "") + f" · mesh {(r.mesh.get('cells') or 0) / 1e6:.2f} M celle, "
               f"{_fmt_time(r.timing.get('total_s'))}")
    if sph and abs(float(sph.get("rad_eff") or 1) - 1) > 0.01:
        # a metal feed radiates all it accepts: more (or much less) is the error of the simulation, said (Ivan
        # 11/12/2026: «P irr./P acc. 1.021» with no word)
        st.warning(i18n.tr("Potenza irradiata / accettata = {x:.3f}: per un feed di metallo deve essere 1. Lo "
                           "scostamento di {p:.1f} % è l'errore numerico di questa simulazione (maglia, sfera "
                           "del campo lontano): direttività e guadagno sono incerti di circa {d:.2f} dB.").format(
                     x=float(sph["rad_eff"]), p=100 * abs(float(sph["rad_eff"]) - 1),
                     d=abs(10 * np.log10(float(sph["rad_eff"])))))

    _dd = f"{feedlab.FILE_NAME}_deep_{r.meta.get('kind')}"
    _dn = _filenames.pick(st, _dd, "oems_deep")
    c = st.columns(4)
    jd = Path(r.path).parent
    if c[0].button("📄 Report HTML", key="oems_rep"):
        S["oems_report"] = deep_analysis.html_report(r, a, spec, jd / "report.html").read_bytes()
    if S.get("oems_report"):
        c[0].download_button("Scarica il report", S["oems_report"], file_name=f"{_dn}.html",
                             mime="text/html")
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        for p in deep_analysis.export_csv(r, jd / "export") + deep_analysis.export_dat(r, jd / "export"):
            z.write(p, p.name)
    _da = "data" if i18n.get_lang() == "en" else "dati"
    c[1].download_button("CSV + .dat W1GHZ", buf.getvalue(), file_name=(f"{_dn}_{_da}.zip" if _dn != _dd else f"openems_{r.meta.get('kind')}_{_da}.zip"))
    if c[2].button("↪️ Usa questo lobo nelle altre schede", key="oems_use"):
        S.fullwave = openems_sim.load_results(r.path)
        st.success("Lobo full-wave caricato: la scheda *Simulazione & S11* può usarlo al posto del modello rapido.")
    if c[3].button("📂 Apri cartella", key="oems_open_res"):
        openems_local.open_folder(jd)


_DATE_PART = __import__("re").compile(r"\d\d/\d\d \d\d:\d\d")


def _short_labels(labels):
    """Names for a comparison: only the parts of the labels (split by ' · ') that tell the runs apart, without the
    date when something else does (e.g. 'V2 · Ø apertura 30' instead of 'w2imu 24.048 GHz · 100 celle/λ · V2 ...')."""
    parts = [list(dict.fromkeys(x.split(" · "))) for x in labels]
    nodate = [[x for x in p if not _DATE_PART.fullmatch(x)] for p in parts]
    if len({tuple(p) for p in nodate}) == len(nodate):
        parts = nodate
    common = set.intersection(*[set(p) for p in parts]) if len(parts) > 1 else set()
    return [" · ".join(x for x in p if x not in common) or lab for p, lab in zip(parts, labels)]


def _param_columns(results):
    """The feed quotes that differ between the compared runs of the same feed (from their job.json), with the
    names of the Laboratorio: {column: [value per run]}. Empty for different feeds or uploaded results."""
    metas = []
    for _, r in results:
        jd = Path(r.path)
        jd = jd.parent if jd.suffix == ".json" else jd
        metas.append(openems_local.read_json(jd / "job.json", tries=2))
    kinds = {m.get("kind") for m in metas}
    if len(kinds) != 1 or None in kinds:
        return {}
    kind = kinds.pop()
    names = {"flare_length": "Lunghezza flare", "Di_input": "Ø ingresso", "input_length": "Lunghezza ingresso",
             "wall": "Spessore parete"}
    for tun in explore.TUNABLE.values():
        names.update({explore.PARAM_FROM_GEOM.get(k, k): lab for k, lab, _ in tun})
    names.update({explore.PARAM_FROM_GEOM.get(k, k): lab for k, lab, _ in explore.TUNABLE.get(kind, [])})
    params = [openems_local.rf_params(m.get("params") or {}) for m in metas]
    keys = [k for k in params[0] if all(k in q for q in params)
            and max(q[k] for q in params) - min(q[k] for q in params) > 1e-6]
    keys.sort(key=lambda k: (k not in names, k))
    return {f"{i18n.tr(names.get(k, k))}": [round(float(q[k]), 3) for q in params] for k in keys[:6]}


def _other_solver(r, me: str, done_jobs: list):
    """The newest finished run of the other solver (openEMS <-> Palace) on the same feed and frequency, or None."""
    want = "palace" if me == "openems" else "openems"
    kind = r.meta.get("kind") if hasattr(r, "meta") else None
    for j in done_jobs:
        if j.get("solver", "openems") != want or not j.get("has_results"):
            continue
        if kind and j.get("kind") != kind:
            continue
        if abs(float(j.get("f_ghz") or 0) - float(r.f0)) > 1e-3:
            continue
        try:
            R = deep_analysis.load(j["dir"])
        except Exception:                          # noqa: BLE001
            continue
        free = kind in ("eme_profiled", "step_import")
        no_geo = not (getattr(r, "geometry", None) or {}).get("r_input") or not (R.geometry or {}).get("r_input")
        # the same feed, not another of its type (Ivan 11/12/2026: a Palace curve of another free-profile feed on the
        # B); old runs without their geometry: only a catalogue feed, by type and frequency as before
        if _same_feed(r, R) or (no_geo and not free and kind):
            return want, R
    return None


def _same_feed(a, b) -> bool:
    """Two runs of the same feed: their saved geometry (radii, aperture, length) agrees within 0.01 mm. A run with no
    saved geometry is never matched."""
    ga, gb = getattr(a, "geometry", None) or {}, getattr(b, "geometry", None) or {}
    keys = ("r_input", "r_aperture", "z_aperture", "outer_radius")
    try:
        if not all(ga.get(k) is not None and gb.get(k) is not None for k in keys[:3]):
            return False
        return all(abs(float(ga[k]) - float(gb[k])) < 0.01 for k in keys if ga.get(k) is not None
                   and gb.get(k) is not None)
    except (TypeError, ValueError):
        return False


def _pattern_compare(r, me, other, fm, mm_name, SOLV):
    """E and H planes at f0, normalised: this run, the other solver and the mode matching, one colour each."""
    if other is None and not (fm and fm.get("pattern")):
        return
    f0 = float(r.f0)
    fig = go.Figure()
    for sv, R in ((me, r),) + ((other,) if other is not None else ()):
        ff = R.ff_at(f0)
        for phi, plane, dash in ((0.0, "E", "solid"), (90.0, "H", "dot")):
            j = int(np.argmin(np.abs(np.asarray(ff.phis) - phi)))
            E = np.abs(ff.Et[:, j]) ** 2 + np.abs(ff.Ep[:, j]) ** 2
            fig.add_trace(go.Scatter(x=ff.theta, y=10 * np.log10(E / E.max() + 1e-12),
                                     name=f"{SOLV[sv][0]} {plane}", line=dict(color=SOLV[sv][1], dash=dash)))
    if fm and fm.get("pattern"):
        p = fm["pattern"]
        for k, plane, dash in (("E_db", "E", "dash"), ("H_db", "H", "dashdot")):
            fig.add_trace(go.Scatter(x=p["theta"], y=p[k], name=f"{mm_name} {plane}",
                                     line=dict(color="#2ca02c", dash=dash)))
    fig.update_layout(title=i18n.tr("Diagramma a confronto a {f:g} GHz (piani E e H)").format(f=round(f0, 4)),
                      xaxis_title="θ °", yaxis_title="dB", xaxis_range=[0, 180], yaxis_range=[-50, 1], height=560)
    _chart(fig)


def _wb_col(r) -> str:
    """«S11 peggiore 47.000–47.200 GHz»: the band of the worst S11 in the column name (Ivan 11/12/2026)."""
    wb = r.get("work_band")
    return i18n.tr("S11 peggiore {a:.3f}–{b:.3f} GHz").format(a=wb[0], b=wb[1]) if wb else i18n.tr("S11 peggiore dB")


def _compare_view(results, spec):
    rows = _compare_cached(tuple((lab, r.path, _key(r.path)[1]) for lab, r in results), _spec_tuple(spec))
    short = dict(zip([lab for lab, _ in results], _short_labels([lab for lab, _ in results])))
    SOLV = {"openems": "openEMS", "palace": "Palace"}

    def legend(lab, row):                          # the solver always in the legend (Ivan 11/12/2026)
        sv = SOLV.get(row.get("solver") or "openems", "openEMS")
        parts = [p[len(sv):].strip() if p.startswith(sv) else p for p in short.get(lab, lab).split(" · ")]
        return " · ".join([sv] + [p for p in parts if p])
    names = [legend(lab, row) for (lab, _), row in zip(results, rows)]
    pcols = _param_columns(results)
    table = [{"Simulazione": lab,
              **{k: v[i] for k, v in pcols.items()},
              "S11 f0 dB": round(r["s11_f0_db"], 1), _wb_col(r): round(r["s11_max_band_db"], 1),
              "D dBi": round(r["D_dbi"], 2), "η %": round(100 * r["eta"], 1), "G dBi": round(r["gain_dbi"], 2),
              "G/T": round(r["g_over_t_db"], 2), "X-pol dB": round(r["xpol_db"], 1), "C. fase mm": round(r["pc_mm"], 2),
              "M celle": round(r["cells_M"], 2), "min": round(r["time_min"], 1)}
             for i, ((lab, _), r) in enumerate(zip(results, rows))]
    st.dataframe(table, hide_index=True, width="stretch")
    best = max(rows, key=lambda r: r["g_over_t_db"])
    st.info(f"G/T migliore: **{names[rows.index(best)]}** ({best['g_over_t_db']:.2f} dB/K, "
            f"η {100 * best['eta']:.1f} %).")
    st.caption(_spec_line(spec))
    if feedlab.EDITION:
        from feedlab_core import fig_pdf
        for row in table:
            fig_pdf.note(" · ".join(f"{i18n.tr(k)} {v}" for k, v in row.items()     # Palace has no cells/λ
                                    if v not in (None, "") and not (k == "M celle" and not v)))
    if feedlab.EDITION:                      # PRO: openEMS vs Palace on the same feed (FeedLab-core)
        from feedlab_core import app_palace
        app_palace.render_solver_diff(results, rows)
    if len({r["cells_per_lambda"] for r in rows}) == len(rows):
        conv = deep_analysis.convergence([dict(r) for r in rows])
        if conv["ok"] is True:
            st.success("Mesh convergente: tra le due mesh più fitte D cambia < 0.1 dB, η < 0.5 %, S11 < 2 dB.")
        elif conv["ok"] is False:
            st.warning("Mesh non ancora convergente: aggiungi una simulazione con più celle per λ.")
    st.pills(i18n.tr("Curve da mostrare in tutti i grafici"), list(_RES_SOURCES), selection_mode="multi",
             default=list(_RES_SOURCES), key="res_src", format_func=lambda k: _RES_SOURCES[k])
    pal = ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd", "#8c564b", "#e377c2", "#17becf"]
    fig = go.Figure()
    for k, ((label, r), nm) in enumerate(zip(results, names)):
        fig.add_trace(go.Scatter(x=r.freq_ghz, y=r.s11_db, name=nm, line=dict(color=pal[k % len(pal)])))
    for lvl in (-15, -20):
        fig.add_hline(y=lvl, line_dash="dot", line_color="gray")
    fig.update_layout(title="S11 a confronto", xaxis_title="GHz", yaxis_title="dB", height=560)
    _chart(fig)
    # the patterns of every run, overlaid (Ivan 11/12/2026: «tutto qui?» with two runs chosen)
    for title, plane in (("Diagramma piano E a f0", 0.0), ("Diagramma piano H a f0", 90.0)):
        fig = go.Figure()
        for k, ((label, r), nm) in enumerate(zip(results, names)):
            try:
                ff = r.ff_at(float(r.f0))
                jj = int(np.argmin(np.abs(np.asarray(ff.phis) - plane)))
                E = np.abs(ff.Et[:, jj]) ** 2 + np.abs(ff.Ep[:, jj]) ** 2
            except Exception:                      # noqa: BLE001 - a run with no far field at f0
                continue
            fig.add_trace(go.Scatter(x=ff.theta, y=10 * np.log10(E / E.max() + 1e-12), name=nm,
                                     line=dict(color=pal[k % len(pal)])))
        fig.update_layout(title=i18n.tr(title), xaxis_title="θ °", yaxis_title="dB", xaxis_range=[0, 180],
                          yaxis_range=[-50, 1], height=560)
        _chart(fig)
    fig = go.Figure()
    for k, ((label, r), nm) in enumerate(zip(results, names)):
        try:
            ff = r.ff_at(float(r.f0))
            co, cr = ff.ludwig3(45)
            pp = ff.pattern()
            ref = max(np.abs(pp.E).max(), np.abs(pp.H).max())
        except Exception:                          # noqa: BLE001
            continue
        col = pal[k % len(pal)]
        fig.add_trace(go.Scatter(x=ff.theta, y=20 * np.log10(np.abs(co) / ref + 1e-12), name=f"{nm} · co",
                                 line=dict(color=col)))
        fig.add_trace(go.Scatter(x=ff.theta, y=20 * np.log10(np.abs(cr) / ref + 1e-12), name=f"{nm} · cross",
                                 line=dict(color=col, dash="dot")))
    fig.update_layout(title=i18n.tr("Co/cross-polare (Ludwig-3) φ=45° a f0"), xaxis_title="θ °", yaxis_title="dB",
                      yaxis_range=[-70, 1], xaxis_range=[0, 180], height=560)
    _chart(fig)
    st.caption(i18n.tr("Per lobo 3D, fase e curva di efficienza di una simulazione: premi il suo «📊 Risultati» in ③."))


# ================================================================== entry point
def render(S, geo, polar_fig):
    dish = S.dish or wizard.dish_from_prime(600, 0.6)
    if feedlab.EDITION:                      # mm-FeedLab PRO: T-Solver openEMS or F-Solver Palace (FeedLab-core)
        # the simple page (Ivan 10/12/2026): solver, mesh, where, «▶ Avvia» on top, then prepare another and start
        # it again; installation, options and space mapping in closed boxes; simulations and results once, below
        from feedlab_core import app_palace
        app_palace.render_header("Simulazione full-wave")
        openems_why.render(st)               # one box for both solvers (FeedLab PRO texts)
        if app_palace.choose_solver(S, geo) == "palace":
            app_palace.render_new(S, geo)
            ready = bool(app_palace._find().get("ok"))
            with st.expander(i18n.tr("🛠️ Installazione Palace"), expanded=not ready):
                app_palace.render_install(S)
        else:
            _new_section(S, geo, dish)
            ready = bool(_env_state(S).get("py")) or _on_server()
            with st.expander(i18n.tr("🛠️ Installazione openEMS"), expanded=not ready):
                _install_section(S)
            with st.expander(i18n.tr("⑤ Space mapping")):
                _spacemap_section(S, geo, dish)
        _common_sections(S, geo, dish, polar_fig)
        return
    else:
        # why openEMS: the shared explanation of FeedLab-core, the same text in mm-FeedLab and FeedLab cm
        openems_why.render_header(st, "Deep analysis full-wave con openEMS (opzionale)")
    openems_why.render(st)
    t = st.tabs(["① Installazione openEMS", "② Nuova analisi", "③ Simulazioni", "④ Risultati", "⑤ Space mapping"])
    with t[0]:
        _install_section(S)
    with t[1]:
        _new_section(S, geo, dish)
    with t[2]:
        _jobs_section(S)
    with t[3]:
        _results_section(S, geo, dish, polar_fig)
    with t[4]:
        _spacemap_section(S, geo, dish)


def render_jobs_only(S, polar_fig=None):
    """FeedLab PRO with no feed open: the simulations and their results (the reconnection of those on the servers
    too). ④ is there also without a feed (Ivan 10/12/2026: «where is the tab?»): the feed of the simulation chosen
    is rebuilt from its own band and type, the dish is set in ④."""
    from feedlab_core import palace_local
    try:
        for name in palace_local.resume_interrupted():
            _st.toast(i18n.tr("Palace: ricollegato all'analisi in corso sul server ({n})").format(n=name))
    except Exception:                              # noqa: BLE001 - never blocks the tab
        pass
    _common_sections(S, None, None, polar_fig)


def _common_sections(S, geo, dish, polar_fig):
    """FeedLab PRO: the simulations of both solvers and their results, once, under the solver's own tabs (Ivan
    10/12/2026, approved on the preview)."""
    st.divider()
    st.subheader(i18n.tr("Simulazioni e risultati · openEMS e Palace"))
    # ④ is computed only while it is open (FeedLab PRO 0.9.6: the first analysis of the results took ~10 s at every
    # opening of a project, even with ④ closed); its choices are kept while it is closed. Not in a fragment: a click
    # on ④ while the page was still being computed got lost there (the tab looked open and stayed empty).
    if S.pop("_open_results", False):          # «📊 Vedi i risultati» / «📊 Confronta i risultati» in ③
        S["fw_common_tab"] = i18n.tr("④ Risultati")
    # ④ Risultati first, open when the page opens (Ivan 11/12/2026: «voglio che si veda per prima la pagina dei
    # risultati e non le simulazioni»)
    t = st.tabs(["④ Risultati", "③ Simulazioni"], on_change="rerun", key="fw_common_tab")  # numbers the texts use
    with t[1]:
        _jobs_section(S)
    if t[0].open:
        with t[0]:
            _results_section(S, geo, dish, polar_fig)
    else:
        for k in [k for k in S.keys() if k in _RES_KEYS or str(k).startswith("da_")]:
            S[k] = S[k]


_RES_KEYS = ("oems_sel", "res_src", "oems_fsel")        # and the «Parabola e ricevitore» boxes, da_*

# ================================================================== 5. space mapping
def _cells_help(f0):
    n = openems_sim.suggested_cells(f0)
    c = 299.792458 / f0 / n
    return i18n.tr("consigliato per questa banda: {n} celle/λ (cella {c:.2f} mm, quote arrotondate al massimo di ±{e:.2f} mm, come la tolleranza di lavorazione); più celle = più precisione, più RAM e tempo").format(n=n, c=c, e=c / 2)


def _sm_cfg(f0, cells):
    return openems_sim.DeepConfig(f_lo=f0 * 0.95, f_hi=f0 * 1.05, cells_per_lambda=int(cells), ff_freqs=[float(f0)],
                                  sphere=False, n_freq=101)


def _sm_launch(study: spacemap.SMStudy, pt: spacemap.SMPoint, env, cells: int):
    g = geometry.build(study.kind, study.f_ghz, fD=study.fD_design or study.sc.fD, wall=study.wall, **pt.over)
    i = study.points.index(pt)
    jd = openems_local.create_job(g, _sm_cfg(study.f_ghz, cells), label=f"SM {study.id} #{i}",
                                  study=f"space mapping {study.id}")
    pt.job = str(jd)
    study.save(openems_local.work_dir())
    openems_local.start_batch([jd], env["py"]["python"], env["inst"])


def _sm_fullwave(study):
    def fw(p):
        if not p.job:
            return None
        js = openems_local.job_state(p.job)
        if js["state"] == "done":
            return spacemap.fullwave_metrics(Path(p.job) / "results.json", study, p.over)
        if js["state"] in ("error", "stopped", "interrotto"):
            raise RuntimeError(f"simulazione {js['state']}: {js['error'][:200]}")
        return None
    return fw


def _sm_advance(study, env, cells):
    try:
        pt = spacemap.step(study, fullwave=_sm_fullwave(study))
    except RuntimeError as ex:
        study.status, study.note = "errore", str(ex)
        study.save(openems_local.work_dir())
        return
    study.save(openems_local.work_dir())
    if pt is not None and env["py"]:
        _sm_launch(study, pt, env, cells)


def _spacemap_section(S, geo, dish):
    st.markdown("Il **modello rapido** esplora, **openEMS** verifica pochi candidati e le differenze **correggono** il "
                "modello rapido, che viene ottimizzato di nuovo. Si ripete finché il risultato full-wave smette di migliorare "
                "(space mapping). Ogni iterazione è una simulazione openEMS in background.")
    env = _env_state(S)
    kind = geo.kind
    if kind not in geometry.MODEMATCH_OK or kind not in explore.TUNABLE or isinstance(geo, geometry.RectHornGeometry):
        st.info("Lo space mapping usa il modello rapido: disponibile per guida aperta, W2IMU, Skobelev, Pickett-Potter.")
    else:
        c = st.columns(4, vertical_alignment="bottom")
        objective = c[0].selectbox("Obiettivo", list(explore.OBJECTIVES), format_func=lambda k: explore.OBJECTIVES[k],
                                   index=1, key="sm_obj")
        keys = c[1].multiselect("Quote da ottimizzare", [k for k, _, _ in explore.TUNABLE[kind]],
                                default=[k for k, _, _ in explore.TUNABLE[kind]][:2], key="sm_keys",
                                format_func=lambda k: dict((a, b) for a, b, _ in explore.TUNABLE[kind])[k])
        cells = c[2].select_slider("Celle per λ", openems_sim.CELL_PRESETS, openems_sim.suggested_cells(geo.f_ghz),
                                   key=f"sm_cells_{geo.f_ghz:g}", help=_cells_help(geo.f_ghz))
        max_iter = c[3].slider("Simulazioni openEMS massime", 2, 8, 5, key="sm_max")
        c = st.columns(3, vertical_alignment="bottom")
        tol_mm = c[0].number_input("Convergenza: variazione quote < (mm)", 0.001, 0.2, 0.01, 0.005, format="%.3f", key="sm_tol")
        s11_lim = c[1].slider("S11 massimo (dB)", -30, -10, -18, key="sm_s11")
        auto = c[2].checkbox("Avanza da solo a fine simulazione", True, key="sm_auto",
                             help="quando la scheda è aperta, mm-FeedLab controlla ogni 10 s e lancia il candidato successivo")
        est = openems_sim.mesh_estimate(geo, _sm_cfg(geo.f_ghz, cells))
        st.caption(f"Ogni simulazione ≈ {_fmt_time(est['time_min'] * 60)}, RAM ≈ {est['ram_mb']:.0f} MB; "
                   f"in totale al massimo {max_iter} simulazioni.")
        if st.button("▶️ Avvia space mapping", type="primary", disabled=not env["py"] or not keys, key="sm_go"):
            sc = explore.Scenario(dish.kind, dish.D_mm, dish.fD, material=S.get("material", "Ottone CuZn39Pb3"))
            with st.spinner("Punto di partenza…"):
                study = spacemap.new_study(kind, geo.f_ghz, sc, objective, keys, dict(S.overrides.get(kind, {})),
                                           S.wall, None, s11_lim, tol_mm, max_iter)
                study.note = "auto" if auto else ""
                _sm_launch(study, study.points[0], env, cells)
            st.success("Prima simulazione avviata: segui l'avanzamento qui sotto e in **Simulazioni**.")
        if not env["py"]:
            st.caption("Prima installa openEMS (sezione ①).")
    st.divider()
    _sm_studies(S, env)


@_auto("10s")
def _sm_studies(S, env):
    studies = spacemap.list_studies(openems_local.work_dir())
    if not studies:
        st.info("Nessuno studio di space mapping.")
        return
    for study in studies[:10]:
        cells = S.get(f"sm_cells_{study.f_ghz:g}", openems_sim.suggested_cells(study.f_ghz))
        if study.status == "in corso" and study.note == "auto":
            last = study.points[-1]
            if last.job and openems_local.job_state(last.job)["state"] in ("done", "error", "stopped", "interrotto"):
                _sm_advance(study, env, cells)
        best = spacemap.best_point(study)
        with st.expander(f"{study.kind} {study.f_ghz:g} GHz · {explore.OBJECTIVES[study.objective]} · {study.status} · "
                         f"{sum(1 for p in study.points if p.fw)} simulazioni", expanded=study is studies[0]):
            rows = []
            x0 = study.x0()
            for i, p in enumerate(study.points):
                stt = openems_local.job_state(p.job)["state"] if p.job else "—"
                r = {"#": i}
                for k in study.keys:
                    r[k] = f"{p.over.get(k, x0[k]):.3f}"
                r["Obiettivo rapido"] = f"{p.fast['objective']:.2f}"
                r["Obiettivo openEMS"] = f"{p.fw['objective']:.2f}" if p.fw else STATE_IT.get(stt, stt)
                r["Δ openEMS − rapido"] = f"{p.fw['objective'] - p.fast['objective']:+.2f}" if p.fw else ""
                r["η openEMS"] = f"{100 * p.fw['eta']:.1f} %" if p.fw else ""
                r["S11 openEMS"] = f"{p.fw['s11_db']:.1f} dB" if p.fw else ""
                rows.append(r)
            st.dataframe(rows, hide_index=True, width="stretch")
            if study.note and study.note != "auto":
                st.warning(study.note)
            c = st.columns(3)
            if study.status == "in corso" and study.note != "auto":
                last = study.points[-1]
                ready = last.job and openems_local.job_state(last.job)["state"] == "done"
                if c[0].button("➡️ Iterazione successiva", disabled=not ready, key="smn" + study.id):
                    with st.spinner("Correzione del modello rapido e nuovo candidato…"):
                        _sm_advance(study, env, cells)
            if best is not None and c[1].button("✅ Applica il migliore al progetto", key="sma" + study.id):
                S.overrides[study.kind] = {k: v for k, v in best.over.items()}
                for k, v in best.over.items():
                    S[f"lab_{study.kind}_{k}"] = float(v)
                st.success("Quote applicate: le trovi in Progetto feed e Laboratorio.")
            if best is not None:
                c[2].caption(f"Migliore verificato full-wave: {best.fw['objective']:.2f} "
                             f"(η {100 * best.fw['eta']:.1f}%, S11 {best.fw['s11_db']:.1f} dB)")
