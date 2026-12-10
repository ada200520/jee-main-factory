# AfterTest: JEE Main section, test plan v1 (17 Nov 2026)

Status: PLAN, told to Adarsh on 17 Nov 2026 (mini chat). Build starts on his "start". Progress: `HANDOFF.md` (same folder).
Numbers below come from `analysis/jee_scope.py` (rebuild: `PY analysis/jee_scope.py`; output `analysis/numbers.txt`,
`analysis/chapters_live.csv`). Estimates are marked "est.".

## The ask (Adarsh, 17 Nov 2026)
- AfterTest gets two shelves: **Class 11** (as now) and **JEE Main** (new). BITSAT = a separate test later.
- JEE Main: a chapter test that covers EVERY problem type that ever came in JEE Main, and full tests that carry the types
  that keep coming back. Goal: students do the smartest work possible (see what JEE asks, fix it, prove it).
- Questions: from Bhokal (his JEE Main bank) and the internet; a past question may be used as it is, changed, or replaced
  by an own question ("up to you"). Nothing is bought.
- Wanted first: the plan. Then deploy.

## Facts found
- Official exam (NTA JEE Main 2027 information bulletin, published 24 Oct 2026, jeemain.nta.nic.in): Paper 1 = 75 questions,
  3 hours, per subject 20 MCQ + 5 numerical (integer) = 100 marks, 300 total. +4 / -1 / 0 in BOTH sections: a wrong
  numerical answer also loses 1. Session 1 = 20, 21, 22, 23, 24 and 28 Jan 2027 (64 days from 17 Nov); Session 2 = April 2027.
  Syllabus = 54 units (Maths 14, Physics 20, Chemistry 20). NTA lists question papers per shift on its site (April 2026 shifts seen).
