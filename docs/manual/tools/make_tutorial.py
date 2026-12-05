"""Screenshots of the step-by-step tutorial of the manuals: docs/manual/img/<lang>/tut_t*.jpg

    python docs/manual/tools/make_tutorial.py design it [--launch]   # up to the openEMS launch (--launch: start it)
    python docs/manual/tools/make_tutorial.py results it en           # after the simulation: results and CNC files

W2IMU dual-mode at 24.048 GHz on the Channel Master Type 243 (D 2400 mm), CNC option 1 (solid body down to the
plate), plate screwed to the base with M2 socket screws in counterbores, openEMS at 100 cells/λ. All languages
share the openEMS work folder FEEDLAB_TUT_WORK (default /opt/FeedLab/openEMS), so one simulation serves both.
"""
import json
import os
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
import feedlab  # noqa: F401,E402  (FeedLab-core on the path, program = FeedLab mm)
from feedlab_core import i18n  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from make_screens import IT as _BASE  # noqa: E402

IT = dict(_BASE)
IT.update({
    "w2imu": "W2IMU dual-mode", "mat_opt": "Alluminio 6082", "dims": "Quote (modificabili)", "metric": "Metriche (M)",
    "adv_gp": "🔩 Viti guida → piastrina", "adv_pl": "⬛ Piastrina: misure",
    "ps_check": "4 viti piastrina → feed (nei 4 punti liberi)", "ps_sel": "Viti piastrina → feed",
    "head_allen": "A brugola con lamatura (ISO 4762)", "advice_hdr": "Viti consigliate (lunghezze commerciali):",
    "plate3d": "Piastrina (3D, si aggiorna a ogni modifica)", "sym": "Simmetria", "bw": "Banda ± %", "sym_q": "mezzo modello (parete PEC x = 0)",
    "go": "▶️ Avvia in background", "runs": "③ Simulazioni", "sel_all": "✅ Seleziona tutto (pacchetto completo)",
    "cost": "💶 Quanto costa farlo? STIMA del prezzo e preventivo", "pack": "📦 Prepara il pacchetto (STEP + PDF)",
})


def labels(lang):
    t = lambda s: i18n.tr(s, lang)  # noqa: E731
    L = {k: ([t(x) for x in v] if isinstance(v, list) else t(v)) for k, v in IT.items()}
    L["advice_hdr"] = L["advice_hdr"].rstrip("):")       # the app adds the flange thickness after "lengths"
    return L


def run(phase, lang, port, launch=False):
    out = ROOT / "docs" / "manual" / "img" / lang
    out.mkdir(parents=True, exist_ok=True)
    cfg = Path(os.environ.get("FEEDLAB_TUT_CFG", tempfile.gettempdir())) / f"feedlab_tut_cfg_{lang}"
    cfg.mkdir(parents=True, exist_ok=True)
    work = Path(os.environ.get("FEEDLAB_TUT_WORK", "/opt/FeedLab/openEMS"))
    work.mkdir(parents=True, exist_ok=True)
    s = json.loads((cfg / "settings.json").read_text()) if (cfg / "settings.json").exists() else {}
    s.update(language=lang, work_dir=str(work))
    if os.environ.get("FEEDLAB_TUT_OPENEMS"):
        s.update(openems_root=os.environ["FEEDLAB_TUT_OPENEMS"], python=os.environ.get("FEEDLAB_TUT_PYTHON", ""))
    (cfg / "settings.json").write_text(json.dumps(s, indent=1))
    outdir = Path(os.environ.get("FEEDLAB_SHOT_OUTPUT", "/opt/FeedLab/output"))
    env = {**os.environ, "FEEDLAB_LANG": lang, "FEEDLAB_CONFIG": str(cfg), "FEEDLAB_OUTPUT": str(outdir),
           "FEEDLAB_NO_UPDATE_CHECK": "1"}
    srv = subprocess.Popen([sys.executable, "-m", "streamlit", "run", str(ROOT / "feedlab" / "app.py"),
                            "--server.port", str(port), "--server.headless", "true"], env=env,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    tmp = Path(tempfile.mkdtemp(prefix="feedlab_tut_"))
    try:
        for _ in range(90):
            try:
                urllib.request.urlopen(f"http://localhost:{port}/_stcore/health", timeout=2)
                break
            except Exception:
                time.sleep(1)
        L = labels(lang)
        L["launch"] = bool(launch)
        lf = cfg / "labels.json"
        lf.write_text(json.dumps(L, ensure_ascii=False), encoding="utf-8")
        npm_root = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
        subprocess.run(["node", str(HERE / "tutorial.js"), f"http://localhost:{port}", str(tmp), str(lf), phase],
                       check=True, env={**os.environ, "NODE_PATH": npm_root})
    finally:
        srv.terminate()
    from PIL import Image                                 # PNG → JPEG (smaller PDF)
    for png in sorted(tmp.glob("*.png")):
        Image.open(png).convert("RGB").save(out / ("tut_" + png.stem + ".jpg"), quality=84, optimize=True)
    return out


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    phase, langs = args[0], args[1:] or list(i18n.LANGS)
    for i, lang in enumerate(langs):
        print(lang, run(phase, lang, 8710 + i, "--launch" in sys.argv))
