"""Credits tab: author, version and every source used by mm-FeedLab.

Texts are Italian; the streamlit proxy (`i18n.wrap`) translates them through `i18n_catalog`.
"""
from __future__ import annotations

from . import __version__
from feedlab_core import dishes

AUTHOR = "Ivan De Cesaris, IZ0JNY"
EMAIL = "ivan@iz0jny.it"
REPO = "https://github.com/IZ0JNY/FeedLab-mm"
COPYRIGHT = "© 2026 Ivan De Cesaris, IZ0JNY"
LICENSE_NAME = "GNU General Public License v3.0 o successiva (GPL-3.0-or-later)"
LICENSE_URL = "https://www.gnu.org/licenses/gpl-3.0.html"

# beta testers and contributors (also in CONTRIBUTORS.md): (name and call sign, contribution)
CONTRIBUTORS: list[tuple[str, str]] = [
    ("HB9DRI", "feedback dettagliato sulla 0.4.30: flusso Skobelev 10.368 GHz con openEMS, convergenza della mesh, "
               "stato delle simulazioni, versione di openEMS, stima dei tempi (0.4.32)"),
    ("Luis CT1DMK", "feedback e prove di FeedLab (0.4.32)"),
    ("Barry VE4MA", "feedback sulla 0.4.34: sezione a quarto della tromba diagonale, nota OE2IGL sulle parabole "
                    "prime focus, flangia WR-22 rotonda nel modello 3D (0.4.35)"),
    ("Bill KB2SA", "modello feed + parabola insieme, G/T in funzione dell'elevazione, codice ANTC e tabelle"),
    ("Rainer DF5MO",
     "collaudo dell'export per CST e FEKO e della piastrina λ/4"),
    ("Zdenek OK1DFC", "feedback sulle meccaniche dei feed"),
]

# FeedLab PRO history (Ivan, 2026-12-09: «voglio sempre anteprima crediti con la storia del PRO»): shown only in
# the PRO edition; (version, date, italiano, English). Written without the name of the free editions: the rename
# of the PRO (product.RENAME) would turn it into «FeedLab PRO».
PRO_HISTORY: list[tuple[str, str, str, str]] = [
    ("0.7", "8/12/2026",
     "Nasce la PRO: scheda «Simulazione full-wave» con due solutori, T-Solver openEMS (nel tempo) e F-Solver Palace "
     "(FEM in frequenza, opzionale), installer separato.",
     "The PRO is born: «Full-wave simulation» tab with two solvers, T-Solver openEMS (time domain) and F-Solver "
     "Palace (frequency-domain FEM, optional), separate installer."),
    ("0.7.1", "9/12/2026",
     "Palace su un PC Linux in rete o su un server online via SSH, compilato sul server dall'app; maglia Gmsh in un "
     "processo a parte con l'errore a schermo; stato della simulazione, terminale del server in tempo reale e "
     "pulsante «Ferma»; maglie Prova veloce/Buona/Fine spiegate in numeri; icona PRO arancione con targhetta dorata, "
     "finestra di avvio con il Pickett-Potter 76 GHz in oro; anello porta-LNB.",
     "Palace on a Linux PC on the network or on an online server over SSH, built on the server by the app; Gmsh mesh "
     "in a separate process with the error on screen; simulation status, live server terminal and «Stop» button; "
     "Quick test/Good/Fine meshes explained in numbers; orange PRO icon with gold badge, splash window with the "
     "golden 76 GHz Pickett-Potter; LNB holder ring."),
    ("0.7.2", "9/12/2026",
     "MPI di Palace solo in memoria condivisa sul server (errore «ucx_init» sui server virtuali).",
     "Palace MPI over shared memory only on the server («ucx_init» error on virtual servers)."),
    ("0.7.3", "9/12/2026",
     "Le simulazioni Palace in background trovano il server remoto.",
     "Background Palace simulations find the remote server."),
    ("0.7.4", "9/12/2026",
     "Elenco simulazioni con maglia, tempo trascorso, tempo stimato e ora di fine; Palace si ricollega al server "
     "dopo una chiusura o un riavvio del PC; installer scaricabile come .exe.",
     "Simulation list with mesh, elapsed time, estimated time and end time; Palace reconnects to the server after "
     "the program or the PC is closed or restarted; installer downloadable as .exe."),
    ("0.7.5", "9/12/2026",
     "Palace gira davvero sul server: OpenMPI, librerie trovate, maglia corretta sui feed di rivoluzione; coda di "
     "simulazioni sul server (si lancia la sera, risultati la mattina).",
     "Palace really runs on the server: OpenMPI, libraries found, correct mesh on feeds of revolution; simulation "
     "queue on the server (start in the evening, results in the morning)."),
    ("0.8", "9/12/2026",
     "Palace sul server Contabo con il confronto con openEMS in ④ Risultati; openEMS anche sul "
     "server; pagina web con password e HTTPS per seguire coda e simulazioni; tempo stimato dalla discesa "
     "dell'energia; nome «FeedLab PRO» ovunque (programma, cartelle, icone, manuale) con trasloco automatico dei dati "
     "e della chiave del server; scheda «Flange – Guide d'onda» con disegno quotato in mm e pollici e PDF; loghi dei "
     "solutori affiancati; piastrina con viti a lamatura come scelta predefinita e fori solo su piastrina, solo sul "
     "feed o su entrambi; manuale utente in inglese.",
     "Palace on the Contabo server with the comparison with openEMS in ④ Results; openEMS on "
     "the server too; web page with password and HTTPS to follow queue and simulations; time estimate from the energy "
     "decay; «FeedLab PRO» name everywhere (program, folders, icons, manual) with automatic move of the data and of "
     "the server key; «Flanges – Waveguides» tab with a drawing dimensioned in mm and inches and PDF; solver logos "
     "side by side; plate with counterbored screws as default and holes in the plate only, in the feed only or in "
     "both; English user manual."),
]

