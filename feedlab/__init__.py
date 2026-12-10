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
# edition of a test build (windows/build.ps1 -Edition PRO writes feedlab/EDITION): «FeedLab PRO» has the Palace
# tab (frequency-domain FEM, FeedLab-core), installs next to mm-FeedLab and has its own folders (feedlab.migrate_pro)
_EDF = _Path(__file__).with_name("EDITION")
_EDL = _EDF.read_text(encoding="utf-8").split() if _EDF.exists() else []
EDITION = _EDL[0] if _EDL else ""
if len(_EDL) > 1:                             # the test build's own number (windows/PRO_VERSION: 0.7.1, 0.7.2, ...)
    __version__ = _EDL[1]
DISPLAY_NAME = f"FeedLab {EDITION}" if EDITION else NAME   # the PRO is «FeedLab PRO», not «mm-FeedLab PRO» (Ivan 9/12/2026)
DIRNAME = f"FeedLab {EDITION}" if EDITION else NAME   # folders: %APPDATA%\\FeedLab PRO, Documents\\FeedLab PRO (feedlab.migrate_pro)
FILE_NAME = DISPLAY_NAME.replace(" ", "-")   # start of saved file names: FeedLab-PRO_… in the PRO (Ivan 9/12/2026)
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

_MAN = _Path(__file__).resolve().parent.parent / "docs" / "manual"
# in the PRO the openEMS tab is «🖥️ Simulazione full-wave» (openEMS and Palace): the texts that point to the old
# «Full-wave openEMS» tab follow it (Ivan 10/12/2026: no leftovers of mm-FeedLab)
_FW_TAB = (("scheda 🖥️ Full-wave openEMS", "scheda 🖥️ Simulazione full-wave"),
           ("scheda **Full-wave openEMS**", "scheda **Simulazione full-wave**"),
           ("scheda Full-wave openEMS", "scheda Simulazione full-wave"),
           ("🖥️ Full-wave openEMS tab", "🖥️ Full-wave simulation tab"),
           ("**Full-wave openEMS** tab", "**Full-wave simulation** tab"),
           ("Full-wave openEMS tab", "Full-wave simulation tab"),
           ("tab Full-wave openEMS", "tab Full-wave simulation"),
           ("Full-wave openEMS", "Full-wave"))
_MB = "FeedLab_PRO" if EDITION and (_MAN / "FeedLab_PRO_User_Manual_EN.pdf").exists() else NAME   # PRO manual when there
_core.product.configure(name=DISPLAY_NAME, version=__version__, dirname=DIRNAME, repo=REPO, edition=EDITION,
                        f_min_ghz=F_MIN_GHZ, f_max_ghz=F_MAX_GHZ, low_bands_last_ghz=20.0 if EDITION else 0.0,
                        rename=((f"{NAME} {EDITION}", DISPLAY_NAME), (NAME, DISPLAY_NAME)) + _FW_TAB if EDITION else (),
                        manuals={"it": f"{_MB}_Manuale_IT.pdf", "en": f"{_MB}_User_Manual_EN.pdf"})
if EDITION:                                   # first start of a PRO with its own folders: bring the old ones over
    try:
        from feedlab import migrate_pro as _mig
        _mig.migrate(DIRNAME)
    except Exception:                         # noqa: BLE001  never blocks the start; the old folders stay as they were
        pass
from feedlab import texts as _texts  # noqa: E402
_core.product.configure(texts=_texts.ENTRIES)

from feedlab_core import waveguide, reflector, patterns, efficiency, horns, cassegrain, noise  # noqa: E402,F401
