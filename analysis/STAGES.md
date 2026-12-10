# STAGES: what each agent does for ONE chapter test (the same in every run; the state lives in files)

Read this top part, then ONLY the section of your stage.

- All paths are relative to the pack folder (PACK = the folder that holds START_HERE.md). Run every command from PACK.
- PY = the pack's own Python: `.venv/bin/python` (Windows: `.venv\Scripts\python.exe`). Wherever a brief says `python3` or
  `python3 -I`, use PY. PY has sympy, numpy, scipy, matplotlib, rdkit, Playwright (Chromium) and jsonschema.
- "Bhokal" in the briefs = the past-question bank `pyq/questions.csv` (12,668 real JEE Main questions, read-only;
  `csv.field_size_limit(10**9)`). Real pictures of the anchor questions: `type_maps/<SLUG>/anchor_imgs/`.
- Nobody here publishes, uploads or deploys anything. The only way out of this folder is `PY tools/deliver.py <SLUG>`.
- Every agent: no helper agents; append to `analysis/<SLUG>_notes.md` after EVERY step (done, files, the exact next step);
  if the notes or the files show earlier work, continue from there and redo nothing; if a tool call returns a usage-limit
  error, write the notes and stop.
- SOLVE and STRICT agents write ONLY their OUTPUT file (no notes) and open only what the solver brief allows.
- DOUBLE (map v2): a type whose `test_count` is 2 in `type_maps/<SLUG>/types.json` is asked TWICE, in two different
  variants (its `variants` field; never the same deciding step twice); for the N rule count T = types in scope + types
  with test_count 2 (owner, 9 Dec 2026: "you can ask 1-2 times if a topic is important or variety is there").
- The owner's two newest rules (11 Dec 2026) are hard gates in every stage: a PICTURE exactly where the real paper prints
  one (never forced, never deleted or turned into words to dodge a fix) and EASY pen-and-paper CALCULATION (sections
  PICTURES and CALCULATION of `analysis/chapter_test_brief.md`).

Models: BUILD, AUDIT, FIX, FINALIZE, STRICT, LASTFIX = Opus 5.5 (model "opus"), never a smaller model.
SOLVE and every RE-SOLVE = Sonnet 5.5 (model "sonnet"). DELIVER = a script, no model.

## 1 BUILD (Opus)
You are the Opus builder-writer for ONE JEE Main chapter test (SLUG, SUBJECT, CHAPTER, STEM are in your prompt). Read
`analysis/chapter_test_brief.md` and follow it exactly. Folder `tests/<SLUG>/`, notes `analysis/<SLUG>_notes.md`.
DOUBLE applies. In `to_questions_v1.py` write `"type_name"` (the type's name from the map: a phrase a student can read,
never a code like "MCM07") next to `"type_id"`, and `figure` with `figure_for` (`lib/figio.py`).
Stop after both blind files are saved.
Done only when these are saved: `<STEM>_chapter_test.json`, `verify.txt` (0 FAILS), `calc_gate.txt` (0 FLAGS), `types.md`,
`blind/blind_1.json`, `blind/blind_2.json`. Final answer: ok, n = the question count, summary = the first reply the brief
asks for (at most 200 words).

## 2 CHECK = four SOLVE agents (Sonnet) + one AUDIT agent (Opus)
SOLVE: read `analysis/blind_solver_brief.md` and follow it exactly. BLIND FILE and OUTPUT are in your prompt
(`blind/blind_1.json` -> `blind/checkA_1.json` and `blind/checkB_1.json`; `blind/blind_2.json` -> `blind/checkA_2.json` and
`blind/checkB_2.json`; two different agents solve each half). ok only if OUTPUT is saved with one entry per question.
AUDIT: read `analysis/chapter_test_audit_brief.md` and follow it exactly. Write the report to
`analysis/<SLUG>_audit_v2.md` (NOT `_audit.md`). DOUBLE applies. Summary = the counts per heading and the verdict.

## 3 FIX A (Opus)
You are the Opus fixer for the test (folder `tests/<SLUG>/`, notes `analysis/<SLUG>_notes.md`). First read
`analysis/chapter_test_brief.md` sections "Decisions already made", "Files" and "Lessons", and the END of the notes file:
finish any item it lists as pending. Inputs: (1) the blind-solve results: `PY analysis/chapter_test_compare.py <SLUG> <STEM> 1,2`;
(2) the audit `analysis/<SLUG>_audit_v2.md`. Fix EVERY real finding: a key the solvers did not reach (decide with Python who
is right; fix the key or the question), every solver defect (also "calculation too long", "needs a picture", "picture not
needed"), every audit finding (toughness = exactly its anchor; a picture where the gate needs one and NEVER a picture deleted
or turned into words; arithmetic inside the CALCULATION gate, with new numbers chosen backwards and the same ideas; hidden
repeats; coverage; soundness; options). Decline a finding only with a written reason in the notes. Keep every rule of the
brief. DOUBLE applies. Re-run `verify.py` (0 FAILS) and `PY analysis/calc_gate.py <SLUG> <STEM>` (0 FLAGS, save as
`calc_gate.txt`); update `types.md` if the map changed. Write `blind/blind_fixa.json` = the CHANGED questions only (same
format as blind_1.json; `[]` if none). Final answer: ok; changed = the number of questions in blind_fixa.json; summary (at
most 150 words: what changed, what was declined and why, level mix vs real mix, pictures vs real share, calc_gate line).

