## mm-FeedLab 1.0 per Windows e Linux / for Windows and Linux

**Installazione / Installation:** Windows: `mm-FeedLab-Setup-1.0.exe` (senza diritti di amministratore / no admin rights) oppure / or `mm-FeedLab-1.0-portable.zip`. Linux: `mm-FeedLab-1.0-x86_64.AppImage` (`chmod +x`, poi doppio clic / then double-click). Controllo del file scaricato / check the download: `SHA256SUMS.txt`.

### 🇮🇹 Novità
- **Zoom nelle viste 3D**: pulsanti 🔍+ / 🔍− nella barra di ogni grafico 3D; la rotella continua a scorrere la pagina. La piastrina in Montaggio non resta più vuota.
- **Icona sul desktop**: il collegamento mostra l'icona nuova anche dopo un aggiornamento.
- **Crediti**: Rainer DF5MO per il collaudo dell'export CST/FEKO e della piastrina λ/4.

### 🇬🇧 What's new
- **Zoom in the 3D views**: 🔍+ / 🔍− buttons in the bar of every 3D chart; the mouse wheel still scrolls the page. The plate in Assembly no longer stays empty.
- **Desktop icon**: the shortcut shows the new icon after an update too.
- **Credits**: Rainer DF5MO for testing the CST/FEKO export and the λ/4 plate.

---

## mm-FeedLab 0.9 per Windows e Linux / for Windows and Linux

**Installazione / Installation:** Windows: `mm-FeedLab-Setup-0.9.exe` (senza diritti di amministratore / no admin rights) oppure / or `mm-FeedLab-0.9-portable.zip`. Linux: `mm-FeedLab-0.9-x86_64.AppImage` (`chmod +x`, poi doppio clic / then double-click). Controllo del file scaricato / check the download: `SHA256SUMS.txt`.

### 🇮🇹 Novità
- **Nuova finestra di avvio e nuova icona**: all'avvio un feed corrugato a 47 GHz in rame; icona color rame, distinta da quella di cm-FeedLab.
- **3D più comodi**: tutte le viste 3D ruotano liberamente in ogni direzione; la rotella del mouse scorre la pagina e non ingrandisce più (zoom coi pulsanti della barra del grafico).
- **Parabola custom in cm**: diametro, assi, profondità e focale si inseriscono in centimetri (manuale §7.2).
- **Parabola del progetto aperto**: dopo aver aperto un esempio o un progetto, la procedura guidata mostra la parabola in uso «dal progetto aperto», come la barra laterale (§7.3).
- **openEMS al lavoro**: mentre una simulazione gira o aspetta in coda il menu Banda è bloccato; **⏹️ Ferma** con conferma in ② e ③; i binding Python di openEMS si rimettono a posto da soli dopo un aggiornamento (§16.4).
- **Campi numerici**: un numero scritto a metà non viene più applicato.
- **Crediti**: Zdenek OK1DFC per le meccaniche dei feed.

### 🇬🇧 What's new
- **New start-up window and new icon**: a copper 47 GHz corrugated feed at start-up; copper-coloured icon, distinct from cm-FeedLab's.
- **Easier 3D views**: every 3D view rotates freely in every direction; the mouse wheel scrolls the page and no longer zooms (zoom with the buttons of the chart bar).
- **Custom dish in cm**: diameter, axes, depth and focal length are entered in centimetres (manual §7.2).
- **Dish of the open project**: after opening an example or a project, the guided procedure shows the dish in use «from the open project», like the sidebar (§7.3).
- **openEMS at work**: while a simulation runs or waits in the queue the Band menu is locked; **⏹️ Stop** with confirmation in ② and ③; openEMS' Python bindings are repaired by themselves after an update (§16.4).
- **Number fields**: a half-typed number is no longer applied.
- **Credits**: Zdenek OK1DFC for the feed mechanics.

---

## mm-FeedLab 0.7 per Windows e Linux / for Windows and Linux

