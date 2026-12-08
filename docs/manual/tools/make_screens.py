"""Screenshots of the app for the user manuals: docs/manual/img/<lang>/s*.jpg

    python docs/manual/tools/make_screens.py [it en]

Starts FeedLab (Streamlit) with FEEDLAB_LANG=<lang> and a fresh settings folder, then drives it with Playwright
(screens.js): Dual-Flare at 24.048 GHz on the Channel Master Type 243 (the example of the manual), every tab.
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
import feedlab  # noqa: F401,E402  (FeedLab-core on the path, program = mm-FeedLab)
from feedlab_core import i18n  # noqa: E402

HERE = Path(__file__).resolve().parent

IT = {
    "band": "Banda", "material": "Materiale del feed", "mat_opt": "Ottone argentato", "maker": "Costruttore",
    "model": "Modello", "find": "🔎 Trova il feed migliore", "pick": "Feed da progettare", "use": "➡️ Usa questo feed",
    "matinfo": "ℹ️ Informazioni sui materiali", "sens": "Calcola sensibilità (≈ 7 punti per quota)",
    "tol": "🎲 Analizza tolleranze (≈ 20 simulazioni rapide)", "tolhead": "🎯 Tolleranze di lavorazione e resa",
    "crit": "Quote critiche", "cnc": "🛠️ Lavorazione CNC dell'esterno (facoltativa, l'interno non cambia)",
    "adv": "⚙️ Avanzate: fori, filetti, lamature, viti, piastrina", "pdf": "📄 Genera PDF", "gen": "⚙️ Genera",
    "platepdf": "📄 Disegno PDF piastrina", "plate_scheme": "Piastrina avvitata alla base del feed con viti in lamatura (guida avvitata alla piastrina)",
    "scripts": "🧪 Script per simulatori full-wave (openEMS, CST)", "illum": "☀️ Illuminazione della parabola",
    "opt": "🤖 Ottimizzazione automatica", "advice": "💡 Consigli", "gt": "G/T (prime focus, modello W1GHZ 2014)",
    "new": "② Nuova analisi", "res": "④ Risultati", "sm": "⑤ Space mapping", "m2": "② Diagramma di radiazione",
    "m3": "③ Sole e cielo freddo", "m4": "④ Lobo da CST / HFSS / GRASP", "diag": "🩺 Info diagnostica",
    "cmp": "📊 Confronta progetti", "cmp_up": "File di progetto da confrontare",
    "asm_detail": "🔍 Dettaglio 3D dell'accoppiamento piastrina – feed",
    "asm_below": "Da sotto (lato guida: lamature della piastrina)",
    "prod_check": "🛠️ Fattibilità meccanica: pronto per la produzione?", "mfg_btn": "🛠️ Verifica la fattibilità meccanica",
    "adv_pf": "🟣 Viti piastrina → feed",
    "oems_plate": "Includi piastrina λ/4 + guida WR (assieme completo)",
    "cut_up": "File del lobo (CST .txt, HFSS .csv/.ffd, GRASP .cut)", "credits_btn": "ℹ️ Credits", "opendir": "📂 Apri la cartella", "dlall": "⬇️ Scarica tutto (ZIP)",
    "tabs": ["🧭 Procedura guidata", "📐 Progetto feed", "🎛️ Laboratorio", "📈 Simulazione & S11", "🌐 Lobo 3D",
             "🧊 Modello 3D", "🔩 Montaggio", "🔲 Piastrina WR", "📄 Disegno & STEP",
             "🖥️ Full-wave openEMS", "📦 Output di progetto", "🧪 Misure vs simulazione",
             "🖨️ Anello porta LNB", "ℹ️ Credits"],
}


def labels(lang):
    t = lambda s: i18n.tr(s, lang)  # noqa: E731
    return {k: ([t(x) for x in v] if isinstance(v, list) else t(v)) for k, v in IT.items()}


def sample_grasp(path: Path):
    """A TICRA GRASP .cut (polar cuts φ = 0°, 90°, Ludwig-3 co/cross) of a smooth-wall horn at 24 GHz, as an
    example of «④ Lobo da CST / HFSS / GRASP»: a little narrower than the screenshot's Dual-Flare."""
    import numpy as np
    from feedlab_core import patterns
    ref = patterns.circular_aperture_pattern(1.9, {"TE11": 1.0, "TM11": 0.5}, slant_radius_lambda=5.0, n_theta=181)
    t = np.arange(-180, 181, 1.0)
    out = []
    for phi, f in ((0.0, ref.E), (90.0, ref.H)):
        v = np.interp(np.abs(t), ref.theta_deg, np.abs(f)) * np.exp(1j * np.interp(np.abs(t), ref.theta_deg,
                                                                                    np.unwrap(np.angle(f))))
        out += [f"Field data in cuts, phi = {phi}", f"-180.0 1.0 {t.size} {phi} 3 1 2"]
        out += [f" {c.real: .8E} {c.imag: .8E} {1e-4 * c.real: .8E} {0: .8E}" for c in v]
    path.write_text("\n".join(out) + "\n")


def run(lang, port=8700):
    out = ROOT / "docs" / "manual" / "img" / lang
    out.mkdir(parents=True, exist_ok=True)
    cfg = tempfile.mkdtemp(prefix="feedlab_cfg_")
    outdir = Path(os.environ.get("FEEDLAB_SHOT_OUTPUT", "/opt/FeedLab/output"))   # shown path, as in an install
    env = {**os.environ, "FEEDLAB_LANG": lang, "FEEDLAB_CONFIG": cfg, "FEEDLAB_OUTPUT": str(outdir),
           "FEEDLAB_NO_AUTHOR_PROMPT": "1"}   # no first-start window (name and callsign) over the captures
    srv = subprocess.Popen([sys.executable, "-m", "streamlit", "run", str(ROOT / "feedlab" / "app.py"),
                            "--server.port", str(port), "--server.headless", "true"], env=env,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    tmp = Path(tempfile.mkdtemp(prefix="feedlab_shots_"))
    try:
        for _ in range(90):
            try:
                urllib.request.urlopen(f"http://localhost:{port}/_stcore/health", timeout=2)
                break
            except Exception:
                time.sleep(1)
        lf = Path(cfg) / "labels.json"
        L = labels(lang)
        sample_grasp(Path(cfg) / "horn_24GHz.cut")
        L["cut_file"] = str(Path(cfg) / "horn_24GHz.cut")
        L["cmp_files"] = [str(ROOT / "projects" / "fD0.40" / n) for n in
                          ("large_w2imu_30_fD0.40_24.048GHz_3m.feedlab.json", "feed04_corrugated_fD0.40_24.048GHz_3m.feedlab.json")]
        lf.write_text(json.dumps(L, ensure_ascii=False), encoding="utf-8")
        npm_root = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
        subprocess.run(["node", str(HERE / "screens.js"), f"http://localhost:{port}", str(tmp), str(lf)], check=True,
                       env={**os.environ, "NODE_PATH": npm_root})
    finally:
        srv.terminate()
    from PIL import Image                                 # PNG → JPEG (smaller PDF)
    for png in sorted(tmp.glob("*.png")):
        Image.open(png).convert("RGB").save(out / (png.stem + ".jpg"), quality=84, optimize=True)
    return out


if __name__ == "__main__":
    for i, lang in enumerate(sys.argv[1:] or list(i18n.LANGS)):
        print(lang, run(lang, 8700 + i))
