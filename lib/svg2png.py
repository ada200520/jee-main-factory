#!/usr/bin/env python3
"""svg2png.py - render SVG files to PNG with Chromium (geofig's renderer). Run with PWV (Playwright venv), no -I.
Usage: PWV svg2png.py '[["a.svg","a.png"],["b.svg","b.png"]]' [scale=2] [max_kb=250]"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geofig import save_pngs  # noqa: E402

jobs = json.loads(sys.argv[1])
scale = float(sys.argv[2]) if len(sys.argv) > 2 else 2
max_kb = int(sys.argv[3]) if len(sys.argv) > 3 else 250
save_pngs([(open(s).read(), p) for s, p in jobs], scale=scale, max_kb=max_kb)
print("ok", len(jobs))