**Installazione / Installation:** Windows: `mm-FeedLab-Setup-0.7.exe` (senza diritti di amministratore / no admin rights) oppure / or `mm-FeedLab-0.7-portable.zip`. Linux: `mm-FeedLab-0.7-x86_64.AppImage` (`chmod +x`, poi doppio clic / then double-click). Controllo del file scaricato / check the download: `SHA256SUMS.txt`.

### 🇮🇹 Novità
- **🖨️ Anello porta LNB**: nuova scheda per i feed tondi a 10 e 24 GHz. Disegna un anello apribile stampato in 3D (due metà con viti e dadi) che si chiude attorno al collo del feed, così il feed si fissa nel porta LNB della parabola come un normale LNB. Imposti diametro esterno (40 mm nelle parabole satellitari) e altezza, scarichi STEP e STL pronti per lo slicer; la scheda spiega anche quale materiale usare (PETG consigliato) e, se il collo è corto, di quanto allungarlo (manuale §13.7).

### 🇬🇧 What's new
- **🖨️ LNB holder ring**: new tab for round feeds at 10 and 24 GHz. It draws a 3D-printed ring that opens (two halves with screws and nuts) and closes around the neck of the feed, so the feed is clamped in the dish's LNB holder like an ordinary LNB. You set the outer diameter (40 mm on satellite dishes) and the height and download STEP and STL ready for the slicer; the tab also explains which material to use (PETG recommended) and, if the neck is short, how much longer to make it (manual §13.7).

---

## mm-FeedLab 0.6 per Windows e Linux / for Windows and Linux

**Installazione / Installation:** Windows: `mm-FeedLab-Setup-0.6.exe` (senza diritti di amministratore / no admin rights) oppure / or `mm-FeedLab-0.6-portable.zip`. Linux: `mm-FeedLab-0.6-x86_64.AppImage` (`chmod +x`, poi doppio clic / then double-click). Controllo del file scaricato / check the download: `SHA256SUMS.txt`.

### 🇮🇹 Novità
- **Export completo per CST e FEKO**: macro CST con guida WR e flangia, piastrina λ/4, feed e porta TE10 sul fondo; nello ZIP anche l'assieme in un file STEP, un file STL per ogni pezzo (per FEKO) e le coordinate della porta. La parabola si aggiunge solo se la scegli (manuale §15.2).
- **Coda di simulazioni openEMS**: metti in coda più varianti con **➕ Aggiungi alla coda**, le avvii subito o a un'ora scelta (per esempio di notte), girano una dopo l'altra e alla fine **📊 Confronta i risultati** le mette a confronto (§16.4).
- **Nome e nominativo** chiesti al primo avvio e stampati alla voce «Progettato da» di disegni, report, DXF e file di progetto (§4.7).
- **📘 Apri esempio**: un feed di esempio per ogni banda, scaricato dal repository GitHub (§4.8).
- **Campi numerici senza Invio**: il numero scritto vale da solo dopo un attimo; fuori dai limiti il campo usa il limite più vicino e lo dice in rosso (§5.4).
- **Nuovo tutorial**: ordinare su JLCCNC il feed a 24 GHz e la sua piastrina con un ordine economico (§29); tutorial a 24 GHz con le catture openEMS rifatte con mm-FeedLab (§26).
- **Crediti**: Rainer DF5MO, per il collaudo dell'export CST/FEKO e della piastrina.

### 🇬🇧 What's new
- **Complete export for CST and FEKO**: CST macro with the WR waveguide and flange, λ/4 plate, feed and TE10 port at the bottom; the ZIP also holds the assembly in one STEP file, one STL file per part (for FEKO) and the port coordinates. The dish is added only if you choose it (manual §15.2).
- **Queue of openEMS simulations**: queue several variants with **➕ Add to queue**, start them now or at a chosen time (at night, for example), they run one after the other and at the end **📊 Compare the results** sets them side by side (§16.4).
- **Name and call sign** asked at the first start and printed under «Designed by» on drawings, reports, DXF and project files (§4.7).
- **📘 Open example**: one example feed for each band, downloaded from the GitHub repository (§4.8).
- **Number fields without Enter**: the number you type is taken after a moment; out of range, the field uses the nearest limit and says so in red (§5.4).
- **New tutorial**: ordering the 24 GHz feed and its plate from JLCCNC with an economical order (§29); 24 GHz tutorial with the openEMS screenshots redone with mm-FeedLab (§26).
- **Credits**: Rainer DF5MO, for testing the CST/FEKO export and the plate.