- Bhokal (`pyq/questions.csv`): 12,668 JEE Main questions, all with a verified answer;
  11,056 from 2019-26 (2019: 835, 2020: 898, 2021: 2,150, 2022: 1,706, 2023: 1,272, 2024: 1,601, 2025: 1,345, 2026: 1,249).
  NEET: none. 2025-26: 21% numerical; difficulty about 27% easy / 44% medium / 29% hard (Bhokal's labels).
- Bhokal looks about three quarters complete for 2019-26 (est.: the real papers had roughly 15,000 questions = shifts x 75 or 90;
  some of the gap is verbatim repeats that Bhokal folds). Must be reconciled before "no type left" is promised for a chapter.
- 95 chapters in Bhokal: 81 live, 4 to check against the syllabus (<5 questions in 2024-26: States of Matter, Fundamentals of
  Algebra and Logarithms, Heights and Distances, Nuclear Chemistry), **10 retired** (nothing asked in 2025-26, and no such unit in
  the 2027 syllabus): Hydrogen, s-Block, Solid State, Surface Chemistry, Polymers, Environmental Chemistry, Chemistry in Everyday
  Life, General Principles of Isolation of Elements, Mathematical Reasoning, Communication Systems. No tests for these.
- The paper is flat (2024-26 weights): top 10 chapters = 22% of questions, top 20 = 38%, top 30 = 53%, top 40 = 66%, top 50 = 77%,
  top 60 = 86%, top 70 = 94%. No chapter can be skipped; waves go by weight.
- Types are few and they come back (3 pilot chapters, `focus-lab-omr/data/output/type_maps/jee_main/`): 30 / 34 / 33 types; the top 20
  types = 84% / 77% / 81% of 2019-26 questions; 94 of 97 types came in 2 or more different years (4+ years: 67 of 97); only one type
  per chapter was a one-year type. So "no type left" costs only a few percent more questions than "only the repeating types".
- About 1 in 9 recent questions (11.6% of 2021-26, 9.9% overall) appeared word-for-word in another JEE Main / AIEEE paper.
- Estimated types for all live chapters: about 1,800 (average 21 per chapter; counted from skill-tag numbers, pilots matched).

## Design
### 1 Type map for every live chapter (the backbone, same method as the 3 pilots)
- Every JEE Main + AIEEE question of the chapter sits in exactly one type; a type = one method a student can get right or wrong on
  its own (name, method, trap, level, years asked). Code (not a model) counts and checks: unplaced questions = 0 or the chapter is not done.
- Each type gets a tier: A = asked in 4+ of the last 8 years, B = 2-3 years, C = once. A and B are the "repeating" types (about 97%).
- Out-of-syllabus types (like CB-30 in the pilot) are marked and left out. Types that NTA puts in another unit are kept in the map
  and tested in the unit where they belong.
- Gap-fill FIRST: list the official shifts 2019-26, count what Bhokal holds per shift (`provenance.json` has sitting ids for about half),
  fetch the missing papers from NTA (public PDFs; ask Adarsh before any download, with the file list and sizes), run them through
  `focus-lab-omr/scripts/entrance_pyq/pyq_merge.py --policy enrich` (the 17 Oct route), then map.
- Workflow = `type_maps/jee_main/_work/workflow_jee_type_maps.js` (3 proposers, synthesis, classify every question, adversarial review,
  fixes; `_work/build_maps.py` counts). Resume from disk like `new_questions/_work/resume.py`.

### 2 Chapter test (Test A) = one question per type
- One question per type, so every type is covered. Most chapters have 15-30 types = one test of about 21 questions (2 h by the
  12 Nov timing rule). A chapter with more than 30 types is cut into Part 1 (the 20 most-asked types, about 80% of what JEE asks) and
  Part 2 (the rest, "complete the chapter").
- Every question carries its type id; the test shows nothing about the type until the report.

### 3 After the test: the smart-work part (what makes it different)
- Report card ranks the missed types by how often JEE asks them ("asked 14 times, last in Apr 2026"), so the student fixes the
  high-frequency types first. Each type has its method and trap.
- Practice = the real past questions of the missed types, untouched, with exam + year (the proof that it really came).
- Test B = a different fresh question per missed type (12 Nov and 14 Nov rules: per skill, none twice, none dropped).
- "Type Atlas" per chapter (free to read): every type with how often it came, method, trap, example past questions. Cheap by-product
  of the map; it is the plain answer to "what usually comes".

### 4 Full mocks
- Exactly NTA's format: 75 questions, 180 min, 25 per subject = 20 MCQ + 5 numerical, +4 / -1 / 0 (numerical also -1).
- Chapter mix per subject from the 2024-26 real-paper shares (largest remainder), types picked by tier and frequency, level mix like
  2025-26. Weights come from the data, not from blogs (no official weightage exists).
- DECIDED 17 Nov 2026 (Adarsh: "30 tests are too much, 6 or 7"): **7 full mocks**. Weekly release (Tuesdays 1, 8, 15, 22, 29 Dec, 5 and 12 Jan; a rhythm only, a released mock never closes).
  Each mock: 25 questions per subject, chapters by the 2024-26 weights, the most-asked types first (mock 1 = the 75 most-asked types, mock 7 = the next-most), no type twice in the
  series, level mix like 2025-26. The 7 hold the 525 most-asked types = about 49% of a new paper's questions (curve in the last section). Every other type is covered by the
  chapter tests, not by mocks. More mocks can be added later by code: 12 = 69%, 21 = 86%. A coverage ledger (type x mock) is a gate.
- First mocks = real past questions arranged by the real paper plan (fast, official keys); swapped for changed or own questions over time.

## Where the questions come from (my call, Adarsh said "up to you")
| Piece | Uses |
|---|---|
| Chapter test | the type's best past question with numbers/objects changed so the answer changes (2 blind solves confirm the new key); an own question only where a type has no clean past question; PYQ label "based on JEE Main <year>" |
| Practice | real past questions of the missed types, untouched, exam + year shown |
| Test B | a different fresh question per missed type |
| Full mock | real past questions first, changed or own questions later |
- Why: a past question has an official key (no reviewer needed) and is the best proof that a type is real; a changed or own question
  beats memory (a student who already memorised a famous PYQ would look better in Test A and worse in Test B) and is our own content.
- Bank floor = 6 questions per type (1 chapter test + 3 practice + 1 Test B + 1 spare; no repeat inside one cycle). Types with 6 or
  more past questions need nothing new. New questions to write for all live chapters (est.): about 700 at floor 4, **about 2,150 at
  floor 6**, about 4,300 at floor 8, about 7,000 at floor 10. The pilots: 202 asked, 192 accepted (10 slots empty).
- Coaching-module questions (Aakash, Allen, Black Book; about 13,000 in Bhokal) never go into the app (28 Oct decision).
- Every written question: writer, 2 answer-blind solves that must agree with the key, exact level, one correct option, not a pure
  number swap of the same text for Test B (the AfterTest AI rule); the free pilot has "Report a problem" under every question; a
  subject teacher checks before anything is charged.

## What the app needs (check in code at build time; main = `the app's code`)
1. **Numerical (integer) answers, end to end. Not there today**: `contracts/questions.v1.schema.json` allows only `type: mcq` with 4 options
   and answer A-E; Practice and Test B builders skip anything that is not a 4-option letter question. JEE = 21% numerical (5 per subject).
   Build: schema v1.1 (`type: integer`, integer answer), Studio upload, student screen with a number keypad, scoring +4/-1/0, review +
   report card ("Your answer 12, right answer 15"), practice and Test B builders. Until it is built, chapter tests turn numerical
   questions into 4 options (as the Class 10 plan does); mocks wait for the real thing.
2. **JEE Main shelf** next to Class 11: `class_label` is free text in the app, but the questions file's `class` must be 1-2 digits and
   `exam_target` is a free token (use `jee_main`). Decide the mapping (class "12" + exam_target, or loosen the pattern) and add the
   label to the sign-in class picker and the Studio.
3. **Bank loader**: per-type banks (Bhokal past questions + written ones) into the app's question bank with type = skill, so practice and
   Test B pick from it (bank first, no AI at runtime).
4. **Skill-mapper**: the automatic skill map (Sonnet + Opus passes, about Rs 16-44 per test) must leave JEE tests alone, because the
   type map already gives the skills (same guard idea as test 5000007).
5. **Report card + Type Atlas**: frequency line per missed type, method, trap.
6. Marks +4/-1/0 and 180 min for mocks (the file already has `marks` and `duration_minutes`).
- Publishing route = Test Studio upload of the `aftertest.questions.v1` .json (Class 9/10/11 jobs used it); validate first with
  `cd <the app's code, not in this pack> && PATH=/opt/homebrew/opt/node@24/bin:$PATH node .work/class9/check_questions.ts <json>`.
  Tests never die and Test B timing follow `feedback-aftertest-test-lifecycle-never-dies` (never say "closes <date>").

## Waves (targets are my estimates; they move with how many accounts' limits I can use) - list: `analysis/chapters_live.csv`
| Wave | Chapters | Share of marks | Est. types | Target |
|---|---|---|---|---|
| 0 | 3 pilots: Integrals, Rotational Motion, Chemical Bonding | 7% | 96 | this week (needs build items 1-2) |
| 1 | 17 chapters (ranks 1-20 without the pilots) | 31% | 431 | about 15 Dec; mocks 1-3 released |
| 2 | 20 chapters (ranks 21-40) | 27% | 456 | before Session 1 (20 Jan); mocks 4-7 released |
| 3 | the other 45 live chapters | 34% | 814 | before Session 2 (April); chapter tests moved to changed/own questions; more mocks only if students use the 7 |
- Per wave: gap-fill from NTA -> type maps -> bank (written questions for thin types) -> chapter tests -> checks -> publish -> sit one as a student.

## Gates before a test goes live
- Coverage by code: every past question placed, every type has a question in the chapter test (Part 1 + Part 2), no type twice.
- Written questions: 2 blind solves agree with the key, level exact, one correct option. Past questions: official key.
- Questions file passes the schema check and the maths-render check; figures present (base64 PNG) where the question needs one.
- After publish: sit the test as a student (browser pane), check the report, practice and Test B draw per type.

## Risks and open points
- Weekly limit: the build is heavy (type maps about 10 agents per chapter, written questions about 0.8 agent calls each). Run it across the
  accounts with the relay; save state to disk after every wave.
- Bhokal is incomplete (about 3/4); AI-written questions can be wrong (checks above reduce it, do not remove it); no teacher has reviewed
  Bhokal's answers; PYQs shown with exam + year (they are NTA's questions), own questions elsewhere.
