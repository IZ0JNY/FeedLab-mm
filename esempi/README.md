# Progetti di esempio / Example projects

Un feed di esempio per ogni banda, aperto da mm-FeedLab con **📘 Apri esempio** nella barra laterale.
One example feed per band, opened in mm-FeedLab with **📘 Open example** in the sidebar.

Gli esempi **non sono nell'installer**: mm-FeedLab scarica `index.json` e il file scelto da questa cartella
(raw.githubusercontent.com), così gli esempi si aggiornano senza una nuova versione. Ogni file porta il nome e il
nominativo dell'autore (`designer`, «Progettato da»).
The examples are **not in the installer**: mm-FeedLab downloads `index.json` and the chosen file from this folder,
so the examples are updated without a new release. Every file carries the author's name and callsign (`designer`).

| Banda / band | File | Autore / author |
|---|---|---|
| 3 cm, 10.368 GHz | `10.368GHz_ve4ma_120cm_fD0.40.feedlab.json` | Ivan IZ0JNY |
| 1.2 cm, 24.048 GHz | `24.048GHz_iz0jny_100cm_fD0.55.feedlab.json` | Ivan IZ0JNY |
| 6 mm, 47.088 GHz | `47.088GHz_chaparral_60cm_fD0.40.feedlab.json` | Ivan IZ0JNY |
| 4 mm, 76.032 GHz | `76.032GHz_pickett_potter_60cm_fD0.60.feedlab.json` | Ivan IZ0JNY |
| 2.5 mm, 122.25 GHz | `122.25GHz_skobelev_45cm_fD0.55.feedlab.json` | Ivan IZ0JNY |
| 2 mm, 134.928 GHz | `134.928GHz_w2imu_oe2igl_45cm_fD0.60.feedlab.json` | Ivan IZ0JNY |
| 1.2 mm, 241.92 GHz | `241.92GHz_w2imu_30cm_fD0.60.feedlab.json` | Ivan IZ0JNY |

Si rigenerano con / rebuilt with `python tools/build_examples.py`. Per aggiungere un esempio: salva il progetto da
mm-FeedLab (con nome e nominativo impostati), mettilo qui e aggiungi una riga in `index.json`.
To add an example: save the project from mm-FeedLab (with name and callsign set), put it here and add it to `index.json`.
