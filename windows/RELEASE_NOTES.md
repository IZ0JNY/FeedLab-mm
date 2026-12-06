## mm-FeedLab 0.4 per Windows e Linux / for Windows and Linux (in preparazione / in preparation)

**Installazione / Installation:** Windows: `mm-FeedLab-Setup-0.4.exe` (senza diritti di amministratore / no admin rights) oppure / or `mm-FeedLab-0.4-portable.zip`. Linux: `mm-FeedLab-0.4-x86_64.AppImage` (`chmod +x`, poi doppio clic / then double-click). Controllo del file scaricato / check the download: `SHA256SUMS.txt`.

### 🇮🇹 Novità
- **mm-FeedLab**: prima versione del programma per le bande millimetriche, numerata come FeedLab cm. Nasce da FeedLab 1.1.0 con il motore comune FeedLab-core.
- **Bande con la designazione IEEE Std 521-2019**: 24 GHz K, 47 GHz V, 76 GHz W, 122/134/241 GHz «mm»; i 10 GHz (X) restano selezionabili, ma non sono una banda millimetrica.

### 🇬🇧 What's new
- **mm-FeedLab**: first version of the program for the millimetre-wave bands, numbered like FeedLab cm. Born from FeedLab 1.1.0 with the shared FeedLab-core engine.
- **Bands with their IEEE Std 521-2019 designation**: 24 GHz K, 47 GHz V, 76 GHz W, 122/134/241 GHz "mm"; 10 GHz (X) can still be selected, but it is not a millimetre-wave band.

## FeedLab 1.1.0 per Windows e Linux / for Windows and Linux

**Installazione / Installation:** Windows: `FeedLab-Setup-1.1.0.exe` (senza diritti di amministratore / no admin rights) oppure / or `FeedLab-1.1.0-portable.zip` → `FeedLab.bat`. Linux: `FeedLab-1.1.0-x86_64.AppImage` (`chmod +x`, poi doppio clic / then double-click). Controllo del file scaricato / check the download: `SHA256SUMS.txt`.

### 🇮🇹 Novità
- **Lavorazione CNC dell'esterno: solo le proposte che cambiano il pezzo.** Se non ce n'è nessuna FeedLab scrive «Non ci sono opzioni disponibili». Si sceglie anche cliccando sulla miniatura.
- **Proposte CNC nuove per coffee-can, VE4MA, Chaparral, corrugato assiale e feed a tubo dritto**: corpo pieno largo quanto la base e la piastrina, oppure raccordo conico dal bordo della base al choke, al disco corrugato o alla bocca. Interno invariato.
- **Nessuna base con il corpo pieno fino in fondo**: lo spessore della base non si sceglie più, le viti della piastrina vanno in fori ciechi nel fondo del cilindro.
- **Vite guida → piastrina a scelta** tra tutte le viti metriche e UNC, con avvisi gialli.
- **Pin delle flange tonde (47–134 GHz) corti come quelli veri** (2,54 mm) e spaccato del montaggio tondo.
- **📦 Output di progetto in ordine**: 1) fattibilità meccanica, 2) Genera i file, 3) stima del prezzo e pacchetto per il preventivo.
- **3D che ruotano in tutte le direzioni**, lobo 3D intero, avviso giallo per il corrugato assiale a 122/134 GHz, invito a openEMS solo quando cambia la geometria del feed.
- **Nessuna nota gialla openEMS per una banda a −20 dB più larga dello sweep** (la riga dei risultati la segna già con «+»).
- **Avviso lamatura** solo dal 70 % dello spessore della piastrina (a 24 GHz quando sotto la testa resta meno di 1 mm); una rondella sotto le viti della guida non è più un avviso (e si vede nel 3D); a 24 GHz la scelta automatica passa a viti M2 Phillips con la stessa soglia di 1 mm.
- **Bande col nome radioamatoriale**: nella barra laterale «24.048 GHz (1.2 cm)» e sotto la banda (3 cm, 1.2 cm, 6 mm, 4 mm, 2.5 mm, 2 mm) al posto della lunghezza d'onda.
- **💙 Sostieni FeedLab** nei Credits: donazione con PayPal (Alluminio 5 €, Ottone 10 €, Rame 20 €, Argento 50 €, Oro 100 € o offerta libera).
- **Manuali IT/EN con un tutorial passo passo** (capitolo 26): un W2IMU a 24 GHz per una parabola da 240 cm, dalla banda ai file per la CNC, con corpo pieno, viti M2 in lamatura e verifica openEMS a 100 celle/λ.

### 🇬🇧 What's new
- **CNC machining of the outside: only the options that change the part.** When none does, FeedLab says «No options available». You can also choose by clicking the thumbnail.
- **New CNC options for coffee-can, VE4MA, Chaparral, Axial Corrugated and straight-tube feeds**: solid body as wide as the base and the plate, or a conical transition from the edge of the base to the choke, the corrugated disc or the mouth. Inside unchanged.
- **No base with the solid body all the way down**: the base thickness is no longer chosen, the plate screws go into blind holes in the bottom of the cylinder.
- **Waveguide → plate screw of your choice** among all metric and UNC screws, with yellow warnings.
- **Round-flange pins (47–134 GHz) as short as real ones** (2.54 mm) and a round assembly cut-away.
- **📦 Project outputs in order**: 1) mechanical feasibility, 2) Generate the files, 3) price estimate and package for the quote.
- **3D views that rotate in every direction**, whole 3D pattern, yellow warning for the Axial Corrugated at 122/134 GHz, openEMS invitation only when the feed geometry changes.
- **No yellow openEMS note for a −20 dB band wider than the sweep** (the results line already marks it with «+»).
- **Counterbore warning** only from 70 % of the plate thickness (at 24 GHz when less than 1 mm is left under the head); one washer under the waveguide screws is no longer a warning (and it is drawn in the 3D); at 24 GHz the automatic choice moves to M2 Phillips screws with the same 1 mm limit.
- **Ham band names**: in the sidebar «24.048 GHz (1.2 cm)» and, below, the band (3 cm, 1.2 cm, 6 mm, 4 mm, 2.5 mm, 2 mm) instead of the wavelength.
- **💙 Support FeedLab** in the Credits: PayPal donation (Aluminium €5, Brass €10, Copper €20, Silver €50, Gold €100 or any amount).
- **IT/EN manuals with a step-by-step tutorial** (chapter 26): a 24 GHz W2IMU for a 240 cm dish, from the band to the files for the CNC, with a solid body, M2 screws in counterbores and an openEMS check at 100 cells/λ.

Requisiti / Requirements: Windows 10/11 64-bit; Linux x86_64 (glibc 2.31+).

---

## FeedLab 1.0.4 per Windows e Linux / for Windows and Linux

**Installazione / Installation:** Windows: `FeedLab-Setup-1.0.4.exe` (senza diritti di amministratore / no admin rights) oppure / or `FeedLab-1.0.4-portable.zip` → `FeedLab.bat`. Linux: `FeedLab-1.0.4-x86_64.AppImage` (`chmod +x`, poi doppio clic / then double-click). Controllo del file scaricato / check the download: `SHA256SUMS.txt`.