- Numerical-answer support is the critical path for mocks (and for 21% of every chapter test).
- Chapters that appear under Class 11 and 12 with the same name (Probability, Relations and Functions, Three Dimensional Geometry) are
  merged here by subject + name.

## Decisions taken by default (so he is not asked again)
- Test size: one question per type; more than 30 types = Part 1 + Part 2. Pilot chapters = the 3 existing maps. Price = free now.
  Key checker = blind solves + Report button now, subject teacher before charging. Browser portal for students is allowed (28 Oct).
- Models: type maps Opus 5.5 xhigh with a Fable adversarial review; written questions Opus writers + 2 blind Opus solvers; Sonnet for
  validation runs, uploads, screenshots, file assembly; Haiku for trivial lookups.

Related: `<owner's machine>/Desktop/focus-lab-omr/HANDOFF/2026-10-28_aftertest-online-launch-plan.md` (earlier plan, pilot maps and 192 drafts),
`<owner's machine>/Desktop/focus-lab-omr/data/output/type_maps/jee_main/README.md`, `<owner's machine>/Desktop/focus-lab-omr/docs/TEST_B_SKILL_RULE.md`.

## Follow-up, 17 Nov 2026 afternoon: types are not concepts; how many full mocks
Adarsh: "not every concept or chapter, every TYPE; one concept like linear momentum conservation has various unrelated or little related types: do you agree?"
Answer: yes. The whole plan already counts types; a slot in a mock is a type id, never a chapter or a concept.
- Example from the pilot map (Rotational Motion), the momentum / impulse / collision cluster = 8 types, 66 past questions 2019-26: RM-05 momentum and kinetic
  energy relations (8), RM-06 impulse and average force (10), RM-07 explosions and recoil (9), RM-08 head-on elastic collisions (9), RM-09 inelastic collisions:
  KE loss and restitution (7), RM-10 collisions in two dimensions (9), RM-11 collision followed by a swing or flight (10), RM-12 block hits a spring or movable wedge (4).
