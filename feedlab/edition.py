# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Ivan De Cesaris, IZ0JNY
"""Which edition is running: mm-FeedLab (normal) or mm-FeedLab Pro (TEST build, Windows, with the Palace FEM solver
in WSL2; Ivan 8/12/2026).

The Pro build writes the word "pro" in app/edition.txt (windows/build.ps1 -Edition pro); FEEDLAB_EDITION=pro does the
same from a source checkout. Everything else in the program is the same: same settings folder, projects and output.
The Pro test build is never published as a release without Ivan's ok.
"""
from __future__ import annotations

import os
from pathlib import Path

PRO_NAME = "mm-FeedLab Pro"
_FILE = Path(__file__).resolve().parent.parent / "edition.txt"


def _detect() -> str:
    env = os.environ.get("FEEDLAB_EDITION", "").strip().lower()
    if env:
        return env
    try:
        return _FILE.read_text(encoding="utf-8").strip().lower()
    except OSError:
        return ""


EDITION = _detect()
PRO = EDITION == "pro"


def label(version: str) -> str:
    """Title in the sidebar: «mm-FeedLab 0.7» or «mm-FeedLab Pro 0.7 TEST»."""
    return f"{PRO_NAME} {version} TEST" if PRO else f"mm-FeedLab {version}"
