"""Windows package: python.org's interpreters stay untouched (signed), so antivirus heuristics have nothing to
flag; the FeedLab icon comes from the shortcuts (same AppUserModelID as the process) and the window."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _iss() -> str:
    """feedlab.iss as Inno Setup compiles it for the normal edition: {#MyApp...} replaced by their #define defaults
    (build.ps1 -Edition PRO passes other values on the command line)."""
    import re
    iss = (ROOT / "windows" / "feedlab.iss").read_text(encoding="utf-8-sig")
    defs = dict(re.findall(r'^\s*#define\s+(\w+)\s+"([^"]*)"', iss, re.M))
    return re.sub(r"\{#(\w+)\}", lambda m: defs.get(m.group(1), m.group(0)), iss)


def test_no_modified_interpreter():
    build = (ROOT / "windows" / "build.ps1").read_text(encoding="utf-8")
    iss = _iss()
    assert "rcedit-x64.exe" not in build and "& $rcedit" not in build and 'Copy-Item "$build\\python\\pythonw.exe"' not in build
    for line in iss.splitlines():
        if line.startswith(("Name:", "Filename:")) and "Filename:" in line:
            assert "FeedLab.exe" not in line
    assert 'Type: files; Name: "{app}\\python\\FeedLab.exe"' in iss       # removed on upgrade from 0.4.10


def test_shortcuts_share_the_app_id():
    """Each shortcut carries the AppUserModelID of the program it starts (FeedLab or EMELab)."""
    from feedlab import desktop
    iss = _iss()
    shortcuts = [l for l in iss.splitlines() if l.startswith('Name: "{auto')]
    assert shortcuts
    for l in shortcuts:
        app = desktop.APPS["feedlab"]
        assert f'AppUserModelID: "{app["app_id"]}"' in l and app["ico"] in l



def test_checksums_published():
    wf = (ROOT / ".github" / "workflows" / "windows.yml").read_text()
    assert "SHA256SUMS.txt" in (ROOT / "windows" / "build.ps1").read_text(encoding="utf-8")
    assert "SHA256SUMS.txt" in wf and "Get-AuthenticodeSignature" in wf


def test_installer_does_not_download_openems():
    """openEMS is installed from inside the app (tab Full-wave openEMS), never by the setup."""
    iss = _iss()
    assert "openems" not in iss.lower()


def test_signing_is_optional():
    """SignPath signing runs only with its secret, never blocks the release, and checksums follow the signed file."""
    wf = (ROOT / ".github" / "workflows" / "windows.yml").read_text(encoding="utf-8")
    assert "signpath/github-action-submit-signing-request@v1" in wf
    assert "if: env.SIGNPATH_API_TOKEN != ''" in wf and "continue-on-error: true" in wf
    i_sign, i_sums, i_install = wf.index("Sign the installer"), wf.index("Use the signed installer"), \
        wf.index("Silent install")
    assert i_sign < i_sums < i_install
    assert (ROOT / "windows" / "signpath" / "artifact-configuration.xml").exists()
    assert "SignPath Foundation" in (ROOT / "docs" / "CODE_SIGNING.md").read_text(encoding="utf-8")


def test_existing_folder_is_reported_and_output_kept():
    """Installing over an existing FeedLab says so (IT/EN) and asks; only python\\ and app\\ are wiped, never output\\."""
    iss = _iss()
    assert "italian.AlreadyThere=" in iss and "english.AlreadyThere=" in iss
    assert "CustomMessage('AlreadyThere')" in iss and "function InitializeSetup" in iss and "wpReady" in iss
    assert "WizardSilent" in iss                      # silent installs/updates never stop on the question
    assert "{A697F772-0A2E-40A6-958F-D36E34AE8E6D}_is1" in iss and "AppId={{A697F772-0A2E-40A6-958F-D36E34AE8E6D}" in iss
    wiped = [l for l in iss.splitlines() if l.startswith("Type: filesandordirs")]
    assert wiped and all("output" not in l for l in wiped)


def test_installed_next_to_feedlab_not_over_it():
    """mm-FeedLab is a program of its own: other AppId, folder, shortcuts and settings than FeedLab, so the two can
    be installed together; the engine (FeedLab-core) is packed next to the program package."""
    iss = _iss()
    assert "6E3F2A41-9B0C-4E5D-A7C2-2F1E0D5B8C47" not in iss                  # FeedLab's AppId
    assert "AppName=mm-FeedLab\n" in iss and r"DefaultDirName={localappdata}\Programs\mm-FeedLab" in iss
    assert r'Subkey: "Software\mm-FeedLab"' in iss and "OutputBaseFilename=mm-FeedLab-Setup-" in iss
    ps = (ROOT / "windows" / "build.ps1").read_text(encoding="utf-8")
    assert r'"$root\core\feedlab_core" "$build\app\feedlab_core"' in ps
    assert 'cp -r "$ROOT/core/feedlab_core" "$DEST/app/"' in (ROOT / "linux" / "build.sh").read_text()


def test_pro_edition_name_in_window_and_loading(monkeypatch):
    """mm-FeedLab PRO (feedlab/EDITION = PRO): window title, loading screen and taskbar id carry «PRO», also after
    main() picks the program from APPS again; the title is still translated."""
    import importlib
    import feedlab
    from feedlab_core import i18n
    monkeypatch.setattr(feedlab, "EDITION", "PRO")
    from feedlab import desktop
    d = importlib.reload(desktop)
    try:
        assert d.APPS["feedlab"]["name"] == "mm-FeedLab PRO" and d.APP_ID == "IZ0JNY.FeedLab-mmPRO"
        i18n.set_lang("en")
        assert d.window_title(d.APPS["feedlab"]) == "mm-FeedLab PRO — Microwave Feed/Illuminator Design Lab"
        i18n.set_lang("it")
        assert d.window_title(d.APPS["feedlab"]).startswith("mm-FeedLab PRO — Laboratorio")
    finally:
        monkeypatch.setattr(feedlab, "EDITION", "")
        d = importlib.reload(desktop)
        assert d.window_title().startswith("mm-FeedLab — ")
