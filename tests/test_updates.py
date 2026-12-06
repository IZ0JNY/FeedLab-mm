"""New-version notice (feedlab_core.updates, shared with cm-FeedLab): mm-FeedLab's identity and its release notes."""
from pathlib import Path

import feedlab  # noqa: F401  (configures feedlab_core.product)
from feedlab_core import product, updates

NOTES = (Path(__file__).resolve().parent.parent / "windows" / "RELEASE_NOTES.md").read_text(encoding="utf-8")


def test_identity():
    assert product.NAME == "mm-FeedLab" and product.REPO == "IZ0JNY/FeedLab-mm"
    assert product.VERSION == feedlab.__version__
    assert updates.siblings() == ["cm-FeedLab"]


def test_notes_per_language():
    it, en = updates.notes_for(NOTES, "it"), updates.notes_for(NOTES, "en")
    assert it and en and it != en
    assert "Novità" not in it and "Requisiti" not in it and "What's new" not in it
    assert it.lstrip().startswith("-") and en.lstrip().startswith("-")


def test_check_shows_notes_only_for_newer(monkeypatch):
    monkeypatch.setattr(updates, "latest_release", lambda repo=None, timeout=6.0: {"version": "v9.9", "url": "u", "body": NOTES})
    info = updates.check("0.4", "en")
    assert info["version"] == "9.9" and info["notes"] == updates.notes_for(NOTES, "en")
    assert updates.check("9.9", "en") is None
