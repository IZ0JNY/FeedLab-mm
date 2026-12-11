# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Ivan De Cesaris, IZ0JNY
"""docs/VALIDATION.md: FeedLab's fast simulator against openEMS (and, when they arrive, real measurements).

    python tools/build_validation.py            # rewrites docs/VALIDATION.md

The openEMS numbers are the simulations already in the repository (fdtd/results/benchmark_*.json and the
published projects in projects/fD0.40/); the fast numbers are computed again here with the current FeedLab,
with the same definition of efficiency (spillover × taper × phase × cross-pol × (1 − |S11|²), phase centre at
f0, blocking excluded). Measured values are typed by hand in docs/VALIDATION_MISURE.json.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import feedlab  # noqa: F401,E402  (FeedLab-core on the path, program = mm-FeedLab)
from feedlab_core import modematch  # noqa: E402
from feedlab_core import efficiency, geometry
from feedlab_core.waveguide import wavelength_mm  # noqa: E402

RES = ROOT / "fdtd" / "results"
OUT = ROOT / "docs" / "VALIDATION.md"
MEAS = ROOT / "docs" / "VALIDATION_MISURE.json"
NAMES = {"w2imu": "W2IMU dual-mode (W1GHZ)", "w2imu_oe2igl": "W2IMU Dual-Mode Feedhorn, OE2IGL",
         "iz0jny": "IZ0JNY Dual-Flare", "skobelev": "Skobelev optimum dual-mode", "pickett_potter": "Pickett-Potter",
         "conical": "Horn conico", "axial_corrugated": "Axial Corrugated CT1DMK, OE2IGL",
         "chaparral": "Chaparral", "ve4ma": "VE4MA", "large_w2imu_30": "Large W2IMU 30°",
         "feed04_corrugated": "Feed 0.4 f/D (corrugato, ottimizzato openEMS)"}


def fast_ill(kind: str, f: float, fD: float) -> dict | None:
    """Fast simulator (mode matching + aperture integration) with the openEMS benchmark's definition."""
    if kind not in geometry.MODEMATCH_OK:
        return None
    geo = geometry.build(kind, f, fD=fD)
    lam = wavelength_mm(f)
    r = modematch.simulate(geo.staircase(lam / 40), [f], n_modes=16)
    pat = modematch.aperture_pattern(r, 0, f, n_rho=48, n_phi=60, n_theta=361)
    pc, _ = efficiency.phase_center_by_efficiency(pat, fD, span_lambda=0.8, step=0.01)
    e = efficiency.dish_efficiency(pat.shifted(pc), fD, 0.0)
    ill = e.spillover * e.illumination * e.phase * e.polarization
    s11 = float(r.s11_db[0])
    return {"eta": ill * (1 - 10 ** (s11 / 10)), "spill": e.spillover, "taper": e.illumination,
            "edge": e.edge_taper_db, "s11": s11, "pc_lambda": pc}


def _f0(rec: dict) -> dict:
    f0 = rec.get("f0_ghz", 10.368)
    return min(rec["per_freq"], key=lambda x: abs(x["f_ghz"] - f0))


def _p(v, d=1):
    return "–" if v is None else f"{100 * v:.{d}f} %"


def _db(v):
    return "–" if v is None else f"{v:.1f} dB"


def _delta(a, b):
    return "–" if a is None or b is None else f"{100 * (a - b):+.1f}"


def benchmark_table(fD: float, cpl: int = 16) -> list[str]:
    path = RES / f"benchmark_fD{fD:.2f}_{cpl}cpl.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    out = [f"### f/D {fD:g}, 10.368 GHz (quote in λ: valgono per ogni banda)", "",
           f"openEMS: `{path.relative_to(ROOT).as_posix()}` (λ/{cpl}).", "",
           "| Feed | η rapido | η openEMS | Δ (punti) | Bordo rapido / openEMS | S11 a f0 rapido / openEMS | Spillover rapido / openEMS |",
           "|---|---|---|---|---|---|---|"]
    rows = []
    for kind, rec in data.items():
        o = _f0(rec)
        fs = fast_ill(kind, rec.get("f0_ghz", 10.368), fD)
        rows.append((kind, o, fs))
        out.append(f"| {NAMES.get(kind, kind)} | {_p(fs and fs['eta'])} | {_p(o['eta'])} | "
                   f"{_delta(fs and fs['eta'], o['eta'])} | {_db(fs and fs['edge'])} / {_db(o['edge_taper_db'])} | "
                   f"{_db(fs and fs['s11'])} / {_db(o['s11_db'])} | {_p(fs and fs['spill'])} / {_p(o['spill'])} |")
    return out + [""], rows


