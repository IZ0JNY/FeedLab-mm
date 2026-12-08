# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Ivan De Cesaris, IZ0JNY
"""mm-FeedLab Pro (TEST): guided install of WSL2 + Ubuntu + Palace on Windows, and the command that runs Palace.

Palace (AWS, Apache-2.0) is a 3D finite element solver in the frequency domain. It runs on Linux only, so on Windows
mm-FeedLab Pro uses WSL2 (Linux inside Windows) with a distribution of its own, «FeedLab-Palace», where Palace is
installed with Spack under /opt/feedlab-palace. The simulation itself (geometry → mesh → Palace config → results) is
written in FeedLab-core by the cm-FeedLab project (Ivan 8/12/2026): this module only prepares the machine and gives the
command to run Palace (palace_command / run_palace).

Steps of the guided install (each one is skipped when already done, so after the reboot it starts again from there):
  wsl      WSL2 itself: wsl --install --no-distribution (administrator, then Windows restart)
  distro   the Ubuntu 24.04 distribution «FeedLab-Palace» (wsl --install Ubuntu-24.04 --name FeedLab-Palace)
  palace   packages, Spack and Palace inside it (install_palace.sh, as root; 30-90 minutes, about 10 GB)
  test     feedlab-palace --help

Command line (used by the app in a separate process):  python -m feedlab.palace_wsl install --status FILE
"""
from __future__ import annotations

import os
import re
import subprocess
import sys
import time
from pathlib import Path, PureWindowsPath

IS_WIN = os.name == "nt"
DISTRO = "FeedLab-Palace"
BASE_IMAGE = "Ubuntu-24.04"
WRAPPER = "feedlab-palace"
SCRIPT = Path(__file__).resolve().parent / "palace" / "install_palace.sh"
NO_WINDOW = 0x08000000

STEPS = ["wsl", "distro", "palace", "test"]
STEP_LABELS = {"wsl": "WSL2 (Linux in Windows)", "distro": "Ubuntu 24.04 «FeedLab-Palace»",
               "palace": "Palace (Spack)", "test": "Prova di Palace"}
# sub-steps printed by install_palace.sh («@@STEP name»)
SUB_LABELS = {"packages": "Pacchetti di Ubuntu", "spack": "Spack", "palace": "Compilazione di Palace (30-90 minuti)",
              "wrapper": "Comando feedlab-palace", "test": "Prova di Palace"}


# ------------------------------------------------------------------ running wsl.exe
def decode(b: bytes | str | None) -> str:
    """wsl.exe writes UTF-16LE on its own messages and UTF-8 for the Linux commands: read both."""
    if b is None:
        return ""
    if isinstance(b, str):
        return b
    if len(b) >= 2 and (b[:2] == b"\xff\xfe" or b[1:2] == b"\x00"):
        try:
            return b.decode("utf-16-le").lstrip("\ufeff")
        except UnicodeDecodeError:
            pass
    return b.decode("utf-8", "replace")


def _run(cmd: list[str], timeout: float = 120, input: bytes | None = None) -> tuple[int, str]:
    kw = {"creationflags": NO_WINDOW} if IS_WIN else {}
    try:
        p = subprocess.run(cmd, capture_output=True, timeout=timeout, input=input, **kw)
    except FileNotFoundError:
        return 127, f"{cmd[0]}: non trovato"
    except subprocess.TimeoutExpired:
        return 124, "timeout"
    return p.returncode, (decode(p.stdout) + decode(p.stderr)).replace("\x00", "")


RUN = _run                                                   # tests replace it


def wsl(*args: str, timeout: float = 120, input: bytes | None = None) -> tuple[int, str]:
    return RUN(["wsl.exe", *args], timeout=timeout, input=input)


def in_distro(script: str, distro: str = DISTRO, timeout: float = 120) -> tuple[int, str]:
    """Runs a bash script as root inside the distribution."""
    return wsl("-d", distro, "-u", "root", "--", "bash", "-lc", script, timeout=timeout)


# ------------------------------------------------------------------ state
def wsl_version() -> str:
    """WSL version («2.4.13») or '' when WSL2 is missing (or only the old inbox wsl.exe is there)."""
    rc, out = wsl("--version", timeout=30)
    if rc != 0:
        return ""
    m = re.search(r"(\d+\.\d+\.\d+)", out)
    return m.group(1) if m else ""


