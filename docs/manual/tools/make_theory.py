"""Figures of the manual's feed-theory chapter: docs/manual/img/<lang>/t0*_*.jpg

    python docs/manual/tools/make_theory.py

Computed with FeedLab's own pattern and efficiency models (patterns.py, efficiency.py), so the curves are the same
the app uses.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
import feedlab  # noqa: F401,E402  (FeedLab-core on the path, program = FeedLab mm)
from feedlab_core import efficiency, patterns  # noqa: E402

NAVY, GOLD, STEEL, RED, GREEN = "#12324f", "#f2a900", "#7f95ab", "#c0392b", "#2e8b57"

TXT = {
    "it": dict(
        geo_t="Angolo di apertura visto dal fuoco", fd="f/D", half="semi-angolo θ₀ (°)",
        space="attenuazione di spazio al bordo (dB)", dish="parabola", focus="fuoco",
        eff_t="Compromesso spillover / illuminazione (feed cos^q, f/D 0.40)", taper="taper al bordo (dB)",
        eff="efficienza (%)", spill="spillover", illum="illuminazione", prod="prodotto",
        pat_t="Guida circolare aperta e feed dual-mode (apertura 1.3 λ)", theta="θ (°)", lvl="livello (dB)",
        open_e="guida aperta, piano E", open_h="guida aperta, piano H", dm_e="dual-mode TE11+TM11, piano E",
        dm_h="dual-mode TE11+TM11, piano H", edge="bordo f/D 0.5"),
    "en": dict(
        geo_t="Opening angle seen from the focus", fd="f/D", half="half-angle θ₀ (°)",
        space="space attenuation at the rim (dB)", dish="dish", focus="focus",
        eff_t="Spillover / illumination trade-off (cos^q feed, f/D 0.40)", taper="edge taper (dB)",
        eff="efficiency (%)", spill="spillover", illum="illumination", prod="product",
        pat_t="Open circular waveguide and dual-mode feed (1.3 λ aperture)", theta="θ (°)", lvl="level (dB)",
        open_e="open waveguide, E plane", open_h="open waveguide, H plane", dm_e="dual-mode TE11+TM11, E plane",
        dm_h="dual-mode TE11+TM11, H plane", edge="rim at f/D 0.5"),
}


def _style(ax):
    ax.grid(True, color="#d5dde6", lw=0.7)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


def geometry(t, out):
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 3.9), gridspec_kw=dict(width_ratios=[1, 1.25]))
    for fD, c in ((0.3, NAVY), (0.45, STEEL), (0.7, GOLD)):
        f = fD                                        # D = 1
        y = np.linspace(-0.5, 0.5, 200)
        a1.plot(y ** 2 / (4 * f), y, color=c, lw=2.2, label=f"f/D {fD}")
        th = 2 * math.atan(1 / (4 * fD))
        for s in (1, -1):
            a1.plot([f, 0.25 ** 2 / (4 * f) * 4], [0, 0.5 * s], color=c, lw=0.9, ls="--")
        a1.plot([f], [0], "o", color=c, ms=5)
        a1.annotate(f"θ₀ {math.degrees(th):.0f}°", (f, 0.03 + 0.05 * (fD > 0.4) + 0.05 * (fD > 0.6)),
                    color=c, fontsize=8.5, ha="center")
    a1.set_aspect("equal"); a1.set_xlim(-0.05, 0.8); a1.set_ylim(-0.6, 0.6); a1.axis("off")
    a1.legend(loc="lower right", fontsize=8, frameon=False)
    a1.set_title(t["dish"] + " D = 1", fontsize=9.5, color=NAVY)
    fd = np.linspace(0.25, 1.2, 200)
    th = np.degrees(2 * np.arctan(1 / (4 * fd)))
    a2.plot(fd, th, color=NAVY, lw=2.2)
    a2.set_xlabel(t["fd"]); a2.set_ylabel(t["half"], color=NAVY); _style(a2)
    b = a2.twinx()
    b.plot(fd, -40 * np.log10(np.cos(np.radians(th / 2))), color=GOLD, lw=2.2)
    b.set_ylabel(t["space"], color="#b07c00"); b.spines["top"].set_visible(False)
    a2.set_title(t["geo_t"], fontsize=10, color=NAVY)
    fig.tight_layout(); fig.savefig(out, dpi=170); plt.close(fig)


def eff(t, out):
    rows = []
    for q in np.linspace(0.6, 14, 70):
        e = efficiency.dish_efficiency(patterns.cosq_pattern(q), 0.40)
        rows.append((e.edge_taper_db, e.spillover, e.illumination, e.spillover * e.illumination))
    r = np.array(rows); r = r[np.argsort(r[:, 0])]; m = (r[:, 0] > 3) & (r[:, 0] < 26)
    fig, ax = plt.subplots(figsize=(10, 3.6))
    ax.plot(r[m, 0], 100 * r[m, 1], color=STEEL, lw=2, label=t["spill"])
    ax.plot(r[m, 0], 100 * r[m, 2], color=NAVY, lw=2, label=t["illum"])
    ax.plot(r[m, 0], 100 * r[m, 3], color=GOLD, lw=3, label=t["prod"])
    k = np.argmax(np.where(m, r[:, 3], 0))
    ax.plot(r[k, 0], 100 * r[k, 3], "o", color=RED)
    ax.annotate(f"{100 * r[k, 3]:.1f} % @ {r[k, 0]:.1f} dB", (r[k, 0], 100 * r[k, 3]), (r[k, 0] + 1.5, 100 * r[k, 3] - 9),
                color=RED, fontsize=9, arrowprops=dict(arrowstyle="-", color=RED))
    ax.axvspan(10, 12, color=GOLD, alpha=0.12); ax.axvspan(12, 16, color=STEEL, alpha=0.10)
    ax.set_xlabel(t["taper"]); ax.set_ylabel(t["eff"]); ax.set_ylim(40, 101); _style(ax)
    ax.legend(loc="lower right", fontsize=9, frameon=False); ax.set_title(t["eff_t"], fontsize=10, color=NAVY)
    fig.tight_layout(); fig.savefig(out, dpi=170); plt.close(fig)


def pats(t, out):
    o = patterns.circular_aperture_pattern(1.3, {"TE11": 1.0})
    d = patterns.circular_aperture_pattern(1.3, {"TE11": 1.0, "TM11": 0.2})
    fig, ax = plt.subplots(figsize=(10, 3.6))
    for p, ce, ch, le, lh in ((o, STEEL, STEEL, t["open_e"], t["open_h"]), (d, NAVY, GOLD, t["dm_e"], t["dm_h"])):
        e, h = p.db()
        ax.plot(p.theta_deg, e, color=ce if p is d else STEEL, lw=2.2 if p is d else 1.6, label=le)
        ax.plot(p.theta_deg, h, color=ch, lw=2.2 if p is d else 1.6, ls="--", label=lh)
    ax.axvline(math.degrees(2 * math.atan(1 / 2)), color=RED, lw=1, ls=":")
    ax.text(math.degrees(2 * math.atan(1 / 2)) + 1, -3, t["edge"], color=RED, fontsize=8.5)
    ax.set_xlim(0, 120); ax.set_ylim(-40, 1); ax.set_xlabel(t["theta"]); ax.set_ylabel(t["lvl"]); _style(ax)
    ax.legend(loc="lower left", fontsize=8.5, frameon=False, ncol=2); ax.set_title(t["pat_t"], fontsize=10, color=NAVY)
    fig.tight_layout(); fig.savefig(out, dpi=170); plt.close(fig)


def main(langs=("it", "en")):
    from PIL import Image
    for lang in langs:
        out = ROOT / "docs" / "manual" / "img" / lang
        for name, fn in (("t01_geometry", geometry), ("t02_efficiency", eff), ("t03_patterns", pats)):
            png = out / f"{name}.png"
            fn(TXT[lang], png)
            Image.open(png).convert("RGB").save(out / f"{name}.jpg", quality=88, optimize=True)
            png.unlink()
            print(out / f"{name}.jpg")


if __name__ == "__main__":
    main(tuple(sys.argv[1:]) or ("it", "en"))