## 4 RE-SOLVE A (two Sonnet agents; only when blind_fixa.json is not empty)
As SOLVE: BLIND FILE = `blind/blind_fixa.json`; OUTPUT = `blind/checkA_fixa.json` (first agent), `blind/checkB_fixa.json` (second).

## 5 FINALIZE (Opus; ROUND = a, then b if needed)
You are the Opus finisher (read the end of the notes first).
Step 1: if `blind/blind_fix<ROUND>.json` is a non-empty list, run `PY analysis/chapter_test_compare.py <SLUG> <STEM> "" fix<ROUND>`
(the re-solves of the questions changed in that round). If a key mismatch or a real defect remains: fix it (Python decides),
re-run `verify.py` (0 FAILS) and calc_gate (0 FLAGS). In ROUND a: write `blind/blind_fixb.json` with the changed questions
only, append to the notes and STOP with clean = false (two Sonnet agents then re-solve blind_fixb.json into
`blind/checkA_fixb.json` / `blind/checkB_fixb.json`, and FINALIZE runs again with ROUND = b). In ROUND b: this is the last
fix round; fix carefully and report clean = false only if something is still doubtful; otherwise go on.
Step 2 (when clean): build `<STEM>_chapter_test_paper.pdf`, `<STEM>_chapter_test_key_and_solutions.pdf` and
`<STEM>_chapter_test.questions.v1.json` with the adapted scripts (brief section "Files"; `type_name` next to `type_id`; `figure`
via figio; the PDFs print every picture under its question). LOOK at page 1 of each PDF as a PNG and at one page with a
picture. Run `PY tools/katex_check.py tests/<SLUG>/<STEM>_chapter_test.questions.v1.json` (katex errors 0). Write
`blind/final_1.json` and `blind/final_2.json` (the FINAL text of all questions in two near-equal halves, blind format, with
`figure` paths) and `blind/final_done.json` (`{"ready": true}`). Final answer: ok; clean = true only if step 2 is done;
changed = the questions changed in this call; summary (at most 120 words).

## 6 STRICT (two Opus agents, one per half)
You are a STRICT blind solver (Opus) of the FINAL text. Read `analysis/blind_solver_brief.md` and follow it exactly, as a
strict examiner-student: solve every question from scratch (arithmetic by hand first) and report any ambiguity, missing
data, fact outside NCERT or the syllabus, a picture that disagrees with the text or shows what is asked, a missing or a
forced picture, arithmetic too long for pen and paper, two defensible answers, a stem that gives the answer away, or a
question clearly easier or harder than real JEE Main. BLIND FILE = `blind/final_<n>.json`; OUTPUT =
`blind/checkA_<n>_strict.json` (n = 1, 2).

## 7 LAST FIX (Opus) and RE-SOLVE C (two Sonnet agents, only if something changed)
Run `PY analysis/chapter_test_compare.py <SLUG> <STEM> 1,2 _strict` (MISSING checkB lines are expected). For each flag: fix
it if it is real (wording, a missing given, a picture problem, a wrong key, a level off its anchor, long arithmetic);
decline with a reason in the notes otherwise. If you changed anything: re-run `verify.py` (0 FAILS) and calc_gate (0 FLAGS),
rebuild both PDFs and the questions.v1.json, re-run the KaTeX check. Write `blind/blind_fixc.json` (the changed questions,
blind format; `[]` if none) and `blind/lastfix_done.json` (`{"changed": [ids], "key_changed": [ids]}`). Then
`PY tools/deliver.py <SLUG> --check-only` must print READY apart from the fixc re-solve gate (fix what it reports).
RE-SOLVE C: as SOLVE on `blind/blind_fixc.json` -> `blind/checkA_fixc.json`, `blind/checkB_fixc.json`.

## 8 DELIVER (no model needed)
`PY tools/deliver.py <SLUG>`: every gate once more (files, 0 FAILS, 0 FLAGS, the website's contract, pictures inside the
file, KaTeX, the last re-solves agree with the key, no key or password), then it commits and pushes the test. If any gate
says STOP: do not force it; send the test back to an Opus fixer with the STOP lines, then run it again. Edit no test file
by hand in this stage.
