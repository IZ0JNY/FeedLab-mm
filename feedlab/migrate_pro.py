# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Ivan De Cesaris, IZ0JNY
"""FeedLab PRO: from «mm-FeedLab» to «FeedLab PRO» folders (Ivan 9/12/2026: «da oggi in poi è solo FeedLab PRO»).

Up to 0.7.5 the PRO used mm-FeedLab's folders. From 0.8 it has its own:

    settings     %APPDATA%\\mm-FeedLab                  -> %APPDATA%\\FeedLab PRO     (SSH key of the server, settings)
    documents    Documents\\mm-FeedLab (openEMS, output) -> Documents\\FeedLab PRO     (simulations, queues)
    program      %LOCALAPPDATA%\\Programs\\mm-FeedLab-PRO -> ...\\Programs\\FeedLab-PRO (its «output» folder)

At the first start the old folders are COPIED (never moved or deleted: mm-FeedLab and a job still running keep
working there), then the absolute paths written in the copies (job scripts palace_run.py and remote_follow.py,
queue_*.json, coda.json, settings.json) are changed to the new folders. At every later start, the jobs that an
old process (a remote follower that was running during the update) changed in the old folder after the copy are
brought over again, files newer there than here. Nothing happens when FEEDLAB_CONFIG / FEEDLAB_HOME are set.
"""
from __future__ import annotations

import json
import os
import shutil
import time
from pathlib import Path

OLD = "mm-FeedLab"
OLD_PROGRAM = "mm-FeedLab-PRO"
MARK = "migrated_from_mm-FeedLab.json"
TEXT_SUFFIXES = {".json", ".py", ".txt", ".log", ".bat", ".cmd", ".sh"}
MAX_TEXT = 5_000_000


def _config_base() -> Path:
    base = os.environ.get("APPDATA") if os.name == "nt" else os.environ.get("XDG_CONFIG_HOME", str(Path.home() / ".config"))
    return Path(base or Path.home())


def _docs_bases() -> list[Path]:
    """Home/Documents (openEMS work folder) and the real Documents folder (outputs, may be moved to OneDrive)."""
    out = [Path.home() / "Documents"]
    try:
        from feedlab import outdir
        real = outdir.documents_dir().parent
        if real not in out:
            out.append(real)
    except Exception:                                    # noqa: BLE001
        pass
    return out


def _variants(a: str, b: str) -> list[tuple[str, str]]:
    """The pair as written in a file: plain, JSON-escaped backslashes, forward slashes."""
    pairs = [(a, b)]
    if "\\" in a:
        pairs += [(a.replace("\\", "\\\\"), b.replace("\\", "\\\\")), (a.replace("\\", "/"), b.replace("\\", "/"))]
    return pairs


def rewrite_paths(root: Path, pairs: list[tuple[str, str]]) -> int:
    """Old folders -> new ones in the small text files under `root` (scripts, json). Returns how many changed."""
    allp = [v for a, b in pairs for v in _variants(a, b)]
    n = 0
    files = [root] if root.is_file() else (p for p in root.rglob("*") if p.is_file())
    for p in files:
        if p.suffix.lower() not in TEXT_SUFFIXES:
            continue
        try:
            if p.stat().st_size > MAX_TEXT:
                continue
            t = p.read_text(encoding="utf-8")
        except Exception:                                # noqa: BLE001  binary or locked: left as it is
            continue
        t2 = t
        for a, b in allp:
            t2 = t2.replace(a, b)
        if t2 != t:
            p.write_text(t2, encoding="utf-8")
            n += 1
    return n


def _copy(old: Path, new: Path, log: list) -> bool:
    """Copy the old folder into the new one. The new folder may already exist (the installer writes the language
    chosen in setup there, the program its logs, before the first start): the files it lacks are added, the ones it
    has are kept (build 0.8 CI: the SSH key was never copied because the folder already existed)."""
    if not old.is_dir():
        return False
    n = 0
    for f in old.rglob("*"):
        if f.is_dir() or f.name.startswith("STOP_") or f.suffix == ".lock":
            continue
        t = new / f.relative_to(old)
        if t.exists():
            continue
        try:
            t.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, t)
            n += 1
        except OSError:
            continue
    if n:
        log.append(f"copied {n} files {old} -> {new}")
    return n > 0


