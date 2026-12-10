#!/usr/bin/env python3
"""Draft P&C JSON (pnc_chapter_test.json, builder's own format) -> the app's upload file (aftertest.questions.v1).

Writes pnc_chapter_test.questions.v1.json next to this script. Rerun after any change to build_json.py's output.
What changes: header block -> top-level fields; kind mcq/numerical -> type mcq/integer; options dict -> label/text list;
worked_solution string "1. ... 2. ..." -> list of steps; type -> type_id; ideas + option_ideas + slip_answers ideas are
builder notes (the app wants catalogue skill ids there) and stay in the draft only; inspired_by/ncert_line/number dropped.
"""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "lib")); from figio import figure_for  # noqa: E402
src = json.loads((HERE / "pnc_chapter_test.json").read_text())
h = src["header"]

def steps(text: str) -> list[str]:
    """Split "1. a 2. b 3. c" into [a, b, c], taking the markers in order (a stray "3. " inside a step is not a marker)."""
    t = text.strip()
    if not t.startswith("1. "):
        return [t]
    marks, pos, k = [0], 0, 2
    while True:
        i = t.find(f" {k}. ", pos)
        if i < 0:
            break
        marks.append(i + 1)
        pos, k = i + 1, k + 1
    bounds = marks + [len(t) + 1]
    return [re.sub(r"^[0-9]+\. ", "", t[bounds[j]:bounds[j + 1] - 1].strip()) for j in range(len(marks))]

# Solutions the PDF writes with option letters, rewritten to name the expression (checked by hand, 17 Nov 2026).
NO_LETTERS = {
    "pnc-ct-37": [
        r"$\dfrac{15!}{(3!)^5\,5!}$ counts the ways to split 15 objects into 5 unnamed groups of 3: an integer.",
        r"$\dfrac{16!}{(4!)^4}$ and $\dfrac{12!}{(2!)^6}$ are multinomial coefficients (16 into four named groups of 4; 12 into six named pairs): integers.",
        r"$\dfrac{12!}{(4!)^4}$: four groups of 4 need 16 objects; directly $12!/(4!)^4 = 479001600/331776 = 1443.75$, not an integer, so this is the number that is not an integer.",
    ],
}

qs = []
for q in src["questions"]:
    n = {
        "id": q["id"],
        "type": "mcq" if q["kind"] == "mcq" else "integer",
        "type_id": q["type"],
        "level": q["level"],
        "level_reason": ("Tests: " + "; ".join(q.get("ideas", [])) + ".")[:1000],
        "question_text": q["question"],
    }
    if n["type"] == "mcq":
        n["options"] = [{"label": k, "text": q["options"][k]} for k in "ABCD"]
        n["answer"] = q["answer"]
    else:
        n["answer_int"] = q["answer_int"]
    n["worked_solution"] = steps(q["worked_solution"])
    if q["id"] in NO_LETTERS:  # the app shuffles options: a worked solution must never cite an option letter
        n["worked_solution"] = NO_LETTERS[q["id"]]
    n["source_note"] = "Written by Claude for AfterTest JEE Main, 17 Nov 2026"
    n["originality_note"] = q.get("originality_note", "")[:1000]
    n["figure"] = figure_for(HERE, q["id"])   # the picture figs/<qid>.png as base64, None when there is none
    qs.append(n)

out = {
    "schema": "aftertest.questions.v1",
    "title": h["title"],
    "class": h["class"],
    "subject": h["subject"],
    "chapter": h["chapter"],
    "exam_target": h["exam_target"],
    "marks": h["marks"],
    "duration_minutes": h["duration_minutes"],
    "author": {"kind": "claude", "model": "claude-opus-5-5", "date": h["date"]},
    "rights": "owned",
    "questions": qs,
}
dst = HERE / "pnc_chapter_test.questions.v1.json"
dst.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print(f"wrote {dst.name}: {len(qs)} questions ({sum(1 for x in qs if x['type']=='integer')} integer), "
      f"{sum(1 for x in qs if len(x['worked_solution'])==1)} one-step solutions")