---

## mm-FeedLab 0.5 per Windows e Linux / for Windows and Linux

**Installazione / Installation:** Windows: `mm-FeedLab-Setup-0.5.exe` (senza diritti di amministratore / no admin rights) oppure / or `mm-FeedLab-0.5-portable.zip`. Linux: `mm-FeedLab-0.5-x86_64.AppImage` (`chmod +x`, poi doppio clic / then double-click). Controllo del file scaricato / check the download: `SHA256SUMS.txt`.

### 🇮🇹 Novità
- **Piastrina corretta dall'S11 misurato**: nella scheda Piastrina WR carichi la misura Touchstone (.s1p con fase) del feed con la piastrina montata e mm-FeedLab calcola la nuova apertura e il nuovo spessore che annullano l'S11 a f0, con la sensibilità openEMS del calcolo piastrina + feed. Passaggi ripetibili: fresi, rimisuri, ripeti (manuale §14.2).
- **📖 Glossario nella scheda Simulazione & S11**: tutti i termini (S11, ROS, taper, spillover, lobi, G/T…) spiegati con figure, e nuovo capitolo §2.10 di richiamo di teoria nei manuali.
- **Sostieni mm-FeedLab**: riquadro con i pulsanti PayPal.me.
- **Avviso nuove versioni**: segnala anche quelle di cm-FeedLab.
- **Release automatica**: ogni nuova versione esce da sola su GitHub, con file e note, quando entra nel ramo principale.

### 🇬🇧 What's new
- **Plate corrected from the measured S11**: in the WR plate tab load the Touchstone measurement (.s1p with phase) of the feed with the plate mounted, and mm-FeedLab computes the new aperture and thickness that cancel S11 at f0, with the openEMS sensitivity of the plate + feed job. Repeatable passes: mill, measure again, repeat (manual §14.2).
- **📖 Glossary in the Simulation & S11 tab**: every term (S11, VSWR, taper, spillover, lobes, G/T…) explained with figures, plus a new theory refresher chapter §2.10 in the manuals.
- **Support mm-FeedLab**: box with PayPal.me buttons.
- **New-version notice**: now also announces new releases of cm-FeedLab.
- **Automatic release**: every new version is published on GitHub by itself, with files and notes, when it reaches the main branch.

---

## mm-FeedLab 0.4 per Windows e Linux / for Windows and Linux

**Installazione / Installation:** Windows: `mm-FeedLab-Setup-0.4.exe` (senza diritti di amministratore / no admin rights) oppure / or `mm-FeedLab-0.4-portable.zip`. Linux: `mm-FeedLab-0.4-x86_64.AppImage` (`chmod +x`, poi doppio clic / then double-click). Controllo del file scaricato / check the download: `SHA256SUMS.txt`.

