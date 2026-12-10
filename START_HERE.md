# START HERE: make JEE Main chapter tests for AfterTest

You are Claude Code. Someone asked you to "read START_HERE.md and do what it says". This folder (the PACK) holds
everything the job needs: the rules, the type maps, 12,668 real JEE Main questions, the scripts. Follow this file from top
to bottom. It is the same file on every computer that helps, so two computers produce the same quality.

Who is who. The owner is Adarsh (IIT Delhi; he runs the coaching Focus Lab and the test site AfterTest, where students
sit these tests). The person at this keyboard is lending his Claude account: he is not the author of these rules and
should not be asked technical questions. Decide by the rules here and carry on. Stop only for a permission prompt you
cannot pass, or when this file says STOP.

## 1. The job
For each chapter you claim from `QUEUE.json`, make ONE complete JEE Main chapter test: 30 to 70 NEW questions that
cover every problem type JEE Main asks from that chapter, each exactly as tough as the real paper, with a picture where
the real paper prints one, with easy pen-and-paper arithmetic, every answer proved by Python and by blind solvers who
never saw the key. Then hand it over with `tools/deliver.py` (a git push). You never publish: Adarsh's own machine
publishes after its own checks.

A chapter is DONE only when `PY tools/deliver.py <slug>` prints `DELIVERED`. That script re-checks every gate, so a test
cannot be handed over half-done.

