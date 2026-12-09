# mm-FeedLab — Manuale d'uso

**Laboratorio di progettazione di feed / illuminatori per bande millimetriche, 24–241 GHz (più i 10 GHz)**
Versione {VERSION} · Software progettato da Ivan De Cesaris, IZ0JNY

## 1. Benvenuto in mm-FeedLab

mm-FeedLab progetta i **feed delle parabole** (l'illuminatore che sta nel fuoco del riflettore) per le bande radioamatoriali **millimetriche**, da **24 a 241 GHz**, e produce tutto quello che serve all'officina per costruirli. È pensato per chi lavora in EME, in tropo e in satellite: dalla scelta del feed per la *tua* parabola fino al disegno quotato, al file STEP, ai programmi per il tornio e la fresa e alla verifica con un simulatore full-wave. I **10.368 GHz** restano selezionabili in fondo all'elenco delle bande, con tutte le funzioni, anche se non sono una banda millimetrica.

mm-FeedLab nasce da **FeedLab 1.1.0** e ne usa lo stesso motore di calcolo (**FeedLab-core**), condiviso con FeedLab e con **cm-FeedLab** (le bande centimetriche). Rispetto a FeedLab aggiunge quello che serve sopra i 24 GHz: la banda dei 241 GHz con le guide WR-4 e WR-3, la piastrina ottimizzata insieme al feed, il trasformatore a gradini, le tolleranze in micrometri, il disallineamento delle flange, le perdite reali con rugosità e placcatura e i file per le macchine CNC.

Il programma nasce da un'idea semplice: la simulazione numerica dei feed non deve essere un privilegio di chi ha licenze costose. mm-FeedLab mette insieme le regole di progetto pubblicate (W1GHZ, OE2IGL, Skobelev, IZ0JNY…), un risolutore rapido a mode matching che risponde in pochi secondi e, quando serve, openEMS, un simulatore FDTD gratuito, che mm-FeedLab installa e pilota da solo.

### 1.1 Cosa fa mm-FeedLab

- **Sceglie il feed** più adatto alla tua parabola (catalogo commerciale di 36 modelli, oppure parabola misurata da te), al tuo obiettivo (guadagno in TX, G/T in RX, EME) e ai tuoi mezzi (tornio/CNC o solo lamiera).
- **Progetta il feed per l'illuminazione che scegli** (taper al bordo in dB) e calcola tutte le quote interne dalle regole pubblicate; ogni quota resta modificabile.
- **Simula il feed in pochi secondi** con il mode matching: S11 sulla banda, modi all'apertura, lobo nei piani E e H con l'angolo a −10 dB, centro di fase, efficienza sulla parabola, guadagno, temperatura di sistema e G/T.
- Calcola il **sistema parabola + feed con le perdite reali**: rugosità e placcatura dell'interno, guida verso il preamplificatore, blocco del feed o del subriflettore, superficie della parabola, disadattamento, fino al **G/T** (prime focus, offset e Cassegrain).
- Ti fa **provare varianti** e vedere subito se il rapporto segnale/rumore migliora o peggiora (**Laboratorio**), con sensibilità, **ottimizzazione automatica**, **analisi delle tolleranze di lavorazione** (Monte Carlo) e ottimizzazione robusta; a **122, 134 e 241 GHz** anche il **Monte Carlo in micrometri di feed + piastrina + flangia** e il return loss del **disallineamento della flangia**.
- Progetta la **piastrina** dalla guida circolare del feed alla guida rettangolare WR, **ottimizzata insieme al feed** come un unico sistema (S11 totale), con **1, 2 o 3 gradini**, e decide **come si fissano feed e piastrina** alla guida esterna: fori, filetti, lamature, viti, pin di allineamento.
- Produce il **disegno PDF quotato** (con le tolleranze), lo **STEP** per CAD/CAM e l'**STL** per la stampa 3D, del feed e della piastrina, e i **file per l'officina CNC**: **DXF** per tornio e fresa, **G-code** di riferimento e la **scheda utensili e tolleranze** della banda.
- Esporta **script pronti per openEMS e una macro per CST Studio Suite**, per chi vuole simulare altrove.
- Installa e pilota **openEMS** per una **verifica full-wave** (singola simulazione, convergenza della mesh, sweep di un parametro, piastrina ottimizzata con il feed, space mapping), sempre a **100 celle/λ**.
- Genera i **documenti di progetto** (report completo, simulazioni, parabola, piastrina, montaggio, tabella di tutti i dati) e un **file di progetto** `.feedlab.json` da scambiare e riaprire.
- **Confronta le tue misure** (S11, diagramma di radiazione, Sun noise e cielo freddo) con la simulazione e dice se l'accordo è buono, discreto o scarso, con le cause probabili.

### 1.2 Cosa mm-FeedLab non fa

- **Non sostituisce le misure**: i risultati sono *stime di progetto*. Sulle parabole reali l'efficienza è di solito 12–15 punti sotto il valore calcolato (W1GHZ, WD5AGO), e alle onde millimetriche la precisione della superficie e il puntamento contano ancora di più.
- **Non copre le bande centimetriche** sotto i 10 GHz (per esempio i septum per 1296 MHz): per quelle c'è **cm-FeedLab**.
- Il risolutore rapido non vede tutto: transizioni dalla WR, viti, raccordi e difetti di lavorazione restano fuori. Per un progetto nuovo o molto modificato la conferma è openEMS.
- Il **G-code** è un programma **di riferimento**: va sempre verificato nel simulatore della tua macchina prima di lavorare il pezzo (§17.6).

> **Regola pratica.** Usa il risolutore rapido per *scegliere e mettere a punto*, openEMS per *confermare* un progetto nuovo o molto modificato e per *ottimizzare la piastrina insieme al feed*, e una misura di return loss o di rumore solare per *verificare* il pezzo reale. mm-FeedLab ti accompagna in tutti e tre i passi.

### 1.3 Il flusso di lavoro in dieci passi

| # | Dove | Cosa fai |
|---|---|---|
| 1 | Barra laterale | scegli banda, materiale, guida WR e forma della base; da qui in poi la banda resta fissa per tutto il progetto (§6.5) |
| 2 | 🧭 Procedura guidata | scegli la parabola, l'obiettivo e l'illuminazione; mm-FeedLab ordina i feed adatti |
| 3 | 📐 Progetto feed | controlli e ritocchi le quote; spessori di parete e base; profilo esterno CNC |
| 4 | 🎛️ Laboratorio | provi varianti, ottimizzi, analizzi le tolleranze (a 122/134/241 GHz anche feed + piastrina + flangia in µm) |
| 5 | 📈 Simulazione & S11 · 🌐 Lobo 3D · 🧊 Modello 3D | guardi S11, lobi, efficienza, il sistema parabola + feed con le perdite reali, il G/T e il pezzo in 3D |
| 6 | 🔩 Montaggio | decidi come si fissa tutto alla guida esterna |
| 7 | 🔲 Piastrina WR | progetti la piastrina (1, 2 o 3 gradini), la ottimizzi insieme al feed e ne scarichi disegno e STEP |
| 8 | 📄 Disegno & STEP | scarichi PDF, STEP, STL e gli script per i simulatori |
| 9 | 🖥️ Full-wave openEMS | facoltativo, ma consigliato: confermi il progetto e ottimizzi la piastrina insieme al feed, a 100 celle/λ (§16.0, §16.3) |
| 10 | 📦 Output di progetto · 🧪 Misure vs simulazione | verifichi la fattibilità, generi documenti e file CNC (DXF, G-code, scheda utensili), salvi il progetto e, a pezzo costruito, confronti le misure |

### 1.4 Novità di mm-FeedLab {VERSION}

mm-FeedLab {VERSION} aggiunge:

| Novità | Dove | Paragrafo |
|---|---|---|
| **Zoom nelle viste 3D**: pulsanti **🔍+ / 🔍−** nella barra di ogni grafico 3D, la rotella continua a scorrere la pagina; la piastrina in Montaggio non resta più vuota | 🧊 Modello 3D, 🌐 Lobo 3D, 🔩 Montaggio, 🔲 Piastrina WR | §13.3 |
| **Icona del collegamento sul desktop**: mostra l'icona nuova anche dopo un aggiornamento | installazione | §4 |
| **Crediti**: Bill KB2SA; nome di Rainer DF5MO abbreviato | ℹ️ Credits | §19 |

#### Novità della 0.9

| Novità | Dove | Paragrafo |
|---|---|---|
| **Nuova finestra di avvio e nuova icona**: all'avvio un feed corrugato a 47 GHz in rame; icona color rame, distinta da quella di cm-FeedLab | avvio del programma | §4.1 |
| **3D più comodi**: tutte le viste 3D ruotano liberamente in ogni direzione (anche oltre i poli); la rotella del mouse scorre sempre la pagina e non ingrandisce più; zoom e spostamento coi pulsanti della barra del grafico | 🧊 Modello 3D, 🌐 Lobo 3D, 🔩 Montaggio, 🔲 Piastrina WR | §12 |
| **Parabola custom in cm**: diametro, assi, profondità e focale si inseriscono in centimetri (passo 0.1 cm = 1 mm); il programma continua a lavorare in mm | 🧭 Procedura guidata | §7.2 |
| **Parabola del progetto aperto**: dopo aver aperto un esempio o un progetto la procedura guidata mostra la parabola in uso «dal progetto aperto», come la barra laterale | 🧭 Procedura guidata | §7.3 |
| **openEMS al lavoro**: mentre una simulazione gira o aspetta in coda il menu Banda è bloccato; barra con **⏹️ Ferma** (con conferma) in ② e ③; i binding Python di openEMS si rimettono a posto da soli dopo un aggiornamento | 🖥️ Full-wave openEMS | §16.4 |
| **Campi numerici**: un numero scritto a metà non viene più applicato | tutti i campi numerici | §5.4 |
| **Crediti**: Zdenek OK1DFC per le meccaniche dei feed | ℹ️ Credits | §19 |

#### Novità della 0.7

| Novità | Dove | Paragrafo |
|---|---|---|
| **🖨️ Anello porta LNB**: anello apribile stampato in 3D (due metà con viti) che si chiude attorno al collo del feed, così il feed si fissa nel porta LNB della parabola come un normale LNB; imposti diametro esterno e altezza e scarichi STEP e STL; spiega anche quale materiale usare (PETG consigliato). Solo feed tondi a 10 e 24 GHz | 🖨️ Anello porta LNB | §13.7 |

#### Novità della 0.6

| Novità | Dove | Paragrafo |
|---|---|---|
| **Export completo per CST e FEKO**: macro CST con guida WR e flangia, piastrina λ/4, feed e porta TE10 sul fondo; nello ZIP l'assieme in un file STEP, un file STL per ogni pezzo (per FEKO) e le coordinate della porta; la parabola si aggiunge solo se la scegli | 📄 Disegno & STEP | §15.2 |
| **Coda di simulazioni openEMS**: metti in coda più varianti con **➕ Aggiungi alla coda**, le avvii subito o a un'ora scelta (per esempio di notte), girano una dopo l'altra e alla fine **📊 Confronta i risultati** le mette a confronto | 🖥️ Full-wave openEMS | §16.3, §16.4 |
| **Nome e nominativo** chiesti al primo avvio e stampati alla voce **Progettato da** di disegni, report, DXF e file di progetto | barra laterale | §4.7 |
| **📘 Apri esempio**: un feed di esempio per ogni banda, scaricato dal repository GitHub | barra laterale | §4.8 |
| **Campi numerici senza Invio**: il numero scritto vale da solo dopo un attimo; fuori dai limiti il campo usa il limite più vicino e una riga rossa dice minimo e massimo | tutte le schede | §5.4 |
| **Tutorial: ordinare su JLCCNC** il feed a 24 GHz e la sua piastrina, con un ordine economico (alluminio 6061, tolleranze standard, filetti, finitura di macchina) | — | §29 |
| **Tutorial a 24 GHz** con le catture dei risultati openEMS rifatte con mm-FeedLab | — | §26 |
| **Crediti**: Rainer DF5MO, per il collaudo dell'export CST/FEKO e della piastrina | ℹ️ Credits | §19 |

#### Novità della 0.5

| Novità | Dove | Paragrafo |
|---|---|---|
| **Piastrina corretta dall'S11 misurato**: dalla misura Touchstone (.s1p con fase) del feed con la piastrina montata, la nuova apertura e il nuovo spessore che annullano l'S11 a f0 | 🔲 Piastrina WR | §14.2 |
| **📖 Glossario** con le figure nella scheda Simulazione & S11 e richiamo di teoria nel manuale | 📈 Simulazione & S11 | §2.10 |
| **💙 Sostieni mm-FeedLab** con i pulsanti PayPal.me | ℹ️ Credits | §19.1 |
| **Avviso delle nuove versioni** anche di cm-FeedLab | barra laterale | §4.5 |

#### Novità della 0.4, la prima versione

La 0.4 contiene tutte le funzioni di FeedLab 1.1.0 e in più:

| Novità | Dove | Paragrafo |
|---|---|---|
| **Bande millimetriche da 24 a 241 GHz** (24.048, 47.088, 76.032, 122.25, 134.928, 241.92 GHz) con la designazione **IEEE Std 521-2019**; i **10.368 GHz** in cima all'elenco come «10.368 GHz (3 cm)» | barra laterale · ℹ️ Credits | §1.6, §6.1 |
| **241 GHz** con le guide **WR-4** e **WR-3** su flangia rotonda **UG-387/U mod.**; per ora solo i feed **W2IMU** (tre varianti) e **Skobelev** | barra laterale · 🧭 Procedura guidata | §6.1, §7.7 |
| **Banda bloccata dopo la scelta del feed**: un cambio di banda viene rifiutato con un avviso e il pulsante **🧭 Riparti dalla procedura guidata** | barra laterale | §6.5 |
| **Piastrina ottimizzata insieme al feed**: openEMS simula guida WR + piastrina + feed come un unico sistema e corregge la piastrina finché l'**S11 totale** scende sotto −40 dB | 🔲 Piastrina WR · 🖥️ Full-wave openEMS | §14.2, §16.3 |
| **Trasformatore a 1, 2 o 3 gradini** nella piastrina, con tabella dei gradini, finestre ingrandite e **vista 3D** dei gradini; lavorazione in pezzo unico dai due lati o in piastrine impilate | 🔲 Piastrina WR | §14.3 |
| **File per l'officina CNC**: profilo del feed per il tornio e piastrina per la fresa in **DXF**, **G-code** ISO/Fanuc di riferimento, **scheda utensili e tolleranze** per banda | 📦 Output di progetto | §17.6 |
| **Tolleranze in banda millimetrica** (122/134/241 GHz): Monte Carlo in µm di feed + piastrina + flangia e **return loss del disallineamento** UG-387 / IEEE 1785.2 | 🎛️ Laboratorio | §9.7 |
| **Sistema parabola + feed con le perdite reali**: rugosità, placcatura a due strati, guida verso il preamplificatore, blocco del feed o del subriflettore, Ruze, S11, **G/T**; prime focus, offset e Cassegrain | 📈 Simulazione & S11 | §10.5 |
| **openEMS sulle bande mm**: sempre 100 celle/λ nell'aria del feed, mesh più larga solo nel metallo pieno; le simulazioni lunghe riprendono da dove si sono fermate | 🖥️ Full-wave openEMS | §16.3 |
| **Tolleranza consigliata ±0.005 mm a 241 GHz**, fresa minima per banda, attenuazione zenitale di partenza 2 dB sopra i 200 GHz | varie | §22.2, §22.5 |
| **Nuova icona** di mm-FeedLab (la parabola con il feed e la targhetta «mm») e programma separato da mm-FeedLab: si installa **accanto**, con cartella, impostazioni e voci del menu Start proprie | Windows · Linux | §4 |
| **Scalino di centraggio** sul lato guida della piastrina, da 47 GHz, nel risalto della flangia tonda, con altezza impostabile | 🔲 Piastrina WR | §14.4 |
| **Scan della parabola reale** (tutte le bande): importi la nuvola di punti della tua parabola, vedi l'errore di superficie in 3D a colori, il fuoco vero e la perdita di Ruze | 📈 Simulazione & S11 | §10.6 |
| **Feed importato da file STEP**: un feed disegnato con un programma CAD si analizza come gli altri (S11, lobi, sistema parabola + feed, openEMS); anche la piastrina si può importare da STEP per openEMS | 📐 Progetto feed · 🖥️ Full-wave openEMS | §8.4, §16.3 |
| **Tutorial passo passo a 122 e a 241 GHz**, dalla procedura guidata ai file per la CNC | — | §27, §28 |

### 1.5 Le funzioni ereditate da FeedLab

Tutto quello che FeedLab 1.1.0 sapeva fare è in mm-FeedLab, con le stesse schede: catalogo delle parabole, classifica dei feed, Laboratorio, Montaggio con il controllo «pronto per la produzione», stima del prezzo, openEMS, confronto dei progetti, misure. Le novità delle versioni di FeedLab sono descritte nel manuale di FeedLab; in questo manuale ogni funzione è spiegata com'è oggi in mm-FeedLab.

### 1.6 Le bande e la designazione IEEE

mm-FeedLab lavora sulle bande radioamatoriali qui sotto. Ogni banda ha anche il nome della norma **IEEE Std 521-2019** (*Standard Letter Designations for Radar-Frequency Bands*). Sopra i 110 GHz la norma non usa lettere: da 110 a 300 GHz è la banda «mm». I 10 GHz restano selezionabili in cima all'elenco, ma non sono una banda millimetrica. La stessa tabella è in ℹ️ Credits.

| Banda | Frequenza | Banda IEEE | Intervallo IEEE | Guide WR | Flangia |
|---|---|---|---|---|---|
| 1.2 cm | 24.048 GHz | **K** | 18–27 GHz | WR-42 | quadrata UG-595/U |
| 6 mm | 47.088 GHz | **V** | 40–75 GHz | WR-22, WR-19 | rotonda UG-383/U (WR-19: mod.) |
| 4 mm | 76.032 GHz | **W** | 75–110 GHz | WR-12, WR-10 | rotonda UG-387/U (WR-10: mod.) |
| 2.5 mm | 122.25 GHz | **mm** | 110–300 GHz | WR-8, WR-6 | rotonda UG-387/U mod. |
| 2 mm | 134.928 GHz | **mm** | 110–300 GHz | WR-8, WR-6 | rotonda UG-387/U mod. |
| 1.2 mm | 241.92 GHz | **mm** | 110–300 GHz | WR-4, WR-3 | rotonda UG-387/U mod. |
| 3 cm (non millimetrica) | 10.368 GHz | **X** | 8–12 GHz | WR-90, WR-75 | quadrata |

## 2. Teoria dei feed in breve

Questo capitolo spiega in poche pagine cosa deve fare un feed (illuminatore) e come si leggono i numeri che mm-FeedLab mostra in tutte le schede: f/D, taper al bordo, spillover, efficienza, centro di fase, cross-pol, S11, G/T. Poi descrive i feed più citati nella letteratura radioamatoriale e quelli che mm-FeedLab sa progettare. Le curve sono calcolate con gli stessi modelli dell'app.

### 2.1 Cosa deve fare un feed

Il feed sta nel fuoco della parabola e trasforma l'onda che arriva dalla guida d'onda in un'onda sferica che illumina il riflettore (in ricezione fa il contrario). Un buon feed:

- **illumina tutta la parabola** e manda poca energia oltre il bordo (spillover);
- ha **un solo centro di fase**, cioè l'onda sembra partire da un punto, da mettere nel fuoco;
- ha **lobi uguali nei piani E e H**, così la parabola è illuminata in modo simmetrico e la cross-polarizzazione è bassa;
- è **adattato** alla guida (S11 basso, almeno −20 dB) e ha **poche perdite ohmiche**;
- **ingombra poco** davanti a una parabola prime focus (blocking);
- per l'EME: **guarda poco il terreno caldo** dietro e intorno alla parabola, perché ogni kelvin di rumore conta.

Non esiste il feed migliore in assoluto: esiste il feed giusto per una certa parabola (f/D, offset o prime focus), una banda e un obiettivo (guadagno massimo oppure G/T massimo).

### 2.2 f/D e angolo di apertura

Il rapporto **f/D** (distanza focale diviso diametro) fissa l'angolo sotto cui il feed vede il bordo della parabola. Il semi-angolo è

**θ₀ = 2 · arctan( 1 / (4 · f/D) )**

![A sinistra tre parabole con f/D 0.3, 0.45 e 0.7 e il loro angolo di apertura; a destra il semi-angolo θ₀ e l'attenuazione di spazio al bordo in funzione di f/D]({IMG}/t01_geometry.jpg)

| f/D | θ₀ | Attenuazione di spazio al bordo | Tipo di parabola |
|---|---|---|---|
| 0.25 | 90.0° | 6.0 dB | profonda, fuoco nel piano del bordo |
| 0.30 | 79.6° | 4.6 dB | prime focus profonda |
| 0.35 | 71.1° | 3.6 dB | prime focus |
| 0.40 | 64.0° | 2.9 dB | prime focus classica EME |
| 0.45 | 58.1° | 2.3 dB | prime focus poco profonda |
| 0.50 | 53.1° | 1.9 dB | |
| 0.60 | 45.2° | 1.4 dB | offset (f/D equivalente) |
| 0.70 | 39.3° | 1.0 dB | offset |
| 0.80 | 34.7° | 0.8 dB | offset lunghe |
| 1.00 | 28.1° | 0.5 dB | |

Il bordo della parabola è più lontano dal fuoco del vertice: il segnale ci arriva più debole anche con un feed isotropo. È l'**attenuazione di spazio**, 40·log₁₀(1/cos(θ₀/2)) dB. Il **taper al bordo** che mm-FeedLab mostra è la somma di questa e del livello del lobo del feed a θ₀.

Una parabola **offset** è un pezzo di una parabola più grande: il feed la vede sotto un angolo più piccolo e mm-FeedLab usa l'**f/D equivalente** di quel pezzo (§7.2). Per questo i feed per offset sono più stretti e più lunghi di quelli per prime focus.

Le design guide di **OE2IGL** (W2IMU e corrugato assiale) partono dall'**angolo di apertura completo** 2·θ₀ invece che dall'f/D. Per una prime focus è la stessa informazione: mm-FeedLab fa la conversione da sé e nelle note del feed scrive l'angolo usato (con f/D 0.6 sono 90.5°). Con una offset l'angolo viene dalla geometria della parabola (f/D equivalente), non dall'«F/D» dei datasheet TV, che usa un'altra convenzione: in quel caso le note lo ricordano.

### 2.3 L'efficienza e il compromesso spillover / illuminazione

L'efficienza d'apertura η dice quanta parte della superficie della parabola lavora davvero. mm-FeedLab la scompone in fattori che si moltiplicano:

| Fattore | Cosa misura | Come migliorarlo |
|---|---|---|
| **Spillover** (efficienza di spillover η_spill) | frazione della potenza irradiata dal feed che la parabola intercetta: η_spill = potenza intercettata / potenza totale. Il resto, lo spillover, cade oltre il bordo ed è perso | lobo più stretto o parabola più profonda |
| **Illuminazione** (efficienza di taper) | quanto è uniforme l'illuminazione sull'apertura; da non confondere con il *taper al bordo* (§2.2), che è il livello al bordo rispetto al centro in dB | lobo più largo: bordo illuminato quasi come il centro |
| **Fase** | quanto l'onda riflessa è in fase sull'apertura | centro di fase nel fuoco, fronte d'onda sferico |
| **Polarizzazione (cross-pol)** | parte della potenza nella polarizzazione voluta | lobi E e H uguali |
| **Blocking** | ombra del feed e dei supporti (prime focus) | feed piccolo; zero sulle offset |
| **Perdite ohmiche** | potenza persa nel metallo | buon conduttore, superfici lisce (§22.1) |

Spillover e illuminazione tirano in direzioni opposte: un lobo largo illumina bene il bordo ma ne manda molto fuori, un lobo stretto non spreca niente fuori ma lascia il bordo al buio. Il prodotto ha un massimo piatto intorno a **10–11 dB di taper al bordo**, circa **82 %** per un feed ideale cos^q.

![Spillover, illuminazione e loro prodotto in funzione del taper al bordo per un feed ideale cos^q su f/D 0.40. In giallo la zona 10–12 dB (guadagno massimo), in grigio 12–16 dB (G/T, EME)]({IMG}/t02_efficiency.jpg)

Per **ricevere** (EME, radioastronomia) si sceglie un taper un po' più forte, **12–16 dB**: si perde qualche decimo di dB di guadagno ma il feed vede molto meno terreno caldo oltre il bordo, la temperatura d'antenna scende e il **G/T** sale. È quello che fa l'obiettivo «G/T» della procedura guidata (§7.4).

Sulle parabole reali un buon feed arriva al **70–80 %** dopo tutti i fattori; più del 85 % è un risultato eccezionale. mm-FeedLab mostra η e i suoi fattori in Simulazione & S11 (§10) e li verifica con openEMS (§16).

### 2.4 Centro di fase

Il **centro di fase** è il punto da cui l'onda sferica del feed sembra partire. Va messo nel fuoco: con un errore di qualche decimo di λ lungo l'asse l'efficienza cala (errore di fase), con un errore laterale il fascio si sposta (squint). Nei feed il centro di fase di solito è dentro il feed, dietro l'apertura, e si sposta con la frequenza e un po' tra i piani E e H. mm-FeedLab lo calcola come il punto che massimizza l'efficienza e lo mostra in Simulazione & S11 (§10) e nei risultati di openEMS (§16).

### 2.5 Piani E e H, modi e cross-polarizzazione

In un feed polarizzato lungo x il **piano E** contiene il campo elettrico (φ = 0°) e il **piano H** è perpendicolare (φ = 90°). In una guida circolare aperta il modo fondamentale **TE11** ha un campo quasi uniforme lungo il piano E e che si annulla verso le pareti lungo il piano H: per questo il lobo nel piano E è più stretto e ha lobi laterali più alti.

![Guida circolare aperta di 1.3 λ: piano E (grigio continuo) molto più stretto del piano H. Aggiungendo circa il 20 % di modo TM11 in fase (feed dual-mode) il piano E si allarga e diventa quasi uguale al piano H, che non cambia]({IMG}/t03_patterns.jpg)

Se i due piani sono diversi la parabola è illuminata in modo ellittico e a φ = 45° nasce una componente nella polarizzazione sbagliata: la **cross-polarizzazione** (Ludwig 3), proporzionale alla differenza tra i lobi E e H. Ci sono tre modi classici di rendere uguali i due piani:

1. **Dual-mode (Potter)**: uno scalino o un cono genera il modo **TM11**, e un cilindro di fasatura lo porta in fase con il TE11 all'apertura. È a banda stretta (qualche per cento) perché la fase dipende dalla lunghezza.
2. **Corrugazioni** (scanalature profonde circa λ/4): impongono il modo ibrido **HE11**, con lobi E/H quasi identici, cross-pol bassissima e larga banda.
3. **Anelli choke** (scanalature coassiali intorno all'apertura): fermano le correnti sul bordo esterno, allargano il piano E e riducono la radiazione all'indietro. Sono adatti ai lobi larghi delle parabole profonde.

### 2.6 Adattamento, perdite e rumore

- **S11 / ROS**: la potenza riflessa verso la guida. −20 dB (ROS 1.22) vuol dire 1 % riflesso, 0.04 dB di perdita: va bene per tutti gli usi. Gli scalini e le piastrine λ/4 servono a ottenerlo (§14).
- **Perdite ohmiche**: piccole (centesimi di dB) con rame, ottone argentato o alluminio a 10 GHz; crescono con la frequenza (profondità di penetrazione δ) e con la rugosità. Alle onde millimetriche diventano decimi di dB: §2.9.
- **Temperatura d'antenna** e **G/T**: ogni decimo di dB di perdita davanti al LNA aggiunge circa 7 K; lo spillover verso il terreno (circa 290 K) aggiunge rumore in proporzione. Per l'EME il G/T conta più del guadagno.

### 2.7 Blocking

Su una parabola prime focus il feed e i suoi supporti fanno ombra al centro dell'apertura. Con un feed di diametro d su una parabola D la perdita è circa (1 − (d/D)²)² e in più aumentano i lobi laterali. Su parabole grandi (D > 30 λ) è quasi trascurabile, su parabole piccole conviene un feed stretto (guida aperta, VE4MA) invece di uno corrugato largo. Sulle offset il blocking è zero.

### 2.8 I feed più citati

| Feed | Principio | f/D tipico | Banda | Costruzione |
|---|---|---|---|---|
| **Guida circolare aperta (coffee-can)** | solo modo TE11 | 0.25–0.4 | larga | tubo |
| **W2IMU dual-mode** (Turrin, 1967) | TE11 + TM11 generato da uno scalino, cilindro di fasatura | 0.5–0.95, offset | stretta (fasatura) | tornio |
| **Pickett-Potter** (Potter 1963, Pickett 1984) | dual-mode con scalino, cono e cilindro | 0.5–0.95 | stretta (fasatura) | tornio |
| **Dual-mode 'optimum' Skobelev** (Skobelev 2001, tabella W1GHZ 2006) | dual-mode: scalino da 1.016 λ a 1.3 λ e cono, quote ottimizzate | > 0.9 | stretta (fasatura) | tornio |
| **Dual-Flare** | scalino + cono + cilindro di fasatura + secondo cono | 0.6–0.9 | stretta (fasatura) | tornio |
| **Chaparral** | guida circolare + anelli coassiali | < 0.4 | media | tornio |
| **VE4MA / Super-VE4MA** | guida circolare + choke (derivato dal Kumar) | 0.35–0.45 | media | tornio |
| **Corrugato (scalare, assiale)** | modo ibrido HE11 imposto da scanalature profonde circa λ/4 | 0.33–0.9 | larga | tornio |

Il campo d'uso di ogni feed è in §7.7; la classifica in §7.6 calcola l'efficienza di ogni feed sulla tua parabola. Alcune note:

- **Guida aperta e coffee-can**: un tubo del diametro giusto, con o senza tazza (coffee-can). I piani E e H non sono uguali (§2.5). Sopra circa 0.95 λ di diametro possono propagarsi modi superiori che deformano il lobo (squint): mm-FeedLab lo segnala.
- **W2IMU, Pickett-Potter, Skobelev e Dual-Flare**: feed dual-mode lisci. Le quote (diametri, angolo del cono, lunghezza di fasatura) contano al decimo di millimetro alle bande alte: il Laboratorio mostra quali sono critiche (§9).
- **VE4MA e Chaparral**: feed con anelli choke intorno all'apertura, per le parabole prime focus profonde. Il modello rapido di mm-FeedLab non li descrive con precisione (§10.4): per loro fanno fede openEMS (§16) e i progetti del repository (§17.4).
- **Corrugati**: mm-FeedLab progetta la versione a scanalature assiali (CT1DMK, calcolo OE2IGL), che si tornisce dal davanti invece che con scanalature radiali.

Per approfondire: il libro online di Paul Wade W1GHZ «Microwave Antenna Book» (capitolo sui feed), gli articoli di OE2IGL e VE4MA, e P.-S. Kildal, «Foundations of Antenna Engineering». Gli autori di ogni feed sono anche in ℹ️ Credits (§19).

### 2.9 Onde millimetriche: cosa cambia

Le regole dei feed sono le stesse a 24 e a 241 GHz, perché le quote si scalano con λ. Quello che non si scala è il mondo intorno al feed: le macchine, le viti, la rugosità del metallo, l'atmosfera. Per questo mm-FeedLab ha strumenti che a 10 GHz non servono.

| Cosa | Perché conta sopra i 24 GHz | Dove in mm-FeedLab |
|---|---|---|
| **Tolleranze** | a 241 GHz λ = 1.24 mm: un errore di 10 µm è già λ/124. La tolleranza consigliata scende da ±0.1 mm (24 GHz) a **±0.005 mm** (241 GHz) | §9.6, §9.7, §22.2 |
| **Flange** | da 47 GHz le flange sono rotonde (UG-383, UG-387) e la guida è allineata solo dalle spine: uno spostamento di 50–150 µm in WR-4 o WR-3 riflette quanto un feed mediocre | §9.7, §22.3 |
| **Rugosità e placcatura** | δ scende sotto 0.2 µm: una finitura di fresa (Ra 1.6 µm) può raddoppiare le perdite; un'argentatura sotto 3 δ lascia lavorare il metallo sotto | §10.5, §22.1 |
| **Guida verso il preamplificatore** | un tratto di WR-4 lungo pochi centimetri perde decimi di dB, che diventano kelvin di rumore | §10.5 |
| **Atmosfera** | l'attenuazione zenitale cresce con l'umidità: 0.4 dB a 24 GHz, circa 2 dB a 241 GHz | §9.1, §10.5 |
| **Piastrina** | l'adattamento della piastrina e quello del feed si sommano: ottimizzarli insieme dà S11 totali sotto −40 dB | §14.2 |
| **Fresa** | sotto i 200 GHz la fresa più piccola è Ø0.3 mm, sopra Ø0.2 mm: raggi degli angoli e gradini devono rispettarla | §14.3, §22.5 |

{GLOSSARY}

## 3. Tutte le funzioni in un colpo d'occhio

Questo capitolo elenca **ogni funzione** di mm-FeedLab, scheda per scheda. Ogni voce rimanda al capitolo che la spiega in dettaglio.

### 3.1 Barra laterale (§6)

- Scelta della **banda** radioamatoriale (24.048, 47.088, 76.032, 122.25, 134.928, 241.92 GHz e, in cima, 10.368 GHz «10.368 GHz (3 cm)») o di **qualsiasi frequenza** con **Altra frequenza…**; sotto compare il nome della banda (1.2 cm, 6 mm, 4 mm, 2.5 mm, 2 mm, 1.2 mm, 3 cm).
- **Banda bloccata** dopo la scelta del feed, con **🧭 Riparti dalla procedura guidata** (§6.5).
- **Nome e versione** in testa alla barra (📡 mm-FeedLab {VERSION}), sotto «Feed/Illuminatori Design LAB» e «per bande millimetriche».
- **Riepilogo** di parabola (tipo, D, f/D, angolo di apertura) e feed scelti.
- **ℹ️ Informazioni sui materiali**: tabella di confronto di 27 materiali (conducibilità, rugosità, perdite rispetto al rame, lavorabilità, prezzo, reperibilità, resistenza agli agenti atmosferici, trattamenti, pro e contro).
- **Materiale del feed** (all'avvio **Alluminio 6082/6061 T6**) con σ, profondità di penetrazione δ alla tua frequenza e nota pratica.
- **Guida d'onda rettangolare** WR della banda (dimensiona piastrina, foratura e base); da 47 GHz in su, dove le flange sono rotonde, il campo si chiama **Guida d'onda, flangia rotonda** (fino a WR-4 e WR-3 a 241 GHz).
- **Base del feed** circolare o quadrata come la flangia.
- **Lingua** (Italiano / English), **ℹ️ Credits**, **🔄 Controlla aggiornamenti**, **📖 Manuale**, **🐞 Segnala un problema**, **🩺 Info diagnostica**, stato di openEMS, **⏻ Chiudi mm-FeedLab** (versione nel browser).

### 3.2 🧭 Procedura guidata (§7)

- Parabola dal **catalogo** (11 costruttori, 36 modelli, con la fonte di ogni dato) o **custom** (offset con quattro modi di inserire i dati; prime focus con f/D o profondità).
- **Ho misurato la mia parabola**: assi e profondità misurati al posto del datasheet.
- **Riepilogo della parabola**: f/D equivalente, angolo di apertura, D in λ, HPBW, guadagno al 60 %, perdita di Ruze dalla precisione della superficie.
- Opzioni: **polarizzazione**, **obiettivo** (guadagno, G/T, minimo rumore), **mezzi di costruzione**, **stima con simulazione rapida**.
- **Illuminazione della parabola** automatica o con il **taper al bordo** scelto da te: diagramma lungo il diametro, parabola illuminata in 3D, spillover, efficienza di illuminazione, superfici entro −3 e −10 dB, f/D di progetto.
- **🔎 Trova il feed migliore**: classifica dei feed con η stimata, f/D ottimo, ingombro, motivi e avvertenze; **➡️ Usa questo feed**.

### 3.3 📐 Progetto feed (§8)

- **Tipo di feed** (13 tipi), **quote interne** tutte modificabili con nome e sigla, colori per lunghezze, diametri e angoli.
- **Spessore della parete** e **spessore della base** (automatico o tuo).
- **Sezione assiale quotata**, con la quota sotto il mouse evidenziata in arancione e il suo nome sul disegno; lunghezza totale, ingombro, tolleranza consigliata, note della regola di progetto, "Progettato per f/D …".
- **🛠️ Lavorazione CNC dell'esterno**: profilo esterno semplificato e raccordi, senza toccare l'interno.
- **Applica modifiche / Ripristina progetto**; promemoria openEMS per le modifiche grandi.

### 3.4 🎛️ Laboratorio (§9)

- **Scenario d'uso**: obiettivo TX/RX/EME, elevazione, NF dell'LNA, perdita di linea, RMS della superficie, attenuazione zenitale.
- **Cursori delle quote** e **risultato rispetto al progetto di partenza**: Δ S/N, efficienza, guadagno, G/T, T antenna, S11, taper; perdita ohmica, **Tsys** scomposta.
- Lobo variante/progetto con i punti a −10 dB; efficienza vs f/D.
- **💡 Consigli** in parole semplici, **🔬 Sensibilità**, **🤖 Ottimizzazione automatica**.
- **🎯 Tolleranze di lavorazione e resa** (Monte Carlo), quote critiche, tolleranze nel disegno PDF, **🛡️ Ottimizzazione robusta**.
- A 122, 134 e 241 GHz: **📏 Tolleranze in banda millimetrica: feed + piastrina + flangia** (Monte Carlo in µm, return loss del disallineamento della flangia).

### 3.5 📈 Simulazione & S11 · 🌐 Lobo 3D · 🧊 Modello 3D (§10–§12)

- **S11** sulla banda (feed lisci), **contenuto modale** all'apertura, **lobo** E/H con −10 dB e bordo della parabola, **efficienza vs f/D** scomposta, centro di fase, HPBW, lobo laterale, guadagno teorico e reale.
- **🛰️ Sistema parabola + feed**: perdite reali (finitura, placcatura, guida verso il preamplificatore), blocco, Ruze, disadattamento, T antenna e **G/T** per prime focus, offset e Cassegrain, con il confronto delle finiture.
- Uso del **lobo full-wave openEMS** al posto di quello rapido.
- **Lobo 3D** con dinamica regolabile; **modello 3D** del solido reale con sezione a quarto.

### 3.6 🔩 Montaggio · 🔲 Piastrina WR · 📄 Disegno & STEP (§13–§15)

- Cinque **schemi di montaggio**, viti metriche o UNC, menu **Avanzate** con ogni foro, filetto, lamatura, vite, pin, misura e spessore della piastrina; **sezione del pacco** e **3D in tempo reale** con gli avvisi; **🔍 Dettaglio 3D dell'accoppiamento piastrina – feed** con le filettature, lamature della piastrina dal lato della guida, vista dall'alto o **da sotto (lato guida)** e controllo dei fori.
- **Piastrina**: polarizzazione, Ø della guida circolare, raggio della fresa, **1, 2 o 3 gradini** (pezzo unico o piastrine impilate), **piastrina ottimizzata insieme al feed** (openEMS, S11 totale), finestre ingrandite e **gradini in 3D**, **PDF** e **STEP** della piastrina.
- **Disegno PDF** del feed (sezione quotata, tabella delle quote, cartiglio, foglio della flangia forata, tabella delle tolleranze), **STEP**, **STL**, **parametri JSON**, **script openEMS** e **macro CST** con stima di celle, RAM e durata.

### 3.7 🖥️ Full-wave openEMS (§16)

- **① Installazione** guidata (Windows), controllo binding Python e versione di Python, avviso di nuove versioni.
- **② Nuova analisi**: singola, convergenza della mesh, sweep di un parametro, **piastrina ottimizzata con il feed**; celle per λ nel feed e in aria, gradazione, simmetria, sfera completa, campo E per ParaView, stima calibrata di celle, RAM e durata, anteprima della geometria; casella **Includi piastrina λ/4 + guida WR (assieme completo)** per simulare guida WR, piastrina e feed insieme.
- **③ Simulazioni**: stato, log, ferma, apri cartella, elimina.
- **④ Risultati**: S11, lobi, efficienza, guadagno, G/T, centro di fase, confronto fra simulazioni, verifica della convergenza, report HTML, caricamento di un `results.json` da un altro PC.
- **⑤ Space mapping**: openEMS corregge il modello rapido finché il risultato full-wave smette di migliorare.

### 3.8 📦 Output di progetto · 🧪 Misure vs simulazione · 🖨️ Anello porta LNB · ℹ️ Credits (§17–§19, §13.7)

- Undici **documenti** a scelta (PDF, CSV, JSON, STEP/STL, script; la piastrina con PDF + STEP) e cinque **file per la CNC** (DXF e G-code per tornio e fresa, scheda utensili e tolleranze), **ZIP** con tutto, copia automatica nella **cartella output** con **📂 Apri la cartella**, **📂 Apri un file di progetto**, **🌐 Progetti dal repository pubblico**, **📊 Confronta progetti**.
- **① S11 / ROS** misurato (Touchstone o CSV) con correzione del cavo; **② Diagramma di radiazione** misurato; **③ Sole e cielo freddo** (T antenna ed efficienza dalla misura); **④ Lobo da CST / HFSS / GRASP**; guida pratica alle misure; misure salvate nel progetto.
- **🖨️ Anello porta LNB** (feed tondi a 10 e 24 GHz): anello apribile stampato in 3D per fissare il feed nel porta LNB, STEP e STL, scelta del materiale (§13.7).
- **Credits**: autore, licenza GPL v3, contributori, fonti tecniche, dati delle parabole, librerie.

## 4. Installazione, avvio e aggiornamenti

### 4.1 Windows (consigliato)

1. Apri la pagina **Releases** del repository GitHub **IZ0JNY/FeedLab-mm** e scarica l'ultima versione.
2. Scegli uno dei due pacchetti:
   - **Installer** `mm-FeedLab-Setup-x.y.exe` — non servono diritti di amministratore; mm-FeedLab compare nel menu Start con due voci: **mm-FeedLab** (finestra propria) e **mm-FeedLab (nel browser)**. La **lingua** si sceglie durante l'installazione.
   - **Portable** `mm-FeedLab-x.y-portable.zip` — estrai in una cartella qualsiasi e fai doppio clic su `mm-FeedLab.bat`. Non installa nulla; la lingua segue Windows e si cambia nella barra laterale.
3. Facoltativo: controlla il file scaricato con `SHA256SUMS.txt`, pubblicato con la release.

**mm-FeedLab accanto a FeedLab.** mm-FeedLab è un programma a sé: si installa in `%LOCALAPPDATA%\Programs\mm-FeedLab`, ha le sue voci nel menu Start, la sua icona e le sue impostazioni. Se hai già FeedLab o cm-FeedLab, restano dove sono e funzionano come prima.

**Avviso SmartScreen.** Finché l'installer non è firmato digitalmente, Windows **SmartScreen** può dire "Windows ha protetto il PC": clicca **Ulteriori informazioni → Esegui comunque**. La firma è predisposta: quando arriverà il certificato (SignPath Foundation), `mm-FeedLab-Setup-x.y.exe` uscirà firmato con editore verificato e l'avviso sparirà. Lo zip portable e l'AppImage non sono firmati.

mm-FeedLab si apre nella sua finestra (Microsoft Edge WebView2, compreso in Windows 10 e 11). Senza WebView2 si apre nel browser predefinito. Mentre il programma parte, la **finestra di avvio** mostra un feed corrugato a 47 GHz in rame e la barra «avvio in corso…».

**Aggiornare.** Installare una versione nuova sopra quella vecchia aggiorna l'installazione esistente: stessa cartella, stesse voci nel menu Start. Le impostazioni, i progetti e le simulazioni openEMS restano (§4.6). Se mm-FeedLab è già installato, l'installer lo dice e chiede se sovrascriverlo: vengono sostituiti solo i file del programma, la cartella **output** con i tuoi progetti resta com'è.

### 4.2 Linux (AppImage)

Ogni release contiene anche `mm-FeedLab-x.y-x86_64.AppImage`, con Python e tutte le librerie già dentro:

```
chmod +x mm-FeedLab-x.y-x86_64.AppImage
./mm-FeedLab-x.y-x86_64.AppImage
```

La finestra nativa usa GTK/WebKit2 (presenti in quasi tutte le distribuzioni desktop); se mancano, mm-FeedLab si apre nel browser.

### 4.3 Dai sorgenti (Linux, macOS, Windows)

```
git clone --recurse-submodules https://github.com/IZ0JNY/FeedLab-mm
cd FeedLab-mm
pip install -e .
feedlab-gui
```

Il motore di calcolo è nel sottomodulo `core/` (FeedLab-core): se hai clonato senza `--recurse-submodules`, scrivi `git submodule update --init`. Serve Python 3.10 o più recente. In alternativa `streamlit run feedlab/app.py` apre l'interfaccia nel browser.

### 4.4 Versioni

**mm-FeedLab 1.0** è la sesta versione di mm-FeedLab (dopo la 0.4, la 0.5, la 0.6, la 0.7 e la 0.9). Non scade e non ha limiti d'uso, è software libero con licenza GPL v3. Il numero di versione è in testa alla barra laterale e nella scheda ℹ️ Credits; citalo quando segnali un problema.

### 4.5 Nuove versioni

A ogni avvio mm-FeedLab chiede a GitHub l'ultima release di mm-FeedLab e quella di **cm-FeedLab**, il programma gemello per le bande centimetriche (da 23 a 3 cm, 1,2–10 GHz). Se c'è una versione più nuova di mm-FeedLab si apre la finestra **🆕 Nuova versione disponibile** con le **novità** (nella tua lingua) e il pulsante **⬇️ Scarica la nuova versione**. Se è uscita una nuova versione di cm-FeedLab, la stessa finestra dice «È uscito **cm-FeedLab** …» con il pulsante **⬇️ Scarica cm-FeedLab**; ogni versione di cm-FeedLab viene annunciata una volta sola. In qualunque momento puoi premere **🔄 Controlla aggiornamenti** nella barra laterale: risponde con la versione nuova, con «Hai già l'ultima versione di mm-FeedLab», oppure con il motivo preciso per cui GitHub non risponde, e sotto dice anche l'ultima versione di cm-FeedLab.

Il certificato di GitHub lo verifica **il sistema operativo**, come fa il browser: il controllo funziona anche con gli antivirus che ispezionano le connessioni HTTPS. Non viene inviato nessun dato personale.

### 4.6 Dove mm-FeedLab tiene i dati

| Cosa | Dove |
|---|---|
| Impostazioni, progetto corrente salvato in automatico, log | cartella di configurazione: `%APPDATA%\mm-FeedLab` su Windows, `~/.config/mm-FeedLab` su Linux |
| Simulazioni openEMS (una cartella per simulazione) | *Documenti\mm-FeedLab\openEMS*; ogni simulazione si apre con **📂 Apri cartella** in ③ Simulazioni |
| openEMS installato dalla procedura guidata | `%LOCALAPPDATA%\Programs\openEMS` (proposta, modificabile) |
| File generati in 📦 Output di progetto (PDF, STEP, STL, DXF, G-code, ZIP) | cartella `output\<nome file>` dentro la cartella di mm-FeedLab (su Linux accanto al file .AppImage); se non è scrivibile, *Documenti\mm-FeedLab\output* (§17.1). In più li puoi scaricare con i pulsanti ⬇️ |
| Nome e nominativo («Progettato da», §4.7) | `author.json` nella cartella di configurazione |

Il **progetto aperto** viene salvato in automatico, in background, ogni volta che cambia: lo legge anche **EMELab** (il programma gemello per il calcolo dei collegamenti EME) con il pulsante *Prendi da mm-FeedLab*.

### 4.7 Nome e nominativo al primo avvio

Al primo avvio mm-FeedLab apre la finestra **👤 Nome e nominativo**: scrivi il tuo nome e il tuo nominativo di radioamatore. Compaiono nel cartiglio di ogni disegno PDF del feed e della piastrina (riga **Progettato da**), in fondo alle pagine dei report PDF e in ogni DXF (una riga di testo «Progettato da: …» sotto il disegno), e vengono salvati nei file di progetto: chi riceve un tuo disegno o un progetto condiviso sa chi l'ha fatto. Aprendo un progetto fatto da altri, la barra laterale scrive «Progetto di …».

Con **Più tardi** i disegni escono senza nome e la finestra si riapre all'avvio successivo. I dati restano sul computer e non vengono inviati da nessuna parte; si cambiano quando vuoi con il pulsante **👤 Nome e nominativo** della barra laterale (§6.3).

### 4.8 Progetti di esempio

Il pulsante **📘 Apri esempio**, in alto nella barra laterale, apre un feed di esempio per ogni banda (10.368, 24.048, 47.088, 76.032, 122.25, 134.928 e 241.92 GHz), con la sua parabola, la guida WR con la piastrina λ/4, efficienza, guadagno e G/T. Gli esempi non sono nell'installer: mm-FeedLab li scarica in quel momento dalla cartella `esempi` del repository GitHub, così si aggiornano senza installare una versione nuova. Serve la connessione a Internet; senza, mm-FeedLab lo dice e dà l'indirizzo della cartella. Ogni esempio porta il nominativo del suo autore. L'esempio sostituisce il progetto aperto.

## 5. Lo schermo in sintesi

![mm-FeedLab all'avvio: nessuna scelta predefinita]({IMG}/s01_start.jpg)

### 5.1 Barra laterale e schede

La finestra ha due parti:

- la **barra laterale** a sinistra: banda, materiale, guida d'onda, base del feed e i pulsanti di servizio;
- le **schede** in alto, da usare da sinistra a destra. La barra delle schede va a capo su più righe, così sono tutte visibili senza scorrere.

| Scheda | Cosa ci fai | Capitolo |
|---|---|---|
| 🧭 **Procedura guidata** | scegli parabola, obiettivo, mezzi e illuminazione; mm-FeedLab ordina i feed adatti | §7 |
| 📐 **Progetto feed** | vedi e modifichi tutte le quote; spessori di parete e base; profilo esterno CNC | §8 |
| 🎛️ **Laboratorio** | varianti, Δ S/N, bilancio di rumore, sensibilità, ottimizzazione, tolleranze | §9 |
| 📈 **Simulazione & S11** | S11, modi all'apertura, lobo con angolo a −10 dB, efficienza, centro di fase, G/T | §10 |
| 🌐 **Lobo 3D** | lobo di irradiazione del feed in 3D | §11 |
| 🧊 **Modello 3D** | il solido del feed, con la base forata, ruotabile | §12 |
| 🔩 **Montaggio** | come si fissano feed e piastrina alla guida esterna | §13 |
| 🔲 **Piastrina WR** | piastrina verso la guida WR: 1, 2 o 3 gradini, ottimizzata insieme al feed, viste, gradini in 3D, PDF e STEP | §14 |
| 📄 **Disegno & STEP** | disegno PDF, STEP, STL, script openEMS e CST | §15 |
| 🖥️ **Full-wave openEMS** | verifica full-wave, facoltativa ma consigliata | §16 |
| 📦 **Output di progetto** | fattibilità, documenti, file per la CNC, file di progetto, progetti pubblici, confronto, stima del prezzo | §17 |
| 🧪 **Misure vs simulazione** | le tue misure sovrapposte alla simulazione | §18 |
| ℹ️ **Credits** | autore, licenza, contributori, fonti | §19 |

### 5.2 Nessuna scelta predefinita (tranne il materiale)

**All'avvio non c'è nessuna scelta predefinita**, tranne il **materiale del feed**, che parte da **Alluminio 6082/6061 T6** (lo cambi quando vuoi, e un progetto aperto tiene il suo). Finché non scegli **frequenza**, **parabola** e **tipo di feed**, le schede mostrano un breve messaggio, per esempio "Per iniziare seleziona: banda, parabola", con cosa manca e dove sceglierlo. Così nessun risultato nasce da un valore che non hai deciso tu.

### 5.3 L'invito alla validazione

Ogni **5 modifiche della geometria del feed** (tipo di feed, banda, quote interne, spessore di parete) compare per qualche secondo un avviso che invita a lanciare una simulazione nella scheda 🖥️ Full-wave openEMS: è più lenta ma più precisa del simulatore veloce, valida i dati e mostra se i due risultati convergono. È solo un promemoria. Viti, fori, schema di montaggio, base, opzioni CNC e materiale non contano: non cambiano la simulazione.

### 5.4 Un'interfaccia che risponde subito

I calcoli pesanti (mode matching, modelli 3D con OpenCascade, progetto completo per il salvataggio automatico) vengono **messi in cache** e ricalcolati solo quando cambiano i dati che li riguardano; il salvataggio del progetto gira in background.

In molte parti dell'app un clic o un cursore **aggiorna solo quella parte**, non tutte le 13 schede: nel Laboratorio le sezioni 🔬 Sensibilità, 🤖 Ottimizzazione automatica, 🎯 Tolleranze di lavorazione e resa e l'ottimizzazione robusta; il cursore **Dinamica (dB)** del 🌐 Lobo 3D; la casella **Sezione a quarto** del 🧊 Modello 3D; gli script per simulatori in Disegno & STEP; **📊 Confronta progetti** e tutta la scheda **🧪 Misure vs simulazione**. I modelli 3D reali (base forata, base quadrata, piastrina) non si ricalcolano a ogni clic se la geometria non cambia. **Applica l'ottimo al progetto** e **Applica il progetto robusto** aggiornano invece tutta la pagina, così disegno, STEP e openEMS usano subito le quote nuove.

**Campi numerici senza Invio.** Il numero scritto in un campo viene preso da solo circa un secondo dopo l'ultimo tasto: non serve premere Invio. Se è fuori dai limiti del campo, mm-FeedLab usa il limite più vicino e sotto il campo compare una riga rossa, per esempio «⚠️ Fuori dai limiti: minimo 0.05, massimo 5. Uso 5.».

Mentre un calcolo è in corso, in alto a destra compare l'indicatore di Streamlit; i calcoli lunghi (ricerca del feed, tolleranze, ottimizzazione) hanno il loro messaggio di attesa.

## 6. La barra laterale, campo per campo

![Barra laterale dopo aver scelto banda, materiale, parabola e feed]({IMG}/s02_sidebar.jpg)

### 6.1 Progetto

| Campo | Cos'è | Note |
|---|---|---|
| **📡 mm-FeedLab {VERSION}** | nome e **versione** del programma, in testa alla barra, con sotto «Feed/Illuminatori Design LAB» e «per bande millimetriche» | citala quando segnali un problema |
| **📘 Apri esempio** | un feed di esempio per ogni banda, scaricato dal repository GitHub | §4.8 |
| **Banda** | frequenza di lavoro | in cima **10.368 GHz (3 cm)**, sempre selezionabile, poi 24.048, 47.088, 76.032, 122.25, 134.928, 241.92 GHz; oppure **Altra frequenza…** (campo **Frequenza (GHz)**, al MHz, fino a 260 GHz). Dopo la scelta del feed la banda resta fissa (§6.5) |
| **Banda** (sotto la tendina) | nome radioamatoriale della banda: 1.2 cm, 6 mm, 4 mm, 2.5 mm, 2 mm, 1.2 mm, 3 cm | non compare con **Altra frequenza…** |
| **Parabola / Feed** | riepilogo della parabola (offset o prime focus, D, f/D, angolo di apertura) e del feed scelti | compare dopo la scelta |
| **ℹ️ Informazioni sui materiali** | tabella di confronto dei materiali | vedi §6.2 |
| **Materiale del feed** | il metallo o il rivestimento del feed, in ordine alfabetico; all'avvio **Alluminio 6082/6061 T6** | fissa conducibilità σ e rugosità → perdite ohmiche e rumore; sotto: σ, **profondità di penetrazione δ** alla tua frequenza e una nota pratica (§22.1) |
| **Guida d'onda rettangolare** (da 47 GHz: **Guida d'onda, flangia rotonda**) | la guida WR a cui si fissa il feed tramite la piastrina λ/4 | solo le guide della banda: 24 GHz **WR-42**, 47 GHz **WR-22** o **WR-19**, 76 GHz **WR-12** o **WR-10**, 122 e 134 GHz **WR-8** o **WR-6**, 241 GHz **WR-4** o **WR-3**, 10 GHz **WR-90** o **WR-75**. Dimensiona piastrina, foratura e base quadrata (da 47 GHz flangia rotonda MIL e base circolare) |
| **Base del feed** | **Circolare** o **Quadrata** | quadrata (predefinita a 24 e 10 GHz) solo per le flange standard quadrate: lato uguale alla flangia (WR-42 22.41 mm, WR-90 41.40 mm, WR-75 38.30 mm); si allarga da sola se fori o lamature lo richiedono. Con le flange rotonde (da 47 GHz) la base è circolare |

### 6.2 Informazioni sui materiali

![Informazioni sui materiali: confronto con voti a pallini]({IMG}/s03_materials.jpg)

La finestra mostra per ogni materiale conducibilità, rugosità, densità e **perdite rispetto al rame**, poi i voti a pallini colorati (rosso = scarso … verde = ottimo) per **lavorabilità**, **prezzo**, **reperibilità**, **resistenza agli agenti atmosferici** e **trattamenti** (argentatura, doratura, protezione), con **pro** e **contro** in parole semplici. Il materiale scelto è evidenziato in giallo. I materiali con il nome di un servizio CNC online (JLCCNC, PCBWay, Weerg) sono quelli che quel servizio lavora, con la sua finitura di serie.

### 6.3 Pulsanti di servizio

| Pulsante | Cosa fa |
|---|---|
| **Lingua / Language** | Italiano o English; si sceglie nell'installer, qui serve soprattutto per la versione portable. Tutta l'interfaccia, i PDF e i messaggi cambiano lingua |
| **ℹ️ Credits** | autore, versione e tutte le fonti (come la scheda Credits) |
| **👤 Nome e nominativo** | il tuo nome e nominativo, scritti alla voce «Progettato da» di disegni, report, DXF e file di progetto (§4.7); sotto, il valore attuale |
| **🔄 Controlla aggiornamenti** | chiede a GitHub se c'è una versione più nuova (§4.5) |
| **📖 Manuale** | scarica questo manuale in PDF nella lingua scelta |
| **🐞 Segnala un problema** | apre la pagina GitHub delle segnalazioni (issue) con versione, feed e banda già compilati |
| **🩺 Info diagnostica** | apre una finestra con un testo pronto da copiare (vedi sotto) |
| **openEMS (opzionale)** | "✅ pronto" se openEMS e i suoi binding Python funzionano, altrimenti rimanda alla scheda Full-wave openEMS |
| **⏻ Chiudi mm-FeedLab** | solo nella versione nel browser: ferma il programma (le simulazioni openEMS in corso continuano) |

### 6.4 Info diagnostica e log degli errori

![La finestra «🩺 Info diagnostica»: testo da copiare, salvare come file o incollare nella segnalazione]({IMG}/s40_diagnostics.jpg)

**🩺 Info diagnostica** apre una finestra con un testo pronto da copiare (icona 📋 in alto a destra del riquadro) che contiene:

- versione di mm-FeedLab, sistema operativo, Python e versioni dei pacchetti (numpy, scipy, streamlit, cadquery…);
- openEMS: versione, cartella, ultime 3 simulazioni con stato, eventuale errore e righe finali del log;
- progetto corrente: feed, frequenza, materiale, f/D e diametro della parabola;
- le ultime 60 righe del file di log.

Nella finestra: **💾 Salva come file** (.txt), **📂 Apri la cartella dei log**, **🐞 Segnala un problema** (la pagina GitHub ha una riga "Info diagnostica:" dove incollare il testo). **mm-FeedLab non invia nulla da solo**: sei tu a copiare il testo.

**Il log.** Tutti gli errori, anche quelli che l'interfaccia mostra solo con un messaggio breve o non mostra affatto e quelli dei processi in background, finiscono in `logs/feedlab.log` nella cartella di configurazione: `%APPDATA%\mm-FeedLab\logs` su Windows, `~/.config/mm-FeedLab/logs` su Linux. Il file ruota a 1 MB e tiene 3 copie vecchie.

### 6.5 La banda resta fissa per tutto il progetto

![Cambio banda rifiutato: avviso giallo e pulsante «🧭 Riparti dalla procedura guidata»]({IMG}/mm_band_refused.jpg)

La banda che scegli all'inizio, insieme alla parabola, **resta la stessa per tutto il progetto**. Feed, piastrina, guida WR, flangia, viti, tolleranze e simulazioni dipendono tutti dalla frequenza: cambiarla a metà lascerebbe in giro pezzi pensati per un'altra banda.

- Finché non c'è un tipo di feed, la banda si cambia liberamente.
- Appena c'è un feed (scelto nella procedura guidata, in 📐 Progetto feed o arrivato da un progetto aperto), un cambio di **Banda** o di **Altra frequenza…** viene **rifiutato**: il menu torna alla banda del progetto e sotto compare l'avviso giallo **«Cambio banda non ammesso: la frequenza resta X GHz per tutto il progetto. Per cambiarla riparti dalla procedura guidata.»**
- Il pulsante **🧭 Riparti dalla procedura guidata** toglie il feed scelto, sblocca la banda e ti porta nella scheda 🧭 Procedura guidata; parabola e materiale restano. Poi scegli la nuova banda e di nuovo il feed.
- **Aprire un progetto** (§17.3) porta la sua banda: non è un cambio rifiutato.

## 7. 🧭 Procedura guidata

![Procedura guidata con una parabola a catalogo]({IMG}/s04_wizard.jpg)

La scheda ha tre colonne: **parabola** (sinistra), **opzioni** (centro) e **riepilogo della parabola** (destra).

### 7.1 Parabola a catalogo

Scegli **Catalogo commerciale (datasheet)**, poi **Costruttore** e **Modello** (in ordine alfabetico). Il catalogo contiene **36 parabole di 11 costruttori**:

| Costruttore | Modelli |
|---|---|
| Channel Master | 1 m · Type 123 1.2 m · Type 243 2.4 m (Andrew / Skyware) |
| Dish Network | 18" |
| Edmund Optics | paraboloidi 12", 18", 24" (prime focus) |
| Fracarro | RO125AP |
| Fuba | DAA 650 · DAA 780 · DAA 850 · DAA 110 · DAL 800 |
| Gibertini | OP 65 XP · OP 75 XP · OP 85 XP · OP 100 XP · OP 75 LN · OP 85 LN · OP 125 L · OP 150 S · OP 150 L |
| Kathrein | CAS 60 · CAS 90 · CAS 120 · CAS 180 |
| Prodelin | 1.2 m Series 1123/1125 · 1.8 m Series 1183/1184 · 2.4 m Series 1250/1251 |
| RCA | DSS 18" |
| SHF Microwave | 300 mm f/D 0.6 (prime focus) |
| Triax | TDS 80LG · TDS 80A · TDS PRO 65 · TDS PRO 80 · TDA 64 |

Sotto il modello trovi la **fonte** di ogni dato e una tabella: tipo (offset o prime focus), dimensioni esterne, area attiva, f/D del costruttore, **focale** (e da dove viene), angolo di offset, illuminazione richiesta, efficienza dichiarata, guadagni alle frequenze del datasheet, collare LNB e materiale.

**Kathrein CAS.** Le CAS non sono riflettori quadrati: la **CAS 120** misura 1234 × 1335 mm (dati tecnici del manuale Kathrein), con focale ≈ 747 mm (f/D 0.61 sulla larghezza) e offset 22.4° **stimati** dagli assi con la stessa regola usata per la Channel Master 243 (bordo inferiore sull'asse). La **CAS 90** ha diametro 987 mm e i guadagni del datasheet; per CAS 60 e CAS 180 l'asse lungo è stimato con il rapporto della CAS 120 e la focale va misurata. Le stime sono indicate come tali nella tabella.

**Ho misurato la mia parabola.** Spunta la casella per inserire **asse lungo**, **asse corto** e **profondità massima** (fino a 12 m): le tue misure sono più precise di molti datasheet. Se la **focale non è pubblicata**, la tabella lo dice e la casella è già attiva: tendi un filo sul bordo lungo l'asse lungo e misura la profondità massima dal filo alla superficie.

### 7.2 Parabola custom

| Tipo di parabola | Dati disponibili | Campi |
|---|---|---|
| **Offset (TV/sat)** | Diametro + f/D (come nei datasheet) | diametro / larghezza, f/D offset (f / larghezza) |
| | Misure del riflettore (assi + profondità) | asse lungo, asse corto, profondità massima |
| | Diametro + focale | diametro proiettato, focale del paraboloide madre, distanza asse → bordo inferiore |
| | Diametro + angolo di illuminazione | diametro proiettato, angolo di illuminazione richiesto (° totali) |
| **Prime focus** | f/D | diametro, f/D |
| | Profondità al centro | diametro, profondità |

Le offset vengono trattate come una **apertura circolare equivalente** con il loro f/D equivalente visto dal feed.

Le dimensioni della parabola (diametro, assi, profondità, focale, distanza asse → bordo) si inseriscono in **cm**, con passo 0.1 cm (1 mm); anche **Ho misurato la mia parabola** usa i cm. È l'unica eccezione ai mm: il programma lavora sempre in mm e i progetti salvati non cambiano.

### 7.3 Riepilogo della parabola

Dopo aver aperto un **progetto** o un **📘 esempio**, sotto la scelta della parabola compare **📂 Parabola in uso: … (dal progetto aperto)**: è la parabola del progetto, la stessa della barra laterale. Se ne scegli un'altra qui, la sostituisce.

La colonna di destra mostra **f/D** (equivalente per le offset), **angolo di apertura** visto dal fuoco, **diametro in λ**, **HPBW** del fascio, **guadagno al 60 %** di efficienza e la **perdita di Ruze** per la **Precisione superficie RMS (mm)** che inserisci (0.2 mm di serie).

### 7.4 Opzioni

| Campo | Scelte | Cosa cambia |
|---|---|---|
| **Polarizzazione** | Lineare · Circolare | la circolare aggiunge un polarizzatore (septum o dielettrico) ai consigli |
| **Obiettivo** | Massimo guadagno (TX/terrestre) · **Massimo G/T (RX, EME, sole)** — predefinito · Massime prestazioni RX (minimo rumore) | G/T e RX progettano il feed per un f/D un po' più grande (illuminazione più morbida al bordo: meno spillover e meno rumore dal terreno); RX preferisce anche i feed con lobi laterali e posteriori bassi |
| **Mezzi di costruzione** | Tornio / CNC · Solo lamiera e saldatura | con la lamiera vengono preferiti guida aperta e W2IMU |
| **Stima con simulazione rapida** | sì / no | fa girare il mode matching su ogni candidato (~20 s): la classifica usa il lobo calcolato invece di quello tabulato |
| **Illuminazione della parabola** | **Automatica (consigliata)** · Taper al bordo scelto da me | vedi §7.5 |
| **Taper al bordo (dB)** | 6–25 dB, predefinito **10 dB** | attivo con "Taper al bordo scelto da me" |

### 7.5 Illuminazione della parabola

![Illuminazione della parabola: diagramma, parabola illuminata in 3D, spillover e taper]({IMG}/s05_illumination.jpg)

Il **taper al bordo** dice quanto il segnale sul bordo della parabola è più debole che al centro: è la somma del lobo del feed a quell'angolo e della perdita di spazio, perché il bordo è più lontano dal fuoco del vertice.

- **Automatica**: il feed è progettato per l'obiettivo scelto; il riquadro mostra il taper che ne risulta (per esempio circa 12.8 dB su una parabola f/D 0.69 con obiettivo G/T).
- **Taper al bordo scelto da me**: imposti tu il taper; mm-FeedLab progetta il feed per l'f/D che lo dà.

**L'illuminazione cambia davvero il feed.** Tutte le schede costruiscono il feed per l'**f/D di progetto** che ne risulta, aggiornato subito quando muovi il taper. In Progetto feed lo trovi scritto: "Progettato per f/D 0.65: taper al bordo 10.0 dB sulla parabola (f/D 0.69)".

Il riquadro **☀️ Illuminazione della parabola** mostra:

- l'**illuminazione lungo il diametro**, con le linee a −3 e −10 dB;
- la **parabola illuminata** in 3D (chiaro = più segnale, anelli a −3 e −10 dB, feed nel fuoco e cono di illuminazione);
- lo **spillover**, l'**efficienza di illuminazione (taper)** e il loro prodotto;
- la **superficie entro −3 e −10 dB** e l'**f/D di progetto**.

| Taper al bordo | Uso tipico |
|---|---|
| 8–10 dB | massimo guadagno, TX terrestre; più spillover |
| 10–12 dB | ottimo classico: circa 81–82 % (efficienza di spillover × illuminazione) |
| 12–16 dB | più G/T: EME e RX, meno rumore dal terreno, un po' meno guadagno |
| > 16 dB | illuminazione molto morbida: buona parte della superficie è sprecata |

Il modello usa un lobo del feed cos^q (Balanis, Kildal); blocking, errori di fase e perdite sono nella scheda Simulazione.

### 7.6 Trova il feed migliore

Premi **🔎 Trova il feed migliore**: mm-FeedLab prova tutti i feed adatti a parabola, obiettivo, mezzi e illuminazione e li mette in classifica.

![Classifica dei feed candidati]({IMG}/s06_ranking.jpg)

| Colonna | Significato |
|---|---|
| **Feed** | nome del feed (autore dopo la virgola) |
| **η stimata %** | efficienza sulla tua parabola: illuminazione × spillover × fase × cross-pol × blocking |
| **f/D ottimo del feed** | dove questo feed renderebbe al meglio |
| **Ingombro Ø mm** | diametro di blocking (conta sulle prime focus) |
| **Perché / Attenzione** | motivi della scelta e limiti, per esempio "verifica con openEMS" |

Scegli il feed in **Feed da progettare** e premi **➡️ Usa questo feed**: il feed viene impostato e tutte le schede lo usano. Puoi anche scegliere qualsiasi feed direttamente in Progetto feed, senza passare dalla classifica.

### 7.7 I tipi di feed

| Feed | Campo d'uso | Note |
|---|---|---|
| **Axial Corrugated Feedhorn CT1DMK**, parametric calculation OE2IGL | 10–76 GHz (a 122/134 GHz con un avviso giallo), f/D 0.33–0.9 (offset ≤ 0.8) | scanalature assiali (OE2IGL v1.4); lobi E/H quasi identici; verifica con openEMS |
| **Chaparral 3 anelli** | prime focus f/D < 0.33 | anelli coassiali: verifica con openEMS |
| **Dual-Flare** | f/D 0.6–0.9, EME | scalino + cono + cilindro di fasatura + secondo cono; verificato con openEMS a 24 GHz |
| **Dual-mode 'optimum' Skobelev**, W1GHZ | f/D > 0.9 | verificare full-wave prima di costruire; disponibile anche a 241 GHz |
| **Guida circolare aperta (coffee-can)** | parabole piccole e profonde, f/D 0.25–0.4 | ingombro minimo; oltre 0.95λ squint |
| **Large W2IMU flare 30°**, W1GHZ/W1FKF | offset f/D 0.65–0.85, 47–241 GHz | flare di 30° (W1GHZ/W1FKF) |
| **Pickett-Potter** | f/D 0.5–0.95, anche oltre 76 GHz | TM11/TE11 ≈ 15 % (WA6KBL) |
| **VE4MA / Super-VE4MA (choke)** | prime focus f/D 0.35–0.45 | choke: verifica con openEMS |
| **W2IMU dual-mode** | offset / f/D 0.5–0.95 | regole W1GHZ; disponibile anche a 241 GHz |
| **W2IMU Dual-Mode Feedhorn**, parametric calculation OE2IGL | offset / f/D 0.5–0.95 | calcolo parametrico OE2IGL dall'angolo di apertura; disponibile anche a 241 GHz |

**241 GHz: solo W2IMU e Skobelev.** A 241.92 GHz mm-FeedLab propone per ora solo la famiglia **W2IMU** (W2IMU dual-mode, W2IMU OE2IGL, Large W2IMU) e lo **Skobelev**: sono i feed lisci, fatti di scalini e coni, che si tornisono con le tolleranze di ±5 µm della banda e che il mode matching descrive bene. Lo stesso elenco vale nella procedura guidata e nel menu **Tipo di feed**. Se la parabola è troppo profonda per questi feed (f/D sotto 0.5 circa) un avviso consiglia una parabola più piatta o un'offset; se apri un progetto a 241 GHz con un altro feed, mm-FeedLab ti chiede di sceglierlo di nuovo.

**Feed ottimizzati per una f/D precisa.** I feed ottimizzati con openEMS per una f/D particolare non sono tipi di feed separati: sono **file di progetto** nella cartella `projects/` del repository, con disegno PDF e modello STEP (per esempio f/D 0.4 a 10 e 24 GHz, parabole da 3 e 3.7 m: corrugato, Chaparral, VE4MA, W2IMU, con i risultati openEMS salvati nel file). Si aprono da **📦 Output di progetto → 🌐 Progetti dal repository pubblico** (§17.4) o con **📂 Apri progetto**, e danno feed, parabola e quote già impostati.

## 8. 📐 Progetto feed

![Progetto feed: quote modificabili e sezione quotata]({IMG}/s07_design.jpg)

### 8.1 Le quote

| Campo | Significato |
|---|---|
| **Tipo di feed** | tutti i feed, in ordine alfabetico; cambiarlo qui equivale a "Usa questo feed" |
| **Spessore parete (mm)** | parete metallica del feed (proposta in base alla banda, mai meno di 2 mm) |
| **Spessore base del feed (mm)** | vuoto = **automatico** (almeno 2,5 mm, di più se lo chiedono fori, pin e viti); minimo 1 mm. Filetti e lunghezze delle viti si adattano; lo spessore si evidenzia nella sezione del feed. Con un corpo pieno che arriva fino in fondo (Proposta 1) non c'è una base: il campo è spento e dice «nessuna base: fondo del cilindro pieno» |
| **Quote interne** | dipendono dal feed. Ogni campo ha il nome della quota nella tua lingua e la sigla che compare sulla sezione (es. «lunghezza del cono · flare_length»); **lunghezze in blu, diametri in verde, angoli dei flare in rosso** |
| **input_length** | allunga la guida d'ingresso diritta: feed più lungo, stesse prestazioni (utile per far passare le viti) |
| **Angoli dei flare** | cambiando un angolo si ricalcola la lunghezza del cono; i diametri restano |
| **Applica modifiche** | **ogni** modifica, compresi spessore di parete e base, si applica solo quando premi questo pulsante |
| **Ripristina progetto** | torna alle quote della regola di progetto |

### 8.2 Sezione e note

A destra trovi la **sezione assiale** del feed con tutte le quote, la **lunghezza totale**, l'**ingombro**, la **tolleranza consigliata** per la banda, le note della regola di progetto (apri **Dati della regola di progetto** per i valori di partenza) e la riga **"Progettato per f/D …"** che viene dall'illuminazione (§7.5). I fori della base si scelgono nella scheda **🔩 Montaggio** (§13).

Accanto alla sezione laterale c'è la **Vista dalla bocca**: il feed visto dall'apertura, con i diametri come cerchi.

**Quale quota è quale.** Passa il mouse su un campo delle quote a sinistra (per esempio «lunghezza del 1° cono · L1»): la parte corrispondente si colora di **arancione** sul disegno, in entrambe le metà della sezione, e il campo viene bordato di arancione; sul disegno non ci sono scritte che coprono il pezzo. Al contrario, passando il mouse sul disegno compare un riquadro con il **nome della quota** e il suo **valore**, e si illumina il campo da modificare. Il disegno resta visibile mentre scorri i campi più in basso. Vale per tutti i feed con sezione assiale.

![Mouse sul campo di una quota: la parte si colora di arancione sulla sezione]({IMG}/s50_design_hover.jpg)

![Mouse sul disegno: nome e valore della quota]({IMG}/s51_design_hover_plot.jpg)

> **Promemoria openEMS.** Se cambi una quota di oltre il 5 % o un angolo di oltre 2°, una nota consiglia di verificare il feed con openEMS. È solo un consiglio: il risolutore rapido resta valido, ma lontano dalle regole pubblicate conviene una conferma full-wave.

### 8.3 Lavorazione CNC dell'esterno (facoltativa)

![Opzioni per la lavorazione CNC dell'esterno]({IMG}/s08_cnc.jpg)

| Campo | Scelte | Effetto |
|---|---|---|
| **Profilo esterno** | Parete costante · Proposta 1 · Proposta 2 (dipendono dal feed, vedi sotto) | più semplice ed economico al tornio o al CNC; si aggiunge solo metallo all'esterno |
| **Raggio dei raccordi esterni (mm)** | 0 = spigoli vivi | arrotonda gli spigoli esterni; si riduce da solo dove la parete diventerebbe troppo sottile |

Con la **Proposta 1** il feed è un unico cilindro largo quanto la fine del 1° cono, per tutta la lunghezza: la base è il fondo del cilindro e le viti piastrina → feed si avvitano da sotto in fori ciechi profondi nel pieno, come nel feed W2IMU 24 GHz di IZ0JNY. Accanto alle scelte una piccola anteprima mostra le due proposte; si sceglie anche **cliccando sulla figura**.

mm-FeedLab mostra **solo le proposte che cambiano davvero il pezzo** per il feed e la banda scelti; se nessuna cambia il pezzo, il riquadro dice soltanto **«Non ci sono opzioni disponibili»** e resta il raggio dei raccordi. Le proposte dipendono dal feed:

| Feed | Proposta 1 | Proposta 2 |
|---|---|---|
| W2IMU, Skobelev, Pickett-Potter, Dual-Flare | cilindro pieno fino alla fine del 1° cono | esterno conico senza rientranze |
| Coffee-can, VE4MA, Chaparral e feed a tubo dritto sulla base | corpo pieno largo quanto la base e la piastrina, fino al choke o alla bocca | raccordo conico dal bordo della base al bordo del choke o della bocca |
| Corrugato assiale | corpo pieno largo quanto la base e la piastrina, fino al disco corrugato | raccordo conico dalla base al disco corrugato |

Con le viti dal lato del feed lo spazio sopra la base serve per le teste delle viti, quindi le proposte che allargano il corpo non ci sono. Quando il corpo pieno arriva fino in fondo, la base è il fondo del corpo e lo spessore della base non si sceglie.

L'**interno non cambia mai**: le prestazioni elettriche restano le stesse.

### 8.4 Feed importato da file STEP

Se il feed l'hai già disegnato con un programma CAD, in **Tipo di feed** scegli l'ultima voce, **Feed importato da file STEP**, e con **Importa il file STEP del feed** carica il file .stp / .step. mm-FeedLab lo analizza come i suoi feed: S11, diagramma di irradiazione, sistema parabola + feed e soprattutto la simulazione openEMS a 100 celle/λ.

- Il feed deve essere **di rivoluzione** (guida circolare, coni, gradini, choke, corrugazioni assiali) con l'**ingresso in guida circolare aperta**. Le unità del file diventano mm; il file può essere ruotato, capovolto o in pollici.
- mm-FeedLab mette l'ingresso dalla parte della guida più stretta. Se nella sezione assiale la bocca è dalla parte sbagliata, spunta **Inverti ingresso e apertura**.
- Compaiono **Ø ingresso**, **Ø apertura**, **Lunghezza** e **Ø ingombro**. Se la guida d'ingresso è sotto il taglio del TE11 alla frequenza scelta, un avviso rosso dice che il feed non si può alimentare.
- Flangia quadra, fori delle viti e cavità chiuse non cambiano il campo dentro il feed: le note sotto la sezione dicono come sono state trattate. Un file con setti, alette, viti dentro la guida o una tromba rettangolare viene rifiutato con il motivo.
- Il **modello rapido** (Simulazione & S11, Lobo 3D) segue solo la parete interna. Se il feed ha choke, anelli o scanalature il modello rapido è spento: il riferimento è la scheda 🖥️ Full-wave openEMS, che usa il profilo completo del file.
- Il **Laboratorio** non ha quote da variare: per cambiare il feed modificalo nel programma CAD e importalo di nuovo. In **Montaggio** la base e i fori restano quelli del file: scegli solo come la piastrina si fissa alla guida d'onda.
- Il file di progetto contiene anche il file STEP, quindi si riapre senza cercarlo.

## 9. 🎛️ Laboratorio

Il Laboratorio è il posto dove si gioca con il feed: muovi le quote e vedi subito se il collegamento migliora o peggiora.

![Laboratorio: scenario d'uso e quote del feed]({IMG}/s09_lab.jpg)

### 9.1 Scenario d'uso

Apri **Scenario d'uso (parabola, ricevitore, cielo)**:

| Campo | Significato |
|---|---|
| **Obiettivo** | TX — massimo guadagno · RX — massimo G/T (segnali deboli) · EME — guadagno + G/T (eco proprie) |
| **Elevazione** | elevazione dell'antenna: conta per il rumore dal terreno e per l'atmosfera |
| **NF LNA (dB)** | cifra di rumore del preamplificatore |
| **Perdita linea feed→LNA/PA (dB)** | perdita di guida, relè e transizioni prima dell'LNA |
| **RMS superficie (mm)** | precisione della superficie della parabola (Ruze) |
| **Att. zenitale (dB)** | attenuazione atmosferica allo zenit; sopra i 200 GHz parte da 2 dB |

Lo scenario vale anche per i documenti di **📦 Output di progetto**.

### 9.2 Risultato rispetto al progetto di partenza

![Risultato della variante e temperatura di sistema]({IMG}/s10_lab_result.jpg)

Muovi i cursori in **Quote del feed**: mm-FeedLab ricalcola **Δ S/N**, efficienza, guadagno, **G/T**, temperatura d'antenna, S11 e taper al bordo, e li confronta con il progetto di partenza.

| Obiettivo | Δ S/N |
|---|---|
| TX | ΔG |
| RX | Δ(G/T) |
| EME | ΔG + Δ(G/T) (l'eco passa due volte dall'antenna) |

Sotto i valori trovi:

- la **perdita ohmica** del feed nel materiale scelto e il rumore che aggiunge;
- la **temperatura di sistema**: **Tsys = temperatura d'antenna attenuata dalle perdite + rumore delle perdite (feed + linea) + preamplificatore**, e G/T = G − 10·log10(Tsys). Esempio a 10 GHz: con NF 1 dB il preamplificatore aggiunge 75 K, con 2 dB 170 K; su una parabola fredda (antenna ~20–40 K) Tsys quasi raddoppia e il G/T scende di circa 2.5–3 dB. Ecco perché un buon LNA conta così tanto;
- **spillover**, **illuminazione**, **fase**, **polarizzazione**, **blocking** e posizione del **centro di fase**.

Il **lobo** (variante a tratto pieno, progetto tratteggiato) mostra i **punti a −10 dB** nei piani E e H e il **bordo della parabola**, con gli angoli nel sottotitolo (per esempio "−10 dB: 66.3° (E) / 71.3° (H) · parabola: 79.6°"). Il grafico **efficienza vs f/D** ha le tacche ogni 0.1 e una linea tratteggiata sulla tua parabola.

### 9.3 Consigli

![Consigli in parole semplici]({IMG}/s11_lab_advice.jpg)

**💡 Consigli** traduce i numeri in frasi: per esempio "il bordo è illuminato poco: un'apertura più piccola alza l'efficienza", oppure "S11 peggiora: torna verso il valore di progetto". **✅ Applica queste quote al progetto** copia la variante in Progetto feed (e quindi in disegno, STEP, openEMS…).

### 9.4 Sensibilità

![Sensibilità: cosa succede variando ogni quota]({IMG}/s12_lab_sens.jpg)

**🔬 Sensibilità** → **Calcola sensibilità (≈ 7 punti per quota)**: per ogni quota modificabile mm-FeedLab calcola come cambia il risultato (Δ S/N, S11) muovendola attorno al valore attuale. Le curve ripide indicano le quote critiche, quelle piatte le quote che puoi lavorare con tolleranze larghe.

### 9.5 Ottimizzazione automatica

![Ottimizzazione automatica]({IMG}/s13_lab_opt.jpg)

In **🤖 Ottimizzazione automatica** scegli le **Quote da ottimizzare**, il numero massimo di **valutazioni** e l'**S11 massimo** ammesso, poi premi **Ottimizza per: …** (l'obiettivo dello scenario). Alla fine vedi le quote ottime, il guadagno in Δ S/N e l'S11; **Applica l'ottimo al progetto** le porta in Progetto feed.

Quote ottimizzabili per tipo di feed:

| Feed | Quote |
|---|---|
| Guida circolare aperta | Ø guida, lunghezza |
| W2IMU dual-mode | Ø apertura B, lunghezza di fase C, semiangolo flare, Ø ingresso A |
| W2IMU, OE2IGL | Ø apertura B, lunghezza C, semiangolo flare, Ø ingresso A |
| Large W2IMU | Ø apertura B, lunghezza C, semiangolo flare |
| Skobelev · Pickett-Potter | Ø apertura, semiangolo flare, Ø dopo il gradino |
| Dual-Flare | Ø apertura, Ø cilindro di fasatura, lunghezza di fasatura, lunghezza cono 2, Ø dopo lo scalino, semiangolo cono 1, semiangolo cono 2 |

### 9.6 Tolleranze di lavorazione e resa

![Tolleranze di lavorazione: resa e quote critiche]({IMG}/s14_lab_tol.jpg)

| Campo | Significato |
|---|---|
| **Tolleranza di lavorazione ± (mm)** | la tolleranza dell'officina (proposta in base alla banda) |
| **Distribuzione delle quote** | Uniforme in ±t (prudente) · Normale, ±t = 3σ (CNC capace) |
| **Perdita ammessa (dB)** | quanto S/N sei disposto a perdere |
| **S11 massimo (dB)** | il peggiore S11 accettabile |
| **🎲 Analizza tolleranze (≈ 20 simulazioni rapide)** | Monte Carlo: mm-FeedLab costruisce tanti feed "come usciranno dall'officina" e li simula |

![Tolleranze: quote critiche e tolleranza che serve a ciascuna]({IMG}/s15_lab_tol2.jpg)

Il risultato dà la **resa** (quanti pezzi restano entro perdita e S11 ammessi), la perdita media, la dispersione, l'S11 peggiore e le **quote critiche**, con la tolleranza che serve a ciascuna. Poi:

- **📄 Usa queste tolleranze nel disegno PDF** aggiunge la tabella delle tolleranze critiche al disegno del feed (§15);
- **🛡️ Ottimizzazione robusta** cerca quote che restano buone *entro le tolleranze* (massimizza media − k·σ invece del solo valore nominale); **Applica il progetto robusto** le porta in Progetto feed.

### 9.7 📏 Tolleranze in banda millimetrica: feed + piastrina + flangia (122, 134 e 241 GHz)

![Tolleranze in banda millimetrica: impostazioni]({IMG}/mm_lab_mmtol.jpg)

A 122, 134 e 241 GHz il Laboratorio ha una sezione in più. Qui pochi micrometri contano, e non solo nel feed: anche la piastrina e la flangia della guida spostano l'adattamento. mm-FeedLab costruisce tanti pezzi «come usciranno dall'officina» e guarda l'insieme **guida → piastrina → feed**.

| Campo | Significato |
|---|---|
| **Tolleranza di lavorazione ± (µm)** | la tolleranza dell'officina in micrometri (proposta: 10 µm a 122/134 GHz, 5 µm a 241 GHz) |
| **Distribuzione delle quote** | Uniforme in ±t (prudente) · Normale, ±t = 3σ (CNC capace) |
| **Allineamento della flangia** | **UG-387 con spine standard** (gioco tipico 71 µm, Kerr) · **UG-387 al limite delle tolleranze MIL** (152 µm) · **IEEE 1785.2 con spine di precisione** (≈ 25 µm, valore indicativo: il limite esatto è nella norma) |
| **Spostamento massimo della flangia (µm)** | quanto la guida può spostarsi rispetto alla piastrina, in qualsiasi direzione |
| **S11 nominale dell'insieme (dB)** | l'S11 della piastrina ottimizzata insieme al feed (openEMS, §14.2); la sua fase non è nota e nel Monte Carlo è casuale |
| **Perdita di guadagno ammessa (dB)** e **S11 massimo** | i limiti per dire che un pezzo è buono |
| **🎲 Analizza feed + piastrina + flangia** | lancia il Monte Carlo |

![Tolleranze in banda millimetrica: risultato]({IMG}/mm_lab_mmtol2.jpg)

Il risultato dà la **resa** (pezzi con S11 e guadagno entro i limiti), l'**S11 tipico** (50 % dei pezzi) e **peggiore** (95 %), il **guadagno** dal 5 al 95 % con la perdita di disadattamento, e la tabella **Chi pesa di più sull'S11**: quote del feed (profilo della guida circolare), quote della piastrina (a, b, raggio, profondità di ogni gradino) e spostamento della flangia, ognuna con la riflessione che aggiunge nel 95 % dei pezzi. Così sai dove serve davvero la precisione: spesso non è il feed ma le spine della flangia.

**Il disallineamento della flangia.** Il return loss dello spostamento è calcolato con il mode matching dell'unione sfalsata di due guide rettangolari (modi TE e TM). Verificato con Kerr (ISSTT 2009): 71 µm in WR-3 a 330 GHz danno 18.4 dB (Kerr 19 dB), in WR-10 a 110 GHz 37 dB (Kerr 37 dB).

**Limiti.** La piastrina è descritta da un modello a linee calibrato sul progetto nominale: vale per le variazioni, non per l'S11 assoluto, che viene da openEMS. Lo spostamento tra piastrina e feed non è nel modello: lo tengono le spine.

## 10. 📈 Simulazione & S11

![Simulazione rapida: S11 e contenuto modale]({IMG}/s16_sim.jpg)

Tutti i termini di questa scheda (S11, ROS, taper, spillover, centro di fase, HPBW, G/T…) sono spiegati nel riquadro **📖 Glossario** sotto il titolo, con le figure, e nel §2.10.

### 10.1 Comandi

| Comando | Significato |
|---|---|
| **Banda di analisi ± %** | ampiezza della scansione attorno alla frequenza di lavoro (1–20 %, predefinita 6 %) |
| **Punti in frequenza** | 5–41 (predefiniti 15) |
| **Modi (precisione)** | 8, 12, 16 o 24 modi nel mode matching: più modi = più precisione, più tempo |

### 10.2 S11 e modi

- **S11 ingresso TE11 (stima mode-matching)** sulla banda, con la linea alla frequenza di lavoro; sotto, S11 e return loss alla frequenza di lavoro e il tempo di calcolo. La transizione dalla WR non è inclusa: è la piastrina λ/4 (§14).
- **Contenuto modale all'apertura** rispetto al TE11: TE11, TM11, TE12… Per Pickett-Potter e Skobelev mm-FeedLab confronta il rapporto TM11/TE11 in potenza con il 15 % indicato da WA6KBL.

### 10.3 Lobo ed efficienza

![Lobo del feed con i punti a −10 dB e il bordo della parabola]({IMG}/s17_sim_pattern.jpg)

Il **lobo del feed** mostra i piani E e H, i **punti a −10 dB** (rombi) e il **bordo della parabola** (linea verde tratteggiata), con "−10 dB: …° (E) / …° (H) · parabola: …°" sotto il titolo. Se l'angolo a −10 dB è vicino all'apertura della parabola, il taper al bordo è circa 10 dB più la perdita di spazio.

Se hai caricato un risultato openEMS (§16.5), la casella **Usa il pattern full-wave openEMS caricato** sostituisce il lobo rapido con quello full-wave in tutti i calcoli della scheda.

![Efficienza della parabola vs f/D, centro di fase, G/T]({IMG}/s18_sim_eff.jpg)

| Risultato | Significato |
|---|---|
| **Efficienza della parabola vs f/D** | totale, spillover, illuminazione, fase, cross-pol; tacche ogni 0.1; linea tratteggiata = la tua parabola |
| **η sulla tua parabola** | efficienza alla f/D reale |
| **Taper al bordo** | dal lobo calcolato |
| **f/D ottimo del feed** | con l'efficienza che darebbe |
| **Centro di fase** | posizione rispetto all'apertura: è il punto da mettere nel fuoco |
| **HPBW della parabola, HPBW E/H, primo lobo laterale** | dall'illuminazione di questo feed |
| **Guadagno teorico** | e "reale ≈", 13 punti di efficienza sotto, come nelle parabole vere |

Sotto c'è il riquadro **🛰️ Sistema parabola + feed** (§10.5).

### 10.4 Feed con choke, anelli e scanalature

Per i feed con anelli o choke coassiali (**VE4MA / Super-VE4MA**, **Chaparral**) e con scanalature (**Axial Corrugated**) la simulazione rapida non è disponibile: la scheda lo dice e mostra i dati della regola di progetto. La classifica della Procedura guidata usa l'efficienza pubblicata dall'autore. Per questi feed fa fede **openEMS** (§16): la pagina di validazione (§23) mostra che i modelli rapidi provati li sottostimano di 13–14 punti.

### 10.5 🛰️ Sistema parabola + feed: perdite reali, efficienza e G/T

![Sistema parabola + feed: fattori dell'efficienza, guadagno, T antenna e G/T]({IMG}/mm_sim_system.jpg)

Questo riquadro mette insieme tutto quello che sta tra il cielo e il preamplificatore e dà il **G/T** del sistema reale, non del feed ideale.

| Campo | Significato |
|---|---|
| **Configurazione** | **Prime focus**, **Offset** o **Cassegrain** (il feed guarda il subriflettore; l'f/D della parabola va inteso come f/D equivalente visto dal feed) |
| **Finitura interna** | Come da materiale · Lucidato a specchio (Ra 0.05 µm) · Lucidato (Ra 0.2) · Tornito fine (Ra 0.4) · Ra 0.8 µm (chiesta al servizio CNC) · Fresato di serie (Ra 1.6) · Fresato grezzo (Ra 3.2) · Stampa 3D metallizzata (Ra 6). Alle onde millimetriche pesa quanto il materiale |
| **Spessore placcatura (µm)** | solo per i materiali argentati o dorati: sotto 3 δ la corrente arriva nel metallo sotto, e mm-FeedLab lo dice |
| **Temperatura di feed e guida (°C)** | per il rumore delle perdite |
| **Guida verso il preamplificatore** e **Lunghezza guida (mm)** | il tratto di WR tra la flangia del feed e il preamplificatore (WR-4 e WR-3 compresi) |
| **Errore superficie parabola RMS (mm)** | perdita di Ruze; il valore di partenza è λ/30: misura la tua parabola |
| **S11 del feed (dB)** | dalla simulazione rapida; metti quello di openEMS o misurato se lo hai |
| **Elevazione**, **NF ricevitore**, **Attenuazione zenitale atmosfera** | l'attenuazione parte da un valore indicativo per banda (livello del mare, 7.5 g/m³ di vapore, ITU-R P.676): cresce molto con l'umidità sopra i 100 GHz |
| **Blocco del feed** / **Diametro subriflettore** | il blocco della prime focus viene dal feed; nel Cassegrain scrivi il diametro del subriflettore; sull'offset è zero |

Il risultato è una tabella dei **fattori** (illuminazione, spillover, fase, cross-pol, blocco, superficie, perdite ohmiche di feed e guida, disadattamento) in % e in dB, con il totale, e accanto **η del sistema**, **guadagno**, **T antenna al preamplificatore** e **G/T**. Una riga spiega da dove viene la Tsys (cielo, lobo, perdite, ricevitore) e un'altra le perdite reali: feed e guida rispetto al metallo liscio, profondità di penetrazione δ, rugosità Rq e di quanto la rugosità moltiplica le perdite (al massimo 2 volte, modello di Hammerstad). **Confronto delle finiture interne** mostra le stesse perdite, il rumore aggiunto e il G/T per tutte le finiture: è il modo più rapido per decidere se vale la pena lucidare l'interno o argentarlo.

**W2IMU su una prime focus profonda.** Se la parabola chiede un'apertura più piccola di quella che il W2IMU può avere (f/D 0.38, per esempio), mm-FeedLab usa l'apertura minima (1.22 λ) e un avviso giallo consiglia un altro feed.

### 10.6 📡 Scan della parabola reale

Alle onde millimetriche la superficie della parabola conta quanto il feed. Su tutte le bande, in cima al riquadro **🛰️ Sistema parabola + feed** c'è la parte facoltativa **📡 Scan della parabola reale**: importi la scansione 3D della tua parabola e mm-FeedLab la confronta con il paraboloide ideale. Senza scan il riquadro resta come prima.

- **Importa lo scan della parabola**: STL (binario o ASCII), PLY (ASCII o binario), OBJ, oppure testo XYZ/CSV/TXT/ASC/PTS con x y z su ogni riga (va bene anche il «;» con la virgola decimale).
- **Unità del file**: mm, cm, m o inch; mm-FeedLab propone quella più probabile.
- **Togli il rumore dello scanner (media su celle di N mm)**: media i punti su celle di circa D/60.
- **Scala dei colori** in µm o mm e **Esagera le imperfezioni nel disegno** (forma vera, da ×10 a ×1000): cambiano solo la vista.
- **Usa lo scan nel sistema parabola + feed**: D, f/D ed errore RMS dello scan entrano nel bilancio di efficienza, guadagno e G/T (§10.5) al posto dei dati del catalogo.

**Risultati.** Diametro (proiettato), fuoco f, f/D (per le offset l'f/D equivalente), **errore RMS** (a mezzo cammino, come lo usa Ruze), la perdita **Ruze @ f GHz** in dB e il picco. Il riquadro **📍 Dove mettere il feed** dà il fuoco nelle coordinate dello scan, le distanze dal vertice e dai bordi e, per le offset, l'inclinazione del feed.

**Il 3D colorato** si ruota con il mouse: la superficie è colorata con l'errore lungo la normale rispetto al paraboloide ideale (rosso verso il fuoco, blu dietro), con la barra dei colori in µm o mm, il fuoco e l'asse disegnati. Sotto, la tabella **Zone che pesano di più sulla perdita di Ruze** divide la parabola in centro, zona intermedia e bordo, ciascuna nelle quattro direzioni +x, +y, −x, −y (per le offset +x è il bordo lontano dall'asse), con area %, RMS, media e quota della perdita in % e dB: dice dove conviene correggere la superficie.

Lo scan non fa una simulazione feed + parabola: misura la superficie e ne calcola l'effetto con Ruze.

## 11. 🌐 Lobo 3D

![Lobo di irradiazione 3D del feed]({IMG}/s19_lobe3d.jpg)

Il **lobo di irradiazione 3D** del feed, normalizzato, colorato in dB. Il cursore **Dinamica (dB)** (da −60 a −15, predefinito −35) sceglie il livello più basso mostrato: con −20 vedi la forma del lobo principale, con −50 anche i lobi laterali e posteriori. Assi: x = piano E, y = piano H, z = verso il riflettore. Lo ruoti trascinando col mouse, in ogni direzione; ingrandisci e salvi l'immagine coi pulsanti della barra del grafico (icona della fotocamera per salvare). La rotella scorre la pagina. Serve aver aperto prima la scheda Simulazione & S11.

**Viste 3D.** Tutte le viste 3D di mm-FeedLab usano una **proiezione ortografica**: niente effetto prospettico, le parti rotonde restano rotonde e le proporzioni sono quelle vere. All'apertura il pezzo intero occupa il 90% del riquadro.

## 12. 🧊 Modello 3D

![Modello 3D del feed con sezione a quarto]({IMG}/s20_model3d.jpg)

Il **solido reale** del feed, lo stesso dello STEP e dell'STL: profilo interno ed esterno, base circolare o quadrata con fori, filetti (al diametro di preforo) e lamature. Il colore segue il materiale. **Sezione a quarto (vedi l'interno)** toglie un quarto del pezzo per mostrare scalini, coni e scanalature. Asse z = 0 sulla flangia d'ingresso.

## 13. 🔩 Montaggio

Questa scheda decide **come si fissano il feed e la piastrina al tronchetto di guida d'onda esterno**: la flangia quadrata WR-42 (o WR-90, WR-75 a 10 GHz) del tuo relè o LNA, oppure da 47 GHz in su una flangia rotonda MIL: UG-383 per WR-22 e WR-19, UG-385/UG-387 da WR-15 fino a WR-4 e WR-3. La piastrina e la base del feed hanno sempre **lo stesso pattern di fori della flangia standard**, nella stessa posizione.

![Montaggio: schema, sezione del pacco e fori]({IMG}/s21_mount.jpg)

### 13.1 Viti e schema

**Viti**: **Pollici (UNC)** oppure **Metriche (M)**. Il predefinito è **Metriche (M)** con le flange quadrate (10 e 24 GHz) e **Pollici (UNC)** con le flange rotonde da 47 GHz; se lo cambi a mano, la tua scelta resta anche cambiando banda. Con le metriche mm-FeedLab propone la vite che passa nei fori standard della flangia: WR-42 M3, WR-28 e tutte le flange rotonde da 47 a 241 GHz M2.5 (una M3 non passa nei fori da 3.05 mm); a 10 GHz WR-90 M4 e WR-75 M3. I diametri dei fori restano quelli della flangia standard. Sotto il campo Ø compare la vite di riferimento, per esempio «Ø3.10 mm · foro passante per viti M2.5»; solo con le viti UNC anche i pollici: «Ø3.10 mm (0.122") · foro passante per viti 4-40 UNC». Tutte le altre misure dell'app restano in mm. Poi scegli lo **Schema di montaggio**: lo schema migliore per la tua flangia è segnato **— consigliato** e un riquadro verde spiega perché (flange quadrate: piastrina avvitata alla base; flange rotonde: viti della guida filettate nella base + pin).

| Schema | Come si monta | Cosa imposta mm-FeedLab |
|---|---|---|
| **Viti dal lato del feed** | le viti entrano dal lato del feed, testa nella lamatura della base, attraversano base e piastrina e si avvitano nella flangia della guida | fori passanti in base e piastrina (Ø della flangia arrotondato al decimo: WR-42 3.07 → 3.1), lamatura nella base |
| **Viti dal lato della guida** | le viti della guida attraversano flangia e piastrina e si avvitano nella base | fori filettati passanti nella base (24 GHz M3, 10 GHz M4…), passanti nella piastrina |
| **Piastrina avvitata alla base del feed con viti in lamatura (guida avvitata alla piastrina)** | la guida si avvita alla piastrina; 4 viti a brugola (WR-42: M2.5) nelle lamature della piastrina la fissano alla base | fori della flangia filettati M3 6H nella piastrina, 4 viti piastrina → feed sugli assi (WR-42: a 9.00 mm), fori filettati ciechi nel feed; ai punti della flangia la base resta **senza fori** (predefinito) oppure ha **fori passanti** di solo sfogo per la punta delle viti della guida |
| **Da 47 GHz: viti dal lato del feed + pin / viti della guida filettate nella base + pin** | flangia rotonda MIL; i pin della flangia allineano tutto | fori passanti o filettati (4-40 UNC, M2.5 con le metriche; anche M2, 3-48 o 2-56, con un avviso), fori per i pin in piastrina e base |
| **Nessun foro** | fissaggio a cura tua | niente |

![Schema con la piastrina avvitata alla base del feed]({IMG}/s22_mount_plate.jpg)

A destra, la **sezione** del pacco (flangia della guida esterna | piastrina | base del feed | feed) mostra dove sono viti, filetti e lamature, con le lunghezze delle viti. Ogni parte ha un **numero** spiegato nella legenda in alto a destra: 1 vite della flangia della guida (col nome, es. M3 o 4-40 UNC), foro passante (bianco intorno alla vite), foro filettato (righe del filetto), lamatura per la testa, pin di allineamento (argento), vite piastrina → feed (viola). Con «Nessun foro» lo schema dice «nessun foro: il fissaggio è a cura tua».

**Viti consigliate.** Sotto le opzioni, un riquadro blu elenca per ogni gruppo di viti la **lunghezza commerciale** più vicina che non va a fondo (ISO 4762 / ASME B18.3; viti piastrina → feed: regola 2 × spessore), per esempio «4 × M3×12» oppure «4 × 4-40 UNC × 5/16" (7.9 mm)». Se nessuna lunghezza commerciale va bene esatta, mm-FeedLab propone la successiva con una o due **rondelle piane** sotto la testa (ISO 7089 / SAE), la disegna nel 3D e la riporta nel controllo (§13.5): una rondella tra i controlli fatti, due come avviso giallo. A 47 GHz con viti metriche, quando per la base del feed serve una M2.5 con due rondelle, il controllo propone anche lo schema con viti dal lato del feed e il filetto M2 senza rondelle (per esempio M2 × 8 mm). Per calcolarle mm-FeedLab usa lo **Spessore della flangia della guida esterna (mm, misura la tua)**: misuralo sulla tua flangia. Il dettaglio 3D (§13.4) disegna le viti a quella lunghezza, e tooltip e colonna «Vite» della tabella dei fori mostrano la stessa misura.

Se cambi banda, piastrina e montaggio usano sempre la guida circolare del feed e la guida WR della banda scelta ora. Se una delle due guide è sotto il cutoff, l'errore dice quale, il suo cutoff e la misura minima, per esempio «24.048 GHz è sotto il cutoff della guida circolare del feed: Ø2.50 mm (0.098") ha il cutoff TE11 a 70.27 GHz. A 24.048 GHz serve un Ø di almeno 7.31 mm (0.288")».

Sotto le viste 3D di piastrina e feed c'è il **🔍 Dettaglio 3D dell'accoppiamento piastrina – feed** (§13.4).

### 13.2 Avanzate: ogni dettaglio

Apri **⚙️ Avanzate: fori, filetti, lamature, viti, piastrina**. Ogni schema conserva le sue impostazioni: puoi passare da uno all'altro senza perderle.

Le opzioni sono divise in **quattro schede**: **🕳️ Fori della base del feed**, **🔩 Viti guida → piastrina**, **🟣 Viti piastrina → feed** (con la flangia rotonda **📍 Pin di allineamento**) e **⬛ Piastrina: misure**. Sotto le scelte principali (fori della base, fori filettati o passanti nella piastrina, lamatura, testa delle viti) una fila di **piccole sezioni** mostra cosa cambia da un'opzione all'altra; quella in uso è incorniciata in verde con ✓.

![Menu avanzato: fori e filetti della base]({IMG}/s23_mount_adv.jpg)

| Campo | Predefinito | Limiti / note |
|---|---|---|
| **Filettatura dei fori nella base** | 10 GHz M4 (o M3), 24 GHz M3 (M2.5, M2); equivalenti UNC; MIL 4-40 | filettati per tutto lo spessore della base |
| **Ø fori nella base del feed** | foro della flangia arrotondato (WR-42 3.1) | dalla misura della vite + 0.1 al Ø più grande che lascia **1 mm di metallo** verso il bordo più vicino |
| **Lamatura per la testa della vite (lato tromba della base)** | attiva con "viti dal lato del feed" | diametro e profondità modificabili (M3: 6.5 × 3.1); la base si ispessisce fino a lamatura + 1.5 mm |
| **Fori della flangia filettati nella piastrina** | attivi con lo schema "piastrina avvitata alla base" | filetto 6H: la guida si avvita alla piastrina |
| **Ø fori della flangia nella piastrina** | come la base | regola del millimetro di metallo |
| **4 viti piastrina → feed (nei 4 punti liberi)** | attive con lo schema "piastrina avvitata alla base" | 24 GHz M2.5 o M2, 10 GHz M3 o M4; lunghezza = 2 × spessore della piastrina |
| **Testa delle viti** | **Automatica: a brugola; su piastrine sottili M2 a testa cilindrica Phillips** | a 24 GHz, se sotto la lamatura a brugola resterebbe meno di 1 mm, usa viti M2 (2-56 UNC) a testa cilindrica Phillips ISO 7045, Ø4.0 × 1.6 mm, in una lamatura Ø4.4 × 1.7 mm; a mano: A brugola con lamatura (ISO 4762), Testa cilindrica Phillips con lamatura (ISO 7045; la M2.5 con un avviso), Testa piana Phillips svasata (ISO 7046) |
| **Lamatura delle viti nella piastrina: diametro / profondità** | standard per la testa (M2.5: 5.5 × 2.5) | modificabili |
| **Vite della guida (metrica o in pollici)** (scheda Viti guida → piastrina) | la vite standard della flangia (es. «M3 — standard della flangia WR-42») | tutte le viti metriche e UNC, qualunque sia la scelta Metriche/Pollici; avviso giallo se non passa nei fori della flangia, se il gioco è minimo o se è più piccola della standard; fori, viti consigliate, 3D, PDF e fattibilità seguono la scelta |
| **Fori per i pin di allineamento** | attivi con le flange MIL | passanti nella piastrina; nella base un foro cieco solo dove arriva il pin, che sporge 2,54 mm come i pin veri |
| **Misura esterna della piastrina (mm, vuoto = automatica)** | come la flangia, più grande se le viti della piastrina lo richiedono (WR-42 + M2.5: 25.5 mm) | puoi scrivere la tua (per esempio 27.86) |
| **Raggio angoli esterni (mm)** | 2 mm (piastrine quadrate) | |
| **Spessore della piastrina (mm, vuoto = λ/4 calcolato)** | il λ/4 calcolato | cambia **solo se lo imposti tu**; un corpo più spesso ha una tasca sul lato feed |
| **Fori della base del feed ai punti della flangia** (schema «piastrina avvitata alla base») | Nessun foro (le viti della guida finiscono nella piastrina) | oppure **Fori passanti** (solo sfogo per la punta delle viti della guida); 3D, tabella, PDF e STEP seguono la scelta |
| **Spessore della flangia della guida esterna (mm, misura la tua)** | spessore della flangia standard | serve per le viti consigliate |

![Menu avanzato: viti della piastrina, misura e spessore]({IMG}/s24_mount_adv2.jpg)

### 13.3 3D in tempo reale e avvisi

![Piastrina e feed con la base forata in 3D]({IMG}/s25_mount_3d.jpg)

Sotto, la **piastrina** e il **feed con la base forata** in 3D **si aggiornano a ogni modifica**, con misura e spessore della piastrina e spessore della base. mm-FeedLab controlla anche il montaggio e avvisa, per esempio:

- "le teste delle viti toccano il corpo del feed" → allunga la guida d'ingresso o usa le viti dal lato della guida; quando le teste dal lato feed finirebbero dentro la tromba (per esempio un WR-12), mm-FeedLab **restringe l'esterno del feed** sopra la base e lo scrive («esterno del feed ristretto sopra la base per lasciare libere le teste delle viti (interno invariato): Ø… × … mm»); se non resta parete avvisa che lo schema non si può montare;
- "lamatura profonda": se la lamatura delle viti piastrina → feed arriva al 70% dello spessore della piastrina (a 24 GHz, dove i feed sono leggeri, quando sotto la testa resta meno di 1 mm) mm-FeedLab suggerisce la testa piana svasata;
- "la svasatura del feed sovrasta le viti: serve una chiave a brugola a L";
- "base quadrata allargata per tenere fori e lamature all'interno".

**Fori al passaggio del cursore.** Passando il cursore su un foro della piastrina o del feed compare un riquadro con il tipo di foro (**Foro della flangia della guida**, **Foro di fissaggio piastrina → feed**, **Foro del pin di allineamento**), il diametro, la vite e la lamatura o svasatura, per esempio «Ø 3.2 mm passante · vite M3 · lamatura Ø 6.5 mm, profondità 3.1 mm». I **fori filettati** sono disegnati col filetto vero, colorati come nel dettaglio (arancione = flangia della guida, magenta = piastrina → feed), e il riquadro dice filetto, passo, preforo e profondità: «Filettato M3, passo 0.5 mm» oppure «Filettato 4-40 UNC, passo 40 filetti per pollice (0.635 mm)». Le misure sono in mm; con le viti UNC anche in pollici tra parentesi. La vista del feed mostra il feed intero, girato con la base forata verso l'alto. Sopra questi 3D la **rotella del mouse scorre la pagina** e non zooma: trascinando, la vista ruota liberamente in ogni direzione, anche oltre i poli; lo zoom si fa coi pulsanti 🔍+ / 🔍− della barra del grafico; 🏠 torna al pezzo intero.

### 13.4 🔍 Dettaglio 3D dell'accoppiamento piastrina – feed

![Dettaglio 3D: flangia, piastrina e base del feed tagliate attraverso i fori]({IMG}/s45_mount_detail.jpg)

Sotto le viste 3D, mm-FeedLab monta **flangia della guida esterna, piastrina e base del feed** e li **taglia attraverso i fori**, così si vede dentro il pacco come in una sezione d'officina. Le **filettature** dei fori e delle viti sono disegnate **col passo vero**:

- in **arancione** (viti **grigie**) i filetti delle viti che fissano feed e piastrina alla **guida d'onda esterna**;
- in **magenta** (viti **viola**) quelli delle viti che tengono la **piastrina sul feed**;
- gli **assi tratteggiati** dei fori attraversano tutti i pezzi: se un foro non coincide si vede subito.

| Comando | Cosa fa |
|---|---|
| **Sezione** | **Spaccato: fori della flangia + viti piastrina → feed o pin** (due tagli insieme), **Sezione attraverso i fori della flangia**, **Sezione attraverso le viti piastrina → feed o i pin**, oppure **Nessuna sezione (pezzi interi)** |
| **Viti e pin** | mostra o nasconde viti e pin; spenti si vedono le filettature interne dei fori |
| **Flangia della guida** | mostra o nasconde la flangia della guida esterna |
| **Pezzi separati (esploso, mm)** | 0–20 mm: allontana i pezzi lungo l'asse |
| **Punto di vista** | **Dall'alto** oppure **Da sotto (lato guida: lamature della piastrina)** |
| **Pezzi trasparenti** | acceso di default: flangia della guida, piastrina e base del feed diventano semitrasparenti, viti, filetti e pin restano pieni con i colori della legenda (pin argento) |

Le viste sono due, affiancate: a sinistra lo **Spaccato**, a destra **Feed + piastrina montati, interi**, il feed completo montato su piastrina e flangia della guida, non sezionato. Hanno la stessa direzione di vista e la stessa altezza, ognuna al 90% del suo riquadro; i comandi valgono per entrambe, la trasparenza solo per lo spaccato. Il tratto di feed sopra la base e quello di guida sotto la flangia sono più lunghi, così il montaggio si legge meglio.

![Vista da sotto, lato guida: le lamature della piastrina]({IMG}/s46_mount_detail_below.jpg)

La vista **Da sotto (lato guida)** guarda il pacco dal lato della guida WR: si vedono le **lamature** della piastrina e le teste delle viti. La piastrina è montata come nel disegno, con **lamature e apertura λ/4 dal lato della guida**; viti e filetti non sfarfallano più quando si ruota la vista, e tutte le viste 3D partono con la camera più lontana (nell'esploso ancora di più), così il pezzo si vede intero. In ogni caso la vista si ruota trascinando col mouse; la rotella scorre la pagina; zoom coi pulsanti 🔍+ / 🔍− della barra del grafico.

![Controllo dei fori: flangia, piastrina e base del feed confrontate foro per foro]({IMG}/s47_mount_holes.jpg)

Sotto, la **tabella dei fori** confronta flangia, piastrina e base **foro per foro**: posizione, tipo di foro, vite ed esito. Se tutto torna compare "I *n* fori coincidono in flangia della guida, piastrina e base del feed (scarto massimo … mm) e ogni vite passa nei fori passanti"; altrimenti **Fori da controllare** con il motivo (foro mancante in un pezzo, foro passante troppo stretto per la vite). Con uno schema senza fori la tabella non compare.

### 13.5 🛠️ Fattibilità meccanica: pronto per la produzione? 

![Controllo «pronto per la produzione» con l'esito di ogni voce]({IMG}/s53_mount_check.jpg)

Il controllo è in cima alla scheda **📦 Output di progetto** (§17.1). Il pulsante **🛠️ Verifica la fattibilità meccanica** apre il riquadro **🛠️ Fattibilità meccanica: pronto per la produzione?**: una volta aperto segue ogni modifica, finché non premi **Nascondi**. Il riquadro riassume in un colpo d'occhio se piastrina e feed si possono mandare in officina così come sono. Lo stesso controllo è in una pagina in più del **PDF del montaggio**.

- **Verde, «Pronto per la produzione»**: tutte le voci sono a posto.
- **Giallo, «Si può produrre, con avvisi»**: si può costruire, ma c'è qualcosa da guardare.
- **Rosso, «Non ancora pronto»**: almeno un problema impedisce il montaggio; per ognuno mm-FeedLab dice come correggerlo.

| Voce | Cosa verifica | Soglia |
|---|---|---|
| Fori allineati | ogni foro coincide in flangia della guida, piastrina e base del feed | scarto ≤ 0.01 mm |
| Fori passanti | ogni passante è più largo della sua vite | gioco ≥ 0.05 mm |
| Filetti e prefori | filetto e preforo coerenti con la vite scelta | — |
| Lunghezza delle viti | esiste una lunghezza commerciale con filetto in presa ≥ 1 × d e la punta non esce | — |
| Fori ciechi | sotto il fondo di un foro cieco resta metallo | ≥ 0.8 mm |
| Teste delle viti | le teste stanno nella lamatura e lontane dal corpo del feed | — |
| Pareti minime | metallo tra foro e bordo e tra due fori | ≥ 0.8 mm dal bordo, ≥ 0.6 mm tra fori |
| Lamature | profondità della lamatura rispetto allo spessore della piastrina | < 70 % (a 24 GHz: almeno 1 mm sotto la testa) |
| Interno RF | i fori non toccano l'apertura WR né la guida circolare | ≥ 0.6 mm dall'apertura WR, ≥ 0.8 mm dalla guida circolare |

Ogni voce dice anche cosa ha misurato: in mm, con i pollici tra parentesi quando le viti sono UNC.

### 13.6 💶 Quanto costa farlo? STIMA del prezzo e preventivo 

Il riquadro è in fondo alla scheda **📦 Output di progetto**, sotto i documenti; compare dopo aver scelto la guida d'onda nella barra laterale. Stima quanto costa far lavorare **feed** e **piastrina λ/4**. La stima è calcolata da mm-FeedLab sul modello 3D (volume, superfici, fori, materiale e tolleranza generale del disegno), senza collegarsi a nessun servizio. La tabella dà una sola cifra indicativa per ogni pezzo e il **totale feed + piastrina**, per **Asia**, **Europa** e **USA**, con **1 pezzo** e **10 pezzi (cad.)**.

> **È solo una STIMA**, non un preventivo: il prezzo vero lo dà l'officina quando carichi il pacchetto. IVA e spedizione escluse.

Con tolleranze strette (±0.02 mm o meno) mm-FeedLab ricorda di scriverle nella richiesta e di controllare che il preventivo le confermi; argentatura o doratura sono stimate a parte. Per i pezzi stampati in 3D non c'è stima: scegli un metallo nella barra laterale.

**📦 Prepara il pacchetto (STEP + PDF)** crea uno ZIP con gli STEP di feed e piastrina per tutta la lavorazione e i due PDF per i fori filettati; poi **⬇️ Scarica il pacchetto (ZIP)**. Se cambi il progetto, il pacchetto va preparato di nuovo. Il riquadro **🌍 Officine CNC online** elenca servizi online, divisi per zona, dove carichi i file e il prezzo compare sul sito. mm-FeedLab non invia nessun file e non ha accordi commerciali con questi servizi.

### 13.7 🖨️ Anello porta LNB (feed tondi a 10 e 24 GHz)

La scheda **🖨️ Anello porta LNB** (prima di ℹ️ Credits) disegna un anello adattatore stampato in 3D che si chiude attorno al collo del feed, così il feed si fissa nel porta LNB della parabola come un normale LNB. La scheda c'è solo a **10 e 24 GHz**: da 47 GHz in su è nascosta. Funziona con i feed a collo tondo; con le trombe rettangolari o diagonali dice che serve un collo tondo.

![La scheda 🖨️ Anello porta LNB con diametro esterno, altezza e viti di chiusura]({IMG}/s54_lnb_ring.jpg)

- In alto mm-FeedLab mostra il **diametro del collo** e il tratto libero più lungo (lontano dai connettori).
- **Diametro esterno dell'anello (mm)**: quello del collare del porta LNB, **40 mm** nelle parabole satellitari (Ku); misuralo col calibro se il tuo è diverso. **Altezza dell'anello (mm)**: quanto è lungo il collare lungo il feed, di solito 20–30 mm (default 25 mm). Il **diametro interno** è il collo del feed e non si imposta.
- L'anello è **apribile**: due metà che si chiudono sul collo con **2 viti a brugola** (ISO 4762) e **2 dadi** (ISO 4032), una per lato; tra le metà resta una fessura, e stringendo le viti l'anello serra il collo. Se la parete è sottile per il dado, la vite si avvita direttamente nella plastica; se è troppo sottile per le viti, le due metà sono lisce e le tiene chiuse il morsetto del porta LNB.
- Se il collo libero è più corto dell'anello, mm-FeedLab dice **di quanti mm allungare il collo** del feed (guida d'ingresso, scheda 📐 Progetto feed).
- Il **3D** mostra l'anello sul collo, anche aperto (**Mostra l'anello aperto**). Sulla parabola lo fai scorrere lungo il collo finché il centro di fase del feed è nel fuoco.

![L'anello sul collo del feed in 3D]({IMG}/s55_lnb_ring_3d.jpg)

- **🧊 Genera STEP** (le due metà chiuse, per il CAD) e **🖨️ Genera STL** (le due metà distese sul piatto, pronte per lo slicer, senza supporti), poi **Scarica .stp** / **Scarica .stl**.
- Il riquadro **🧵 Quale materiale: PETG, ABS o PLA?** spiega la scelta: per un anello all'aperto, al sole, si consiglia il **PETG**.

## 14. 🔲 Piastrina WR

![Piastrina: polarizzazione, gradini e piastrina ottimizzata insieme al feed]({IMG}/mm_plate.jpg)

La **piastrina** collega la guida circolare del feed alla guida rettangolare WR. Nella forma classica è una finestra rettangolare lunga un quarto d'onda (design guide OE2IGL, correzioni HB9PZK). L'orientamento della WR fissa la polarizzazione: il campo E è parallelo al lato corto *b*.

### 14.1 I campi

| Campo | Significato |
|---|---|
| **Polarizzazione** | Verticale / Orizzontale: ruota finestre e fori di 90° |
| **Ø guida circolare del feed** | diametro d'ingresso del feed, proposto dal progetto |
| **Raggio angoli apertura** | raggio della fresa negli angoli; mm-FeedLab compensa la larghezza (con R2.00 sulla WR-42 l'apertura è 9.50 × 6.21 mm). Non scende mai sotto la fresa più piccola della banda (§22.5) |
| **Versione ottimizzata (b e spessore corretti con openEMS)** | le correzioni della piastrina della formula; consigliata |
| **Numero di gradini** | **1** = la piastrina λ/4 classica; **2** o **3** = trasformatore a gradini (§14.3) |
| **Lavorazione** | con 2 gradini: **pezzo unico fresato dai due lati** oppure **due piastrine impilate**; con 3 gradini sempre tre piastrine impilate |
| **Usa la piastrina ottimizzata con il feed (openEMS)** | compare quando esiste un'ottimizzazione insieme al feed per questo feed, banda e guida (§14.2); acceso di serie |

**Risultati** con 1 gradino: apertura a × b, **spessore λ/4** con la sua tolleranza critica (WR-42: ±0.087 mm) e impedenza intermedia Z0. Con 2 o 3 gradini una tabella (§14.3). I fori vengono dalla scheda **Montaggio** (una nota ricorda lo schema scelto).

### 14.2 Piastrina ottimizzata insieme al feed (S11 totale)

La piastrina della formula è calcolata per un feed **perfettamente adattato**: adatta la WR a una guida circolare ideale. Ma dietro c'è il feed, che riflette per conto suo (S11 tipico da −15 a −25 dB), e quel riflesso resta tutto. mm-FeedLab tratta invece **piastrina e feed come un unico sistema**: openEMS simula guida WR + piastrina + feed, poi corregge la piastrina (apertura *a* e spessore, con 2 o 3 gradini *a* e profondità di ogni gradino) finché il riflesso della piastrina **compensa** quello del feed e l'**S11 totale** a f0 scende sotto **−40 dB**. Servono di solito da 5 a 7 simulazioni, al massimo 10. Il lobo e l'efficienza sulla parabola non cambiano: cambia solo l'adattamento visto dalla WR.

Come si fa:

1. Apri una volta la scheda 🔲 Piastrina WR, così la piastrina della formula è pronta.
2. In **🖥️ Full-wave openEMS → ② Nuova analisi** scegli **Tipo di analisi → Piastrina ottimizzata con il feed** e avvia (100 celle/λ; §16.3).
3. Quando ha finito, torna in 🔲 Piastrina WR: la casella **Usa la piastrina ottimizzata con il feed (openEMS)** è accesa e un riquadro verde dice, per esempio, «**Piastrina ottimizzata con il feed (openEMS, 100 celle/λ, 5 simulazioni):** S11 totale a 24.048 GHz **−46.4 dB** invece di −23.7 dB con la piastrina della formula (apertura a 11.049 → 9.761 mm, spessore 3.166 → 3.198 mm)».

Disegno PDF, STEP, file CNC, Monte Carlo (§9.7) e report usano da quel momento la piastrina ottimizzata. Spegnendo la casella torni alla piastrina della formula. Senza un'ottimizzazione la scheda ricorda dove lanciarla.

| Verifica openEMS a 100 celle/λ | Piastrina della formula | Piastrina ottimizzata insieme al feed |
|---|---|---|
| Pickett-Potter 24.048 GHz, WR-42 | S11 −23.7 dB | **−46.4 dB** |
| Skobelev 10.368 GHz, WR-90 | S11 −22.5 dB | **−42.2 dB** |
| VE4MA 10.368 GHz, WR-90 | S11 −15.4 dB | **−56.1 dB** |

Le verifiche sulle bande da 47 a 241 GHz sono nel file `fdtd/RISULTATI_piastrina_feed.md` del repository.

#### Piastrina corretta dall'S11 misurato

Costruita la piastrina, la misura dice quanto manca davvero. Nella scheda 🔲 Piastrina WR, sotto il riquadro verde, apri **📡 Correggi la piastrina con l'S11 misurato** (con 1 gradino, dopo l'ottimizzazione insieme al feed):

1. Monta il feed con la piastrina indicata e calibra il VNA sulla flangia WR.
2. Misura l'S11 complesso (modulo **e fase**) e salvalo in Touchstone .s1p (o .s2p).
3. Carica il file e scrivi apertura *a* e spessore della piastrina misurata: mm-FeedLab calcola la **nuova apertura** e il **nuovo spessore** che annullano l'S11 a f0, con la sensibilità trovata da openEMS nel calcolo piastrina + feed (servono almeno 3 simulazioni). Un grafico e una tabella confrontano misura e previsione a f0, ±0,5 % e ±2 %; una correzione grande viene limitata al 15 %.
4. **Usa questa piastrina (passaggio 1)**: disegno, STEP e file CNC usano la piastrina corretta, salvata nel progetto. Fresa, rimisura e ripeti: ogni passaggio corregge anche gli errori di lavorazione e di montaggio.

Un CSV o un file con i soli dB non basta: serve la fase.

### 14.3 Trasformatore a 1, 2 o 3 gradini

![Piastrina a 3 gradini: tabella dei gradini e finestre ingrandite]({IMG}/mm_plate_steps.jpg)

Con **2 o 3 gradini** la piastrina diventa un trasformatore: due o tre finestre rettangolari una dopo l'altra, ognuna lunga circa λg/4, dalla WR alla guida circolare del feed. Più gradini **allargano la banda** e rendono **ogni quota meno critica**: utile soprattutto a 122, 134 e 241 GHz, dove una profondità sbagliata di 10 µm pesa. Le impedenze seguono una scala binomiale dall'impedenza TE10 della WR a quella TE11 della guida circolare; con 1 gradino il risultato è la piastrina λ/4 di sempre. La piastrina mantiene la stessa posizione, lo stesso contorno della flangia, gli stessi fori e le stesse spine; la polarizzazione la decide l'orientamento delle finestre.

La tabella dei gradini dà per ognuno **a**, **b**, il raggio **R** degli angoli, la **profondità** con la sua tolleranza e il **lato** da cui si fresa (WR o feed) oppure la piastrina in cui sta. Sotto: lo spessore totale delle finestre e la fresa più piccola per la banda (per esempio «Ø0.2 mm (R0.10 negli angoli)» a 241 GHz).

| Gradini | Lavorazione | Come si fa |
|---|---|---|
| 1 | una piastrina | la finestra λ/4 classica |
| 2 | **pezzo unico fresato dai due lati** | gradino 1 fresato dal lato WR, gradino 2 dal lato feed: un solo pezzo, nessuna giunzione in più |
| 2 | **due piastrine impilate** | una finestra per piastrina, centrate sulle spine della flangia |
| 3 | **tre piastrine impilate** | le finestre non stanno una dentro l'altra, quindi non si fresano a scalini da un lato solo: tre piastrine centrate sulle spine |

mm-FeedLab controlla che si possa lavorare: fresa minima per banda, profondità al massimo 4 volte il diametro della fresa, spessore minimo delle piastrine impilate, tolleranza delle profondità (±0.005 mm sopra i 200 GHz). Gli avvisi compaiono solo quando qualcosa non si può fare.

L'ottimizzazione insieme al feed (§14.2) funziona anche con i gradini: con *n* gradini openEMS cerca un S11 nullo in *n* frequenze su f0 ± 2 %, correggendo *a* e profondità di ogni gradino.

![Gradini in 3D: zona centrale della piastrina, ingrandita e aperta di un quarto]({IMG}/mm_plate_3d.jpg)

**Gradini in 3D.** Sotto la tabella, la vista **Finestre dei gradini, ingrandite** mostra le finestre una sull'altra (tratteggio grigio: Ø della guida circolare del feed; punteggiato blu: guida WR) e la vista 3D **Gradini in 3D** la zona centrale della piastrina, ingrandita e aperta di un quarto per vedere i gradini: in alto il lato WR, in basso il lato feed. Con le piastrine impilate il cursore **Esploso (mm)** le allontana (il pezzo unico resta intero). Accanto, la piastrina intera con in rosso la zona ingrandita.

### 14.4 Scalino di centraggio (da 47 GHz)

Con le flange tonde (da WR-22 a WR-3) sotto **Numero di gradini** c'è la casella **Scalino di centraggio lato guida (Ø… mm, risalto della flangia …)**: sul lato della guida la piastrina ha uno scalino tondo che entra nel risalto della flangia e la centra. Il diametro è fisso e lo dà la flangia: **12.70 mm** con la UG-383 (WR-22, WR-19), **9.53 mm** con la UG-385/387 e la IEEE 1785.2 (da WR-15 a WR-3). A 24 e 10 GHz, con le flange quadre, la casella non c'è.

Con la casella attiva compare **Altezza dello scalino (mm)**, da 0.05 a 5.00 mm a passi di 0.05 (0.50 di partenza).

- La finestra attraversa lo scalino: la sua lunghezza è **disco + scalino**, ed è quella che mm-FeedLab ottimizza insieme al feed (§14.2).
- Lo **Spessore della piastrina** del Montaggio (§13) diventa lo spessore del disco. Se il disco risulta troppo sottile (succede a 241 GHz) mm-FeedLab lo tiene allo spessore minimo per la banda e aggiunge la tasca sul lato feed.
- La didascalia riassume le misure: «Scalino di centraggio Ø… × … mm sul lato della guida, disco … mm: finestra lunga … mm in tutto (disco + scalino).»
- Lo scalino compare nel 3D, nello STEP/STL, nel disegno PDF (cerchio viola e sezione), nel DXF per la fresa (layer `STEP_WR_SIDE`) e nel G-code, dove l'anello si fresa prima dei fori (§17.6).

### 14.5 Viste, PDF e STEP

![Vista frontale con i fori colorati per funzione e vista 3D]({IMG}/s27_plate_views.jpg)

La **vista frontale** colora i fori per funzione: **nero** = fori della flangia della guida, **magenta** = fissaggio della piastrina (lamatura o svasatura), **grigio** = pin di allineamento. Accanto, la piastrina in 3D.

- **📄 Disegno PDF piastrina**: disegno d'officina quotato con misura esterna e metà, posizione dei fori, apertura, raggi, richiami dei fori raggruppati per funzione (**FLANGIA GUIDA**, **FISSAGGIO PIASTRINA**, **PIN ALLINEAMENTO**) e tabella dei fori con coordinate e tolleranze. Con i gradini anche la **tabella dei gradini**, il **dettaglio delle finestre** e una **sezione lungo b**.
- **🧊 STEP piastrina**: il solido per CAD/CAM; con le piastrine impilate un solido per piastrina.

## 15. 📄 Disegno & STEP

![Disegno & STEP: PDF quotato, STEP, STL]({IMG}/s28_drawing.jpg)

### 15.1 Disegno e modelli

| Campo / pulsante | Significato |
|---|---|
| **Materiale** | scritto nel cartiglio (proposto: materiale scelto + "interno lucidato Ra ≤ …") |
| **Titolo** | titolo corto del disegno (es. "Dual-Flare 24 GHz") |
| **Tolleranza generale di lavorazione ±** | predefinita: il valore consigliato per la banda (§22.2); scritta nei PDF di feed e piastrina insieme alle tolleranze dei fori |
| **Nome dei file** | nome dei file scaricati, modificabile |
| **📄 Genera PDF** | disegno A4: sezione quotata, tabella delle quote (mm e λ), cartiglio; **foglio 2** = flangia forata; tabella delle tolleranze critiche se l'hai aggiunta dal Laboratorio (§9.6). Un'anteprima compare sotto i pulsanti |
| **🧊 Genera STEP** | solido per CAD/CAM (filetti al Ø di preforo) |
| **🖨️ Genera STL** | per la stampa 3D |
| **🧾 Parametri JSON** | tutte le quote e le impostazioni del feed |

Una riga verde conferma la **foratura della base** attiva ("Foratura della base attiva per la flangia WR-42 …: 4 fori nel PDF, nello STEP e nell'STL"); se la base è senza fori, un avviso rimanda alla scheda Montaggio.

**Tolleranze dei fori nei disegni:** filetti ISO 6H · fori per spine H7 (pin m6) · fori passanti +0.1/0 · lamature +0.2/0.

### 15.2 Script per simulatori full-wave (openEMS, CST)

![Script per openEMS e macro per CST]({IMG}/s29_scripts.jpg)

Per chi ha openEMS o CST Studio Suite su un altro PC: il feed progettato, da solo con porta guida d'onda TE11 oppure con piastrina λ/4 e guida WR con porta TE10, contorni aperti e monitor del campo lontano, pronto da simulare. Ogni ZIP contiene le istruzioni (LEGGIMI).

| Campo | Significato |
|---|---|
| **Banda ± %** | 2–25 %, predefinita 10 % |
| **Celle per λ** | densità della mesh nel feed; preimpostata per banda (§16.3) |
| **Frequenze del lobo** | 1, 3, 5 o 7 |
| **Stima openEMS** | milioni di celle, RAM e durata su un PC desktop tipico |
| **Includi piastrina λ/4 + guida WR (assieme completo)** | per lo script openEMS e per la macro CST: guida WR con flangia e porta TE10 sul fondo + piastrina + base + feed (§16.3); il LEGGIMI dice quale modello contiene |
| **Includi anche la parabola (solo CST, STEP e STL)** | facoltativa, spenta di default: la parabola prime focus della barra laterale, come pezzo a sé, con il fuoco nel centro di fase del feed (sul piano dell'apertura prima della simulazione). In CST è un componente separato: per simulare solo il feed lo escludi con un clic |
| **⬇️ Script openEMS (.zip)** | script Python autonomo (non serve mm-FeedLab): `python -u sim_<feed>.py`, poi carica `results.json` nella scheda 🖥️ Full-wave openEMS → ④ Risultati |
| **⬇️ Macro CST + STEP (.zip)** | macro VBA: in un progetto CST vuoto, *Home → Macros → Run Macro*. Costruisce il modello nella History List; il solutore lo avvii tu. Nello ZIP ci sono anche l'assieme in un solo file STEP (pezzi con nome: feed, piastrina, guida WR, porta, parabola), un file STL per pezzo nella cartella `stl/` (per FEKO e altri solutori a superfici) e `PORTA_PORT.txt` con le coordinate di porta, asse e pezzi |

**Coordinate dell'assieme.** Unità mm, asse del feed = z con l'apertura verso +z, faccia della base del feed a z = 0, piastrina da −T a 0, guida WR dietro. La porta è nel piano più basso del modello, normale +z, con il campo E lungo x (lato largo della guida lungo y); la polarizzazione verticale o orizzontale reale ruota solo tutto l'assieme attorno a z. Il contorno Zmin della macro è «open» (senza spazio aggiunto), così la porta resta sul bordo del dominio di calcolo. Per avere S11 alla flangia sposta il piano di riferimento della porta della distanza scritta in `PORTA_PORT.txt`: il modulo di S11 non cambia.

**Parabola in CST.** Con la parabola il dominio diventa enorme per il solutore nel tempo (centinaia di lunghezze d'onda d'aria): conviene il **solutore integrale** (*Integral Equation Solver*), che calcola solo le superfici metalliche. Con file grandi o con il solutore integrale i risultati possono scostarsi un po' da quelli del solutore nel tempo: controlla la mesh di superficie sul bordo della bocca del feed e nelle finestre della piastrina.

## 16. 🖥️ Full-wave openEMS

### 16.0 openEMS è facoltativo, ma consigliato: perché verificare il feed

**openEMS è facoltativo, ma consigliato.** Il programma funziona tutto anche senza: progetto, disegni, 3D e file di produzione vengono dal modello rapido. openEMS aggiunge la verifica del pezzo vero, ed è quella che conviene fare prima di costruire il feed.

**Il modello rapido** (mode matching) calcola un feed in pochi secondi: per questo serve a esplorare, confrontare i feed e scegliere le misure. Per essere così veloce semplifica il pezzo:

- pareti perfettamente conduttrici, coni rappresentati come una scala di piccoli gradini;
- bocca del feed trattata come l'ingresso in una guida molto più grande: bordi, spessore della parete e superficie esterna non ci sono;
- choke, anelli e coppe attorno alla bocca (VE4MA, Chaparral, coffee-can) sono solo approssimati;
- la transizione dalla guida rettangolare WR alla guida circolare (piastrina λ/4) non fa parte del modello.

**openEMS** è una simulazione elettromagnetica completa (FDTD) del pezzo così come verrà costruito, con la mesh a **100 celle per lunghezza d'onda**. Tiene conto di tutto quello che il modello rapido semplifica:

- le reattanze dei gradini e delle discontinuità, che spostano l'adattamento;
- i bordi della bocca, la parete esterna, i choke e la flangia;
- l'insieme **guida WR + piastrina λ/4 + feed** con la porta TE10 reale, cioè l'S11 che misurerai sul banco;
- il lobo e l'efficienza sulla parabola calcolati dal campo vero.

**Cosa cambia in pratica.** Una piastrina dimensionata con la formula adatta la WR a una guida circolare ideale, ma dietro c'è il feed, che riflette per conto suo. Ottimizzando la piastrina *insieme* al feed con openEMS l'S11 totale a f0 scende molto (esempi verificati a 100 celle/λ):

| Feed | Piastrina della formula | Piastrina ottimizzata col feed |
|---|---|---|
| Pickett-Potter 24 GHz, WR-42 | −23,7 dB | −46,4 dB |
| Skobelev 10 GHz, WR-90 | −22,5 dB | −42,2 dB |
| VE4MA 10 GHz, WR-90 | −15,4 dB | −56,1 dB |

Il lobo e l'efficienza non cambiano: cambia solo l'adattamento visto dalla guida. Al contrario, un modello semplificato della piastrina (linea di trasmissione) prometteva −80 dB e openEMS ha misurato −8,8 dB: per questo le misure finali si controllano sempre con openEMS.

**Quando usarlo.** Usa il modello rapido per scegliere il feed e le misure; poi verifica con openEMS il progetto finale, prima di farlo costruire. Una simulazione richiede da alcuni minuti ad alcune ore e gira in background; openEMS è gratuito e la scheda openEMS lo installa con la procedura guidata.

![Full-wave openEMS: installazione]({IMG}/s30_openems.jpg)

### 16.1 Le cinque sottoschede

| Sottoscheda | Cosa fa |
|---|---|
| **① Installazione openEMS** | installazione guidata, binding Python, controllo della versione |
| **② Nuova analisi** | simulazione singola, convergenza della mesh, sweep di un parametro |
| **③ Simulazioni** | simulazioni in corso e terminate |
| **④ Risultati** | analisi e confronto dei risultati |
| **⑤ Space mapping** | openEMS corregge il modello rapido |

### 16.2 ① Installazione openEMS

- **Stato**: "openEMS trovato in …" con versione e provenienza, e "Binding Python funzionanti: openEMS …, CSXCAD … · Python …". Se i binding non si importano, **Installa i binding Python in mm-FeedLab** installa le wheel incluse in openEMS.
- **Controllo della versione di Python.** Le wheel Python di openEMS esistono solo per certe versioni di Python a 64 bit. mm-FeedLab confronta il proprio Python con le wheel incluse e dice chiaramente cosa fare: Python troppo vecchio o troppo nuovo, a 32 bit, versione senza wheel, oppure tutto a posto; elenca anche i Python adatti già presenti sul PC. Così non si fanno installazioni inutili.
- **Procedura guidata di installazione** (Windows): **Cartella di installazione** (nella cartella utente, senza diritti di amministratore), sorgente **Scarica da GitHub** (con **🔎 Mostra l'ultima versione disponibile**), **Zip già scaricato** (percorso dello zip `openEMS_win…zip`) oppure **Cartella esistente** (**Usa questa cartella** con la cartella che contiene `openEMS.exe`). **Esegui la simulazione di prova al termine** verifica che tutto funzioni. **⬇️ Installa openEMS** avvia la procedura: barra di avanzamento, MB scaricati, **Dettagli** con il log, **Riprova** in caso di errore. mm-FeedLab imposta `OPENEMS_INSTALL_PATH` e i binding da solo.
- Su **Linux/macOS** installa openEMS dal gestore di pacchetti o compilalo, poi indica la cartella.
- **Nuove versioni**: una volta al giorno mm-FeedLab controlla se è uscita una versione di openEMS più recente e mostra il link per scaricarla. Se la versione installata è **troppo vecchia** (manca la porta in guida circolare `AddCircWaveGuidePort`) avvio e anteprima sono bloccati e **⬆️ Aggiorna openEMS all'ultima versione** la aggiorna con la procedura guidata.

### 16.3 ② Nuova analisi

![Nuova analisi: tipo, banda, mesh e stima]({IMG}/s31_openems_new.jpg)

In testa la riga con il **feed** che verrà simulato: tipo, frequenza, Ø di apertura e lunghezza, con le quote di Progetto feed e Laboratorio.

| Campo | Significato |
|---|---|
| **Tipo di analisi** | **Singola simulazione** · **Convergenza della mesh** (la stessa geometria a più densità di mesh) · **Sweep di un parametro** (una quota fatta variare: **Parametro**, **Da**, **A**, **Valori** 2–15) · **Piastrina ottimizzata con il feed** (guida WR + piastrina + feed come un unico sistema, §14.2) |
| **Banda ± %** | 2–25 %, predefinita 10 % |
| **Frequenze del lobo** | 1, 3, 5 o 7 frequenze per il campo lontano |
| **Fine simulazione (energia −dB)** | 30, 40, 50, 60 dB: più alto = più preciso e più lungo |
| **Thread CPU (0 = tutti)** | quanti core usare |
| **Celle per λ** | densità della mesh nel feed. Preimpostata per banda e mai sotto 100: **100 celle/λ da 24 a 241 GHz**, 150 a 10 GHz. Nella convergenza si scelgono più valori |
| **Sfera completa a f0** | direttività vera, potenza irradiata, verifica della simmetria |
| **Salva il campo E (ParaView)** | per vedere il campo con ParaView |
| **Aria attorno al feed (λ)** | 0.25–1 λ, predefinita 0.5 |
| **Etichetta (facoltativa)** | per esempio "DRI-FEED_v1": compare nel nome di ogni simulazione, con il tipo di analisi e le celle per λ |
| **Celle per λ in aria** | 10–60 o "come nel feed", predefinita 20: fuori dal feed la mesh si allarga gradualmente; le quote del feed restano a piena risoluzione, RAM e tempo scendono molto |
| **Gradazione mesh** | rapporto massimo tra celle vicine, 1.2–1.5 (predefinito 1.4): più basso = transizione più dolce, più celle |
| **Simmetria** | **modello intero** · **mezzo modello (parete PEC x = 0)** — stesso risultato entro 0.1 punti di efficienza, metà RAM e tempo · **quarto di modello (PEC + PMC, approssimato)** — un quarto di RAM e tempo, circa mezzo punto di differenza |
| **Includi piastrina λ/4 + guida WR (assieme completo)** | spenta di default: vedi sotto |

**Assieme completo: guida WR + piastrina + feed.** Con la casella **Includi piastrina λ/4 + guida WR (assieme completo)** openEMS simula tutto lo stack invece del solo feed: un tratto di **guida rettangolare WR** (per esempio WR-90) con la sua porta **TE10**, la **piastrina λ/4** progettata nella scheda 🔲 Piastrina WR (apertura con gli spigoli raggiati, più la tasca lato feed se la piastrina è più spessa), la **base del feed** e il **feed**. L'**S11** è quello visto dalla guida WR, come lo misureresti sul pezzo montato.

![Casella dell'assieme completo con i dati della piastrina]({IMG}/s48_openems_plate.jpg)

- La casella si attiva solo se la piastrina è progettata: basta aprire **una volta** la scheda 🔲 Piastrina WR. Accesa, sotto compaiono guida, apertura, spessore λ/4 e Ø della guida circolare della piastrina usata.
- Funziona con **modello intero, mezzo e quarto di modello**. Nel modello la guida è girata in modo che il campo E stia lungo x come nel feed; la polarizzazione verticale o orizzontale reale ruota solo tutto l'assieme.
- Il nome di ogni simulazione riporta **«WR-xx + λ/4»**, così in ③ Simulazioni e ④ Risultati si distingue dal feed da solo.
- La stessa opzione c'è negli **script openEMS** esportati (§15.2): il README dello zip dice quale modello contiene.
- La stessa opzione c'è nella **macro CST** esportata (§15.2). Il **simulatore rapido** (mode matching) resta con il solo feed.
- La funzione è nata da una richiesta di **Alex HB9DRI**.

**Piastrina ottimizzata con il feed.** Con questo tipo di analisi mm-FeedLab lancia una serie di simulazioni dell'assieme completo (di solito 5–7, al massimo 10): ognuna corregge la piastrina partendo dalla precedente (passi di Newton e di Broyden sull'S11 complesso a f0), finché l'S11 totale scende sotto −40 dB. Il nome delle simulazioni riporta «WR-xx + λ/4 ottimizzata con il feed». La piastrina trovata compare da sola nella scheda 🔲 Piastrina WR (§14.2).

**Piastrina da file STEP.** Per l'assieme completo la voce **Piastrina** offre **progettata da mm-FeedLab (scheda 🔲 Piastrina WR)** oppure **importata da file STEP**: con **Importa il file STEP della piastrina** confronti la tua piastrina con quella che mm-FeedLab dimensiona insieme al feed. mm-FeedLab ne legge finestra a × b, raggio e lunghezza (anche a più gradini) e segnala una spallatura o una finestra fuori centro.

**La mesh sulle bande millimetriche (da 40 GHz).** Pareti e flange hanno spessori meccanici fissi: a 241 GHz sono diverse λ di metallo pieno, che non serve riempire di celle. mm-FeedLab tiene **100 celle/λ nell'aria che il campo riempie** (tromba, bocca, choke) e allarga la mesh solo dentro le pareti piene, la flangia e il contorno della piastrina; le superfici restano sempre linee di griglia. Per esempio un Pickett-Potter a 241 GHz con WR-4 passa da 316 a 39 milioni di celle con lo stesso risultato. A 10 e 24 GHz la mesh fine resta su tutto il feed.

**Simulazioni lunghe che riprendono.** Una serie di simulazioni della piastrina ottimizzata può durare ore. Se si ferma (PC spento, limite di tempo di un server), le simulazioni già finite sono salvate e la serie riparte da lì, senza rifarle.

![Stima di celle, RAM e durata e avvio]({IMG}/s32_openems_new2.jpg)

La **tabella** sotto mostra per ogni simulazione **celle (M)**, **RAM** e **durata stimata**, e si aggiorna a ogni cambio. La stima dei tempi è **calibrata** sulle simulazioni già completate su quel PC. Le linee di griglia stanno sempre su ogni spigolo del feed: raggi e lunghezze sono esatti; con poche celle per λ si perde la forma delle scanalature e delle pareti inclinate. L'**anteprima della geometria** mostra il modello che openEMS vedrà (e, se qualcosa non va, l'errore e il log completo). Poi avvii la simulazione, oppure scarichi lo **script** per farla girare su un altro PC.
Accanto all'avvio c'è **➕ Aggiungi alla coda**: la variante non parte subito, va nella coda di ③ Simulazioni insieme alle altre che aggiungi, e la coda si avvia poi subito o a un'ora scelta (§16.4).

### 16.4 ③ Simulazioni

Elenco delle simulazioni con stato (in coda, in corso, completata, errore, ferma, interrotta), avanzamento e ultime righe del log. Per ognuna: **⏹️ Ferma** (chiede conferma), **📂 Apri cartella**, **🗑️ Elimina**, **📊 Vedi i risultati**. Mentre una simulazione gira o aspetta in coda, in cima a ② e ③ una barra la mostra con il suo **⏹️ Ferma**, e il menu **Banda** della barra laterale (con «Altra frequenza» e «Riparti dalla procedura guidata») è bloccato: la frequenza non si cambia a metà simulazione; si sblocca da solo quando la simulazione finisce. Dopo un aggiornamento di openEMS i suoi binding Python vengono rimessi a posto da soli, una volta per sessione. **🔄 Aggiorna lo stato** rilegge tutto; una simulazione viene detta "interrotta" solo se il suo log è fermo da almeno 3 minuti.

**Coda di simulazioni.** In **② Nuova analisi** il pulsante **➕ Aggiungi alla coda** non avvia la simulazione: la mette nella coda, con un nome breve (V1, V2…). Cambi feed, quote o impostazioni e aggiungi ancora. In cima a ③ compare **📋 Coda da avviare** con le varianti in ordine: le frecce **↑** e **↓** le spostano, **🗑️** ne toglie una, **🗑️ Svuota la coda** le toglie tutte. Sotto **Quando parte** scegli **Subito** oppure **A un'ora scelta** (proposta 23:00) con l'**Ora di partenza**; mm-FeedLab dice la durata stimata e l'ora in cui la coda finisce. **▶️ Avvia la coda** fa girare le varianti una dopo l'altra in background, mai due openEMS insieme: se c'è già una simulazione in corso, la coda parte quando finisce. Puoi chiudere il programma, ma il PC deve restare acceso. La coda al lavoro mostra «Coda del …» con le varianti completate e **⏹️ Ferma la coda**; con almeno due varianti finite, **📊 Confronta i risultati** apre in ④ Risultati il confronto di tutte, con i nomi brevi e le colonne delle quote che cambiano.

### 16.5 ④ Risultati

- **Parabola e ricevitore per l'analisi**: tipo, D, f/D, elevazione, NF dell'LNA, attenuazione zenitale, RMS della superficie, perdita di linea (le perdite ohmiche del feed si aggiungono da sole).
- **…oppure carica un results.json** prodotto da un altro PC o dallo script esportato.
- **Simulazioni da analizzare (più di una = confronto)**.
- Metriche: **efficienza sulla parabola**, **direttività del feed**, **guadagno**, **G/T**, **centro di fase** (+ = davanti all'apertura), **HPBW**, **primo lobo laterale**; **S11** con la banda sotto −15 e −20 dB e il minimo; **lobo co-polare** e cross-polare alla **Frequenza del lobo** scelta; **fase riferita al centro di fase**; **efficienza vs f/D** con l'ottimo; spillover, illuminazione, fase, T antenna, spostamento del centro di fase in banda.
- **Scarica il report** (HTML) e **carica il lobo full-wave** nella scheda Simulazione & S11.
- **Convergenza**: tabella con celle/λ, milioni di celle e minuti; "Mesh convergente" quando tra le due mesh più fitte D cambia meno di 0.1 dB, η meno di 0.5 % e S11 meno di 2 dB.
- **Sweep**: il valore con il **G/T migliore**.

### 16.6 ⑤ Space mapping

![Space mapping]({IMG}/s33_spacemap.jpg)

Il **modello rapido** esplora, **openEMS** verifica pochi candidati e le differenze **correggono** il modello rapido, che viene ottimizzato di nuovo. Si ripete finché il risultato full-wave smette di migliorare. Ogni iterazione è una simulazione openEMS in background.

| Campo | Significato |
|---|---|
| **Obiettivo** | TX, RX o EME |
| **Quote da ottimizzare** | come nel Laboratorio |
| **Celle per λ** | mesh delle simulazioni |
| **Simulazioni openEMS massime** | 2–8 |
| **Convergenza: variazione quote < (mm)** | si ferma quando le quote si muovono meno di così |
| **S11 massimo (dB)** | vincolo |
| **Avanza da solo a fine simulazione** | con la scheda aperta mm-FeedLab controlla ogni 10 s e lancia il candidato successivo |

Disponibile per guida aperta, W2IMU, Skobelev, Pickett-Potter. Ogni studio ha il suo riquadro con stato, iterazioni e risultato.

## 17. 📦 Output di progetto

![Output di progetto: documenti da generare]({IMG}/s34_output.jpg)

### 17.1 I documenti

Scegli quali documenti generare (**✅ Seleziona tutto** in cima li spunta tutti per il pacchetto completo), premi **⚙️ Genera** e scarica i file uno per uno oppure tutti insieme con **⬇️ Scarica tutto (ZIP)**. Ogni documento riporta in testa feed, banda, parabola e materiale, e in fondo la versione di mm-FeedLab e la data UTC.

La scheda segue l'ordine di lavoro: in cima **🛠️ Verifica la fattibilità meccanica** (§13.5), poi la scelta dei documenti e **⚙️ Genera**, in fondo **💶 Quanto costa farlo?** (§13.6).

| Documento | Contenuto |
|---|---|
| **📄 Report completo di progetto (PDF)** | copertina con i risultati principali, simulazioni veloci, parabola, disegno del feed, piastrina, montaggio, openEMS e tabella di tutti i dati |
| *Simulazioni* | |
| **📈 Simulazioni veloci del feed (PDF)** | guadagno, G/T, efficienze, taper, S11, centro di fase, Tsys e lo scenario usato; S11 su ±5 % della banda; lobo nei piani E e H con il bordo della parabola |
| **🖥️ Simulazioni openEMS del feed (PDF)** | per ogni simulazione completata di questo feed e banda: guadagno, G/T, efficienza, centro di fase, fascio, S11 e lobo full-wave |
| **📡 Parabola: dati ed efficienza (PDF)** | dati della parabola, angolo di apertura, f/D di progetto del feed, illuminazione e scomposizione dell'efficienza |
| **🧪 Script per simulatori: openEMS + macro CST** | come in Disegno & STEP (§15.2) |
| *Disegni meccanici* | |
| **📐 Disegno del feed (PDF)** | il disegno quotato di Disegno & STEP |
| **🔲 Disegno della piastrina λ/4 (PDF)** | il disegno quotato della piastrina (si include dopo aver aperto una volta la scheda 🔲 Piastrina WR) |
| **🔩 Montaggio feed + piastrina (PDF)** | schema di montaggio, viti, spessori e sezione |
| *File di produzione* | |
| **🧊 Modello 3D del feed (STEP + STL)** | come in Disegno & STEP |
| **🧊 Modello 3D della piastrina (STEP + STL)** | i modelli 3D .stp e .stl della piastrina (come per il disegno, dopo aver aperto la scheda 🔲 Piastrina WR) |
| *Lavorazione CNC* | (spenti di serie, inclusi in «Seleziona tutto»; §17.6) |
| **🛠️ Profilo del feed per il tornio (DXF)** | mezza sezione del feed nel piano del tornio |
| **🛠️ G-code del feed per il tornio** | finitura ISO/Fanuc di riferimento |
| **🛠️ Piastrina λ/4 per la fresa (DXF)** | la piastrina vista dal lato guida, un layer per funzione |
| **🛠️ G-code della piastrina per la fresa** | forature, lamature, finestre a tasca e contorno |
| **📋 Scheda utensili e tolleranze (TXT)** | utensili, finiture e tolleranze per la banda |
| *Dati* | |
| **📋 Tabella di tutte le quote e i dati (PDF + CSV)** | ogni valore inserito o calcolato: dati di progetto, quote del feed, piastrina, risultati, openEMS; il CSV si apre con Excel o LibreOffice |
| **💾 File di progetto (.json)** | tutto il progetto: dati inseriti e risultati calcolati |

Lo scenario delle simulazioni (elevazione, NF, perdite, superficie, attenuazione) è quello del **Laboratorio**; se non l'hai aperto valgono i suoi valori predefiniti.

**Cartella output.** Con **💾 Salva anche nella cartella output** (attiva di default) **⚙️ Genera** salva i file anche in una sottocartella col **nome file** scelto, dentro la cartella `output` di mm-FeedLab; i file con lo stesso nome vengono sostituiti. Prima di generare la riga **📁 Cartella: …** mostra il percorso; dopo compare **💾 *n* file salvati in: …** con il pulsante **📂 Apri la cartella**. Se cambi il nome file dopo la generazione, **💾 Salva nella cartella output** li salva nella nuova sottocartella.

| Installazione | Cartella output |
|---|---|
| Windows, installer (in `%LOCALAPPDATA%\Programs\mm-FeedLab`) o zip portable | `<cartella di mm-FeedLab>\output` |
| Linux, AppImage | `output` accanto al file `.AppImage` |
| Cartella non scrivibile (installazione per tutti gli utenti in Programmi, /opt…) | *Documenti\mm-FeedLab\output*, con una nota che lo spiega |

La cartella `output` non viene toccata dagli aggiornamenti né dalla disinstallazione.

![Cartella output: percorso e pulsante Apri la cartella]({IMG}/s52_output_folder.jpg)

### 17.2 Il file di progetto

Il file `.feedlab.json` contiene banda, parabola, feed, quote modificate, materiale, illuminazione, spessori, guida, montaggio, piastrina, scenario del Laboratorio e **misure** (§18), più i risultati calcolati. Si scambia con altri radioamatori, si allega a una segnalazione e si riapre in mm-FeedLab.

### 17.3 Apri un file di progetto

![Apri un progetto, progetti pubblici]({IMG}/s35_output2.jpg)

**📂 Apri un file di progetto**: carica un `.feedlab.json` in **File di progetto mm-FeedLab (.json)** e premi **📂 Apri progetto**: ritrovi tutto come quando l'hai salvato.

**📁 Apri dai miei feed**: accanto, mm-FeedLab elenca i progetti `.feedlab.json` che ha salvato nella cartella output (§17.1), i più recenti in cima, con data e ora. Scegli un progetto e premi **📂 Apri in mm-FeedLab**, senza cercare il file. I tre modi di aprire un progetto (file, miei feed, repository pubblico) stanno affiancati in tre colonne; nelle finestre strette vanno a capo.

Un progetto salvato con un tipo di feed tolto dalla lista (per esempio una tromba) non si apre: mm-FeedLab lo dice con un messaggio.

**La sessione riparte pulita.** Aprire un progetto toglie prima tutto quello del progetto aperto in precedenza: quote, spessori di parete e base, piastrina, montaggio, scenario del Laboratorio, parabola scelta nella procedura guidata e disegni già generati. I campi assenti o vuoti nel file tornano al valore automatico; montaggio, piastrina e scenario del Laboratorio salvati nel file tornano nei rispettivi campi. Così due progetti aperti uno dopo l'altro non si mescolano.

### 17.4 Progetti dal repository pubblico

**🌐 Progetti dal repository pubblico** → **🌐 Mostra i progetti** elenca i progetti pronti della cartella `projects/` su GitHub (serve la rete). Scegli un nome e premi **📂 Apri in mm-FeedLab**, oppure apri il **disegno PDF** e il **🧊 Modello STEP**. I nuovi progetti pubblicati compaiono lì senza aggiornare mm-FeedLab. Senza rete compaiono un messaggio e il link alla cartella.

### 17.5 📊 Confronta progetti

![📊 Confronta progetti: il progetto aperto e due progetti f/D 0.4 a 24 GHz del repository, migliore in verde e peggiore in rosso]({IMG}/s41_compare.jpg)

![Sotto la tabella: lobi E/H sovrapposti, fattori dell'efficienza e S11 in banda]({IMG}/s42_compare2.jpg)

In fondo alla scheda, la sezione **📊 Confronta progetti** mette fianco a fianco due o più progetti:

- **File di progetto da confrontare**: carica uno o più file `.json` insieme;
- **Includi il progetto aperto** (attiva di serie);
- dai progetti del repository pubblico (§17.4): **📊 Aggiungi al confronto**, e **🗑️ Togli dal confronto** per toglierli.

Servono almeno due progetti. mm-FeedLab mostra:

- una **tabella** con una colonna per progetto: feed, frequenza, parabola, materiale, fonte dei risultati, guadagno, G/T, efficienza d'apertura, spillover, illuminazione, fase, cross-pol, blocking, livello al bordo, T antenna, S11 a f0, centro di fase, perdite ohmiche. **In verde il valore migliore, in rosso il peggiore** (sulle righe dove "più alto" o "più basso" è meglio);
- le **differenze** di ogni progetto rispetto al primo (guadagno, G/T, efficienza, S11);
- i **lobi** E (linea continua) e H (tratteggio) sovrapposti, i **fattori dell'efficienza** a barre e l'**S11 in banda** (se il file contiene lo sweep);
- **⬇️ Tabella del confronto (CSV)**.

Il confronto **non ricalcola nulla**: usa i risultati salvati nei file, quindi puoi confrontare anche progetti fatti con altre versioni, altre f/D o altre parabole. Per i progetti f/D 0.4 del repository i risultati sono quelli openEMS salvati nel file. È il modo più rapido per scegliere tra due feed per la stessa parabola, o per vedere cosa ha guadagnato un'ottimizzazione.

### 17.6 🛠️ File per la CNC: DXF, G-code e scheda utensili

![Output di progetto: il gruppo «Lavorazione CNC»]({IMG}/mm_output_cnc.jpg)

Nel gruppo **Lavorazione CNC** di 📦 Output di progetto cinque caselle, spente di serie e comprese in **✅ Seleziona tutto**, aggiungono ai documenti i file per l'officina. Si generano con **⚙️ Genera** insieme a PDF, STEP e STL (con l'interfaccia in inglese i nomi sono `_lathe`, `_plate_mill`, `_cnc_advice`), e finiscono nella stessa cartella output e nello stesso ZIP.

| File | Contenuto |
|---|---|
| `<nome>_tornio.dxf` | mezza sezione del feed nel piano del tornio (x = asse, y = raggio, mm), con i layer SECTION, BORE, OD, GROOVES, AXIS e la faccia della flangia con i fori |
| `<nome>_tornio.nc` | finitura ISO/Fanuc (G18, X in diametro, G96/G99, **Z0 = bocca**): esterno e foro, solo dove arriva un utensile normale. Scarichi e gole frontali (choke, corrugazioni) sono elencati in testa al programma con la larghezza massima dell'utensile da gole |
| `<nome>_piastrina_fresa.dxf` | la piastrina vista dal lato guida, un layer per funzione: contorno, finestre, tasca lato feed, fori passanti, filettati e per le spine, lamature |
| `<nome>_piastrina_fresa.nc` | punta da centri, punte per ogni diametro (G83; mm e inch solo su fori e viti), lamature, finestre a tasca con una fresa di Ø al massimo 2 volte il raggio degli angoli, contorno; un secondo piazzamento per il lato feed. **XY0 = centro della piastrina**, percorsi al centro utensile. Con i gradini: un programma e una vista per ogni piastrina impilata, oppure i due lati del pezzo unico |
| `<nome>_cnc_consigli.txt` | utensili e tolleranze per la banda: tolleranza generale, finestra ±λg/200, rugosità Ra dalla profondità di penetrazione, raggio di punta dell'utensile ≤ λ/60, bareno e rapporto L/D, alesatore per le guide diritte; sotto Ø1.5 mm tornio a fantina mobile (Swiss) o elettroformatura, elettroerosione a filo per i raggi minuscoli |

> **Il G-code è un programma di riferimento.** Contiene solo la **finitura** e va sempre verificato nel simulatore della tua macchina, con i tuoi utensili, zeri e correttori, prima di lavorare il pezzo. I testi dentro i file sono in inglese, in caratteri ASCII, perché li leggono tutti i controlli numerici.

Le trombe rettangolari hanno solo i file della piastrina. La piastrina dei file CNC è quella forata nella scheda 🔩 Montaggio, con i gradini e la piastrina ottimizzata insieme al feed se li hai scelti.

## 18. 🧪 Misure vs simulazione

Carica le misure fatte sul feed e sulla stazione, o un lobo calcolato con un altro simulatore: mm-FeedLab le sovrappone alla simulazione dello stesso progetto (mode matching, oppure openEMS se hai caricato un risultato full-wave) e dà un giudizio di **accordo buono, discreto o scarso**, con le **cause probabili**. Ogni sottoscheda ha la sua guida **📘 Come fare la misura**. Le misure vengono **salvate nel file di progetto** e ripristinate quando lo riapri.

![Misure vs simulazione: S11 / ROS]({IMG}/s36_measure.jpg)

### 18.1 ① S11 / ROS

| Campo | Significato |
|---|---|
| **File della misura S11** | Touchstone `.s1p` / `.s2p` (formati RI, MA, DB; unità Hz…GHz) oppure CSV frequenza, dB (anche con la virgola decimale e il return loss positivo) |
| **Perdita di cavo e adattatore non calibrati, sola andata (dB)** | se la calibrazione non arriva al feed: mm-FeedLab corregge la misura del doppio di questo valore |

Risultato: la misura sovrapposta al mode matching e all'S11 openEMS caricato, con **scarto RMS e medio**, **S11 a f0**, **spostamento della risonanza** (se i minimi cadono nella banda) e **banda sotto −15 dB**.

### 18.2 ② Diagramma di radiazione

![Diagramma di radiazione misurato]({IMG}/s37_measure_pattern.jpg)

Incolla o carica la tabella **angolo; E; H** (in dB o in potenza lineare; la colonna H è facoltativa). mm-FeedLab corregge lo zero del rotore, poi confronta **larghezza a −10 dB**, **asimmetria**, **livello del feed al bordo della parabola** e **scarto RMS** entro il bordo. Con tutti e due i piani calcola **spillover × illuminazione** dai lobi misurati. Mostra anche la **distanza minima sorgente-feed** per il campo lontano (2D²/λ con l'apertura del feed).

### 18.3 ③ Sole e cielo freddo

![Sun noise e cielo freddo]({IMG}/s38_measure_sun.jpg)

**Stazione al momento della misura**: **elevazione** del cielo freddo e del Sole, **NF del preamplificatore**, **perdita tra feed e preamplificatore**, **temperatura del terreno o dell'assorbitore**, **attenuazione zenitale**, **errore rms della superficie**.

**Misure (dB)**: Y **terreno/cielo** (o assorbitore/cielo) e **Sun noise**. Il **flusso solare** si inserisce alla frequenza di lavoro oppure si interpola dai valori RSTN a 8.8 e 15.4 GHz (oltre 15.4 GHz è estrapolato, con incertezza maggiore).

Risultati:

- dalla Y cielo freddo: la **T antenna misurata** confrontata con la simulata, con la sensibilità al NF ("con NF ± 0.2 dB la T antenna va da … a … K": il NF reale conta più di tutto);
- dal Sun noise: l'**efficienza misurata** confrontata con quella attesa (feed nel centro di fase, Ruze compreso), con HPBW e temperature attese.

### 18.4 Come leggere il giudizio

Ogni sottoscheda termina con "**…: accordo buono / discreto / scarso**" e un elenco di cause probabili: per esempio una risonanza spostata indica di solito un diametro fuori tolleranza, un lobo asimmetrico un feed non centrato o un rotore non allineato, una T antenna troppo alta un NF del preamplificatore peggiore di quello inserito.

### 18.5 ④ Lobo da CST / HFSS / GRASP

![④ Lobo da CST / HFSS / GRASP con un file GRASP .cut: lobo importato (linee piene) contro mm-FeedLab (tratteggio)]({IMG}/s43_measure_cst.jpg)

![La tabella «File importato / mm-FeedLab / Differenza»]({IMG}/s44_measure_cst2.jpg)

Questa sottoscheda importa un **lobo simulato con un altro programma** e lo confronta con quello di mm-FeedLab sulla tua parabola.

**File del lobo (CST .txt, HFSS .csv/.ffd, GRASP .cut)**: il formato è riconosciuto dal contenuto, non dall'estensione.

| Programma | Esportazione accettata |
|---|---|
| **CST Studio Suite** | *Farfield → Export → ASCII* (.txt): colonne Abs/Phase di Theta e Phi, oppure Abs/Phase(Copol) (Ludwig-3), in dB o lineari |
| **HFSS** | report del diagramma esportato in .csv: dB(rETheta), dB(rEPhi), oppure dB(GainTotal)/dB(DirTotal); fase con ang_deg(rETheta)/ang_deg(rEPhi); una colonna per ogni traccia φ, oppure colonne Phi [deg] e Theta [deg] |
| **HFSS** | file di campo lontano .ffd (parte reale e immaginaria di Eθ ed Eφ) |
| **TICRA GRASP** | file .cut con tagli polari (ICUT = 1) a φ = 0° e 90°, componenti Eθ/Eφ o co/cross Ludwig-3 |

**Feed polarizzato lungo y (scambia i piani E e H)**: spuntala se nel tuo modello il campo E è lungo y.

mm-FeedLab mostra la riga "Letto come …; angoli fino a …°; fase: sì/no", il grafico con il **lobo importato** (linee piene) e la **simulazione mm-FeedLab** (tratteggio) nei piani E e H con il bordo della parabola, e la tabella **File importato / mm-FeedLab / Differenza**: larghezza a −10 dB (E e H), livello al bordo (E e H), efficienza d'apertura, spillover, illuminazione, fase, cross-pol e centro di fase (mm, + verso la parabola). L'efficienza è calcolata sulla parabola scelta con le stesse formule di mm-FeedLab.

**Limiti.** Il feed è considerato polarizzato lungo x (piano E = φ 0°, piano H = φ 90°). Senza la fase nel file l'efficienza di fase vale 100 % e il centro di fase non si calcola. Oltre l'angolo massimo esportato il lobo è preso a −60 dB.

## 19. ℹ️ Credits

![Credits]({IMG}/s39_credits.jpg)

La scheda riporta autore e versione, la **tabella delle bande con la designazione IEEE** (§1.6), la **licenza** (GNU GPL v3 o successiva: puoi ridistribuire e modificare mm-FeedLab, pubblicando il sorgente con la stessa licenza e citando l'autore), i **contributori e beta tester**, tutte le **fonti tecniche** (W1GHZ, OE2IGL, Balanis, Kildal, Skobelev, Love, HB9PZK, WA6KBL e gli altri), i progetti GitHub di riferimento, le fonti dei **dati delle parabole** commerciali e le **librerie software** con le loro licenze. mm-FeedLab è una reimplementazione indipendente.

Chi prova mm-FeedLab, segnala errori e condivide misure viene citato qui e nel file `CONTRIBUTORS.md` del repository: tra gli altri HB9DRI, Luis CT1DMK, Barry VE4MA, **Bill KB2SA**, per il modello feed + parabola insieme, il G/T in funzione dell'elevazione, il codice ANTC e le tabelle, **Zdenek OK1DFC**, per i feedback sulle meccaniche dei feed, e **Rainer DF5MO**, per il collaudo dell'export per CST e FEKO e della piastrina λ/4.

### 19.1 💙 Sostieni mm-FeedLab

In cima ai Credits c'è il riquadro azzurro **💙 Sostieni mm-FeedLab**: «mm-FeedLab è il frutto di centinaia di ore di progettazione e sviluppo. Se lo usi e lo apprezzi, considera una piccola donazione per il suo continuo sviluppo. mm-FeedLab te ne sarà grato!» Sotto, con «Scegli il livello, poi premi il pulsante:», ci sono sei piccoli feed, ognuno colorato nel metallo del suo livello: **Alluminio 5 €**, **Ottone 10 €**, **Rame 20 €**, **Argento 50 €**, **Oro 100 €** e **Platino**, che è l'offerta libera (scelto all'apertura). Premi il pulsante sotto il feed per scegliere il livello: il feed scelto ha la cornice blu. Il pulsante grande **💳 Dona con PayPal** mostra il livello scelto e apre nel browser la pagina **PayPal.me** di IZ0JNY (paypal.me/IZ0JNY) con quell'importo in euro (con Platino l'importo lo scrivi tu). Gli stessi livelli sono in fondo alla pagina di download su GitHub.

## 20. Esempio completo: feed EME a 24 GHz per una offset da 2.4 m

Un riassunto in 11 passi; lo stesso lavoro, schermata per schermata, è nel tutorial del capitolo 26.

1. **Barra laterale:** Banda **24.048 GHz**, materiale **Ottone argentato** (al posto dell'Alluminio 6082/6061 T6 proposto all'avvio; va bene anche Ottone CuZn39Pb3), guida **WR-42**, base **Quadrata** o **Circolare**.
2. **Procedura guidata:** catalogo → **Channel Master** → **Type 243 2.4 m**; obiettivo **Massimo G/T**; illuminazione **Automatica** o per esempio 12 dB; **🔎 Trova il feed migliore** → **Dual-Flare** → **➡️ Usa questo feed**.
3. **Progetto feed:** controlla "Progettato per f/D …"; spessore della base automatico; **Applica modifiche** dopo ogni modifica.
4. **Laboratorio:** obiettivo **EME**, NF dell'LNA e perdita di linea; leggi **Tsys** e Δ S/N; **🎲 Analizza tolleranze** a ±0.1 mm; se vuoi, **🤖 Ottimizzazione automatica** con S11 ≤ −20 dB.
5. **Simulazione & S11:** S11 < −20 dB sulla banda; confronta l'**angolo a −10 dB** con l'apertura della parabola; η e centro di fase.
6. **Montaggio:** schema **Piastrina avvitata alla base del feed con viti in lamatura (guida avvitata alla piastrina)**: M3 6H nella piastrina, 4 viti a brugola M2.5 a 9.00 mm; in Avanzate imposta la misura esterna (per esempio 27.86 mm, R2) se vuoi.
7. **Piastrina WR:** raggio angoli apertura **2.00** (la tua fresa); **📄 Disegno PDF piastrina** e **🧊 STEP piastrina**.
8. **Disegno & STEP:** tolleranza generale ±0.1 mm; **📄 Genera PDF** (feed + flangia forata) e **🧊 Genera STEP**.
9. **Full-wave openEMS:** una **Singola simulazione** a 100 celle/λ con **mezzo modello**: conferma S11 ed efficienza prima di tagliare il metallo.
10. **Output di progetto:** **📄 Report completo** + **💾 File di progetto** → **⬇️ Scarica tutto (ZIP)**.
11. **A pezzo costruito:** in **🧪 Misure vs simulazione** carica l'S11 misurato e il Sun noise.

## 21. Consigli pratici

- **Il centro di fase va nel fuoco.** mm-FeedLab lo dà rispetto all'apertura: misura la posizione del feed da lì, non dalla flangia.
- **Le offset** si comportano come una prime focus con f/D equivalente più grande: è quello che mm-FeedLab usa per tutto.
- **Per EME e RX** illumina un po' meno (12–14 dB): perdi qualche decimo di guadagno ma guadagni molto in temperatura d'antenna.
- **Materiale e finitura**: sopra i 24 GHz l'argentatura o il rame si sentono, soprattutto in RX, e la **finitura dell'interno** pesa quanto il materiale: chiedi l'interno lucidato (Ra ≤ 0.8 µm) ai servizi CNC e guarda il **Confronto delle finiture interne** (§10.5).
- **Piastrina**: ottimizzala sempre insieme al feed con openEMS (§14.2); a 122, 134 e 241 GHz prova 2 o 3 gradini, che rendono le profondità meno critiche.
- **Flange**: a 241 GHz lo spostamento della flangia può pesare più del feed: guarda il Monte Carlo feed + piastrina + flangia (§9.7) prima di scegliere spine standard o di precisione.
- **Guida corta**: metti il preamplificatore il più vicino possibile alla flangia del feed; a 241 GHz ogni centimetro di WR-4 si sente nel G/T.
- **Tolleranze**: prima di ordinare il pezzo, lancia l'analisi delle tolleranze e metti nel disegno solo le tolleranze strette che servono davvero.
- **openEMS**: comincia con il mezzo o il quarto di modello e le 100 celle/λ preimpostate; usa la convergenza della mesh quando il risultato deve essere "di riferimento".
- **CNC**: il G-code di mm-FeedLab è un punto di partenza, non il programma finale: simulalo sempre sulla tua macchina (§17.6).

## 22. Tabelle di riferimento

### 22.1 Materiali

| Materiale | σ (10⁷ S/m) | δ (µm) a 10 / 24 / 47 / 76 GHz | Rq (µm) | Perdite × rame | Nota pratica |
|---|---|---|---|---|---|
| Rame argentato (Ag ≥ 3 µm) | 6.10 | 0.63 / 0.42 / 0.30 / 0.23 | 0.3 | 1.0× | argentatura ≥ 3-5 δ; migliore per RX a mm-wave |
| Ottone argentato | 6.10 | 0.63 / 0.42 / 0.30 / 0.23 | 0.3 | 1.0× | lavorabilità dell'ottone + perdite dell'argento |
| Rame C101 OFE (Weerg) | 5.85 | 0.65 / 0.42 / 0.30 / 0.24 | 2 | 1.0× | rame senza ossigeno; per l'interno chiedi Ra ≤ 0.8 |
| Rame OFHC (Cu-ETP) | 5.80 | 0.65 / 0.43 / 0.30 / 0.24 | 0.4 | 1.0× | ottimo conduttore, si ossida: proteggere |
| Rame C110 ETP (PCBWay) | 5.80 | 0.65 / 0.43 / 0.30 / 0.24 | 2 | 1.0× | rame elettrolitico; per l'interno chiedi Ra ≤ 0.8 |
| Rame T2 (JLCCNC) | 5.70 | 0.65 / 0.43 / 0.31 / 0.24 | 2 | 1.0× | rame puro 99.9 %; per l'interno chiedi Ra ≤ 0.8 |
| Stampa 3D + elettrodeposizione rame | 5.00 | 0.70 / 0.46 / 0.33 / 0.26 | 3 | 1.1× | la rugosità della stampa domina sopra 24 GHz |
| Rame dorato (Au flash su Ni) | 4.10 | 0.77 / 0.51 / 0.36 / 0.29 | 0.3 | 1.2× | evitare il nichel sotto: è magnetico e dissipa |
| Alluminio 1050 puro | 3.50 | 0.84 / 0.55 / 0.39 / 0.31 | 0.6 | 1.3× | più conduttivo ma tenero |
| Alluminio 6082-T6 Anticorodal (Weerg) | 2.60 | 0.97 / 0.64 / 0.45 / 0.36 | 2 | 1.5× | resistente alla corrosione |
| Alluminio 6082/6061 T6 | 2.50 | 0.99 / 0.65 / 0.46 / 0.37 | 0.6 | 1.5× | leggero; anodizzazione solo esterna |
| Alluminio 6061-T6 (JLCCNC, PCBWay) | 2.50 | 0.99 / 0.65 / 0.46 / 0.37 | 2 | 1.5× | il più comune |
| Alluminio 2011 (Weerg) | 2.30 | 1.03 / 0.68 / 0.48 / 0.38 | 2 | 1.6× | da tornio, ottima lavorabilità |
| Alluminio 5052 (PCBWay) | 2.00 | 1.11 / 0.73 / 0.52 / 0.41 | 2 | 1.7× | anticorrosione |
| Alluminio 7075-T6 Ergal (JLCCNC, PCBWay, Weerg) | 1.90 | 1.13 / 0.74 / 0.53 / 0.42 | 2 | 1.7× | molto resistente, conduce meno del 6061 |
| Alluminio 2A12 / 2024 (PCBWay) | 1.74 | 1.18 / 0.78 / 0.56 / 0.44 | 2 | 1.8× | aeronautico, conduce poco |
| Alluminio 5083 (Weerg) | 1.60 | 1.24 / 0.81 / 0.58 / 0.46 | 2 | 1.9× | anticorrosione marina, conduce poco |
| Ottone H59 (JLCCNC) | 1.60 | 1.24 / 0.81 / 0.58 / 0.46 | 2 | 1.9× | ottone da lavorazione |
| Ottone H62 (JLCCNC) | 1.57 | 1.25 / 0.82 / 0.59 / 0.46 | 2 | 1.9× | ottone |
| Ottone CuZn39Pb3 | 1.50 | 1.28 / 0.84 / 0.60 / 0.47 | 0.4 | 2.0× | ottima lavorabilità al tornio; perdite ~2× rame |
| Ottone C360 (PCBWay) | 1.50 | 1.28 / 0.84 / 0.60 / 0.47 | 2 | 2.0× | ottone da tornio (come CuZn39Pb3) |
| Ottone OT58 CuZn40Pb2 (Weerg) | 1.50 | 1.28 / 0.84 / 0.60 / 0.47 | 2 | 2.0× | ottone da tornio |
| Bronzo CuSn12 (Weerg) | 0.55 | 2.11 / 1.38 / 0.99 / 0.78 | 2 | 3.2× | perdite alte: non consigliato per l'interno |
| Acciaio inox AISI 304 | 0.14 | 4.18 / 2.74 / 1.96 / 1.54 | 0.4 | 6.4× | solo strutture: perdite elevate |
| Acciaio inox 316L (JLCCNC, PCBWay, Weerg) | 0.13 | 4.29 / 2.81 / 2.01 / 1.58 | 2 | 6.6× | solo strutture: perdite elevate |
| Stampa 3D + vernice al rame | 0.10 | 4.94 / 3.25 / 2.32 / 1.83 | 5 | 7.6× | perdite alte, solo prototipi e bande basse |
| Titanio Ti-6Al-4V (PCBWay) | 0.06 | 6.49 / 4.26 / 3.05 / 2.40 | 2 | 10.0× | solo strutture: perdite molto elevate |

Sopra i 76 GHz δ continua a scendere con la radice della frequenza: a 241 GHz è circa 0.13 µm per l'argento e 0.21 µm per l'alluminio 6082. La scheda Simulazione & S11 (§10.5) usa la conducibilità, la rugosità della finitura scelta e lo spessore della placcatura.

I materiali con il nome di un servizio (JLCCNC, PCBWay, Weerg) sono quelli lavorabili da quei servizi CNC online; la rugosità indicata (Rq ≈ 2 µm) è la loro finitura di serie (Ra 1.6–3.2 µm): chiedendo l'interno lucidato (Ra ≤ 0.8 µm) le perdite scendono. La corrente RF scorre in uno strato spesso pochi δ: i rivestimenti devono essere ≥ 3–5 δ, e una rugosità paragonabile a δ aumenta le perdite. mm-FeedLab trasforma la perdita ohmica in temperatura di rumore aggiunta (Laboratorio).

### 22.2 Tolleranza generale di lavorazione

| Banda | Consigliata | Note |
|---|---|---|
| 24 GHz (e 10 GHz) | ±0.1 mm | diametri interni ≈ λ/100 |
| 47 GHz | ±0.05 mm | |
| 76 GHz | ±0.02 mm | |
| 122 / 134 GHz | ±0.01 mm | |
| 241 GHz | ±0.005 mm | λ = 1.24 mm, guida WR-4 o WR-3 su flangia UG-387 |

Lo spessore della piastrina λ/4 ha una sua tolleranza più stretta (WR-42: ±0.087 mm); le profondità dei gradini sopra i 200 GHz ±0.005 mm. L'analisi di tolleranza (§9.6, e a 122/134/241 GHz §9.7) dice quali quote hanno bisogno di più precisione.

### 22.3 Flange standard (Flann; MIL-DTL-3922/67C)

| WR | Flangia | Forma | Misura (mm) | Posizione dei fori (mm) | Ø fori (pubblicato → mm-FeedLab) | Vite |
|---|---|---|---|---|---|---|
| WR-90 | UBR 100 | quadrata | 41.40 | x ±15.49, y ±16.26 | 4.255 → 4.3 | M4 / 8-32 UNC |
| WR-75 | UBR 120 | quadrata | 38.30 | x ±13.21, y ±14.25 | 4.085 → 4.1 | M3 / 6-32 UNC |
| WR-42 | UBR 220 (UG-595/U) | quadrata | 22.41 | x ±8.13, y ±8.51 | 3.07 → 3.1 | M3 / 4-40 UNC |
| WR-28 | UG-599/U | quadrata | 19.05 | x ±6.73, y ±6.35 | 2.98 → 3.0 | M2.5 / 4-40 UNC |
| WR-22, WR-19 | UG-383/U | rotonda | Ø28.55 | PCD 23.81 (4 fori + 4 spine) | 3.05 → 3.1 | M2.5 / 4-40 UNC |
| WR-15 … WR-3 | UG-385/387/U (da WR-10: mod.) | rotonda | Ø19.05 | PCD 14.29 (4 fori + 4 spine) | 3.05 → 3.1 | M2.5 / 4-40 UNC |

Le guide millimetriche: **WR-12** 3.099 × 1.549 mm, **WR-10** 2.540 × 1.270, **WR-8** 2.032 × 1.016, **WR-6** 1.651 × 0.826, **WR-4** 1.092 × 0.546, **WR-3** 0.864 × 0.432 mm. Sopra i 110 GHz la norma **IEEE 1785.2** prevede una flangia compatibile con la UG-387 con spine interne di precisione (Ø1.570 mm), che riduce il gioco tra guida e piastrina (§9.7).

Il default è la vite metrica (prima nella colonna) con le flange quadrate e la vite UNC con le flange rotonde; si cambia con **Viti** in 🔩 Montaggio.

### 22.4 Viti, fori e teste

| Vite | Preforo | Passaggio (normale / medio) | Lamatura testa cilindrica Ø × prof. | Svasatura testa piana Ø |
|---|---|---|---|---|
| M2 | 1.6 | 2.4 / 2.4 | 4.4 × 2.1 | 4.0 |
| M2.5 | 2.05 | 2.8 / 2.9 | 5.5 × 2.5 | 4.9 |
| M3 | 2.5 | 3.2 / 3.4 | 6.5 × 3.1 | 5.7 |
| M4 | 3.3 | 4.3 / 4.5 | 8.0 × 4.4 | 8.6 |
| 2-56 UNC | 1.78 | 2.6 | 4.2 × 2.3 | 4.6 |
| 4-40 UNC | 2.26 | 3.0 / 3.4 | 5.3 × 3.0 | 5.9 |
| 6-32 UNC | 2.70 | 3.7 / 3.9 | 6.1 × 3.7 | — |
| 8-32 UNC | 3.45 | 4.3 / 4.5 | 7.9 × 4.4 | 8.6 |

Teste cilindriche ISO 4762 / ASME B18.3; teste piane ISO 7046 (90°) / UNC 82°. I fori ciechi filettati si forano a un numero pari di millimetri; il filetto arriva alla fine della vite e si ferma 3 passi (≥ 1 mm) prima del fondo.

### 22.5 Fresa minima e lavorazione per banda

| Banda | Fresa più piccola | Raggio minimo negli angoli | Tolleranza delle profondità |
|---|---|---|---|
| 24 GHz (e 10 GHz) | Ø1.0 mm | R0.50 mm | come la tolleranza generale |
| 47 GHz | Ø0.5 mm | R0.25 mm | come la tolleranza generale |
| 76 GHz | Ø0.5 mm | R0.25 mm | come la tolleranza generale |
| 122 / 134 GHz | Ø0.3 mm | R0.15 mm | ±0.01 mm |
| 241 GHz | Ø0.2 mm | R0.10 mm | ±0.005 mm |

Una tasca o un gradino può essere profondo al massimo **4 volte il diametro della fresa**. Le stesse regole valgono per la piastrina a gradini (§14.3), per la scheda utensili e per il G-code della fresa (§17.6).

## 23. Quanto ci si può fidare: la validazione

Un programma di progetto vale quanto la sua verifica. Il repository contiene una **pagina di validazione**, `docs/VALIDATION.md` (link dal README, sezione Documentazione; non è una scheda dell'app), che confronta il **simulatore rapido** con **openEMS** usando la stessa definizione di efficienza:

- i **feed pubblicati** a f/D 0.6 e 0.4, a 10.368 GHz (quote in λ, quindi validi per ogni banda);
- i **progetti f/D 0.4** a 10.368 e 24.048 GHz su una parabola da 3 m;
- per ognuno: efficienza, guadagno, livello al bordo e S11.

In breve:

| Feed | Simulatore rapido rispetto a openEMS |
|---|---|
| Feed lisci (guida, coni, scalini: W2IMU, Dual-Flare, Pickett-Potter, Skobelev…) | entro circa ±5 punti di efficienza (scarto medio +1.4) |
| VE4MA e Chaparral | sottostimati di 13–14 punti: fa fede openEMS |
| Axial Corrugated f/D 0.4 | non coperto dal simulatore rapido |

La pagina ha anche una tabella **Misure** da riempire con i risultati dei radioamatori (S11 misurato, larghezza −10 dB E/H, η da Sun noise, chi e quando), dal file `docs/VALIDATION_MISURE.json`; si rigenera con `python tools/build_validation.py`. Se hai misurato un feed costruito con mm-FeedLab, mandaci i dati con **🐞 Segnala un problema**: entreranno nella tabella e nei Credits.

## 24. Problemi frequenti

### 24.1 Tabella dei problemi

| Problema | Cosa fare |
|---|---|
| "Windows ha protetto il PC" | Ulteriori informazioni → Esegui comunque (§4.1) |
| Non compare la finestra di aggiornamento | premi **🔄 Controlla aggiornamenti**: mostra l'errore preciso |
| «Cambio banda non ammesso» | la banda resta quella del progetto: premi **🧭 Riparti dalla procedura guidata** e scegli di nuovo banda e feed (§6.5) |
| A 241 GHz non trovo il mio feed | per ora a 241 GHz ci sono solo W2IMU e Skobelev (§7.7) |
| W2IMU: «apertura minima» con un avviso giallo | la parabola è troppo profonda per il W2IMU: scegli un altro feed (§10.5) |
| La piastrina ottimizzata con il feed non compare | lancia **Piastrina ottimizzata con il feed** in 🖥️ Full-wave openEMS → ② Nuova analisi e aspetta la fine della serie (§14.2) |
| Una scheda mostra solo "Per iniziare seleziona…" | scegli banda e materiale (barra laterale), parabola (Procedura guidata), tipo di feed (Progetto feed) |
| Ho cambiato una quota ma non succede niente | premi **Applica modifiche** (Progetto feed) |
| La base è più spessa del previsto | i fori ciechi delle viti della piastrina hanno bisogno di profondità: imposta tu lo spessore della base oppure usa viti più piccole o un altro schema |
| La piastrina è più grande della flangia | le viti della piastrina hanno bisogno di spazio (1 mm fuori dalla lamatura): M2, teste piane, oppure imposta la misura in Montaggio → Avanzate |
| "le teste delle viti toccano il corpo del feed" | allunga la guida d'ingresso o usa lo schema "viti dal lato della guida" |
| VE4MA, Chaparral o Axial Corrugated non mostrano l'S11 | per questi feed la simulazione rapida non c'è: usa openEMS (§10.4) |
| Il confronto progetti non compare | servono almeno due progetti (il progetto aperto conta se la casella è attiva) |
| Il lobo CST/HFSS/GRASP non si legge | controlla il formato d'esportazione (§18.5); per GRASP servono tagli polari a φ = 0° e 90° |
| openEMS non si installa o i binding non si importano | leggi il riquadro del **controllo della versione di Python** in ① Installazione: dice quale Python serve |
| Una simulazione openEMS risulta "interrotta" | premi **🔄 Aggiorna lo stato**; se il log è davvero fermo, guarda il log in ③ Simulazioni o **🩺 Info diagnostica** |
| I risultati sono diversi dalla mia misura | le parabole reali stanno 12–15 punti sotto; controlla focale e posizione del feed (centro di fase nel fuoco); usa **🧪 Misure vs simulazione** |

### 24.2 Segnalare un problema

1. Premi **🩺 Info diagnostica** e copia il testo (o salvalo come `.txt`).
2. Premi **🐞 Segnala un problema**: si apre una issue su GitHub con versione, feed e banda già compilati.
3. Incolla il testo diagnostico, descrivi cosa hai fatto e allega, se puoi, il file di progetto (**📦 Output di progetto → 💾 File di progetto**).

## 25. Glossario

Spiegazione completa dei termini, con formule e figure: §2.10.

| Termine | Significato |
|---|---|
| **f/D** | focale / diametro; per le offset: f/D equivalente visto dal feed |
| **f/D di progetto** | l'f/D per cui è progettato il feed, dall'illuminazione scelta |
| **Taper al bordo** | livello sul bordo della parabola rispetto al centro (dB) |
| **Spillover** | potenza del feed che non colpisce la parabola: persa, e raccoglie rumore dal terreno |
| **Efficienza di illuminazione (taper)** | quanto uniformemente è usata l'apertura |
| **Tsys** | temperatura di rumore del sistema: antenna + perdite + preamplificatore |
| **G/T** | guadagno su temperatura di sistema, la cifra di merito per RX ed EME |
| **Δ S/N** | variazione del rapporto segnale/rumore del collegamento rispetto al progetto di partenza |
| **S11 / return loss** | disadattamento all'ingresso del feed |
| **Centro di fase** | il punto da cui il feed sembra irradiare: va nel fuoco |
| **Mode matching** | risolutore rapido per feed in guida circolare fatti di scalini e coni |
| **FDTD / openEMS** | simulatore full-wave nel dominio del tempo, gratuito; più lento ma vede tutta la geometria |
| **Space mapping** | ottimizzazione in cui le simulazioni full-wave correggono il modello rapido |
| **Monte Carlo** | analisi statistica: tanti pezzi con errori casuali entro la tolleranza |
| **Piastrina λ/4** | tratto di adattamento a quarto d'onda tra guida circolare e rettangolare |
| **Piastrina ottimizzata insieme al feed** | piastrina dimensionata con openEMS insieme al feed, perché l'S11 totale (guida → piastrina → feed) sia il più basso possibile |
| **Trasformatore a gradini** | due o tre finestre rettangolari in fila, ognuna lunga circa λg/4: banda più larga e quote meno critiche |
| **UG-387 / IEEE 1785.2** | flange rotonde delle guide millimetriche; la IEEE 1785.2 aggiunge spine di precisione sopra i 110 GHz |
| **DXF / G-code** | disegno 2D per CAM / programma ISO per il controllo numerico della macchina |
| **Placcatura, Ra, Rq** | strato d'argento o d'oro sull'interno; rugosità media aritmetica e quadratica (Rq ≈ 1.25 Ra) |
| **Lamatura / svasatura** | sede a fondo piano per una testa cilindrica / sede conica per una testa piana |
| **6H, H7, m6** | classi di tolleranza ISO per filetti interni, fori e spine |
| **Sun noise / Y** | rapporto tra il rumore puntando il Sole (o il terreno) e il cielo freddo |

## 26. Tutorial passo passo: W2IMU a 24 GHz con corpo pieno fino alla piastrina

In questo capitolo costruiamo un progetto completo dall'inizio alla fine, schermata per schermata: un feed **W2IMU dual-mode a 24.048 GHz** per la parabola offset **Channel Master Type 243 da 240 cm**, con l'esterno lavorato a CNC come **corpo pieno fino alla piastrina** (Proposta 1), la **piastrina λ/4 avvitata alla base del feed con 4 viti M2 a brugola in lamatura**, la verifica **full-wave con openEMS a 100 celle/λ** e infine i **file per l'officina CNC** (STEP, PDF e pacchetto per il preventivo). Tutte le immagini sono catture reali di mm-FeedLab; i numeri che vedi sono quelli che ottieni ripetendo gli stessi passi. I tutorial a 122 GHz (§27) e a 241 GHz (§28) mostrano le funzioni nuove delle bande millimetriche.

### 26.1 Frequenza: la banda

Nella barra laterale apri **Banda** e scegli **24.048 GHz (1.2 cm)**. Sotto compare la banda, 1.2 cm (λ = 12.466 mm): tutte le quote del feed sono proporzionali a λ.

![Barra laterale: banda 24.048 GHz, λ = 12.466 mm]({IMG}/tut_t01_band.jpg)

### 26.2 Materiale del feed

Sempre nella barra laterale scegli **Materiale del feed**. Per un pezzo fresato a CNC l'**Alluminio 6082/6061 T6** è la scelta più comune ed economica: sotto la tendina mm-FeedLab mostra la conducibilità σ e lo spessore pelle δ a questa frequenza, che entrano nel calcolo delle perdite. La guida d'ingresso (**WR-42**) e la forma della base (**Quadrata**, come la flangia) restano quelle proposte per la banda.

![Materiale Alluminio 6082/6061 T6, guida WR-42, base quadrata]({IMG}/tut_t01b_material.jpg)

### 26.3 La parabola

Nella scheda **🧭 Procedura guidata**, sotto **Parabola**, lascia **Catalogo commerciale (datasheet)**, scegli **Costruttore → Channel Master** e **Modello → Channel Master Type 243 2.4 m**. A destra compaiono i dati della parabola: offset, D 2400 mm, f/D equivalente visto dal feed **0.691**, angolo di apertura **79.6°**, guadagno al 60 % e perdita di Ruze per la precisione della superficie. Polarizzazione **Lineare**, obiettivo **Massimo G/T (RX, EME, sole)**, mezzi di costruzione **Tornio / CNC**.

![Procedura guidata: Channel Master Type 243 da 2.4 m, f/D equivalente 0.691]({IMG}/tut_t02_dish.jpg)

### 26.4 L'illuminazione

**Illuminazione della parabola → Automatica (consigliata)**: mm-FeedLab sceglie il taper al bordo migliore per l'obiettivo G/T. Se vuoi un taper preciso scegli *Taper al bordo scelto da me* e muovi il cursore.

![Illuminazione automatica della parabola]({IMG}/tut_t03_illumination.jpg)

### 26.5 Il feed: classifica e scelta del W2IMU

Premi **🔎 Trova il feed migliore**: mm-FeedLab progetta e simula ogni tipo di feed per questa parabola e li mette in classifica. Nella tendina della classifica scegli **W2IMU dual-mode** (anche se non è il primo: qui vogliamo proprio questo feed) e premi **➡️ Usa questo feed**.

![Classifica dei feed per la Channel Master 243 e scelta del W2IMU dual-mode]({IMG}/tut_t04_ranking.jpg)

La barra laterale ora riassume parabola e feed scelti.

![Barra laterale con parabola offset D 2400 mm e feed W2IMU dual-mode]({IMG}/tut_t05_sidebar.jpg)

### 26.6 Il progetto del feed

La scheda **📐 Progetto feed** mostra le quote calcolate (diametro della guida d'ingresso, diametro dell'apertura, semi-angolo e lunghezza del cono, sezione di fase), la sezione assiale e la vista dalla bocca.

![Progetto feed del W2IMU a 24.048 GHz]({IMG}/tut_t06_design.jpg)

### 26.7 Esterno a CNC: corpo pieno fino alla piastrina (Proposta 1)

Apri **🛠️ Lavorazione CNC dell'esterno**: le miniature mostrano le opzioni che danno davvero un pezzo diverso. Di partenza è scelta *Parete costante* (il tubo segue l'interno).

![Opzioni di lavorazione CNC dell'esterno]({IMG}/tut_t07_cnc.jpg)

Clicca sulla miniatura **Proposta 1: cilindro pieno fino alla fine del 1° cono** (o sul pulsante corrispondente): sul W2IMU, che ha un solo cono, l'esterno diventa un cilindro pieno per tutta la lunghezza, come un feed tornito dal pieno. L'interno non cambia, quindi le prestazioni elettriche restano le stesse.

![Proposta 1 scelta: cilindro pieno per tutta la lunghezza]({IMG}/tut_t08_cnc_option1.jpg)

Con il corpo pieno fino in fondo **non c'è più una base separata**: il campo *Spessore base del feed* è disattivato e dice «nessuna base: fondo del cilindro pieno». Le viti della piastrina entreranno in fori ciechi nel fondo del cilindro. Nelle note sotto la sezione mm-FeedLab conferma la lunghezza totale (74.28 mm) e il diametro d'ingombro (Ø25.85 mm).

![Quote del feed: base fusa nel cilindro pieno]({IMG}/tut_t09_base_merged.jpg)

### 26.8 Simulazione rapida, lobo e modello 3D

La scheda **📈 Simulazione & S11** calcola in pochi secondi (mode matching) S11, diagrammi di radiazione, efficienza sulla parabola e centro di fase.

![Simulazione rapida: S11 sulla banda]({IMG}/tut_t10_sim.jpg)

![Diagrammi di radiazione nei piani E e H]({IMG}/tut_t11_sim_pattern.jpg)

![Efficienza sulla parabola e centro di fase]({IMG}/tut_t12_sim_eff.jpg)

**🌐 Lobo 3D** mostra il lobo del feed e la parabola illuminata; **🧊 Modello 3D** il pezzo vero, già con il corpo pieno (trascina per ruotarlo, zoom coi pulsanti della barra del grafico).

![Lobo 3D del feed]({IMG}/tut_t13_lobe3d.jpg)

![Modello 3D del feed con corpo pieno]({IMG}/tut_t14_model3d.jpg)

### 26.9 Montaggio: piastrina avvitata con viti M2 in lamatura

Nella scheda **🔩 Montaggio** scegli **Viti → Metriche (M)** e lo schema **Piastrina avvitata alla base del feed con viti in lamatura (guida avvitata alla piastrina)**: la guida WR-42 si avvita alla piastrina (fori della flangia filettati M3 nella piastrina) e 4 viti a brugola, con la testa nella lamatura della piastrina dal lato guida, fissano la piastrina al feed. A destra lo schema in sezione con i numeri dei pezzi.

![Schema di montaggio: piastrina avvitata alla base del feed con viti in lamatura]({IMG}/tut_t15_mount_scheme.jpg)

Apri **⚙️ Avanzate: fori, filetti, lamature, viti, piastrina**. La prima scheda, *Fori della base del feed*, riassume i fori che mm-FeedLab ha impostato da solo.

![Avanzate: fori della base del feed]({IMG}/tut_t16_mount_adv_holes.jpg)

Nella scheda **🔩 Viti guida → piastrina** restano le viti della flangia WR-42 (M3), filettate nella piastrina.

![Viti della guida filettate nella piastrina]({IMG}/tut_t17_mount_guide_screws.jpg)

Nella scheda **🟣 Viti piastrina → feed** lascia spuntato *4 viti piastrina → feed (nei 4 punti liberi)*, scegli **M2** e la testa **A brugola con lamatura (ISO 4762)**. mm-FeedLab propone la lamatura standard (Ø4.4 × 2.1 mm): sotto la testa restano 1.49 mm di piastrina, più del millimetro che mm-FeedLab chiede a 24 GHz, quindi nessun avviso.

![Viti piastrina → feed M2 a brugola in lamatura]({IMG}/tut_t18_mount_m2.jpg)

La scheda **⬛ Piastrina: misure** mostra la misura esterna della piastrina, che con la Proposta 1 è larga quanto il cilindro (25.85 mm), e il suo spessore λ/4 (3.59 mm).

![Misure della piastrina]({IMG}/tut_t19_mount_plate_size.jpg)

Sotto, **Viti consigliate** dà le viti da comprare con lunghezze commerciali: M3×8 a brugola per la guida (con una rondella) e **4 × M2×10 ISO 4762** per la piastrina, con quanto filetto lavora nel feed. Le due viste 3D mostrano la piastrina e il fondo del feed forato.

![Viti consigliate con lunghezze commerciali]({IMG}/tut_t20_mount_screws.jpg)

![Piastrina e feed forato in 3D]({IMG}/tut_t21_mount_3d.jpg)

Il **🔍 Dettaglio 3D dell'accoppiamento piastrina – feed** mostra le viti al loro posto, anche da sotto, e la tabella dei fori.

![Dettaglio 3D dell'accoppiamento]({IMG}/tut_t22_mount_detail.jpg)

![Dettaglio visto da sotto: teste M2 nelle lamature]({IMG}/tut_t23_mount_detail_below.jpg)

![Tabella dei fori]({IMG}/tut_t24_mount_holes.jpg)

### 26.10 Piastrina WR e disegno

La scheda **🔲 Piastrina WR** riporta le quote della piastrina λ/4 (apertura rettangolare WR-42 → tondo del feed) e i suoi file.

![Piastrina λ/4 WR-42]({IMG}/tut_t25_plate.jpg)

In **📄 Disegno & STEP** controlla materiale, titolo e tolleranza generale (±0.1 mm a 24 GHz) e premi **📄 Genera PDF**.

![Disegno & STEP del feed]({IMG}/tut_t26_drawing.jpg)

### 26.11 Verifica full-wave con openEMS a 100 celle/λ

Apri **🖥️ Full-wave openEMS**. Nella scheda **① Installazione openEMS** mm-FeedLab verifica che openEMS sia installato (la prima volta segui le istruzioni della stessa scheda, vedi il capitolo 16).

![openEMS installato]({IMG}/tut_t27_openems_install.jpg)

Nella scheda **② Nuova analisi** imposta: **Singola simulazione**, **banda ±5 %** (portala da 10 a 5), 3 frequenze del lobo, fine simulazione −40 dB, **100 celle per λ** (il valore consigliato per questa banda), sfera completa a f0, aria attorno al feed 0.5 λ, 20 celle per λ in aria, gradazione 1.4 e **Simmetria → mezzo modello (parete PEC x = 0)**: per un feed a simmetria di rotazione dà lo stesso risultato del modello intero con metà RAM e tempo.

![Nuova analisi openEMS: 100 celle/λ, mezzo modello]({IMG}/tut_t28_openems_new.jpg)

Più in basso mm-FeedLab stima celle, RAM e durata; premi **▶️ Avvia in background**. La simulazione gira mentre continui a usare l'app; per questo feed sono circa 27 milioni di celle e, secondo la stima di mm-FeedLab, circa 6 ore su un PC da tavolo tipico.

![Stima delle risorse e avvio della simulazione]({IMG}/tut_t29_openems_new2.jpg)

### 26.12 I risultati openEMS

Quando la simulazione è finita la scheda **③ Simulazioni** la segna come completata.

![Simulazione openEMS completata]({IMG}/tut_t32_openems_done.jpg)

Nella scheda **④ Risultati** scegli la simulazione: mm-FeedLab mostra S11 full-wave, diagrammi di radiazione, efficienza sulla parabola e il confronto con il simulatore rapido. Per questo feed: **S11 −28.5 dB** a 24.048 GHz (sotto −20 dB su tutta la banda simulata, 22.85–25.25 GHz), **efficienza sulla parabola 70.9 %**, direttività del feed 14.84 dBi, guadagno 54.14 dBi, G/T 33.31 dB/K, centro di fase +0.95 mm. L'S11 full-wave (linea continua) segue quello del simulatore rapido (tratteggio): il progetto è confermato prima di tagliare il metallo. Questa simulazione (25.2 milioni di celle) è durata 56 minuti su un server cloud a 4 core.

![Risultati openEMS: S11 full-wave]({IMG}/tut_t33_openems_results.jpg)

![Risultati openEMS: diagrammi di radiazione]({IMG}/tut_t34_openems_results2.jpg)

![Risultati openEMS: efficienza e confronto]({IMG}/tut_t35_openems_results3.jpg)

### 26.13 I file per la CNC

Nella scheda **📦 Output di progetto** si procede in tre passi, nell'ordine. Primo: **🛠️ Verifica la fattibilità meccanica**, che controlla spessori, fori, lamature, filetti e viti del feed e della piastrina: qui tutto verde, pronto per la produzione (la rondella sotto le viti M3 della guida è indicata tra i controlli).

![Fattibilità meccanica: pronto per la produzione?]({IMG}/tut_t36_feasibility.jpg)

![Fattibilità meccanica, dettaglio]({IMG}/tut_t37_feasibility2.jpg)

Secondo: spunta **✅ Seleziona tutto (pacchetto completo)** e premi **⚙️ Genera**: mm-FeedLab prepara disegni PDF, STEP, STL, report e file di progetto, che puoi scaricare uno per uno o tutti insieme in un ZIP.

![Scelta dei file da generare]({IMG}/tut_t38_outputs_select.jpg)

![File generati pronti da scaricare]({IMG}/tut_t39_outputs_files.jpg)

Terzo: **💶 Quanto costa farlo?** dà una STIMA del prezzo di feed e piastrina (1 pezzo e 10 pezzi, Asia, Europa, USA); **📦 Prepara il pacchetto (STEP + PDF)** crea lo ZIP con i due STEP e i due PDF da caricare sul sito di un servizio CNC online per avere il preventivo vero.

![Stima del prezzo]({IMG}/tut_t40_cost.jpg)

![Pacchetto STEP + PDF per il preventivo]({IMG}/tut_t41_package.jpg)

Il feed è progettato, verificato full-wave e pronto per l'officina. Il capitolo 29 mostra come ordinarlo su JLCCNC, insieme alla piastrina, con un ordine economico. A pezzo costruito, carica l'S11 misurato e il Sun noise nella scheda **🧪 Misure vs simulazione** (capitolo 18).

## 27. Tutorial: Pickett-Potter a 122 GHz per una offset da 65 cm

Un feed **Pickett-Potter a 122.25 GHz** per la offset **Fuba DAA 650**, in **rame**, con guida **WR-8**, piastrina a **2 gradini in un pezzo unico**, verifica delle tolleranze in micrometri e file per la CNC. Le immagini sono catture reali di mm-FeedLab.

### 27.1 Banda, materiale e guida

Nella barra laterale scegli **Banda → 122.25 GHz (2.5 mm)**, **Materiale del feed → Rame OFHC (Cu-ETP)** e **Guida d'onda, flangia rotonda → WR-8** (flangia UG-387/U mod., base del feed circolare). Sotto il materiale mm-FeedLab mostra la profondità di penetrazione: 0.19 µm a questa frequenza.

![Barra laterale: 122.25 GHz, rame, WR-8]({IMG}/t122_01_sidebar.jpg)

### 27.2 La parabola e il feed

In **🧭 Procedura guidata** scegli **Catalogo → Fuba → DAA 650**: offset da 600 × 650 mm, f/D equivalente 0.70, angolo di apertura 78.4°. Obiettivo **Massimo G/T**, illuminazione **Automatica**. Premi **🔎 Trova il feed migliore**: il primo della classifica è il **Pickett-Potter** (η stimata 78.9 %). Sceglilo e premi **➡️ Usa questo feed**.

![Classifica dei feed per la DAA 650 a 122 GHz]({IMG}/t122_03_ranking.jpg)

### 27.3 La banda ora è fissa

Da questo momento la banda non si cambia più: se scegli un'altra banda, mm-FeedLab la rifiuta con l'avviso giallo e propone **🧭 Riparti dalla procedura guidata** (§6.5). Lascia 122.25 GHz.

![Cambio banda rifiutato]({IMG}/t122_04_band_locked.jpg)

### 27.4 Simulazione e sistema parabola + feed

In **📈 Simulazione & S11** guarda S11 e lobi. Nel riquadro **🛰️ Sistema parabola + feed** scegli **Finitura interna → Tornito fine (Ra 0.4 µm)** e **Lunghezza guida → 30 mm** di WR-8 fino al preamplificatore. Con 30° di elevazione e 1.6 dB di attenuazione zenitale: **η del sistema 62.7 %**, **guadagno 55.7 dBi**, **G/T 32.0 dB/K**. La riga sotto dice che la rugosità raddoppia quasi le perdite (×1.94) e che i 30 mm di WR-8 perdono 0.21 dB: accorciare la guida conta più della finitura.

![Sistema parabola + feed a 122 GHz]({IMG}/t122_07_system.jpg)

### 27.5 Montaggio e piastrina a 2 gradini

In **🔩 Montaggio** lascia lo schema **— consigliato** per la flangia rotonda. In **🔲 Piastrina WR** scegli **Numero di gradini → 2** e **Lavorazione → pezzo unico fresato dai due lati**: il gradino 1 si fresa dal lato WR, il gradino 2 dal lato feed, profondità 0.632 e 0.624 mm ± 0.015, fresa Ø0.3 mm (R0.15 negli angoli).

![Piastrina a 2 gradini in un pezzo unico]({IMG}/t122_10_plate.jpg)

Sotto, le finestre ingrandite e i **gradini in 3D**, aperti di un quarto.

![Gradini in 3D]({IMG}/t122_12_plate_3d.jpg)

### 27.6 openEMS: piastrina ottimizzata insieme al feed

In **🖥️ Full-wave openEMS → ② Nuova analisi** scegli **Tipo di analisi → Piastrina ottimizzata con il feed**, lascia **100 celle/λ** e avvia. mm-FeedLab simula guida WR-8 + piastrina + feed più volte e corregge i due gradini finché l'S11 totale scende sotto −40 dB. Alla fine la scheda 🔲 Piastrina WR usa da sola la piastrina trovata (§14.2).

![Piastrina ottimizzata con il feed: impostazioni e stima]({IMG}/t122_13_openems_joint.jpg)

### 27.7 Tolleranze in micrometri

In **🎛️ Laboratorio → 📏 Tolleranze in banda millimetrica** lascia **±10 µm** e **UG-387 con spine standard (71 µm)**, poi **🎲 Analizza feed + piastrina + flangia**. Resa 100 %, S11 tipico −29.6 dB, peggiore −25.9 dB. **Chi pesa di più sull'S11**: lo spostamento della flangia WR-8 (−31.9 dB), poi la piastrina (−36.7 dB), molto meno il feed (−54.8 dB).

![Monte Carlo feed + piastrina + flangia a 122 GHz]({IMG}/t122_16_mmtol_result.jpg)

### 27.8 I file per la CNC

In **📦 Output di progetto** spunta le cinque caselle di **Lavorazione CNC** (DXF e G-code per tornio e fresa, scheda utensili) insieme ai disegni e agli STEP, e premi **⚙️ Genera**. Nella cartella output trovi `…_tornio.dxf`, `…_tornio.nc`, `…_piastrina_fresa.dxf`, `…_piastrina_fresa.nc` e `…_cnc_consigli.txt`. Simula il G-code sulla tua macchina prima di lavorare (§17.6).

![File per la CNC generati]({IMG}/t122_20_outputs_files.jpg)

## 28. Tutorial: W2IMU a 241 GHz con piastrina a 3 gradini

Un feed **W2IMU dual-mode a 241.92 GHz** per la parabola prime focus **SHF Microwave da 300 mm, f/D 0.6**, in **rame argentato**, con guida **WR-4**, piastrina a **3 gradini** in piastrine impilate, flangia **IEEE 1785.2** e file per la CNC.

### 28.1 Banda, materiale e guida

Scegli **Banda → 241.92 GHz (1.2 mm)**, **Materiale → Rame argentato (Ag ≥ 3 µm)** (δ = 0.13 µm) e **Guida → WR-4** (1.092 × 0.546 mm, flangia UG-387/U mod.).

![Barra laterale: 241.92 GHz, rame argentato, WR-4]({IMG}/t241_01_sidebar.jpg)

### 28.2 La parabola e il feed

In **🧭 Procedura guidata** scegli **Catalogo → SHF Microwave → 300 mm f/D 0.6** (apertura 90.5°). A 241 GHz la classifica contiene solo **Skobelev** e la famiglia **W2IMU** (§7.7). Scegli **W2IMU dual-mode** e premi **➡️ Usa questo feed**. Da qui la banda resta fissa.

![Classifica a 241 GHz: solo Skobelev e W2IMU]({IMG}/t241_03_ranking.jpg)

### 28.3 Sistema parabola + feed

In **📈 Simulazione & S11 → 🛰️ Sistema parabola + feed** la configurazione è **Prime focus** (blocco del feed 8.9 mm). Scegli **Finitura interna → Lucidato (Ra 0.2 µm)**, lascia **3 µm** di argento e metti **20 mm** di WR-4 fino al preamplificatore. Risultato: **η 58.9 %**, **guadagno 55.3 dBi**, **G/T 31.1 dB/K**. I 20 mm di WR-4 perdono 0.32 dB, più del feed (0.05 dB): a 241 GHz il preamplificatore va attaccato alla flangia.

![Sistema parabola + feed a 241 GHz]({IMG}/t241_07_system.jpg)

### 28.4 Montaggio

In **🔩 Montaggio** lo schema consigliato per la flangia rotonda è **Viti della guida filettate nella base + pin**: le viti della guida (4-40 UNC, M2.5 con le metriche) attraversano flangia e piastrina e si avvitano nella base; i pin della flangia allineano tutto.

![Montaggio a 241 GHz]({IMG}/t241_09_mount.jpg)

### 28.5 Piastrina a 3 gradini

In **🔲 Piastrina WR** scegli **Numero di gradini → 3**: tre piastrine impilate, centrate sulle spine. La tabella dà per ogni gradino a, b, R = 0.10 mm (fresa Ø0.2 mm) e la profondità con **±0.005 mm**.

![Piastrina a 3 gradini a 241 GHz]({IMG}/t241_10_plate.jpg)

![Gradini in 3D, piastrine impilate]({IMG}/t241_12_plate_3d.jpg)

Poi, come a 122 GHz (§27.6), lancia in openEMS la **Piastrina ottimizzata con il feed** a 100 celle/λ: con 3 gradini cerca un S11 nullo in tre frequenze su f0 ± 2 %.

### 28.6 Tolleranze e flangia IEEE 1785.2

In **🎛️ Laboratorio → 📏 Tolleranze in banda millimetrica** metti **±5 µm** e **IEEE 1785.2 con spine di precisione**, poi **🎲 Analizza feed + piastrina + flangia**. Resa 100 %, S11 tipico −29.7 dB, peggiore −26.5 dB. Con le spine di precisione la flangia pesa poco (−44.7 dB): ora contano la piastrina (−35.6 dB) e il feed (−39.4 dB). Prova anche **UG-387 con spine standard** per vedere quanto cambia.

![Monte Carlo a 241 GHz con flangia IEEE 1785.2]({IMG}/t241_16_mmtol_result.jpg)

### 28.7 Fattibilità e file per la CNC

In **📦 Output di progetto** premi **🛠️ Verifica la fattibilità meccanica**: tutto verde, pronto per la produzione.

![Fattibilità meccanica a 241 GHz]({IMG}/t241_18_feasibility.jpg)

Spunta i file di **Lavorazione CNC** e premi **⚙️ Genera**. Con 3 gradini il G-code e il DXF della fresa hanno un programma e una vista per ogni piastrina impilata. Sotto Ø1.5 mm la scheda utensili consiglia il tornio a fantina mobile o l'elettroformatura per il feed.

![File per la CNC a 241 GHz]({IMG}/t241_20_outputs_files.jpg)

Il feed è pronto per l'officina. A pezzo costruito, confronta le misure in **🧪 Misure vs simulazione** (capitolo 18).


## 29. Tutorial: ordinare su JLCCNC il feed a 24 GHz e la sua piastrina

Questo tutorial continua quello del capitolo 26: il **W2IMU a 24.048 GHz** con corpo pieno e la **piastrina λ/4** avvitata con 4 viti M2. Ora li facciamo costruire da **JLCCNC** (Shenzhen, Cina), uno dei servizi elencati in **🌍 Officine CNC online**, con un ordine **economico**: alluminio normale (**6061**), **tolleranze standard**, **filettature sì**, nessuna opzione costosa e finitura **solo liscia di macchina**, senza trattamenti. mm-FeedLab non ha accordi commerciali con JLCCNC e non invia nessun file: l'ordine lo fai tu sul sito. Le voci del sito sono quelle di dicembre 2026 e possono cambiare nome; il senso resta lo stesso.

### 29.1 Le tolleranze standard bastano?

Di serie JLCCNC lavora con la tolleranza generale **ISO 2768-m** (classe media): ±0.1 mm fino a 6 mm, **±0.2 mm da 6 a 30 mm**, ±0.3 mm da 30 a 120 mm. Il disegno di mm-FeedLab a 24 GHz chiede ±0.1 mm: per un'officina è una richiesta più stretta, che può far salire il prezzo. Prima di ordinare controlla che al feed basti la classe standard: in **🎛️ Laboratorio → 🎯 Tolleranze di lavorazione e resa** metti **Tolleranza di lavorazione ± 0.200 mm** e premi **🎲 Analizza tolleranze**.

![Monte Carlo con ±0.2 mm: resa 100 %]({IMG}/tut_j01_tolerance.jpg)

Con ±0.2 mm su tutte le quote la **resa è 100 %**: la perdita media di G/T è **−0.008 dB**, l'efficienza resta tra 70.8 e 71.7 % e l'S11 peggiore (95 % dei pezzi) è **−26.0 dB**. La tabella delle quote critiche dice che il diametro della bocca B pesa più di tutte, ma ±0.2 mm gli va bene; per l'ingresso A e la sezione di fase C basterebbe anche ±0.5 mm. A 24 GHz l'ordine economico non costa niente in prestazioni.

![Quote critiche e tolleranza consigliata con ±0.2 mm]({IMG}/tut_j02_tolerance2.jpg)

Anche la finitura liscia di macchina basta: con l'interno a Ra 3.2 µm, invece che lucidato a Ra 0.2 µm, le perdite del feed passano da 0.016 a 0.028 dB, cioè meno di 1 K di rumore in più. Per questo non serve chiedere la lucidatura interna, che si paga a parte.

### 29.2 Il disegno con la tolleranza standard

In **📄 Disegno & STEP** porta la **Tolleranza generale di lavorazione** a **0.200** e scrivi il materiale **in inglese**, perché il disegno lo legge un'officina cinese: per esempio `Aluminium 6061-T6, as machined, smooth, deburred, no anodizing`. Poi premi **📄 Genera PDF**. Le quote dei fori non cambiano: filetti ISO 6H, passanti +0.1/0, lamature +0.2/0.

![Disegno & STEP: tolleranza ±0.2 mm e materiale in inglese]({IMG}/tut_j03_drawing_tol.jpg)

L'unica quota che resta più stretta è lo **spessore λ/4 della piastrina** (±0.087 mm, segnato «critico»): è quella che fa l'adattamento, lasciala com'è. È pochissimo sotto il ±0.1 mm della classe m per quello spessore.

### 29.3 Il pacchetto per l'ordine

In **📦 Output di progetto**, sotto **💶 Quanto costa farlo?**, premi **📦 Prepara il pacchetto (STEP + PDF)** e poi **⬇️ Scarica il pacchetto (ZIP)**. La stima di mm-FeedLab per l'Asia è di circa 50 € per un pezzo di feed + piastrina; il prezzo vero lo dà JLCCNC.

![Stima del prezzo e pacchetto per il preventivo]({IMG}/tut_j04_package.jpg)

Lo ZIP contiene quattro file, due per ogni pezzo, con **lo stesso nome** per lo STEP e il PDF dello stesso pezzo, come chiede JLCCNC:

| File | Cosa contiene |
|---|---|
| `w2imu_24p048GHz.stp` | il feed in 3D: tutta la lavorazione |
| `w2imu_24p048GHz.pdf` | disegno del feed; il foglio 2 dà i 4 fori filettati M2 (preforo Ø1.6 prof. 10, filetto prof. 8.8) |
| `plate_WR-42_24p048GHz_V.stp` | la piastrina in 3D |
| `plate_WR-42_24p048GHz_V.pdf` | disegno della piastrina: 4 fori M3 filettati passanti (preforo Ø2.5) per la flangia WR-42 e 4 fori Ø2.4 con lamatura Ø4.4 per le viti M2 |

Nello STEP i fori filettati sono disegnati al **diametro del preforo**: è proprio quello che vuole JLCCNC, che fa il filetto leggendo il PDF.

![Foglio dei fori filettati del feed: 4 × M2]({IMG}/tut_j06_drawing_feed.jpg)

![Disegno della piastrina: M3 filettati e lamature per le M2]({IMG}/tut_j07_drawing_plate.jpg)

### 29.4 L'ordine su JLCCNC, passo per passo

**1.** Apri **jlccnc.com** (dal link in **🌍 Officine CNC online**) e crea un account: serve per ritrovare i file e seguire l'ordine.

**2.** Premi **Get Instant Quote** e carica i quattro file (o lo ZIP). JLCCNC abbina STEP e PDF con lo stesso nome e fa **una riga per ogni pezzo**: feed e piastrina si ordinano separati, mai come assieme.

**3.** Per **ogni pezzo** scegli le opzioni economiche:

| Voce sul sito | Scegli | Perché |
|---|---|---|
| Material | **Aluminum 6061** | l'alluminio normale, il più economico; il 7075 costa di più e conduce meno |
| Surface finish | **As machined** (liscio di macchina) | la finitura più economica: il pezzo esce liscio dalla macchina e viene sbavato; niente anodizzazione (isola le superfici), niente sabbiatura (bead blasting) |
| Threads | **Yes** | i fori M2 del feed e M3 della piastrina vanno filettati; le misure sono nel PDF |
| Tolerance | **standard** (ISO 2768-m) | non chiedere tolleranze più strette: a 24 GHz bastano (§29.1) |
| Roughness / aspetto | **standard** (Ra 3.2 µm) | Ra 1.6 o 0.8 costano di più e qui non servono |
| Quantity | **1** (o quanti ne vuoi, fino a 20) | oltre 20 pezzi il prezzo non è automatico |

Non aggiungere niente altro: niente **Mirror polishing**, niente anodizzazione colorata, niente marcatura laser, niente rapporto di misura (inspection report), niente spedizione espressa se non ti serve. Ognuna di queste voci fa salire il prezzo.

**4.** Nelle **note dell'ordine** (remark) scrivi in inglese:

`General tolerance ISO 2768-m on all dimensions. Threads per PDF: M2 (feed) and M3 (plate), ISO 6H. As machined, deburred, smooth. No anodizing, no bead blasting.`

Così l'officina non legge il «precisione λ/100» del cartiglio come una tolleranza speciale.

**5.** Spunta l'accettazione delle condizioni e invia con **Review Before Payment**: un tecnico controlla i file in 2–4 ore lavorative (lun–sab, ora di Pechino) e ti manda il preventivo definitivo. Paghi solo dopo, con PayPal o carta.

**6.** Controlla nel preventivo che materiale, filetti e finitura siano quelli scelti, poi paga. Lo stato dell'ordine si segue dal sito.

### 29.5 Quando arrivano i pezzi

- Controlla con il calibro i diametri A (Ø9.47 mm) e B (Ø21.85 mm) e lo spessore della piastrina (3.59 mm).
- Prova le viti: 4 × **M2×10 ISO 4762** per la piastrina e le **M3** della flangia WR-42 (§26.9).
- Monta il feed e misura l'S11 o il rumore del sole; confronta le misure in **🧪 Misure vs simulazione** (capitolo 18).


*mm-FeedLab è software libero (GNU GPL v3.0 o successiva), © 2026 Ivan De Cesaris, IZ0JNY, senza alcuna garanzia: i risultati sono stime di progetto da verificare con simulazione full-wave e misure. Fonti: W1GHZ Online Microwave Antenna Book, design guide OE2IGL, Balanis, Kildal e i lavori elencati nella scheda Credits.*
