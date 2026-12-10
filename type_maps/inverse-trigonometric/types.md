# Inverse Trigonometric Functions (Mathematics): type map, 25 types

Real JEE Main 2019-26: 77 questions, easy/medium/hard 3/43/55 %, pictures 0%. Anchors (22 types): 5/41/55 %. In scope 24 types, 12 asked twice -> 36 questions if every type is asked; pictures: yes 0 types, depends 0.

Reviewer verdict: major fixes. Merged ITF02+ITF13 into ITF16 (all use the complementary sum π/2) and ITF24 into ITF23 (telescoping, scaled form is a variant). ITF08 kept for half-angles only: plain double angles Q033/Q080 moved to ITF06, Q058 to ITF07. ITF11 is now the π-correction exception (cot⁻¹ of a negative, xy > 1: Q020, Q048, Q066); normal tan⁻¹-sum questions Q062, Q083 moved to ITF14. Split ITF12 (Q057 = triangle-angle idea). Added ITF26 (inequalities) and ITF27 (2tan⁻¹ forms for |x| > 1). ITF25 out of syllabus (log series), fairly sure. Q081 (2026) needs a derivative: that part belongs to the differentiation chapter. Levels reset to the real tags (medium = 3, hard = 4). Teacher check: ITF26 and ITF27 have no Bhokal question.

Level = band 1-4 by the level rule; real E/M/H = Bhokal difficulty of the type's real questions (easy 1-2, medium 3, hard 4-5). Picture: yes = draw it; depends = only when the set-up must be seen; no = words. x2 = ask twice in a chapter test.

## Domain, range and principal values

### Principal value of an inverse trigonometric expression at standard angles
- **ITF01 Principal value of an inverse at a standard-angle argument** (level 2-3, real E/M/H 0/2/0, n=2, 2019-26: 2, last 2023, imp 0.922, picture no 0%)
  idea: Simplify the argument to a known ratio (15°, 22.5°, 30°-type surds) and read the angle inside the principal branch, using cos⁻¹(−x) = π − cos⁻¹x and cot⁻¹(−x) = π − cot⁻¹x for negative arguments. | trap: Giving an angle outside the branch, e.g. −π/6 for cot⁻¹(−√3) instead of 5π/6, or reading tan⁻¹(1−√2) as positive.
  variants: L3: tan⁻¹((cos(15π/4) − 1)/sin(π/4)) = −π/8 (2022); L3: tan⁻¹ + sec⁻¹ of surd ratios that hide 15° and 30° (2023); L2: sum of principal values with negative arguments (cos⁻¹(−½), cot⁻¹(−√3), sin⁻¹(−√3/2))
  anchor: jee-hostserver001-1ldyay4yl (medium, 2023)

## Properties and identities

### Complementary, negative-argument and reciprocal relations of inverse trigonometric functio...
- **ITF16 Complementary sum π/2 fixes each inverse angle** x2 (level 2-4, real E/M/H 0/3/2, n=6, 2019-26: 5, last 2024, imp 2.129, picture no 0%)
  idea: sin⁻¹x + cos⁻¹x = tan⁻¹x + cot⁻¹x = sec⁻¹x + cosec⁻¹x = π/2 turns a second relation (linear, ratio or squared) into two equations for the two angles, or makes part of an expression constant. | trap: The angle you get must lie in its principal range (2sin⁻¹x + 3cos⁻¹x = 2π/5 gives sin⁻¹x = 11π/10, so no solution); cosec⁻¹(5/4) is sin⁻¹(4/5).
  variants: L2: sin⁻¹(x/5) + cosec⁻¹(5/4) = π/2 (2007); L3: 2sin⁻¹x + 3cos⁻¹x = 2π/5, number of solutions (2024); L3: constant part: m + M of sin⁻¹2x + sin 2x + cos⁻¹2x + cos 2x on [0, π/8] (2022); L3: sin⁻¹x/a = cos⁻¹x/b = tan⁻¹y/c, then cos(πc/(a + b)) (2021); L4: (sin⁻¹x)² − (cos⁻¹x)² = a, find 2x² − 1; or ratio then sin(2πα/(α + β)) as a quadruple angle (2021, 2022)
  anchor: jee-hostserver001-luxwcnzi (medium, 2024)

