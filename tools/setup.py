#!/usr/bin/env python3
"""FAST one-time set-up of the pack (macOS, Linux, Windows), about 2-3 minutes. Run with any Python 3.9+:
    python3 tools/setup.py
1. Gets `uv` (a fast installer) into a small helper folder, makes .venv with Python 3.12 (uv downloads 3.12 by itself if
   this computer has another version) and installs ready-made packages only (never compiles anything).
2. Starts Chromium's download IN THE BACKGROUND (log: .venv/chromium.log); it is needed only later, for PDFs.
3. Runs the quick self-test. Ends 'SETUP OK': start building at once.
If uv cannot be fetched it falls back to plain pip. Safe to run again (finished parts are skipped)."""
import os, shutil, subprocess, sys, venv
from pathlib import Path

PACK = Path(__file__).resolve().parents[1]
V = PACK / ".venv"
WIN = os.name == "nt"
PY = V / ("Scripts/python.exe" if WIN else "bin/python")
BOOT = PACK / ".venv-boot"
BPY = BOOT / ("Scripts/python.exe" if WIN else "bin/python")


def run(cmd, **kw):
    print("+", " ".join(map(str, cmd)), flush=True)
    return subprocess.run(list(map(str, cmd)), cwd=PACK, **kw).returncode


if shutil.which("git") is None:
    sys.exit("git is needed (results go back with git push): install it (winget install Git.Git / brew install git) and run again")

ok_pkgs = PY.exists() and run([PY, "-c", "import sympy, numpy, scipy, matplotlib, PIL, rdkit, jsonschema, playwright"]) == 0
if not ok_pkgs:
    uv = shutil.which("uv")
    if not uv:
        if not BPY.exists():
            venv.create(BOOT, with_pip=True)
        if run([BPY, "-m", "pip", "install", "-q", "--disable-pip-version-check", "uv"]) == 0:
            uv = [BPY, "-m", "uv"]
    else:
        uv = [uv]
    done = False
    if uv:
        if not PY.exists():
            run([*uv, "venv", "--python", "3.12", V])
        done = PY.exists() and run([*uv, "pip", "install", "--python", PY, "--only-binary", ":all:", "-r", "requirements.txt"]) == 0
    if not done:  # fallback: plain pip, ready-made wheels preferred
        if not PY.exists():
            venv.create(V, with_pip=True)
        if run([PY, "-m", "pip", "install", "-q", "--prefer-binary", "-r", "requirements.txt"]):
            sys.exit("package install failed: install Python 3.12 (python.org or `uv python install 3.12`), delete .venv, run again")

log = V / "chromium.log"
if not (V / "chromium.ok").exists():
    cmd = [str(PY), "-c", "import subprocess,sys,pathlib; r=subprocess.run([sys.executable,'-m','playwright','install','chromium']).returncode; "
           "r==0 and pathlib.Path(r'%s').write_text('ok')" % (V / "chromium.ok")]
    flags = {"creationflags": 0x00000008 | 0x00000200} if WIN else {"start_new_session": True}
    subprocess.Popen(cmd, cwd=PACK, stdout=open(log, "w"), stderr=subprocess.STDOUT, **flags)
    print("Chromium is downloading in the background (log:", log, "); it is needed only at FINALIZE.", flush=True)
if run([PY, "tools/selftest.py", "--quick"]):
    sys.exit("quick self-test failed: the lines above say what; fix that one thing and run again")
print("SETUP OK. PY =", PY)
print("Now claim chapters and START THE WORKFLOW at once. Before the first FINALIZE stage run `PY tools/selftest.py` (full).")
