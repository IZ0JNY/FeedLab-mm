# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Ivan De Cesaris, IZ0JNY
"""Start-up window (splash) of the PRO edition: a photorealistic gold Axial Corrugated feed at 47 GHz, the name,
the subtitle and the two solvers (T-Solver openEMS, F-Solver Palace) with their logos.

The feed is the program's own geometry (Axial Corrugated, 47.088 GHz, f/D 0.4, round WR-22 flange, as
geometry.build makes it), rendered offline with Blender Cycles: tools/splash_pro/ (make_feed_stl.py,
render_feed.py, make_splash_img.py). The picture is kept as a string (splash_pro_img.IMG, WebP with alpha)
so that the packages need no extra data file. The normal edition keeps its plain «avvio in corso…» window.
"""
from __future__ import annotations

import html as _html

SUBTITLE = "Tool completo di analisi di illuminatori per 10–241 GHz"
STARTING = "avvio in corso…"

_CSS = """
html,body{margin:0;height:100%;overflow:hidden}
body{font-family:"Segoe UI",Arial,sans-serif;color:#e8e2d4;display:flex;align-items:center;justify-content:center;
 background:radial-gradient(ellipse 70% 60% at 50% 36%,#3a2c12 0%,#17130c 46%,#0b0d12 100%)}
.w{text-align:center;display:flex;flex-direction:column;align-items:center}
.feed{height:min(50vh,520px);width:auto;margin-bottom:-7vh;filter:drop-shadow(0 18px 30px rgba(0,0,0,.55))}
.t{font-size:min(6.2vh,54px);font-weight:300;letter-spacing:.04em;color:#f4efe4;margin:0}
.t b{font-weight:700;letter-spacing:.08em;background:linear-gradient(180deg,#fff1b8 0%,#f2c14e 45%,#b8860b 100%);
 -webkit-background-clip:text;background-clip:text;color:transparent}
.s{font-size:min(2.4vh,20px);color:#d6c28f;margin-top:.5vh;letter-spacing:.02em}
.s i{font-style:normal;color:#f2c14e;font-weight:600}
.sv{display:flex;gap:28px;margin-top:3.4vh}
.c{display:flex;flex-direction:column;align-items:center;gap:8px}
.lg{background:#f7f5f0;border-radius:12px;height:min(8.6vh,80px);width:min(27vh,250px);display:flex;align-items:center;
 justify-content:center;box-shadow:0 6px 18px rgba(0,0,0,.45),inset 0 0 0 1px rgba(242,193,78,.55)}
.lg img{max-height:84%;max-width:88%}
.lg img.oe{transform:scale(1.9)}
.n{font-size:min(2.1vh,17px);font-weight:700;letter-spacing:.14em;color:#f2c14e}
.n span{display:block;font-size:.72em;font-weight:400;letter-spacing:.06em;color:#bfb08a;margin-top:2px}
.st{margin-top:3.6vh;font-size:min(1.9vh,15px);opacity:.75}
.bar{width:220px;height:2px;margin:10px auto 0;background:rgba(242,193,78,.18);overflow:hidden;border-radius:2px}
.bar div{width:35%;height:100%;background:linear-gradient(90deg,transparent,#f2c14e,transparent);animation:m 1.6s ease-in-out infinite}
@keyframes m{0%{transform:translateX(-110%)}100%{transform:translateX(330%)}}
"""


def html(name: str, tr=lambda s: s) -> str:
    """The splash page for program `name` («mm-FeedLab PRO»): the edition word in gold, texts through `tr`."""
    from feedlab_core.openems_logo import data_uri as oems_uri
    from feedlab_core.palace_logo import data_uri as pal_uri
    from .splash_pro_img import IMG
    name = name.replace("mm-FeedLab", "FeedLab")      # the splash says only «FeedLab PRO» (Ivan, 2026-12-09)
    base, _, ed = name.rpartition(" ")
    title = f"{_html.escape(base)} <b>{_html.escape(ed)}</b>" if base else _html.escape(name)
    return (f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{_CSS}</style></head><body><div class="w">'
            f'<img class="feed" alt="" src="data:image/webp;base64,{IMG}">'
            f'<div class="t">{title}</div>'
            f'<div class="s">{_html.escape(tr(SUBTITLE))} · <i>IZ0JNY</i></div>'
            f'<div class="sv">'
            f'<div class="c"><div class="lg"><img class="oe" alt="openEMS" src="{oems_uri()}"></div>'
            f'<div class="n">T-SOLVER<span>openEMS · FDTD</span></div></div>'
            f'<div class="c"><div class="lg"><img alt="Palace" src="{pal_uri()}"></div>'
            f'<div class="n">F-SOLVER<span>Palace · FEM</span></div></div>'
            f'</div><div class="st">{_html.escape(tr(STARTING))}<div class="bar"><div></div></div></div>'
            f'</div></body></html>')
