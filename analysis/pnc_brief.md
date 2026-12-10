# Brief: build the JEE Main chapter test "Permutations and Combinations" (new questions) + a PDF for the owner to review
17 Nov 2026. You are an Opus 5.5 builder-writer. Be token-smart: no helper agents, read compactly (print stems of 200 characters, not whole files), aim for at most about 70 tool calls.

## The owner's words (Adarsh, verbatim, typed fast)
> "Prepare a permutation combination test, chapter test. I think 30, 40 questions is good enough, or 50. You can decide however number of questions you have to make. It must be JEE Main level question, and the same, understand the nature of
> problem, like the smartness of problem that is being created by JEE Main. You have to create accordingly, and you remember the rules. Let's see what kind of test you are making. Also give me a PDF file of it first of all, then we will deploy it.
> Don't waste unnecessarily tokens. Use tokens smartly."
Earlier decisions that apply (all in `PLAN.md`, last sections; read ONLY these: "What counts as ONE type", "Combo questions", "Fable 5.2 subject design", "New questions, not past questions"):
- UNIQUE TYPES: a type = the deciding idea. Same idea in other words/numbers/objects = ONE type. A normal rule and its exception = TWO types. One question per type, no type twice in the test. The test must cover every important type of the chapter that JEE Main has asked.
- NEW questions (students already did the past papers): never copy a past question, never only swap its numbers. At most 0-3 real past questions as labelled anchors (not needed here: make all new).
- JEE Main level, conceptually sound, never JEE-Advanced. Maths: tougher comes from MORE IDEAS ("two keys in a row": spot the technique, then a second), not heavy arithmetic. Maths chapter-test targets: level 1-2 about 10%, level 3 about 45%, level 4 about 45%; about 65% single idea, 35% two-key chains; about 25% numerical (integer answer, wrong = -1 like MCQ). Side-by-side layering does not fit Maths. A layered question touches at most 3 types and a type counts once per test.
- Marking +4 / -1 / 0 for MCQ and numerical alike. Timing rule: up to 30 questions = 2 h, 31-40 = 2.5 h, 41 or more = 3 h.
- Writing rules, JSON fields, level rule and what each wrong option must reveal: `analysis/writer_rules.md` (section 1). Every MCQ wrong option = exactly ONE named mistake in `option_ideas`; numerical questions get up to 4 `slip_answers`.
- Real examples of the style and of the types: Bhokal `pyq/questions.csv` (READ-ONLY): rows with exam "JEE Main", subject "Mathematics", chapter "Permutations and Combinations" (171 questions, 150 from 2019-26; columns question, A-D, answer, answer_text, solution, year, difficulty, difficulty_score, skill, also_tested, question_type).
  Study especially 2023-26: that is what "the smartness of JEE Main" means now.

## Steps
1. TYPE MAP of the chapter from those questions: group by the deciding idea; apply a SPLIT check (could a type be cut by deciding idea, as bond angles were?) and a MERGE check (if a student solves A, do they solve B? then merge). Stay inside the NTA 2027 syllabus ("fundamental principle of counting; permutation as arrangement, combination as selection; P(n,r), C(n,r), simple applications").
   For each type: id, name, deciding idea, the usual trap, how often asked (by year), level range. Save `tests/permutations-combinations/types.json` and `types.md`. Rank by importance (0.8^(2026 - year) per question, x1.25 if asked in 2025-26).
2. DECIDE N (30 to 50) from the map: one question per type; a layered/chain question may cover 2-3 types. Do not pad with filler. Allowed time by the owner's rule above. Say in the notes why N.
3. WRITE the questions: MCQ (A-D) and integer-answer ones as above, with `ideas`, worked solution, `option_ideas` / `slip_answers`, level (by the level rule), type ids touched. Clean numbers, a student can finish in about 3 minutes (level 4: 3.5).
4. VERIFY EVERY ANSWER by an independent computation in Python (brute-force enumeration with itertools or an exact formula by a different route), and verify each distractor value you claim (what the named mistake gives). Save the script and its output (`verify.py`, `verify.txt`). Fix anything that fails. Check no two questions share a deciding idea, and the level mix and the single/chain/numerical mix against the targets.
5. FILES in `tests/permutations-combinations/`:
   - `pnc_chapter_test.json`: header {title, section "JEE Main", class "11", subject "Mathematics", chapter, exam_target "jee_main", duration_minutes by the timing rule, marks {correct 4, wrong -1, blank 0}, author claude, date} + the questions (fields as in writer_rules.md; MCQ `answer` A-D, integer `answer_int`).
   - TWO PDFs: `pnc_chapter_test_paper.pdf` (what the student sees: title, time, marking +4/-1/0 for both kinds, "numerical answers are integers", numbered questions, MCQ options; no answers) and `pnc_chapter_test_key_and_solutions.pdf` (key table, then per question: type tags, level, worked solution, what each wrong option reveals).
   PDF look (owner's brand rule): plain, professional, black on white, serif body, no gradients, chips, pills or decorative boxes. Maths typeset: use KaTeX from `lib/katex/` (katex.min.css + fonts) in a local HTML file, then print to PDF with the Playwright headless shell
   `<Chromium: chrome() of lib/packenv.py> --headless --no-sandbox --disable-gpu --no-pdf-header-footer --print-to-pdf=<out.pdf> file://<html>` (installed Google Chrome does not start from agent shells; never touch ~/Library/Caches/ms-playwright). If KaTeX is missing, use plain Unicode with <sup>/<sub>.
   Check the PDF: page count, and open one page as an image if you can (render with the same headless shell `--screenshot`) to confirm maths and layout are right.
6. NOTES: append to `analysis/pnc_notes.md` after EVERY step (done, files, next). The account is at its weekly limit and the run can be cut at any moment: save the type map first, then a draft JSON, then verify, then PDFs. If a tool call returns a usage-limit error, write the notes and stop.

## Guardrails
READ-ONLY on Bhokal, the type maps and the app code. Do not deploy, upload, push or call paid APIs. Do not edit PLAN.md or HANDOFF.md. Do not touch other worktrees or the build worktree `any other folder` (another agent is working there).

## Final reply (at most 250 words)
N and why; number of types; level / single-chain / numerical mix; how each answer was verified; the file paths (both PDFs and the JSON); the 3 questions you are least sure about.
