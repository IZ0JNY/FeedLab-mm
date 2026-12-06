# Piastrina λ/4 e feed come un unico sistema, verifica openEMS a 100 celle/λ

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
| Skobelev 10.368 GHz, WR-90 | 24.051 × 7.524 | -22.5 dB | -22.3 / -20.4 dB | 20.987 × 7.808 | **-42.2 dB** | -40.0 / -29.3 dB | 76.50 → 76.49 % | 5 | 68 min |
| VE4MA 10.368 GHz, WR-90 | 19.505 × 9.051 | -15.4 dB | -15.4 / -15.3 dB | 25.758 × 9.962 | **-56.1 dB** | -41.1 / -22.9 dB | 58.63 → 58.58 % | 8 | 125 min |
| Pickett-Potter 24.048 GHz, WR-42 | 11.049 × 3.166 | -23.7 dB | -23.5 / -21.5 dB | 9.761 × 3.198 | **-46.4 dB** | -43.1 / -33.3 dB | 69.99 → 69.97 % | 5 | 66 min |
| Pickett-Potter 47.088 GHz, WR-22 | 5.750 × 1.600 | -26.0 dB | -25.9 / -23.6 dB | 5.415 × 1.747 | **-44.0 dB** | -43.5 / -39.2 dB | 68.56 → 68.54 % | 4 | 100 min |
| Pickett-Potter 76.032 GHz, WR-12 | 3.328 × 1.027 | -27.0 dB | -26.9 / -25.0 dB | 3.101 × 1.089 | **-45.0 dB** | -44.1 / -33.8 dB | 68.10 → 68.10 % | 5 | 298 min |
| Pickett-Potter 122.25 GHz, WR-8 | 2.131 × 0.628 | -28.0 dB | -27.8 / -25.1 dB | 2.004 × 0.676 | **-46.1 dB** | — / -37.4 dB | 70.04 → 70.07 % | 5 | 289 min |
| Pickett-Potter 134.928 GHz, WR-6 | 1.813 × 0.591 | -27.8 dB | -27.8 / -25.8 dB | 1.688 × 0.614 | **-44.2 dB** | -43.3 / -32.1 dB | 70.23 → 70.21 % | 4 | 234 min |
| Skobelev 241.92 GHz, WR-4 | 1.109 × 0.313 | -24.5 dB | -24.5 / -24.0 dB | 0.977 × 0.338 | **-49.4 dB** | -46.3 / -32.9 dB | 76.22 → 76.21 % | 6 | 769 min |
| W2IMU 241.92 GHz, WR-4 | 0.918 × 0.354 | -24.7 dB | -24.3 / -23.3 dB | 0.963 × 0.396 | **-46.0 dB** | -43.1 / -36.0 dB | 76.58 → 76.58 % | 5 | 738 min |

Run 1 di ogni riga è la piastrina della formula (quella di oggi), l'ultima colonna «con il feed» la migliore trovata.
Il lobo e l'efficienza sulla parabola non cambiano (la piastrina cambia solo l'adattamento visto dalla WR).

**Perché non una formula.** Prima di openEMS è stato provato un modello a linea di trasmissione della piastrina
(impedenze d'onda TE10/TE11, tarato sulla piastrina OE2IGL) con il riflesso del feed dal mode matching: prometteva
−80 dB, ma openEMS (30 celle/λ, Skobelev 10 GHz) dava −8.8 dB, peggio della piastrina della formula (−17.9 dB): le
reattanze dei due gradini della piastrina contano troppo. Per questo la piastrina si dimensiona solo con openEMS.

## Mesh delle bande mm: fine solo nell'aria del feed

Da 40 GHz pareti, flangia e contorno della piastrina sono spessi diverse λ: la mesh resta a 100 celle/λ nell'aria che il
campo riempie (tromba, bocca, choke) e si allarga nel metallo pieno (`fine_zone` «inner»). Confronto con la mesh fine su
tutto il feed («feed»), stessa piastrina della formula (`fdtd/verify_fine_zone.py`):

| Feed | S11 a f0 inner / feed | Differenza complessa | Scarto max sulla sweep | η parabola inner / feed | Celle (stima) | Durata |
|---|---|---|---|---|---|---|
| Pickett-Potter 122.25 GHz, WR-8 | -28.03 / -27.97 dB | -66.9 dB | 0.09 dB | 70.04 / 70.13 % | 19 / 79 M | 48 / 237 min |

## Convergenza: energia finale −60 dB invece di −40

La piastrina ottimizzata rifatta a 100 celle/λ con la simulazione che continua fino a −60 dB di energia residua
(`fdtd/verify_converge.py`): il valore regge.

| Feed | S11 a f0 (−40 / −60 dB) | max ±0,5 % | max ±2 % | Differenza complessa |
|---|---|---|---|---|
| Pickett-Potter 47.088 GHz, WR-22 | -44.0 / -43.8 dB | -42.8 / -43.6 dB | -26.1 / -26.3 dB | -64.0 dB |
| Pickett-Potter 76.032 GHz, WR-12 | -45.0 / -45.9 dB | -38.8 / -38.5 dB | -24.9 / -25.0 dB | -63.3 dB |
