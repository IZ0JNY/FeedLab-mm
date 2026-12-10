# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Ivan De Cesaris, IZ0JNY
"""«🔗 Flange – Guide d'onda» tab, FeedLab PRO only (Ivan 9/12/2026).

For every rectangular waveguide the program uses: the names of the GUIDE (EIA WR, MIL RG-xx/U, IEC R, British
WG) and of its FLANGES (MIL UG-xxx/U, square or round variant, IEC, British), band and inner size. Picking a guide
and one of its flanges draws a dimensioned sheet (front view of the flange, section of the guide) with every
dimension in mm and inch, also as PDF. The sheet is drawn by the program from the standard data, it is not a
manufacturer's drawing.

Sources (checked 9/12/2026):
  * Flann Microwave, «Waveguide and Flange Data» (1/2026): WG/R/WR, band, inner size, standard flanges, A/E/F,
    holes, PCD, dowels (the data of feedlab_core.flanges);
  * Mi-Wave, catalogue appendices: MIL UG cover/choke/round per size (UG-595/596A/425, UG-599/600/381, UG-383,
    UG-385, UG-387, -M), M3922 numbers, round flange OD, bolt circle and boss (column P);
  * everythingrf.com «Waveguide sizes»: WR / WG / R table; rfcafe.com «Waveguide chart»: MIL RG-xx/U per guide;
  * rfessentials.com «Waveguide flanges»: WR-90 UG-135/U cover and UG-136/U choke, «gold over nickel on brass is
    the standard for mm-wave».
Not confirmed by these sources and so NOT shown: «FUGP» names, a square UG-599/U for WR-22 (UG-599/U is WR-28).
"""
from __future__ import annotations

import io
import functools
import math
from dataclasses import dataclass

from feedlab_core import flanges as _fl
from feedlab_core.waveguide import RECT_WG

INCH = 25.4
C0 = 299.792458                                   # mm·GHz


@dataclass(frozen=True)
class Guide:
    wr: str
    wg: str                 # British (RCSC) WG number
    iec: str                # IEC 60153 R number
    mil: str                # MIL-DTL-85 RG-xx/U (material)
    flanges: tuple          # (name, shape, kind) — the first is the usual one


# MIL RG numbers: rfcafe.com waveguide chart (b = brass, a = aluminium, c = copper, s = silver)
GUIDES = {g.wr: g for g in [
    Guide("WR-90", "WG16", "R100", "RG-52/U (ottone), RG-67/U (alluminio)",
          (("UG-135/U", "square", "cover"), ("UG-39/U", "square", "cover"), ("UG-136/U", "square", "choke"))),
    Guide("WR-75", "WG17", "R120", "RG-346/U (rame), RG-347/U (alluminio)", (("UBR 120", "square", "cover"),)),
    Guide("WR-42", "WG20", "R220", "RG-53/U (ottone), RG-121/U (alluminio)",
          (("UG-595/U", "square", "cover"), ("UG-596A/U", "square", "choke"), ("UG-425/U", "round", "cover"))),
    Guide("WR-28", "WG22", "R320", "RG-96/U (argento), RG-271/U (rame)",
          (("UG-599/U", "square", "cover"), ("UG-600/U", "square", "choke"), ("UG-381/U", "round", "cover"))),
    Guide("WR-22", "WG23", "R400", "RG-97/U (argento)", (("UG-383/U", "round", "cover"),)),
    Guide("WR-19", "WG24", "R500", "—", (("UG-383/U-M", "round", "cover"),)),
    Guide("WR-15", "WG25", "R620", "RG-98/U (argento)", (("UG-385/U", "round", "cover"),)),
    Guide("WR-12", "WG26", "R740", "RG-99/U (argento)", (("UG-387/U", "round", "cover"),)),
    Guide("WR-10", "WG27", "R900", "—", (("UG-387/U-M", "round", "cover"),)),
    Guide("WR-8", "WG28", "R1200", "RG-138/U (argento)", (("UG-387/U-M", "round", "cover"),)),
    Guide("WR-6", "WG29", "R1400", "RG-136/U (argento, WR-7)", (("UG-387/U-M", "round", "cover"),)),
    Guide("WR-5", "WG30", "R1800", "—", (("UG-387/U-M", "round", "cover"),)),
    Guide("WR-4", "WG31", "R2200", "RG-137/U", (("UG-387/U-M", "round", "cover"),)),
    Guide("WR-3", "WG32", "R2600", "RG-139/U (argento)", (("UG-387/U-M", "round", "cover"),)),
]}