## Domain, range and principal values

### Simplifying sin⁻¹(sin x), cos⁻¹(cos x), tan⁻¹(tan x) when x is outside the principal branc...
- **ITF03 sin⁻¹(sin x), cos⁻¹(cos x), tan⁻¹(tan x) with x outside the branch** x2 (level 3-4, real E/M/H 0/4/1, n=5, 2019-26: 5, last 2024, imp 2.099, picture no 0%)
  idea: Shift x by the right multiple of π (2π ± x for cos⁻¹) until it lands in the principal branch with the correct sign, then read the value. | trap: Returning x itself, or using x − 3π where 3π − x is needed (sin⁻¹(sin 10) = 3π − 10, cos⁻¹(cos 10) = 4π − 10).
  variants: L3: sin⁻¹(sin 10), cos⁻¹(cos 10), or a² + b² with x = 5 (2019, 2024); L3: sum of three: cos⁻¹(cos(−5)) + sin⁻¹(sin 6) − tan⁻¹(tan 12), or at 2π/3, 7π/6, 3π/4 (2021, 2022); L4: first find α from an inverse relation, then sin⁻¹(sin α) + cos⁻¹(cos α) (2023); L4: piecewise (sawtooth) form of sin⁻¹(sin x) or cos⁻¹(cos x) on a stated interval
  anchor: jee-hostserver001-jaoe38c1lsd4basi (medium, 2024)

## Properties and identities

### Simplifying inverse trigonometric expressions by a trigonometric substitution
- **ITF04 a cos x + b sin x (R-form) inside an inverse, then fix the branch** (level 3, real E/M/H 0/2/0, n=2, 2019-26: 2, last 2025, imp 2.0, picture no 0%)
  idea: Write the argument as cos(x − φ) or sin(θ + φ) (or tan(φ − x) for a ratio of such forms) and check from the given x-interval that the shifted angle lies in the principal range. | trap: Answering x − φ without checking that x − φ lies in [0, π] (or θ + φ in [−π/2, π/2]) for every x in the interval.
  variants: L3: cos⁻¹((12/13)cos x + (5/13)sin x) for π/2 ≤ x ≤ 3π/4 (2025); L3: sin⁻¹((√3/2)x + ½√(1 − x²)) with x = sin θ, −½ < x < 1/√2 (2025); L3: tan⁻¹((3cos x − 4sin x)/(4cos x + 3sin x)) = tan⁻¹(3/4) − x
  anchor: jee-hostserver001-m6srmy7r (medium, 2025)
- **ITF05 Radical argument turned into a half-angle by substitution** (level 3-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2026, imp 2.25, picture no 0%)
  idea: Put x = tan θ or sin θ so that √(1 + x²) = |sec θ| and √(1 − x²) = |cos θ|, which turns (√(1 + x²) − 1)/x or x/(1 + √(1 − x²)) into tan(θ/2); keep the sign of |sec θ| from θ's quadrant. | trap: √(1 + tan²2) is −sec 2 (2 rad is in the second quadrant), so the form becomes −cot 1 and cot⁻¹ gives π − 1, not 1.
  variants: L3: 2tan⁻¹(x/(1 + √(1 − x²))) = sin⁻¹x, used inside a derivative (2026); L4: cot⁻¹((√(1 + tan²2) − 1)/tan 2) − cot⁻¹((√(1 + tan²½) + 1)/tan ½) (2025)
  anchor: pyq-jm-2025-04-08-s2-mat-17 (hard, 2025)

