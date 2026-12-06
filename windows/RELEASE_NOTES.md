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
