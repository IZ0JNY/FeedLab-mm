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
    ('progetto a {f:g} GHz: fuori dalle bande di FeedLab mm (i progetti a 1.3, 2.4, 3.4 e 5.7 GHz si aprono con FeedLab cm)',
     'project at {f:g} GHz: outside the FeedLab mm bands (1.3, 2.4, 3.4 and 5.7 GHz projects open in FeedLab cm)'),
]