- The word "momentum" also drives other chapters' types (de Broglie wavelength, photon and radiation pressure, EM-wave momentum, F = dp/dt, liquid-jet thrust):
  40 Physics questions of 2019-26 mention linear momentum and sit under 24 chapter+skill tags in 12 chapters.
- The other danger is splitting too fine (too many types = too many tests): Bhokal's 1,903 skill tags are about 10% more numerous than the pilot types, and 345 tags
  have one question only; the type map merges look-alikes, the rule stays "one method a student can get right or wrong on its own".

Numbers (`analysis/mock_count.py`, output `analysis/mock_count.txt`; skill tags as the type proxy, live chapters, 2019-26; est.):
- 1,903 types: 307 (16%) came 10 or more times and hold 43% of all questions; 561 (29%) came 5-9 times (35%); 690 (36%) came 2-4 times (19%); 345 (18%) came once (3%).
- A new paper is mostly old types: of the 2025-26 questions, 95% sit in a type that already had a question in 2019-24 (88% in a type that had two or more);
  with the exact pilot types 166 of 167 (99%). Only 1-5% of a paper is a type nobody saw before: that is the ceiling of any past-paper test series.
- One full mock = 75 slots, mocks = slots / 75. Every type once = 26; every type that came 2+ times once = 21; **A+ x3, A x2, B x1 = 37**; A+ x4 = 41;
  every type twice = 51; as often as it came, capped at 4 = 78.
- Recommendation: **37 full mocks in 2 stages (21, then +16)**. Practice depth does not come from mocks: a missed type already gets 5 touches in the loop
  (chapter test 1, practice 3, Test B 1); mocks add timed, mixed repeats.
- Exam-exact chapter weights in every mock cannot give every type of a small chapter a slot in under about 33 mocks (Magnetism and Matter would need 47).
  Rule: a mock keeps the chapter weights within +-1-2 questions per subject (real shifts vary the same way); small-chapter types a mock cannot hold stay in chapter tests.
