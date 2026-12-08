# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Ivan De Cesaris, IZ0JNY
"""Tab «🧮 Palace FEM» of mm-FeedLab Pro (TEST build only): guided install of WSL2 + Palace, then the Palace
simulation from FeedLab-core when it is there (written by the cm-FeedLab project)."""
from __future__ import annotations

import importlib

import streamlit as _st

from feedlab import palace_wsl
from feedlab_core import i18n, openems_local

st = i18n.wrap(_st)
_fragment = getattr(_st, "fragment", None)


def _auto(run_every):
    def deco(fn):
        return fn if _fragment is None else _fragment(run_every=run_every)(fn)
    return deco


def _state(S, refresh=False):
    if refresh or "palace_check" not in S:
        S["palace_check"] = palace_wsl.check()
    return S["palace_check"]


def _core_palace():
    """The Palace simulation of FeedLab-core (module feedlab_core.palace_sim), None until the core has it."""
    try:
        return importlib.import_module("feedlab_core.palace_sim")
    except ImportError:
        return None


def _checklist(done, current="", running=False):
    lines = []
    for s in palace_wsl.STEPS:
        mark = "✅" if s in done else ("⏳" if s == current and running else "▫️")
        lines.append(f"{mark} {i18n.tr(palace_wsl.STEP_LABELS[s])}")
    st.markdown("  \n".join(lines))


@_auto(run_every=2)
def _progress(S):
    d = openems_local.read_status(S["palace_install_status"]) or {"state": "running", "step": "", "progress": 0.0,
                                                                  "log": [], "steps_done": []}
    sub = d.get("sub")
    text = palace_wsl.SUB_LABELS.get(sub) if d.get("step") == "palace" and sub else palace_wsl.STEP_LABELS.get(d.get("step"), "")
    st.progress(min(1.0, float(d.get("progress", 0))), text=i18n.tr(text or "avvio"))
    _checklist(d.get("steps_done", []), d.get("step", ""), d.get("state") == "running")
    with st.expander("Dettagli", expanded=d.get("state") == "error"):
        st.code("\n".join(d.get("log", []))[-4000:] or "…")
    if d.get("state") == "done":
        st.success("Palace è installato e funzionante in WSL2.")
    elif d.get("state") == "reboot":
        st.warning("WSL2 è installato: **riavvia Windows**, poi riapri mm-FeedLab Pro e premi di nuovo "
                   "«Installa Palace»: riparte da dove era.")
    elif d.get("state") == "error":
        st.error(d.get("error", "errore"))
    if d.get("state") in ("done", "reboot", "error") and st.button("Chiudi", key="palace_inst_close"):
        S.pop("palace_install_status", None)
        _state(S, refresh=True)
        st.rerun()


def _install_section(S):
    st.subheader("① Installazione di Palace")
    d = _state(S)
    if not d["windows"]:
        st.info("L'installazione guidata con WSL2 serve solo su Windows. Su Linux installa Palace con Spack "
                "(`spack install palace`) e metti il comando `palace` nel PATH.")
        return
    c = st.columns([3, 1])
    with c[0]:
        if d["palace"]:
            st.success(i18n.tr("Palace è installato in WSL2") + (i18n.tr(" (versione {v})").format(v=d["version"]) if d["version"] else "") + ".")
        else:
            st.warning("Palace non è ancora installato su questo PC.")
        if not S.get("palace_install_status"):
            _checklist(d["steps_done"])
    if c[1].button("🔄 Verifica di nuovo", key="palace_recheck"):
        _state(S, refresh=True)
        st.rerun()
    if S.get("palace_install_status"):
        _progress(S)
        return
    if d["palace"]:
        with st.expander("Disinstallare Palace e WSL2"):
            st.markdown("Palace e la sua distribuzione Linux si tolgono con un solo comando, da PowerShell:")
            st.code(palace_wsl.UNINSTALL_CMD, language="powershell")
            st.caption("Gli altri programmi e le altre distribuzioni WSL non vengono toccati.")
        return
    st.markdown(
        "La procedura fa tutto da sola, un passo dopo l'altro:\n"
        "1. **WSL2**: Windows chiede l'autorizzazione di amministratore, poi va **riavviato** "
        "(dopo il riavvio riapri mm-FeedLab Pro e premi di nuovo il tasto: riparte da dove era);\n"
        "2. **Ubuntu 24.04** in una distribuzione propria, «FeedLab-Palace», separata da eventuali altre;\n"
        "3. **Palace** con Spack: da **30 a 90 minuti** e circa **10 GB** di spazio sul disco C.\n\n"
        "Serve la virtualizzazione attiva nel BIOS/UEFI (di solito lo è già) e una connessione a Internet.")
    if st.button("⬇️ Installa Palace", type="primary", key="palace_install"):
        S["palace_install_status"] = str(palace_wsl.start_guided_install())
        st.rerun()


def _sim_section(S, geo_fn):
    st.subheader("② Simulazione con Palace")
    mod = _core_palace()
    if mod is None or not hasattr(mod, "render"):
        st.info("La simulazione con Palace (geometria, mesh, calcolo e risultati) arriva dal motore comune "
                "FeedLab-core e sarà attiva in una prossima build di test di mm-FeedLab Pro.")
        return
    if not _state(S)["palace"] and _state(S)["windows"]:
        st.warning("Prima installa Palace con la procedura qui sopra.")
        return
    try:
        geo = geo_fn() if callable(geo_fn) else geo_fn
    except Exception:                                         # noqa: BLE001 - no design chosen yet
        geo = None
    if geo is None:
        st.info("Per simulare scegli prima frequenza, parabola e tipo di feed.")
        return
    mod.render(S, geo, run=palace_wsl.run_palace, command=palace_wsl.palace_command)


def render(S, geo_fn=None):
    """geo_fn: function giving the current feed geometry (called only for the simulation, when there is a design)."""
    st.info("**mm-FeedLab Pro — versione di test.** Palace (AWS, licenza Apache-2.0) è un solutore agli elementi "
            "finiti (FEM) nel dominio della frequenza, in alternativa a openEMS. Gira su Linux: su Windows "
            "mm-FeedLab Pro lo usa dentro WSL2, il Linux integrato in Windows.")
    _install_section(S)
    st.divider()
    _sim_section(S, geo_fn)
