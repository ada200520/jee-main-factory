# Continuity and Differentiability (Mathematics): type map, 52 types

Real JEE Main 2019-26: 157 questions, easy/medium/hard 4/36/60 %, pictures 0%. Anchors (49 types): 4/35/61 %. In scope 50 types, 5 asked twice -> 55 questions if every type is asked; pictures: yes 0 types, depends 0.

Reviewer verdict: major fixes. Six splits (normal rule vs named exception in CD13, CD19, CD27; different ideas in CD06, CD25, CD38), CD15+CD16 merged, parametric second derivatives moved from CD34 to CD32, five misplaced questions moved (Q103, Q081, Q155, Q095, Q020). Added CD44 (Q180), CD45 (Q172), CD46 (determinant), CD47 (infinite expression, no Bhokal question). All pictures 'no' (0/166 real). Unsure: CD42 kept in scope (Rolle-type root counting still asked twice in 2024, explainable by turning points), teacher to confirm; CD06a Riemann sums may sit in Integrals. The limits chapter has its own map, so limit types here stay limited to what Bhokal tagged to this chapter.

Level = band 1-4 by the level rule; real E/M/H = Bhokal difficulty of the type's real questions (easy 1-2, medium 3, hard 4-5). Picture: yes = draw it; depends = only when the set-up must be seen; no = words. x2 = ask twice in a chapter test.

## Limits

### Standard trigonometric limits: sin x/x, tan x/x and (1 - cos x)/x^2
- **CD01 Standard limits sin x/x, tan x/x, (1-cos x)/x^2** (level 2-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2024, imp 1.152, picture no 0%)
  idea: Reduce each factor to a standard limit, including after a substitution that makes the argument tend to 0 | trap: Leaving (1-cos x) unsquared, or forgetting the argument multiplier (3x vs 4x)
  variants: level 2: product of sin, tan, 1-cos and log(1+x) pieces at x -> 0 (multipliers 3x, 4x, powers); level 4: limit at x -> 1/a where the argument factors as (1-ax)(...), shift then standard limit
  anchor: jee-hostserver001-lv9s20md (hard, 2024)

### Trigonometric and inverse trigonometric limits by identities and substitution
- **CD02 Trig limit by identity or shift of variable** (level 2, real E/M/H 0/1/0, n=2, 2019-26: 1, last 2021, imp 0.335, picture no 0%)
  idea: Shift x to a+h or use an identity so the limit becomes a standard 0/0 form | trap: Plugging in the point and calling 0/0 indeterminate with no re-expression
  variants: x to pi/4 via tan difference; sin/cos of (pi/6+h) combined
  anchor: pyq-jm-2021-02-26-s1-mat-16 (medium, 2021)

### Algebraic limits by factorising and rationalising
- **CD03 Algebraic limit by rationalising/factorising** (level 2-4, real E/M/H 0/0/1, n=2, 2019-26: 1, last 2024, imp 0.808, picture no 0%)
  idea: Rationalise or use a=b-type substitution to cancel the vanishing factor | trap: Applying a formula to roots of different order
  variants: cube-root difference ratio; cube/square-root mixed ratio (hardest)
  anchor: jee-hostserver001-lv0vxdko (hard, 2024)

### The 1-to-infinity form: limits of (1 + f(x))^g(x)
- **CD04 1-to-infinity form** (level 3-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2024, imp 0.968, picture no 0%)
  idea: Rewrite as e^{lim g(x)(f(x)-1)} | trap: Treating 1^infinity as 1
  variants: (1+sin x)^{cot x}; 2-cos x sqrt(cos 2x) with x+2 over x^2 exponent (hardest, needs expansion)
  anchor: jee-hostserver001-lv3vec6m (hard, 2024)

### Limits at infinity of polynomials, rational functions and surds
- **CD05 Limit at infinity with surds (including constants that make it finite)** (level 2-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2023, imp 0.922, picture no 0%)
  idea: Divide by the highest power or multiply by the conjugate; when constants must make the limit finite, first make the leading n (or x) terms cancel, then rationalise for the next constant | trap: Dropping lower-order terms before the surds cancel, or solving for beta before alpha has killed the n term
  variants: level 2-3: sqrt(n^2 - n - 1) + n*alpha + beta -> 0: alpha = -1, then rationalise for beta; level 4: (sqrt(3x+1) +/- sqrt(3x-1))^6 and (x +/- sqrt(x^2-1))^6 sums times x^3: binomial pairs cancel the odd terms
  anchor: jee-hostserver001-ldoa27ax (hard, 2023)

