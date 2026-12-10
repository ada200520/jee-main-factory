#!/usr/bin/env python3
"""Compare blind-solver answers with the key. Usage: chapter_test_compare.py <slug> <stem> <suffix-list e.g. 1,2> [round-tag e.g. '' or _fix]
Reads tests/<slug>/<stem>_chapter_test.json and tests/<slug>/blind/check{A,B}_<n><tag>.json ; prints mismatches and defects."""
import json, sys
from pathlib import Path
slug, stem, parts = sys.argv[1], sys.argv[2], sys.argv[3].split(",")
tag = sys.argv[4] if len(sys.argv) > 4 else ""
root = Path(__file__).resolve().parents[1] / "tests" / slug
test = json.loads((root / f"{stem}_chapter_test.json").read_text())
qs = {q["id"]: q for q in test["questions"]}
bad = 0
for n in parts:
    for who in "AB":
        f = root / "blind" / f"check{who}_{n}{tag}.json"
        if not f.exists():
            print("MISSING", f.name); continue
        for r in json.loads(f.read_text()):
            q = qs[r["id"]]
            key = q.get("answer_int") if q.get("kind") == "numerical" else q.get("answer")
            ok = str(r["answer"]).strip() == str(key).strip()
            long_calc = isinstance(r.get("calc_lines"), int) and r["calc_lines"] > (4 if int(q.get("level") or 3) >= 4 else 3)
            if not ok or r.get("defects") or r.get("confidence") == "low" or long_calc:
                bad += 1
                print(f"{f.name} {r['id']}: solver={r['answer']} key={key} conf={r.get('confidence')} L{r.get('level')} calc_lines={r.get('calc_lines')} defects={r.get('defects')}")
print("flagged:", bad)
