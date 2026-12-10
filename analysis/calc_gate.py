#!/usr/bin/env python3
"""No model. CALCULATION + PICTURE-DECISION gate for one JEE Main chapter test (owner's rules, 11 Dec 2026:
"keep the calculation easy, JEE Main type" and "a picture where it is needed, never forced, never deleted").

Usage: python3 analysis/calc_gate.py <slug> <stem> [--legacy]
Reads tests/<slug>/<stem>_chapter_test.json (and tests/<slug>/figs/<qid>.png). Prints one line per flag, then
'calc_gate: N FLAGS (M noted)'. Exit code 0 only when N = 0.
A CALC flag the writer can defend is answered in that question's `calc_note` (one sentence): it is then printed as NOTED
and not counted (the auditor reads every note). PICTURE flags cannot be noted away.
--legacy: for tests built before 11 Dec 2026 (no hand_calc / picture_decision fields): skips the missing-field flags.
"""
import json, os, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAX_LINES = {1: 3, 2: 3, 3: 3, 4: 4, 5: 4}
# printed constants that may carry 4+ significant digits (still prefer the friendly forms in the brief)
OK = {"3142", "31416", "8314", "821", "8206", "6022", "6023", "6626", "1602", "9109", "1675", "1673", "16726", "2303",
      "591", "592", "9315", "1097", "27315", "1381", "8854", "2998", "4184", "1013", "6931", "3010", "301", "4771", "2718",
      "1414", "1732", "2271", "96485", "101325", "10078", "1836", "1837", "12375", "1242"}
SHOWN = re.compile(r"as shown|in the figure|shown in|figure shows|the figure|given figure|circuit shown|graph shown|"
                   r"shown below|diagram", re.I)


def strip_tex(s):
    s = re.sub(r"\\(?:mathrm|text|mathbf|ce|mathit)\{[^{}]*\}", " ", s)      # formulas / units: C_6H_5OH, kJ
    s = re.sub(r"[_^]\{[^{}]*\}", " ", s)                                     # subscripts, powers
    s = re.sub(r"[_^]-?\d+", " ", s)
    s = re.sub(r"\\[a-zA-Z]+", " ", s)
    return s


def sig(num):
    """significant digits of a printed number, and its bare digit string (for the constants list)."""
    d = num.replace(".", "").lstrip("0")
    if "." not in num:
        d = d.rstrip("0")
    return len(d), d


def ugly(text, limit_dec, limit_int):
    out = []
    for m in re.finditer(r"(?<![\w.])\d+(?:\.\d+)?(?![\w]*\})", strip_tex(text)):
        n = m.group(0)
        k, d = sig(n)
        if d in OK or d.rstrip("0") in OK:
            continue
        if ("." in n and k >= limit_dec) or ("." not in n and k >= limit_int):
            out.append(n)
    return out


def main():
    slug, stem = sys.argv[1], sys.argv[2]
    legacy = "--legacy" in sys.argv
    T = ROOT / "tests" / slug
    d = json.loads((T / f"{stem}_chapter_test.json").read_text())
    qs = d["questions"] if isinstance(d, dict) else d
    flags = noted = pics = nearest = 0
    for q in qs:
        qid, lvl = q["id"], int(q.get("level") or 3)
        text = q.get("question", "") + " " + " ".join((q.get("options") or {}).values() if isinstance(q.get("options"), dict) else [])
        calc, pic = [], []
        hc = q.get("hand_calc")
        if hc is None:
            if not legacy:
                calc.append("no hand_calc (write the by-hand arithmetic lines; [] for a pure concept question)")
        elif not isinstance(hc, list):
            calc.append("hand_calc must be a list of lines")
        else:
            if len(hc) > MAX_LINES.get(lvl, 3):
                calc.append(f"{len(hc)} by-hand lines (limit {MAX_LINES.get(lvl, 3)} at level {lvl})")
            u = ugly(" ".join(map(str, hc)), 5, 6)
            if u:
                calc.append("ugly in-between values " + ", ".join(sorted(set(u))[:5]))
        u = ugly(text, 4, 5)
        if u:
            calc.append("data with 4+ significant digits " + ", ".join(sorted(set(u))[:5]))
        if re.search(r"nearest integer|closest integer|rounded? off", text, re.I):
            nearest += 1
        has_fig = bool(q.get("figure")) or (T / "figs" / f"{qid}.png").exists()
        pics += has_fig
        pdn = (q.get("picture_decision") or "").strip().lower()
        if not pdn:
            if not legacy:
                pic.append("no picture_decision ('yes: <what is drawn>' or 'no: <why one sentence is enough>')")
        elif pdn.startswith("yes") and not has_fig:
            pic.append("picture_decision says yes but figs/%s.png is missing" % qid)
        elif pdn.startswith("no") and has_fig:
            pic.append("has a picture but picture_decision says no")
        elif not pdn.startswith(("yes", "no")):
            pic.append("picture_decision must start with yes or no")
        if SHOWN.search(q.get("question", "")) and not has_fig:
            pic.append("the words point at a figure but there is none")
        note = (q.get("calc_note") or "").strip()
        for c in calc:
            if note:
                noted += 1
                print(f"NOTED {qid}: {c} | note: {note[:160]}")
            else:
                flags += 1
                print(f"FLAG  {qid} CALC: {c}")
        for p in pic:
            flags += 1
            print(f"FLAG  {qid} PICTURE: {p}")
    print(f"questions {len(qs)} | with a picture {pics} | 'nearest integer' {nearest}")
    print(f"calc_gate: {flags} FLAGS ({noted} noted)")
    sys.exit(0 if flags == 0 else 1)


if __name__ == "__main__":
    main()
