# AfterTest JEE Main: subject-specific test design (Fable 5.2, 17 Nov 2026)

Status: PROPOSAL for Adarsh. Version 2 (complete). Data = Bhokal JEE Main 2024-26 (4,195 questions) unless a line says otherwise.
Scripts and outputs: `analysis/fable_subject_stats.py/.txt`, `fable_examples.py/.txt`, `fable_verify.py/.txt`; running notes `analysis/fable_notes.md`.
"est." = my estimate, not a measured number. Type counts use Bhokal's skill tags as a stand-in until the proper maps exist.

## 0. The answer in 12 lines
1. Your layered idea is right, but it has a different shape in each subject. One rule for all three would be wrong.
2. **Chemistry (inorganic, organic)** = easy ideas SIDE BY SIDE (your bond-angle example). 31% of inorganic and 24% of organic questions are already built this way (Statement I/II, "correct statements", match).
3. **Physics and physical chemistry** = a CHAIN (answer of step 1 feeds step 2), plus "contrast sets" (same set-up, 3 conditions, rank them).
4. **Maths** = "two keys": spot the technique, then a second technique. Side-by-side easy ideas almost do not exist in Maths (1% statement formats).
5. "JEE Main is shallow" is true for Physics and Chemistry (47-51% easy, 5-11% hard) and FALSE for Maths (4% easy, 56% hard; numerical 78% hard). Make Physics and Chemistry tougher; do NOT make Maths tougher.
6. A layered question touches 2-3 types. The 7 tests then touch about 900 types instead of 525 = about 60% of a new paper instead of 49% (est.; same as about 10 plain tests).
7. The weak point of layered questions (which idea failed?) has a cheap fix: build the wrong options so that each one = exactly one failed idea. I call it the **ladder**. Examples below, all verified.
8. One counting rule: a question stores at most 3 "scored" types; a type is scored once per test and once in the 7; practice and Test B repeat on purpose.
9. Importance = how often + how recently a type came. Fancy formulas change nothing (46.3% to 48.2% on a held-out check).
10. Level = number of ideas + steps + calculation + trap, checked by solve time. A full test must fit 180 minutes at solver speed (Maths at most 75).
11. The schedule in the old plan is not feasible (40 chapter maps before 1 Dec). Full tests must not wait for the maps.
12. Three decisions for you are in section 12.

## 1. What the data says, per subject (2024-26)
| | Physics | Chem: Physical | Chem: Organic | Chem: Inorganic | Maths |
|---|---|---|---|---|---|
| Questions | 1,401 | 515 | 392 | 388 | 1,499 |
| Share of Chemistry | - | 40% | 30% | 30% | - |
| Numerical | 25% | 40% | 17% | 20% | 25% |
| Carry a 2nd idea (Bhokal tag, undercounts) | 25% | 29% | 22% | 42% | 38% |
| Multi-statement formats (Stmt I/II, match, pick statements) | 6% | 10% | 24% | 31% | 1% |
| Easy / medium / hard (Bhokal labels) | 47 / 43 / 10 | 46 / 43 / 11 | 47 / 42 / 11 | 51 / 43 / 5 | 4 / 39 / 56 |
| Hard among numerical | 13% | 16% (all chem) | | | 78% |
| Types touched in 7 tests -> share of a new paper: 175 / 260 / 350 types | 47 / 61 / 74% | 43 / 54 / 65% (all chem) | | | 53 / 66 / 77% |
- Types asked 15+ times in 2019-26: 121 types hold 22% of all questions; 10+ times: 313 types hold 42%.
- Importance formulas, held-out (pick 175 types per subject from 2019-23, score on 2024-26): plain count 47.5%, count with mild recency 48.2%, strong recency 46.9%, per-year share 46.3%.

## 2. What a "type" is, per subject (question 7a)
| Subject | A type is | Where several ideas live | Size of a type |
|---|---|---|---|
| Physics | one set-up + the law to choose for it (bullet sticks in a block; capacitor with the battery connected) | chains: stage 1 feeds stage 2 (collision, then swing). Contrast pairs (battery on vs off, elastic vs inelastic) are separate types | medium |
| Chem: Physical | one calculation model (Nernst for a cell; first-order half-life) | chains of formulas; 40% numerical | medium |
| Chem: Inorganic | one rule or trend; each NAMED exception is its own type (your bond-angle rule) | side by side: every statement is its own idea | small |
| Chem: Organic | one reaction decision (which reagent does what; which effect decides stability) | reaction sequences (chain, each step a type) and strength orders (side by side) | small-medium |
| Maths | one cue + one technique ("x times f(sin x) on 0 to pi -> King's property") | two keys in a row; cross-chapter fusions in full tests | large (long working) |
- Same test for all: "if a student solves A, do we already know they solve B?" Yes = one type. Unsure = two types, but the split must name its idea in one line.
- A combination is never a type. Pilot error found: CB-27 "bond order and magnetism judged together" (10 questions) is a combo of CB-24 + CB-26. With CB-13 (one type, should be 5) that is two cut errors in one 30-type map.

