"""Screenshots of the FeedLab mm tutorials (manual §27 at 122 GHz, §28 at 241 GHz): docs/manual/img/<lang>/t122_* and t241_*

    python docs/manual/tools/make_mm_tutorial.py [122 241] [--lang it en]

122 GHz: Pickett-Potter on a 65 cm offset (Fuba DAA 650), WR-8, plate with 2 steps in one piece milled from both sides.
241 GHz: W2IMU dual-mode on the SHF Microwave 300 mm f/D 0.6, WR-4, plate with 3 stacked steps, IEEE 1785.2 flange.
Some shots also illustrate the chapters of the manual (mm_* images, copied from the 122 GHz run).
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
import feedlab  # noqa: F401,E402  (FeedLab-core on the path, program = mm-FeedLab)
from feedlab_core import i18n  # noqa: E402
try:  # registers the mm-tolerance texts in the catalogue
    import feedlab.app_mmtol  # noqa: E402,F401
except Exception:  # pragma: no cover
    pass

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from make_screens import IT as _BASE  # noqa: E402

IT = dict(_BASE)
IT.update({
    "wg_round": "Guida d'onda, flangia rotonda",
    "system": "🛰️ Sistema parabola + feed: perdite reali, efficienza e G/T", "finish": "Finitura interna",
    "glen": "Lunghezza guida (mm)", "windows": "Finestre dei gradini, ingrandite",
    "steps3d": "Gradini in 3D: zona centrale della piastrina, ingrandita", "joint_mode": "Piastrina ottimizzata con il feed",
    "mmtol": "📏 Tolleranze in banda millimetrica: feed + piastrina + flangia", "tol_um": "Tolleranza di lavorazione ± (µm)",
    "flange": "Allineamento della flangia", "mmtol_go": "🎲 Analizza feed + piastrina + flangia",
    "cnc_group": "Lavorazione CNC", "recommended": "— consigliato",
    "cnc_boxes": ["🛠️ Profilo del feed per il tornio (DXF)", "🛠️ G-code del feed per il tornio",
                  "🛠️ Piastrina λ/4 per la fresa (DXF)", "🛠️ G-code della piastrina per la fresa",
                  "📋 Scheda utensili e tolleranze (TXT)"],
})

CASES = {
    "122": dict(prefix="t122_", band="122.25 GHz", other_band="134.928 GHz", material="Rame OFHC", wg="WR-8",
                maker="Fuba", model="DAA 650", model_typed="650", feed="Pickett-Potter", steps=2,
                build="pezzo unico fresato dai due lati", tol_um=10, flange="UG-387 con spine standard (gioco tipico 71 µm, Kerr)",
                finish="Tornito fine (Ra 0.4 µm)", sys_guide_mm=30),
    "241": dict(prefix="t241_", band="241.92 GHz", other_band="134.928 GHz", material="Rame argentato", wg="WR-4",
                maker="SHF Microwave", model="300 mm f/D 0.6", model_typed="300", feed="W2IMU dual-mode", steps=3,
                build=None, tol_um=5, flange="IEEE 1785.2 con spine di precisione (≈ 25 µm)",
                finish="Lucidato (Ra 0.2 µm)", sys_guide_mm=20),
}
CASE_TEXT = ("material", "feed", "build", "flange", "finish")
# images of the manual's chapters taken from the 122 GHz run
MANUAL = {"t122_04_band_locked": "mm_band_refused", "t122_07_system": "mm_sim_system", "t122_10_plate": "mm_plate",
          "t122_11_plate_windows": "mm_plate_steps", "t122_12_plate_3d": "mm_plate_3d", "t122_15_mmtol": "mm_lab_mmtol",
          "t122_16_mmtol_result": "mm_lab_mmtol2", "t122_19_outputs_cnc": "mm_output_cnc"}


def labels(lang):
    t = lambda s: i18n.tr(s, lang)  # noqa: E731
    return {k: ([t(x) for x in v] if isinstance(v, list) else t(v)) for k, v in IT.items()}


def run(case, lang, port):
    out = ROOT / "docs" / "manual" / "img" / lang
    out.mkdir(parents=True, exist_ok=True)
    cfg = Path(tempfile.mkdtemp(prefix=f"feedlab_mmtut_{lang}_"))
    outdir = Path(os.environ.get("FEEDLAB_SHOT_OUTPUT", "/opt/FeedLab mm/output"))
    env = {**os.environ, "FEEDLAB_LANG": lang, "FEEDLAB_CONFIG": str(cfg), "FEEDLAB_OUTPUT": str(outdir),
           "FEEDLAB_NO_UPDATE_CHECK": "1",
           "FEEDLAB_NO_AUTHOR_PROMPT": "1"}   # no first-start window (name and callsign) over the captures
    srv = subprocess.Popen([sys.executable, "-m", "streamlit", "run", str(ROOT / "feedlab" / "app.py"),
                            "--server.port", str(port), "--server.headless", "true"], env=env,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    tmp = Path(tempfile.mkdtemp(prefix="feedlab_mmtut_"))
    try:
        for _ in range(90):
            try:
                urllib.request.urlopen(f"http://localhost:{port}/_stcore/health", timeout=2)
                break
            except Exception:
                time.sleep(1)
        lf, cf = cfg / "labels.json", cfg / "case.json"
        lf.write_text(json.dumps(labels(lang), ensure_ascii=False), encoding="utf-8")
        c = dict(CASES[case])
        for k in CASE_TEXT:
            if c.get(k):
                c[k] = i18n.tr(c[k], lang)
        cf.write_text(json.dumps(c, ensure_ascii=False), encoding="utf-8")
        npm_root = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
        subprocess.run(["node", str(HERE / "mm_tutorial.js"), f"http://localhost:{port}", str(tmp), str(lf), str(cf)],
                       check=True, env={**os.environ, "NODE_PATH": npm_root})
    finally:
        srv.terminate()
    from PIL import Image                                 # PNG → JPEG (smaller PDF)
    for png in sorted(tmp.glob("*.png")):
        Image.open(png).convert("RGB").save(out / (png.stem + ".jpg"), quality=84, optimize=True)
        if png.stem in MANUAL:
            shutil.copy(out / (png.stem + ".jpg"), out / (MANUAL[png.stem] + ".jpg"))
    return out


if __name__ == "__main__":
    args = sys.argv[1:]
    langs = args[args.index("--lang") + 1:] if "--lang" in args else list(i18n.LANGS)
    cases = [a for a in (args[:args.index("--lang")] if "--lang" in args else args)] or list(CASES)
    for i, case in enumerate(cases):
        for j, lang in enumerate(langs):
            print(case, lang, run(case, lang, 8720 + 2 * i + j))