### Trigonometric ratio of a sum or multiple of inverse trigonometric angles
- **ITF06 Trig ratio of a sum, difference or multiple of numeric inverse angles** x2 (level 2-4, real E/M/H 1/5/1, n=8, 2019-26: 7, last 2026, imp 4.152, picture no 0%)
  idea: Read each inverse angle off a right triangle (convert it to one function, e.g. 2cos⁻¹(1/√5) = 2tan⁻¹2, sec⁻¹(5/3) = sin⁻¹(4/5)) and apply the compound or double-angle formula. | trap: Wrong conversion of sec⁻¹/cosec⁻¹/cot⁻¹, or a sign slip for an obtuse angle; missing that the angles add to a nice angle such as π/2.
  variants: L2: cos⁻¹ of a mix of cos and sin of tan⁻¹(4/3) (2022); L3: tan(2tan⁻¹(3/5) + sin⁻¹(5/13)), cosec[2cot⁻¹5 + cos⁻¹(4/5)], tan(2sin⁻¹(2/√13) − 2cos⁻¹(3/√10)) (2021, 2026); L3: three terms adding to π/2: cos(sin⁻¹(3/5) + sin⁻¹(5/13) + sin⁻¹(33/65)) (2025); L4: two such values become the roots of a quadratic: tan((5π/16)sin(2cos⁻¹(1/√5))) and cos(sin⁻¹(4/5) + sec⁻¹(5/3)) (2022)
  anchor: pyq-jm-2022-06-26-s2-mat-19 (easy, 2022)
- **ITF07 Trig of an inverse of a variable (convert one inverse into another)** x2 (level 3-4, real E/M/H 0/3/1, n=5, 2019-26: 4, last 2025, imp 3.184, picture no 0%)
  idea: Use the triangle of the inverse of a variable to rewrite sin(cot⁻¹u), sec²(tan⁻¹α), cos(2sin⁻¹x) and similar as algebraic expressions, then solve or simplify. | trap: Wrong side of the triangle (sin(cot⁻¹u) = 1/√(1 + u²), not u/√(1 + u²)), and losing a square root in nested layers.
  variants: L3: sin(cot⁻¹(1 + x)) = cos(tan⁻¹x) (2017); sec²(tan⁻¹α) + cosec²(cot⁻¹β) = 36 with α + β = 8 (2025); L3: cos(2sin⁻¹x) = 1/9, then use x in a quadratic (2024); L3: y = cos(π/3 + cos⁻¹(x/2)), find (x − y)² + 3y² (2025); L4: nested cos(sin⁻¹(x cot(tan⁻¹(cos(sin⁻¹x))))) = k (2022)
  anchor: jee2025-jee_main_2025_2401_s1_q25 (medium, 2025)
- **ITF08 Half-angle (or quarter-angle) of an inverse angle** x2 (level 4, real E/M/H 0/0/4, n=4, 2019-26: 4, last 2026, imp 2.397, picture no 0%)
  idea: Apply tan(θ/2) = (1 − cos θ)/sin θ = (sec θ − 1)/tan θ, or cos²(θ/2) = (1 + cos θ)/2, to the inverse angle θ and pick the root sign from θ's principal range. | trap: Keeping both ± roots, or halving twice with the wrong sign; tan(½tan⁻¹2√2) is 1/√2, not √2.
  variants: L4: tan(¼ sin⁻¹(√63/8)) needs two halvings (2021); L4: 50tan(3tan⁻¹½ + 2cos⁻¹(1/√5)) + 4√2 tan(½tan⁻¹2√2) (2022); L4: x = sin(2tan⁻¹α), y = sin(½tan⁻¹(4/3)), y² = 1 − x, find α (2022); L4: k = tan(π/4 + ½cos⁻¹(2/3)) + tan(½sin⁻¹(2/3)), then use k in an equation (2026)
  anchor: pyq-jm-2026-01-28-s1-q22 (hard, 2026)