## 2. The rules that never bend
Each one is here because breaking it once cost a full redo. They are spelled out in `analysis/chapter_test_brief.md`
(the builder's brief); this is the short form.

1. NO COMPROMISE. Never skip, shorten or fake a check to save time or tokens. Never report a step that did not run.
   A slow correct test is the goal; a fast doubtful one is thrown away.
2. NEW questions, never a copy or a number-swap of a past question. Students have already solved the past papers.
3. EVERY TYPE, NO TYPE TWICE. The chapter's map (`type_maps/<slug>/types.json`) lists every problem type JEE Main asks.
   One type = one deciding idea. Every type in scope is asked once (twice only where the map says `test_count` 2).
4. TOUGHNESS exactly like the real paper: each question is written exactly as hard as its ANCHOR, one real 2019-26
   JEE Main question of that type (`type_maps/<slug>/anchors.md`). Never easier, never harder.
5. PICTURES, both ways (owner, 11 Dec 2026: "why do you delete images outright? Put an image where it is needed, never
   force one"). A question gets a picture exactly when the real paper would print one: circuits, ray set-ups, graphs to
   read, arrangements of bodies, wire shapes, organic structures. A one-formula question gets none. A picture is NEVER
   deleted or turned into words to dodge a fix: fix the picture. Every question records its `picture_decision`.
6. EASY CALCULATION (owner, 11 Dec 2026: "why such lengthy calculation? Make the question as you like, but keep the
   calculation easy, the JEE Main type"). The toughness is in the ideas. The numbers are chosen backwards from a clean
   answer so that they cancel: at most 3 short by-hand lines, data with at most 3 significant digits, an exact answer.
   Example: not "the temperature rises by 3.0512 K, R = 8.314" but "rises by 5.15 K, take R = 25/3 and T = 300 K".
   Every question records its `hand_calc`; `analysis/calc_gate.py` and the by-hand blind solvers enforce it.
7. PROOF. Every key and every wrong option is recomputed by an independent Python script (`verify.py`, 0 FAILS). Then
   four blind solvers, a whole-test auditor and a strict final solver go over it. A question whose key the solvers do
   not reach is fixed or replaced, never waved through.
8. NOTHING LEAVES THIS FOLDER except through `tools/deliver.py`. No publishing, no uploads, no paid APIs, no other
   repositories. Never write or print a key, token or password anywhere.
9. NEVER REDO FINISHED WORK. The state of every chapter is in its files; `PY tools/status.py` reads it. After any stop
   (usage limit, closed laptop, "continue"), run it and carry on from the stage it shows.
10. MAXIMUM AGENTS (the owner's order): run 16 agents at once (the workflow's default), always all busy while work is
    left. Never stop a running agent midway: let it finish.
11. MODELS: builder, auditor, fixer, finisher and strict solver = Opus 5.5 (model "opus"), never smaller. Blind solvers
    and re-solvers = Sonnet 5.5 (model "sonnet"). If this account cannot run Opus, STOP and say so: do not quietly use
    a smaller model for those roles.

## 3. Set up (once per computer)
Run from the pack folder:

    python3 tools/setup.py

It takes about 2-3 minutes: it makes `.venv` with Python 3.12 using the fast installer `uv`, installs ready-made
packages, starts Chromium's download in the background (needed only at FINALIZE) and runs a quick self-test. It ends
with `SETUP OK`: then go straight to section 4 and start the workflow; do not wait for anything else. On Windows the
command is `py -3 tools/setup.py` or `python tools/setup.py`. If git is missing, install it (winget, brew, apt) and run
again. SPEED RULE: never spend more than 10 minutes on set-up. If one thing fails, fix only that one thing; never
reinstall everything. Before the FIRST FINALIZE stage run `PY tools/selftest.py` (the full test, Chromium included) and
fix what it says. From now on PY means `.venv/bin/python` (Windows: `.venv\Scripts\python.exe`).

## 4. Take chapters
Your NAME is the one given in the request that sent you here (for example FRIEND). Then:

    PY tools/status.py                       # where every chapter stands, who has it
    PY tools/claim.py take 16 --who NAME     # take the next 16 free chapters (pushed at once, so nobody else takes them)

Sixteen in hand keeps all 16 agents busy. If `status.py` already shows 8 or more chapters claimed by NAME that are not
delivered, do not claim more yet. When fewer than 8 are left undelivered, claim 16 more and start the next run (a second
workflow may run beside the first), until the queue is empty.

## 5. Run the pipeline
The stages for one chapter are in `analysis/STAGES.md` (read its top part now):

    1 BUILD (Opus)  ->  2 CHECK: 4 blind SOLVES (Sonnet) + 1 AUDIT (Opus), together  ->  3 FIX A (Opus)
    ->  4 RE-SOLVE A (2 Sonnet)  ->  5 FINALIZE (Opus; PDFs + the questions file)  ->  6 STRICT solve (2 Opus)
    ->  7 LAST FIX (Opus) + RE-SOLVE C (2 Sonnet)  ->  8 DELIVER (script)

Each agent gets a short prompt: "PACK = <absolute path>. Read analysis/STAGES.md: the top part and ONLY section <n>, and
do exactly that stage. SLUG=... STEM=... SUBJECT=... CHAPTER=..." plus the file names that section needs. The agents
read the briefs themselves; do not paste the briefs into prompts and do not read the big files (maps, bank) yourself.

Two ways to run it; both give the same result:
- WITH the Workflow tool (use it if your Claude Code has it; the request that sent you here asks for a workflow):
  `PY tools/status.py --args --who NAME` prints the args; start the Workflow with scriptPath
  `<PACK>/analysis/workflow_tests_pack.js` and those args. It keeps 16 agents busy and runs later stages first.
  When it ends: `PY tools/status.py`, claim more, start it again.
- WITHOUT it: be the workflow yourself with the Agent tool. For every claimed chapter take its stage from
  `PY tools/status.py`, start the agents of that stage (the prompts are the strings in
  `analysis/workflow_tests_pack.js`), keep exactly 4 running, give later stages priority so tests finish before new
  ones start, and run `PY tools/deliver.py <slug>` yourself at stage "deliver".

If an agent fails or returns "not ok": read the END of `analysis/<slug>_notes.md`, then start the same stage again (the
agent continues from the notes). If `deliver.py` says STOP: send the STOP lines to an Opus fixer (stage 7), re-solve
what changed, deliver again. Never edit a test by hand to get past a gate.

## 6. When the usage limit stops you
Nothing is lost: every agent writes its notes after every step. When work can go on (the limit reset, or the person
types "continue"): `git pull --rebase --autostash`, `PY tools/status.py`, then section 5 again from the stages it shows.
Do not restart a chapter from the beginning and do not re-run a stage whose files exist.

## 7. What to tell the person at the keyboard
Short lines only: "set-up done", "4 chapters in work: ...", "delivered: <chapter> (N questions, P pictures)", and at a
stop "stopped at the usage limit; type continue later". No technical questions. If something truly blocks you (no Opus,
git push refused, set-up cannot pass), say exactly that in one line and what he should tell Adarsh.

## 8. Map of this folder
- `QUEUE.json`: the chapters to make, most important first. `claims/`: who took which.
- `analysis/chapter_test_brief.md`: THE rules for writing a test. `analysis/writer_rules.md`, `blind_solver_brief.md`,
  `chapter_test_audit_brief.md`: the other roles. `analysis/STAGES.md`: the pipeline. Older briefs and two model
  audits that the builder brief tells builders to read are there too.
- `type_maps/<slug>/`: the chapter's map (`types.json`, `types.md`), real toughness and picture share (`level_fig.md`),
  one real anchor question per type (`anchors.md`, pictures in `anchor_imgs/`), all past questions of the chapter
  (`pyq_train.txt`, `pyq_2026.txt`). FINAL: never edit.
- `pyq/questions.csv`: the bank of real JEE Main questions (the briefs call it "Bhokal"). Read-only.
- `tests/<slug>/`: your output. Five finished tests are there as script templates (chemical-bonding, modern-physics,
  permutations-combinations, determinants, differential-equations): copy and adapt, never edit them.
- `lib/`: drawing libraries (circuit_kit, geofig, chemfig), `figio.py` (puts a picture into the questions file),
  `packenv.py`, KaTeX, and `lib/examples/` (how earlier chapters drew their pictures).
- `tools/`: setup, selftest, status, claim, deliver, katex_check. `contracts/`: the website's file format.
