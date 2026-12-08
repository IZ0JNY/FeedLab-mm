"""mm-FeedLab Pro (TEST): edition switch, WSL2/Palace checks and the Palace command, with a fake wsl.exe."""
import importlib

import pytest

from feedlab import edition, palace_wsl as pw


def test_edition_env(monkeypatch):
    monkeypatch.setenv("FEEDLAB_EDITION", "pro")
    e = importlib.reload(edition)
    assert e.PRO and e.label("0.7") == "mm-FeedLab Pro 0.7 TEST"
    monkeypatch.setenv("FEEDLAB_EDITION", "normal")
    e = importlib.reload(edition)
    assert not e.PRO and e.label("0.7") == "mm-FeedLab 0.7"
    monkeypatch.delenv("FEEDLAB_EDITION")
    importlib.reload(edition)


def test_decode_utf16_and_utf8():
    assert pw.decode("Ubuntu\r\n".encode("utf-16-le")).strip() == "Ubuntu"
    assert pw.decode("\ufeffWSL 2.4.13".encode("utf-16-le")).startswith("WSL")
    assert pw.decode("già".encode("utf-8")) == "già"
    assert pw.decode(None) == ""


def test_to_wsl_path():
    assert pw.to_wsl_path(r"C:\Users\Ivan\Documents\mm-FeedLab\job 1") == "/mnt/c/Users/Ivan/Documents/mm-FeedLab/job 1"
    assert pw.to_wsl_path("D:\\") == "/mnt/d"
    assert pw.to_wsl_path("/home/x") == "/home/x"


def _fake(answers):
    calls = []

    def run(cmd, timeout=120, input=None):
        calls.append(cmd)
        key = " ".join(cmd[1:3])
        for k, v in answers.items():
            if key.startswith(k):
                return v
        return 1, ""
    return run, calls


@pytest.mark.parametrize("answers,done,palace", [
    ({}, [], False),                                                              # no WSL2
    ({"--version": (0, "WSL version: 2.4.13.0\n"), "--list --quiet": (0, "Ubuntu\n")}, ["wsl"], False),
    ({"--version": (0, "WSL version: 2.4.13.0\n"), "--list --quiet": (0, "Ubuntu\nFeedLab-Palace\n"),
      "-d FeedLab-Palace": (1, "")}, ["wsl", "distro"], False),
    ({"--version": (0, "WSL version: 2.4.13.0\n"), "--list --quiet": (0, "FeedLab-Palace\n"),
      "-d FeedLab-Palace": (0, "0.15.0\n")}, ["wsl", "distro", "palace", "test"], True),
])
def test_check(monkeypatch, answers, done, palace):
    run, _ = _fake(answers)
    monkeypatch.setattr(pw, "RUN", run)
    monkeypatch.setattr(pw, "IS_WIN", True)
    d = pw.check()
    assert d["steps_done"] == done and d["palace"] is palace
    if palace:
        assert d["version"] == "0.15.0" and d["wsl"] == "2.4.13"


def test_check_not_windows(monkeypatch):
    monkeypatch.setattr(pw, "IS_WIN", False)
    assert pw.check() == {"windows": False, "wsl": "", "distro": False, "palace": False, "version": "", "steps_done": []}


def test_palace_command(monkeypatch, tmp_path):
    monkeypatch.setattr(pw, "IS_WIN", True)
    cmd = pw.palace_command(r"C:\sim\feed 47\palace.json", np=4)
    assert cmd == ["wsl.exe", "-d", "FeedLab-Palace", "-u", "root", "--cd", "/mnt/c/sim/feed 47", "--",
                   "feedlab-palace", "-np", "4", "palace.json"]
    monkeypatch.setattr(pw, "IS_WIN", False)
    assert pw.palace_command(tmp_path / "c.json", np=2) == ["palace", "-np", "2", "c.json"]


def test_install_script_lf_and_steps():
    # a Windows checkout may turn LF into CRLF: the script is fed to bash with the CRs removed (_install_palace)
    txt = pw.SCRIPT.read_text(encoding="utf-8").replace("\r\n", "\n")
    assert "\r" not in txt
    for sub in pw.SUB_LABELS:
        assert f'echo "@@STEP {sub}"' in txt
    assert "/usr/local/bin/feedlab-palace" in txt and "@@DONE" in txt


def test_guided_install_skips_done_steps(monkeypatch, tmp_path):
    """Everything already there: no administrator prompt, no download, only the final test."""
    run, calls = _fake({"--version": (0, "WSL version: 2.4.13.0\n"), "--list --quiet": (0, "FeedLab-Palace\n"),
                        "-d FeedLab-Palace": (0, "0.15.0\nok\n")})
    monkeypatch.setattr(pw, "RUN", run)
    monkeypatch.setattr(pw, "IS_WIN", True)
    d = pw.guided_install(tmp_path / "st.json")
    assert d["state"] == "done" and d["steps_done"][-1] == "test"
    assert not any(c[0] == "powershell.exe" or "--install" in c for c in calls)


def test_guided_install_reboot_after_wsl(monkeypatch, tmp_path):
    run, calls = _fake({"-NoProfile -ExecutionPolicy": (0, "")})                  # UAC ok, WSL not yet usable
    monkeypatch.setattr(pw, "RUN", run)
    monkeypatch.setattr(pw, "IS_WIN", True)
    d = pw.guided_install(tmp_path / "st.json")
    assert d["state"] == "reboot"
    assert any(c[0] == "powershell.exe" for c in calls)


def test_pro_installer_next_to_mm_feedlab():
    """The Pro TEST installer: own AppId, folder, shortcuts and files; mm-FeedLab's installer stays as it is."""
    import sys
    from pathlib import Path
    root = Path(__file__).resolve().parent.parent
    sys.path.insert(0, str(root / "windows"))
    import pro_iss
    src = (root / "windows" / "feedlab.iss").read_text(encoding="utf-8-sig")
    pro = pro_iss.make(src)
    assert pro_iss.GUID not in pro and pro_iss.PRO_GUID in pro
    for s in ("AppName=mm-FeedLab Pro\n", r"DefaultDirName={localappdata}\Programs\mm-FeedLab Pro",
              "OutputBaseFilename=mm-FeedLab-Pro-Setup-", r"..\build\FeedLab-mm-Pro\*",
              r'Name: "{autodesktop}\mm-FeedLab Pro"'):
        assert s in pro, s
    assert "uninsdeletekey" not in pro                      # the shared language setting stays
    ps = (root / "windows" / "build.ps1").read_text()
    assert '-Edition' not in ps or '"$build\\app\\edition.txt" "pro"' in ps
