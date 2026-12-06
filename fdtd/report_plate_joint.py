"""fdtd/RISULTATI_piastrina_feed.md from fdtd/results/plate_joint_*.json (verify_plate_joint.py runs)."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAMES = {"skobelev": "Skobelev", "pickett_potter": "Pickett-Potter", "ve4ma": "VE4MA", "w2imu": "W2IMU",
         "axial_corrugated": "Corrugato assiale", "large_w2imu": "Large W2IMU", "iz0jny": "Dual-Flare IZ0JNY"}
def _f(v):
    return '—' if v is None else f'{v:.1f}'


rows = []
for d in sorted((json.loads(p.read_text()) for p in HERE.glob("results/plate_joint_*cpl.json")), key=lambda d: (d["f0_ghz"], d["kind"])):
    r0, rb = d["runs"][0], min(d["runs"], key=lambda r: r["s11_f0_db"])
    rows.append(f"| {NAMES.get(d['kind'], d['kind'])} {d['f0_ghz']:g} GHz, {d['wg']} | "
                f"{r0['a']:.3f} × {r0['t']:.3f} | {r0['s11_f0_db']:.1f} dB | {r0['s11_max_02pct_db']:.1f} / "
                f"{r0['s11_max_1pct_db']:.1f} dB | {rb['a']:.3f} × {rb['t']:.3f} | **{rb['s11_f0_db']:.1f} dB** | "
                f"{_f(rb['s11_max_02pct_db'])} / {rb['s11_max_1pct_db']:.1f} dB | {100 * r0['eta']:.2f} → "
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
fz = []
for p in sorted(HERE.glob("results/fine_zone_*cpl.json")):
    d = json.loads(p.read_text())
    a, b = d["runs"]["inner"], d["runs"]["feed"]
    dmax = max(abs(x - y) for x, y in zip(a["s11_db"], b["s11_db"]))
    fz.append(f"| {NAMES.get(d['kind'], d['kind'])} {d['f0_ghz']:g} GHz, {d['wg']} | {a['s11_f0_db']:.2f} / {b['s11_f0_db']:.2f} dB | "
              f"{d['diff_s11_f0_db']:.1f} dB | {dmax:.2f} dB | {100 * a['eta']:.2f} / {100 * b['eta']:.2f} % | "
              f"{a['estimate']['cells'] / 1e6:.0f} / {b['estimate']['cells'] / 1e6:.0f} M | {a['minutes']:.0f} / {b['minutes']:.0f} min |")
if fz:
    txt += f"""
## Mesh delle bande mm: fine solo nell'aria del feed

Da 40 GHz pareti, flangia e contorno della piastrina sono spessi diverse λ: la mesh resta a 100 celle/λ nell'aria che il
campo riempie (tromba, bocca, choke) e si allarga nel metallo pieno (`fine_zone` «inner»). Confronto con la mesh fine su
tutto il feed («feed»), stessa piastrina della formula (`fdtd/verify_fine_zone.py`):

| Feed | S11 a f0 inner / feed | Differenza complessa | Scarto max sulla sweep | η parabola inner / feed | Celle (stima) | Durata |
|---|---|---|---|---|---|---|
{chr(10).join(fz)}
"""
cv = []
for p in sorted(HERE.glob("results/converge_*db.json")):
    d = json.loads(p.read_text())
    cv.append(f"| {NAMES.get(d['kind'], d['kind'])} {d['f0_ghz']:g} GHz, {d['wg']} | {d['ref_s11_f0_db']:.1f} / {d['s11_f0_db']:.1f} dB | "
              f"{d['ref_s11_05pct_db']:.1f} / {d['s11_05pct_db']:.1f} dB | {d['ref_s11_2pct_db']:.1f} / {d['s11_2pct_db']:.1f} dB | "
              f"{d['diff_complex_db']:.1f} dB |")
if cv:
    txt += f"""
## Convergenza: energia finale −60 dB invece di −40

La piastrina ottimizzata rifatta a 100 celle/λ con la simulazione che continua fino a −60 dB di energia residua
(`fdtd/verify_converge.py`): il valore regge.

| Feed | S11 a f0 (−40 / −60 dB) | max ±0,5 % | max ±2 % | Differenza complessa |
|---|---|---|---|---|
{chr(10).join(cv)}
"""
(HERE / "RISULTATI_piastrina_feed.md").write_text(txt)
print(txt)
