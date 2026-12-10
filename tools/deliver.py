#!/usr/bin/env python3
"""No model. The last mile of ONE finished chapter test: every gate once more, then hand it over (git push).
    PY tools/deliver.py <slug> [--check-only]
Nothing is published from here: the owner's own machine publishes after its own checks. Prints one line per gate;
any STOP = not delivered (fix it and run again). On success writes tests/<slug>/DELIVERED.md, commits the test folder,
its notes and audit, and pushes. If there is no git remote or the push fails, it writes RESULTS/<slug>.zip instead and
says so (send that file to the owner)."""
import json, re, subprocess, sys, time, zipfile
from pathlib import Path

PACK = Path(__file__).resolve().parents[1]
QUEUE = {r["slug"]: r for r in json.loads((PACK / "QUEUE.json").read_text())}
SECRET = re.compile(r"sk-ant-|ghp_[A-Za-z0-9]{20}|gho_[A-Za-z0-9]{20}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY|api[_-]?key\s*[:=]\s*['\"][^'\"]{12}", re.I)
CODELIKE = re.compile(r"^[A-Za-z]{1,5}\d+[a-z]?$")
stops = []


def gate(name, ok, why=""):
    print(("ok   " if ok else "STOP ") + name + ("" if ok else ": " + str(why)[:500]), flush=True)
    if not ok:
        stops.append(name)
    return ok


def run(*cmd):
    r = subprocess.run([sys.executable, *map(str, cmd)], cwd=PACK, capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr).strip()


NOASK = {**__import__("os").environ, "GIT_TERMINAL_PROMPT": "0", "GCM_INTERACTIVE": "never"}   # never hang on a sign-in prompt


def git(*a):
    return subprocess.run(["git", *a], cwd=PACK, capture_output=True, text=True, env=NOASK, timeout=120)


def no_rights(r):
    s = (r.stdout + r.stderr).lower()
    return any(w in s for w in ("403", "permission", "denied", "authentication", "could not read username", "terminal prompts disabled", "not found"))


def ident():
    if git("config", "user.email").stdout.strip():
        return []
    return ["-c", "user.name=helper", "-c", "user.email=helper@users.noreply.github.com"]


