# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Ivan De Cesaris, IZ0JNY
"""mm-FeedLab's own interface texts (italiano, English): the ones that name the program.

The shared texts are in FeedLab-core (feedlab_core.i18n_catalog); these are added to them at start-up
(feedlab_core.product.TEXTS) and win over a shared entry with the same Italian text.
"""

ENTRIES = [
    ('mm-FeedLab — Laboratorio di Progettazione di feed/illuminatori a microonde',
     'mm-FeedLab — Microwave Feed/Illuminator Design Lab'),
    ('Chiudi mm-FeedLab', 'Close mm-FeedLab'),
    ('mm-FeedLab chiuso: puoi chiudere questa scheda del browser.', 'mm-FeedLab closed: you can close this browser tab.'),
    ('**mm-FeedLab {new}** è disponibile (stai usando la {cur}).', '**mm-FeedLab {new}** is available (you are using {cur}).'),
    ('Versione mm-FeedLab:', 'mm-FeedLab version:'),
    ('progetto a {f:g} GHz: fuori dalle bande di mm-FeedLab (i progetti a 1.3, 2.4, 3.4 e 5.7 GHz si aprono con FeedLab cm)',
     'project at {f:g} GHz: outside the mm-FeedLab bands (1.3, 2.4, 3.4 and 5.7 GHz projects open in FeedLab cm)'),
]
