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
__version__ = "0.7"
REPO = "IZ0JNY/FeedLab-mm"
# edition of a test build (windows/build.ps1 -Edition PRO writes feedlab/EDITION): «mm-FeedLab PRO» has the Palace
# tab (frequency-domain FEM, FeedLab-core) and installs next to mm-FeedLab; settings and Documents stay shared
_EDF = _Path(__file__).with_name("EDITION")
_EDL = _EDF.read_text(encoding="utf-8").split() if _EDF.exists() else []
EDITION = _EDL[0] if _EDL else ""
if len(_EDL) > 1:                             # the test build's own number (windows/PRO_VERSION: 0.7.1, 0.7.2, ...)
    __version__ = _EDL[1]
DISPLAY_NAME = f"FeedLab {EDITION}" if EDITION else NAME   # the PRO is «FeedLab PRO», not «mm-FeedLab PRO» (Ivan 9/12/2026)
BAND_TEXT = "24–241 GHz" if EDITION else "10–241 GHz"      # the PRO speaks of 24-241 GHz; 10 GHz stays, at the end of the menus
F_MIN_GHZ, F_MAX_GHZ = 8.0, 260.0           # 24 to 241 GHz, plus 10 GHz until FeedLab cm 1.0 (Ivan 2026-12-05)

try:                                          # installed program: feedlab_core next to feedlab
    import feedlab_core as _core
except ImportError:                           # source checkout: the core/ submodule
    _sub = _Path(__file__).resolve().parent.parent / "core"
    if not (_sub / "feedlab_core" / "__init__.py").exists():
        raise ImportError("FeedLab-core missing: run  git submodule update --init  in the mm-FeedLab folder")
    _sys.path.insert(0, str(_sub))
    import feedlab_core as _core

_core.product.configure(name=DISPLAY_NAME, version=__version__, dirname=NAME, repo=REPO, edition=EDITION,
                        f_min_ghz=F_MIN_GHZ, f_max_ghz=F_MAX_GHZ, low_bands_last_ghz=20.0 if EDITION else 0.0,
                        rename=((f"{NAME} {EDITION}", DISPLAY_NAME), (NAME, DISPLAY_NAME)) if EDITION else (),
                        manuals={"it": f"{NAME}_Manuale_IT.pdf", "en": f"{NAME}_User_Manual_EN.pdf"})
from feedlab import texts as _texts  # noqa: E402
_core.product.configure(texts=_texts.ENTRIES)

from feedlab_core import waveguide, reflector, patterns, efficiency, horns, cassegrain, noise  # noqa: E402,F401
