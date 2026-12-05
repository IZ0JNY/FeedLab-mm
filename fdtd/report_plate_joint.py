"""fdtd/RISULTATI_piastrina_feed.md from fdtd/results/plate_joint_*.json (verify_plate_joint.py runs)."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAMES = {"skobelev": "Skobelev", "pickett_potter": "Pickett-Potter", "ve4ma": "VE4MA", "w2imu": "W2IMU",
         "axial_corrugated": "Corrugato assiale", "large_w2imu": "Large W2IMU", "iz0jny": "Dual-Flare IZ0JNY"}
rows = []
for p in sorted(HERE.glob("results/plate_joint_*cpl.json")):
    d = json.loads(p.read_text())
    r0, rb = d["runs"][0], min(d["runs"], key=lambda r: r["s11_f0_db"])
    rows.append(f"| {NAMES.get(d['kind'], d['kind'])} {d['f0_ghz']:g} GHz, {d['wg']} | "
                f"{r0['a']:.3f} × {r0['t']:.3f} | {r0['s11_f0_db']:.1f} dB | {r0['s11_max_02pct_db']:.1f} / "
                f"{r0['s11_max_1pct_db']:.1f} dB | {rb['a']:.3f} × {rb['t']:.3f} | **{rb['s11_f0_db']:.1f} dB** | "
                f"{rb['s11_max_02pct_db']:.1f} / {rb['s11_max_1pct_db']:.1f} dB | {100 * r0['eta']:.2f} → "
                f"{100 * rb['eta']:.2f} % | {len(d['runs'])} | {60 * d['hours']:.0f} min |")
txt = f"""# Piastrina λ/4 e feed come un unico sistema, verifica openEMS a 100 celle/λ

Richiesta (2026-12-05): la piastrina della formula (OE2IGL/HB9PZK) adatta la WR a una guida circolare *perfetta*; dietro
c'è il feed, che riflette per conto suo (S11 −15…−25 dB), e quel riflesso resta tutto. Visti insieme, la piastrina si
può ridimensionare in modo che il suo riflesso cancelli quello del feed a f0.

**Metodo (FeedLab, openEMS → Nuova analisi → «Piastrina ottimizzata con il feed»):** si simula tutto lo stack
guida WR | piastrina | feed (porta TE10) e si correggono apertura a e spessore della piastrina con passi di Newton
sull'S11 complesso a f0 (Jacobiana da due piastrine leggermente diverse, poi aggiornamenti di Broyden: una simulazione
per passo) finché l'S11 totale scende sotto −40 dB. b, raggio degli angoli, forma e fori non cambiano.
Script: `fdtd/verify_plate_joint.py` (lo stesso job dell'app), quarto di modello, f/D 0.6, banda ±3 %.

| Feed | Piastrina formula a × t (mm) | S11 a f0 | max ±0.2 % / ±1 % | Piastrina con il feed a × t (mm) | S11 a f0 | max ±0.2 % / ±1 % | η parabola | Simulazioni | Durata |
|---|---|---|---|---|---|---|---|---|---|
{chr(10).join(rows)}

Run 1 di ogni riga è la piastrina della formula (quella di oggi), l'ultima colonna «con il feed» la migliore trovata.
Il lobo e l'efficienza sulla parabola non cambiano (la piastrina cambia solo l'adattamento visto dalla WR).

**Perché non una formula.** Prima di openEMS è stato provato un modello a linea di trasmissione della piastrina
(impedenze d'onda TE10/TE11, tarato sulla piastrina OE2IGL) con il riflesso del feed dal mode matching: prometteva
−80 dB, ma openEMS (30 celle/λ, Skobelev 10 GHz) dava −8.8 dB, peggio della piastrina della formula (−17.9 dB): le
reattanze dei due gradini della piastrina contano troppo. Per questo la piastrina si dimensiona solo con openEMS.
"""
(HERE / "RISULTATI_piastrina_feed.md").write_text(txt)
print(txt)