def distros() -> list[str]:
    rc, out = wsl("--list", "--quiet", timeout=30)
    if rc != 0:
        return []
    return [ln.strip() for ln in out.splitlines() if ln.strip()]


def check() -> dict:
    """What is already there: {'windows', 'wsl', 'distro', 'palace', 'version', 'steps_done'}."""
    d = {"windows": IS_WIN, "wsl": "", "distro": False, "palace": False, "version": "", "steps_done": []}
    if not IS_WIN:
        return d
    d["wsl"] = wsl_version()
    if not d["wsl"]:
        return d
    d["steps_done"].append("wsl")
    d["distro"] = DISTRO in distros()
    if not d["distro"]:
        return d
    d["steps_done"].append("distro")
    rc, out = in_distro(f"command -v {WRAPPER} >/dev/null && (cat /opt/feedlab-palace/version 2>/dev/null; true)",
                        timeout=60)
    d["palace"] = rc == 0
    if d["palace"]:
        d["steps_done"] += ["palace", "test"]
        d["version"] = next((ln for ln in out.splitlines() if re.match(r"^\d+\.\d+", ln.strip())), "").strip()
    return d


# ------------------------------------------------------------------ paths and running Palace
def to_wsl_path(p: str | Path) -> str:
    """C:\\Users\\Ivan\\x  →  /mnt/c/Users/Ivan/x (the Windows drives as WSL sees them)."""
    w = PureWindowsPath(str(p))
    if not w.drive or not re.match(r"^[A-Za-z]:$", w.drive):
        return str(p).replace("\\", "/")
    rest = "/".join(w.parts[1:])
    return f"/mnt/{w.drive[0].lower()}/{rest}".rstrip("/")


def palace_command(config: str | Path, np: int = 0, distro: str = DISTRO) -> list[str]:
    """The command (for subprocess) that runs Palace on a config file, with np MPI processes (0 = all the cores)."""
    cfg = PureWindowsPath(str(config)) if IS_WIN else Path(config)
    n = np or max(1, (os.cpu_count() or 2))
    if not IS_WIN:
        return ["palace", "-np", str(n), cfg.name]
    return ["wsl.exe", "-d", distro, "-u", "root", "--cd", to_wsl_path(cfg.parent), "--",
            WRAPPER, "-np", str(n), cfg.name]


def run_palace(config: str | Path, np: int = 0, log=print, timeout: float | None = None) -> int:
    """Runs Palace on a config file (working directory = its folder), the output line by line to log."""
    cfg = Path(config)
    kw = {"creationflags": NO_WINDOW} if IS_WIN else {}
    p = subprocess.Popen(palace_command(cfg, np), cwd=str(cfg.parent), stdout=subprocess.PIPE,
                         stderr=subprocess.STDOUT, **kw)
    t0 = time.time()
    for raw in p.stdout:
        log(decode(raw).rstrip())
        if timeout and time.time() - t0 > timeout:
            p.kill()
            return 124
    return p.wait()


# ------------------------------------------------------------------ guided install
def _elevated_wsl_install(log) -> int:
    """wsl --install --no-distribution with the administrator prompt (UAC); waits for it."""
    ps = ("$p = Start-Process -FilePath wsl.exe -ArgumentList '--install','--no-distribution' -Verb RunAs "
          "-Wait -PassThru; exit $p.ExitCode")
    rc, out = RUN(["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", ps], timeout=3600)
    if out.strip():
        log(out.strip())
    return rc


def _install_distro(log) -> bool:
    rc, out = wsl("--install", BASE_IMAGE, "--name", DISTRO, "--no-launch", timeout=3600)
    log(out.strip())
    if rc != 0 and re.search(r"--name|invalid|non valid|unknown|sconosciut", out, re.I):
        # WSL older than 2.4.4: no --name. Update WSL, then try again.
        log("WSL senza --name: aggiorno WSL (wsl --update)…")
        rc2, out2 = wsl("--update", timeout=3600)
        log(out2.strip())
        rc, out = wsl("--install", BASE_IMAGE, "--name", DISTRO, "--no-launch", timeout=3600)
        log(out.strip())
    if rc != 0:
        return False
    rc, out = in_distro("true", timeout=600)                 # first start (as root: no Linux user to create)
    return rc == 0


