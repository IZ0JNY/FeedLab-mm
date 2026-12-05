# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Ivan De Cesaris, IZ0JNY
"""FeedLab mm's own interface texts (italiano, English): the ones that name the program.

The shared texts are in FeedLab-core (feedlab_core.i18n_catalog); these are added to them at start-up
(feedlab_core.product.TEXTS) and win over a shared entry with the same Italian text.
"""

ENTRIES = [
    ('FeedLab mm — Laboratorio di Progettazione di feed/illuminatori a microonde',
     'FeedLab mm — Microwave Feed/Illuminator Design Lab'),
    ('Chiudi FeedLab mm', 'Close FeedLab mm'),
    ('FeedLab mm chiuso: puoi chiudere questa scheda del browser.', 'FeedLab mm closed: you can close this browser tab.'),
    ('**FeedLab mm {new}** è disponibile (stai usando la {cur}).', '**FeedLab mm {new}** is available (you are using {cur}).'),
    ('Versione FeedLab mm:', 'FeedLab mm version:'),
    ('progetto a {f:g} GHz: FeedLab mm progetta feed da 24 GHz in su (i 10 GHz si aprono con FeedLab LSCX)',
     'project at {f:g} GHz: FeedLab mm designs feeds from 24 GHz up (10 GHz projects open in FeedLab LSCX)'),
    ('Banda cambiata da {a:g} a {b:g} GHz: progetto chiuso, si riparte dalla Procedura guidata. Premi «🔎 Trova il feed migliore» per la nuova banda.',
     'Band changed from {a:g} to {b:g} GHz: project closed, starting again from the Guided procedure. Press «🔎 Find the best feed» for the new band.'),
    ('Banda cambiata da {a:g} a {b:g} GHz: si riparte dalla Procedura guidata. Premi «🔎 Trova il feed migliore» per la nuova banda.',
     'Band changed from {a:g} to {b:g} GHz: starting again from the Guided procedure. Press «🔎 Find the best feed» for the new band.'),
]
