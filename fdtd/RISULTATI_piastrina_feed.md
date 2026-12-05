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
| Pickett-Potter 24.048 GHz, WR-42 | 11.049 × 3.166 | -23.7 dB | -23.5 / -21.5 dB | 9.761 × 3.198 | **-46.4 dB** | -43.1 / -33.3 dB | 69.99 → 69.97 % | 5 | 66 min |
| Skobelev 10.368 GHz, WR-90 | 24.051 × 7.524 | -22.5 dB | -22.3 / -20.4 dB | 20.987 × 7.808 | **-42.2 dB** | -40.0 / -29.3 dB | 76.50 → 76.49 % | 5 | 68 min |
| VE4MA 10.368 GHz, WR-90 | 19.505 × 9.051 | -15.4 dB | -15.4 / -15.3 dB | 25.758 × 9.962 | **-56.1 dB** | -41.1 / -22.9 dB | 58.63 → 58.58 % | 8 | 125 min |

Run 1 di ogni riga è la piastrina della formula (quella di oggi), l'ultima colonna «con il feed» la migliore trovata.
Il lobo e l'efficienza sulla parabola non cambiano (la piastrina cambia solo l'adattamento visto dalla WR).

**Perché non una formula.** Prima di openEMS è stato provato un modello a linea di trasmissione della piastrina
(impedenze d'onda TE10/TE11, tarato sulla piastrina OE2IGL) con il riflesso del feed dal mode matching: prometteva
−80 dB, ma openEMS (30 celle/λ, Skobelev 10 GHz) dava −8.8 dB, peggio della piastrina della formula (−17.9 dB): le
reattanze dei due gradini della piastrina contano troppo. Per questo la piastrina si dimensiona solo con openEMS.
