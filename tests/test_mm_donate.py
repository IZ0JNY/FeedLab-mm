"""«Sostieni mm-FeedLab»: the donation box of FeedLab-core (PayPal.me) in Credits and in the release notes."""
import importlib.util
from pathlib import Path

import feedlab  # noqa: F401  (configures feedlab_core.product)
from feedlab_core import donate

_spec = importlib.util.spec_from_file_location(
    "release_notes_donate", Path(__file__).resolve().parent.parent / "tools" / "release_notes_donate.py")
rn = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(rn)
ACC = donate.account()


def test_name_and_texts():
    assert donate.text("it").startswith("mm-FeedLab è il frutto") and donate.text("en").startswith("mm-FeedLab is the result")
    assert donate.title("it") == "Sostieni mm-FeedLab" and donate.title("en") == "Support mm-FeedLab"
    assert ACC.startswith("https://paypal.me/")


def test_release_notes():
    out = rn.with_donate("# Note", ACC)
    for it, en, _c, _a in donate.TIERS:
        assert f"[![Sponsor {it} · {en}" in out
    assert out.count(f"]({ACC}") == 6 and "Oro · Gold 100 €" in out and "Sostieni mm-FeedLab" in out
    twice = rn.with_donate(rn.with_donate(out, ACC), ACC)
    assert twice.count(rn.MARK) == 1


def test_section_after_newest_version():
    notes = "## mm-FeedLab 2\n\nnew\n\n---\n\n## mm-FeedLab 1\n\nold\n"
    out = rn.with_donate(notes, ACC)
    assert out.index(rn.MARK) < out.index("## mm-FeedLab 1") and out.index("new") < out.index(rn.MARK)
    again = rn.with_donate(out, ACC)
    assert again.count(rn.MARK) == 1 and again.count("## mm-FeedLab 1") == 1 and "old" in again


def test_sponsors_only_on_github():
    from feedlab import credits
    assert not hasattr(credits, "SPONSORS")
    assert "SPONSORS" not in rn.with_donate("# Note", ACC)          # no mention of donors (Ivan, 1.1.0)