PRO_PATH_IT = ("Le versioni gratuite di FeedLab per le bande millimetriche e centimetriche escono alla 0.9 e alla 1.0, "
               "funzionanti, per tutti e aperte a chi vuole svilupparle. Da lì Ivan IZ0JNY e Claude lavorano solo su "
               "FeedLab PRO, che si distingue per l'F-Solver Palace.")
PRO_PATH_EN = ("The free FeedLab editions for the millimetre and centimetre bands are released at 0.9 and 1.0, working, "
               "for everyone and open to whoever wants to develop them. From then on Ivan IZ0JNY and Claude work only on "
               "FeedLab PRO, set apart by the F-Solver Palace.")


def pro_history_md(lang: str = "it") -> str:
    en = lang == "en"
    return "\n".join(f"- **{v}** · {d} — {e if en else i}" for v, d, i, e in reversed(PRO_HISTORY))


# bands of mm-FeedLab with their IEEE Std 521-2019 letter designation (Ivan, 2026-12-05):
# (amateur band, centre frequency GHz, IEEE letter, IEEE range of that letter)
IEEE_BANDS: list[tuple[str, float, str, str]] = [
    ("3 cm", 10.368, "X", "8–12 GHz"),           # not a mm band; frequency order, as in the band menu
    ("1.2 cm", 24.048, "K", "18–27 GHz"),
    ("6 mm", 47.088, "V", "40–75 GHz"),
    ("4 mm", 76.032, "W", "75–110 GHz"),
    ("2.5 mm", 122.25, "mm", "110–300 GHz"),
    ("2 mm", 134.928, "mm", "110–300 GHz"),
    ("1.2 mm", 241.92, "mm", "110–300 GHz"),
]


def ieee_bands_md(T=lambda s: s) -> str:
    """Markdown table of the bands with the IEEE letter (Credits; the same table is in the manual and README)."""
    rows = [f"| {T('Banda')} | {T('Frequenza')} | {T('Banda IEEE')} | {T('Intervallo IEEE')} |", "|---|---|---|---|"]
    for name, f, letter, rng in IEEE_BANDS:
        note = f" ({T('non millimetrica')})" if f < 18 else ""
        rows.append(f"| {name}{note} | {f:g} GHz | **{letter}** | {rng} |")
    return "\n".join(rows)


