#!/usr/bin/env python3
"""figio - put a question's picture into the questions file (11 Dec 2026).
The older to_questions_v1.py templates wrote `figure: None` for every question, which silently dropped every picture.
Use:  sys.path.insert(0, <the lib folder>); from figio import figure_for
      n["figure"] = figure_for(HERE, q["id"])      # HERE = the test folder; reads HERE/figs/<qid>.png
Returns {"mime": "image/png", "data": <base64>} or None when the question has no picture file."""
import base64
from pathlib import Path

MAX_B64 = 2_800_000   # the questions.v1 contract's limit for one picture


def figure_for(test_dir, qid):
    p = Path(test_dir) / "figs" / f"{qid}.png"
    if not p.exists():
        return None
    data = base64.b64encode(p.read_bytes()).decode("ascii")
    if len(data) > MAX_B64:
        raise ValueError(f"{p} is too big for the questions file ({len(data)} base64 chars): redraw it smaller (about 900 px wide)")
    return {"mime": "image/png", "data": data}