## 3. The layered question, defined (question 7b)
- **Side-by-side (breadth)**: 2-3 independent easy ideas; each decides one part of the answer; no idea needs another's result. Natural in inorganic and organic chemistry; possible in physics as a contrast set; rare in maths.
- **Chain (depth)**: the result of idea 1 is the input of idea 2. Natural in physics, physical chemistry, maths.
- **The six gates for a written layered question**
  1. Each idea alone is level 2 or lower.
  2. One defensible answer: every comparison is decided by exactly one named rule or by an NCERT value. No comparison across two rules that needs memorised numbers.
  3. Every idea is needed: drop any one idea and the answer changes ("ablation").
  4. Diagnosable: each wrong option = exactly ONE idea failed. The option-to-idea map is saved with the question.
  5. At most 3 scored ideas.
  6. Checks: 2 answer-blind solvers agree with the key, plus one solver per idea who is told to make that one mistake and must land on the mapped wrong option.
- **Forms that are diagnosable for free**
  - Statement I / Statement II: the 4 options (both true, both false, I only, II only) say exactly which idea failed. NTA already uses it. 2 types per question, full diagnosis.
  - Ladder ordering: 4 objects in a row, each neighbour pair differs by ONE rule; options = the right order + 3 orders with one neighbour pair swapped.
  - Contrast set (physics): one set-up, three conditions, rank the results; each wrong option = one condition mishandled.
  - Numerical chain: save up to 4 "slip answers" (the number each single mistake gives). The typed number names the failed idea.
- Limits (honest): 4 options carry at most 3 failed-idea signals; a student who fails two ideas, or guesses, gives noise. So the report has 3 states: **proved**, **missed** (traced by the option), **not proved** (untraced). Test B, single-idea, settles "not proved".
- Rejected: overlap / group-testing designs (each type in 2 questions). They break "no type twice" and cost slots.

## 4. Worked examples
Every real question below was re-solved; originals were solved twice by hand and checked with Python (`analysis/fable_verify.txt`).

### 4.1 Physics
**P-single (shallow).** `pyq-jm-2026-04-02-s1-q32`, JEE Main 2 Apr 2026 S1, rated easy.
- Air capacitor C, half filled (half the gap) with K = 5: percentage increase? C' = 2K/(K+1) C = 1.667 C -> 66.67%.
- One idea (slab = two capacitors in series). A student who memorised the formula scores; it says nothing about battery on/off.

**P-layered, real.** `jee-hostserver001-lv2erj61`, JEE Main 4 Apr 2024, numerical, medium.
- 12.5 pF charged to 12.0 V, battery removed, slab with K = 6 inserted; change in energy? U0 = 900 pJ; charge fixed so U = U0/6 = 150 pJ; change = 750.
- Two ideas: battery removed = charge constant; energy = Q^2/2C.

**P-layered, ORIGINAL (contrast set, 3 ideas, level 3, MCQ).**
- Three identical air capacitors, each charged by an identical battery to energy U0.
  P: battery stays connected, a slab with K = 3 fills the gap.
  Q: battery is removed first, then a slab with K = 3 fills the gap.
  R: battery stays connected, the plate gap is reduced to one-fourth.
  The final energies are in the order:
  (A) R > P > Q  (B) R > P = Q  (C) P = Q > R  (D) P > Q > R
- Solution: P: V fixed, U = CV^2/2, C x3 -> 3U0. Q: charge fixed, U = Q^2/2C, C x3 -> U0/3. R: C = e0 A/d, d/4 -> C x4, V fixed -> 4U0. So R (4) > P (3) > Q (1/3). **Answer A.**
- Ideas: (1) battery connected = V constant, U goes with C; (2) battery removed = Q constant, U goes with 1/C; (3) C goes with 1/d.
- What each wrong option reveals: B = treated Q like P (idea 2 failed: 3, 3, 4). C = used "charge constant" everywhere (idea 1 failed: 1/3, 1/3, 1/4). D = took C proportional to d (idea 3 failed: 3, 1/3, 1/4).
- Second check with numbers (C0 = 6 uF, 10 V, U0 = 300 uJ): P 900, Q 100, R 1200 uJ.

**P-chain (deeper).** `pyq-jm-2021-03-17-s2-q05`, JEE Main 17 Mar 2021 S2, rated hard.
- Block C (m, speed v) hits A; A and B (each m) joined by a spring K. Maximum compression = v sqrt(m/2K).
- Three ideas in a chain: equal-mass elastic hit (A leaves with v) -> at maximum compression A and B share v/2 (momentum) -> energy: mv^2/2 - mv^2/4 = Kx^2/2.

