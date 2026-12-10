# Validazione di FeedLab: simulatore rapido, openEMS e misure

*Pagina generata da `tools/build_validation.py`: non modificarla a mano (un test controlla che sia aggiornata).*

Il simulatore rapido di FeedLab (mode matching nella guida + integrazione dell'apertura) risponde in secondi; openEMS (FDTD, full-wave) in minuti o ore. Questa pagina dice quanto si discostano sui feed pubblicati, con la stessa definizione di efficienza: spillover × taper × fase × cross-pol × (1 − |S11|²), centro di fase a f0, blocking escluso (tranne la tabella dei progetti).

## In breve

- Feed lisci a guida circolare (8 confronti, f/D 0.4 e 0.6): scarto medio +2.0 punti, massimo +5.0 punti di efficienza.
- Feed con anelli coassiali (VE4MA, Chaparral): il simulatore rapido usa un modello d'apertura semplice e sottostima l'efficienza (vedi la tabella dei progetti): per questi feed fa fede openEMS.
- Corrugati ad anelli assiali: il simulatore rapido non li copre, si usa openEMS.
- S11: il modello rapido tratta l'apertura come una flangia, quindi la stima è indicativa (ottimistica sotto 1 λ di apertura).

## Simulatore rapido e openEMS

### f/D 0.6, 10.368 GHz (quote in λ: valgono per ogni banda)

openEMS: `fdtd/results/benchmark_fD0.60_16cpl.json` (λ/16).

| Feed | η rapido | η openEMS | Δ (punti) | Bordo rapido / openEMS | S11 a f0 rapido / openEMS | Spillover rapido / openEMS |
|---|---|---|---|---|---|---|
| W2IMU dual-mode (W1GHZ) | 76.4 % | 77.1 % | -0.8 | 10.6 dB / 11.1 dB | -34.6 dB / -28.3 dB | 86.1 % / 88.2 % |
| IZ0JNY Dual-Flare | 77.7 % | 76.2 % | +1.5 | 13.4 dB / 14.1 dB | -25.5 dB / -18.4 dB | 93.4 % / 94.4 % |
| Skobelev optimum dual-mode | 77.3 % | 74.1 % | +3.2 | 11.7 dB / 11.7 dB | -24.9 dB / -23.3 dB | 89.6 % / 87.2 % |
| W2IMU Dual-Mode Feedhorn, OE2IGL | 77.5 % | 78.1 % | -0.6 | 11.4 dB / 12.1 dB | -36.4 dB / -39.5 dB | 88.8 % / 91.2 % |
| Axial Corrugated CT1DMK, OE2IGL | – | 82.0 % | – | – / 10.7 dB | – / -24.2 dB | – / 92.2 % |
| Pickett-Potter | 73.9 % | 70.8 % | +3.1 | 11.2 dB / 12.5 dB | -24.8 dB / -20.0 dB | 86.0 % / 86.8 % |

### f/D 0.4, 10.368 GHz (quote in λ: valgono per ogni banda)

openEMS: `fdtd/results/benchmark_fD0.40_16cpl.json` (λ/16).

| Feed | η rapido | η openEMS | Δ (punti) | Bordo rapido / openEMS | S11 a f0 rapido / openEMS | Spillover rapido / openEMS |
|---|---|---|---|---|---|---|
| Axial Corrugated CT1DMK, OE2IGL | – | 75.7 % | – | – / 8.6 dB | – / -10.9 dB | – / 94.1 % |
| Skobelev optimum dual-mode | 63.1 % | 59.9 % | +3.2 | 21.4 dB / 21.2 dB | -24.6 dB / -22.4 dB | 97.8 % / 97.3 % |
| Pickett-Potter | 68.7 % | 67.7 % | +1.0 | 14.4 dB / 17.8 dB | -20.7 dB / -14.6 dB | 88.0 % / 95.3 % |
| Horn conico | 60.4 % | 55.4 % | +5.0 | 18.9 dB / 22.7 dB | -30.2 dB / -27.0 dB | 94.3 % / 97.1 % |

### Progetti pubblicati f/D 0.4 (parabola primo fuoco 3 m, efficienza totale con blocking)

Dai file `projects/fD0.40/*_3m.feedlab.json`: «openEMS» è il lobo full-wave salvato nel progetto, «rapido» è il simulatore interno sullo stesso feed (campo `results_fast_solver`).

| Feed | f (GHz) | η rapido | η openEMS | Δ (punti) | G rapido / openEMS | Bordo rapido / openEMS | S11 rapido / openEMS |
|---|---|---|---|---|---|---|---|
| Chaparral | 10.368 | 64.1 % | 78.4 % | -14.4 | 48.33 / 49.21 dBi | 9.9 dB / 10.1 dB | -23.4 dB / -21.5 dB |
| Chaparral | 24.048 | 63.7 % | 77.9 % | -14.2 | 55.61 / 56.48 dBi | 9.9 dB / 10.1 dB | -23.4 dB / -21.5 dB |
| Feed 0.4 f/D (corrugato, ottimizzato openEMS) | 10.368 | n/d (scalini assiali) | 83.5 % ¹ | – | – | – | – / -21.0 dB ¹ |
| Feed 0.4 f/D (corrugato, ottimizzato openEMS) | 24.048 | n/d (scalini assiali) | 83.5 % ¹ | – | – | – | – / -21.0 dB ¹ |
| Large W2IMU 30° | 10.368 | 67.8 % | 71.8 % | -4.0 | 48.57 / 48.82 dBi | 12.2 dB / 13.2 dB | -26.6 dB / -24.3 dB |
| Large W2IMU 30° | 24.048 | 67.1 % | 71.1 % | -3.9 | 55.84 / 56.09 dBi | 12.2 dB / 13.2 dB | -26.6 dB / -24.3 dB |
| VE4MA | 10.368 | 66.0 % | 79.1 % | -13.1 | 48.46 / 49.25 dBi | 10.5 dB / 6.4 dB | -27.6 dB / -19.6 dB |
| VE4MA | 24.048 | 65.4 % | 78.4 % | -13.0 | 55.73 / 56.51 dBi | 10.5 dB / 6.4 dB | -27.6 dB / -19.6 dB |

¹ illuminatore (senza blocking), media su f0 ± 2 % e S11 massimo in banda, da `fdtd/RISULTATI_fD040.md`: il simulatore rapido non copre gli scalini assiali del corrugato.

## Misure

Da riempire con le misure sui feed costruiti (scheda 🧪 Misure vs simulazione: S11 dal VNA, diagramma E/H, Sun noise). Si aggiungono in `docs/VALIDATION_MISURE.json` e si rigenera questa pagina con `python tools/build_validation.py`. Campi di ogni misura: `feed`, `f_ghz`, `dish`, `s11`, `w10`, `eta_sun`, `eta_openems`, `who` (testo libero).

| Feed | f (GHz) | Parabola | S11 misurato | Larghezza −10 dB E / H | η da Sun noise | η openEMS | Chi / quando |
|---|---|---|---|---|---|---|---|
| Feed 0.4 f/D (corrugato, ottimizzato openEMS) | 10.368 | 3 m f/D 0.4 |  |  |  | 83.5 % |  |
| Feed 0.4 f/D (corrugato, ottimizzato openEMS) | 24.048 | 3 m f/D 0.4 |  |  |  | 83.5 % |  |
| VE4MA | 10.368 | 3 m f/D 0.4 |  |  |  | 79.1 % |  |
| VE4MA | 24.048 | 3 m f/D 0.4 |  |  |  | 78.4 % |  |
| Chaparral | 10.368 | 3 m f/D 0.4 |  |  |  | 78.4 % |  |
| Chaparral | 24.048 | 3 m f/D 0.4 |  |  |  | 77.9 % |  |
| Large W2IMU 30° | 10.368 | 3 m f/D 0.4 |  |  |  | 71.8 % |  |
| Large W2IMU 30° | 24.048 | 3 m f/D 0.4 |  |  |  | 71.1 % |  |