### Double and triple angle forms: 2tan⁻¹x, 2sin⁻¹x, 2cos⁻¹x, 3sin⁻¹x
- **ITF09 Double-angle inverse forms inside their valid range** (level 3-4, real E/M/H 0/0/1, n=3, 2019-26: 1, last 2023, imp 0.523, picture no 0%)
  idea: Use 2tan⁻¹x = sin⁻¹(2x/(1 + x²)) = cos⁻¹((1 − x²)/(1 + x²)) only for |x| ≤ 1 (x ≥ 0 for the cos⁻¹ form), and require 2sin⁻¹a to fit inside the range of sin⁻¹. | trap: Forgetting the range: sin⁻¹x = 2sin⁻¹a has a solution only for |a| ≤ 1/√2.
  variants: L3: for which a does sin⁻¹x = 2sin⁻¹a have a solution (2003); L3: cot⁻¹√cos α − tan⁻¹√cos α = x gives sin x = tan²(α/2) (2002); L4: number of solutions of sin⁻¹x = 2tan⁻¹x on (−1, 1] (2023); L3: 3sin⁻¹x = sin⁻¹(3x − 4x³) for |x| ≤ ½
  anchor: pyq-jm-2023-04-13-s2-q30 (hard, 2023)
- **ITF27 Double-angle inverse forms outside the valid range (the π piece)** (level 3-4, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: For |x| > 1 the forms change: sin⁻¹(2x/(1 + x²)) = π − 2tan⁻¹x (x > 1), tan⁻¹(2x/(1 − x²)) = 2tan⁻¹x − π (x > 1), cos⁻¹((1 − x²)/(1 + x²)) = −2tan⁻¹x (x < 0); write the right piece before evaluating or solving. | trap: Writing 2tan⁻¹x for every x, e.g. sin⁻¹(2√3/4) taken as 2π/3 instead of π/3.
  variants: L3: value of sin⁻¹(2x/(1 + x²)) − 2tan⁻¹x at x = √3 or 3; L4: solve or count roots of an equation in sin⁻¹(2x/(1 + x²)) or tan⁻¹(2x/(1 − x²)) over all real x, case |x| > 1 included

### Sum and difference of inverse sines and inverse cosines
- **ITF10 Sum or difference of sin⁻¹/cos⁻¹ values into one inverse** (level 3, real E/M/H 0/2/0, n=2, 2019-26: 2, last 2020, imp 0.472, picture no 0%)
  idea: Combine by sin⁻¹a ± sin⁻¹b = sin⁻¹(a√(1 − b²) ± b√(1 − a²)) (or convert each to tan⁻¹) and recognise the standard angle that results. | trap: With a, b > 0 and a² + b² > 1 the sum is π − sin⁻¹(...), not sin⁻¹(...).
  variants: L3: sin⁻¹(12/13) − sin⁻¹(3/5) as one inverse (2019); L3: 2π − (sin⁻¹(4/5) + sin⁻¹(5/13) + sin⁻¹(16/65)) (2020)
  anchor: jee-hostserver001-UKJTY6DgHPShPaIPIOjgy2xukf0y124i (medium, 2020)

### Sum and difference of inverse tangents: tan⁻¹x ± tan⁻¹y
- **ITF11 π-correction when tan⁻¹/cot⁻¹ terms combine (xy > 1, cot⁻¹ of a negative)** x2 (level 4, real E/M/H 0/0/3, n=3, 2019-26: 3, last 2025, imp 1.84, picture no 0%)
  idea: The combined angle leaves the principal range when xy > 1 in tan⁻¹x + tan⁻¹y, or when cot⁻¹u with u < 0 is written as tan⁻¹(1/u), so add π and split the problem into sign cases before solving. | trap: Writing cot⁻¹u = tan⁻¹(1/u) for negative u (or dropping π when xy > 1), which keeps a false root or gives 0 instead of π.
  variants: L4: tan⁻¹(x + 1) + cot⁻¹(1/(x − 1)) = tan⁻¹(8/31): case x < 1 brings π, only x = −8 survives (2021); L4: tan⁻¹(2x/(1 − x²)) + cot⁻¹((1 − x²)/(2x)) = π/3 on (−1, 1): negative x needs the π case (2023); L4: cyclic cot⁻¹{β + (1 + β²)/(α − β)} + ... with α > β > γ: the last argument is negative, sum = π (2025); L3 ingredient: tan⁻¹1 + tan⁻¹2 + tan⁻¹3 = π because 2·3 > 1
  anchor: jee-hostserver001-m6v43aqx (hard, 2025)

### Finding a value from a given relation between inverse trigonometric terms
- **ITF12a Eliminate the angle from a two-term inverse relation** (level 4, real E/M/H 0/0/2, n=3, 2019-26: 2, last 2024, imp 0.859, picture no 0%)
  idea: Take cos (or sin) of both sides of cos⁻¹x − cos⁻¹(y/2) = α (or cos⁻¹x − sin⁻¹y = α), isolate the root term and square to get a relation free of inverse functions. | trap: Expanding cos(A − B) with the wrong sign, or ignoring the stated range of α that decides the minimum.
  variants: L4: cos⁻¹x − cos⁻¹(y/2) = α gives 4x² − 4xy cos α + y² = 4sin²α (2005, 2019); L4: cos⁻¹x − sin⁻¹y = α, minimum of x² + y² + 2xy sin α (2024)
  anchor: jee-hostserver001-lv2erz4o (hard, 2024)
- **ITF12b Three inverse angles adding to π (or π/2): angles of a triangle** (level 4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2024, imp 0.64, picture no 0%)
  idea: If sin⁻¹α + sin⁻¹β + sin⁻¹γ = π (or tan⁻¹/cos⁻¹ sums equal π or π/2), treat the three angles as A, B, C of a triangle and use the matching identity (cosine rule form, x + y + z = xyz, x² + y² + z² + 2xyz = 1, xy + yz + zx = 1). | trap: Using the identity for a sum of π when the sum is π/2 (they differ), or not seeing the cosine-rule form α² + β² − γ² = αβ.
  variants: L4: sin⁻¹α + sin⁻¹β + sin⁻¹γ = π with (α + β + γ)(α − γ + β) = 3αβ gives γ = √3/2 (2024); L3: tan⁻¹x + tan⁻¹y + tan⁻¹z = π gives x + y + z = xyz; cos⁻¹x + cos⁻¹y + cos⁻¹z = π gives x² + y² + z² + 2xyz = 1 (AIEEE classic)
  anchor: jee-hostserver001-jaoe38c1lse4tf9q (hard, 2024)

## Equations and inequalities

### Solving equations that add or subtract inverse trigonometric terms to a constant
- **ITF14 Equation from the tan⁻¹ addition formula (normal case)** x2 (level 3-4, real E/M/H 0/3/2, n=5, 2019-26: 5, last 2026, imp 3.99, picture no 0%)
  idea: Combine tan⁻¹a + tan⁻¹b = tan⁻¹((a + b)/(1 − ab)) (cot⁻¹u = tan⁻¹(1/u) for u > 0) to get an algebraic equation, then keep only roots with ab < 1 that lie in the stated set. | trap: Counting the root with ab > 1 (e.g. x = −1 in tan⁻¹2x + tan⁻¹3x = π/4), whose true angle sum is off by π, or one outside the given interval.
  variants: L3: tan⁻¹2x + tan⁻¹3x = π/4 or tan⁻¹x + tan⁻¹2x = π/4, count roots (2019, 2024); L3: cot⁻¹3 + cot⁻¹4 + cot⁻¹5 + cot⁻¹n = π/4, find n (2024); L4: tan⁻¹(1 − α) + tan⁻¹(1 − β) = π/4 with β = 1/(3α), find 6(α + β) (2026); L4: tan⁻¹4x + tan⁻¹6x = π/6 on a restricted interval, count roots (2026)
  anchor: jee-hostserver001-jaoe38c1lscmv27h (medium, 2024)
- **ITF15 Equation in sin⁻¹/cos⁻¹ terms: take sin or cos, then check every root** x2 (level 4, real E/M/H 0/0/4, n=4, 2019-26: 4, last 2025, imp 2.249, picture no 0%)
  idea: Leave one inverse alone on a side, take sin or cos of both sides (or substitute x = sin θ), solve the algebra, then test each root against the domains and against the range of both sides. | trap: Taking sin creates roots where the two sides lie in different ranges; also missing the roots x = 0, ±1.
  variants: L4: sin⁻¹(3x/5) + sin⁻¹(4x/5) = sin⁻¹x, count roots (2021); L4: cos⁻¹x − 2sin⁻¹x = cos⁻¹2x, sum of roots (2022); L4: disguised tan⁻¹: sin⁻¹((x + 1)/√(x² + 2x + 2)) − sin⁻¹(x/√(x² + 1)) = π/4 (2023); L4: cos⁻¹x = π + sin⁻¹x + sin⁻¹(2x + 1) (2025)
  anchor: jee2025-jee_main_2025_2901_s1_q23 (hard, 2025)

### Equations that force boundary values or have very limited range
- **ITF17 Equation forced to a boundary value by the domains** (level 4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2023, imp 0.84, picture no 0%)
  idea: The domains (or the extreme values) of the inverse terms leave only one or two points, so check those points instead of solving algebraically. | trap: Squaring and solving algebraically instead of seeing that x² + x + 1 ≤ 1 and x(x + 1) ≥ 0 leave only x = 0, −1.
  variants: L4: tan⁻¹√(x(x + 1)) + sin⁻¹√(x² + x + 1) = π/4, number of roots (2021); L4: sin⁻¹(x² − 6x + 10) + cos⁻¹(x² − 6x + 10) exists only at x = 3 (2023); L3: sin⁻¹x + sin⁻¹y + sin⁻¹z = 3π/2 forces x = y = z = 1 (AIEEE classic)
  anchor: jee-hostserver001-ldo7xp9f (hard, 2023)

## Domain, range and extreme values

### Domain of a function containing inverse trigonometric functions
- **ITF18 Domain: |argument| ≤ 1 for sin⁻¹/cos⁻¹, with log and root conditions** x2 (level 3-4, real E/M/H 0/4/4, n=8, 2019-26: 8, last 2026, imp 5.901, picture no 0%)
  idea: Impose −1 ≤ f(x) ≤ 1 for each sin⁻¹/cos⁻¹ term, add the log, root and denominator conditions, solve each rational inequality and intersect. | trap: Cross-multiplying a rational inequality without the sign of the denominator, or dropping one condition before intersecting.
  variants: L3: single rational or modulus argument: (|x| + 5)/(x² + 1), (x² − 4x + 2)/(x² + 3), 1/(x² − 2x − 2) (2020, 2022, 2026); L3: cos⁻¹ of a linear fraction + sin⁻¹ of a quadratic, domain [α, β] (2026); L4: sin⁻¹ + cos⁻¹ + log terms, several sets intersected (2021, 2023, 2024); L4: nested logs plus sin⁻¹|(3x − 7)/(17 − x)| (2026)
  anchor: pyq-jm-2026-01-21-s1-q17 (medium, 2026)
- **ITF19 Domain of sec⁻¹/cosec⁻¹ of an expression: |argument| ≥ 1** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2023, imp 0.512, picture no 0%)
  idea: The argument must satisfy |f(x)| ≥ 1 (the opposite of sin⁻¹/cos⁻¹) and the denominator must not vanish; solve both rational inequalities and unite. | trap: Using |f| ≤ 1 as for sin⁻¹, or keeping the point where the denominator is zero.
  variants: L4: domain of sec⁻¹(2x/(5x + 3)) as [α, β) ∪ (γ, δ] (2023); L3: domain of cosec⁻¹ of a linear fraction
  anchor: jee-hostserver001-1lgvqqyhz (hard, 2023)