TECH_SOURCES = [
    ("Paul W1GHZ", "*The W1GHZ Online Microwave Antenna Book*, FEEDPATT/PHASEPAT, Microwave Update 2006–2024",
     "efficienza del riflettore, feed W2IMU, VE4MA, Chaparral, trombe rettangolari, Cassegrain, misure di parabole offset",
     "https://www.w1ghz.org/antbook/contents.htm"),
    ("Gerald OE2IGL", "design guide (openEMS)",
     "W2IMU, Pickett-Potter, corrugato assiale, piastrina λ/4 guida circolare→rettangolare (ottimizzazione HB9PZK)",
     "https://wettersat.bplaced.net/index.html"),
    ("Per-Simon Kildal", "*Foundations of Antenna Engineering*",
     "fattorizzazione dell'efficienza, ottimo del subriflettore", "https://www.kildal.se"),
    ("Constantine A. Balanis", "*Antenna Theory: Analysis and Design*, Wiley (4ª ed. 2016)",
     "trombe piramidali, settoriali e coniche, efficienza dei riflettori, relazioni di base (VSWR, polarizzazione, Friis)", ""),
    ("P. D. Potter (1963), H. M. Pickett et al. (1984), Skobelev", "horn dual-mode", "", ""),
    ("Kumar, Barry VE4MA, Wohlleben (Chaparral), G3RPE, Granet", "feed a choke, tromba rettangolare per f/D, Cassegrain/Gregorian",
     "", ""),
    ("J. Ruze (1966), Hammerstad & Bekkadal", "perdita per errori di superficie, rugosità e perdite ohmiche", "", ""),
    ("Al W5LUA", "*The Excitement & Challenges of 24 GHz EME* (2012), con i calcolatori VK3UM",
     "feed W2IMU modificato a 24 GHz, perdita di percorso EME, rumore di Sole e Luna, assorbimento atmosferico", ""),
    ("J. D. Kraus", "*Radio Astronomy* (1966)", "temperatura della Luna in funzione della fase", ""),
    ("Jeff WA6KBL", "*Easy to Manufacture and Extremely High Performance Dual Mode Feedhorns with Direct "
     "Waveguide Input For the 10GHz and 24GHz Bands*, DUBUS (parte 1: DUBUS 3/2015)", "feed dual-mode con ingresso diretto in guida rettangolare",
     "https://www.researchgate.net/publication/384900000"),
    ("Sergei RW3BP", "*EME antenna and Jupiter noise on 77 GHz* (EME 2014)",
     "Ruze, lente dielettrica di correzione, efficienza del fascio principale dal rumore solare, rumore di Giove", ""),
    ("Luis CT1DMK", "*EME and Radio Astronomy*", "radiometro (Dicke), G/T da radiosorgenti, tabella delle radiosorgenti", ""),
    ("Luis CT1DMK, Willi LX1DB", "*Circular Polarized antenna feed (for EME on 10 GHz and 5.7 GHz)*",
     "polarizzatore senza tarature, rapporto assiale, isolamento, polarizzazione circolare in EME", ""),
    ("Ivan IZ0JNY", "iz0jny.it: feed W2IMU 24 GHz per EME (CST, disegni e STEP)",
     "accoppiamento piastra WR-42 / feed con viti in lamatura, misure di rumore solare", "https://www.iz0jny.it/"),
    ("Ivan IZ0JNY", "Dual-Flare, IZ0JNY (FeedLab, 2026)",
     "feed a scalino + doppio cono con sezione di fasatura, ottimizzato per EME con il solutore di FeedLab", ""),
    ("Gerald OE2IGL", "*High performance axial corrugated feed* v1.4 (foglio di calcolo e presentazione, Dorsten 2026)",
     "Axial Corrugated Feedhorn CT1DMK, parametric calculation OE2IGL: quote in funzione dell'angolo di apertura, efficienza 81-86%",
     "https://wettersat.bplaced.net/feed-simulation.html"),
    ("Flann Microwave", "*Waveguide and Flange Data*; MIL-DTL-3922/67C", "foratura delle flange standard delle guide WR",
     "https://flann.com/wp-content/uploads/2025/02/Waveguide-and-Flange-Data.pdf"),
    ("Paul W1GHZ, AD6FP, AA6IW", "*Improving the Dual-band 10 & 24 GHz Feedhorn for Offset Dishes*; filtro LPF 10 GHz",
     "feed dual-band 10/24 GHz per offset", "http://www.w1ghz.org/antbook/conf/dualband_feedhorn.pdf"),
    ("Paul W1GHZ", "*Large W2IMU Feedhorns for Improved G/T on Offset Dishes* (2024); *Design of Optimized Cassegrain "
     "Antenna Systems* (2022); *Dual-mode feedhorns for parabolic dishes*", "W2IMU grandi per il G/T, Cassegrain",
     "http://www.w1ghz.org/antbook/conf/"),
    ("Paul W1GHZ, OK1DFC", "*Septum Polarizers and Feeds* (2003)", "polarizzatore a setto per la polarizzazione circolare", ""),
    ("S57UUU", "*A simple circular polarizer for 10 GHz* (EME 2006)", "polarizzatore a lamina dielettrica a 10 GHz",
     "https://lea.hamradio.si/~s57uuu/emeconf/eme06.htm"),
    ("DL4MUP", "note sul septum feed e sul trasformatore a setto in guida rettangolare", "polarizzatore a setto",
     "https://www.qsl.net/dl4mup/Septum/septum.html"),
    ("G0IVA", "feed dual-mode per 47 GHz (W1GHZ Antenna Book, cap. 6.5.2)", "feed a 47 GHz", ""),
    ("DUBUS", "rivista tecnica per VHF, UHF e microonde", "articoli di Jeff WA6KBL e della comunità EME", "https://www.dubus.org"),
    ("Thorsten Liebig — openEMS", "FDTD, tutorial \"Conical Horn\"", "", "https://openems.de"),
]

