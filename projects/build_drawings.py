"""Rebuild the public project library: every .feedlab.json under projects/ gets its drawing (PDF) and 3D model
(STEP) next to it, made with the same FeedLab code the app uses (Disegno & STEP).

    python projects/build_drawings.py            # from the repository root
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import feedlab  # noqa: F401,E402  (FeedLab-core on the path, program = mm-FeedLab)
from feedlab_core import geometry  # noqa: E402
from feedlab_core import cad, drawing

for p in sorted((ROOT / "projects").rglob("*.feedlab.json")):
    inp = json.loads(p.read_text(encoding="utf-8"))["inputs"]
    kind, f = inp["feed_kind"], float(inp["f_ghz"])
    geo = geometry.build(kind, f, fD=inp.get("fd_design_used") or inp["fd_design"], wall=inp.get("wall"),
                         **(inp.get("overrides") or {}))
    base = p.with_name(p.name.replace(".feedlab.json", ""))
    drawing.drawing_pdf(geo, Path(str(base) + ".pdf"), material=inp.get("material") or "Al 6082")
    cad.export_step(geo, Path(str(base) + ".step"))
    print(base.name, "ok")
