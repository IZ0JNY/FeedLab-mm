"""Banner of the GitHub page (README) and social preview of the repository: docs/img/readme/banner_en.png

    python docs/manual/tools/make_readme_banner.py

Same look as the cover of the manuals (navy, polar grid, logo, «mm-FeedLab», gold version pill), 1280 × 640 px
as GitHub asks for the social preview (Settings → General → Social preview). In English, with a screenshot of the
app in English (docs/img/readme/R5_model.jpg, taken at 122.25 GHz on the Pickett-Potter of the manual's tutorial).
"""
import base64
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "docs" / "manual"))
from build_manual import GOLD, LOGO_SVG, MIST, NAVY, NAVY2, STEEL, _polar_bg  # noqa: E402
from feedlab import NAME, __version__  # noqa: E402

OUT = ROOT / "docs" / "img" / "readme"
SHOT = OUT / "R5_model.jpg"

JS = r"""
const { chromium } = require('playwright');
(async () => {
  const [html, png] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 640 }, deviceScaleFactor: 1 });
  await p.goto('file://' + html, { waitUntil: 'load' }); await p.waitForTimeout(800);
  await p.screenshot({ path: png }); await b.close();
})();
"""


def html() -> str:
    shot = base64.b64encode(SHOT.read_bytes()).decode()
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><style>
* {{ box-sizing: border-box; }} html, body {{ margin: 0; }}
body {{ width: 1280px; height: 640px; overflow: hidden; position: relative; color: #fff;
  font-family: "Segoe UI", "DejaVu Sans", Arial, sans-serif;
  background: radial-gradient(ellipse at 72% 40%, #1c4a72 0%, {NAVY} 45%, {NAVY2} 100%); }}
.bg {{ position: absolute; left: 520px; top: -60px; width: 900px; height: 800px; }}
.top {{ position: absolute; left: 56px; top: 52px; display: flex; align-items: center; gap: 22px; }}
.logo {{ width: 104px; height: 104px; }}
.brand {{ font-size: 56px; font-weight: 700; letter-spacing: -1.5px; line-height: 1; }}
.brand span {{ color: {GOLD}; }}
.kicker {{ font-size: 17px; color: {MIST}; margin-top: 8px; line-height: 1.35; }}
.rule {{ position: absolute; left: 56px; top: 196px; width: 220px; height: 5px; background: {GOLD}; border-radius: 3px; }}
.band {{ position: absolute; left: 56px; top: 220px; font-size: 44px; font-weight: 700; color: {GOLD}; }}
.bands {{ position: absolute; left: 56px; top: 282px; font-size: 16px; color: {MIST}; letter-spacing: .2px; }}
.lead {{ position: absolute; left: 56px; top: 322px; width: 480px; font-size: 17px; line-height: 1.5; color: {MIST}; }}
.ver {{ position: absolute; left: 56px; top: 470px; display: flex; gap: 12px; align-items: center; }}
.pill {{ border: 1.5px solid {GOLD}; color: {GOLD}; padding: 6px 16px; border-radius: 30px; font-size: 18px; font-weight: 600; }}
.os {{ font-size: 15px; color: {STEEL}; }}
.win {{ position: absolute; left: 624px; top: 74px; width: 610px; border-radius: 10px; overflow: hidden;
  background: #fff; box-shadow: 0 22px 50px rgba(0,0,0,.55); border: 1px solid rgba(255,255,255,.25); }}
.bar {{ height: 26px; background: #e8eef4; display: flex; align-items: center; gap: 7px; padding: 0 12px; }}
.bar i {{ width: 11px; height: 11px; border-radius: 6px; background: #b8c4d0; display: block; }}
.bar b {{ font-size: 12px; color: {NAVY}; font-weight: 600; margin-left: 10px; }}
.win img {{ display: block; width: 100%; }}
.cap {{ position: absolute; left: 624px; top: 498px; width: 610px; text-align: center; font-size: 14px; color: {STEEL}; }}
.foot {{ position: absolute; left: 0; right: 0; bottom: 0; height: 64px; background: rgba(0,0,0,.28);
  border-top: 5px solid {GOLD}; padding: 0 56px; display: flex; justify-content: space-between; align-items: center; }}
.foot .a {{ font-size: 17px; font-weight: 600; }} .foot .b {{ font-size: 15px; color: {STEEL}; }}
</style></head><body>
{_polar_bg()}
<div class="top"><div class="logo">{LOGO_SVG}</div>
<div><div class="brand">mm-Feed<span>Lab</span></div>
<div class="kicker">Feed / illuminator design laboratory<br>for millimetre-wave bands</div></div></div>
<div class="rule"></div>
<div class="band">10 – 241 GHz</div>
<div class="bands">10 · 24 · 47 · 76 · 122 · 134 · 241 GHz</div>
<div class="lead">From the dish to the finished part: feed choice, design, simulation, tolerances,
matching plate, PDF drawings, STEP, DXF and G-code, full-wave check with openEMS.</div>
<div class="ver"><span class="pill">Version {__version__}</span><span class="os">Windows · Linux AppImage · free software GPL v3</span></div>
<div class="win"><div class="bar"><i></i><i></i><i></i><b>{NAME} {__version__}</b></div>
<img src="data:image/jpeg;base64,{shot}"></div>
<div class="cap">Pickett-Potter at 122.25 GHz: 3D model with a quarter cut away</div>
<div class="foot"><div class="a">Software designed by Ivan De Cesaris, IZ0JNY</div>
<div class="b">github.com/IZ0JNY/FeedLab-mm</div></div>
</body></html>"""


BUTTONS = {          # file: (big text, small text, width)
    "btn_windows": ("Download", "Windows · installer / portable", 262),
    "btn_linux": ("Download", "Linux · AppImage", 262),
    "btn_manual": ("Manual", "PDF · English / Italiano", 262),
}


def button_svg(big: str, small: str, w: int) -> str:
    """Download button of the README, same colours as the banner (navy, gold); a plain SVG, no external service."""
    arrow = big == "Download"
    icon = (f'<path d="M30 16 v17 M22 26 l8 8 l8 -8 M20 40 h20" fill="none" stroke="{GOLD}" stroke-width="3.2" '
            f'stroke-linecap="round" stroke-linejoin="round"/>' if arrow else
            f'<path d="M20 15 h14 l6 6 v22 h-20 z M34 15 v6 h6" fill="none" stroke="{GOLD}" stroke-width="2.6" '
            f'stroke-linejoin="round"/><path d="M24 29 h12 M24 34 h12" stroke="{GOLD}" stroke-width="2.2"/>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="56" viewBox="0 0 {w} 56">
<rect x="1" y="1" width="{w - 2}" height="54" rx="10" fill="{NAVY}" stroke="{GOLD}" stroke-width="2"/>
{icon}
<text x="56" y="25" font-family="Segoe UI, DejaVu Sans, Arial, sans-serif" font-size="19" font-weight="700" fill="#ffffff">{big}</text>
<text x="56" y="44" font-family="Segoe UI, DejaVu Sans, Arial, sans-serif" font-size="13" fill="{MIST}">{small}</text>
</svg>
"""


def main():
    for name, (big, small, w) in BUTTONS.items():
        (OUT / f"{name}.svg").write_text(button_svg(big, small, w), encoding="utf-8")
    tmp = Path(tempfile.mkdtemp(prefix="feedlab_banner_"))
    (tmp / "b.html").write_text(html(), encoding="utf-8")
    (tmp / "b.js").write_text(JS, encoding="utf-8")
    npm_root = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
    png = OUT / "banner_en.png"
    subprocess.run(["node", str(tmp / "b.js"), str(tmp / "b.html"), str(png)], check=True,
                   env={**__import__("os").environ, "NODE_PATH": npm_root})
    print(png)


if __name__ == "__main__":
    main()