def _install_dirs() -> tuple[Path, Path] | None:
    """(old, new) program folders on Windows, when the program runs from ...\\FeedLab-PRO."""
    try:
        from feedlab import outdir
        new = outdir.install_dir()
    except Exception:                                    # noqa: BLE001
        return None
    if new.name.lower() != "feedlab-pro":
        return None
    return new.parent / OLD_PROGRAM, new


def sync_running(old_work: Path, new_work: Path, since: float, pairs, log: list) -> None:
    """Jobs an old process changed in the old folder after the copy: newer files brought over (results of a
    remote job that finished during the update)."""
    if not old_work.is_dir() or not new_work.is_dir():
        return
    for jd in old_work.iterdir():
        if not jd.is_dir():
            continue
        try:
            if max((f.stat().st_mtime for f in jd.iterdir()), default=0) <= since:
                continue
        except OSError:
            continue
        dst = new_work / jd.name
        for f in jd.rglob("*"):
            if not f.is_file():
                continue
            t = dst / f.relative_to(jd)
            try:
                if t.exists() and t.stat().st_mtime >= f.stat().st_mtime - 1:
                    continue
                t.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(f, t)
                if t.suffix.lower() in TEXT_SUFFIXES:
                    rewrite_paths(t, pairs)
            except OSError:
                continue
        log.append(f"synced {jd.name}")


def migrate(new_name: str) -> list[str]:
    """Copy the old folders to the new ones once, fix their paths, bring over late results. Returns a log."""
    log: list[str] = []
    if os.environ.get("FEEDLAB_CONFIG") or os.environ.get("FEEDLAB_HOME"):
        return log
    cfg_old, cfg_new = _config_base() / OLD, _config_base() / new_name
    docs = [(b / OLD, b / new_name) for b in _docs_bases()]
    inst = _install_dirs()
    pairs = [(str(o), str(n)) for o, n in docs]
    if inst:
        pairs.insert(0, (str(inst[0]), str(inst[1])))
    pairs.append((str(cfg_old), str(cfg_new)))
    mark = cfg_new / MARK
    try:
        prev = json.loads(mark.read_text(encoding="utf-8")) if mark.exists() else None
    except Exception:                                    # noqa: BLE001
        prev = {}
    # a start before the old folders were there (a test run of the build, or the PRO installed before them) wrote
    # the mark with nothing to copy: once they appear they are copied (build 0.8 CI: SSH key never copied)
    redo = prev is not None and not prev.get("had_old", True) and (cfg_old.is_dir() or any(o.is_dir() for o, _ in docs))
    if prev is None or redo:
        copied = _copy(cfg_old, cfg_new, log)
        for o, n in docs:
            _copy(o, n, log)
        if inst and (inst[0] / "output").is_dir():
            out_new = inst[1] / "output"
            if not out_new.exists() or not any(out_new.iterdir()):
                shutil.copytree(inst[0] / "output", out_new, dirs_exist_ok=True)
                log.append(f"copied {inst[0] / 'output'} -> {out_new}")
        n = 0
        if copied:
            n += rewrite_paths(cfg_new, pairs)
        for _, d in docs:
            if d.is_dir():
                n += rewrite_paths(d, pairs)
        log.append(f"paths fixed in {n} files")
        cfg_new.mkdir(parents=True, exist_ok=True)
        had_old = cfg_old.is_dir() or any(o.is_dir() for o, _ in docs)
        mark.write_text(json.dumps({"time": time.time(), "from": [str(cfg_old)] + [str(o) for o, _ in docs],
                                    "had_old": had_old, "log": log}, indent=1), encoding="utf-8")
        return log
    since = float((prev or {}).get("time", 0) or 0)
    if not since:
        return log
    for o, n in docs:
        sync_running(o / "openEMS", n / "openEMS", since, pairs, log)
    return log