# round flanges: OD, bolt circle, boss (Mi-Wave appendix, columns M, N, P): 1.125"/0.9375"/0.500" (UG-381/383),
# 0.625" boss for UG-425 (WR-42), 0.750"/0.5625"/0.375" (UG-385/387)
_ROUND_BIG = dict(A=28.58, pcd=23.81)
_ROUND_SMALL = dict(A=19.05, pcd=14.29, boss=9.53)
ROUND = {"UG-425/U": dict(_ROUND_BIG, boss=15.88), "UG-381/U": dict(_ROUND_BIG, boss=12.70),
         "UG-383/U": dict(_ROUND_BIG, boss=12.70), "UG-383/U-M": dict(_ROUND_BIG, boss=12.70),
         "UG-385/U": _ROUND_SMALL, "UG-387/U": _ROUND_SMALL, "UG-387/U-M": _ROUND_SMALL}


def same_body(wr: str, name: str) -> list[tuple[str, str]]:
    """Other (guide, round flange) with the same body, bolt circle and pins (Mi-Wave M, N): they bolt to each other
    (UG-383/U on WR-22 and UG-383/U-M on WR-19; UG-381/U, UG-425/U have the same 1.125" body)."""
    if name not in ROUND:
        return []
    big = ROUND[name]["A"]
    return [(w, n) for w, g in GUIDES.items() for n, sh, _ in g.flanges
            if sh == "round" and abs(ROUND[n]["A"] - big) < 0.01 and (w, n) != (wr, name)]


def iec_flange(g: Guide, name: str, shape: str, kind: str) -> str:
    """IEC 60154 name: U (plain) / C (choke) + B (square) + R + the guide's R number (UBR 220, CBR 220). The
    round MIL flanges of the small guides have no IEC name in the catalogues: the MIL one is used."""
    if shape == "round":
        return "— (si usa la MIL)"
    return f"{'C' if kind == 'choke' else 'U'}BR {g.iec[1:]}"


def flange_data(wr: str, name: str) -> dict:
    """Dimensions (mm) of flange `name` on guide `wr`: shape, A (side or Ø), E/F (square) or pcd/boss (round),
    hole, thread, dowels."""
    g = GUIDES[wr]
    shape, kind = next((s, k) for n, s, k in g.flanges if n == name)
    base = _fl.FLANGES.get(wr)
    if shape == "square":
        if base is None or base.shape != "square":
            raise KeyError(f"{wr}: no square flange data")
        return dict(shape="square", kind=kind, A=base.A, E=base.E, F=base.F, hole=base.hole, thread=base.imperial)
    r = dict(ROUND[name])
    return dict(shape="round", kind=kind, A=r["A"], pcd=r["pcd"], boss=r.get("boss", 0.0), thread="4-40 UNC-2B",
                dowel_hole=_fl.DOWEL_HOLE_ROUND, dowel_pin="1.549/1.562")


def table_rows(lang: str = "it", current: str | None = None) -> list[dict]:
    it = lang == "it"
    rows = []
    for wr, g in GUIDES.items():
        w = RECT_WG[wr]
        n0, s0, k0 = g.flanges[0]
        others = ", ".join(f"{n} ({_shape_word(s, it)}{'' if k == 'cover' else ', choke'})" for n, s, k in g.flanges[1:])
        rows.append({
            ("In uso" if it else "In use"): "◀" if wr == current else "",
            ("Guida EIA" if it else "EIA guide"): wr,
            ("Guida MIL" if it else "MIL guide"): _mat(g.mil, it),
            ("Guida IEC" if it else "IEC guide"): g.iec,
            ("Guida britannica" if it else "British guide"): g.wg,
            ("Banda (GHz)" if it else "Band (GHz)"): f"{w.f_lo_ghz:g}–{w.f_hi_ghz:g}",
            ("Interno a × b" if it else "Inside a × b"): f"{w.a_mm:.3f} × {w.b_mm:.3f} mm ({w.a_mm / INCH:.3f} × {w.b_mm / INCH:.4f}\")",
            ("Flangia MIL" if it else "MIL flange"): f"{n0} ({_shape_word(s0, it)})",
            ("Variante quadrata / altre" if it else "Square variant / others"): others or "—",
            ("Flangia IEC" if it else "IEC flange"): iec_flange(g, n0, s0, k0).replace("si usa la MIL", "si usa la MIL" if it else "the MIL one is used"),
            ("Flangia britannica" if it else "British flange"): (f"flangia per {g.wg}" if it else f"flange for {g.wg}"),
        })
    return rows


