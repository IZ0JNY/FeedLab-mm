"""«Sostieni mm-FeedLab»: the donation box is feedlab_core.donate, the same for mm-FeedLab and cm-FeedLab
(name from feedlab_core.product). Here only mm-FeedLab's PayPal account: feedlab/paypal.txt, written by the
release build from the PAYPAL_ACCOUNT repository variable (FEEDLAB_PAYPAL still wins). No account = no box.
"""
from pathlib import Path

from feedlab_core.donate import *  # noqa: F401,F403
from feedlab_core import donate as core

try:
    core.set_account(Path(__file__).with_name("paypal.txt").read_text(encoding="utf-8"))
except OSError:
    pass
