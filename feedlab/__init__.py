# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Ivan De Cesaris, IZ0JNY
"""mm-FeedLab — design and analysis of microwave dish feeds, 10-241 GHz (millimetre bands, plus 10 GHz).

The engine (geometry, mode matching, openEMS, mechanics, 3D, drawings, IT/EN texts) is FeedLab-core, the
package `feedlab_core` shared with the other FeedLab programs: here it is the git submodule `core/` (in the
installed program it sits next to this package). This package is the program around it: the interface,
credits, packaging (new-version notice, donation box and glossary come from the core). Knowledge base: docs/KNOWLEDGE_BASE.md.
"""
import sys as _sys
from pathlib import Path as _Path

NAME = "mm-FeedLab"
__version__ = "1.0"
REPO = "IZ0JNY/FeedLab-mm"
BAND_TEXT = "10–241 GHz"
F_MIN_GHZ, F_MAX_GHZ = 8.0, 260.0           # 24 to 241 GHz, plus 10 GHz until FeedLab cm 1.0 (Ivan 2026-12-05)

try:                                          # installed program: feedlab_core next to feedlab
    import feedlab_core as _core
except ImportError:                           # source checkout: the core/ submodule
    _sub = _Path(__file__).resolve().parent.parent / "core"
    if not (_sub / "feedlab_core" / "__init__.py").exists():
        raise ImportError("FeedLab-core missing: run  git submodule update --init  in the mm-FeedLab folder")
    _sys.path.insert(0, str(_sub))
    import feedlab_core as _core

_MAN = _Path(__file__).resolve().parent.parent / "docs" / "manual"
# the full-wave tab is «🖥️ Simulazione full-wave» (openEMS and Palace): the texts shared with cm-FeedLab that point
# to «Full-wave openEMS» follow it
_FW_TAB = (("scheda 🖥️ Full-wave openEMS", "scheda 🖥️ Simulazione full-wave"),
           ("scheda **Full-wave openEMS**", "scheda **Simulazione full-wave**"),
           ("scheda Full-wave openEMS", "scheda Simulazione full-wave"),
           ("🖥️ Full-wave openEMS tab", "🖥️ Full-wave simulation tab"),
           ("**Full-wave openEMS** tab", "**Full-wave simulation** tab"),
           ("Full-wave openEMS tab", "Full-wave simulation tab"),
           ("tab Full-wave openEMS", "tab Full-wave simulation"),
           ("Full-wave openEMS", "Full-wave"))
_core.product.configure(name=NAME, version=__version__, dirname=NAME, repo=REPO, full_wave=True,
                        f_min_ghz=F_MIN_GHZ, f_max_ghz=F_MAX_GHZ, rename=_FW_TAB,
                        manuals={"it": f"{NAME}_Manuale_IT.pdf", "en": f"{NAME}_User_Manual_EN.pdf"})
try:                                          # settings, server key and simulations of the old separate edition
    from feedlab import migrate as _mig
    _mig.migrate(NAME)
except Exception:                             # noqa: BLE001  never blocks the start; the old folders stay as they were
    pass
from feedlab import texts as _texts  # noqa: E402
_core.product.configure(texts=_texts.ENTRIES)

from feedlab_core import waveguide, reflector, patterns, efficiency, horns, cassegrain, noise  # noqa: E402,F401