def _shape_word(s: str, it: bool) -> str:
    return {"square": "quadrata" if it else "square", "round": "tonda" if it else "round"}[s]


def _mat(s: str, it: bool) -> str:
    if it:
        return s
    for a, b in (("ottone", "brass"), ("alluminio", "aluminium"), ("rame", "copper"), ("argento", "silver")):
        s = s.replace(a, b)
    return s


# ------------------------------------------------------------------ drawing
def _mi(v: float, n: int = 2) -> str:
    """«19.05 (0.750")»: mm with the inch value."""
    return f"{v:.{n}f} ({v / INCH:.3f}\")"


def drawing(wr: str, name: str, lang: str = "it"):
    """Matplotlib figure, A4 landscape: front view of the flange with the guide opening, section of the guide,
    data table, title block. Every dimension in mm and inch."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Circle, Rectangle
    it = lang == "it"
    g, w, d = GUIDES[wr], RECT_WG[wr], flange_data(wr, name)
    fig = plt.figure(figsize=(11.69, 8.27))
    fig.patch.set_facecolor("white")
    fig.add_artist(Rectangle((0.015, 0.02), 0.97, 0.96, transform=fig.transFigure, fill=False, lw=1.4))
    # ---- front view of the flange
    ax = fig.add_axes([0.03, 0.17, 0.55, 0.74])
    ax.set_aspect("equal")
    ax.axis("off")
    A = d["A"]
    lim = A * 0.95
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)
    k = dict(color="black", lw=1.1)
    thin = dict(color="black", lw=0.6)
    ctr = dict(color="#b03030", lw=0.5, ls=(0, (8, 3, 2, 3)))
    ax.plot([-A * 0.62, A * 0.62], [0, 0], **ctr)
    ax.plot([0, 0], [-A * 0.62, A * 0.62], **ctr)
    fs = 8
    if d["shape"] == "round":
        ax.add_patch(Circle((0, 0), A / 2, fill=False, **k))
        if d.get("boss"):
            ax.add_patch(Circle((0, 0), d["boss"] / 2, fill=False, ls="--", **thin))
        r = d["pcd"] / 2
        ax.add_patch(Circle((0, 0), r, fill=False, **ctr))
        for a in (0, 90, 180, 270):                          # 4-40 screw holes on the axes
            x, y = r * math.cos(math.radians(a)), r * math.sin(math.radians(a))
            ax.add_patch(Circle((x, y), 2.845 / 2, fill=False, **k))
            ax.add_patch(Circle((x, y), 2.26 / 2, fill=False, **thin))
        for a in (45, 135, 225, 315):                        # alignment pins / holes at 45°
            x, y = r * math.cos(math.radians(a)), r * math.sin(math.radians(a))
            ax.add_patch(Circle((x, y), d["dowel_hole"] / 2, fill=False, **k))
        # dimensions
        _dim_d(ax, A, -A / 2 - A * 0.12, f"Ø {_mi(A)}", fs)
        _leader(ax, (r * 0.7071, -r * 0.7071 * 0), (A * 0.55, -A * 0.30),
                f"{'Cerchio fori' if it else 'Bolt circle'} Ø {_mi(d['pcd'])}", fs)
        _leader(ax, (r, 0), (A * 0.55, A * 0.10), f"4× {d['thread']}\n({'a 90°, sugli assi' if it else 'at 90°, on the axes'})", fs)
        _leader(ax, (r * 0.7071, r * 0.7071), (A * 0.42, A * 0.52),
                (f"4× Ø {_mi(d['dowel_hole'])} {'a' if it else 'at'} 45°\n{'spine' if it else 'pins'} Ø1.549/1.562 ({'2 spine + 2 fori' if it else '2 pins + 2 holes'})"), fs)
        if d.get("boss"):
            _leader(ax, (-d["boss"] / 2 * 0.7071, d["boss"] / 2 * 0.7071), (-A * 0.62, A * 0.55),
                    f"{'Rilievo di contatto' if it else 'Contact boss'} Ø {_mi(d['boss'])}", fs)
    else:
        ax.add_patch(Rectangle((-A / 2, -A / 2), A, A, fill=False, **k))
        E, F, hole = d["E"], d["F"], d["hole"]
        for sx in (1, -1):
            for sy in (1, -1):
                ax.add_patch(Circle((sx * F, sy * E), hole / 2, fill=False, **k))
                ax.plot([sx * F - hole, sx * F + hole], [sy * E] * 2, **ctr)
                ax.plot([sx * F] * 2, [sy * E - hole, sy * E + hole], **ctr)
        _dim_h(ax, -A / 2, A / 2, -A / 2 - A * 0.12, _mi(A), fs)
        _dim_v(ax, A / 2 + A * 0.12, -A / 2, A / 2, _mi(A), fs)
        _dim_h(ax, -F, F, A / 2 + A * 0.10, f"2F = {_mi(2 * F)}", fs)
        _dim_v(ax, -A / 2 - A * 0.12, -E, E, f"2E = {_mi(2 * E)}", fs)
        _leader(ax, (F, E), (A * 0.48, A * 0.70), f"4× Ø {_mi(hole)}\n({'per viti' if it else 'for'} {d['thread']})", fs)
    # guide opening
    a, b = w.a_mm, w.b_mm
    ax.add_patch(Rectangle((-a / 2, -b / 2), a, b, fc="#dde7f3", ec="black", lw=1.0))
    # the opening's size right under it, no leader (Ivan 9/12: it was glued to the Ø dimension, its leader across
    # the flange)
    ax.text(0, -b / 2 - A * 0.025, f"{'Apertura' if it else 'Opening'} a × b\n{a:.3f} × {b:.3f} mm", ha="center",
            va="top", fontsize=fs - 1, linespacing=1.15, bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.9))
    ax.set_title(f"{name} — {'vista frontale' if it else 'front view'}", fontsize=11, weight="bold")
    # ---- guide section, enlarged
    ax2 = fig.add_axes([0.61, 0.60, 0.36, 0.31])
    ax2.set_aspect("equal")
    ax2.axis("off")
    ax2.set_xlim(-a * 0.95, a * 0.95)
    ax2.set_ylim(-a * 0.62, a * 0.62)
    ax2.add_patch(Rectangle((-a / 2, -b / 2), a, b, fc="#dde7f3", ec="black", lw=1.2))
    _dim_h(ax2, -a / 2, a / 2, -b / 2 - a * 0.14, f"a = {_mi(a, 3)}", fs)
    _dim_v(ax2, a / 2 + a * 0.10, -b / 2, b / 2, f"b = {_mi(b, 3)}", fs)
    ax2.annotate("", xy=(0, b * 0.42), xytext=(0, -b * 0.42), arrowprops=dict(arrowstyle="->", color="#b03030"))
    ax2.text(a * 0.03, 0, "E", color="#b03030", fontsize=9, va="center")
    ax2.set_title(f"{wr} — {'sezione interna della guida' if it else 'inner section of the guide'}", fontsize=10, weight="bold")
    # ---- data table
    fc = C0 / (2 * a)
    lines = [
        (f"{'Guida' if it else 'Guide'}", f"{wr}  ·  IEC {g.iec}  ·  {g.wg}"),
        ("MIL", _mat(g.mil, it)),
        ("Banda" if it else "Band", f"{w.f_lo_ghz:g}–{w.f_hi_ghz:g} GHz  ·  {'taglio' if it else 'cutoff'} TE10 {fc:.2f} GHz"),
        (f"{'Flangia' if it else 'Flange'}", f"{name} ({_shape_word(d['shape'], it)}, {d['kind']})  ·  IEC "
                                            f"{iec_flange(g, name, d['shape'], d['kind']).replace('si usa la MIL', 'si usa la MIL' if it else 'the MIL one is used')}"),
        ("Viti" if it else "Screws", d["thread"] + (f"  ·  {'fori' if it else 'holes'} Ø {_mi(d['hole'])}" if d["shape"] == "square" else
                                                     f"  ·  {'filettati nella flangia' if it else 'tapped in the flange'}")),
    ]
    sb = same_body(wr, name)
    if sb:
        lines.append(("Compatibili" if it else "Mates with", ", ".join(f"{n} ({w})" for w, n in sb)))
        lines.append(("", "si avvitano tra loro, ma tra guide diverse resta un gradino" if it else
                      "they bolt together, but a step is left between different guides"))
    if d["kind"] == "choke":
        lines.append(("Choke", "stessa foratura della piana; gola choke e O-ring non disegnate" if it else
                      "same hole pattern as the cover; choke and O-ring grooves not drawn"))
    import textwrap
    y = 0.575
    for kx, v in lines:                   # wrapped: nothing runs off the right edge (Ivan 9/12)
        vv = textwrap.wrap(v, 50) or [""]
        fig.text(0.615, y, kx, fontsize=8.5, weight="bold", va="top")
        fig.text(0.69, y, "\n".join(vv), fontsize=8.5, va="top", linespacing=1.3)
        y -= 0.031 + 0.021 * (len(vv) - 1)
    fig.text(0.615, y - 0.005, textwrap.fill("Quote in mm, tra parentesi in pollici. Disegno generato da FeedLab PRO dai dati standard "
                               "(Flann, Mi-Wave, MIL-DTL-3922/67): verificare sul disegno del costruttore prima di lavorare."
                               if it else
                               "Dimensions in mm, inch in brackets. Drawn by FeedLab PRO from the standard data (Flann, Mi-Wave, "
                               "MIL-DTL-3922/67): check against the manufacturer's drawing before machining.", 78),
             fontsize=7, color="#444", va="top")
    # ---- title block
    fig.add_artist(Rectangle((0.60, 0.035), 0.375, 0.10, transform=fig.transFigure, fill=False, lw=1.0))
    fig.text(0.61, 0.105, f"{'Flangia' if it else 'Flange'} {name}  ·  {'guida' if it else 'guide'} {wr}", fontsize=11, weight="bold")
    fig.text(0.61, 0.075, "FeedLab PRO  ·  Ivan De Cesaris IZ0JNY", fontsize=8)
    fig.text(0.61, 0.05, ("Scala: non in scala · quote in mm (pollici)" if it else "Scale: not to scale · dimensions in mm (inch)"),
             fontsize=7.5, color="#444")
    return fig


def _dim_h(ax, x0, x1, y, text, fs):
    ax.annotate("", xy=(x0, y), xytext=(x1, y), arrowprops=dict(arrowstyle="<->", lw=0.7))
    ax.text((x0 + x1) / 2, y, text, ha="center", va="bottom", fontsize=fs, backgroundcolor="white")


def _dim_v(ax, x, y0, y1, text, fs):
    ax.annotate("", xy=(x, y0), xytext=(x, y1), arrowprops=dict(arrowstyle="<->", lw=0.7))
    ax.text(x, (y0 + y1) / 2, text, ha="center", va="center", rotation=90, fontsize=fs, backgroundcolor="white")


def _dim_d(ax, D, y, text, fs):
    _dim_h(ax, -D / 2, D / 2, y, text, fs)
    for x in (-D / 2, D / 2):
        ax.plot([x, x], [y, 0], color="black", lw=0.4)


def _leader(ax, p, t, text, fs, ha="left"):
    ax.annotate(text, xy=p, xytext=t, fontsize=fs, ha=ha, va="center",
                arrowprops=dict(arrowstyle="-", lw=0.6, shrinkA=0, shrinkB=0),
                bbox=dict(fc="white", ec="none", pad=0.5))


def pdf_bytes(wr: str, name: str, lang: str = "it") -> bytes:
    import matplotlib.pyplot as plt
    fig = drawing(wr, name, lang)
    buf = io.BytesIO()
    fig.savefig(buf, format="pdf")
    plt.close(fig)
    return buf.getvalue()


def png_bytes(wr: str, name: str, lang: str = "it", dpi: int = 130) -> bytes:
    import matplotlib.pyplot as plt
    fig = drawing(wr, name, lang)
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=dpi)
    plt.close(fig)
    return buf.getvalue()


# ------------------------------------------------------------------ texts
TEXTS = {
    "it": {
        "title": "Corrispondenza Flange – Guide d'onda",
        "what": (
            "**La guida d'onda e la flangia sono due cose diverse.** La **guida** è il tubo metallico a sezione "
            "rettangolare dove viaggia il segnale: conta solo la sua misura interna *a × b*, che decide la banda (WR-42 = "
            "10.668 × 4.318 mm, 18–26.5 GHz). La **flangia** è il pezzo saldato o lavorato all'estremità della guida che "
            "serve a unirla a un'altra guida o a un componente: forma (quadrata o tonda), foratura, viti e spine di "
            "allineamento. La stessa guida può avere flange diverse (la WR-42 ha la quadrata UG-595/U, la choke "
            "UG-596A/U e la tonda UG-425/U), e la stessa flangia può servire guide diverse (la UG-387/U va dalla WR-12 "
            "alla WR-3, con l'apertura ridotta: «-M», modificata).\n\n"
            "**Nomenclature.** EIA: *WR-xx* (larghezza interna in centesimi di pollice) · MIL: guida *RG-xx/U*, flangia "
            "*UG-xxx/U* (un numero di catalogo, non una misura) · IEC 60153/60154: guida *Rxxx* (frequenza centrale "
            "in centinaia di MHz circa), flangia *UBR* (piana, quadrata), *PBR* (con gola per O-ring), *CBR* (choke) · "
            "britannico (RCSC): guida *WGxx*."),
        "pick_wg": "Guida d'onda", "pick_fl": "Flangia",
        "in_use": "◀ = guida del progetto aperto",
        "pdf": "📄 Scarica il disegno (PDF)",
        "materials_t": "🧱 Materiali e finiture",
        "materials": (
            "| Materiale | Dove si usa | Note |\n|---|---|---|\n"
            "| **Ottone** (CuZn39Pb3, MIL «RG» in ottone) | guide e flange fino a ~40 GHz, flange di quasi tutti i "
            "componenti | si lavora bene, si salda; di solito dorato o argentato |\n"
            "| **Rame** OFHC (C10100/C10200) | guide da 40 GHz in su, componenti a bassa perdita | conduce meglio "
            "dell'ottone; si ossida: va protetto (oro, argento) |\n"
            "| **Alluminio** 6061-T6 | guide leggere (WR-90, WR-42), flange UG-135/U | leggero, economico; "
            "cromatazione (Alodine) o anodizzazione solo all'esterno |\n"
            "| **Argento** (coin silver, MIL «RG» in argento) | guide mm-wave di precisione (WR-15 … WR-3) | perdite "
            "minime |\n\n"
            "**Finiture.** *Oro su nichel su ottone* è la finitura standard per le onde millimetriche (non si ossida, "
            "contatto stabile); *argentatura* per le perdite più basse (si annerisce col tempo); *nichel* come strato di "
            "fondo o protezione; *cromatazione/Alodine* per l'alluminio. L'interno della guida deve restare liscio "
            "(rugosità di pochi decimi di µm alle frequenze alte)."),
        "sources": ("Fonti: Flann «Waveguide and Flange Data» (1/2026), Mi-Wave appendici del catalogo, everythingrf.com, "
                    "rfcafe.com, rfessentials.com, Maury Microwave, Deewave. Non riportati perché non confermati: sigle "
                    "«FUGP» e una UG-599/U quadrata per la WR-22 (la UG-599/U è della WR-28)."),
    },
    "en": {
        "title": "Flanges – Waveguides cross-reference",
        "what": (
            "**The waveguide and the flange are two different things.** The **waveguide** is the metal tube of "
            "rectangular section the signal travels in: only its inside size *a × b* matters, and it sets the band "
            "(WR-42 = 10.668 × 4.318 mm, 18–26.5 GHz). The **flange** is the part brazed or machined at the end of the "
            "guide to join it to another guide or component: shape (square or round), hole pattern, screws and "
            "alignment pins. The same guide can have different flanges (WR-42 has the square UG-595/U, the choke "
            "UG-596A/U and the round UG-425/U), and the same flange can serve several guides (UG-387/U goes from WR-12 "
            "to WR-3 with a reduced opening: «-M», modified).\n\n"
            "**Naming.** EIA: *WR-xx* (inside width in hundredths of an inch) · MIL: guide *RG-xx/U*, flange "
            "*UG-xxx/U* (a catalogue number, not a size) · IEC 60153/60154: guide *Rxxx* (roughly the centre "
            "frequency in hundreds of MHz), flange *UBR* (flat, square), *PBR* (O-ring groove), *CBR* (choke) · "
            "British (RCSC): guide *WGxx*."),
        "pick_wg": "Waveguide", "pick_fl": "Flange",
        "in_use": "◀ = guide of the open project",
        "pdf": "📄 Download the drawing (PDF)",
        "materials_t": "🧱 Materials and finishes",
        "materials": (
            "| Material | Where it is used | Notes |\n|---|---|---|\n"
            "| **Brass** (CuZn39Pb3, MIL «RG» in brass) | guides and flanges up to ~40 GHz, flanges of most "
            "components | machines well, can be brazed; usually gold or silver plated |\n"
            "| **Copper** OFHC (C10100/C10200) | guides from 40 GHz up, low-loss parts | better conductor than brass; "
            "it oxidises: needs plating (gold, silver) |\n"
            "| **Aluminium** 6061-T6 | light guides (WR-90, WR-42), UG-135/U flanges | light, cheap; chromate "
            "conversion (Alodine) or anodising on the outside only |\n"
            "| **Silver** (coin silver, MIL «RG» in silver) | precision mm-wave guides (WR-15 … WR-3) | lowest loss |\n\n"
            "**Finishes.** *Gold over nickel on brass* is the standard finish for millimetre waves (no oxide, stable "
            "contact); *silver plating* for the lowest loss (it tarnishes with time); *nickel* as underplate or "
            "protection; *chromate/Alodine* for aluminium. The inside of the guide must stay smooth (roughness of a few "
            "tenths of a µm at the high bands)."),
        "sources": ("Sources: Flann «Waveguide and Flange Data» (1/2026), Mi-Wave catalogue appendices, everythingrf.com, "
                    "rfcafe.com, rfessentials.com, Maury Microwave, Deewave. Not shown because not confirmed: «FUGP» "
                    "names and a square UG-599/U for WR-22 (UG-599/U belongs to WR-28)."),
    },
}


def split_tables(lang: str = "it", current: str | None = None) -> tuple[list[dict], list[dict]]:
    """The cross-reference in two narrow tables that fit the page: guides and flanges."""
    it = lang == "it"
    g_cols = ["In uso" if it else "In use", "Guida EIA" if it else "EIA guide", "Guida MIL" if it else "MIL guide",
              "Guida IEC" if it else "IEC guide", "Guida britannica" if it else "British guide",
              "Banda (GHz)" if it else "Band (GHz)", "Interno a × b" if it else "Inside a × b"]
    f_cols = ["In uso" if it else "In use", "Guida EIA" if it else "EIA guide", "Flangia MIL" if it else "MIL flange",
              "Variante quadrata / altre" if it else "Square variant / others", "Flangia IEC" if it else "IEC flange",
              "Flangia britannica" if it else "British flange"]
    rows = table_rows(lang, current)
    return [{k: r[k] for k in g_cols} for r in rows], [{k: r[k] for k in f_cols} for r in rows]


def md_table(rows: list[dict]) -> str:
    """A markdown table: every text whole and readable (a data grid cuts long cells)."""
    if not rows:
        return ""
    ks = list(rows[0])
    out = ["| " + " | ".join(ks) + " |", "|" + "---|" * len(ks)]
    for r in rows:
        bold = bool(r.get(ks[0]))                       # the guide in use, in bold
        out.append("| " + " | ".join((f"**{r[k]}**" if bold and r[k] else str(r[k])).replace("|", "/") for k in ks) + " |")
    return "\n".join(out)


@functools.lru_cache(maxsize=32)
def mesh3d(wr: str, name: str, tol: float = 0.03):
    """3D of flange `name` on guide `wr` (Ivan 9/12/2026: «aggiungerei un rendering 3D delle flange selezionate»):
    the flange body with the guide opening, the screw holes, on round flanges the contact boss and the dowel holes
    with 2 pins, on choke flanges the choke groove, and a short stub of the guide behind. Thickness indicative
    (≈ 0.2 × A, not in the standard tables used here). Returns (vertices Nx3, triangles Mx3)."""
    import numpy as np
    import cadquery as cq
    w, d = RECT_WG[wr], flange_data(wr, name)
    A, a, b = d["A"], w.a_mm, w.b_mm
    t = round(max(3.0, 0.2 * A), 1)
    wall = max(0.5, 0.08 * a) if a < 15 else 1.27
    if d["shape"] == "round":
        body = cq.Workplane("XY").circle(A / 2).extrude(-t)
        if d.get("boss"):
            body = body.union(cq.Workplane("XY").circle(d["boss"] / 2).extrude(0.25))
        r = d["pcd"] / 2
        pts = [(r * math.cos(math.radians(q)), r * math.sin(math.radians(q))) for q in (0, 90, 180, 270)]
        body = body.cut(cq.Workplane("XY").workplane(offset=1).pushPoints(pts).circle(2.26 / 2).extrude(-t - 2))
        dw = [(r * math.cos(math.radians(q)), r * math.sin(math.radians(q))) for q in (45, 135, 225, 315)]
        body = body.cut(cq.Workplane("XY").workplane(offset=1).pushPoints(dw).circle(d["dowel_hole"] / 2).extrude(-t - 2))
        pin_r = 1.555 / 2
        body = body.union(cq.Workplane("XY").pushPoints([dw[0], dw[2]]).circle(pin_r).extrude(-t)
                          .union(cq.Workplane("XY").pushPoints([dw[0], dw[2]]).circle(pin_r).extrude(1.5)))
    else:
        body = cq.Workplane("XY").rect(A, A).extrude(-t).edges("|Z").fillet(min(1.5, 0.04 * A))
        pts = [(sx * d["F"], sy * d["E"]) for sx in (1, -1) for sy in (1, -1)]
        body = body.cut(cq.Workplane("XY").workplane(offset=1).pushPoints(pts).circle(d["hole"] / 2).extrude(-t - 2))
    if d["kind"] == "choke":                                   # choke groove ≈ λg/4 ring on the face
        rc = 0.5 * math.hypot(a, b) + 0.12 * a
        body = body.cut(cq.Workplane("XY").workplane(offset=0.5).circle(rc + 0.06 * a).circle(rc)
                        .extrude(-min(0.6 * t, 0.25 * a) - 0.5))
    L = 0.45 * A                                               # short guide stub behind the flange
    stub = cq.Workplane("XY").workplane(offset=-t).rect(a + 2 * wall, b + 2 * wall).extrude(-L)
    body = body.union(stub).cut(cq.Workplane("XY").workplane(offset=2).rect(a, b).extrude(-t - L - 4))
    verts, tris = body.val().tessellate(tol, 0.2)
    return np.array([(v.x, v.y, v.z) for v in verts]), np.array(tris, dtype=int)


def render(st, lang: str, current_wr: str | None = None, key: str = "flg", mesh_fig=None) -> None:
    """The tab, compact (Ivan 9/12/2026: «la prima finestra scrolla troppo»): guide, flange, PDF on one row, the
    drawing under them, the tables and the explanations in sub-tabs."""
    T = TEXTS["it" if lang == "it" else "en"]
    it = lang == "it"
    st.subheader("🔗 " + T["title"])
    c1, c2, _c = st.columns([1, 1, 1], vertical_alignment="bottom")
    wrs = list(GUIDES)
    wr = c1.selectbox(T["pick_wg"], wrs, index=wrs.index(current_wr) if current_wr in wrs else 2,
                      key=f"{key}_wg_{current_wr}",
                      format_func=lambda w: f"{w} · {GUIDES[w].iec} · {GUIDES[w].wg}" + ("  ◀" if w == current_wr else ""))
    names = [n for n, _, _ in GUIDES[wr].flanges]
    fl = c2.selectbox(T["pick_fl"], names, key=f"{key}_fl_{wr}")
    if mesh_fig is not None:                         # drawing and 3D side by side
        mid, c3d = st.columns([1.2, 1], vertical_alignment="center", gap="large")   # drawing a bit smaller (Ivan 10/12)
        try:
            v, f = mesh3d(wr, fl)
            c3d.plotly_chart(mesh_fig(v, f, f"{fl} · {wr} (3D)", 430), width="stretch", config={"scrollZoom": False},
                             key=f"{key}_3d_{wr}_{fl}")
            c3d.caption("Ruota col mouse (360°), ingrandisci coi pulsanti. Spessore indicativo; quote vere nel disegno."
                        if it else "Rotate with the mouse (360°), zoom with the buttons. Indicative thickness; real "
                        "dimensions in the drawing.")
        except Exception as ex:                      # cadquery missing or a solid that fails: the drawing stays
            c3d.caption(f"3D: {ex}")
    else:
        _, mid, _ = st.columns([1, 10, 1])
    mid.image(png_bytes(wr, fl, lang), width="stretch")
    mid.download_button(T["pdf"], pdf_bytes(wr, fl, lang), file_name=f"flangia_{fl.replace('/', '-')}_{wr}.pdf",
                        mime="application/pdf", key=f"{key}_pdf")             # under the drawing (Ivan 10/12)
    sb = same_body(wr, fl)
    if sb:
        mid.caption(("🔁 Stesso corpo, stessi fori e spine: " if it else "🔁 Same body, holes and pins: ")
                    + ", ".join(f"**{n}** ({w})" for w, n in sb)
                    + (". Si avvitano tra loro, ma l'apertura è quella della propria guida: tra due guide diverse "
                       "(es. WR-22 e WR-19) resta un gradino, cioè un disadattamento." if it else
                       ". They bolt together, but each keeps its own guide's opening: between two different guides "
                       "(e.g. WR-22 and WR-19) a step is left, that is a mismatch."))
    gt, ft = split_tables(lang, current_wr)
    t = st.tabs(["📋 " + ("Guide d'onda" if it else "Waveguides"), "🔩 " + ("Flange" if it else "Flanges"),
                 "❓ " + ("Flangia o guida? Nomenclature" if it else "Flange or guide? Naming"), T["materials_t"]])
    with t[0]:
        st.markdown(md_table(gt))
        st.caption(T["in_use"])
    with t[1]:
        st.markdown(md_table(ft))
        st.caption(T["in_use"])
    with t[2]:
        st.markdown(T["what"])
    with t[3]:
        st.markdown(T["materials"])
    st.caption(T["sources"])