### 🇮🇹 Novità
- **Viti metriche di default a 10 e 24 GHz** (flange quadrate); con le flange rotonde da 47 GHz restano le UNC. La scelta fatta a mano resta anche cambiando banda.
- **Scheda 🔩 Montaggio riorganizzata**: opzioni avanzate in quattro schede (fori della base, viti guida → piastrina, viti piastrina → feed o pin, misure della piastrina) con piccole sezioni che mostrano cosa cambia; il controllo di produzione si apre col pulsante «🛠️ Verifica la fattibilità meccanica».
- **💶 Quanto costa farlo?**: STIMA del prezzo di feed e piastrina (Asia, Europa, USA; 1 e 10 pezzi), pacchetto ZIP con STEP e PDF per il preventivo ed elenco di officine CNC online. FeedLab non invia nessun file.
- **Lunghezza vera delle viti** nella nota del disegno, con rondelle piane quando nessuna lunghezza commerciale va bene; a 24 GHz con piastrina sottile un solo avviso per testa e lamatura.
- **Lavorazione CNC**: Proposta 1 = cilindro pieno per tutta la lunghezza (viti piastrina → feed da sotto), anteprime delle proposte, opzioni ben visibili.
- **Base del feed** automatica da 2,5 mm, evidenziata nella sezione del feed.
- **3D**: lobo 3D e parabola illuminata visibili anche su Windows; 3D del feed e della piastrina lisci con gli spigoli, senza assi; la rotella scorre sempre la pagina (Ctrl + rotella per lo zoom); modello 3D e disegno aggiornati subito dopo la scelta dello schema.
- Correzioni: quote leggibili nei disegni a 122 GHz; manuali IT/EN aggiornati.

### 🇬🇧 What's new
- **Metric screws by default at 10 and 24 GHz** (square flanges); round flanges from 47 GHz keep UNC. A choice made by hand is kept when you change band.
- **Reorganised 🔩 Assembly tab**: advanced options in four tabs (base holes, waveguide → plate screws, plate → feed screws or pins, plate sizes) with small sections showing what changes; the production check opens with the «🛠️ Check mechanical feasibility» button.
- **💶 What does it cost to make?**: price ESTIMATE of feed and plate (Asia, Europe, USA; 1 and 10 pieces), ZIP package with STEP and PDF for the quote and a list of online CNC workshops. FeedLab sends no file.
- **True screw length** in the drawing note, with flat washers when no commercial length fits; at 24 GHz with a thin plate a single warning for head and counterbore.
- **CNC machining**: Option 1 = solid cylinder over the whole length (plate → feed screws from below), previews of the options, clearly visible options.
- **Feed base** automatic from 2.5 mm, highlighted in the feed section.
- **3D**: 3D pattern and illuminated dish visible on Windows too; smooth feed and plate 3D views with edges, without axes; the wheel always scrolls the page (Ctrl + wheel to zoom); 3D model and drawing updated right after choosing the scheme.
- Fixes: readable dimensions in the 122 GHz drawings; IT/EN manuals updated.

Requisiti / Requirements: Windows 10/11 64-bit; Linux x86_64 (glibc 2.31+).

---

## FeedLab 1.0.3 per Windows e Linux / for Windows and Linux

**Installazione / Installation:** Windows: `FeedLab-Setup-1.0.3.exe` (senza diritti di amministratore / no admin rights) oppure / or `FeedLab-1.0.3-portable.zip` → `FeedLab.bat`. Linux: `FeedLab-1.0.3-x86_64.AppImage` (`chmod +x`, poi doppio clic / then double-click). Controllo del file scaricato / check the download: `SHA256SUMS.txt`.

