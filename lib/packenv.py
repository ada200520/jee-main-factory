#!/usr/bin/env python3
"""packenv - where things are in this pack, on any computer (no hard-coded paths).
PACK = the pack folder; KATEX = the bundled KaTeX folder (with a trailing slash); chrome() = a headless Chromium binary
(the one Playwright installed in tools/setup.py) for make_pdf.py: `CH = chrome()`."""
import os
from pathlib import Path

PACK = str(Path(__file__).resolve().parents[1])
KATEX = os.path.join(PACK, "lib", "katex") + os.sep
_CH = None


def chrome():
    global _CH
    if _CH is None:
        env = os.environ.get("PACK_CHROME")
        if env and os.path.exists(env):
            _CH = env
        else:
            from playwright.sync_api import sync_playwright
            with sync_playwright() as p:
                _CH = p.chromium.executable_path
    if not _CH or not os.path.exists(_CH):
        raise RuntimeError("no Chromium found: run `python3 tools/setup.py` again (it installs Playwright's Chromium)")
    return _CH