GITHUB = ["rusk2ua/offset-microwave-dish-comparisons", "Abraxas3d/122GHz", "david-deboer/hera-cst",
          "diablowu/dish-fd-feed", "IRNAS/SatelliteDishHeadHolder", "vantalane/dual_band_LHCP_helical_feed"]

# (name, url, licence): every library keeps its own licence, all compatible with the GPLv3
LIBRARIES = [("Python", "https://www.python.org", "PSF"), ("NumPy", "https://numpy.org", "BSD-3-Clause"),
             ("SciPy", "https://scipy.org", "BSD-3-Clause"), ("Matplotlib", "https://matplotlib.org", "Matplotlib (PSF-based)"),
             ("Plotly", "https://plotly.com/python/", "MIT"), ("Streamlit", "https://streamlit.io", "Apache-2.0"),
             ("CadQuery / Open CASCADE", "https://cadquery.readthedocs.io", "Apache-2.0 / LGPL-2.1"),
             ("openEMS", "https://openems.de", "GPL-3.0")]


def issue_url(feed_kind: str = "", f_ghz=None) -> str:
    """GitHub 'new issue' page with version, system and current design filled in."""
    import platform
    from urllib.parse import urlencode
    from feedlab_core import i18n
    T = i18n.tr
    import feedlab as _fl
    body = (f"**{T('Versione mm-FeedLab:')}** {__version__}{' ' + _fl.EDITION if _fl.EDITION else ''}\n**{T('Sistema:')}** {platform.system()} {platform.release()}\n"
            f"**{T('Feed / frequenza:')}** {feed_kind} {f_ghz if f_ghz is not None else ''} GHz\n\n"
            f"**{T('Info diagnostica:')}** {T('incolla qui il testo del pulsante 🩺 Info diagnostica (barra laterale)')}\n\n"
            f"**{T('Cosa è successo:')}**\n\n**{T('Cosa ti aspettavi:')}**\n\n**{T('Passi per riprodurre:')}**\n1. \n")
    return f"{REPO}/issues/new?" + urlencode({"title": "", "body": body})


def dish_sources() -> list[str]:
    return sorted({d.source for d in dishes.CATALOG if d.source})