- Written questions: bank floors become A+ 8, A 7, B 6, C 5 (loop 5 + times in mocks). New questions to write: about 2,200 (est., range 1,500-3,500). The 3 pilot maps scale to about 2,150 at floor 6; Bhokal's finer skill tags give 3,456 and overstate it (on the pilots the tags gave 107 against the map's 46). The mocks add little: the 10+-times types already hold 10 or more real questions. It firms up chapter by chapter as each map is built.

## Decision 17 Nov 2026 (later): 7 full mocks, not 30-37
Adarsh: "30 tests are too much; we have to come down to 6 or 7." Agreed: my 37 was about repeated exposure, which practice sheets give better than mocks.
Held-out curve (`analysis/mock_curve.py`, `analysis/mock_curve.txt`): types and chapter weights chosen from the 2019-23 papers, scored on the 4,192 questions of 2024-26;
skill tags = type proxy; a type appears once in the series.

| full mocks | types in them | share of a NEW paper's questions whose type is in them |
|---|---|---|
| 6 | 450 | 43% |
| 7 | 525 | 49% |
| 12 | 900 | 69% |
| 21 | 1,575 | 86% |
| 37 | 2,775 | 92% (ceiling = any type seen in 2019-23; the other 8% are new types) |

- Each of the first 12 mocks adds about 6 points; mocks 22-37 add 6 points in all. Exam-shaped chapters cost nothing (49% against 49% for the best possible pick).
- 7 mocks = 525 slots = only the 525 most-asked types fit, once each (the weakest included type came 4 times in 2019-23). All other types are covered by the CHAPTER TESTS
  (every type, one question each: unchanged) and by practice. Never sell the 7 as "every type": chapter tests = every type; mocks = the most-asked types under exam conditions.
- Why 7: today to 20 Jan = 9 weeks; one per week on 1, 8, 15, 22, 29 Dec, 5, 12 Jan = 7, the last 8 days before Session 1. Personal practice (practice sheets, Test B) is generated per
  student, so the fixed set can stay small. Extending is cheap (assembled by code): decide after seeing how many students finish the 7.
- **Track M (mocks)** does not wait for the chapter waves: it uses the real past questions of the 525 most-asked skill tags (well populated, official keys, no new writing). Order:
  (1) numerical answers live in the app (critical path; needed by about 28 Nov for the 1 Dec release); (2) assembly script: per subject 25 slots, chapters by 2024-26 weights (largest
  remainder), top types first, no type twice, level mix about 27/44/29 like 2025-26, 20 MCQ + 5 numerical per subject, 75 q / 180 min / +4 -1 0; (3) the 525 types come from the PROPER type maps (with the split and merge checks below), never from raw skill tags, so mock 1 waits for the maps of the heaviest ~40 chapters (dates move a few days); (4) validate, publish, sit mock 1 as a student.