def main():
    slug = sys.argv[1]
    if slug not in QUEUE:
        sys.exit(f"{slug} is not in QUEUE.json")
    stem = QUEUE[slug]["stem"]
    T, B = PACK / "tests" / slug, PACK / "tests" / slug / "blind"
    need = [T / f"{stem}_chapter_test.json", T / "verify.txt", T / "types.md", T / f"{stem}_chapter_test.questions.v1.json",
            T / f"{stem}_chapter_test_paper.pdf", T / f"{stem}_chapter_test_key_and_solutions.pdf", PACK / "analysis" / f"{slug}_audit_v2.md",
            PACK / "analysis" / f"{slug}_notes.md", B / "final_done.json", B / "lastfix_done.json", B / "checkA_1_strict.json", B / "checkA_2_strict.json"]
    miss = [str(p.relative_to(PACK)) for p in need if not p.exists()]
    if not gate("all files of a finished test are there", not miss, "missing " + ", ".join(miss)):
        sys.exit(1)
    vt = (T / "verify.txt").read_text()
    gate("verify.txt: 0 FAILS", bool(re.search(r"FAILS?:? *0\b", vt)) and not re.search(r"FAILS?:? *[1-9]", vt), "verify.txt does not end with 0 FAILS")
    rc, out = run("analysis/calc_gate.py", slug, stem)
    gate("calculation + picture gate: 0 FLAGS", rc == 0, out[-400:])
    src = json.loads((T / f"{stem}_chapter_test.json").read_text())
    v1 = json.loads((T / f"{stem}_chapter_test.questions.v1.json").read_text())
    try:
        import jsonschema
        jsonschema.validate(v1, json.loads((PACK / "contracts" / "questions.v1.schema.json").read_text()))
        gate("questions file matches the website's contract", True)
    except Exception as e:  # noqa: BLE001
        gate("questions file matches the website's contract", False, repr(e)[:400])
    qs, sq = v1["questions"], src["questions"]
    gate("same number of questions in both files", len(qs) == len(sq), f"{len(qs)} vs {len(sq)}")
    badname = [q["id"] for q in qs if not q.get("type_id") or not q.get("type_name") or CODELIKE.match(q["type_name"].strip()) or len(q["type_name"].strip()) < 8]
    gate("every question has a readable type_name", not badname, badname[:8])
    badans = [q["id"] for q in qs if (q["type"] == "mcq" and q.get("answer") not in list("ABCD")) or (q["type"] == "integer" and not isinstance(q.get("answer_int"), int))]
    gate("answers are A-D or one integer", not badans, badans[:8])
    pngs = {p.stem for p in (T / "figs").glob("*.png")} if (T / "figs").exists() else set()
    nofig = [q["id"] for q in qs if q["id"] in pngs and not q.get("figure")]
    gate("every picture is inside the questions file", not nofig, "figure missing for " + ", ".join(nofig[:8]))
    extra = [q["id"] for q in qs if q.get("figure") and q["id"] not in pngs]
    gate("no picture without its PNG in figs/", not extra, extra[:8])
    rc, out = run("tools/katex_check.py", T / f"{stem}_chapter_test.questions.v1.json")
    gate("KaTeX renders every string", rc == 0, out[-400:])
    fixc = B / "blind_fixc.json"
    if fixc.exists() and json.loads(fixc.read_text()):
        rc, out = run("analysis/chapter_test_compare.py", slug, stem, "", "fixc")
        gate("re-solves of the last fix round agree with the key", out.strip().endswith("flagged: 0") and "MISSING" not in out, out[-400:])
    leaks = [str(p.relative_to(PACK)) for p in T.rglob("*") if p.is_file() and p.suffix in (".json", ".md", ".py", ".txt", ".html") and SECRET.search(p.read_text(errors="ignore"))]
    gate("no key or password in the test folder", not leaks, leaks[:5])
    if stops:
        print(f"NOT DELIVERED: {len(stops)} gate(s) stopped it")
        sys.exit(1)
    if "--check-only" in sys.argv:
        print("READY (check only: nothing delivered)")
        return
    lv = {}
    for q in sq:
        lv[q.get("level")] = lv.get(q.get("level"), 0) + 1
    (T / "DELIVERED.md").write_text(
        f"# {QUEUE[slug]['chapter']} ({slug}): DELIVERED {time.strftime('%Y-%m-%d %H:%M')}\n"
        f"{len(qs)} questions ({sum(q['type'] == 'mcq' for q in qs)} MCQ + {sum(q['type'] == 'integer' for q in qs)} integer), {v1.get('duration_minutes')} min, "
        f"pictures {sum(1 for q in qs if q.get('figure'))}, levels {dict(sorted(lv.items(), key=lambda kv: str(kv[0])))}.\n"
        "All gates of tools/deliver.py passed. NOT published: the owner's machine publishes after its own checks.\n")
    paths = [f"tests/{slug}", f"analysis/{slug}_notes.md", f"analysis/{slug}_audit_v2.md"]
    if (PACK / "claims" / f"{slug}.json").exists():
        paths.append(f"claims/{slug}.json")
    pushed = False
    if git("remote").stdout.strip():
        git("add", "--", *paths)
        c = git(*ident(), "commit", "-m", f"deliver {slug}: {len(qs)} questions", "--", *paths)
        for _ in range(4 if c.returncode == 0 else 0):
            git(*ident(), "pull", "--rebase", "--autostash")
            if git("push").returncode == 0:
                pushed = True
                break
            time.sleep(3)
    if pushed:
        print(f"DELIVERED {slug}: pushed to the shared repository")
        return
    (PACK / "RESULTS").mkdir(exist_ok=True)
    z = PACK / "RESULTS" / f"{slug}.zip"
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        for rel in paths:
            p = PACK / rel
            for f in ([p] if p.is_file() else [x for x in p.rglob("*") if x.is_file()]):
                zf.write(f, f.relative_to(PACK))
    print(f"DELIVERED {slug} as a FILE (no push possible): send {z} to the owner")


if __name__ == "__main__":
    main()