def projects_table() -> list[str]:
    out = ["### Progetti pubblicati f/D 0.4 (parabola primo fuoco 3 m, efficienza totale con blocking)", "",
           "Dai file `projects/fD0.40/*_3m.feedlab.json`: «openEMS» è il lobo full-wave salvato nel progetto, "
           "«rapido» è il simulatore interno sullo stesso feed (campo `results_fast_solver`).", "",
           "| Feed | f (GHz) | η rapido | η openEMS | Δ (punti) | G rapido / openEMS | Bordo rapido / openEMS | S11 rapido / openEMS |",
           "|---|---|---|---|---|---|---|---|"]
    rows = []
    for p in sorted((ROOT / "projects" / "fD0.40").glob("*_3m.feedlab.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        fam = p.name.split("_fD")[0]
        f = d["inputs"]["f_ghz"]
        r = d.get("results") or {}
        q = d.get("results_fast_solver")
        oems = r if str(r.get("source", "")).startswith("openEMS") else None
        if q is None and oems is None:            # Feed 0.4 f/D: fast solver not valid, openEMS in openems_optimum
            opt = d.get("openems_optimum") or {}
            out.append(f"| {NAMES.get(fam, fam)} | {f:g} | n/d (scalini assiali) | {_p(opt.get('eta_mean'))} ¹ | – | – | – | "
                       f"– / {_db(opt.get('s11_max_db'))} ¹ |")
            rows.append((fam, f, None, opt.get("eta_mean")))
            continue
        out.append(f"| {NAMES.get(fam, fam)} | {f:g} | {_p(q and q['eta'])} | {_p(oems and oems['eta'])} | "
                   f"{_delta(q and q['eta'], oems and oems['eta'])} | "
                   f"{q['gain_dbi']:.2f} / {oems['gain_dbi']:.2f} dBi | {_db(q['edge_taper_db'])} / {_db(oems['edge_taper_db'])} | "
                   f"{_db(q['s11_db'])} / {_db(oems['s11_db'])} |")
        rows.append((fam, f, q["eta"], oems["eta"]))
    out += ["", "¹ illuminatore (senza blocking), media su f0 ± 2 % e S11 massimo in banda, da "
                "`fdtd/RISULTATI_fD040.md`: il simulatore rapido non copre gli scalini assiali del corrugato.", ""]
    return out, rows


def measurements_table(oems: dict) -> list[str]:
    meas = json.loads(MEAS.read_text(encoding="utf-8")) if MEAS.exists() else []
    out = ["## Misure", "",
           "Da riempire con le misure sui feed costruiti (scheda 🧪 Misure vs simulazione: S11 dal VNA, diagramma E/H, "
           "Sun noise). Si aggiungono in `docs/VALIDATION_MISURE.json` e si rigenera questa pagina con "
           "`python tools/build_validation.py`. Campi di ogni misura: `feed`, `f_ghz`, `dish`, `s11`, `w10`, "
           "`eta_sun`, `eta_openems`, `who` (testo libero).", "",
           "| Feed | f (GHz) | Parabola | S11 misurato | Larghezza −10 dB E / H | η da Sun noise | η openEMS | Chi / quando |",
           "|---|---|---|---|---|---|---|---|"]
    for m in meas:
        out.append("| " + " | ".join(str(m.get(k) or "") for k in
                                      ("feed", "f_ghz", "dish", "s11", "w10", "eta_sun", "eta_openems", "who")) + " |")
    if not meas:
        for fam in ("feed04_corrugated", "ve4ma", "chaparral", "large_w2imu_30"):
            for f in (10.368, 24.048):
                out.append(f"| {NAMES[fam]} | {f:g} | 3 m f/D 0.4 |  |  |  | {_p(oems.get((fam, f)))} |  |")
    return out + [""]


def build() -> str:
    t6, r6 = benchmark_table(0.6)
    t4, r4 = benchmark_table(0.4)
    tp, rp = projects_table()
    both = [(fs["eta"], o["eta"]) for _, o, fs in r6 + r4 if fs]
    d = [100 * (a - b) for a, b in both]
    lines = [
        "# Validazione di FeedLab: simulatore rapido, openEMS e misure", "",
        "*Pagina generata da `tools/build_validation.py`: non modificarla a mano (un test controlla che sia aggiornata).*", "",
        "Il simulatore rapido di FeedLab (mode matching nella guida + integrazione dell'apertura) risponde in secondi; "
        "openEMS (FDTD, full-wave) in minuti o ore. Questa pagina dice quanto si discostano sui feed pubblicati, "
        "con la stessa definizione di efficienza: spillover × taper × fase × cross-pol × (1 − |S11|²), centro di fase "
        "a f0, blocking escluso (tranne la tabella dei progetti).", "",
        "## In breve", "",
        f"- Feed lisci a guida circolare ({len(both)} confronti, f/D 0.4 e 0.6): scarto medio "
        f"{sum(d) / len(d):+.1f} punti, massimo {max(d, key=abs):+.1f} punti di efficienza." if d else "",
        "- Feed con anelli coassiali (VE4MA, Chaparral): il simulatore rapido usa un modello d'apertura semplice e "
        "sottostima l'efficienza (vedi la tabella dei progetti): per questi feed fa fede openEMS.",
        "- Corrugati ad anelli assiali: il simulatore rapido non li copre, si usa openEMS.",
        "- S11: il modello rapido tratta l'apertura come una flangia, quindi la stima è indicativa "
        "(ottimistica sotto 1 λ di apertura).", "",
        "## Simulatore rapido e openEMS", ""] + t6 + t4 + tp + measurements_table({(fam, f): o for fam, f, _, o in rp})
    return "\n".join(l for l in lines if l is not None) + "\n"


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    print(OUT)
