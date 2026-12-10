# Trigonometric Functions (Mathematics): type map, 31 types

Real JEE Main 2019-26: 101 questions, easy/medium/hard 3/39/58 %, pictures 0%. Anchors (29 types): 3/38/59 %. In scope 31 types, 11 asked twice -> 42 questions if every type is asked; pictures: yes 0 types, depends 0.

Reviewer verdict: major fixes. Splits: TF05 (homogenise to a perfect square vs substitute sin x = cos²x), TF06 (hidden expansion vs a sin + b cos with standard coefficients: Q089, Q096), TF27 (parameter = range vs equality forced by bounds). Merged TF22 into TF20 (same idea, reverse count). TF16 widened to telescoping sums (Q103, Q104 placed); moves: Q059 to TF13, Q005 to TF03, Q056 to TF27a. Added AM-GM minimum (JEE Main 2020 from memory) and fixed-sum conditional identities (syllabus; may overlap properties-of-triangles). Trig equations are not named in the 2024 NTA syllabus text but asked every year 2024-26, so kept in scope (unsure). Period/graphs left to relations-and-functions; radian measure not added (never asked). No question draws a figure. Teacher: check TF20 breadth.

Level = band 1-4 by the level rule; real E/M/H = Bhokal difficulty of the type's real questions (easy 1-2, medium 3, hard 4-5). Picture: yes = draw it; depends = only when the set-up must be seen; no = words. x2 = ask twice in a chapter test.

## Angles and trigonometric ratios

### Finding all ratios from one given ratio
- **TF01 All ratios from one ratio with quadrant sign** (level 1, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2024, imp 0.64, picture no 0%)
  idea: From one ratio and the quadrant, get every other ratio with the correct sign | trap: Taking cos x or tan x with the wrong sign in the given quadrant (in Q3 sin and cos are negative, tan positive)
  variants: one ratio and its quadrant given, evaluate a combination of the others (level 1)
  anchor: jee-hostserver001-lv5grwfx (easy, 2024)

### Values at standard angles and allied angles
- **TF02 Allied-angle reduction and pairing of standard angles** (level 1-2, real E/M/H 0/2/0, n=2, 2019-26: 2, last 2023, imp 0.84, picture no 0%)
  idea: Reduce every angle to an acute one with allied-angle rules (sign by quadrant) and pair terms such as tan θ with cot θ or sin θ with sin(π−θ) so they cancel or multiply to standard values. | trap: Sign slip in the allied angle (tan 105° = −cot 15°, tan 195° = +tan 15°) or missing that sin(5π/8) = sin(3π/8).
  variants: sum of tan/cot of allied angles reduced to tan 15° = 2 − √3; product of sines at kπ/8 paired as sin θ sin(π−θ), then sin θ cos θ = ½ sin 2θ
  anchor: jee-hostserver001-1ldr7eiav (medium, 2023)

## Fundamental identities

### Proving and simplifying with fundamental identities
- **TF03 Reduce sin/cos power expressions to a constant with sin² + cos² = 1** x2 (level 2-4, real E/M/H 0/2/2, n=5, 2019-26: 4, last 2026, imp 2.431, picture no 0%)
  idea: Rewrite powers like sin⁴+cos⁴, sin⁶+cos⁶, (cos−sin)⁴ or cos⁸−sin⁸ through sin²+cos²=1 (and a GP sum where given) until the expression is a constant or a simple function of sin 2θ. | trap: Forgetting points the question removes (cos 2θ = 0, tan²θ = 1) when reading off the value set, or the sign of cos θ − sin θ on the interval.
  variants: f₄ − f₆ with fₖ = (sinᵏx + cosᵏx)/k is a constant (level 2); 3(cos θ − sin θ)⁴ + 6(sin θ + cos θ)² + 4 sin⁶θ reduces to one term; infinite GPs in tan²θ and cos²θ give a cos²/cosec² relation; hard: identity collapses a trig fraction to a constant, then an algebraic equation (2024) or an integer value set with excluded points (2026 cos⁸ − sin⁸)
  anchor: pyq-jm-2026-04-02-s2-q13 (hard, 2026)

