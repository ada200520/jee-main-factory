#!/usr/bin/env python3
"""One-time set-up of the pack on any computer (macOS, Linux, Windows). Run with any Python 3.10+:
    python3 tools/setup.py
Creates .venv inside the pack, installs requirements.txt, installs Playwright's Chromium (about 150 MB, used to draw
pictures and build PDFs) and runs tools/selftest.py. Safe to run again. Ends with 'SETUP OK' or says what failed.
If rdkit has no build for your Python, run this with Python 3.12 (`python3.12 tools/setup.py`)."""
import os, shutil, subprocess, sys, venv
from pathlib import Path

PACK = Path(__file__).resolve().parents[1]
V = PACK / ".venv"
PY = V / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def run(cmd):
    print("+", " ".join(map(str, cmd)), flush=True)
    return subprocess.run(list(map(str, cmd)), cwd=PACK).returncode


if sys.version_info < (3, 10):
    sys.exit("Python 3.10 or newer is needed (3.12 is the tested one)")
if shutil.which("git") is None:
    sys.exit("git is needed (results go back with git push)")
if not PY.exists():
    venv.create(V, with_pip=True)
if run([PY, "-m", "pip", "install", "-q", "--upgrade", "pip"]) or run([PY, "-m", "pip", "install", "-q", "-r", "requirements.txt"]):
    sys.exit("pip install failed (if rdkit is the problem: use Python 3.12)")
if run([PY, "-m", "playwright", "install", "chromium"]):
    sys.exit("playwright install chromium failed")
if run([PY, "tools/selftest.py"]):
    sys.exit("self-test failed: fix the cause, never skip it")
print("SETUP OK. PY =", PY)