def _install_palace(st, log) -> bool:
    script = SCRIPT.read_text(encoding="utf-8").replace("\r\n", "\n").encode("utf-8")
    cmd = ["wsl.exe", "-d", DISTRO, "-u", "root", "--", "bash", "-s"]
    kw = {"creationflags": NO_WINDOW} if IS_WIN else {}
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, **kw)
    p.stdin.write(script)
    p.stdin.close()
    version = ""
    for raw in p.stdout:
        line = decode(raw).rstrip()
        if line.startswith("@@STEP "):
            sub = line[7:].strip()
            st.set(sub=sub, progress={"packages": 0.35, "spack": 0.4, "palace": 0.45, "wrapper": 0.9,
                                      "test": 0.95}.get(sub, st.d.get("progress", 0.3)))
            log(f"— {SUB_LABELS.get(sub, sub)}")
        elif line.startswith("@@DONE"):
            version = line[6:].strip()
        elif line:
            log(line)
    ok = p.wait() == 0
    if ok and version:
        in_distro(f"echo {version} > /opt/feedlab-palace/version", timeout=60)
    return ok


def guided_install(status_path: str | Path | None = None) -> dict:
    from feedlab_core.openems_local import StatusFile
    st = StatusFile(status_path)
    log = st.log
    if not IS_WIN:
        st.set(state="error", error="L'installazione guidata con WSL2 serve solo su Windows. Su Linux: spack install palace.")
        return st.d
    try:
        d = check()
        st.set(steps_done=list(d["steps_done"]), progress=0.05)
        if "wsl" not in d["steps_done"]:
            st.set(step="wsl", progress=0.1)
            log("Installo WSL2: Windows chiede l'autorizzazione di amministratore.")
            rc = _elevated_wsl_install(log)
            if not wsl_version():
                if rc == 0:
                    st.set(state="reboot", error="")
                    log("WSL2 installato: riavvia Windows, poi riapri mm-FeedLab Pro e premi di nuovo «Installa».")
                    return st.d
                st.set(state="error", error=f"Installazione di WSL2 non riuscita (codice {rc}). Controlla che la "
                                            "virtualizzazione sia attiva nel BIOS/UEFI.")
                return st.d
            st.set(steps_done=st.d["steps_done"] + ["wsl"])
        if "distro" not in st.d["steps_done"]:
            st.set(step="distro", progress=0.2)
            log(f"Installo Ubuntu 24.04 come «{DISTRO}» (circa 1 GB da scaricare)…")
            if not _install_distro(log):
                st.set(state="error", error="Installazione di Ubuntu in WSL2 non riuscita: vedi i dettagli.")
                return st.d
            st.set(steps_done=st.d["steps_done"] + ["distro"])
        if "palace" not in st.d["steps_done"]:
            st.set(step="palace", progress=0.3)
            if not _install_palace(st, log):
                st.set(state="error", error="Installazione di Palace non riuscita: vedi i dettagli.")
                return st.d
            st.set(steps_done=st.d["steps_done"] + ["palace"])
        st.set(step="test", progress=0.97)
        rc, out = in_distro(f"{WRAPPER} --help >/dev/null && echo ok", timeout=600)
        if rc != 0:
            log(out)
            st.set(state="error", error="Palace è installato ma non parte: vedi i dettagli.")
            return st.d
        st.set(steps_done=st.d["steps_done"] + ["test"], progress=1.0, state="done", step="")
    except Exception as e:                                    # noqa: BLE001 - reported in the app
        st.set(state="error", error=f"{type(e).__name__}: {e}")
    return st.d


def status_file() -> Path:
    from feedlab_core.openems_local import config_dir
    return config_dir() / "palace_install_status.json"


def start_guided_install() -> Path:
    """Starts guided_install in a separate process (it outlives a page reload); returns the status file."""
    from feedlab_core.openems_local import _spawn_detached, config_dir, own_python
    status = status_file()
    if status.exists():
        status.unlink()
    py = own_python() or sys.executable
    _spawn_detached([py, "-m", "feedlab.palace_wsl", "install", "--status", str(status)],
                    cwd=str(Path(__file__).resolve().parent.parent), log=config_dir() / "palace_install.log")
    return status


UNINSTALL_CMD = f"wsl --unregister {DISTRO}"


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    i = sub.add_parser("install")
    i.add_argument("--status")
    sub.add_parser("check")
    a = ap.parse_args()
    if a.cmd == "install":
        r = guided_install(a.status)
        sys.exit(0 if r.get("state") == "done" else 1)
    print(check())