### Relations between sinθ and cosθ: powers and elimination of a parameter
- **TF04 Square a given sin x + cos x (or log sin + log cos) to get sin x cos x** (level 2, real E/M/H 0/1/0, n=2, 2019-26: 1, last 2021, imp 0.339, picture no 0%)
  idea: Square the given sum (or use log laws on log sin x + log cos x) to get sin x cos x, then build the asked ratio and keep the root that fits the interval. | trap: Keeping both roots for tan x: with sin x + cos x = ½ on (0, π), x is obtuse, so tan x < 0 and |tan x| > 1.
  variants: sin x + cos x = k on an interval, find tan x; log₁₀ sin x + log₁₀ cos x = −1 with log₁₀(sin x + cos x) given
  anchor: jee-hostserver001-mS2BpguXsYP3SeqGbW1kmhz5a04 (medium, 2021)
- **TF05a Homogenise a sin⁴θ + b cos⁴θ = c into a perfect square to get tan²θ** (level 3-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2025, imp 1.328, picture no 0%)
  idea: Write c = c(sin²θ + cos²θ)² so the relation becomes a perfect square (e.g. (3 sin²θ − 2 cos²θ)² = 0), giving tan²θ, then evaluate the sec/cosec powers asked. | trap: Expanding without homogenising gives a messy quadratic; swapping which of sin², cos² is 2/5 when the coefficients 10 and 15 are swapped.
  variants: 15 sin⁴α + 10 cos⁴α = 6, then 27 sec⁶α + 8 cosec⁶α; hard: coefficients swapped and a ratio with sec⁸θ asked (2025)
  anchor: jee-hostserver001-m9ghxllg (hard, 2025)
- **TF05b Use a given relation (sin x + sin²x = 1) to collapse a power expression** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2025, imp 1.0, picture no 0%)
  idea: Rewrite the relation as sin x = cos²x (so tan²x = sin x too) and group the asked powers into a binomial square or cube that equals 1. | trap: Trying to find x instead of substituting; missing the 1, 3, 3, 1 (or 1, 2, 1) coefficient pattern.
  variants: cos⁸x + 2 cos⁶x + cos⁴x from sin x + sin²x = 1 (square pattern); hard: cos and tan powers 12, 10, 8, 6 with coefficients 1, 3, 3, 1 (2025)
  anchor: jee2025-jee_main_2025_2901_s2_q15 (hard, 2025)

## Compound angles

### Sum and difference formulae for sin, cos and tan
- **TF06a Spot a hidden sum/difference expansion and collapse it** x2 (level 2-4, real E/M/H 0/2/4, n=6, 2019-26: 6, last 2026, imp 5.718, picture no 0%)
  idea: Recognise sin A cos B ± cos A sin B, cos A cos B ∓ sin A sin B or tan A ± tan B = sin(A ± B)/(cos A cos B) inside the expression and collapse it to one angle (or to a ratio like tan α : tan β). | trap: Expanding with the given values instead of collapsing; after collapsing to sin(θ/2) + cos(θ/2), taking the wrong sign for the half angle's quadrant.
  variants: 3 sin(α+β) = 2 sin(α−β) gives tan α = k tan β (level 2); cot A cot B − 1 = cos(A+B)/(sin A sin B) for an exact value; tan values in AP: tan A + tan B = sin(A+B)/(cos A cos B); hard: sin pθ(cos qθ + sin qθ) + cos pθ(cos qθ − sin qθ) collapses to sin + cos of a half angle, sign from the quadrant (2026); hard: tan(A−B)/tan A + sin²C/sin²A = 1 gives tan²C = tan A tan B (2026)
  anchor: pyq-jm-2026-01-23-s2-q15 (hard, 2026)
