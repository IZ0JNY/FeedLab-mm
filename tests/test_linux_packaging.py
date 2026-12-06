"""Linux package: built by linux/build.sh in the same workflow as Windows and published in the same release."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_build_script_and_package_files():
    build = (ROOT / "linux" / "build.sh").read_text(encoding="utf-8")
    assert "requirements-desktop.txt" in build and "appimagetool" in build and "SHA256SUMS-linux.txt" in build and "--selftest" in build
    control = (ROOT / "linux" / "control.in").read_text(encoding="utf-8")
    assert "Package: feedlab" in control and "@VERSION@" in control and "@SIZE@" in control
    assert "gir1.2-webkit2-4.1" in control                      # native window, else the browser
    desktop = (ROOT / "linux" / "feedlab.desktop").read_text(encoding="utf-8")
    assert "Exec=feedlab" in desktop and "Icon=feedlab" in desktop


def test_release_has_windows_and_linux():
    wf = (ROOT / ".github" / "workflows" / "windows.yml").read_text()
    assert "linux/build.sh" in wf and "needs: [build, linux]" in wf
    assert "mm-FeedLab-*-x86_64.AppImage" in wf and "mm-FeedLab-Setup-*.exe" in wf
    assert "amd64.deb" not in wf and "--no-deb" in wf             # Ivan (0.4.30): AppImage + Windows only
    assert "gh release upload" in wf                            # adds missing files, never overwrites


def test_release_only_from_a_tag_of_the_app_version():
    """A release goes out only from a pushed tag v<app version>: never on a merge into main, never for an old tag
    such as v1.1.0 (Ivan, 2026-12-06: the old workflow re-published v1.1.0 on every merge)."""
    import re
    wf = (ROOT / ".github" / "workflows" / "windows.yml").read_text()
    job = wf[wf.index("\n  release:"):]
    m = re.search(r"\n    if: (.+)", job)
    assert m and m.group(1).strip() == "github.event_name == 'push' && startsWith(github.ref, 'refs/tags/v')"
    assert "refs/heads/main" not in job
    assert '"$GITHUB_REF_NAME" != "v$app"' in job and "exit 1" in job
    assert job.index("Tag must match the app version") < job.index("gh release")