### Range of a function containing inverse trigonometric functions
- **ITF20 Range or extreme values of an inverse of an expression** (level 3, real E/M/H 0/2/0, n=2, 2019-26: 2, last 2022, imp 0.737, picture no 0%)
  idea: Find the range of the inner expression on the given interval, then apply the inverse, which is increasing (sin⁻¹, tan⁻¹) or decreasing (cos⁻¹, cot⁻¹). | trap: Using the wrong range of sin x ± cos x on the interval, or not swapping max and min for decreasing cos⁻¹/cot⁻¹.
  variants: L3: tan⁻¹(sin x + cos x) on [0, π/2]; tan⁻¹(sin x − cos x) on [0, π] (2021, 2022); L3: range of cos⁻¹ or cot⁻¹ of a quadratic or rational expression; L3: range of sin⁻¹x + cos⁻¹x + tan⁻¹x on its domain
  anchor: jee-hostserver001-1l6nm2vtd (medium, 2022)

### Maximum and minimum of expressions in powers of inverse trigonometric functions
- **ITF21 Powers of complementary inverses: one-angle polynomial on its range** x2 (level 3-4, real E/M/H 0/1/2, n=3, 2019-26: 3, last 2026, imp 2.66, picture no 0%)
  idea: Put θ = sin⁻¹x (or tan⁻¹x, sec⁻¹x); the partner is π/2 − θ, so the expression is a quadratic or cubic in θ, to be optimised or solved over θ's true range. | trap: Using the full range of θ when x is restricted, or forgetting that sec⁻¹x never equals π/2.
  variants: L3: max of (sin⁻¹x)² + (cos⁻¹x)² for x in a restricted interval (2026); L4: (tan⁻¹x)³ + (cot⁻¹x)³ = kπ³, range of k (2022); L4: 16((sec⁻¹x)² + (cosec⁻¹x)²), max + min with the gap at θ = π/2 (2025); L3: solve (tan⁻¹x)² + (cot⁻¹x)² = 5π²/8 for x
  anchor: jee-hostserver001-m6qvbtij (hard, 2025)