### 🇮🇹 Novità
- **mm-FeedLab**: prima versione del programma per le bande millimetriche, numerata come FeedLab cm. Nasce da FeedLab 1.1.0 con il motore comune FeedLab-core, condiviso con FeedLab cm.
- **Bande con la designazione IEEE Std 521-2019**: 10 GHz X, 24 GHz K, 47 GHz V, 76 GHz W, 122/134/241 GHz «mm». I 10 GHz restano selezionabili.
- **241 GHz**: nuova banda, con feed W2IMU e Skobelev, guide WR-4/WR-3 su flangia tonda UG-387 e anelli choke corretti.
- **Banda fissa per tutto il progetto**: dopo la scelta del feed un cambio banda è rifiutato con l'avviso «Cambio banda non ammesso»; per cambiarla si riparte dalla procedura guidata.
- **Piastrina ottimizzata insieme al feed**: piastrina e feed dimensionati come un unico sistema (S11 totale), su tutte le bande.
- **Piastrina a 1, 2 o 3 gradini**: trasformatore a gradini tra la guida WR e la guida circolare, con tabella dei gradini e vista 3D.
- **Scalino di centraggio della piastrina** (da 47 GHz, flange tonde): risalto lato guida con Ø dalla flangia (12.70 mm UG-383, 9.53 mm UG-385/387 e IEEE 1785.2) e altezza a scelta.
- **Feed importato da file STEP**: ultima voce del tipo di feed, su tutte le bande; il feed si analizza come gli altri, soprattutto con openEMS a 100 celle/λ (anche con una piastrina da file STEP), e il file STEP resta nel progetto.
- **Scan della parabola reale** (facoltativo): da STL, PLY, OBJ o XYZ/CSV il paraboloide più vicino, f/D, errore RMS e perdita di Ruze alla banda, dove mettere il feed e la parabola in 3D colorata secondo l'errore.
- **openEMS facoltativo, ma consigliato**: spiegazione nella scheda Full-wave openEMS e promemoria in Simulazione & S11.
- **Tolleranze a 122, 134 e 241 GHz**: Monte Carlo delle quote in µm su feed e piastrina, e disallineamento della flangia UG-387 / IEEE 1785.2.
- **Perdite reali e sistema parabola + feed**: placcatura, rugosità, perdite della guida, efficienze, blocco del feed e G/T.
- **Lavorazione CNC**: file DXF e G-code per tornio e fresa e consigli di lavorazione per ogni banda, in 📦 Output di progetto.
- **Disegni PDF più leggibili**: nessuna scritta accavallata, in italiano e in inglese.
- **Nuova icona**, titolo «Feed/Illuminatori Design LAB per bande millimetriche», manuali IT/EN e tutorial a 122 e 241 GHz.

### 🇬🇧 What's new
- **mm-FeedLab**: first version of the program for the millimetre-wave bands, numbered like FeedLab cm. Born from FeedLab 1.1.0 with the shared FeedLab-core engine, used by FeedLab cm too.
- **Bands with their IEEE Std 521-2019 designation**: 10 GHz X, 24 GHz K, 47 GHz V, 76 GHz W, 122/134/241 GHz "mm". 10 GHz can still be selected.
- **241 GHz**: new band, with W2IMU and Skobelev feeds, WR-4/WR-3 waveguides on the UG-387 round flange and corrected choke rings.
- **Band fixed for the whole project**: once the feed is chosen, a band change is refused with the warning "Band change not allowed"; to change it, start again from the guided procedure.
- **Matching plate optimised together with the feed**: plate and feed are sized as one system (total S11), on every band.
- **Plate with 1, 2 or 3 steps**: stepped transformer between the WR waveguide and the circular waveguide, with a table of the steps and a 3D view.
- **Centring spigot on the plate** (from 47 GHz, round flanges): waveguide-side boss with its Ø from the flange (12.70 mm UG-383, 9.53 mm UG-385/387 and IEEE 1785.2) and a height of your choice.
- **Feed imported from a STEP file**: last entry of the feed type, on every band; the feed is analysed like the others, above all with openEMS at 100 cells/λ (also with a plate from a STEP file), and the STEP file is kept in the project.
- **Scan of the real dish** (optional): from STL, PLY, OBJ or XYZ/CSV the best-fit paraboloid, f/D, RMS error and Ruze loss at the band, where to place the feed, and the dish in 3D coloured by the error.
- **openEMS optional, but recommended**: explanation in the Full-wave openEMS tab and a reminder in Simulation & S11.
- **Tolerances at 122, 134 and 241 GHz**: Monte Carlo of the dimensions in µm on feed and plate, and misalignment of the UG-387 / IEEE 1785.2 flange.
- **Real losses and dish + feed system**: plating, roughness, waveguide losses, efficiencies, feed blockage and G/T.
- **CNC machining**: DXF and G-code files for lathe and mill and machining advice for each band, in 📦 Project outputs.
- **Clearer PDF drawings**: no overlapping labels, in Italian and in English.
- **New icon**, title "Feed/Illuminator Design LAB for millimetre-wave bands", IT/EN manuals and tutorials at 122 and 241 GHz.

Le versioni precedenti sono quelle di FeedLab / Earlier versions are FeedLab's: https://github.com/IZ0JNY/FeedLab/releases
