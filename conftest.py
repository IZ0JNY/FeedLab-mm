# The engine is the core/ submodule (package feedlab_core): importing feedlab puts it on the path and tells it
# which program it runs in (mm-FeedLab), before any test imports feedlab_core.
import feedlab  # noqa: F401


import copy as _copy

import pytest as _pytest


@_pytest.fixture(autouse=True)
def _clean_mount():
    """The app (AppTest) fills geometry.MOUNT and geometry.BASE (a square WR base made the STEP round trip of a later
    test non-round), module globals: give each test the defaults back."""
    from feedlab_core import geometry
    saved = _copy.deepcopy(geometry.MOUNT)
    base = _copy.deepcopy(geometry.BASE)
    yield
    geometry.MOUNT.clear()
    geometry.MOUNT.update(saved)
    geometry.BASE.clear()
    geometry.BASE.update(base)
    geometry.GUIDE_DIAMS.update({"feed": None, "plate": None})