### Greatest integer function inside inverse trigonometric functions
- **ITF22 Greatest integer inside an inverse: the argument takes only integer values** x2 (level 2-4, real E/M/H 1/0/2, n=3, 2019-26: 3, last 2025, imp 1.737, picture no 0%)
  idea: [·] is an integer, so inside sin⁻¹/cos⁻¹ only −1, 0, 1 are allowed (inside sec⁻¹ any integer with |n| ≥ 1); turn this into intervals of x and work case by case. | trap: Treating [x² + ⅓] as continuous, or forgetting that [t − 1] = [t] − 1.
  variants: L2: domain of sec⁻¹(2[x] + 1) is all reals (2025); L4: domain of sin⁻¹[2x² − 3] with a log condition (2022); L4: number of solutions of sin⁻¹[x² + ⅓] + cos⁻¹[x² − ⅔] = x² by cases (2021)
  anchor: jee-hostserver001-1l6kib0jf (hard, 2022)

## Series and sums

### Sum of inverse tangent series by telescoping
- **ITF23 Telescoping tan⁻¹/cot⁻¹ series** x2 (level 3-4, real E/M/H 0/1/7, n=8, 2019-26: 8, last 2026, imp 4.196, picture no 0%)
  idea: Write each term as tan⁻¹((b − a)/(1 + ab)) = tan⁻¹b − tan⁻¹a with consecutive a, b (scaling the fraction first when needed), so the sum collapses to the last minus the first term. | trap: Not scaling: 1/(2n²) = 2/(1 + (2n − 1)(2n + 1)) and 4/(4n² + 3) = 1/(1 + (n − ½)(n + ½)); and tan⁻¹(n + 1) → π/2 for the infinite sum.
  variants: L3: geometric difference tan⁻¹(2^(p−1)/(1 + 2^(2p−1))) (2026); L4: visible 1 + n(n + 1): Σtan⁻¹(1/(1 + n + n²)), tan⁻¹(1/3) + tan⁻¹(1/7) + ..., cot⁻¹(1 + 2 + 4 + ... + 2n) (2019, 2020, 2022); L4: scaled form: cot⁻¹2 + cot⁻¹8 + cot⁻¹18 + ..., Σtan⁻¹(1/(2r²)) (2021); L4: infinite sum: lim Σtan⁻¹(1/(r² + 3r + 3)), Σcot⁻¹((4n² + 3)/4) (2022, 2025)
  anchor: jee-hostserver001-m9fnusnf (hard, 2025)

