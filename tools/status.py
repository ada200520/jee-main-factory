#!/usr/bin/env python3
"""No model. Where every chapter of QUEUE.json stands, read from the files (nothing is kept in anyone's memory).
    PY tools/status.py                      table: chapter, stage, who claimed it
    PY tools/status.py --args --who NAME    JSON for the workflow: the chapters NAME claimed that are not delivered yet
Stages: build < check (4 blind solves + audit) < fixa < resolve_fixa < finalize (PDFs + questions file + final halves)
< strict < lastfix < deliver < done."""
import json, sys
from pathlib import Path

PACK = Path(__file__).resolve().parents[1]
QUEUE = json.loads((PACK / "QUEUE.json").read_text())


def claim(slug):
    p = PACK / "claims" / f"{slug}.json"
    return json.loads(p.read_text()).get("who", "?") if p.exists() else ""


def stage(slug, stem):
    T, B = PACK / "tests" / slug, PACK / "tests" / slug / "blind"
    ex = lambda p: p.exists()
    if ex(T / "DELIVERED.md"):
        return "done", {}
    if not (ex(T / f"{stem}_chapter_test.json") and ex(B / "blind_1.json") and ex(B / "blind_2.json")):
        return "build", {}
    miss = [f"{w}_{n}" for n in "12" for w in "AB" if not ex(B / f"check{w}_{n}.json")]
    aud = ex(PACK / "analysis" / f"{slug}_audit_v2.md")
    if miss or not aud:
        return "check", {"missing_solves": miss, "need_audit": not aud}
    if not ex(B / "blind_fixa.json"):
        return "fixa", {}
    if json.loads((B / "blind_fixa.json").read_text()) and not (ex(B / "checkA_fixa.json") and ex(B / "checkB_fixa.json")):
        return "resolve_fixa", {}
    if not (ex(T / f"{stem}_chapter_test.questions.v1.json") and ex(B / "final_1.json") and ex(B / "final_done.json")):
        return "finalize", {}
    if not (ex(B / "checkA_1_strict.json") and ex(B / "checkA_2_strict.json")):
        return "strict", {}
    if not ex(B / "lastfix_done.json"):
        return "lastfix", {}
    return "deliver", {}


def main():
    rows = []
    for r in QUEUE:
        st, extra = stage(r["slug"], r["stem"])
        rows.append(dict(r, stage=st, extra=extra, who=claim(r["slug"])))
    if "--args" in sys.argv:
        who = sys.argv[sys.argv.index("--who") + 1]
        items = [[r["slug"], r["stem"], r["subject"], r["chapter"], r["stage"], r["extra"].get("missing_solves", []), r["extra"].get("need_audit", True)]
                 for r in rows if r["who"] == who and r["stage"] != "done"]
        print(json.dumps({"pack": str(PACK), "items": items}, ensure_ascii=False))
        return
    for r in rows:
        print(f'{r["slug"]:38s} {r["stage"]:12s} {("claimed by " + r["who"]) if r["who"] else "free":22s} types {r["T"]}+{r["x2"]} {r["extra"] or ""}')
    done = sum(r["stage"] == "done" for r in rows)
    print(f"{len(rows)} chapters | delivered {done} | in work {sum(1 for r in rows if r['who'] and r['stage'] != 'done')} | free {sum(1 for r in rows if not r['who'] and r['stage'] != 'done')}")


if __name__ == "__main__":
    main()