def render(st, header: bool = True) -> None:
    if header:
        st.header("ℹ️ Credits")
    from feedlab_core import i18n as _i18n
    import feedlab as _fl                             # name with the edition: «mm-FeedLab PRO» in the PRO test build
    _title = _i18n.tr("mm-FeedLab — Laboratorio di Progettazione di feed/illuminatori a microonde")
    st.markdown(f"**{_title.replace('mm-FeedLab', _fl.DISPLAY_NAME, 1)}**  \n"
                f"{_i18n.tr('Versione')} **{__version__}**")
    st.subheader("Bande di lavoro (IEEE Std 521-2019)")
    st.markdown(ieee_bands_md(_i18n.tr))
    st.caption("Designazione delle bande secondo IEEE Std 521-2019 (Standard Letter Designations for Radar-Frequency "
               "Bands). Sopra i 110 GHz la norma non usa lettere: 110–300 GHz è la banda «mm».")
    if _fl.EDITION:                      # private PRO: no public repository, no donations
        st.markdown(f"Software sviluppato da **{AUTHOR}**  \n✉️ [{EMAIL}](mailto:{EMAIL})")
        _lang = _i18n.get_lang()          # version history removed (Ivan, 2026-12-09: «togli dai crediti la storia»)
    else:
        st.markdown(f"Software sviluppato da **{AUTHOR}**  \n"
                    f"✉️ [{EMAIL}](mailto:{EMAIL}) · GitHub: [{REPO.split('//')[1]}]({REPO})")
        from feedlab_core import donate      # «Sostieni mm-FeedLab»: the box of FeedLab-core (PayPal.me of IZ0JNY)
        donate.render_box(st, "donate_box_tab" if header else "donate_box_dlg")
    st.subheader("Licenza")
    if _fl.EDITION:                      # PRO: only the copyright line (Ivan, 2026-12-09)
        st.markdown(COPYRIGHT.rstrip(".") + ".")
    else:
        st.markdown(f"{COPYRIGHT}  \nmm-FeedLab è software libero: puoi ridistribuirlo e modificarlo secondo i termini "
                    f"della [{LICENSE_NAME}]({LICENSE_URL}), pubblicata dalla Free Software Foundation. Il testo completo "
                    f"è nel file LICENSE del programma e del [repository]({REPO}/blob/main/LICENSE).")
        st.caption("mm-FeedLab è distribuito nella speranza che sia utile, ma SENZA ALCUNA GARANZIA, nemmeno implicita di "
                   "commerciabilità o di idoneità a uno scopo particolare. Chi lo modifica e lo ridistribuisce deve "
                   "pubblicarne il codice sorgente con la stessa licenza e citare l'autore originale.")
    st.subheader("Contributori e beta tester")
    if CONTRIBUTORS:
        st.markdown("\n".join(f"- **{who}** — {what}" for who, what in CONTRIBUTORS))
    if _fl.EDITION:                      # PRO: no repository to point at (Ivan, 2026-12-09)
        st.caption("Grazie a chi prova FeedLab PRO, segnala errori e condivide misure.")
    else:
        st.caption("Grazie a chi prova mm-FeedLab, segnala errori e condivide misure: chi contribuisce viene citato qui e "
                   "nel file CONTRIBUTORS.md del repository (regole in CONTRIBUTING.md).")
    st.subheader("Fonti tecniche")
    lines = []
    for who, what, topics, url in TECH_SOURCES:
        s = f"- **{who}** — {what}"
        if topics:
            s += f": {topics}"
        if url:
            s += f" — [{url.split('//')[1].rstrip('/')}]({url})"
        lines.append(s)
    st.markdown("\n".join(lines))
    st.subheader("Progetti GitHub di riferimento")
    st.markdown("\n".join(f"- [{g}](https://github.com/{g})" for g in GITHUB))
    st.subheader("Dati delle parabole commerciali")
    st.markdown("\n".join(f"- {x}" for x in dish_sources()))
    st.caption("I marchi citati appartengono ai rispettivi proprietari. I dati vengono dai datasheet pubblici e possono "
               "contenere stime, indicate nel catalogo.")
    st.subheader("Librerie software")
    st.markdown(" · ".join(f"[{n}]({u}) ({lic})" for n, u, lic in LIBRARIES))
    st.caption("Ogni libreria resta coperta dalla propria licenza. openEMS si installa a parte, come programma esterno.")
    st.caption("mm-FeedLab è una reimplementazione indipendente: non contiene codice né file di dati originali delle fonti "
               "citate. I risultati sono stime di progetto: verificarli con simulazione full-wave e misure prima della "
               "produzione.")
