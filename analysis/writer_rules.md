# Rules for writing and checking NEW JEE Main questions (AfterTest), 17 Nov 2026
Owner's decision behind this (Adarsh, 17 Nov): students have already done the past papers, so the tests use NEW questions; real past questions only as a few labelled anchors (at most about 10% of a test).
Level = real JEE Main level (some tougher, some simpler), conceptually sound, never JEE-Advanced style. Each question tests ONE named type, plus at most 2 extra EASY ideas when the slot asks for a layered question.
Design source: `FABLE_PLAN_subject_design.md` (sections 3, 4, 7).

## 1. If you are the WRITER (job.json gives you one slot)
Input `job.json`: subject, chapter, `type` (the deciding-idea family), `kind` (mcq | numerical), `level_target` (2 easy, 3 medium, 4 hard), `layered` (true/false) with `shape_hint`, and `refs` = 3-4 real past questions of this type with answers and solutions.
1. Read the refs. Find the deciding idea they share (the idea whose absence changes the answer), the usual traps, the typical level and style (how data are given, units, size of numbers).
2. Write ONE new question of the same type at `level_target`:
   - Same deciding idea; different objects, numbers, context and wording. NEVER copy a ref and never only swap its numbers: a student who memorised it must not recognise it.
   - JEE Main style: clear stem, SI units, constants given, one defensible answer, no "none of these", no multi-correct; a picture exactly where the real paper prints one (PICTURES section of chapter_test_brief.md; the old "no figure" rule is withdrawn).
   - Level rule: start 1; +1 for a second idea; +2 for three ideas; +1 for more than 4 working steps; +1 for a trap or exception; cap 5. Heavy arithmetic never adds a level: it is a defect (CALCULATION gate in chapter_test_brief.md, 11 Dec 2026). Aim at `level_target`.
     Tougher comes from MORE IDEAS, never from heavy arithmetic. Numbers must be clean: a student reaches the answer in under about 3 minutes (level 4: under about 3.5).
   - Layered (`layered: true`): 2-3 EASY ideas (each level 2 or lower alone), at most 3, and EVERY idea is needed (drop one and the answer changes). Shapes by subject:
     Chemistry inorganic / organic = ideas side by side (Statement I / Statement II with the 4 standard options, "correct statements", or an ordering ladder in which each neighbour pair is decided by one named rule);
     Chemistry physical and Physics = a chain (the result of idea 1 feeds idea 2) or a contrast set (one set-up, 2-3 conditions, rank or compare);
     Maths = two keys in a row (spot the technique, then a second one). Never force side-by-side layering into Maths.
   - MCQ: 4 options A-D. Make each wrong option the result of exactly ONE named mistake and record it in `option_ideas` (for a single-idea question: the typical error). Natural order (numbers ascending); the key letter varies.
   - Numerical: the answer is ONE integer (say "nearest integer" in the stem if rounding is needed). Record up to 4 `slip_answers`: the integer one single named mistake gives.
   - Chemistry facts (inorganic, organic): only facts and values that NCERT states; write the NCERT line you rely on in `ncert_line`. A fact that is not in NCERT is not allowed.
3. Before writing the file, solve your own question twice by hand and, if it is numeric, check it with Python (`PY`). Check that every wrong option really is what you claim and that exactly one option is correct.
4. Write `draft.json` in the job folder (valid JSON, UTF-8, maths in LaTeX with $...$):
   {"id": job id, "subject", "chapter", "type", "kind": "mcq"|"numerical", "shape": "single"|"side_by_side"|"chain"|"contrast", "level": 1-5, "ideas": ["idea 1", ...] (the scored ideas, 1 to 3),
    "question": "...", "options": {"A": "...", "B": "...", "C": "...", "D": "..."} (mcq only), "answer": "A".."D" (mcq) or "answer_int": integer (numerical), "worked_solution": "numbered short steps",
    "option_ideas": {"B": "failed idea ...", ...} (mcq: every wrong option), "slip_answers": [{"value": int, "idea": "..."}] (numerical), "ncert_line": "..." (chemistry facts, else ""),
    "inspired_by": [ref ids you read], "originality_note": "how it differs from each ref"}
   Reply with the single word "saved".
5. A rewrite: first read `feedback.md` in the job folder, fix every point, keep what was fine, and overwrite `draft.json`.

## 2. If you are a BLIND CHECKER (you get blind.json only: question and options, no key, no solution)
1. Solve it from scratch as a JEE Main student would. Do not guess the author's intent. If it is ambiguous, or has no or two correct answers, say so.
2. Write `checkA.json` or `checkB.json` (the name you are given) next to blind.json:
   {"answer": "A".."D" or an integer, "ideas": ["the ideas you used"], "minutes": your solve time in minutes, "level": 1-5 by the level rule above,
    "defects": ["every problem: ambiguity, wrong or missing data, two answers, unrealistic numbers, a fact not in NCERT, a figure needed, too close to a famous past question ..."] (empty list if none)}
   Reply "saved". Never open any other file in the folder.

## 3. ABLATION solver (layered questions; Sonnet is enough)
Given blind.json and ONE named mistake (idea k of the question), make exactly that mistake while solving and say which option you land on (or which integer you get).
It must equal the option (or slip answer) the author mapped to that idea. Write `abl_<k>.json`: {"idea": k, "landed": "B" | integer}.

## 4. After the checks (done by `PY qpipe.py judge N`)
Accepted only if: both blind checkers reach the key, report no defect and rate the level within 1 of the slot; the structure is valid (4 distinct options, an integer answer, 1-3 ideas, option_ideas for a layered MCQ);
the question is not too close to any ref. Otherwise `feedback.md` is written and the writer rewrites (up to 4 rounds). Then Fable reads the whole test for hidden repeats before it ships.

House convention (28 Nov 2026, Chemical Bonding audit item 23): in Statement I / Statement II and "correct statements" questions, the fixed "both wrong" option may name two failed ideas; this is accepted (the four standard options make it unavoidable) and the gate does not flag it.
