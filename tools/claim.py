#!/usr/bin/env python3
"""No model. Take chapters so that two computers never make the same one (the lock is `git push`).
    PY tools/claim.py take 4 --who NAME [--from-bottom]    claim the next 4 free chapters of QUEUE.json
    PY tools/claim.py list                                 who has what
A claim is the file claims/<slug>.json, committed and pushed at once. If the push loses a race, the claim is undone,
the newest claims are pulled and the next free chapters are taken. Without a git remote the claim stays local."""
import json, re, socket, subprocess, sys, time
from pathlib import Path

PACK = Path(__file__).resolve().parents[1]
QUEUE = json.loads((PACK / "QUEUE.json").read_text())


NOASK = {**__import__("os").environ, "GIT_TERMINAL_PROMPT": "0", "GCM_INTERACTIVE": "never"}   # never hang on a sign-in prompt


def git(*a):
    return subprocess.run(["git", *a], cwd=PACK, capture_output=True, text=True, env=NOASK, timeout=120)


def no_rights(r):
    s = (r.stdout + r.stderr).lower()
    return any(w in s for w in ("403", "permission", "denied", "authentication", "could not read username", "terminal prompts disabled", "not found"))


def ident(who):
    """git identity for this command when the computer has none set (a fresh machine would refuse to commit)."""
    if git("config", "user.email").stdout.strip():
        return []
    w = re.sub(r"[^A-Za-z0-9_-]", "", who) or "helper"
    return ["-c", f"user.name={w}", "-c", f"user.email={w}@users.noreply.github.com"]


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
            git(*ident(who), "pull", "--rebase", "--autostash")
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
        c = git(*ident(who), "commit", "-m", f"claim ({who}): " + ", ".join(r["slug"] for r in pick), "--", *files)
        if c.returncode != 0:
            git("restore", "--staged", *files)
            for f in files:
                (PACK / f).unlink(missing_ok=True)
            sys.exit("git commit failed, nothing claimed: " + (c.stdout + c.stderr).strip()[-300:])
        pr = git("push") if remote else None
        if not remote or pr.returncode == 0:
            print("CLAIMED by", who + ":", ", ".join(r["slug"] for r in pick), "" if remote else "(local only: no git remote)")
            return
        if no_rights(pr):   # no write access yet (invitation not accepted): never block the work
            print("CLAIMED by", who + " (OFFLINE: no permission to push yet, claim kept on this computer; keep working,",
                  "finished tests become RESULTS/<slug>.zip files):", ", ".join(r["slug"] for r in pick))
            return
        git("reset", "--soft", "HEAD~1")          # lost the race: undo only this claim commit, keep all work files
        git("restore", "--staged", *files)
        for f in files:
            (PACK / f).unlink(missing_ok=True)
        time.sleep(2 + attempt)
    sys.exit("could not push a claim after 6 tries: check the git remote / sign-in, then run this again")


if __name__ == "__main__":
    main()