### 4.2 Chemistry
**C-single (shallow).** `jee-hostserver001-lv2ertmu`, JEE Main 4 Apr 2024, easy.
- First-row metal in +2 state, spin-only moment 3.86 BM; atomic number? sqrt(n(n+2)) = 3.87 -> n = 3 -> d3 -> V (23). One formula.

**C-layered, real (four easy ideas side by side; Bhokal rates it easy).** `pyq-jm-2026-04-08-s2-che-59`, JEE Main 8 Apr 2026 S2.
- Group 15 hydrides: A reducing nature rises NH3 to BiH3; B lone-pair donation falls; C stability falls; D H-E-H angle falls NH3 to SbH3. All four correct.
- This is exactly your "layered easy" question, and NTA already sets it. Also `pyq-jm-2026-04-06-s2-che-59` (6 Apr 2026 S2): Statement I F2O < H2O < Cl2O (true), Statement II SiF4, SnF4, PbF4 are ionic (false) = 2 ideas, and the 4 options tell which one failed.

**C-layered, ORIGINAL (your bond-angle example as a ladder, 3 ideas, level 3, MCQ).**
- The correct order of bond angles is:
  (A) CH4 > NH3 > NF3 > PF3  (B) NH3 > CH4 > NF3 > PF3  (C) CH4 > NF3 > NH3 > PF3  (D) CH4 > NH3 > PF3 > NF3
- Solution (each neighbour pair = one rule): CH4 109.5 > NH3 107: a lone pair pushes the bonds together. NH3 107 > NF3 102: same centre, more electronegative end atoms pull the bond pairs away from N, less repulsion. NF3 102 > PF3 98: same end atoms, bigger and less electronegative centre, bond pairs sit farther from it. **Answer A.**
- What each wrong option reveals: B = lone-pair rule failed. C = end-atom rule failed (the "exception" type). D = centre-atom rule failed.
- Why it is fair: no pair needs a memorised number across two rules; the chain of three single-rule steps gives the whole order.

**C-chain, ORIGINAL (physical chemistry, numerical with slip answers, level 3).**
- Cell Zn | Zn2+ (0.01 M) || Cu2+ (1 M) | Cu at 298 K, E0 = 1.10 V, 2.303RT/F = 0.06 V, F = 96500 C/mol. The value of -dG is ____ kJ/mol (nearest integer).
- Solution: Q = [Zn2+]/[Cu2+] = 0.01; E = 1.10 - (0.06/2) log 0.01 = 1.16 V; -dG = nFE = 2 x 96500 x 1.16 = 223.88 -> **224**.
- Slip answers saved with the question: 201 = Q upside down; 212 = used E0 (no Nernst step); 235 = n = 1 in Nernst; 112 = n = 1 in dG.

**C-chain, real (deeper).** `pyq-jm-2026-01-21-s1-q75`, JEE Main 21 Jan 2026 S1, numerical, hard.
- Weak acid, pH 5, conductance 4e-5 S, plates 1 cm2 and 15 cm apart; limiting molar conductivity? Cell constant 15 /cm -> kappa = 6e-2 S/m; c x alpha = 1e-5 mol/L = 1e-2 mol/m3; limiting value = kappa/(c alpha) = **6** S m2/mol.
- Four ideas in a chain: cell constant, conductivity, pH = c alpha, alpha = molar / limiting. Organic chain of the same depth: `pyq-jm-2026-01-21-s1-q69` (iodoform yes, Tollens no; acid gives a compound positive to both -> an acetal of a keto-aldehyde).

### 4.3 Maths
**M-single (the rare easy one).** `pyq-jm-2026-01-21-s2-q18`, JEE Main 21 Jan 2026 S2, easy.
- Largest n with 7^n dividing 101!: 14 + 2 = 16. One idea. Only 4% of Maths questions are this easy.

**M-layered, real (two keys + a standard form).** `jee-hostserver001-m9e5j6ty`, JEE Main 7 Apr 2025, medium.
- Integral 0 to pi of (x+3) sin x / (1 + 3 cos^2 x) dx. King's property turns x into pi/2; put cos x = t; integral of dt/(1+3t^2) from -1 to 1 = 2pi/(3 sqrt3). Answer (pi/2 + 3)(2pi/(3 sqrt3)) = pi(pi+6)/(3 sqrt3). Numeric check 5.5270 both ways.

**M-layered, ORIGINAL (own question in the "x f(sin x)" family, 3 ideas, level 3, MCQ).**
- The value of the integral from 0 to pi of x sin x / (1 + sin x) dx is:
  (A) pi(pi - 2)/2  (B) pi(pi - 2)  (C) pi(pi - 1)/2  (D) pi(pi + 2)/2