### 🇮🇹 Novità
- **🏭 Controllo «pronto per la produzione»** nella scheda Montaggio e nel PDF del montaggio: fori allineati, viti e filetti, lunghezze delle viti, teste, pareti minime, lamature e interno RF; esito verde, giallo o rosso con la correzione per ogni problema.
- **Viti consigliate**: lunghezza commerciale per ogni gruppo di viti (es. «4 × M3×12», «4 × 4-40 UNC × 5/16"»), con rondella quando serve; schema di montaggio consigliato con il perché; campo per lo spessore della tua flangia della guida.
- **Piastrina avvitata alla base**: base del feed senza fori (predefinito) o con fori passanti di sfogo; avviso lamatura oltre il 40% della piastrina; esterno del feed ristretto sopra la base quando le teste delle viti finirebbero nella tromba (interno RF invariato); filetto M2 anche sulle flange rotonde; a 24 GHz su piastrine sottili viti M2 a testa cilindrica Phillips.
- **Fori nel 3D**: passando il cursore su un foro compaiono tipo, diametro, vite, lamatura o filetto con passo; filetti veri colorati; la rotella scorre la pagina, zoom con Ctrl + rotella.
- **Dettaglio 3D dell'accoppiamento**: pezzi trasparenti, feed e guida più lunghi, vista «Feed + piastrina montati, interi» accanto allo spaccato.
- **Schema di sezione con legenda numerata**; cambio banda robusto (piastrina e montaggio usano sempre la guida della banda scelta) ed errore di cutoff che dice quale guida, il suo cutoff e la misura minima.
- Correzioni: unità in mm, pollici solo su fori e viti UNC; nomi dei file in inglese con l'interfaccia in inglese; niente più rettangolo grigio intorno alla pagina; manuali IT/EN aggiornati.

### 🇬🇧 What's new
- **🏭 «Ready for production» check** in the Assembly tab and in the assembly PDF: hole alignment, screws and threads, screw lengths, heads, minimum walls, counterbores and RF interior; green, yellow or red result with the fix for each problem.
- **Recommended screws**: commercial length for each group of screws (e.g. «4 × M3×12», «4 × 4-40 UNC × 5/16"»), with a washer when needed; recommended assembly scheme with the reason; field for the thickness of your waveguide flange.
- **Plate screwed to the base**: feed base without holes (default) or with through relief holes; counterbore warning above 40% of the plate; outside of the feed narrowed above the base when the screw heads would end up in the horn (RF interior unchanged); M2 thread also on round flanges; at 24 GHz on thin plates M2 Phillips pan-head screws.
- **Holes in 3D**: hovering a hole shows type, diameter, screw, counterbore or thread with pitch; true coloured threads; the wheel scrolls the page, zoom with Ctrl + wheel.
- **3D coupling detail**: see-through parts, longer feed and waveguide, «Feed + plate assembled, whole» view next to the cut-away.
- **Section scheme with numbered legend**; robust band change (plate and assembly always use the waveguide of the chosen band) and a cutoff error that says which waveguide, its cutoff and the minimum size.
- Fixes: units in mm, inches only on holes and UNC screws; English file names with the English interface; no more grey rectangle around the page; IT/EN manuals updated.

Requisiti / Requirements: Windows 10/11 64-bit; Linux x86_64 (glibc 2.31+).

---

## FeedLab 1.0.2 per Windows e Linux / for Windows and Linux

**Installazione / Installation:** Windows: `FeedLab-Setup-1.0.2.exe` (senza diritti di amministratore / no admin rights) oppure / or `FeedLab-1.0.2-portable.zip` → `FeedLab.bat`. Linux: `FeedLab-1.0.2-x86_64.AppImage` (`chmod +x`, poi doppio clic / then double-click). Controllo del file scaricato / check the download: `SHA256SUMS.txt`.

### 🇮🇹 Novità
- **Flangia rotonda da 47 GHz in su** (flange MIL, WR-22 … WR-6): barra laterale «Guida d'onda, flangia rotonda», e lo stesso nella scheda Piastrina WR, nei disegni PDF e nel report.
- **Viti UNC di default**: le flange standard sono in pollici; con «Metriche (M)» FeedLab propone la vite metrica che passa nei fori standard (WR-90 M4, WR-75 … WR-34 M3, WR-28 e flange rotonde M2.5).
- **Viste 3D senza deformazioni**: proiezione ortografica, pezzo intero al 90% del riquadro; le piastrine rotonde non sembrano più curve e il lobo 3D si vede tutto.
- **Sezione assiale**: «Vista dalla bocca» accanto alla sezione, evidenziatore arancione sulla parte, niente scritte sopra il disegno.
- **📁 Apri dai miei feed**: elenco dei progetti salvati nella cartella output, accanto ad «Apri un file di progetto» e ai progetti del repository pubblico.
- **Lista feed senza trombe** (horn conico, tromba rettangolare, tromba diagonale).
- **Montaggio**: schema a dimensione fissa, pin argento, 3D dell'accoppiamento senza sfarfallio.
- **Installer Windows**: se FeedLab è già installato lo dice e sovrascrive il programma; la cartella output con i progetti resta.
- Correzioni: spessore di parete proposto almeno 2 mm; cambio banda dopo aver aperto un progetto; openEMS almeno 100 celle per λ; campi allineati; manuali IT/EN aggiornati.

### 🇬🇧 What's new
- **Round flange from 47 GHz up** (MIL flanges, WR-22 … WR-6): sidebar «Waveguide, round flange», and the same in the WR plate tab, in the PDF drawings and in the report.
- **UNC screws by default**: standard flanges are in inches; with «Metric (M)» FeedLab proposes the metric screw that fits the standard holes (WR-90 M4, WR-75 … WR-34 M3, WR-28 and round flanges M2.5).
- **3D views without distortion**: orthographic projection, whole part at 90% of the frame; round plates no longer look bent and the 3D pattern is shown whole.
- **Axial section**: «View from the mouth» next to the section, orange highlight on the part, no text over the drawing.
- **📁 Open from my feeds**: list of the projects saved in the output folder, next to «Open a project file» and the public repository projects.
- **Feed list without horns** (conical horn, rectangular horn, diagonal horn).
- **Assembly**: fixed-size scheme, silver pins, 3D coupling view without flicker.
- **Windows installer**: says when FeedLab is already installed and overwrites the program; the output folder with your projects is kept.
- Fixes: proposed wall thickness at least 2 mm; band change after opening a project; openEMS at least 100 cells per λ; aligned fields; IT/EN manuals updated.

Requisiti / Requirements: Windows 10/11 64-bit; Linux x86_64 (glibc 2.31+).

---

## FeedLab 1.0.1 per Windows e Linux / for Windows and Linux

**Installazione / Installation:** Windows: `FeedLab-Setup-1.0.1.exe` (senza diritti di amministratore / no admin rights) oppure / or `FeedLab-1.0.1-portable.zip` → `FeedLab.bat`. Linux: `FeedLab-1.0.1-x86_64.AppImage` (`chmod +x`, poi doppio clic / then double-click). Controllo del file scaricato / check the download: `SHA256SUMS.txt`.

### 🇮🇹 Novità
- **📦 Output di progetto: cartella output predefinita.** Con «💾 Salva anche nella cartella output» (attiva di default) i file generati vanno anche in `output\<nome file>\` dentro la cartella di FeedLab (su Linux accanto al file .AppImage). Se la cartella non è scrivibile (installazione per tutti gli utenti in Programmi) si usa `Documenti\FeedLab\output`. Il percorso viene mostrato, con il pulsante «📂 Apri la cartella».
- **🔩 3D accoppiamento piastrina – feed**: lamature e apertura λ/4 dal lato della guida, come nel disegno; niente più sfarfallio tra viti e filetti; viste 3D più larghe.
- **Sezione assiale**: passando il mouse su una quota la parte si colora di arancione e sul disegno compare il nome della quota.

### 🇬🇧 What's new
- **📦 Project outputs: default output folder.** With «💾 Also save to the output folder» (on by default) the generated files are also saved to `output\<file name>\` inside the FeedLab folder (on Linux next to the .AppImage file). If that folder is not writable (all-users install in Program Files) `Documents\FeedLab\output` is used. The path is shown, with an «📂 Open the folder» button.
- **🔩 3D plate – feed coupling**: counterbores and λ/4 aperture on the waveguide side, as in the drawing; no more flickering between screws and threads; wider 3D views.
- **Axial section**: hovering over a dimension highlights the part in orange and shows the dimension's name on the drawing.

Requisiti / Requirements: Windows 10/11 64-bit; Linux x86_64 (glibc 2.31+).

---

## FeedLab 1.0.0 per Windows e Linux / for Windows and Linux

**Installazione / Installation:** Windows: `FeedLab-Setup-1.0.0.exe` (senza diritti di amministratore / no admin rights) oppure / or `FeedLab-1.0.0-portable.zip` → `FeedLab.bat`. Linux: `FeedLab-1.0.0-x86_64.AppImage` (`chmod +x`, poi doppio clic / then double-click). Controllo del file scaricato / check the download: `SHA256SUMS.txt`.

### 🇮🇹 Novità
- **FeedLab 1.0.0**: prima versione stabile, senza più la dicitura BETA TEST (segue la 0.4.35).
- **☕ Offrimi un caffè**: FeedLab resta gratuito. Chi vuole sostenerlo può fare una donazione con PayPal dalla finestra **ℹ️ Credits** o da questa pagina (Alluminio, Ottone, Rame, Argento, Oro, Platino) e viene inserito tra gli sponsor nei crediti, il cui elenco è su GitHub ([SPONSORS.md](https://github.com/IZ0JNY/FeedLab/blob/main/SPONSORS.md)).
- **Manuale** italiano e inglese aggiornato.

### 🇬🇧 What's new
- **FeedLab 1.0.0**: first stable version, no longer labelled BETA TEST (follows 0.4.35).
- **☕ Buy me a coffee**: FeedLab stays free. Whoever wants to support it can make a PayPal donation from the **ℹ️ Credits** window or from this page (Aluminium, Brass, Copper, Silver, Gold, Platinum) and is listed among the sponsors in the credits, whose list is on GitHub ([SPONSORS.md](https://github.com/IZ0JNY/FeedLab/blob/main/SPONSORS.md)).
- Italian and English **manual** updated.

Requisiti / Requirements: Windows 10/11 64-bit; Linux x86_64 (glibc 2.31+).

---

## FeedLab 0.4.35 BETA TEST per Windows e Linux / for Windows and Linux

**Installazione / Installation:** Windows: `FeedLab-Setup-0.4.35.exe` (senza diritti di amministratore / no admin rights) oppure / or `FeedLab-0.4.35-portable.zip` → `FeedLab.bat`. Linux: `FeedLab-0.4.35-x86_64.AppImage` (`chmod +x`, poi doppio clic / then double-click). Controllo del file scaricato / check the download: `SHA256SUMS.txt`.

### 🇮🇹 Novità
- **Correzioni dal feedback di Barry VE4MA:**
  - **🧊 Modello 3D**: la **sezione a quarto** funziona anche con tromba rettangolare e tromba diagonale.
  - **Tromba rettangolare con la flangia vera**: la base è la flangia standard della guida scelta nella barra laterale (quadrata UBR/UG, rotonda MIL UG-383/385/387 dalla WR-22), con i fori della flangia e, sulle rotonde, i fori dei pin. Anche in STEP, STL e disegno PDF.
  - **Tromba diagonale con guida WR**: la base è la flangia della guida ruotata di 45°; l'apertura WR attraversa la base ed entra a gradino nella guida quadrata, così il campo E cade lungo la diagonale. Spiegato nella barra laterale e nelle schede Piastrina e Disegno.
  - **W2IMU e corrugato assiale OE2IGL**: la nota indica l'angolo di apertura completo per cui il feed è progettato (FeedLab lo ricava già dall'f/D). Con una parabola offset compare un avviso sull'F/D dei datasheet.
- **📦 Output di progetto riordinato**: **Seleziona tutto (pacchetto completo)** in cima, voci raggruppate (simulazioni, disegni meccanici, file di produzione, dati); il modello 3D della piastrina esce in STEP + STL; il PDF del feed contiene solo il disegno.
- **Manuale** italiano e inglese aggiornato. **Crediti**: Barry VE4MA per il feedback.

### 🇬🇧 What's new
- **Fixes from Barry VE4MA's feedback:**
  - **🧊 3D model**: the **quarter cut** also works with the rectangular horn and the diagonal horn.
  - **Rectangular horn with its real flange**: the base is the standard flange of the waveguide chosen in the sidebar (square UBR/UG, round MIL UG-383/385/387 from WR-22), with the flange holes and, on the round ones, the pin holes. Also in STEP, STL and the PDF drawing.
  - **Diagonal horn with a WR waveguide**: the base is the waveguide's flange rotated by 45°; the WR aperture goes through the base and steps into the square guide, so the E field lies along the diagonal. Explained in the sidebar and in the Plate and Drawing tabs.
  - **OE2IGL W2IMU and axial corrugated**: the note gives the full opening angle the feed is designed for (FeedLab already derives it from the f/D). With an offset dish a warning about the datasheet F/D appears.
- **📦 Project outputs reordered**: **Select all (complete package)** at the top, items grouped (simulations, mechanical drawings, fabrication files, data); the 3D model of the plate comes out as STEP + STL; the feed PDF holds the drawing only.
- Italian and English **manual** updated. **Credits**: Barry VE4MA for his feedback.

Requisiti / Requirements: Windows 10/11 64-bit; Linux x86_64 (glibc 2.31+).

---

## FeedLab 0.4.34 BETA TEST per Windows e Linux / for Windows and Linux

**Installazione / Installation:** Windows: `FeedLab-Setup-0.4.34.exe` (senza diritti di amministratore / no admin rights) oppure / or `FeedLab-0.4.34-portable.zip` → `FeedLab.bat`. Linux: `FeedLab-0.4.34-x86_64.AppImage` (`chmod +x`, poi doppio clic / then double-click). Controllo del file scaricato / check the download: `SHA256SUMS.txt`.

### 🇮🇹 Novità
- **openEMS: assieme completo guida WR + piastrina λ/4 + feed** (richiesta di HB9DRI): nuova casella «Includi piastrina λ/4 + guida WR (assieme completo)» nella pagina openEMS e negli script openEMS esportati, spenta di default. Simula la guida WR con porta TE10, la flangia, la piastrina progettata nella scheda 🔲 Piastrina WR, la base e il feed: S11 è quello visto dalla guida WR. Funziona anche con mezzo e quarto di modello. Il simulatore rapido (mode matching) non cambia.
- **Materiale del feed** preimpostato all'avvio: alluminio 6082/6061 T6 (un progetto caricato usa il suo).
- **Barra laterale**: il numero di versione accanto al nome FeedLab.
- **🔍 Dettaglio 3D dell'accoppiamento piastrina–feed** (scheda 🔩 Montaggio feed + piastrina): flangia della guida, piastrina e base del feed montate e sezionate attraverso i fori, con viti e filetti, esploso e una tabella foro per foro che segnala fori spostati, mancanti o troppo piccoli. Negli output di progetto la piastrina esce anche in STEP.
- **Apertura di un progetto**: aprendo un secondo file di progetto non restano più dati del progetto precedente (quote, parete e base, piastrina, montaggio, parabola, laboratorio). Corretti anche il pulsante dei progetti del repository pubblico e il Laboratorio con una quota nulla.

### 🇬🇧 What's new
- **openEMS: complete assembly WR waveguide + λ/4 plate + feed** (requested by HB9DRI): new checkbox "Include λ/4 plate + WR waveguide (complete assembly)" in the openEMS page and in the exported openEMS scripts, off by default. It simulates the WR waveguide with a TE10 port, its flange, the plate designed in the 🔲 WR plate tab, the base and the feed: S11 is the one seen from the WR waveguide. It also works with the half and quarter models. The fast simulator (mode matching) is unchanged.
- **Feed material** preset at start: aluminium 6082/6061 T6 (a loaded project uses its own).
- **Sidebar**: the version number next to the FeedLab name.
- **🔍 3D detail of the plate–feed coupling** (🔩 Feed + matching plate assembly tab): waveguide flange, plate and feed base assembled and cut through the holes, with screws and threads, exploded view and a hole-by-hole table that flags shifted, missing or too small holes. In the project outputs the plate is also exported as STEP.
- **Opening a project**: opening a second project file no longer keeps data of the previous project (dimensions, wall and base, plate, assembly, dish, laboratory). Also fixed the button for the public repository projects and the Laboratory with a zero dimension.

Requisiti / Requirements: Windows 10/11 64-bit; Linux x86_64 (glibc 2.31+).

---

## FeedLab 0.4.33 BETA TEST per Windows e Linux / for Windows and Linux

**Installazione / Installation:** Windows: `FeedLab-Setup-0.4.33.exe` (senza diritti di amministratore / no admin rights) oppure / or `FeedLab-0.4.33-portable.zip` → `FeedLab.bat`. Linux: `FeedLab-0.4.33-x86_64.AppImage` (`chmod +x`, poi doppio clic / then double-click). Controllo del file scaricato / check the download: `SHA256SUMS.txt`.

### 🇮🇹 Novità
- **📊 Confronta progetti** (Output di progetto): due o più file di progetto, il progetto aperto e quelli del repository pubblico uno accanto all'altro: tabella con il migliore e il peggiore evidenziati, lobi E/H sovrapposti, fattori dell'efficienza, S11 in banda, CSV.
- **④ Lobo da CST / HFSS / GRASP** (Misure vs simulazione): il lobo esportato da CST (ASCII), HFSS (.csv, .ffd) o GRASP (.cut) sovrapposto alla simulazione FeedLab, con larghezza a −10 dB, livello al bordo, efficienza sulla tua parabola e centro di fase.
- **🩺 Info diagnostica** nella barra laterale: versione, sistema, openEMS, ultime simulazioni ed errori in un testo da incollare nella segnalazione; gli errori finiscono anche in un file di log.
- **Interfaccia più reattiva**: i modelli 3D non si ricalcolano a ogni clic; Laboratorio, Lobo 3D, Modello 3D, Confronta progetti e Misure si aggiornano senza rieseguire tutta la pagina.
- **Controllo della versione di Python** per i binding di openEMS: troppo vecchia, troppo recente o a 32 bit, cosa installare e quali Python adatti ci sono già sul PC.
- **Kathrein CAS 120**: dimensioni reali del riflettore dal datasheet (1234 × 1335 mm) e focale stimata; CAS 60/90/180 corrette di conseguenza.
- **Manuale** italiano e inglese rifatto, con copertina e tutte le funzioni.
- **Validazione**: nuova pagina [docs/VALIDATION.md](https://github.com/IZ0JNY/FeedLab/blob/main/docs/VALIDATION.md) con il confronto fra simulatore rapido e openEMS sui feed pubblicati (per VE4MA e Chaparral fa fede openEMS) e una tabella per le misure reali.
- L'installer è predisposto per la firma digitale gratuita di SignPath Foundation ([docs/CODE_SIGNING.md](https://github.com/IZ0JNY/FeedLab/blob/main/docs/CODE_SIGNING.md)).

### 🇬🇧 What's new
- **📊 Compare projects** (Project outputs): two or more project files, the open project and the public repository projects side by side: table with best and worst highlighted, overlaid E/H patterns, efficiency factors, S11 in band, CSV.
- **④ Pattern from CST / HFSS / GRASP** (Measurements vs simulation): the pattern exported by CST (ASCII), HFSS (.csv, .ffd) or GRASP (.cut) overlaid on FeedLab's simulation, with −10 dB width, edge level, efficiency on your dish and phase centre.
- **🩺 Diagnostic info** in the sidebar: version, system, openEMS, latest simulations and errors in one text to paste into a bug report; errors are also written to a log file.
- **More responsive interface**: 3D models are not recomputed at every click; Laboratory, 3D pattern, 3D model, Compare projects and Measurements update without rerunning the whole page.
- **Python version check** for the openEMS bindings: too old, too new or 32-bit, what to install and which suitable Pythons are already on the PC.
- **Kathrein CAS 120**: real reflector size from the datasheet (1234 × 1335 mm) and estimated focal length; CAS 60/90/180 corrected accordingly.
- **Manual** in Italian and English rewritten, with a cover and every function.
- **Validation**: new page [docs/VALIDATION.md](https://github.com/IZ0JNY/FeedLab/blob/main/docs/VALIDATION.md) comparing the fast simulator with openEMS on the published feeds (for VE4MA and Chaparral rely on openEMS) and a table for real measurements.
- The installer is ready for free code signing by SignPath Foundation ([docs/CODE_SIGNING.md](https://github.com/IZ0JNY/FeedLab/blob/main/docs/CODE_SIGNING.md)).

Requisiti / Requirements: Windows 10/11 64-bit; Linux x86_64 (glibc 2.31+).

---


## FeedLab 0.4.32 BETA TEST per Windows e Linux / for Windows and Linux

**Installazione / Installation:** Windows: `FeedLab-Setup-0.4.32.exe` (senza diritti di amministratore / no admin rights) oppure / or `FeedLab-0.4.32-portable.zip` → `FeedLab.bat`. Linux: `FeedLab-0.4.32-x86_64.AppImage` (`chmod +x`, poi doppio clic / then double-click). Controllo del file scaricato / check the download: `SHA256SUMS.txt`.

### 🇮🇹 Novità (dal feedback degli utenti sulla 0.4.30)
- **Convergenza della mesh** a 10 GHz: niente più errore all'apertura (celle preimpostate 60/120/150).
- **Stato delle simulazioni**: una simulazione risulta «interrotta» solo se si è davvero fermata; pulsante «🔄 Aggiorna lo stato».
- **Ultima versione di openEMS**: se quella installata è troppo vecchia (manca la porta in guida circolare, v0.0.36) FeedLab blocca l'avvio, indica l'ultima versione disponibile e la installa con un clic.
- **Anteprima geometria**: se non riesce, l'errore e il log completo compaiono in FeedLab.
- **Risultati**: etichetta facoltativa per le simulazioni (es. DRI-FEED_v1), celle/λ nel nome, pulsante «📊 Vedi i risultati» su ogni simulazione completata.
- **Stima dei tempi** calibrata sulle simulazioni già fatte sul tuo PC.
- **Credits**: grazie a HB9DRI per il feedback dettagliato e a Luis CT1DMK.

### 🇬🇧 What's new (from user feedback on 0.4.30)
- **Mesh convergence** at 10 GHz: no more error when it opens (preset cells 60/120/150).
- **Simulation status**: a simulation is shown as «interrupted» only when it has really stopped; «🔄 Refresh status» button.
- **Latest openEMS version**: if the installed one is too old (no circular waveguide port, v0.0.36) FeedLab blocks the run, names the latest available version and installs it with one click.
- **Geometry preview**: when it fails, the error and the full log are shown in FeedLab.
- **Results**: optional label for simulations (e.g. DRI-FEED_v1), cells/λ in the name, «📊 View results» button on every completed simulation.
- **Run-time estimate** calibrated on the simulations already run on your PC.
- **Credits**: thanks to HB9DRI for the detailed feedback and to Luis CT1DMK.

Requisiti / Requirements: Windows 10/11 64-bit; Linux x86_64 (glibc 2.31+).

---

## FeedLab 0.4.31 BETA TEST per Windows e Linux / for Windows and Linux

**Installazione / Installation:** Windows: `FeedLab-Setup-0.4.31.exe` (senza diritti di amministratore / no admin rights) oppure / or `FeedLab-0.4.31-portable.zip` → `FeedLab.bat`. Linux: `FeedLab-0.4.31-x86_64.AppImage` (`chmod +x`, poi doppio clic / then double-click). Controllo del file scaricato / check the download: `SHA256SUMS.txt`.

### 🇮🇹 Novità
- **Tromba diagonale, Love** nella lista dei feed: tromba quadrata alimentata dalla sua guida quadrata d'ingresso (campo lungo la diagonale), lato = 101λ / ampiezza a −10 dB (A.W. Love, W1GHZ 6.5.3). Lobi E/H quasi uguali, circa 70 % di efficienza, lobi cross-polari a −15…−20 dB nei piani dei lati. Laboratorio, procedura guidata, disegno PDF e STEP/STL; lamiera o stampa 3D.
- **Nuova scheda 🧪 Misure vs simulazione:** le misure fatte sul feed e in stazione sovrapposte alla simulazione dello stesso feed sulla stessa parabola.
  - **S11** da file Touchstone (.s1p/.s2p) o CSV, con correzione della perdita di cavo e adattatore, scarto RMS e medio, spostamento della risonanza e banda sotto −15 dB.
  - **Diagramma di radiazione** misurato nei piani E e H: larghezza a −10 dB, asimmetria, livello al bordo, spillover × illuminazione.
  - **Sun noise e Y cielo freddo / terreno:** T antenna dalla misura, η dal sun noise, flusso solare interpolato dai valori RSTN a 8.8 e 15.4 GHz.
  - Guida pratica a ogni misura, cause probabili degli scarti; le misure si salvano nel file di progetto.

### 🇬🇧 What's new
- **Diagonal horn, Love** in the feed list: square horn fed by its square input guide (field along the diagonal), side = 101λ / width at −10 dB (A.W. Love, W1GHZ 6.5.3). Nearly equal E/H patterns, about 70 % efficiency, cross-polar lobes at −15…−20 dB in the planes of the sides. Laboratory, guided procedure, PDF drawing and STEP/STL; sheet metal or 3D print.
- **New 🧪 Measurements vs simulation tab:** the measurements made on the feed and at the station laid over the simulation of the same feed on the same dish.
  - **S11** from a Touchstone (.s1p/.s2p) or CSV file, with cable and adapter loss correction, RMS and mean difference, resonance shift and band below −15 dB.
  - **Radiation pattern** measured in the E and H planes: width at −10 dB, asymmetry, edge level, spillover × illumination.
  - **Sun noise and cold sky / ground Y-factor:** antenna temperature from the measurement, η from the sun noise, solar flux interpolated from the RSTN values at 8.8 and 15.4 GHz.
  - Practical guide for each measurement and likely causes of the differences; the measurements are saved in the project file.

Requisiti / Requirements: Windows 10/11 64-bit; Linux x86_64 (glibc 2.31+).

---

## FeedLab 0.4.30 BETA TEST per Windows e Linux / for Windows and Linux

**Installazione / Installation:** Windows: `FeedLab-Setup-0.4.30.exe` (senza diritti di amministratore / no admin rights) oppure / or `FeedLab-0.4.30-portable.zip` → `FeedLab.bat`. Linux: `FeedLab-0.4.30-x86_64.AppImage` (`chmod +x`, poi doppio clic / then double-click; da questa versione niente pacchetto .deb / no .deb package from this version on). Controllo del file scaricato / check the download: `SHA256SUMS.txt`.

### 🇮🇹 Novità
- **Gibertini OP 150 S** nel catalogo parabole (datasheet: area attiva 150 × 161 cm, offset 21.3°, illuminazione 70°, η 70 %); la **OP 150 L** usa gli stessi dati di famiglia.
- **Progetti dal repository pubblico:** in 📦 Output di progetto il pulsante «🌐 Carica progetti esistenti dal repository pubblico» elenca i progetti pronti della cartella [`projects/`](https://github.com/IZ0JNY/FeedLab/tree/main/projects) su GitHub e li apre con un clic, con i link al disegno PDF e al modello STEP. I nuovi progetti compaiono lì senza aggiornare FeedLab.
- **Feed per f/D 0.4 con i disegni:** corrugato, VE4MA, Chaparral e Large W2IMU 30° a 10 e 24 GHz (parabole 3 e 3.7 m), ciascuno con file di progetto, disegno quotato PDF e modello STEP in `projects/fD0.40/`.
- **Nuove versioni di openEMS:** la scheda ① Installazione openEMS controlla una volta al giorno se è uscita una versione più recente di quella installata e mostra il link per scaricarla.
- **Celle per λ suggerite per banda:** nella parte openEMS e negli script di Disegno & STEP il valore parte da quello consigliato per la banda, con quote arrotondate al massimo di ±0.1 mm: 150 a 10 GHz, 80 a 24 GHz, 40 a 47 GHz, 30 da 76 GHz in su. Si può alzare o abbassare, fino a 150.
- **Interfaccia in inglese:** «at» al posto di «a» nelle frequenze e altri testi rimasti in italiano tradotti.

### 🇬🇧 What's new
- **Gibertini OP 150 S** in the dish catalogue (datasheet: active area 150 × 161 cm, 21.3° offset, 70° illumination, η 70 %); the **OP 150 L** uses the same family data.
- **Projects from the public repository:** in 📦 Project outputs the «🌐 Load existing projects from the public repository» button lists the ready-made projects of the [`projects/`](https://github.com/IZ0JNY/FeedLab/tree/main/projects) folder on GitHub and opens them with one click, with links to the PDF drawing and the STEP model. New projects appear there without updating FeedLab.
- **f/D 0.4 feeds with drawings:** corrugated, VE4MA, Chaparral and Large W2IMU 30° at 10 and 24 GHz (3 and 3.7 m dishes), each with project file, dimensioned PDF drawing and STEP model in `projects/fD0.40/`.
- **New openEMS versions:** the ① openEMS installation tab checks once a day whether a version newer than the installed one is out and shows the download link.
- **Cells per λ suggested per band:** in the openEMS section and the Drawing & STEP scripts the value starts from the one suggested for the band, with dimensions rounded by at most ±0.1 mm: 150 at 10 GHz, 80 at 24 GHz, 40 at 47 GHz, 30 from 76 GHz up. You can raise or lower it, up to 150.
- **English interface:** «at» instead of «a» with frequencies, and other leftover Italian texts translated.

Requisiti / Requirements: Windows 10/11 64-bit; Linux x86_64 (glibc 2.31+).

---

## FeedLab 0.4.29 BETA TEST per Windows e Linux / for Windows and Linux

**Installazione / Installation:** Windows: `FeedLab-Setup-0.4.29.exe` (senza diritti di amministratore / no admin rights) oppure / or `FeedLab-0.4.29-portable.zip` → `FeedLab.bat`. Linux: `feedlab_0.4.29_amd64.deb` (Debian/Ubuntu: `sudo apt install ./feedlab_0.4.29_amd64.deb`) oppure / or `FeedLab-0.4.29-x86_64.AppImage` (`chmod +x`, poi doppio clic / then double-click). Controllo del file scaricato / check the download: `SHA256SUMS.txt`.

### 🇮🇹 Novità
- **Gibertini OP 150 L** nel catalogo parabole: offset 155 × 166 cm, F/D 0.66, 43.3 dBi a 10.95 GHz (efficienza ≈ 68 %).
- **Parabole offset custom fino a 12 m:** nei campi «la tua parabola» diametro e asse corto arrivano a 12 m (asse lungo 13 m, focale 24 m).
- **Feed per f/D 0.4 come file progetto:** «Feed 0.4 f/D» non è più nella lista dei feed (niente feed divisi per focale). I feed ottimizzati con openEMS per f/D 0.4 (corrugato 83.5 %, Chaparral 80.1 %, VE4MA 80.3 %, W2IMU 73.5 %) sono file progetto `.feedlab.json` su GitHub in [`fdtd/results/feedlab/`](https://github.com/IZ0JNY/FeedLab/tree/main/fdtd/results/feedlab) (10 e 24 GHz, parabole 3 e 3.7 m): si aprono con 📂 Apri progetto. I progetti della 0.4.28 con «Feed 0.4 f/D» si aprono come Axial Corrugated con le stesse quote.
- **openEMS a 100 celle/λ:** in ② Nuova analisi si impostano celle per λ nel feed (fino a 120, default 100: quote entro ±λ/200), celle per λ in aria (20, mesh graduata fuori dal feed), gradazione e simmetria (intero, mezzo, quarto di modello). La tabella mostra celle, RAM e durata stimate di ogni simulazione. 100 celle/λ anche negli script openEMS e CST di Disegno & STEP, con la stima.

### 🇬🇧 What's new
- **Gibertini OP 150 L** in the dish catalogue: offset 155 × 166 cm, F/D 0.66, 43.3 dBi at 10.95 GHz (efficiency ≈ 68 %).
- **Custom offset dishes up to 12 m:** in the "your dish" fields, diameter and short axis go up to 12 m (long axis 13 m, focal length 24 m).
- **f/D 0.4 feeds as project files:** "Feed 0.4 f/D" is no longer in the feed list (no feeds split by focal length). The feeds optimised with openEMS for f/D 0.4 (corrugated 83.5 %, Chaparral 80.1 %, VE4MA 80.3 %, W2IMU 73.5 %) are `.feedlab.json` project files on GitHub in [`fdtd/results/feedlab/`](https://github.com/IZ0JNY/FeedLab/tree/main/fdtd/results/feedlab) (10 and 24 GHz, 3 and 3.7 m dishes): open them with 📂 Open project. 0.4.28 projects saved with "Feed 0.4 f/D" open as an Axial Corrugated with the same dimensions.
- **openEMS at 100 cells/λ:** in ② New analysis you set cells per λ in the feed (up to 120, default 100: dimensions within ±λ/200), cells per λ in air (20, graded mesh outside the feed), grading and symmetry (full, half, quarter model). The table shows the estimated cells, RAM and run time of each simulation. 100 cells/λ also in the openEMS and CST scripts of Drawing & STEP, with the estimate.

Requisiti / Requirements: Windows 10/11 64-bit; Linux x86_64 (glibc 2.31+: Debian 11+, Ubuntu 20.04+).

---

## FeedLab 0.4.28 BETA TEST per Windows e Linux / for Windows and Linux

**Installazione / Installation:** Windows: `FeedLab-Setup-0.4.28.exe` (senza diritti di amministratore / no admin rights) oppure / or `FeedLab-0.4.28-portable.zip` → `FeedLab.bat`. Linux: `feedlab_0.4.28_amd64.deb` (Debian/Ubuntu: `sudo apt install ./feedlab_0.4.28_amd64.deb`) oppure / or `FeedLab-0.4.28-x86_64.AppImage` (`chmod +x`, poi doppio clic / then double-click). Controllo del file scaricato / check the download: `SHA256SUMS.txt`.

### 🇮🇹 Novità
- **Feed 0.4 f/D:** nuovo feed nel catalogo, con testa corrugata a 8 scanalature assiali ottimizzata con openEMS per parabole con f/D 0.4 (83.5 % di efficienza, S11 ≤ −21 dB in f0 ± 2 %, verificato a 10.368 e 24.048 GHz). La procedura guidata lo propone a 10 e 24 GHz per f/D 0.35–0.47; disegno, modello 3D e quote modificabili.
- **Tab su più righe:** la barra dei tab in alto va a capo, così tutti i tab sono visibili senza scorrere in orizzontale.
- **Script per simulatori:** openEMS (script Python autonomo) e macro VBA per CST, nelle schede Disegno & STEP e Output di progetto.

### 🇬🇧 What's new
- **Feed 0.4 f/D:** new feed in the catalogue, a corrugated head with 8 axial grooves optimised with openEMS for f/D 0.4 dishes (83.5 % efficiency, S11 ≤ −21 dB over f0 ± 2 %, checked at 10.368 and 24.048 GHz). The guided procedure suggests it at 10 and 24 GHz for f/D 0.35–0.47; drawing, 3D model and editable dimensions.
- **Tabs on several rows:** the tab bar at the top wraps, so all tabs are visible without horizontal scrolling.
- **Scripts for simulators:** openEMS (standalone Python script) and VBA macro for CST, in the Drawing & STEP and Project outputs tabs.

Requisiti / Requirements: Windows 10/11 64-bit; Linux x86_64 (glibc 2.31+: Debian 11+, Ubuntu 20.04+).

---

## FeedLab 0.4.27 BETA TEST per Windows e Linux / for Windows and Linux

**Installazione / Installation:** Windows: `FeedLab-Setup-0.4.27.exe` (senza diritti di amministratore / no admin rights) oppure / or `FeedLab-0.4.27-portable.zip` → `FeedLab.bat`. Linux: `feedlab_0.4.27_amd64.deb` (Debian/Ubuntu: `sudo apt install ./feedlab_0.4.27_amd64.deb`) oppure / or `FeedLab-0.4.27-x86_64.AppImage` (`chmod +x`, poi doppio clic / then double-click). Controllo del file scaricato / check the download: `SHA256SUMS.txt`.

### 🇮🇹 Novità
- **Nomi dei feed con la virgola:** l'autore segue il nome dopo una virgola, senza parentesi: «Axial Corrugated Feedhorn CT1DMK, parametric calculation OE2IGL», «W2IMU Dual-Mode Feedhorn, parametric calculation OE2IGL», «Large W2IMU flare 30°, W1GHZ/W1FKF», «Dual-mode 'optimum' Skobelev, W1GHZ», «Tromba rettangolare, G3RPE», «Dual-Flare, IZ0JNY».
- **Titoli corti:** nel disegno e nel report il titolo è il nome del feed senza «Feedhorn» e la banda in GHz, per esempio «W2IMU Dual-Mode, parametric calculation OE2IGL 24 GHz». Nelle schede e nelle tabelle restano il nome completo e la frequenza esatta.
- **Nome dei file salvati a scelta:** casella «Nome file» precompilata col nome predefinito in Disegno & STEP, Piastrina, Output di progetto e openEMS; l'estensione si aggiunge da sola.
- **Modello 3D più grande:** la vista della scheda 🧊 Modello 3D è più alta e più vicina al feed.

### 🇬🇧 What's new
- **Feed names with a comma:** the author follows the name after a comma, without brackets: "Axial Corrugated Feedhorn CT1DMK, parametric calculation OE2IGL", "W2IMU Dual-Mode Feedhorn, parametric calculation OE2IGL", "Large W2IMU flare 30°, W1GHZ/W1FKF", "Dual-mode 'optimum' Skobelev, W1GHZ", "Rectangular horn, G3RPE", "Dual-Flare, IZ0JNY".
- **Short titles:** in the drawing and the report the title is the feed name without "Feedhorn" and the band in GHz, e.g. "W2IMU Dual-Mode, parametric calculation OE2IGL 24 GHz". Tabs and tables keep the full name and the exact frequency.
- **Choose the name of saved files:** a «File name» box filled in with the default name in Drawing & STEP, Plate, Project outputs and openEMS; the extension is added automatically.
- **Larger 3D model:** the view in the 🧊 3D model tab is taller and closer to the feed.

Requisiti / Requirements: Windows 10/11 64-bit; Linux x86_64 (glibc 2.31+: Debian 11+, Ubuntu 20.04+).

---

## FeedLab 0.4.26 BETA TEST per Windows e Linux / for Windows and Linux

**Installazione / Installation:** Windows: `FeedLab-Setup-0.4.26.exe` (senza diritti di amministratore / no admin rights) oppure / or `FeedLab-0.4.26-portable.zip` → `FeedLab.bat`. Linux: `feedlab_0.4.26_amd64.deb` (Debian/Ubuntu: `sudo apt install ./feedlab_0.4.26_amd64.deb`) oppure / or `FeedLab-0.4.26-x86_64.AppImage` (`chmod +x`, poi doppio clic / then double-click). Controllo del file scaricato / check the download: `SHA256SUMS.txt`.

### 🇮🇹 Novità
- **FeedLab per Linux:** pacchetto .deb per Debian/Ubuntu e AppImage per qualsiasi distribuzione (un solo file, senza installazione), nella stessa release di Windows.
- **Nomi neutri dei feed:** «Axial Corrugated Feedhorn CT1DMK (parametric calculation OE2IGL)», «W2IMU Dual-Mode Feedhorn (parametric calculation OE2IGL)», «Pickett-Potter» e «W2IMU dual-mode». Tolti i giudizi (migliore, il più efficiente…) dai nomi e dalle descrizioni dei feed, nell'interfaccia e nei manuali. Gli autori restano nei crediti; i file di progetto già salvati si riaprono senza problemi.

### 🇬🇧 What's new
- **FeedLab for Linux:** .deb package for Debian/Ubuntu and AppImage for any distribution (a single file, no installation), in the same release as Windows.
- **Neutral feed names:** "Axial Corrugated Feedhorn CT1DMK (parametric calculation OE2IGL)", "W2IMU Dual-Mode Feedhorn (parametric calculation OE2IGL)", "Pickett-Potter" and "W2IMU dual-mode". Value judgements (best, most efficient…) removed from feed names and descriptions, in the interface and the manuals. The authors stay in the credits; saved project files open as before.

Requisiti / Requirements: Windows 10/11 64-bit; Linux x86_64 (glibc 2.31+: Debian 11+, Ubuntu 20.04+).

---

## FeedLab 0.4.25 BETA TEST per Windows / for Windows

**Installazione / Installation:** `FeedLab-Setup-0.4.25.exe` (senza diritti di amministratore / no admin rights) oppure / or `FeedLab-0.4.25-portable.zip` → `FeedLab.bat`. Controllo del file scaricato / check the download: `SHA256SUMS.txt`.

### 🇮🇹 Novità
- **openEMS a 10 GHz corretto:** nella simulazione full-wave la guida d'ingresso del feed aveva una parete fissa di 0.5 mm, più sottile della griglia a 10 GHz (celle di 1.3 mm). La guida risultava aperta e i risultati erano sbagliati (S11 circa −2.6 dB, efficienza 35 %). Ora la parete è spessa almeno due celle e ha le sue linee di griglia. Dual-Flare (IZ0JNY) a 10368.2 MHz sulla Channel Master 243: 47.1 dBi, efficienza 76 %, S11 sotto −18 dB, in accordo con il simulatore veloce. La correzione vale per tutti i feed e tutte le bande.
- **Inglese:** tradotte due note rimaste in italiano nella scelta del feed; «—» al posto di «None» nella tabella dei feed.

### 🇬🇧 What's new
- **openEMS at 10 GHz fixed:** in the full-wave simulation the feed's input guide had a fixed 0.5 mm wall, thinner than the 10 GHz mesh (1.3 mm cells). The guide was open and the results were wrong (S11 about −2.6 dB, 35 % efficiency). Now the wall is at least two cells thick and has its own mesh lines. Dual-Flare (IZ0JNY) at 10368.2 MHz on the Channel Master 243: 47.1 dBi, 76 % efficiency, S11 below −18 dB, in agreement with the fast simulator. The fix applies to every feed and band.
- **English:** two notes left in Italian in the feed choice are now translated; «—» instead of «None» in the feed table.

Requisiti / Requirements: Windows 10/11 64-bit.

---

## FeedLab 0.4.24 BETA TEST per Windows / for Windows

**Installazione / Installation:** `FeedLab-Setup-0.4.24.exe` (senza diritti di amministratore / no admin rights) oppure / or `FeedLab-0.4.24-portable.zip` → `FeedLab.bat`. Controllo del file scaricato / check the download: `SHA256SUMS.txt`.

### 🇮🇹 Novità
- **Dual-Flare (IZ0JNY) compatto:** stesso nome, quote riottimizzate per f/D da 0.6 a 0.9 con una ricerca globale. Il G/T resta uguale (entro 0.01 dB), il guadagno sale di 0.02 dB e il feed è dal 2 al 18 % più corto. L'S11 resta sotto −25 dB su ±1 % di banda. Verificato con openEMS sulla Channel Master 243 da 2.4 m: a 24048.2 MHz 53.86 dBi, efficienza 66.5 %, S11 −24.9 dB; a 47088.2 MHz 57.63 dBi, S11 −21.6 dB.
- **File di progetto (.json):** salva i dati inseriti e i risultati calcolati (guadagno, G/T, efficienze, taper, S11, lobi, Tsys, piastrina, openEMS). Si scambia e si riapre in FeedLab con «📂 Apri progetto».
- **Nuova scheda «📦 Output di progetto»:** scegli che cosa generare. Ci sono i PDF del report completo, delle simulazioni veloci, del feed con disegni e simulazioni, della parabola, della piastrina, del feed con la piastrina, della tabella di tutte le quote e i dati (anche in CSV) e delle simulazioni openEMS. Puoi scaricare anche il file di progetto, i modelli STEP/STL e uno ZIP con tutto.
- **Piastrina:** nuova icona 🔲 al posto della spina elettrica.
- **Catalogo parabole:** materiali e note solo in italiano e in inglese («vetroresina» → fibreglass…).
- **EMELab** diventa un programma a sé (misure, pianificazione e log EME): legge il file di progetto di FeedLab e non è più incluso in FeedLab.
- **Manuale** aggiornato con il capitolo «Output di progetto» e le schermate nuove.

### 🇬🇧 What's new
- **Compact Dual-Flare (IZ0JNY):** same name, dimensions re-optimised for f/D from 0.6 to 0.9 with a global search. G/T stays the same (within 0.01 dB), gain rises by 0.02 dB and the feed is 2 to 18 % shorter. S11 stays below −25 dB over ±1 % bandwidth. Checked with openEMS on the 2.4 m Channel Master 243: at 24048.2 MHz 53.86 dBi, 66.5 % efficiency, S11 −24.9 dB; at 47088.2 MHz 57.63 dBi, S11 −21.6 dB.
- **Project file (.json):** saves the data you entered and the computed results (gain, G/T, efficiencies, taper, S11, patterns, Tsys, plate, openEMS). You can share it and reopen it in FeedLab with «📂 Open project».
- **New «📦 Project outputs» tab:** choose what to generate. There are PDFs of the full report, the fast simulations, the feed with drawings and simulations, the dish, the plate, the feed with the plate, the table of all dimensions and data (also as CSV) and the openEMS simulations. You can also download the project file, the STEP/STL models and a ZIP with everything.
- **Plate:** new 🔲 icon instead of the electric plug.
- **Dish catalogue:** materials and notes only in Italian and English («vetroresina» → fibreglass…).
- **EMELab** becomes a program of its own (EME measurements, planning and log): it reads FeedLab's project file and is no longer included in FeedLab.
- **Manual** updated with the «Project outputs» chapter and new screenshots.

Requisiti / Requirements: Windows 10/11 64-bit.

---

## FeedLab 0.4.23 BETA TEST per Windows / for Windows

**Installazione / Installation:** `FeedLab-Setup-0.4.23.exe` (senza diritti di amministratore / no admin rights) oppure / or `FeedLab-0.4.23-portable.zip` → `FeedLab.bat`. Controllo del file scaricato / check the download: `SHA256SUMS.txt`.

### 🇮🇹 Novità
- **Materiali dei servizi CNC online** JLCCNC, PCBWay e Weerg: alluminio 6061, 6082, 7075, 5083, 5052, 2011, 2024, ottone H59, H62, C360, OT58, rame T2, C101, C110, bronzo, inox 316L e titanio, con conducibilità e rugosità della finitura di serie.
- **ℹ️ Informazioni sui materiali:** nuovo pulsante sopra la scelta del materiale. Apre una tabella che aiuta a scegliere: conducibilità, rugosità, peso, perdite rispetto al rame e voti a pallini colorati per lavorabilità, prezzo, reperibilità, resistenza agli agenti atmosferici e trattamenti, con pro e contro.
- **Laboratorio:** cursore del taper al bordo collegato a quello della Procedura guidata (muovendo uno si muove l'altro); le simulazioni si aggiornano subito.
- **Base del feed:** solo «Circolare» o «Quadrata»; quadrata di default a 10 e 24 GHz, circolare da 47 GHz in su.
- **Validazione con openEMS:** ogni tanto, mentre modifichi il progetto, un avviso ti invita a verificarlo con una simulazione openEMS, più precisa del simulatore veloce.
- **Lingue coerenti:** in italiano solo italiano e in inglese solo inglese; le quote del feed hanno il loro nome nella lingua scelta.
- **Montaggio:** schema rinominato «Piastrina avvitata alla base del feed con viti in lamatura (guida avvitata alla piastrina)»; la didascalia non copre più il disegno.
- **Viste 3D** senza le righe scure «a stella» intorno ai fori.
- **Manuale** completamente rifatto, molto più dettagliato, in italiano e inglese.

### 🇬🇧 What's new
- **Materials of the online CNC services** JLCCNC, PCBWay and Weerg: aluminium 6061, 6082, 7075, 5083, 5052, 2011, 2024, brass H59, H62, C360, OT58, copper T2, C101, C110, bronze, 316L stainless steel and titanium, with conductivity and roughness of their standard finish.
- **ℹ️ About materials:** new button above the material choice. It opens a table that helps you choose: conductivity, roughness, weight, losses relative to copper and coloured-dot ratings for machinability, price, availability, weather resistance and treatments, with pros and cons.
- **Laboratory:** edge taper slider linked to the one in the Guided procedure (moving one moves the other); the simulations update at once.
- **Feed base:** just «Circular» or «Square»; square by default at 10 and 24 GHz, circular from 47 GHz up.
- **Validation with openEMS:** now and then, while you change the design, a notice invites you to check it with an openEMS simulation, more accurate than the fast simulator.
- **Consistent languages:** only Italian in Italian and only English in English; the feed dimensions have their own name in the chosen language.
- **Mounting:** scheme renamed «Plate screwed to the feed base with counterbored screws (waveguide screwed into the plate)»; the caption no longer covers the drawing.
- **3D views** without the dark «star» lines around the holes.
- **Manual** completely rewritten, much more detailed, in Italian and English.

Requisiti / Requirements: Windows 10/11 64-bit.
