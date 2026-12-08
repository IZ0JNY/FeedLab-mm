"""Writes windows/feedlab-pro.gen.iss: the mm-FeedLab installer turned into the mm-FeedLab Pro TEST installer
(Palace FEM in WSL2, Ivan 8/12/2026). Own AppId, folder, shortcuts and file names, so Pro installs next to mm-FeedLab
without touching it; the language setting is shared and not deleted when Pro is uninstalled.
Usage: python windows/pro_iss.py   (called by build.ps1 -Edition pro)"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
GUID, PRO_GUID = "A697F772-0A2E-40A6-958F-D36E34AE8E6D", "6E1B2C55-3F7A-4C1E-9B8D-2A4F5C7E9D10"
NAME, PRO = "mm-FeedLab", "mm-FeedLab Pro"
SWAPS = [
    (GUID, PRO_GUID),
    ("OutputBaseFilename=mm-FeedLab-Setup-", "OutputBaseFilename=mm-FeedLab-Pro-Setup-"),
    ("..\\build\\FeedLab-mm\\*", "..\\build\\FeedLab-mm-Pro\\*"),
    ("AppName=mm-FeedLab\n", f"AppName={PRO}\n"),
    ("AppVerName=mm-FeedLab ", f"AppVerName={PRO} "),
    ("\\Programs\\mm-FeedLab\n", f"\\Programs\\{PRO}\n"),
    ("DefaultGroupName=mm-FeedLab\n", f"DefaultGroupName={PRO}\n"),
    ("UninstallDisplayName=mm-FeedLab ", f"UninstallDisplayName={PRO} "),
    ("VersionInfoProductName=mm-FeedLab\n", f"VersionInfoProductName={PRO}\n"),
    ("AlreadyThere=mm-FeedLab ", f"AlreadyThere={PRO} "),
    ("{autoprograms}\\mm-FeedLab", f"{{autoprograms}}\\{PRO}"),
    ("{autodesktop}\\mm-FeedLab", f"{{autodesktop}}\\{PRO}"),
    ("{cm:LaunchProgram,mm-FeedLab}", f"{{cm:LaunchProgram,{PRO}}}"),
    ('ValueData: "{language}"; Flags: uninsdeletekey', 'ValueData: "{language}"'),
]


def make(src: str) -> str:
    for a, b in SWAPS:
        if a not in src:
            raise SystemExit(f"pro_iss: '{a}' not found in feedlab.iss")
        src = src.replace(a, b)
    return src


if __name__ == "__main__":
    src = (HERE / "feedlab.iss").read_text(encoding="utf-8-sig")
    (HERE / "feedlab-pro.gen.iss").write_text(make(src), encoding="utf-8-sig")
    print("windows/feedlab-pro.gen.iss")