## What counts as ONE type (Adarsh, 17 Nov 2026, after the 7-mock decision)
His concern: unique types only; no type repeated in a test or across the 7 mocks. A normal bond-angle comparison and an exceptional one are different types; the same comparison
worded differently is ONE type. Opus 5.5 / Fable frame and map it. He doubts the type count ("if it is, let it be, I can be wrong").
**Rule (every map must apply it):** two questions are the SAME type when the deciding idea is the same: a student who can solve one can solve the other (other molecules, numbers,
wording, direction of the question, statement form or MCQ form do not make a new type). They are DIFFERENT types when the deciding idea differs: a student who knows one can still get the
other wrong (a normal rule vs an exception to it; another rule on the same topic; another first step). Unsure = different (14 Nov skill rule), but a split must name its deciding idea in one sentence.
Worked example, the real bond-angle PYQs of Bhokal (8 questions = 5 types):
- A lone pairs decide: JEE Main 2016 (greatest H-X-H in CH4, NH3, H2O, PH3) and 2020 (largest H-M-H, M = N, O, S, C) = ONE type.
- B central atom down a group, terminal atoms fixed (its electronegativity falls, the angle falls): AIEEE 2006 (NH3 107 to SbH3 91, why) and JEE Main 2012 (smallest angle in NCl3, AsCl3, SbCl3, PCl3) = ONE type.
- C terminal atom changes, centre fixed (the exception to A and B): JEE Main 2026 6 Apr S2 (F2O < H2O < Cl2O) = its own type.
- D molecules of different shapes, write the shape first: JEE Main 2024 (BF3, PF3, ClF3) and 2004 (H2S, NH3, BF3, SiH4) = ONE type.
- E explain one angle by the repulsion order (lp-lp > lp-bp > bp-bp): JEE Main 2021 assertion-reason (water 104.5) = its own type.
The pilot map put all 11 bond-angle questions into ONE type (CB-13 "Comparing bond angles"): too coarse by this rule, it splits into at least A-E. So the type count (about 1,800, from the pilot
definition and AI tags) can go up or down when maps are re-made with this rule; the 7 mocks are not affected (525 slots), chapter tests change size.
Other families, same thinking (pilot maps): momentum = 8 types (RM-05..12); rolling = RM-31 pure-rolling point speeds, RM-32 incline, RM-33 applied force or string, RM-34 slipping to rolling;
definite-integral symmetry = IN-22 even/odd, IN-23 f(x)/(1+a^x), IN-24 (a+b-x), IN-25 remove x from x f(x), IN-26 periodic: a student who knows one trick still has to spot the others.
**Enforcement**
- Every question in a test carries its type_id. The assembler refuses a test with a type twice and a mock series with a type twice (hard gate, by code). Chapter test = exactly one question per type.
- The map workflow (`focus-lab-omr/data/output/type_maps/jee_main/_work/workflow_jee_type_maps.js`) gets two new steps after the synthesis: SPLIT check (Fable: for every type with 6+ questions list the
  deciding ideas inside; two or more = split, as with CB-13) and MERGE check (Fable: for every pair of types in a chapter ask "can a student who solves one solve the other?"; yes = merge).
  Every placed question stores a one-line "deciding idea".
- Each finished test is read by Fable: no two questions may share a deciding idea.
- Re-run the Chemical Bonding map first (CB-13), then show Adarsh one chapter map as a one-page document to check the cuts.
- Practice sheets after a miss still give 2-3 questions of the SAME type on purpose (practice of a missed type); tests never repeat a type. Ask him if he wants that changed.

## Combo questions (Adarsh, 17 Nov 2026)
He asked: "why can't one JEE Main question carry several types? It covers the toughness too; a question that only tests 'lone pair lowers the angle' is too shallow." Answer: it can, and real JEE Main already does.
Data (Bhokal, JEE Main 2024-26, 4,195 questions): 1,309 (31%) carry a second idea (Physics 25%, Chemistry 31%, Maths 38%); they are harder: combos 18% easy / 46% medium / 36% hard, single-idea 39% / 39% / 22%.
The old tag holds only ONE extra idea, so the true share is higher. Difficulty score 4-5 = 26% of the 2024-26 questions.
Real examples (JEE Main PYQs in Bhokal; ids in the CSV):
- Physics, momentum: one idea = 2023 particle sticks to a 2m particle (jee-hostserver001-1lgyff41o, momentum only); two ideas = 2024 1 Feb S1 bullet in a pendulum bob (pyq-jm-2024-02-01-s1-phy-16, momentum in the
  collision + energy in the swing); three ideas, rated hard = 2021 17 Mar S2 block C hits A, A joined by a spring to B (pyq-jm-2021-03-17-s2-q05: equal-mass elastic collision + common velocity at maximum compression + energy with the spring).