- Solution: King (x -> pi - x): 2I = pi x integral of sin x/(1+sin x). Split: sin x/(1+sin x) = 1 - 1/(1+sin x). Integral of dx/(1+sin x) on 0 to pi = 2 (twice the 0 to pi/2 value; there replace x by pi/2 - x: 1/(1+cos x) = half sec^2(x/2), value 1). So 2I = pi(pi - 2), I = pi(pi - 2)/2. **Answer A.** Python: 1.793210 = 1.793210.
- What each wrong option reveals: B = forgot that King gives 2I (idea 1). D = sign slip in the split (idea 2). C = took the last integral as 1, forgot the doubling (idea 3).
- Honest note: in Maths the wrong options catch slips, not missing knowledge; a student who cannot spot King's property simply gets stuck. Maths diagnosis is weaker than Chemistry's.

**M-chain (deeper, three chapters).** `pyq-jm-2026-01-23-s1-q23`, JEE Main 23 Jan 2026 S1, numerical, hard.
- f^2 = 25 + integral of (f^2 + f'^2); mean of f(ln 1) ... f(ln 625). Differentiate: (f - f')^2 = 0 -> f = 5e^x -> f(ln k) = 5k -> mean = 5 x 626/2 = **1565**.

### 4.4 Coverage count of one example paper (Chemistry, Chemical Bonding, 10 questions)
| # | Question | Form | Types scored (pilot ids; bond angle split A/B/C) | Level | Kind |
|---|---|---|---|---|---|
| 1 | `pyq-jm-2026-01-22-s1-q63` formal charges in HNO3 | single | CB-02 | 2 | MCQ |
| 2 | `jee2025-jee_main_2025_2901_s1_q70` sigma + pi bonds in hex-1,3-dien-5-yne | single | CB-20 | 2 | numerical |
| 3 | `pyq-jm-2026-04-04-s2-q53` picture of a pi* orbital | single | CB-22 | 2 | MCQ |
| 4 | `jee-hostserver001-1lsgxnho5` (2024) AlCl3 in acidified water: geometry | single | CB-19 | 2 | MCQ |
| 5 | `pyq-jm-2026-04-06-s2-che-63` three C-O bond lengths in methyl acetate | single | CB-07 | 2 | MCQ |
| 6 | Original ladder CH4 > NH3 > NF3 > PF3 | layered 3 | CB-13A, 13B, 13C | 3 | MCQ |
| 7 | `pyq-jm-2026-01-21-s2-q58` Stmt I bond enthalpy Cl2 > Br2 > F2 > I2; Stmt II covalent character | layered 2 | CB-06, CB-05 | 3 | MCQ |
| 8 | `pyq-jm-2026-04-02-s1-q53` Stmt I bond lengths O2+ ... O2 2-; Stmt II unpaired electrons | layered 2 | CB-25, CB-26 | 3 | MCQ |
| 9 | `pyq-jm-2026-01-24-s1-q70` IF3, IF5, IF7, ClO4-: shape + hybridisation | layered 3 | CB-10, CB-18, CB-09 | 3 | MCQ |
| 10 | `pyq-jm-2026-01-22-s2-q59` lowest dipole moment, then its lone pairs | chain 2 | CB-15, CB-08 | 3 | MCQ |
- Count: 10 questions, **17 types scored, none twice**. 5 single / 4 layered / 1 chain. Level 2 x5, level 3 x5. Questions 6, 7, 8 are fully diagnosable from the option chosen.
- The gate at work: `pyq-jm-2026-01-21-s1-q70` (tetrahedral count + incomplete octet) was refused because CB-09 is already scored by question 9.
- Without layering the same 17 types need 17 questions.