### Limits of sums and sequences as n tends to infinity
- **CD06a Limit of a sum by a sum formula or as a definite integral** (level 2-4, real E/M/H 0/2/1, n=3, 2019-26: 3, last 2023, imp 1.167, picture no 0%)
  idea: Write the term as (1/n) f(r/n) and turn the limit into the integral of f from 0 to 1 (or to the step's end), or use the leading term n^(k+1)/(k+1) of the sum of r^k | trap: Wrong integration limits when the step is 5/n or r runs to kn; keeping lower-order terms of the power sum
  variants: level 2: statements on (2 + 4 + ... + 2n)/n^2 and (1^15 + ... + n^15)/n^16; level 3: (1/n)[f(0) + f(5/n) + ... + f(5(n-1)/n)] with a step other than 1/n; level 4: (1/n) sum of ((2j-1) + 8n)/((2j-1) + 4n), giving a log answer
  anchor: pyq-jm-2023-04-13-s1-q07 (medium, 2023)
- **CD06b Limit of a sum of greatest-integer terms by squeeze** (level 3-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2026, imp 1.578, picture no 0%)
  idea: Write [y] = y - {y} with 0 <= {y} < 1: the fractional parts add to less than n and vanish after dividing by the higher power, so the limit is that of the sum without brackets | trap: Keeping the sum of fractional parts as if it mattered, or mishandling a negative r
  variants: level 3: ([r] + [2r] + ... + [nr])/n^2 = r/2; level 4: (1/n^3) sum of [k^2/3^x] = 1/(3*3^x), then sum f(j) over j as a geometric series (2026)
  anchor: pyq-jm-2026-01-21-s2-q23 (hard, 2026)

### Limits involving greatest integer, fractional part, modulus and signum
- **CD07 Limits with [x], {x}, |x|, sgn** (level 3-4, real E/M/H 0/1/2, n=3, 2019-26: 3, last 2024, imp 1.792, picture no 0%)
  idea: Evaluate left and right limits separately, tracking the value of the integer/fractional part on each side | trap: Using x-[x] as if it were continuous
  variants: {x} to 0+ vs 1-; iterated integer-valued function (hardest)
  anchor: jee-hostserver001-lsamze84 (hard, 2024)

### Finding constants or a function from a given limit
- **CD08 Find constants from a finite limit (series expansion)** x2 (level 3-4, real E/M/H 0/0/5, n=5, 2019-26: 5, last 2024, imp 2.217, picture no 0%)
  idea: For the limit to be finite every lower-order term of the numerator must vanish: expand e^x, log(1+x), sin, cos, tan far enough (or force the numerator to be 0 at the point), solve for the constants, then read off the value | trap: Matching only the leading coefficient, or stopping the expansion one order too early
  variants: level 3: P(x)/sin(x-2) with P'' constant and P(2) = 0; or (sin 3x + alpha sin x - beta cos 3x)/x^3 continuous at 0; level 4: three unknowns in (alpha x e^x - beta log(1+x) + gamma x^2 e^-x)/(x sin^2 x) = 10; e^(ax) - cos(bx) - c x e^(-cx)/2 over 1 - cos 2x; a determinant F(x) whose expansion must start at x^3
  anchor: jee-hostserver001-lv7v3k5y (hard, 2024)

## Continuity

### Finding constants so a piecewise function is continuous
- **CD09 Continuity constants: plain pieces, match values at every break** (level 1-4, real E/M/H 1/2/1, n=5, 2019-26: 4, last 2021, imp 1.235, picture no 0%)
  idea: At every break the left value, right value and f(a) must agree; the pieces are polynomials, |.|, [.] or exponentials that only need substituting, with the correct sign of the modulus and side value of [.] | trap: Checking one break only, or taking [-x] as -[x] on the open side
  variants: level 1: a|pi - x| + 1 vs b|x - pi| + 3 at x = 5; level 2: a + [-x] on (0,1) between sin x - e^x and 2x - b (two breaks); level 3: |ax^2 + x + b| between sin pieces at x = -1 and x = 1; level 4: three pieces ae^x + be^-x, cx^2, ax^2 + 2cx plus a derivative condition f'(0) + f'(2) = e
  anchor: jee-hostserver001-0uHZpf1JbjDDpEOZKe1kluxgk8f (medium, 2021)
- **CD10 Continuity constants: pieces need a 0/0 limit** x2 (level 2-4, real E/M/H 0/5/7, n=12, 2019-26: 12, last 2026, imp 7.633, picture no 0%)
  idea: Evaluate each side's 0/0 limit with standard trig, log, exponential or root limits (or a short expansion), then set left limit = f(a) = right limit and solve for the constants | trap: Wrong expansion order in a 0/0 piece, or losing the sign of sqrt(1 - cos x) = sqrt2 |sin(x/2)| on the left side
  variants: level 2: (1 - cos 2x)/x^2 vs beta sqrt(1 - cos x)/x around a value alpha; level 3: (1/x) log((1 + x/a)/(1 - x/b)) or (2/x) log((2 + k1 x)/(2 + k2 x)) against trig pieces; level 4: (sin(a+2)x + sin x)/x vs ((x + 3x^2)^(1/3) - x^(1/3))/x^(4/3); (72^x - 9^x - 8^x + 1)/(sqrt2 - sqrt(1 + cos x)); a greatest-integer side plus a series side (2026)
  anchor: pyq-jm-2026-01-24-s2-q16 (hard, 2026)
- **CD11 Continuity constants: power or 1-to-infinity pieces with modulus or [x]** (level 3-4, real E/M/H 0/0/4, n=4, 2019-26: 4, last 2024, imp 2.248, picture no 0%)
  idea: Take each side limit separately: a modulus ratio becomes +1 or -1 by its sign on that side, x - [x] becomes x - a on the right, and an a^g(x) or 1-to-infinity piece needs the exponent's limit | trap: Missing the sign change of the modulus ratio across the point, or treating 1^infinity as 1
  variants: level 3: lambda|x^2 - 5x + 6| / mu(5x - x^2 - 6) on the left vs e^(tan(x-2)/(x-[x])) on the right; level 4: 2^(sin(x-3)/(x-[x])) with a modulus ratio; (8/7)^(tan 8x/tan 7x) and (1 + |cot x|)^(b|tan x|/a) at pi/2; linear g matched to ((1+x)/(2+x))^(1/x) then f'(1) = f(-1)
  anchor: jee-hostserver001-jaoe38c1lse5crz0 (hard, 2024)

### Continuity of sums, products, quotients and composites of functions
- **CD12 Continuity of f+g, fg, f/g, f(g(x))** (level 3-4, real E/M/H 0/0/3, n=3, 2019-26: 3, last 2022, imp 1.147, picture no 0%)
  idea: Combine discontinuities of components: a discontinuity can cancel or be created by the combination | trap: Assuming sum of discontinuous functions is discontinuous
  variants: f+g with unknown parameter; composite with GIF (hardest)
  anchor: jee-hostserver001-1l55hacch (hard, 2022)

### Points of discontinuity of modulus, greatest integer, fractional part and signum functions
- **CD13a Count where a greatest-integer expression jumps** (level 2-4, real E/M/H 0/1/4, n=5, 2019-26: 5, last 2026, imp 3.529, picture no 0%)
  idea: Find the x where the expression inside [ ] crosses an integer in the interval, and check every join of the pieces; each crossing is a discontinuity | trap: Taking only integer x instead of the points where the inside becomes an integer, or counting a point where the inside only touches an integer without crossing (x^2 at 0)
  variants: level 2: [x^2 - x - 1/2] on [2, 4]: count the integer crossings (2026); level 3: three pieces with |.| and [.] such as |2x^2 - 3x - 7|, [4x^2 - 1], |x+1| + |x-2|: check inside points and joins; level 4: |x|[x^2] on (-2, 2), then sum a min function over the points (2026); a max{2x, 3[|x|]} piece mixed with sin({x})/{x}
  anchor: pyq-jm-2026-01-22-s2-q04 (hard, 2026)
- **CD13b Jump cancelled: a zero factor or two opposite jumps** (level 3-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2024, imp 0.968, picture no 0%)
  idea: At a jump of [.] check whether it is multiplied by a factor that is 0 there, or whether two greatest-integer terms jump by the same amount with opposite signs; then the function is continuous there | trap: Declaring every integer a discontinuity ([x - 1] cos((2x - 1)pi/2) is continuous everywhere)
  variants: level 3: [x - 1] cos((2x - 1)pi/2): the cosine is 0 at every integer; level 4: 2x^2 + x + [x^2] - [x] on [-1, 2]: the jumps of [x^2] and [x] cancel at x = 1 but not at 0, sqrt2, sqrt3 or the end point -1
  anchor: jee-hostserver001-lv9s207h (hard, 2024)

### Continuity of functions defined by a limit or an infinite series
- **CD14 Continuity of a function defined by a limit** (level 4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2022, imp 0.41, picture no 0%)
  idea: Evaluate the limit region by region (|x|<1, =1, >1) then check the continuity at the region boundaries | trap: Skipping x=+-1 where x^n does not converge
  variants: x^{2n} ratio limit with sin(x-1) (hard)
  anchor: jee-hostserver001-1l6nlhfp1 (hard, 2022)

## Differentiability

### Differentiability at a point: first principles, LHD and RHD
- **CD15 Check continuity, then left vs right derivative at a break** (level 2-3, real E/M/H 0/2/0, n=2, 2019-26: 2, last 2021, imp 0.59, picture no 0%)
  idea: At the joining point first check left limit = right limit = f(a); then compare the left and right derivatives (from each piece, or from first principles for an integral-defined piece) | trap: Concluding differentiable because the function is continuous, or using a piece's formula at a point where that piece does not apply
  variants: level 2: pi/4 + arctan x for |x| <= 1 joined to (|x| - 1)/2: continuous at x = 1 and -1, slopes differ; level 3: integral of (5 + |1 - t|) from 0 to x for x > 2 joined to 5x + 1: continuity and both one-sided derivatives at 2
  anchor: pyq-jm-2021-07-25-s2-q72 (medium, 2021)

### Special behaviour at zero: x^n sin(1/x), x|x| and exponentials of 1/x
- **CD17 Special behaviour at 0: x^n sin(1/x), x|x|, e^{-1/x}** (level 1-4, real E/M/H 0/1/2, n=5, 2019-26: 3, last 2024, imp 1.438, picture no 0%)
  idea: For x^n sin(1/x): continuous if n>0, differentiable if n>1, derivative continuous if n>2; for exp-type use the one-sided limits | trap: Memorising a single n
  variants: x^2 sin(1/x) / x^3 sin(1/x) statements; x^5 sin(1/x)+5x^2 versus cos piece (hardest); x e^{-(1/|x|+1/x)}
  anchor: jee-hostserver001-lvc57b43 (hard, 2024)

### Finding constants so a piecewise function is differentiable
- **CD18 Constants for a differentiable piecewise function** (level 2-4, real E/M/H 0/4/1, n=7, 2019-26: 5, last 2026, imp 3.083, picture no 0%)
  idea: Match value and slope at each break (and second derivative if twice differentiable) | trap: Matching values only
  variants: sqrt(x+1) vs linear; arccos piece; 1/|x| vs ax^2+b; twice differentiable pair
  anchor: pyq-jm-2026-01-24-s1-q12 (medium, 2026)

### Differentiability of |f(x)| and f(|x|): non-differentiable points
- **CD19a Corner points of |f(x)| and f(|x|)** (level 2-4, real E/M/H 0/2/2, n=4, 2019-26: 4, last 2026, imp 2.74, picture no 0%)
  idea: |f| has a corner at each sign-changing zero of f; f(|x|) mirrors the x >= 0 part and has a corner at 0 unless f'(0+) = 0; list these points (plus any jumps of a piecewise f) and count | trap: Forgetting the corner of f(|x|) at x = 0, or missing that a jump in a piecewise f also breaks continuity of g
  variants: level 2: |2x^2 + 5|x| - 3|: corners at x = +-1/2 and at 0; level 3: e^(-|log x|) on (0, infinity): corner where log x = 0; level 4: g = |f(x)| + f(|x|) for a piecewise f: count discontinuities and corners together (2019, 2026)
  anchor: jee-hostserver001-jaoe38c1lsd4ro0j (medium, 2024)
- **CD19b Corner cancelled: |x - a| times a factor that is 0 at a, or a double root** (level 1-4, real E/M/H 1/1/1, n=4, 2019-26: 3, last 2021, imp 1.033, picture no 0%)
  idea: |x - a| h(x) is differentiable at a exactly when h(a) = 0; |f| is differentiable at a zero where f'(c) = 0 (double root); moduli that combine into |x - a| times 0 give no corner | trap: Counting every zero inside a modulus as a corner
  variants: level 1: concept: g = |f| at a zero c is differentiable iff f'(c) = 0; level 2: |x^2 - 2x - 3| e^|9x^2 - 12x + 4|: the second modulus is (3x - 2)^2, no corner there; level 3: |x - pi|(e^|x| - 1) sin|x|: the zero factors cancel both suspected corners; level 4: |2x + 1| - 3|x + 2| + |x^2 + x - 2|: at x = -2 the terms combine to |x + 2|(|x - 1| - 3) = 0, no corner
  anchor: jee-hostserver001-1ktipaq58 (medium, 2021)

### Differentiability of max, min and composite piecewise functions
- **CD20 Max/min of given functions: count the corners** x2 (level 1-4, real E/M/H 1/3/3, n=8, 2019-26: 7, last 2026, imp 3.683, picture no 0%)
  idea: Sketch or compare the functions, find where the active branch switches, and test each switch point (and any outer-piece join) for a corner or a jump | trap: Counting a switch point where the branches meet with equal slopes, or forgetting the joins of the outer pieces
  variants: level 1: min{x+1, |x|+1} or max{x, x^2}: corners where the branches switch; level 2: min{sin x, cos x} on (-pi, pi); level 3: min{|x|, 2 - x^2} with a [|x|] outer piece; min{1, 1 + x sin x} on [0, 2pi]; level 4: max{x, x^3, ..., x^21}; max{6x, 2 + 3x^2} + |x-1| cos|x^2 - 1/4| on (-pi, pi) (2026)
  anchor: jee-hostserver001-1l58f5paa (medium, 2022)
- **CD21 Composite f(f(x)) / g(f(x)) differentiability** (level 3-4, real E/M/H 0/1/2, n=4, 2019-26: 3, last 2021, imp 0.972, picture no 0%)
  idea: Find where the inner function hits the kink of the outer one and count the resulting points | trap: Checking only the inner function's kinks
  variants: f(f(x)) of 15-|x-10|; f(f(x)) of |log2 - sin x|; composite of piecewise tent (hardest)
  anchor: jee-hostserver001-1krubclxp (hard, 2021)
- **CD22 Running max/min function g(x) = max (or min) of h(t) for t up to x** (level 3-4, real E/M/H 0/1/2, n=3, 2019-26: 3, last 2024, imp 1.295, picture no 0%)
  idea: Build g piecewise: where h keeps rising (for max) g follows h, after a local maximum g stays flat at that value; then test the joins, including the join with the next given piece | trap: Taking g = h everywhere, or missing the corner where g turns flat
  variants: level 3: running min of x/2 + 2/x on (0,1] (it is decreasing, so g = h) joined to 3/2 + x: corner at x = 1; level 4: running max of t^3 - 6t^2 + 9t - 3 on [0,3] or of sin t on [0, pi] joined to another piece: count corners
  anchor: jee-hostserver001-1krrwrbii (hard, 2021)
- **CD23 Max/min with [x] or {x} pieces** (level 3-4, real E/M/H 0/2/2, n=4, 2019-26: 4, last 2025, imp 2.167, picture no 0%)
  idea: Handle each integer interval separately: write the active branch in each and test at integer points | trap: Missing differentiability failure at integers
  variants: min{x-[x], 1+[x]-x}; max{1+x+[x],2+x,x+2[x]} (hardest)
  anchor: jee-hostserver001-1ks0dcadh (medium, 2021)

### Differentiability of greatest integer and fractional part functions
- **CD24 Differentiability of [x] and {x} based functions** (level 3-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2025, imp 1.41, picture no 0%)
  idea: Greatest integer pieces are flat between integers; a break matters only where the inner expression crosses an integer | trap: Treating [x] as differentiable
  variants: [x]+|1-x| type; [4x^2-8x+5] with quadratic switch (hardest)
  anchor: jee2025-jee_main_2025_2401_s2_q07 (medium, 2025)

## Derivatives of standard functions

### Derivatives of standard functions with product, quotient and chain rules
- **CD25a Chain and product rule at a point from given values** (level 1-3, real E/M/H 1/4/0, n=5, 2019-26: 5, last 2024, imp 2.211, picture no 0%)
  idea: Differentiate with the chain and product rules and substitute the given f(a), f'(a) (or standard derivatives) at the point | trap: Dropping the inner derivative in f(f(f(x))) or h(e^x), or evaluating the inner function at the wrong point
  variants: level 1: derivative of f(f(f(x))) + (f(x))^2 at x = 1 from f(1), f'(1); level 2: g(x) = h(e^x) e^h(x) at 0; a cubic from f(1), f'(1), f''(1); level 3: (f o g)'(alpha) with g = arcsin(e^-x); comparing f' and g' for 2x + arctan x and log(x + sqrt(1 + x^2)) on [0, 3]
  anchor: jee-hostserver001-nJGKt5gcnsbeag2W6jFE6 (easy, 2019)
- **CD25b Simplify first, then differentiate** (level 2-4, real E/M/H 0/1/3, n=4, 2019-26: 4, last 2024, imp 2.182, picture no 0%)
  idea: Simplify the expression first (factor and cancel, use a trig identity with the right sign in the given interval, or note a factor that is 0 at the point) instead of applying the quotient rule to the raw form | trap: Brute-force quotient rule that makes the algebra explode; missing the sign of sqrt(sin^2) in the given interval
  variants: level 2: f'(0) of a long product containing tan x: only the tan x term survives; level 3: sqrt of a trig combination on (3pi/4, pi): |sin| or |cot| sign before differentiating; level 4: (sqrt x + 1)(x^2 - sqrt x)/(x sqrt x + x + sqrt x) cancels to x - 1 plus a trig part; y'' + y' + y for a cosine ratio that simplifies
  anchor: jee-hostserver001-lv9s204y (hard, 2024)
- **CD46 Derivative of a determinant function** (level 2-4, real E/M/H 0/0/1, n=1, 2019-26: 0, last 2018, imp 0.168, picture no 0%)
  idea: Differentiate the determinant one row at a time (sum of determinants) or expand it first, then evaluate at the point or inside a limit | trap: Differentiating every row at once, or expanding wrongly so a term that is 0 at the point is kept
  variants: level 2: f'(0) for a 3x3 determinant of simple functions; level 4: lim f'(x)/x for a determinant with cos x, x, tan x rows (2018)
  anchor: jee-hostserver001-DhiE82brjsITwGqGoJmYl (hard, 2018)

### Derivatives of exponential and logarithmic functions
- **CD26 Derivative of exponential and log of variable base** (level 2, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2022, imp 0.41, picture no 0%)
  idea: Change of base then differentiate | trap: Differentiating log_{cos x} as if base constant
  variants: log_{cos x} cosec x
  anchor: jee-hostserver001-1l6hy9kbq (medium, 2022)

### Derivatives of inverse trigonometric functions by substitution
- **CD27a Inverse-trig derivative by substitution (angle stays in the principal range)** (level 1-4, real E/M/H 0/0/3, n=6, 2019-26: 3, last 2021, imp 1.274, picture no 0%)
  idea: Put x = tan t, sin t, cos t (or a^x = tan t) so the inverse-trig expression becomes a linear angle, check it stays in the principal range, then differentiate | trap: Differentiating the raw expression; missing the log a factor when the substitution is a^x
  variants: level 1: sec(arctan x) = sqrt(1 + x^2) at x = 1; level 2: arctan(6x sqrt x/(1 - 9x^3)) = 2 arctan(3x^(3/2)); level 3: arcsin(2*3^x/(1 + 9^x)) = 2 arctan(3^x); sin(arccos((1 - 4^x)/(1 + 4^x))); level 4: sum of k arccos(3/5 cos kx - 4/5 sin kx) at 0; nested cos(2 arctan(sin(arccot sqrt((1-x)/x))))
  anchor: jee-hostserver001-1ktbc8v27 (hard, 2021)
- **CD27b Inverse-trig derivative when the angle leaves the principal range** (level 3-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2022, imp 0.737, picture no 0%)
  idea: In the given interval the reduced angle falls outside the principal range, so rewrite (arctan(tan t) = t - pi, |cos(x/2) - sin(x/2)| with its sign) before differentiating | trap: Using arctan(tan t) = t outside (-pi/2, pi/2): the derivative comes out with the wrong sign or value
  variants: level 3: arccot((sqrt(1 + sin x) + sqrt(1 - sin x))/(sqrt(1 + sin x) - sqrt(1 - sin x))) on (pi/2, pi): becomes pi/2 - x/2; level 4: arctan(sec x^3 - tan x^3) with pi/2 < x^3 < 3pi/2, then a relation in y'' and y
  anchor: jee-hostserver001-1l5banuqb (hard, 2022)

### Derivative of an inverse function
- **CD28 Derivative of an inverse function g'(x)** (level 1-3, real E/M/H 1/2/0, n=4, 2019-26: 3, last 2024, imp 1.38, picture no 0%)
  idea: g'(y)=1/f'(g(y)); locate g(y) by solving f(x)=y | trap: Not finding the point x0 with f(x0)=y
  variants: g' from f'(x)=1/(1+x^5); x^3+x-5; f(x)=x^5+2e^{x/4}
  anchor: jee-hostserver001-DdF7R8tTzx4Kv40prc7k9k2k5khz7tx (easy, 2020)
- **CD29 Second derivative of the inverse d^2x/dy^2** (level 3-4, real E/M/H 0/0/1, n=2, 2019-26: 1, last 2022, imp 0.445, picture no 0%)
  idea: d^2x/dy^2 = -y''/(y')^3 | trap: Writing 1/y''
  variants: symbolic d^2x/dy^2; (x^x)^x at x=1 (hardest)
  anchor: jee-hostserver001-1l56u56af (hard, 2022)

## Implicit, logarithmic, parametric and related differentiation

### Implicit differentiation
- **CD30 Implicit differentiation** (level 2-4, real E/M/H 0/4/1, n=6, 2019-26: 5, last 2023, imp 1.531, picture no 0%)
  idea: Differentiate both sides, solve for dy/dx and evaluate at the point after finding y | trap: Missing the y'' chain terms or dx/dy vs dy/dx
  variants: power-sum x^k+y^k=a^k; x^2x - 2x^x cot y - 1=0 (hard); y sqrt(1-x^2)+... with k
  anchor: pyq-jm-2023-04-06-s1-q09 (medium, 2023)
- **CD47 Derivative of a self-repeating (infinite) expression** (level 2-3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: Write the infinite expression in terms of itself (y = sqrt(x + y), x = e^(y + x), y = x^y) and differentiate that finite equation implicitly | trap: Differentiating term by term, or forgetting that y also appears on the right side
  variants: level 2: y = sqrt(sin x + sqrt(sin x + ...)): (2y - 1) y' = cos x; level 3: x = e^(y + e^(y + ...)) gives dy/dx = (1 - x)/x; y = x^(x^(...)) with logs

### Logarithmic differentiation
- **CD31 Logarithmic differentiation** (level 2-4, real E/M/H 0/0/1, n=2, 2019-26: 1, last 2023, imp 0.524, picture no 0%)
  idea: Take logs to bring the exponent down before differentiating | trap: Using the power rule on variable exponent
  variants: x^m y^n=(x+y)^{m+n}; y=x^x second derivative (hardest)
  anchor: jee-hostserver001-1ldo5zk2p (hard, 2023)

### Parametric differentiation: dy/dx from x(t) and y(t)
- **CD32 Parametric differentiation: dy/dx and d2y/dx2** (level 2-4, real E/M/H 0/2/2, n=4, 2019-26: 4, last 2022, imp 1.291, picture no 0%)
  idea: dy/dx = (dy/dt)/(dx/dt); for the second derivative differentiate dy/dx with respect to t and divide by dx/dt again | trap: Taking d2y/dx2 = (d2y/dt2)/(d2x/dt2), or forgetting the second division by dx/dt
  variants: level 2: tangent at angle pi/3 on x = 12(t + sin t cos t), y = 12(1 + sin t)^2: find y0; level 3: d2y/dx2 for x = 3 tan t, y = 3 sec t at t = pi/4; level 4: x = 2 sin(theta) - sin 2theta, y = 2 cos(theta) - cos 2theta at theta = pi; (1 + y'^2)/y'' for x, y with sqrt(sin 2t)
  anchor: pyq-jm-2022-06-25-s2-mat-14 (medium, 2022)

### Derivative of one function with respect to another
- **CD33 Derivative with respect to another function** (level 3-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2020, imp 0.472, picture no 0%)
  idea: d f/d g = f'(x)/g'(x), simplifying each by inverse-trig substitution first | trap: Forgetting to divide by g'
  variants: tan^-1 of (sin-cos)/(sin+cos) wrt x/2; tan^-1((sqrt(1+x^2)-1)/x) wrt tan^-1(2x sqrt(1-x^2)/(1-2x^2)) (hardest)
  anchor: jee-hostserver001-udGIdarrHkh9036m2n3rsa0w2w9jxb3mi6x (medium, 2019)

## Higher order derivatives

### Second derivative of explicit, implicit and parametric functions
- **CD34 Second derivative of an explicit or implicit function at a point** x2 (level 2-4, real E/M/H 0/2/4, n=7, 2019-26: 6, last 2024, imp 2.529, picture no 0%)
  idea: Differentiate twice (implicitly when y is not isolated), using y and y' at the point found in the first step | trap: Dropping the (y')^2 or y'' chain terms in the second differentiation, or not finding y at the given x first
  variants: level 2: e^y + xy = e at x = 0: the pair (y', y''); y = log((1 - x^2)/(1 + x^2)) at 1/2; level 3: x^2 + y^2 + sin y = 4 at (-2, 0); log(x + y) = 4xy at x = 0; level 4: (x^2 + y^2 - 3) + (x^2 - y^2 - 1)^5 = 0 at (alpha, alpha): 3y' - y^3 y''; f f'' at 7pi/12 for a trig ratio after simplifying
  anchor: jee-hostserver001-1lgzxhecr (hard, 2023)

### Proving differential relations among y, y' and y''
- **CD35 Proving differential relations among y, y', y''** (level 3-4, real E/M/H 0/0/3, n=4, 2019-26: 3, last 2024, imp 1.511, picture no 0%)
  idea: Differentiate the given relation to build (x^2-1)y''+x y'-n^2 y=0 style relations | trap: Not clearing the root or log first (write y' sqrt(1 - x^2) = 3y, then differentiate again), so the target relation never appears; sign slip between (x^2 - 1) and (1 - x^2)
  variants: y=(x+sqrt(x^2-1))^15+...; y^{1/4}+y^{-1/4}=2x; cos^-1(y/2)=log(x/5)^5 (hardest)
  anchor: jee-hostserver001-luxwdj6m (hard, 2024)

## Functional equations and derivative conditions

### Functional equations f(x + y) = ... and their derivative
- **CD36 Cauchy-type functional equation f(x+y), f(xy), f(x/y): find f'** x2 (level 1-4, real E/M/H 1/2/3, n=7, 2019-26: 6, last 2026, imp 3.509, picture no 0%)
  idea: Differentiate from first principles using the equation (or put y = 0 and differentiate in y) to get f' in terms of f(x) and f'(0) or f'(1), then solve | trap: Assuming f is linear
  variants: level 1-2: f(x+y) = f(x)f(y), f'(0) = 3 gives f' = 3f; level 2: 5f(x+y) = f(x)f(y) gives f = 5a^x, then a sum; f(x+y) = f(x) + f(y) - 1 gives a line; level 3: f(x+y) = f(x) + f(y) + xy^2 + x^2y with lim f(x)/x = 1; f((x+y)/3) = (f(x) + f(y))/3 (2026); level 4: f(x/y) = f(x)/f(y) with f'(1) = 2024 gives x f' = 2024 f
  anchor: jee-hostserver001-1ldr770hb (medium, 2023)
- **CD37 Non-standard functional equation: separate x and y by a substitution** (level 3-4, real E/M/H 0/0/4, n=4, 2019-26: 4, last 2025, imp 3.41, picture no 0%)
  idea: Rearrange (swap x and y, combine into sin(x - y), sin(x + y), or put y = 0) so that f divided by a known function is the same for every argument, hence constant; or y = 0 gives a first-order differential equation | trap: Choosing substitutions that give 0 = 0, or assuming f is exponential or linear without proof
  variants: level 3: f(x+y) = 2^x f(y) + 4^y f(x): swapping x and y gives f(x) = k(4^x - 2^x); level 4: (sin x cos y)(f(2x+2y) - f(2x-2y)) = (cos x sin y)(f(2x+2y) + f(2x-2y)) gives f(u) = k sin(u/2); f(x+y) = f(x)f'(y) + f'(x)f(y) with y = 0 gives f = e^(x/2)
  anchor: jee-hostserver001-m9dunoaq (hard, 2025)

### Finding a function from a relation involving f, f' and f(1/x)
- **CD38a Derivative values f'(1), f''(2), f'''(3) in the rule are constants** (level 3-4, real E/M/H 0/0/4, n=4, 2019-26: 4, last 2026, imp 2.914, picture no 0%)
  idea: Treat f'(a), f''(b), f'''(c) in the formula as unknown constants, differentiate the cubic and solve the linear equations they satisfy | trap: Differentiating f'(1) as if it were a function of x
  variants: level 3: f(x) = x^3 + x^2 f'(1) + x f''(2) + f'''(3): find f'(10) or f'(5) (2026); level 4: two polynomials f, g each using the other's derivative values (f(4) - g(4)); an option set of relations among f(0), f(1), f(2), f(3)
  anchor: pyq-jm-2026-01-21-s2-q06 (hard, 2026)
- **CD38b Polynomial from a relation among f, f', f'' (compare degrees)** (level 3-4, real E/M/H 0/0/2, n=3, 2019-26: 2, last 2026, imp 1.794, picture no 0%)
  idea: Compare degrees (n = (n - 1) + (n - 2) gives n = 3, or the right side fixes n) and leading coefficients, then match the remaining coefficients | trap: Assuming the degree instead of deriving it, or ignoring a given value such as f(0) = 0
  variants: level 3: f + f' + f'' = x^5 + 64: write f = x^5 + ..., match coefficients, then lim f(x)/(x - 1); level 4: f(3x) = f'(x) f''(x) or f = f' f'' with f(0) = 0: degree 3, leading coefficient by matching, then values or an integral (2026)
  anchor: pyq-jm-2026-04-04-s1-q17 (hard, 2026)
- **CD39 Functional equation with f(x) and f(1/x)** (level 3-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2025, imp 1.512, picture no 0%)
  idea: Replace x by 1/x to get a second equation and solve the pair | trap: Differentiating before eliminating f(1/x)
  variants: 3f(x)+2f(1/x)=1/x-10; f(x)-6f(1/x)=35/(3x)-5/2
  anchor: jee-hostserver001-1lgq0jgd2 (medium, 2023)
- **CD40 Function defined by a limit/differential relation** (level 4, real E/M/H 0/0/3, n=3, 2019-26: 3, last 2026, imp 2.89, picture no 0%)
  idea: Convert the limit definition into a differential equation (x^2 f'-2xf type) and solve it | trap: Not recognising the derivative definition
  variants: lim (t^2 f(x)-x^2 f(t))/(t-x)=1; x^2 f'(x)=2xf(x)+...
  anchor: pyq-jm-2026-01-24-s2-q19 (hard, 2026)
- **CD44 Equal derivatives: the difference is linear** (level 2, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2026, imp 1.25, picture no 0%)
  idea: f'' = g'' means (f - g)'' = 0, so f - g = ax + b; fix a from the f', g' data and b from the f, g data | trap: Taking f - g as a constant (dropping ax), or misreading f'(1) = 2g'(1) = 4 as one value
  variants: level 2: f'' = g'', f'(1) = 2g'(1) = 4, g(2) = 3f(2) = 9: find f(25) - g(25) (2026)
  anchor: pyq-jm-2026-04-05-s2-q20 (medium, 2026)

## Mean value theorems

### Rolle's theorem: conditions, value of c and roots of the derivative
- **CD41 Rolle's theorem: conditions and value of c** (level 2, real E/M/H 0/1/0, n=1, 2019-26: 0, last 2012, imp 0.044, picture no 0%) OUT OF SYLLABUS: Rolle's theorem by name (conditions and value of c) was removed from the NTA JEE Main syllabus from 2024 (Unit 6 now ends at maxima and minima); last asked 2012
  idea: Check continuity on [a,b], differentiability on (a,b) and f(a)=f(b), then solve f'(c)=0 | trap: Assuming Rolle fails because the f' at an inside point is undefined elsewhere
  variants: |x-2|+|x-5| on [2,5] statements
- **CD42 Count roots of f' and f'' from equal values of f (Rolle-type)** (level 3-4, real E/M/H 0/1/4, n=5, 2019-26: 5, last 2024, imp 2.279, picture no 0%)
  idea: Between two points where a differentiable f takes equal values there is a turning point with f' = 0; apply this on consecutive pairs to count roots of f', then again on those roots for f'' | trap: Counting overlapping roots twice, or forgetting roots supplied by symmetry (even functions) or by a product (f^3)'' form
  variants: f(0)=f(1)=f'(0)=0 implies f''=0 somewhere; f(0)=0,f(1)=1,f(2)=2 implies f''(c)=0; even functions f,g with zeros (hardest); five-point data, thrice differentiable
  anchor: jee-hostserver001-1lsg8vyuz (hard, 2024)

### Lagrange's mean value theorem: applicability, value of c and inequalities
- **CD43 Lagrange's mean value theorem** (level 3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2020, imp 0.262, picture no 0%) OUT OF SYLLABUS: Lagrange's mean value theorem was removed from the NTA JEE Main syllabus from 2024; last asked 2020
  idea: Apply f'(c)=(f(b)-f(a))/(b-a) to derive inequalities or existence of a point | trap: Taking MVT on a function not differentiable throughout
  variants: continuous on [0,1], differentiable on (0,1) statement

## Limits

### Limits by series expansion of standard functions
- **CD45 Limit by Maclaurin series (no unknowns)** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2026, imp 1.25, picture no 0%)
  idea: Expand e^x, tan x, sin x, log(1+x), log(sec x + tan x) to the order of the denominator, cancel, and read the leading ratio (this also gives f(0) for a function made continuous at 0) | trap: Stopping at too low an order so the x^3 terms are lost, or expanding e^(tan x - x) without noticing tan x - x is already order x^3
  variants: level 3: (e^x - 1 - x)/x^2 or (x - sin x)/x^3 type single expansions; level 4: (e^x(e^(tan x - x) - 1) + log(sec x + tan x) - x)/(tan x - x): several expansions to order x^3 (2026)
  anchor: pyq-jm-2026-01-24-s1-q14 (hard, 2026)

## Ranked by importance

1. CD10 Continuity constants: pieces need a 0/0 limit (7.633)
2. CD20 Max/min of given functions: count the corners (3.683)
3. CD13a Count where a greatest-integer expression jumps (3.529)
4. CD36 Cauchy-type functional equation f(x+y), f(xy), f(x/y): find f' (3.509)
5. CD37 Non-standard functional equation: separate x and y by a substitution (3.41)
6. CD18 Constants for a differentiable piecewise function (3.083)
7. CD38a Derivative values f'(1), f''(2), f'''(3) in the rule are constants (2.914)
8. CD40 Function defined by a limit/differential relation (2.89)
9. CD19a Corner points of |f(x)| and f(|x|) (2.74)
10. CD34 Second derivative of an explicit or implicit function at a point (2.529)
11. CD42 Count roots of f' and f'' from equal values of f (Rolle-type) (2.279)
12. CD11 Continuity constants: power or 1-to-infinity pieces with modulus or [x] (2.248)
13. CD08 Find constants from a finite limit (series expansion) (2.217)
14. CD25a Chain and product rule at a point from given values (2.211)
15. CD25b Simplify first, then differentiate (2.182)
16. CD23 Max/min with [x] or {x} pieces (2.167)
17. CD38b Polynomial from a relation among f, f', f'' (compare degrees) (1.794)
18. CD07 Limits with [x], {x}, |x|, sgn (1.792)
19. CD06b Limit of a sum of greatest-integer terms by squeeze (1.578)
20. CD30 Implicit differentiation (1.531)
21. CD39 Functional equation with f(x) and f(1/x) (1.512)
22. CD35 Proving differential relations among y, y', y'' (1.511)
23. CD17 Special behaviour at 0: x^n sin(1/x), x|x|, e^{-1/x} (1.438)
24. CD24 Differentiability of [x] and {x} based functions (1.41)
25. CD28 Derivative of an inverse function g'(x) (1.38)
26. CD22 Running max/min function g(x) = max (or min) of h(t) for t up to x (1.295)
27. CD32 Parametric differentiation: dy/dx and d2y/dx2 (1.291)
28. CD27a Inverse-trig derivative by substitution (angle stays in the principal range) (1.274)
29. CD44 Equal derivatives: the difference is linear (1.25)
30. CD45 Limit by Maclaurin series (no unknowns) (1.25)
31. CD09 Continuity constants: plain pieces, match values at every break (1.235)
32. CD06a Limit of a sum by a sum formula or as a definite integral (1.167)
33. CD01 Standard limits sin x/x, tan x/x, (1-cos x)/x^2 (1.152)
34. CD12 Continuity of f+g, fg, f/g, f(g(x)) (1.147)
35. CD19b Corner cancelled: |x - a| times a factor that is 0 at a, or a double root (1.033)
36. CD21 Composite f(f(x)) / g(f(x)) differentiability (0.972)
37. CD04 1-to-infinity form (0.968)
38. CD13b Jump cancelled: a zero factor or two opposite jumps (0.968)
39. CD05 Limit at infinity with surds (including constants that make it finite) (0.922)
40. CD03 Algebraic limit by rationalising/factorising (0.808)
41. CD27b Inverse-trig derivative when the angle leaves the principal range (0.737)
42. CD15 Check continuity, then left vs right derivative at a break (0.59)
43. CD31 Logarithmic differentiation (0.524)
44. CD33 Derivative with respect to another function (0.472)
45. CD29 Second derivative of the inverse d^2x/dy^2 (0.445)
46. CD14 Continuity of a function defined by a limit (0.41)
47. CD26 Derivative of exponential and log of variable base (0.41)
48. CD02 Trig limit by identity or shift of variable (0.335)
49. CD46 Derivative of a determinant function (0.168)
50. CD47 Derivative of a self-repeating (infinite) expression (0)