- **TF06b Combine a sin x + b cos x with standard coefficients into one ratio for an exact value** (level 2-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2026, imp 2.5, picture no 0%)
  idea: Take a common denominator and write numerators like cos x − √3 sin x as 2 cos(x + 60°) (R-form with a standard angle), so with sin x cos x = ½ sin 2x the expression collapses to a number. | trap: Wrong standard angle or sign (cos 10° − √3 sin 10° = 2 sin 20°, not 2 sin 40°); forgetting the ½ in sin x cos x = ½ sin 2x.
  variants: cosec 10° − √3 sec 10° = 4 (level 2, 2026); hard: (√3 cosec 20° − sec 20°) divided by cos 20° cos 40° cos 60° cos 80° adds a cosine product (2026)
  anchor: pyq-jm-2026-01-24-s1-q02 (hard, 2026)

### Finding a sum or difference of angles from given ratios
- **TF07 Find tan(A ± B) or identify A + B from given ratios** x2 (level 2-4, real E/M/H 0/3/3, n=6, 2019-26: 6, last 2026, imp 4.021, picture no 0%)
  idea: Get the missing ratio of each angle with the quadrant sign, then apply the compound formula (e.g. 2α = (α+β) + (α−β)) or show tan(A+B) equals a given tan C. | trap: Wrong sign of a derived ratio (sec β < 0 puts β in Q2), or naming A + B without checking its quadrant.
  variants: tan 2α from cos(α+β) and sin(α−β) with signs from the ranges; ratios given in disguise (√2 sin α/√(1+cos 2α)), then tan(α + 2β); tan A, tan B roots of a quadratic, then sin² of the half-sum; hard: algebraic tan values whose sum formula simplifies to tan C, or a surd answer to match to r, s (2024, 2026)
  anchor: pyq-jm-2026-01-22-s2-q23 (hard, 2026)

### Product forms sin(A+B)sin(A−B) and cos²A − sin²B
- **TF08 Difference of squares: sin²A − sin²B = sin(A+B) sin(A−B), cos²A − sin²B = cos(A+B) cos(A−B)** (level 2-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2026, imp 1.46, picture no 0%)
  idea: Spot a difference of squares of sines/cosines and replace it by the product form, so the expression becomes a constant or a ratio of standard values. | trap: Expanding by brute force, or mixing the two forms (cos²A − sin²B is a cos product, sin²A − sin²B a sin product).
  variants: sin x sin(x+2) − sin²(x+1) is a constant: a horizontal line (level 2-3); hard: (cos²48° − sin²12°)/(sin²24° − sin²6°) reduces to cos 36°/sin 18° (2026)
  anchor: pyq-jm-2026-01-22-s1-q24 (hard, 2026)

## Multiple and submultiple angles

### Double angle formulae and expressions in tanθ
- **TF09 Multiple-angle forms to reduce powers and evaluate** (level 2-4, real E/M/H 0/2/1, n=3, 2019-26: 3, last 2021, imp 0.852, picture no 0%)
  idea: Replace sin², cos², cos³ by double/triple-angle forms (or get sin 2θ from a given sum) so the expression becomes multiple angles of one known value. | trap: Choosing the wrong form of cos 2θ or of cos³θ = (cos 3θ + 3 cos θ)/4; wrong sign of sin 2θ from the given sum.
  variants: cos³(π/8) cos(3π/8) + sin³(π/8) sin(3π/8) by power reduction; differences of sin² at π/16 and π/8 compared; hard: sin θ + cos θ = ½, then sin 2θ, cos 4θ, sin 6θ in a chain
  anchor: jee-hostserver001-7j1f4iHiihhSRLgPEH7k9k2k5itrr6k (medium, 2020)

### Half-angle formulae and choosing the sign by quadrant
- **TF10 Half-angle formulae and sign by quadrant** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2021, imp 0.328, picture no 0%)
  idea: Apply half-angle repeatedly with sign taken from the quadrant | trap: Wrong sign of the half-angle ratio for its quadrant, or leaving √(2+√3) unsimplified instead of (√6+√2)/2.
  variants: cot(π/24) or tan 7.5° by repeated half angles; sin(x/2) + cos(x/2) = ±√(1 + sin x) with the sign from the quadrant of x/2
  anchor: jee-hostserver001-1krzm14od (medium, 2021)

