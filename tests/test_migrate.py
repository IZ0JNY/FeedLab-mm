"""The folders of the old test edition «FeedLab PRO» are copied into mm-FeedLab's, paths fixed (feedlab.migrate)."""
import json
import os
import time

from feedlab import migrate as m


def _setup(tmp_path, monkeypatch):
    home = tmp_path / "home"
    cfg = tmp_path / "appdata"
    monkeypatch.setattr(m.Path, "home", classmethod(lambda cls: home))
    monkeypatch.setenv("APPDATA", str(cfg))
    monkeypatch.setenv("XDG_CONFIG_HOME", str(cfg))
    monkeypatch.delenv("FEEDLAB_CONFIG", raising=False)
    monkeypatch.delenv("FEEDLAB_HOME", raising=False)
    monkeypatch.setattr(m, "_docs_bases", lambda: [home / "Documents"])
    monkeypatch.setattr(m, "_install_dirs", lambda: None)
    old_cfg = cfg / "FeedLab PRO"
    old_cfg.mkdir(parents=True)
    (old_cfg / "palace_ssh_key").write_text("KEY")
    old_docs = home / "Documents" / "FeedLab PRO"
    (old_cfg / "settings.json").write_text(json.dumps({"work_dir": str(old_docs / "openEMS")}))
    jd = old_docs / "openEMS" / "job1"
    jd.mkdir(parents=True)
    (jd / "palace_run.py").write_text(f'import sys\nOUT = r"{old_docs}"\n')
    (old_docs / "openEMS" / "queue_1.json").write_text(json.dumps({"jobs": [str(jd)]}))
    return cfg, home, old_cfg, old_docs, jd


def test_copies_and_fixes_paths(tmp_path, monkeypatch):
    cfg, home, old_cfg, old_docs, jd = _setup(tmp_path, monkeypatch)
    m.migrate("mm-FeedLab")
    new_cfg, new_docs = cfg / "mm-FeedLab", home / "Documents" / "mm-FeedLab"
    assert (new_cfg / "palace_ssh_key").read_text() == "KEY"
    assert json.loads((new_cfg / "settings.json").read_text())["work_dir"] == str(new_docs / "openEMS")
    assert str(new_docs) in (new_docs / "openEMS" / "job1" / "palace_run.py").read_text()
    assert json.loads((new_docs / "openEMS" / "queue_1.json").read_text())["jobs"] == [str(new_docs / "openEMS" / "job1")]
    assert (old_cfg / "palace_ssh_key").exists() and (jd / "palace_run.py").exists()      # old folders untouched
    assert (new_cfg / m.MARK).exists()


def test_late_results_brought_over_and_second_start_does_not_copy_again(tmp_path, monkeypatch):
    cfg, home, old_cfg, old_docs, jd = _setup(tmp_path, monkeypatch)
    m.migrate("mm-FeedLab")
    new_docs = home / "Documents" / "mm-FeedLab"
    (new_docs / "openEMS" / "job1" / "mine.txt").write_text("new")
    time.sleep(0.05)
    later = time.time() + 5
    (jd / "results.json").write_text('{"ok": true}')
    os.utime(jd / "results.json", (later, later))
    m.migrate("mm-FeedLab")
    assert (new_docs / "openEMS" / "job1" / "results.json").read_text() == '{"ok": true}'
    assert (new_docs / "openEMS" / "job1" / "mine.txt").read_text() == "new"


def test_nothing_without_old_folders_or_with_env(tmp_path, monkeypatch):
    monkeypatch.setenv("FEEDLAB_HOME", str(tmp_path))
    assert m.migrate("mm-FeedLab") == []


def test_copies_into_existing_new_folder(tmp_path, monkeypatch):
    """The installer/program may create the new settings folder before the first start (CI 0.8)."""
    from feedlab import migrate as mp
    monkeypatch.delenv("FEEDLAB_CONFIG", raising=False)
    monkeypatch.delenv("FEEDLAB_HOME", raising=False)
    old, new = tmp_path / "old", tmp_path / "new"
    (old / "sub").mkdir(parents=True)
    (old / "palace_ssh_key").write_text("chiave")
    (old / "sub" / "a.txt").write_text("x")
    (new / "logs").mkdir(parents=True)
    (new / "keep.txt").write_text("mine")
    (old / "keep.txt").write_text("old")
    log = []
    assert mp._copy(old, new, log)
    assert (new / "palace_ssh_key").read_text() == "chiave" and (new / "sub" / "a.txt").exists()
    assert (new / "keep.txt").read_text() == "mine"


def test_old_folders_appearing_after_a_first_empty_start_are_copied(tmp_path, monkeypatch):
    """A start before the old folders existed (a test run of the build) must not stop their copy later (0.8 CI)."""
    cfg, home, old_cfg, old_docs, jd = _setup(tmp_path, monkeypatch)
    import shutil
    hidden = tmp_path / "hidden"
    shutil.move(str(old_cfg), str(hidden / "cfg"))
    shutil.move(str(old_docs), str(hidden / "docs"))
    m.migrate("mm-FeedLab")                                       # nothing to copy yet
    shutil.move(str(hidden / "cfg"), str(old_cfg))
    shutil.move(str(hidden / "docs"), str(old_docs))
    m.migrate("mm-FeedLab")
    assert (cfg / "mm-FeedLab" / "palace_ssh_key").read_text() == "KEY"
    assert (home / "Documents" / "mm-FeedLab" / "openEMS" / "job1" / "palace_run.py").exists()
    (cfg / "mm-FeedLab" / "palace_ssh_key").unlink()             # copied once: not brought back again
    m.migrate("mm-FeedLab")
    assert not (cfg / "mm-FeedLab" / "palace_ssh_key").exists()


def test_servers_added_to_the_settings_already_there(tmp_path, monkeypatch):
    """mm-FeedLab was used before (it has its settings.json): the servers of the old edition are added, the rest kept."""
    cfg, home, old_cfg, old_docs, jd = _setup(tmp_path, monkeypatch)
    (old_cfg / "settings.json").write_text(json.dumps({"servers": [{"id": "s1", "host": "h", "user": "u"}], "language": "en"}))
    new_cfg = cfg / "mm-FeedLab"
    new_cfg.mkdir(parents=True)
    (new_cfg / "settings.json").write_text(json.dumps({"language": "it"}))
    m.migrate("mm-FeedLab")
    st = json.loads((new_cfg / "settings.json").read_text())
    assert st["language"] == "it" and st["servers"][0]["host"] == "h"


def test_nothing_written_for_who_never_had_the_old_edition(tmp_path, monkeypatch):
    cfg, home, old_cfg, old_docs, jd = _setup(tmp_path, monkeypatch)
    import shutil
    shutil.rmtree(old_cfg)
    shutil.rmtree(old_docs)
    assert m.migrate("mm-FeedLab") == [] and not (cfg / "mm-FeedLab").exists()
