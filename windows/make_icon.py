"""Draw mm-FeedLab's icon (orange tile, the dish with its feed, «mm-FeedLab» and a small «mm» badge) and EMELab's (the same dish looking at the Moon) and write
windows/feedlab.ico and windows/emelab.ico (PNG-compressed ICO).  python windows/make_icon.py [feedlab|feedlab_pro|emelab]"""
import io
import struct
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import FancyBboxPatch, Polygon  # noqa: E402


# mm-FeedLab (Ivan's icon, 5/12/2026, orange since 9/12/2026 so that on the Windows taskbar, where at 16-32 px only
# the colour is seen, it is not mistaken for cm-FeedLab's navy one): orange tile, white dish, navy feed.
# 48 px and up: «mm-FeedLab» on top, the dish a little smaller, a small navy «mm» badge bottom right.
# 32 px: the whole dish and the badge.  16-24 px: only the whole dish.
# Sizes in points on a 1-inch figure (72 pt = whole icon), so everything scales with the icon.
DISH_MM = (0.12, 0.04, 0.74, 0.74)              # where the dish drawing goes (48 px and up): x, y, width, height
ORANGE, NAVY, WHITE = "#f07a12", "#12324f", "#ffffff"
GOLD = "#ffd23f"                                # mm-FeedLab PRO: a gold «PRO» plate in place of the «mm» one


def draw(size: int, moon: bool = False, mm: bool = False, pro: bool = False) -> bytes:
    fig = plt.figure(figsize=(1, 1), dpi=size)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
    fig.patch.set_alpha(0)
    ax.add_patch(FancyBboxPatch((0.04, 0.04), 0.92, 0.92, boxstyle="round,pad=0,rounding_size=0.2",
                                fc="#1d1b3a" if moon else ORANGE if mm else "#12324f", ec="none"))
    if moon:                                    # full Moon with two maria, up-right
        from matplotlib.patches import Circle
        ax.add_patch(Circle((0.80, 0.80), 0.12, fc="#f4efd8", ec="none"))
        ax.add_patch(Circle((0.77, 0.83), 0.035, fc="#d8d0b0", ec="none"))
        ax.add_patch(Circle((0.84, 0.76), 0.025, fc="#d8d0b0", ec="none"))
    if pro and size <= 24:                      # PRO, small: a gold band along the bottom, the one thing still seen
        ax.add_patch(FancyBboxPatch((0.04, 0.04), 0.92, 0.26, boxstyle="round,pad=0,rounding_size=0.12",
                                    fc=GOLD, ec="none", zorder=5))
        ax.add_patch(FancyBboxPatch((0.04, 0.17), 0.92, 0.13, boxstyle="square,pad=0", fc=GOLD, ec="none", zorder=5))
        ax.plot([0.04, 0.96], [0.30, 0.30], color=NAVY, lw=max(0.8, size / 20), zorder=6, solid_capstyle="butt")
    elif pro:                                   # PRO: a big gold «PRO» plate, navy edge
        ax.add_patch(FancyBboxPatch((0.47, 0.07), 0.43, 0.20, boxstyle="round,pad=0,rounding_size=0.05",
                                    fc=GOLD, ec=NAVY, lw=1.2, zorder=5))
        if size >= 48:                          # at 32 px the word is a smudge: the gold plate says it
            ax.text(0.685, 0.17, "PRO", ha="center", va="center", color=NAVY, fontsize=8.5,
                    fontweight="bold", family="DejaVu Sans", zorder=6)
    elif mm and size >= 32:                     # at 16-24 px only the dish: a badge would be a smudge, the orange says it
        ax.add_patch(FancyBboxPatch((0.602, 0.105), 0.244, 0.11, boxstyle="round,pad=0,rounding_size=0.03",
                                    fc=NAVY, ec="none", zorder=5))
    if mm and not pro and size >= 48:
        ax.text(0.724, 0.16, "mm", ha="center", va="center", color=WHITE, fontsize=4.6,
                fontweight="bold", family="DejaVu Sans", zorder=6)
    if mm and size >= 48:
        t1 = ax.text(0.08, 0.84, "mm-", ha="left", va="center", color=WHITE, fontsize=8.2,
                     fontweight="bold", family="DejaVu Sans")
        t2 = ax.text(0.08, 0.84, "FeedLab", ha="left", va="center", color=NAVY, fontsize=8.2,
                     fontweight="bold", family="DejaVu Sans")
        r = fig.canvas.get_renderer()
        w1, w2 = (t.get_window_extent(r).width / size for t in (t1, t2))
        x0 = 0.5 - (w1 + w2) / 2               # the two words centred together
        t1.set_x(x0); t2.set_x(x0 + w1)
        ax = fig.add_axes(DISH_MM)          # the dish, scaled down (line widths stay as they are)
        ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off"); ax.patch.set_alpha(0)
    y = np.linspace(-0.38, 0.38, 80)
    x = 0.16 + 1.25 * y ** 2                    # reflector, concave to the right
    outer = np.c_[x, 0.5 + y]
    inner = np.c_[x + 0.05 + 0.08 * (1 - (y / 0.38) ** 2), 0.5 + y][::-1]
    ax.add_patch(Polygon(np.vstack([outer, inner]), closed=True, fc=WHITE if mm else "#e8eef4", ec="none"))
    lw = max(0.8, size / 90)
    xf = 0.70                                   # focus
    for yy in (0.38, -0.38):
        ax.plot([0.16 + 1.25 * yy ** 2 + 0.03, xf + 0.08], [0.5 + yy * 0.97, 0.5], color=NAVY if mm else "#7f95ab", lw=lw)
    # feed horn: wide aperture toward the dish
    ax.add_patch(Polygon([[xf - 0.04, 0.39], [xf - 0.04, 0.61], [xf + 0.10, 0.545], [xf + 0.10, 0.455]], closed=True,
                         fc=NAVY if mm else "#f2a900", ec="none"))
    ax.add_patch(Polygon([[xf + 0.10, 0.47], [xf + 0.10, 0.53], [xf + 0.17, 0.53], [xf + 0.17, 0.47]], closed=True,
                         fc=NAVY if mm else "#f2a900", ec="none"))
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=size, transparent=True)
    plt.close(fig)
    return buf.getvalue()


def main(which: str = "feedlab"):
    sizes = [16, 24, 32, 48, 64, 128, 256]
    pngs = [draw(s, moon=which == "emelab", mm=which.startswith("feedlab"), pro=which == "feedlab_pro") for s in sizes]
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