### Triple angle formulae and the product sinθ sin(60°−θ) sin(60°+θ)
- **TF11 Triple angle and the 60° product sin θ sin(60°−θ) sin(60°+θ) = ¼ sin 3θ** x2 (level 1-4, real E/M/H 1/2/3, n=6, 2019-26: 6, last 2026, imp 3.919, picture no 0%)
  idea: Group the angles as θ, 60°−θ, 60°+θ (or use the triple-angle formula) so a product of three ratios becomes ¼ of the ratio of 3θ. | trap: Not spotting the 60° grouping (sin 10° sin 50° sin 70° = ¼ sin 30°); in a range question, forgetting the extra factors such as sin 3x cos 6x.
  variants: direct: 16 sin 20° sin 40° sin 80° (level 1); a fourth factor or a square to split first (sin²10° sin 20° sin 40° sin 50° sin 70°); cos θ cos(60°−θ) cos(60°+θ) = ¼ cos 3θ inside a range or an inequality, then where cos 3θ is maximum; tan θ tan(60°−θ) tan(60°+θ) = tan 3θ; hard: product in radians (π/18, 5π/18, 7π/18) feeding a second evaluation (2026)
  anchor: pyq-jm-2026-04-02-s1-q11 (hard, 2026)

### Exact values of sin 18°, cos 36° and related angles
- **TF12 Exact values of 18°, 36°, 54°, 72° (and tan 9°-type pairings)** x2 (level 2-4, real E/M/H 0/2/2, n=4, 2019-26: 4, last 2024, imp 1.971, picture no 0%)
  idea: Reduce the expression to sin 18° = (√5−1)/4 and cos 36° = (√5+1)/4 (often after tan θ + cot θ = 2 cosec 2θ or a sum-to-product step), then simplify the surd. | trap: Swapping sin 18° and cos 36°; not pairing tan 9° with tan 81° = cot 9° before using tan θ + cot θ = 2/sin 2θ.
  variants: sin 36° as a root of a given polynomial; ratio of combinations of cos 36° and sin 18° rationalised to (a√5 − b)/c; hard: 2 sin 12° − sin 72° by sum-to-product down to sin 18°; hard: tan 9° − tan 27° − tan 63° + tan 81° = 4
  anchor: jee-hostserver001-lv3ve3z9 (medium, 2024)

### Products of cosines with doubling angles
- **TF13 Telescoping products along a doubling or tripling angle chain** (level 2-4, real E/M/H 0/1/2, n=3, 2019-26: 3, last 2023, imp 1.434, picture no 0%)
  idea: Multiply by sin θ and use sin 2x = 2 sin x cos x repeatedly (or write 4cos²x − 1 = sin 3x/sin x) so the product telescopes, noting that the last angle wraps to π ± the first. | trap: Missing the wrap-around (sin(32π/33) = sin(π/33)), or not turning sines at odd multiples of π/22 into cosines of a doubling chain first.
  variants: cos A cos 2A cos 4A … with A = π/(2ⁿ+1) (level 2-3); hard: sines at odd multiples of π/22 turned into a cosine doubling chain; hard: product of (4cos²θ − 1) over 9°, 27°, 81°, 243° telescoping by tripling
  anchor: jee-hostserver001-1lgylyp94 (hard, 2023)

## Transformation formulae, series and conditional identities

### Sum to product and product to sum formulae
- **TF14 Product-to-sum and sum-to-product evaluation** (level 2, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2019, imp 0.21, picture no 0%)
  idea: Turn squares and products into sums with half-angle and product-to-sum forms, then pair the sums with sum-to-product until only standard values remain. | trap: Not converting cos²A to (1 + cos 2A)/2 first, or a sign slip in cos C − cos D.
  variants: cos²10° − cos 10° cos 50° + cos²50° = 3/4; sums like cos 20° + cos 100° + cos 140° = 0 by pairing
  anchor: jee-hostserver001-96UfPZHX8yI3nr1Mzp18hoxe66ijvwpjdul (medium, 2019)

