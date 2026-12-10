# Brief: JEE Main chapter test "Modern Physics" (new questions) + 2 PDFs for the owner to review
27 Nov 2026. You are the Opus 5.5 builder-writer. Be token-smart (the owner said so twice): read compactly (stems cut to 200 characters), no helper agents (the main chat runs the blind checks), reuse the P&C scripts instead of rewriting them, aim for at most about 80 tool calls.

## The owner's words (Adarsh, 27 Nov 2026)
> "Make one for modern physics. ... you are wasting a lot of tokens unnecessarily. Go ahead."
Follow EXACTLY the same rules as the P&C test. Read `analysis/pnc_brief.md` (steps 1-6, guardrails, the PDF recipe with KaTeX + headless shell) and
`analysis/writer_rules.md` section 1 (JSON fields, level rule, each wrong option = ONE named mistake in `option_ideas`, numerical `slip_answers`). Everything there applies unless the lines below change it.
Rules that must hold (from PLAN.md, already read by the main chat): ~90% NEW questions, never a copy or number swap of a past question (0 real PYQs needed: make all new); UNIQUE TYPE = deciding idea, same idea in other words/numbers = ONE type,
normal rule vs exception = TWO types, no type twice in the test, every type JEE Main has asked is covered; a question may touch at most 3 types (combo) and counts each touched type once; round question count (40/50/60/70, nearest ten, ties down; add the most important
missing types or drop the least important), 41 or more questions = 3 h (3 h is the maximum); marking +4 / -1 / 0 for MCQ and integer questions alike; "tougher comes from more ideas, never heavy arithmetic".

## What is different from P&C
- SCOPE = "Modern Physics" = three Bhokal chapters (JEE Main, Physics): "Dual Nature of Radiation and Matter" (171 questions), "Atoms" (112), "Nuclei" (98); all years 2002-2026, 2019-26 is the evidence for what is a live type. Semiconductor Electronics is a separate chapter: NOT in this test.
  Bhokal = `pyq/questions.csv` (READ-ONLY; filter exam "JEE Main", subject "Physics"). Existing rough estimate: 21 + 11 + 8 = about 40 types; the real map may give more after the SPLIT check
  (e.g. photoelectric: threshold / stopping potential / intensity-vs-frequency effects / reading a V0-vs-nu or I-V graph given in words / two-data-point h and work function; Bohr: orbit scaling / spectral series and limits / recoil / excitation by collision vs photon; nuclei: decay law / half-life vs mean life / binding energy / Q-value / fission-fusion / nuclear size and density; X-rays and Moseley only if asked since 2019).
  Stay inside the NTA 2027 syllabus; a type asked at least once in 2019-26 is "asked".
- Subject = PHYSICS (read `FABLE_PLAN_subject_design.md` sections 3, 4, 7 only for the Physics shape rules if you need them): layered shapes are a CHAIN (result of idea 1 feeds idea 2) or a CONTRAST SET (one set-up, 2-3 conditions, rank or compare). No figures: describe set-ups and graphs in words with given numbers.
  Give every constant needed (h, c, e, hc = 1240 eV nm or 12400 eV A, Rydberg constant or 13.6 eV, 1 u = 931.5 MeV/c2, masses). SI or common JEE units. Numbers clean enough for about 3 minutes (level 4: 3.5).
- Targets for this Physics test: level 1-2 about 25%, level 3 about 55%, level 4 about 20% (set by the level rule, not by feel); about 60% single idea, about 40% chain/contrast (layered must stay under 40-45%, every idea needed); about 30% integer-answer (numerical) questions, answer is ONE integer, wrong = -1.
  Mix of MCQ key letters must vary (no letter more than ~35%).
- Header of the JSON: section "JEE Main", class "12", subject "Physics", chapter "Modern Physics", exam_target "jee_main", duration_minutes 180 (if N >= 41), marks {correct 4, wrong -1, blank 0}, author claude, date 2026-11-27.
- Verification (step 4): every answer AND every distractor / slip_answer value by an independent Python calculation (exact constants as given in the question; show the formula in `verify.py`, output in `verify.txt`). Also check by a second route (e.g. work in eV and in J, or unit-check) for the chain questions.

## Files (everything in `tests/modern-physics/`)
- Copy and adapt the P&C scripts from `tests/permutations-combinations/` (`build_json.py`, `to_questions_v1.py`, `make_pdf.py`; check how they read the JSON and what the questions.v1 json looks like in `pnc_chapter_test.questions.v1.json`): never rewrite them from scratch.
- `types.json` + `types.md` (the type map, FIRST), `modern_physics_chapter_test.json`, `verify.py` + `verify.txt`, `modern_physics_chapter_test_paper.pdf`, `modern_physics_chapter_test_key_and_solutions.pdf`, `modern_physics_chapter_test.questions.v1.json` (upload format, built by the adapted `to_questions_v1.py`).
- BLIND FILES for the main chat's checkers: `blind/blind_1.json` and `blind/blind_2.json` = the questions split into two near-equal halves, only {id, question, options (mcq only), kind}: no key, no solution, no ideas, no option_ideas.
- Notes: append to `analysis/modern_physics_notes.md` after EVERY step (done, files, next exact step). Order: type map -> draft JSON -> verify -> blind files -> STOP and reply (the main chat runs the blind solves, then sends you any rewrites, then you build the PDFs and questions.v1 json).

## Guardrails
READ-ONLY on Bhokal, the type maps and the app code. Do not deploy, upload, push or call paid APIs. Do not edit PLAN.md or HANDOFF.md. Do not touch other worktrees (anything outside the pack folder) except reading KaTeX in aftertest-deploy.
Never print or write any API key. If a tool call returns a usage-limit error, write the notes and stop.

## First reply (at most 200 words; after blind files are saved, BEFORE the PDFs)
N and why; number of types and combos; level / single-chain / numerical mix; how each answer was verified; paths of the types, JSON, and the two blind files; the 3 questions you are least sure about.
