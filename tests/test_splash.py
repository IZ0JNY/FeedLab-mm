# SPDX-License-Identifier: GPL-3.0-or-later
"""Start-up window: the page is built, translated, and keeps «avvio in corso…» (desktop.py replaces it on error)."""
import feedlab  # noqa: F401  (registers the program's texts)
from feedlab import splash
from feedlab_core import i18n


def test_splash_page_it_en():
    for lang in ("it", "en"):
        h = splash.html("mm-FeedLab", lambda s, l=lang: i18n.tr(s, l))
        assert h.startswith("<!DOCTYPE html>") and "data:image/webp;base64," in h
        assert i18n.tr("avvio in corso…", lang) in h
        assert "<b>mm</b>-FeedLab" in h and "T-SOLVER" in h
    assert "Millimetre-wave feeds · 24–241 GHz" in splash.html("mm-FeedLab", lambda s: i18n.tr(s, "en"))