### Relations from given sums of sines and cosines of angles
- **TF15 Given sum of sines and cosines** (level 2-3, real E/M/H 0/2/0, n=2, 2019-26: 0, last 2009, imp 0.03, picture no 0%)
  idea: Square and add, or divide, the given sums of sines and cosines to get the angle relation or half-angle ratio | trap: Wrong sign of cos((α−β)/2) for the given range of α − β; not seeing that the cos-sum condition means both sums are zero.
  variants: sin a+sin b, cos a+cos b given, find cos((a-b)/2); A and B statements with three angles
  anchor: jee-hostserver001-hd48oCskZmQcbGFf (medium, 2009)

### Summation of sine and cosine series with angles in AP
- **TF16 Telescoping trig sums (angles in AP, or tan/cot differences along a chain)** x2 (level 2-4, real E/M/H 0/1/3, n=4, 2019-26: 4, last 2026, imp 3.91, picture no 0%)
  idea: Rewrite each term as a difference of one function at consecutive angles (multiply by 2 sin(d/2) for sines/cosines in AP, or use cot A − cot B = sin(B−A)/(sin A sin B), tan 3x − tan x = 2 sin x/cos 3x, cot x − tan x = 2 cot 2x) so the sum telescopes. | trap: Dropping the factor 1/sin d (or ½) that the identity creates, or missing the wrap-around of the last angle.
  variants: cos(2π/7) + cos(4π/7) + cos(6π/7) = −½ (AP sum, level 2); Σ 1/(sin a sin(a+d)) by cot differences; hard: sin x/cos 3x over 3°, 9°, 27° telescoping to (tan 81° − tan 3°)/2 (2026); hard: sums of tan² and cot² over θₖ = 2ᵏ⁻¹π/(2ⁿ+1) using cot x − tan x = 2 cot 2x (2026)
  anchor: pyq-jm-2026-04-04-s1-q23 (hard, 2026)

## Domain, range, graphs and extreme values

### Maximum and minimum of a sinθ + b cosθ
- **TF17 Max/min of a sin θ + b cos θ + c by R-form** (level 2-3, real E/M/H 0/2/0, n=2, 2019-26: 2, last 2026, imp 1.46, picture no 0%)
  idea: Expand shifted terms (or reduce sin², sin cos, cos² by double angles) to a sin φ + b cos φ + c and use the range c ± √(a² + b²). | trap: Combining shifted terms wrongly, or losing the halves in cos²θ = (1 + cos 2θ)/2 and the constant c.
  variants: 3 cos θ + 5 sin(θ − π/6); a cos²θ + b sin θ cos θ + c sin²θ + d through double angles (2026)
  anchor: pyq-jm-2026-01-23-s2-q06 (medium, 2026)

### Maximum and minimum of other trigonometric expressions
- **TF18 Range of a trig expression as a quadratic in one function** (level 2-3, real E/M/H 0/1/0, n=3, 2019-26: 1, last 2026, imp 1.393, picture no 0%)
  idea: Write the expression as a quadratic in t = sin²x (or cos x, sin²2x) and find its extremes on the allowed interval of t, not at the vertex blindly. | trap: Using the vertex when it lies outside t ∈ [0, 1]; missing allied-angle reductions like sin(7π/2 − θ) = −cos θ.
  variants: bounds of sin²x + cos⁴x; 4 + ½ sin²2x − 2cos⁴x: M − m; allied angles, then sin⁴ + cos⁴ and sin⁶ + cos⁶ reduced to sin²2θ (2026)
  anchor: pyq-jm-2026-01-23-s1-q04 (medium, 2026)
