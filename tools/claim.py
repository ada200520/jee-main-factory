#!/usr/bin/env python3
"""No model. Take chapters so that two computers never make the same one (the lock is `git push`).
    PY tools/claim.py take 4 --who NAME [--from-bottom]    claim the next 4 free chapters of QUEUE.json
    PY tools/claim.py list                                 who has what
A claim is the file claims/<slug>.json, committed and pushed at once. If the push loses a race, the claim is undone,
the newest claims are pulled and the next free chapters are taken. Without a git remote the claim stays local."""
import json, socket, subprocess, sys, time
from pathlib import Path

PACK = Path(__file__).resolve().parents[1]
QUEUE = json.loads((PACK / "QUEUE.json").read_text())


def git(*a):
    return subprocess.run(["git", *a], cwd=PACK, capture_output=True, text=True)


def taken(slug):
    return (PACK / "claims" / f"{slug}.json").exists() or (PACK / "tests" / slug / "DELIVERED.md").exists()


def main():
    if len(sys.argv) < 2 or sys.argv[1] == "list":
        for r in QUEUE:
            p = PACK / "claims" / f"{r['slug']}.json"
            if p.exists():
                c = json.loads(p.read_text())
                print(f"{r['slug']:38s} {c.get('who')}  {c.get('when')}")
        return
    n = int(sys.argv[2])
    who = sys.argv[sys.argv.index("--who") + 1] if "--who" in sys.argv else socket.gethostname()
    remote = bool(git("remote").stdout.strip())
    (PACK / "claims").mkdir(exist_ok=True)
    for attempt in range(6):
        if remote:
            git("pull", "--rebase", "--autostash")
        free = [r for r in QUEUE if not taken(r["slug"])]
        if "--from-bottom" in sys.argv:
            free = free[::-1]
        pick = free[:n]
        if not pick:
            print("nothing free: every chapter is claimed or delivered")
            return
        files = []
        for r in pick:
            p = PACK / "claims" / f"{r['slug']}.json"
            p.write_text(json.dumps({"slug": r["slug"], "who": who, "when": time.strftime("%Y-%m-%d %H:%M")}) + "\n")
            files.append(str(p.relative_to(PACK)))
        git("add", *files)
        git("commit", "-m", f"claim ({who}): " + ", ".join(r["slug"] for r in pick), "--", *files)
        if not remote or git("push").returncode == 0:
            print("CLAIMED by", who + ":", ", ".join(r["slug"] for r in pick), "" if remote else "(local only: no git remote)")
            return
        git("reset", "--soft", "HEAD~1")          # lost the race: undo only this claim commit, keep all work files
        git("restore", "--staged", *files)
        for f in files:
            (PACK / f).unlink(missing_ok=True)
        time.sleep(2 + attempt)
    sys.exit("could not push a claim after 6 tries: check the git remote / sign-in, then run this again")


if __name__ == "__main__":
    main()
