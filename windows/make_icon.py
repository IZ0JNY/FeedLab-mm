"""Draw FeedLab mm's icon (the dish with its feed, «FeedLab» and a small «mm» badge) and EMELab's (the same dish looking at the Moon) and write
windows/feedlab.ico and windows/emelab.ico (PNG-compressed ICO).  python windows/make_icon.py [feedlab|emelab]"""
import io
import struct
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import FancyBboxPatch, Polygon  # noqa: E402


# FeedLab mm (Ivan's icon, 5/12/2026): the dish a little smaller, «FeedLab» on top, a small sky-blue «mm» badge
# bottom right. Sizes in points on a 1-inch figure (72 pt = whole icon), so everything scales with the icon.
DISH_MM = (0.12, 0.04, 0.74, 0.74)              # where the dish drawing goes: x, y, width, height
BADGE, BADGE_TEXT = "#5bc0f0", "#12324f"


def draw(size: int, moon: bool = False, mm: bool = False) -> bytes:
    fig = plt.figure(figsize=(1, 1), dpi=size)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
    fig.patch.set_alpha(0)
    ax.add_patch(FancyBboxPatch((0.04, 0.04), 0.92, 0.92, boxstyle="round,pad=0,rounding_size=0.2",
                                fc="#1d1b3a" if moon else "#12324f", ec="none"))
    if moon:                                    # full Moon with two maria, up-right
        from matplotlib.patches import Circle
        ax.add_patch(Circle((0.80, 0.80), 0.12, fc="#f4efd8", ec="none"))
        ax.add_patch(Circle((0.77, 0.83), 0.035, fc="#d8d0b0", ec="none"))
        ax.add_patch(Circle((0.84, 0.76), 0.025, fc="#d8d0b0", ec="none"))
    if mm:
        if size >= 48:                          # below that the word is only a smudge
            ax.text(0.5, 0.83, "FeedLab", ha="center", va="center", color="#e8eef4", fontsize=9,
                    fontweight="bold", family="DejaVu Sans")
        ax.add_patch(FancyBboxPatch((0.602, 0.105), 0.244, 0.11, boxstyle="round,pad=0,rounding_size=0.03",
                                    fc=BADGE, ec="none", zorder=5))
        ax.text(0.724, 0.16, "mm", ha="center", va="center", color=BADGE_TEXT, fontsize=4.6,
                fontweight="bold", family="DejaVu Sans", zorder=6)
        ax = fig.add_axes(DISH_MM)              # the dish, scaled down (line widths stay as they are)
        ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off"); ax.patch.set_alpha(0)
    y = np.linspace(-0.38, 0.38, 80)
    x = 0.16 + 1.25 * y ** 2                    # reflector, concave to the right
    outer = np.c_[x, 0.5 + y]
    inner = np.c_[x + 0.05 + 0.08 * (1 - (y / 0.38) ** 2), 0.5 + y][::-1]
    ax.add_patch(Polygon(np.vstack([outer, inner]), closed=True, fc="#e8eef4", ec="none"))
    lw = max(0.8, size / 90)
    xf = 0.70                                   # focus
    for yy in (0.38, -0.38):
        ax.plot([0.16 + 1.25 * yy ** 2 + 0.03, xf + 0.08], [0.5 + yy * 0.97, 0.5], color="#7f95ab", lw=lw)
    # feed horn: wide aperture toward the dish
    ax.add_patch(Polygon([[xf - 0.04, 0.39], [xf - 0.04, 0.61], [xf + 0.10, 0.545], [xf + 0.10, 0.455]], closed=True,
                         fc="#f2a900", ec="none"))
    ax.add_patch(Polygon([[xf + 0.10, 0.47], [xf + 0.10, 0.53], [xf + 0.17, 0.53], [xf + 0.17, 0.47]], closed=True,
                         fc="#f2a900", ec="none"))
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=size, transparent=True)
    plt.close(fig)
    return buf.getvalue()


def main(which: str = "feedlab"):
    sizes = [16, 24, 32, 48, 64, 128, 256]
    pngs = [draw(s, moon=which == "emelab", mm=which == "feedlab") for s in sizes]
    head = struct.pack("<HHH", 0, 1, len(sizes))
    off = 6 + 16 * len(sizes)
    entries, data = b"", b""
    for s, p in zip(sizes, pngs):
        entries += struct.pack("<BBBBHHII", s % 256, s % 256, 0, 0, 1, 32, len(p), off + len(data))
        data += p
    out = Path(__file__).with_name(f"{which}.ico")
    out.write_bytes(head + entries + data)
    Path(__file__).with_name(f"{which}_256.png").write_bytes(pngs[-1])
    if which == "feedlab":                      # the app's favicon (browser tab)
        (Path(__file__).parents[1] / "feedlab" / "icon.png").write_bytes(draw(64, mm=True))
    print(out, out.stat().st_size)


if __name__ == "__main__":
    import sys
    main(sys.argv[1] if len(sys.argv) > 1 else "feedlab")