- **TF28 Minimum of trig terms by AM-GM** (level 2-3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: For positive terms with a fixed product (tan²θ and cot²θ, 2^(sin x) and 2^(cos x)), use AM ≥ GM and check that the equality case can actually happen. | trap: Using AM-GM when equality is impossible or a term can be negative (tan x < 0), giving a minimum that is never reached.
  variants: a tan²θ + b cot²θ ≥ 2√(ab); 2^(sin x) + 2^(cos x) ≥ 2·2^((sin x + cos x)/2), then the minimum of sin x + cos x

## Trigonometric equations and inequalities

### Equations of the form a sinθ + b cosθ = c
- **TF19 Solve a sin θ + b cos θ = c for the root in an interval** (level 2-4, real E/M/H 0/1/2, n=3, 2019-26: 3, last 2026, imp 2.53, picture no 0%)
  idea: Solve by the tan(θ/2) substitution or the R-form, then keep only the root(s) in the given interval. | trap: Extraneous root from squaring, or picking the root outside the interval.
  variants: 4 cos θ + 5 sin θ = 1: tan α for α in (−π/2, π/2); 4 cos θ − 3 sin θ = 1 on [0, π/4]: cos θ; cos θ + 1 = √3 sin θ: sum of all roots in (−2π, 2π) (2026)
  anchor: jee-hostserver001-jaoe38c1lseydb0d (hard, 2024)

### Equations reducible to a quadratic in one function
- **TF20 Reduce to a polynomial in one trig function, then count or sum roots in an interval** x2 (level 2-4, real E/M/H 0/4/10, n=15, 2019-26: 14, last 2026, imp 9.654, picture no 0%)
  idea: Use identities to rewrite the equation as a quadratic (or linear) equation in one function, reject roots outside its range, then list the solutions per period in the given interval. | trap: Keeping a root like sin x = 2 or sec x = −½; miscounting at the end points of an odd interval like [−7π/6, 4π/3] or (0, 10).
  variants: plain quadratic in sin, cos, sec or cosec with surd coefficients: count roots in an odd interval; hidden quadratic after a sin⁴ + cos⁴ or cos 2x reduction, then the sum of roots; system of two equations: common roots only; reverse: least n for exactly k solutions in [0, nπ/2]; hard: interval in radians like (0, 10), or f′(θ) set equal to a value after reduction
  anchor: pyq-jm-2026-01-23-s1-q02 (hard, 2026)

### Equations solved by factorising or by transformation formulae
- **TF21 Collapse an equation with transformation or compound formulas, then count roots** x2 (level 2-4, real E/M/H 0/2/6, n=8, 2019-26: 8, last 2026, imp 5.384, picture no 0%)
  idea: Use sum-to-product, product-to-sum or the tan addition formula to turn the equation into factors or one standard equation (cos A = cos B, tan 3θ = k, cos 3x = ½), then solve each part in the interval. | trap: Cancelling a common factor and losing its roots; forgetting excluded points where tan or sec is undefined.
  variants: sin x + sin 2x + sin 3x + sin 4x = 0 by pairing (level 2); products of cosines turned into cos A = cos B, then the general solution; tan θ + tan 2θ = k(1 − tan θ tan 2θ) gives tan 3θ = k, with excluded points; factor out tan θ or cos x and check the domain; hard: tan(x + 100°) = tan(x + 50°) tan x tan(x − 50°) by componendo-dividendo (2026)
  anchor: pyq-jm-2026-01-24-s2-q21 (hard, 2026)

### Equations with logarithm, exponential, modulus or restricted domain
- **TF23 Exponential trig equations: link the exponents with sin² + cos² = 1** x2 (level 2-4, real E/M/H 0/3/3, n=6, 2019-26: 6, last 2024, imp 2.545, picture no 0%)
  idea: Put t = a^(sin²x) (or e^(sin x), 2^(cot²x)) so the other term becomes a/t, solve the quadratic in t, then go back and count the roots. | trap: Not using sin² + cos² = 1 (or sec² = 1 + tan²) to tie the exponents; keeping a t that needs sin x outside [−1, 1].
  variants: 81^(sin²x) + 81^(cos²x) = 30; 32^(tan²x) + 32^(sec²x) = 81; e^(sin x) − 2e^(−sin x) = 2 has no solution; hard: the exponent is an infinite GP in cos²x, or a follow-up sum over the roots
  anchor: jee-hostserver001-jaoe38c1lsd4e0v7 (medium, 2024)
- **TF24 Modulus trig equations: split by sign** (level 2-4, real E/M/H 0/1/2, n=3, 2019-26: 3, last 2022, imp 1.065, picture no 0%)
  idea: Split the modulus by the sign of its inside on each part of the interval, solve each case, and keep only roots where that sign condition and the domain hold. | trap: Accepting a root where the case's sign condition fails, or where cot or tan is undefined.
  variants: |cos x| = sin x over [−4π, 4π] (level 2); |cot x| = cot x + cosec x; hard: cos x/(1 + sin x) = |tan 2x| with excluded points, sum of roots
  anchor: pyq-jm-2021-03-18-s1-q90 (hard, 2021)

### Trigonometric inequalities
- **TF25 Trigonometric inequalities** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2021, imp 0.328, picture no 0%)
  idea: Factor the expression (sin 2θ + tan 2θ = tan 2θ(1 + cos 2θ)) and read its sign on each sub-interval, leaving out points where it is undefined. | trap: Forgetting where tan 2θ is undefined or changes sign; checking only one quadrant.
  variants: sin 2θ + tan 2θ > 0 on [0, 2π]; sign of a product of trig factors over an interval
  anchor: pyq-jm-2021-02-25-s1-mat-12 (medium, 2021)