### Infinite series and sequences linked with inverse trigonometric functions
- **ITF25 Power series that sums to a log** (level 4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2021, imp 0.328, picture no 0%) OUT OF SYLLABUS: Needs the ln(1 + x) power series, which is not in the NTA JEE Main 2024+ syllabus (sequences and series lists AP, GP, AGP and special sums only). Its inverse-trig step, tan⁻¹a + tan⁻¹b = π/4 giving (1 + a)(1 + b) = 2, is tested by ITF14.
  idea: tan⁻¹a+tan⁻¹b=π/4 gives (1+a)(1+b)=2, and the alternating power series is ln((1+a)(1+b)) | trap: Not linking the series to ln(1+x)
  variants: Σ(−1)^(k+1)(aᵏ+bᵏ)/k from tan⁻¹a+tan⁻¹b=π/4

## Equations and inequalities

### Inequalities involving inverse trigonometric functions
- **ITF26 Inequality in an inverse function** (level 3-4, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: Treat the inverse as a variable t in its range, solve the inequality in t (often a quadratic), cut it to the range, then map back to x using whether the inverse is increasing or decreasing. | trap: Not reversing the inequality for decreasing cos⁻¹/cot⁻¹, or keeping t-values outside the range ((cot⁻¹x)² − 7cot⁻¹x + 10 > 0: t > 5 is impossible, so only x > cot 2).
  variants: L3: (cot⁻¹x)² − 7cot⁻¹x + 10 > 0; L3: sin⁻¹x > cos⁻¹x exactly when x > 1/√2; L4: largest θ-interval in (0, 2π) with sin⁻¹(sin θ) − cos⁻¹(sin θ) > 0 (2023, first part of Q051)

## Ranked by importance

1. ITF18 Domain: |argument| ≤ 1 for sin⁻¹/cos⁻¹, with log and root conditions (5.901)
2. ITF23 Telescoping tan⁻¹/cot⁻¹ series (4.196)
3. ITF06 Trig ratio of a sum, difference or multiple of numeric inverse angles (4.152)
4. ITF14 Equation from the tan⁻¹ addition formula (normal case) (3.99)
5. ITF07 Trig of an inverse of a variable (convert one inverse into another) (3.184)
6. ITF21 Powers of complementary inverses: one-angle polynomial on its range (2.66)
7. ITF08 Half-angle (or quarter-angle) of an inverse angle (2.397)
8. ITF05 Radical argument turned into a half-angle by substitution (2.25)
9. ITF15 Equation in sin⁻¹/cos⁻¹ terms: take sin or cos, then check every root (2.249)
10. ITF16 Complementary sum π/2 fixes each inverse angle (2.129)
11. ITF03 sin⁻¹(sin x), cos⁻¹(cos x), tan⁻¹(tan x) with x outside the branch (2.099)
12. ITF04 a cos x + b sin x (R-form) inside an inverse, then fix the branch (2.0)
13. ITF11 π-correction when tan⁻¹/cot⁻¹ terms combine (xy > 1, cot⁻¹ of a negative) (1.84)
14. ITF22 Greatest integer inside an inverse: the argument takes only integer values (1.737)
15. ITF01 Principal value of an inverse at a standard-angle argument (0.922)
16. ITF12a Eliminate the angle from a two-term inverse relation (0.859)
17. ITF17 Equation forced to a boundary value by the domains (0.84)
18. ITF20 Range or extreme values of an inverse of an expression (0.737)
19. ITF12b Three inverse angles adding to π (or π/2): angles of a triangle (0.64)
20. ITF09 Double-angle inverse forms inside their valid range (0.523)
21. ITF19 Domain of sec⁻¹/cosec⁻¹ of an expression: |argument| ≥ 1 (0.512)
22. ITF10 Sum or difference of sin⁻¹/cos⁻¹ values into one inverse (0.472)
23. ITF26 Inequality in an inverse function (0)
24. ITF27 Double-angle inverse forms outside the valid range (the π piece) (0)