## 5. Test architecture per subject (question 7c)
### 5.1 Chapter tests (every type of the chapter; the real "no type left" product)
| | Physics | Chem: Physical | Chem: Inorganic | Chem: Organic | Maths |
|---|---|---|---|---|---|
| Questions (typical) | 20-24 | 18-22 | 16-20 | 18-22 | 20-25 |
| Single / layered side-by-side / chain | 60 / 15 / 25% | 55 / 5 / 40% | 35 / 55 / 10% | 45 / 25 / 30% | 65 / 0 / 35% (two-key only) |
| Types per question (avg, est.) | 1.5 | 1.5 | 2.1 | 1.7 | 1.35 |
| Numerical | 25% | 40% | 15% | 15% | 25% |
| Level 1-2 / 3 / 4 (5 = none) | 35 / 50 / 15 | 35 / 50 / 15 | 40 / 50 / 10 | 40 / 48 / 12 | 10 / 45 / 45 |
- Every layered question in a chapter test must be diagnosable (Statement I/II, ladder, contrast set, slip answers). Plain chains at most 25%.
- A 35-type inorganic chapter fits in about 17 questions; a 33-type Maths chapter still needs about 25 (or Part 1 + Part 2). Maths chapter tests have no 3-idea questions.
- Inorganic and organic facts only from NCERT (NTA's source); each statement stores its NCERT line.

### 5.2 The 7 full tests: 25 questions per subject, 20 MCQ + 5 numerical, +4 / -1
| | Physics | Chemistry | Maths |
|---|---|---|---|
| Single | 13 | 9 | 14 |
| Layered side-by-side | 4 | 9 (inorganic 5, organic 3, physical 1) | 0 |
| Chain (2 ideas / 3 ideas) | 6 / 2 | 5 / 2 | 9 / 2 |
| Types scored per section (blueprints in 5.4) | 42 | 48 | 38 |
| Level 1-2 / 3 / 4 / 5 | 7 / 14 / 4 / 0 | 7 / 14 / 4 / 0 | 2 / 9 / 12 / 2 |
| Hard share (level 4-5) vs real | 16% vs 10% | 16% vs 9% | 56% vs 56% |
| The 5 numerical go to | chains with slip answers | physical chemistry (4), counting (1) | chains |
| Solver time budget | 53 min | 53 min | 74 min |
- Whole test: 128 types scored; 7 tests about 900 (est.) against 525. Coverage about 60% of a new paper (est. from the curve in section 1, discounted for the tag stand-in).
- Chapter slots: 2024-26 shares, largest remainder over the 7 tests (175 slots per subject), not per test. A small chapter (Magnetism and Matter 0.21 per test) gets 1-2 slots in the whole series.
- Order of types: tests 1-3 take the most-asked types; a chapter's types are spread over the tests.
- Cross-chapter chains only in full tests, at most 2 per subject, real PYQs preferred.
- **Importance score of a type** = sum over its past questions of 0.8^(years before 2026), +25% if asked in 2025-26. Tie: more different years first. Marks are equal (+4), so no marks factor. Difficulty does not raise importance; it decides the level slot.

### 5.3 Practice sheets and Test B
- Report states per type: proved / missed / not proved.
- Practice: missed = 3 real past questions of that type; not proved = 1-2 single-idea questions. Same type repeats here on purpose.
- Test B: one fresh SINGLE-idea question per missed or not-proved type (your 14 Nov rule, unchanged). No layered questions in Test B.
- New, small: **"My misses" test** in the last week before the exam = the student's own still-open types from all tests, built by the Test B engine. This is where repetition belongs.

### 5.4 Blueprint of one full-test section each (example = Test 1; type names are illustrative until the maps exist)
Form: S = single, L = layered side-by-side, C2 / C3 = chain of 2 / 3 ideas. N = numerical.

**Physics (25)**
| # | Chapter | Types scored | Form | Level | Kind |
|---|---|---|---|---|---|
| 1 | Units and Measurements | dimensions of a combined quantity | S | 2 | MCQ |
| 2 | Units and Measurements | vernier reading + zero error | C2 | 3 | MCQ |
| 3 | Motion in a Plane | projectile: speed at top, range, KE at top | L3 | 3 | MCQ |
| 4 | Laws of Motion | connected blocks with friction | S | 3 | MCQ |
| 5 | Work, Power and Energy | work-energy with a spring | S | 3 | MCQ |
| 6 | Rotational Motion | collision, then swing | C2 | 3 | N |
| 7 | Rotational Motion | rolling on an incline: ring, disc, sphere ranked | S | 2 | MCQ |
| 8 | Gravitation | orbital speed, period, energy of a satellite | L3 | 3 | MCQ |
| 9 | Fluids | Bernoulli + continuity | C2 | 3 | MCQ |
| 10 | Thermodynamics | work in a cyclic process from a PV graph | S | 3 | MCQ |
| 11 | Kinetic Theory | rms speed and degrees of freedom | S | 2 | MCQ |
| 12 | Oscillations | spring cut and joined, new period | C2 | 3 | MCQ |
| 13 | Electric Charges and Fields | field on the axis of a dipole or ring | S | 3 | MCQ |
| 14 | Potential and Capacitance | battery on / off / gap change (contrast set) | L3 | 3 | MCQ |
| 15 | Current Electricity | balanced bridge + heat in a resistor | C2 | 4 | N |
| 16 | Current Electricity | cell with internal resistance: maximum power | S | 3 | MCQ |
| 17 | Moving Charges and Magnetism | radius of the path: proton, deuteron, alpha | S | 2 | MCQ |
| 18 | Electromagnetic Induction | rod moving on rails: emf, current, force | C3 | 4 | N |
| 19 | Electromagnetic Waves | E and B amplitudes, direction | S | 2 | MCQ |
| 20 | Ray Optics | lens + mirror combination | C2 | 4 | N |
| 21 | Ray Optics | prism: minimum deviation | S | 3 | MCQ |
| 22 | Wave Optics | fringe width change with medium and slit distance | L2 | 3 | MCQ |
| 23 | Dual Nature | photoelectric: stopping potential + de Broglie | C3 | 4 | N |
| 24 | Atoms | Bohr: radius, speed, energy ratios | S | 2 | MCQ |
| 25 | Semiconductors | logic-gate output | S | 2 | MCQ |

**Chemistry (25)**
| # | Chapter | Types scored | Form | Level | Kind |
|---|---|---|---|---|---|
| 1 | Some Basic Concepts | limiting reagent + percentage yield | C2 | 3 | N |
| 2 | Structure of Atom | quantum numbers allowed | S | 2 | MCQ |
| 3 | Thermodynamics | dG = dH - TdS, spontaneity temperature | S | 3 | MCQ |
| 4 | Chemical Equilibrium / Ionic | buffer pH after adding acid | C2 | 4 | N |
| 5 | Solutions | depression of freezing point with van't Hoff factor | C2 | 3 | N |
| 6 | Electrochemistry | Nernst + dG (section 4.2) | C3 | 3 | N |
| 7 | Chemical Kinetics | first-order half-life | S | 2 | MCQ |
| 8 | Chemical Kinetics | Arrhenius: two temperatures | S | 3 | MCQ |
| 9 | Redox | n-factor and balancing | S | 3 | MCQ |
| 10 | Thermodynamics | Hess cycle with bond enthalpies | C2 | 4 | MCQ |
| 11 | Periodicity | ionisation enthalpy: trend + two exceptions | L3 | 3 | MCQ |
| 12 | Chemical Bonding | bond-angle ladder (section 4.2) | L3 | 3 | MCQ |
| 13 | Chemical Bonding | Stmt I bond order / Stmt II magnetism | L2 | 3 | MCQ |
| 14 | Coordination Compounds | Stmt I CFSE / Stmt II spin-only moment | L2 | 3 | MCQ |
| 15 | Coordination Compounds | isomer count of one complex | S | 3 | N |
| 16 | d- and f-Block | correct statements: dichromate, permanganate, lanthanoid contraction | L3 | 3 | MCQ |
| 17 | p-Block | match oxoacid with structure feature | L3 | 3 | MCQ |
| 18 | General Organic Chemistry | acid strength ladder: inductive, resonance, ortho effect | L3 | 3 | MCQ |
| 19 | General Organic Chemistry | most stable carbocation | S | 2 | MCQ |
| 20 | Purification and Analysis | Stmt I Lassaigne test / Stmt II Kjeldahl limit | L2 | 2 | MCQ |
| 21 | Haloalkanes | SN1 vs SN2 rate order | S | 2 | MCQ |
| 22 | Aldehydes, Ketones, Acids | 3-step sequence: oxidation, aldol, iodoform | C3 | 4 | MCQ |
| 23 | Amines | Hofmann degradation, then diazotisation | C2 | 4 | MCQ |
| 24 | Biomolecules | Stmt I sugar test / Stmt II peptide linkage | L2 | 2 | MCQ |
| 25 | Hydrocarbons | ozonolysis product | S | 2 | MCQ |

**Maths (25)**
| # | Chapter | Types scored | Form | Level | Kind |
|---|---|---|---|---|---|
| 1 | Sets and Relations | counting relations of a kind | S | 3 | MCQ |
| 2 | Relations and Functions | functional equation, then a value | C2 | 4 | MCQ |
| 3 | Complex Numbers | locus from a modulus condition | S | 3 | MCQ |
| 4 | Quadratic Equations | roots condition + sum of a power of roots | C2 | 4 | MCQ |
| 5 | Sequences and Series | AP-GP mixed sum | S | 3 | MCQ |
| 6 | Sequences and Series | telescoping sum | S | 4 | N |
| 7 | Permutations and Combinations | arrangements with "not together" | S | 2 | MCQ |
| 8 | Binomial Theorem | coefficient + remainder | C2 | 4 | N |
| 9 | Matrices | powers of a matrix, pattern | S | 3 | MCQ |
| 10 | Determinants | system of equations: no / infinite solutions | S | 3 | MCQ |
| 11 | Limits | 1^infinity form | S | 3 | MCQ |
| 12 | Continuity and Differentiability | continuity with modulus, then count of points | C2 | 4 | MCQ |
| 13 | Application of Derivatives | maximum of a geometric quantity | S | 4 | MCQ |
| 14 | Integrals | King + substitution (section 4.3) | C3 | 4 | MCQ |
| 15 | Integrals | integration by parts with e^x(f + f') | S | 3 | MCQ |
| 16 | Application of Integrals | area between a line and a parabola | C2 | 4 | N |
| 17 | Differential Equations | linear equation, then value at a point | C2 | 4 | MCQ |
| 18 | Straight Lines | image of a point + area | C2 | 4 | MCQ |
| 19 | Circles | tangent length / chord of contact | S | 3 | MCQ |
| 20 | Parabola or Ellipse | focal chord property | S | 3 | MCQ |
| 21 | Vector Algebra | triple product condition | S | 2 | MCQ |
| 22 | Three Dimensional Geometry | shortest distance between skew lines | S | 4 | N |
| 23 | Three Dimensional Geometry | image in a plane, then a distance | C2 | 4 | MCQ |
| 24 | Probability | Bayes with conditional step | C2 | 5 | MCQ |
| 25 | Statistics + cross-chapter | integral equation -> DE -> mean (type of 2026 q23) | C3 | 5 | N |

## 6. One counting rule (question 7d)
- **Scored type** = an idea whose absence changes the answer AND that is on the question's saved list (at most 3). Tools (algebra, units, free-body diagram, basic differentiation) are never types.
- A type is "touched" by a question exactly when it is on that list. Code enforces it; Fable reads each finished test for hidden repeats.
| Where | May a type repeat? |
|---|---|
| Inside one test (chapter or full) | never |
| Across the 7 full tests | never as a scored type (your rule) |
| Chapter test vs full test | yes: different product, different form |
| Practice sheet | yes, 2-3 times, on purpose |
| Test B, "My misses" test | once per open type, single-idea |
- **Where your "no type twice" rule helps**: every slot is new (each test adds about 6 points of coverage); nothing is solved from memory; the ledger is simple.
- **Where it hurts the student**: (1) a lucky guess (1 in 4 on an MCQ) marks a type "proved" and it is never checked again; (2) the 121 types asked 15+ times (22% of all marks) are met only once under the clock in 7 weeks; (3) one question cannot test both the normal form and the trap form.
- My fix keeps your rule for the fixed tests and puts all repetition in the personal loop (practice, Test B, "My misses"). Option for you: the 121 top types may return once in tests 5-7 as the SECOND idea of a layered question (costs about 5% of slots). Decision 2.

## 7. Difficulty (question 7e)
- **Level by rule, not by feel**: start at 1; +1 for a second idea, +2 for three; +1 if more than 4 working steps; +1 for heavy calculation (more than about 8 lines); +1 for a trap or exception. Cap 5. Pure recall = 1.
- **Checked by time**: two blind solvers record minutes. Level 1 = 0.5, 2 = 1.2, 3 = 2.2, 4 = 3.5, 5 = 5 min. More than 1.5x off = re-level.
- **"A little tougher" in numbers**
  | | Real 2024-26 hard share | Chapter test | Full test |
  |---|---|---|---|
  | Physics | 10% | 13% | 16% |
  | Chemistry | 9% | 12% | 16% |
  | Maths | 56% | 45% | 56% (same as real) |
  | Paper total | 26% | - | about 29% |
- Tougher comes from MORE IDEAS, never from heavier calculation. Share of questions with 2+ ideas: Physics 25% -> 48%, Chemistry 31% -> 64%, Maths 38% -> 44%.
- Guards against JEE Advanced drift: at most 3 scored ideas; no multi-correct, no paragraph sets; level 5 at most 2 per test (Maths only); no question over 5 solver-minutes; whole test about 180 solver-minutes (Maths at most 75).
- The old plan's flat "35% hard" is wrong: it would more than triple Physics and Chemistry hardness and cut Maths.

## 8. Corrections (question 7f)
**To you**
1. "JEE Main is shallow": true for Physics and Chemistry, false for Maths (4% easy). Maths needs lighter calculation and sharper spotting, not more toughness.
2. "2-3 easy ideas side by side" fits Chemistry best, Physics partly (contrast sets), Maths hardly. Forcing it into Maths would produce unnatural questions.
3. All-must-be-right questions cost marks: know 2 of 3 ideas and you get -1, not +4. Scores on our tests will be lower than on the real paper. Say so on the test page, or students lose heart. Keep layered questions under 40% of a section.
4. "No type twice" is right for the fixed tests but one right answer is weak proof (guess rate 25%). Repetition must live in the personal loop.
5. 7 tests cannot carry "every important type": 525 slots = 49%; with layering about 60%. The chapter tests are the product that covers everything. Sell them that way.

**To the earlier plan (Sonnet)**
6. "Mock 1 waits for proper maps of the heaviest 40 chapters" by 1 Dec: about 400 agent calls in 14 days on accounts near their limit. Not feasible. Full tests should use skill tags + one Fable read per test for repeats.
7. One hardness number for all subjects (35%): wrong, see section 7.
8. Three example ids in PLAN.md are not in Bhokal under those ids (`jee-hostserver001-1lgyff41`, `jee-hostserver001-1krzmibs`, `pyq-jm-2024-02-01-s1-phy-1`). Re-check before showing them to anyone.
9. Pilot maps have cut errors both ways (CB-13 too coarse, CB-27 a combo posing as a type). The 1,800 count is soft: real range about 1,600-2,400 (est.). It does not change the 7 tests; it changes chapter-test sizes.
10. "Combos replace single questions, wrong combo = Test B decides": the ladder and slip answers give most of the diagnosis at once, with no extra question.
11. Bhokal's difficulty labels are not comparable across subjects (Maths 56% hard, Physics 10%). Use the rule in section 7.
12. Importance: "frequency x recency x marks x difficulty" is over-design; all variants land within 2 points.

**What nobody raised yet**
13. Numerical wrong answers now cost -1 (2027 bulletin). Students must learn when to skip. Report "marks lost to wrong attempts" per test.
14. Students who solved past papers will recognise real PYQs: Test A looks better than it is. Full tests 3-7 should carry changed-number or own questions.
15. By 20 Jan only about 40 chapters (65% of marks) can have chapter tests. April (Session 2) is the realistic "all 81 chapters" date. Say this openly.
16. A free one-page "525 most-asked types" list per subject is a by-product of the ranking and can ship in week 1 (marketing + real help).
17. Inorganic "facts" differ between books; NTA follows NCERT. Every statement needs its NCERT line or it will draw complaints.

## 9. Pipeline under the real budget (question 7g)
| Work | Model | Calls (est.) |
|---|---|---|
| Type-cut rules per subject, SPLIT / MERGE check per chapter, final read of each test | Fable | 1 per chapter + 1 per test |
| Chapter maps, writing layered originals, blind solves | Opus | 6-10 per chapter; 0.8 per question |
| Ablation solves (make one named mistake), NCERT line lookup, assembly, schema checks, figures | Sonnet | 0.4 per layered question |
| Id checks, counting, lookups | Haiku / code | - |
- Full tests: 525 questions = about 340 real PYQs (official keys; pick the ones that are already layered) + about 185 written layered originals = about 220 calls = about one 5-hour window.
- Chapter tests before 20 Jan: bank floor 4 per type, not 6 (about 720 written questions for ALL chapters at floor 4; about 2,150 at floor 6). Floor 6 by April.
- **Quality gates**: the six gates of section 3; code ledger (no type twice); time budget; Fable read; sit each test once as a student.
- **App builds, in order**: (1) integer answers end to end (blocks everything); (2) list of types per question (`also_skill_ids`); (3) option-to-type map + slip answers + the 3-state report; (4) JEE Main shelf, +4 / -1, 180 min; (5) "My misses" test; (6) marks-lost-to-wrong-attempts line.
- **Cut or postpone**: full Type Atlas (after Jan); chapter Part 2 tests; floor 6; own cross-chapter chains (use PYQs); the 3-proposer map workflow for small chapters (1 proposer + Fable check).
- **Before 20 Jan**: builds 1-4; 7 full tests; chapter tests for the top 20 chapters for sure, 40 if limits allow; the 525-type list. **Before April**: builds 5-6; the other chapters; floor 6; tests 3-7 moved to own questions.
- **Dates**: Test 1 on 1 Dec only if integer answers are live by 28 Nov; otherwise 8 Dec, then 15, 22, 29 Dec, 5, 9, 13 Jan.

**First 5 actions**
1. Adarsh answers the 3 decisions (section 10).
2. Start the integer-answer build + types list + option map in the app (Opus).
3. Re-cut the 3 pilot maps with the subject rules (CB-13 split, CB-27 dissolved) and build ONE chapter test per subject in the new form: Chemical Bonding (about 17 questions), Rotational Motion, Integrals. These are the three templates.
4. Rank the types (score in 5.2), fill the 7 x 75 slot ledger from real PYQs by the blueprints, Fable reads Test 1.
5. Write the first 25 layered originals (10 Chemistry, 8 Physics, 7 Maths) through the six gates; measure the real cost per question before scaling.

## 10. Decisions only you can make (question 7h)
1. **How tough?** Recommended: Physics and Chemistry a notch tougher (16% hard each, against 10% and 9%), mainly through more two-idea questions, Maths as the real paper; the test page says "tougher than the real paper by design". Alternative: exactly like the real paper.
2. **Repetition.** Recommended: no type twice in the 7 tests; repetition only in practice, Test B and a personal "My misses" test. Optional extra: the 121 top types may return once as a second idea in tests 5-7.
3. **Start date and promise.** Recommended: Test 1 on 8 Dec unless integer answers are live by 28 Nov; promise "7 tests = about 60% of a new paper's types; chapter tests = every type, 40 chapters by 20 Jan, all by April".