### Mixed trigonometric and algebraic equations: graphical counting
- **TF26 Mixed trig-algebraic equations by graphs** x2 (level 3-4, real E/M/H 0/0/4, n=4, 2019-26: 4, last 2025, imp 2.377, picture no 0%)
  idea: Rewrite as trig function = algebraic function (or factor a quadratic in sin x whose coefficients contain x) and count intersections of the two graphs, using monotonicity and the asymptotes of tan. | trap: Missing a tan branch between asymptotes, or the boundary points of the interval.
  variants: x + 2 tan x = π/2 or 2x + 3 tan x = π: a line against tan branches; 2θ − cos²θ + √2 = 0: monotonic, one root; hard: a quadratic in sin x with x in the coefficients factors to sin x = (x − 1)²
  anchor: jee-hostserver001-m9fnuqmq (hard, 2025)

### Existence of solutions: bounds and parameter conditions
- **TF27a Parameter values for which a trig equation has a solution (parameter = range)** x2 (level 1-4, real E/M/H 1/2/4, n=7, 2019-26: 7, last 2026, imp 4.882, picture no 0%)
  idea: Isolate the parameter as p = f(x) (or factor the quadratic in sin x), find the range of f on the domain, and the equation is solvable exactly for p in that range; for integer p, list the values and solve each. | trap: Taking the vertex of the quadratic when it lies outside [−1, 1]; wrong end points; forgetting that p ∈ ℤ leaves only a few values.
  variants: 3 sin x + 4 cos x = k + 1: integer k (level 1); cos⁴θ + sin⁴θ + λ = 0 or cos²2x − 2 sin⁴x − 2 cos²x = λ: interval of λ; cos 2x + a sin x = 2a − 7: factor to sin x = (a − 4)/2; integer a inside the range, then count the roots (2026); hard: a quadratic in x with trig coefficients has real roots: discriminant ≥ 0 gives a range of sin²2θ
  anchor: pyq-jm-2026-04-02-s1-q12 (hard, 2026)
- **TF27b Equality forced by bounds (every term at its extreme)** (level 2-4, real E/M/H 0/1/2, n=3, 2019-26: 3, last 2024, imp 1.295, picture no 0%)
  idea: Show one side can never pass the other except when every term sits at its maximum or minimum (or a sum of squares is zero), so the equation holds only there or never. | trap: Trying to solve algebraically; for sin⁷x + cos⁷x = 1 missing that both (1, 0) and (0, 1) work; completing the square wrongly.
  variants: cos x + cos y − cos(x+y) = 3/2 forces x = y = π/3 (sum of squares = 0); sinⁿx + cosⁿx = 1 for n > 2 only where sin x or cos x is 0; cubic in cos x whose maximum on [−1, 1] is below the constant: no solution; AM-GM equality: sin⁴α + 4 cos⁴β + 2 = 4√2 sin α cos β (JEE Main 2019)
  anchor: jee-hostserver001-BsuLEX4QMoaT0JZXqP1klt7sbsa (hard, 2021)