- Maths, integrals: one idea = 2021 integral of log(x + sqrt(x^2+1)) on [-1, 1] (jee-hostserver001-1krzmibsx, odd function); three ideas = 2025 integral of (x+3) sin x / (1 + 3 cos^2 x) on [0, pi]
  (jee-hostserver001-m9e5j6ty, King's property + substitution cos x = t + arctan form); four ideas over three chapters, hard = 2026 23 Jan S1 f(x)^2 = 25 + integral of (f^2 + f'^2), mean of f(ln 1)..f(ln 625)
  (pyq-jm-2026-01-23-s1-q23: differentiate the integral equation + (f - f')^2 = 0 + solve f' = f + mean of an arithmetic series).
- Chemistry, bond angle: one idea = 2016 greatest H-X-H angle in CH4, NH3, H2O, PH3 (lone pairs); three ideas = 2026 23 Jan S1 most lone pairs among HNO3, H2SO4, NF3, O3 then the angle at its centre
  (pyq-jm-2026-01-23-s1-q56: count lone pairs from 4 Lewis structures + NF3 angle below NH3 = terminal-atom exception (type C) + lone-pair repulsion).
Why single-type questions were kept so far (the one real reason): diagnosis. A wrong combo does not say which idea failed; a right combo proves all of them.
Design:
- Every banked question stores its main type + `needs` (every type it touches; written by the map workflow, replaces the one-field `also_tested`). The uniqueness gates count ALL touched types: a type is touched at most once per test and once
  across the 7 mocks.
- Chapter test: the strongest form of each type; a recurring real combo that covers 2-3 of the chapter's types REPLACES the single questions on those types (coverage complete, shorter and tougher: a 21-type chapter needs about 17 questions, est.).
- Report: combo right = all its types proved; combo wrong = its types "not proved" (not "missed"): practice gives those types 1-2 single-type questions, Test B asks one clean single-type question per not-proved type and settles which one failed.
  Test B stays single-type (the 14 Nov "two skills in one problem only when forced" rule is relaxed only for Test A and the mocks).
- 7 full tests: at least the real mix (about 30% combos); default a notch tougher, about 35% hard (real 2025-26: 26% score 4-5). Combos let 525 questions touch about 690 types (est.), so the 7 reach about 55-58% instead of 49%.
- Do not make everything a combo (real papers are about 69% single-idea; a test of only chains hides weak basics). Cross-chapter chains (the 2026 integral + differential equation + series question) belong in full tests and count their types in every chapter they touch.
- Checks: more steps = a likelier wrong key. PYQ combos keep the official key; written combos need 2 blind solves that both reproduce each stage's intermediate result.
- Build: questions.v1 has one `skill_id` / `type_id` per question; add `also_skill_ids` (list) and make the report and the Test B planner read it. Until built, a combo carries its main type only and the assembler (which knows `needs`) still enforces "no type twice".

## Fable 5.2 subject design (17 Nov 2026; full text `FABLE_PLAN_subject_design.md`, notes `analysis/fable_notes.md`)
Adopted as the working plan after the main chat re-checked it (difficulty shares by subject, the 3 original questions' answers, the Nernst slip answers, the King's-property integral 1.79321, and the 3 wrong ids, now fixed above).
Where it conflicts with earlier sections, THIS section wins.
- Per subject: Chemistry = easy ideas side by side (31% of inorganic and 24% of organic questions are already Statement / match formats); Physics + physical chemistry = chains + "contrast sets"; Maths = two keys in a row (side-by-side only 1%).
- Difficulty (replaces the flat 35% hard): hard share in the 7 full tests Physics 16% (real 10%), Chemistry 16% (real 9%), Maths 56% (as real), total about 29%. Tougher through more two-idea questions, never heavier calculation.
  Layered all-must-be-right questions under 40% of a section; the test page says "tougher than the real paper by design". Bhokal's labels are rough AI labels (Maths 56% hard, Physics 10%: not comparable); levels are set by rule (ideas, steps, calculation, trap) and checked by solve time.
- Diagnosis ("ladder"): each wrong option = exactly one failed idea; Statement I/II gives it free; ordering ladders; contrast sets; numerical questions store up to 4 "slip answers". Report states: proved / missed (traced) / not proved (untraced).
  Six gates for every written layered question, incl. an ablation solve. Test B stays single-idea, no layered questions there.
- Counting rule: at most 3 scored types per question; a type is scored once per test and once across the 7 full tests; a chapter test and a full test may share; practice repeats on purpose; new personal "My misses" test (last week) holds the repetition.
- Full tests do NOT wait for 40 chapter maps (about 400 agent calls in 14 days, not feasible): they use skill tags + one Fable read per test for hidden repeats (replaces "mock 1 waits for proper maps"). Test 1 on 8 Dec (1 Dec only if integer answers are live by 28 Nov), then 15, 22, 29 Dec, 5, 9, 13 Jan.
- Blueprint per 25-question section: Physics single 13 / side-by-side 4 / chain 8; Chemistry 9 / 9 / 7; Maths 14 / 0 / 11; 128 types scored per test, 7 tests about 900 types (about 60% of a new paper, est.). 525 questions = about 340 real PYQs (the already-layered ones) + about 185 written layered originals (about 220 agent calls, one 5-hour window).
- Chapter tests: only about 40 chapters (65% of marks) by 20 Jan (top 20 for sure), all 81 by April; bank floor 4 per type for January, 6 by April.
- Pilot-map cut errors: CB-13 too coarse, CB-27 (10 questions) is a combo of CB-24 + CB-26 posing as a type; the type count is soft (1,600-2,400).
- Not raised before: wrong numerical answers cost -1 (report "marks lost to wrong attempts"); students who solved past papers recognise real PYQs (tests 3-7 carry changed or own questions); inorganic statements need their NCERT line; a free "525 most-asked types" list per subject can ship in week 1.
- OPEN decisions for Adarsh (recommended in brackets): (1) how tough [Physics + Chemistry a notch tougher, Maths as real]; (2) repetition [none in the 7 tests; repeat in practice, Test B, My misses]; (3) start date and promise [Test 1 on 8 Dec; "7 tests = about 60% of a new paper's types; chapter tests = every type: 40 chapters by 20 Jan, all by April"].
- First 5 actions: (1) his 3 answers; (2) app builds: integer answers, list of types per question, option-to-type map + slip answers + 3-state report; (3) re-cut the 3 pilot maps (CB-13 split, CB-27 dissolved) and build one template chapter test per subject (Chemical Bonding about 17 questions, Rotational Motion, Integrals);
  (4) rank the types, fill the 7 x 75 ledger from real PYQs, Fable reads Test 1; (5) write the first 25 layered originals (10 Chemistry, 8 Physics, 7 Maths) through the 6 gates and measure the cost per question.

## Ledger v0 (17 Nov 2026, evening) - `analysis/ledger_v0.py`
Code-only first fill of the 7 x 75 slots on Fable's rules (importance 0.8^years x1.25 if asked in 2025-26; chapter slots by 2024-26 shares; most important types in tests 1-3; 20 MCQ + 5 numerical per section; hard 4/4/14 of 25; no type twice; real PYQs with official keys).
Result: 525 slots = 525 distinct types = 525 distinct questions; 181 combos (34%), about 706 ideas touched; mean year about 2025; files `ledger_v0.csv` (one row per slot with chapter, type, question id, kind, level, form, stem), `ledger_v0_summary.txt`, `top_types_list.md` (the draft "525 most-asked types" list).
It is a DRAFT (skill tags as types): next a Fable read per test, figure check, NCERT lines, level check by solve time, and written layered originals in the layered slots.

## New questions, not past questions (Adarsh, 17 Nov 2026, evening) - supersedes the source mix above
"I prefer new questions because the students have already done the previous year questions; we can use them but not in a very vast number. Generate the question, but at JEE Main level: some tougher, some simpler, conceptually sound.
You can see from the question which type to make on which topic."
- 7 full tests: about 90% NEW written questions (about 470 of 525), at most about 7 of 75 per test real PYQs as labelled anchors (exam + year). Replaces "about 340 real PYQs + 185 written".
- Chapter tests: new questions for the top ~40 chapters; the other chapters keep real or changed PYQs until April. Practice sheets: only a few real PYQs. Test B: fresh single-idea questions (as before).
- Method: per slot one writer gets the type, the kind (MCQ/numerical), the level target, layered or not, and 3-4 real PYQs of that type to learn level, style and traps from; it writes a DIFFERENT question (never a copy or a number swap).
  Then 2 answer-blind solvers (same key, no defect, level within 1), ablation solves for layered questions, and a Fable read of the whole test. Rules: `analysis/writer_rules.md`; state: `analysis/qpipe.py`; jobs: `jobs/test1/` (75 jobs, made by `analysis/make_jobs.py 1`).
- Honest limits: AI-written questions can still be wrong or ambiguous (the checks reduce it, not remove it): keep "Report a problem", a few real anchors, and a subject teacher before anything is charged; all-new for all 81 chapters is not affordable before 20 Jan.