## Transformation formulae, series and conditional identities

### Conditional identities for a fixed angle sum
- **TF29 Conditional identities for a fixed angle sum** (level 2-3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: When the angles have a fixed sum, use tan(A+B+C) or tan(A+B) of that sum to get identities like tan A + tan B + tan C = tan A tan B tan C (A+B+C = π) or (1 + tan A)(1 + tan B) = 2 (A+B = π/4), and apply them. | trap: Using the A+B+C = π identity for a different sum, or dropping a sign when A + B = 3π/4 or 5π/4.
  variants: (1 + tan A)(1 + tan B) = 2 for A + B = 45°, products like (1 + tan 1°)…(1 + tan 44°); tan A + tan B + tan C = tan A tan B tan C and cot A cot B + cot B cot C + cot C cot A = 1; A = B + C form: tan 70° = tan 20° + 2 tan 50°

## Ranked by importance

1. TF20 Reduce to a polynomial in one trig function, then count or sum roots in an interval (9.654)
2. TF06a Spot a hidden sum/difference expansion and collapse it (5.718)
3. TF21 Collapse an equation with transformation or compound formulas, then count roots (5.384)
4. TF27a Parameter values for which a trig equation has a solution (parameter = range) (4.882)
5. TF07 Find tan(A ± B) or identify A + B from given ratios (4.021)
6. TF11 Triple angle and the 60° product sin θ sin(60°−θ) sin(60°+θ) = ¼ sin 3θ (3.919)
7. TF16 Telescoping trig sums (angles in AP, or tan/cot differences along a chain) (3.91)
8. TF23 Exponential trig equations: link the exponents with sin² + cos² = 1 (2.545)
9. TF19 Solve a sin θ + b cos θ = c for the root in an interval (2.53)
10. TF06b Combine a sin x + b cos x with standard coefficients into one ratio for an exact value (2.5)
11. TF03 Reduce sin/cos power expressions to a constant with sin² + cos² = 1 (2.431)
12. TF26 Mixed trig-algebraic equations by graphs (2.377)
13. TF12 Exact values of 18°, 36°, 54°, 72° (and tan 9°-type pairings) (1.971)
14. TF08 Difference of squares: sin²A − sin²B = sin(A+B) sin(A−B), cos²A − sin²B = cos(A+B) cos(A−B) (1.46)
15. TF17 Max/min of a sin θ + b cos θ + c by R-form (1.46)
16. TF13 Telescoping products along a doubling or tripling angle chain (1.434)
17. TF18 Range of a trig expression as a quadratic in one function (1.393)
18. TF05a Homogenise a sin⁴θ + b cos⁴θ = c into a perfect square to get tan²θ (1.328)
19. TF27b Equality forced by bounds (every term at its extreme) (1.295)
20. TF24 Modulus trig equations: split by sign (1.065)
21. TF05b Use a given relation (sin x + sin²x = 1) to collapse a power expression (1.0)
22. TF09 Multiple-angle forms to reduce powers and evaluate (0.852)
23. TF02 Allied-angle reduction and pairing of standard angles (0.84)
24. TF01 All ratios from one ratio with quadrant sign (0.64)
25. TF04 Square a given sin x + cos x (or log sin + log cos) to get sin x cos x (0.339)
26. TF10 Half-angle formulae and sign by quadrant (0.328)
27. TF25 Trigonometric inequalities (0.328)
28. TF14 Product-to-sum and sum-to-product evaluation (0.21)
29. TF15 Given sum of sines and cosines (0.03)
30. TF28 Minimum of trig terms by AM-GM (0)
31. TF29 Conditional identities for a fixed angle sum (0)
