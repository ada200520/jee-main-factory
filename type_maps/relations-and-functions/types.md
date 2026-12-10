# Relations and Functions (Mathematics): type map, 49 types

Real JEE Main 2019-26: 145 questions, easy/medium/hard 4/45/51 %, pictures 0%. Anchors (46 types): 4/46/50 %. In scope 48 types, 11 asked twice -> 59 questions if every type is asked; pictures: yes 0 types, depends 0.

Reviewer verdict: major fixes. 34 draft types became 49 (48 in syllabus). Splits: grab-bags RF06, RF17, RF24, RF31, also RF01, RF03, RF25. New: piecewise composites (4 questions in 2024), onto counts, monotone counts (Q154), f = f^-1 (Q165), x with [x] in a domain (two 2026 questions). Q020, Q135 moved to RF14; RF20/RF21 redrawn as evaluate vs recover. Unsure: RF48 and RF49 have no Bhokal question (RF49 asked 2019, 2021); RF26 periods last asked 2002; RF33 binary operations marked out of syllabus. Q032, Q035, Q129 are other-chapter ideas left in place; RF34 also sits in the sets-and-relations map. Teacher: check level bands of the one-question types RF35, RF45, RF47.

Level = band 1-4 by the level rule; real E/M/H = Bhokal difficulty of the type's real questions (easy 1-2, medium 3, hard 4-5). Picture: yes = draw it; depends = only when the set-up must be seen; no = words. x2 = ask twice in a chapter test.

## Function basics and domain

### Meaning of a function and evaluating it at given values
- **RF01 Substituting a value or a related expression into the formula and simplifying** (level 2-3, real E/M/H 0/4/0, n=4, 2019-26: 4, last 2022, imp 1.091, picture no 0%)
  idea: Put the given number or expression (such as 2x/(1+x^2)) in place of x and simplify until the result is a number, a constant or a multiple of f(x). | trap: Mis-simplifying the log or trig expression after substituting; when summing f over a set, including integers that fail the stated condition.
  variants: f(2x/(1+x^2)) in terms of f(x) for a log function; f_k built from sin^k + cos^k: f_4 - f_6 is a constant; sum of f(n) over the integers n allowed by |f(n)| <= c; f given as a determinant that collapses to a simple form
  anchor: jee-hostserver001-1l6jeicx4 (medium, 2022)
- **RF35 Function defined only at whole numbers (nPr, nCr): finite domain, list the range** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 0, last 2004, imp 0.007, picture no 0%)
  idea: nPr and nCr need whole numbers with n >= r >= 0, so only a few x are allowed; find them and list f at each one. | trap: Treating x as real and answering with an interval; forgetting the condition r <= n.
  variants: range of (7-x)P(x-3); nCr form such as (16-x)C(2x-1): domain first, then the values; domain and range both asked
  anchor: jee-hostserver001-twJaTXmPzxEKgG6b (medium, 2004)
- **RF02 Pair-sum symmetry f(x) + f(a - x) = constant in a long sum** x2 (level 3-4, real E/M/H 0/0/5, n=5, 2019-26: 5, last 2025, imp 3.249, picture no 0%)
  idea: Show that f(x) + f(a - x) is a constant (a = 1, 2 or 4, read from the exponents), pair the first and last terms of the sum, and add the unpaired middle term separately. | trap: Assuming the partner is always 1 - x, or forgetting the unpaired middle term when the number of terms is odd.
  variants: f(k/n) for k = 1..n-1 with pair sum 1; sum runs to (2n-1)/n, so the partner is 2 - x and the middle term f(1) stands alone; pair sum must be found first (f(x) + f(4 - x) = 1/2 after simplifying f) and the answer is scaled
  anchor: jee-hostserver001-m6ulvpm1 (hard, 2025)

### Domain of algebraic functions: roots, fractions and polynomial inequalities
- **RF03 Domain: roots, fractions and modulus (intersect every condition)** (level 1-3, real E/M/H 1/2/0, n=4, 2019-26: 3, last 2025, imp 2.003, picture no 0%)
  idea: Write root >= 0 (strictly > 0 in a denominator) and denominator != 0 for every piece, solve each inequality and take the common part; for f+g, f/g use the common domain and drop the zeros of the divisor. | trap: Keeping an end point where a denominator is zero; missing that |x| - x > 0 only for x < 0.
  variants: 1/sqrt(|x| - x) or 1/sqrt(x + |x|) (easy); two terms, each a quadratic under a root: intersect; common domain of f+g, f-g, f/g, g/f (easy); root term beside a log term: intersect, then compute with the end points
  anchor: jee-hostserver001-m9e5j1ha (medium, 2025)
- **RF36 Domain with the greatest integer [x] alone: solve for the integer, then turn back into x-intervals** (level 2-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2023, imp 0.84, picture no 0%)
  idea: Put t = [x], solve the inequality for the integer t, then convert: [x] >= k means x >= k, [x] <= k means x < k+1. | trap: Writing [x] > 5 as x > 5 (it is x >= 6) or [x] <= 2 as x <= 2 (it is x < 3).
  variants: 1/sqrt([x]^2 - 3[x] - 10); root of a fraction in |[x]|: sign chart in the integer, answer a union whose end points are added (hard)
  anchor: pyq-jm-2021-07-20-s1-mat-12 (hard, 2021)

### Domain of logarithmic and exponential functions, including nested logarithms
- **RF04 Domain: logarithms (argument, base and nested layers)** x2 (level 2-4, real E/M/H 0/3/3, n=7, 2019-26: 6, last 2026, imp 6.018, picture no 0%)
  idea: Argument > 0 at every layer, base > 0 and not 1; for a log of a log the inner log must itself be positive, and under a square root the log must be >= 0 (the inequality flips when the base is below 1). | trap: Forgetting base != 1 (it removes a point), or not flipping the inequality for a base between 0 and 1.
  variants: log of a cubic or a fraction beside a rational term; variable base log_(g(x)) h(x): base conditions give excluded points; nested logs: log(1 - log(...)) or a triple nest; square root of a log with base below 1 and a modulus inside (2026); two domains found separately, end points combined
  anchor: pyq-jm-2026-04-02-s1-q21 (hard, 2026)

### Domain of trigonometric and inverse trigonometric functions
- **RF05 Domain: sin^-1 or cos^-1 of an expression (-1 <= g(x) <= 1), intersected with the other terms** x2 (level 2-4, real E/M/H 0/2/5, n=10, 2019-26: 7, last 2026, imp 5.709, picture no 0%)
  idea: Write -1 <= g(x) <= 1, solve the two inequalities (for a fraction bring everything to one side and use a sign chart), then intersect with the log, root and denominator conditions of the other terms. | trap: Cross-multiplying by a denominator whose sign is unknown; forgetting the single point removed by 1/log(...) or by a zero denominator.
  variants: linear or log argument (easy, old AIEEE form; since 2019 only medium and hard); linear-over-linear fraction alone: domain is R minus an interval; fraction inside sin^-1/cos^-1 plus a log of another fraction: intersect (hard); quadratic-over-linear fraction (hard); an extra term 1/log(...) or {log(...)}^-1 removes one point
  anchor: pyq-jm-2026-01-22-s1-q06 (hard, 2026)
- **RF06 Domain: cosec^-1 or sec^-1 (needs |g(x)| >= 1, the opposite of sin^-1)** (level 2-3, real E/M/H 0/2/0, n=2, 2019-26: 2, last 2021, imp 0.655, picture no 0%)
  idea: cosec^-1 and sec^-1 accept only |g(x)| >= 1, so solve g >= 1 or g <= -1 and join; then intersect with the other terms (sqrt(x - [x]) in a denominator removes every integer). | trap: Using -1 <= g <= 1 as for sin^-1; forgetting that x - [x] > 0 throws out the integers.
  variants: cosec^-1((1+x)/x); cosec^-1 x over sqrt(x - [x]); sec^-1 of a linear fraction
  anchor: jee-hostserver001-gQxMfOaeoMVTTKD7A61kmlivagb (medium, 2021)
- **RF37 Domain: a condition on the VALUE of an inverse-trig function (under a root, in a denominator, inside another inverse trig)** (level 2-3, real E/M/H 0/2/0, n=2, 2019-26: 2, last 2022, imp 0.737, picture no 0%)
  idea: First the usual -1..1 condition, then translate the outer demand on the value: sqrt(sin^-1 u) in a denominator needs 0 < u <= 1; an inverse trig inside another needs its scaled value to lie in [-1, 1]. | trap: Stopping at -1 <= u <= 1 and ignoring that the value must be positive or non-zero; mis-solving |1/(4x^2 - 1)| <= 1.
  variants: cos^-1 of a root over sqrt(sin^-1(...)); cos^-1 of (2 sin^-1(...)/pi); 1/cos^-1(...) removes the point where the argument is 1
  anchor: pyq-jm-2022-06-29-s1-mat-15 (medium, 2022)
- **RF38 Domain when x and [x] sit together inside sin^-1 or cos^-1: case on the integer part** (level 3-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2026, imp 2.5, picture no 0%)
  idea: Write x = n + f with n = [x], 0 <= f < 1; the bound -1 <= (ax + b[x])/c <= 1 becomes a condition on f for each integer n; keep the n that leave room and join the pieces. | trap: Treating [x] as x; forgetting that f < 1 makes one end open.
  variants: sin^-1((x + [x])/3): answer [alpha, beta); cos^-1((4x + 2[x])/3): answer [alpha, beta]
  anchor: pyq-jm-2026-04-04-s1-q01 (hard, 2026)

## Composite and inverse functions

### Domain and range of a composite function
- **RF07 Domain and range of f o g: the inner output must fit the outer function** x2 (level 3-4, real E/M/H 0/0/4, n=4, 2019-26: 4, last 2025, imp 2.968, picture no 0%)
  idea: Domain of f o g = the x in the domain of g whose g(x) lies in the domain of f; for the range, find the set of values g takes on the given interval and push that set through f. | trap: Using the domain of f for x, forgetting the domain of g itself, or cancelling a factor in g and losing the removed point.
  variants: outer log or sin^-1, inner rational: solve g(x) > 0 or -1 <= g(x) <= 1; outer rational: g(x) must avoid the pole of f; inner function with a removable point redefined by its limit; range of f o g on a closed interval, using that f and g are monotonic there
  anchor: jee-hostserver001-m6srmy6o (hard, 2025)

## Range and extreme values

### Range of trigonometric expressions
- **RF08 Range of trigonometric expressions (bounded sin and cos)** (level 1-4, real E/M/H 1/1/1, n=4, 2019-26: 3, last 2024, imp 1.927, picture no 0%)
  idea: Reduce to one bounded quantity: a sin x + b cos x lies between -sqrt(a^2+b^2) and +sqrt(a^2+b^2), or put t = sin^2 x in [0,1]; then carry the bounds through the reciprocal or the fraction. | trap: Not reversing the order of the bounds on taking a reciprocal; letting t run over all reals instead of [0,1].
  variants: a sin x + b cos x + c (easy); 1/(c + sin kx) or 1/(c + sin kx + cos kx); fraction in sin^4 and cos^2: substitute t and use monotonicity on [0,1] (hard); range then used in an AM/GM or GP follow-up
  anchor: jee-hostserver001-luxwcbm5 (medium, 2024)

### Range of quadratic and rational functions
- **RF09 Range of a rational function by y = f(x) and discriminant >= 0** (level 2-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2025, imp 1.512, picture no 0%)
  idea: Put y = f(x), cross-multiply to a quadratic in x, demand discriminant >= 0 for real x, then check the y that makes the x^2 coefficient vanish and any y reached only at an excluded x. | trap: Not checking the value of y that turns the quadratic into a linear equation, or keeping a y reached only at an excluded point.
  variants: quadratic over quadratic with two excluded points (hard); linear over quadratic: range is two rays (-inf, a] U [b, inf)
  anchor: jee-hostserver001-ldo7i3kx (hard, 2023)

### Range of functions with modulus, greatest integer or fractional part
- **RF10 Range of step-type functions ([x], ceiling, {x}, signum): work piece by piece** (level 2-4, real E/M/H 0/2/2, n=4, 2019-26: 4, last 2026, imp 2.786, picture no 0%)
  idea: Split the domain into intervals on which the integer part (or the sign) is constant, find the values on each piece and take the union. | trap: Missing or wrongly including an end value where the step jumps; for signum, missing a quadrant.
  variants: [x]/(1+x^2) on [2,6): union of small intervals (hard); 1/sqrt(ceil(x) - x): domain and range both, then two statements (hard); |t| + [t] with t a quadratic: least value on an interval; sum of Sgn(sin x), Sgn(cos x), Sgn(tan x), Sgn(cot x): quadrant by quadrant (2026)
  anchor: jee-hostserver001-1ldprz63h (hard, 2023)

### Range of exponential, logarithmic and inverse trigonometric functions
- **RF11 Range of a log, exponential or inverse-trig of an inner expression** (level 2-4, real E/M/H 0/2/1, n=3, 2019-26: 3, last 2023, imp 1.352, picture no 0%)
  idea: Find the range of the inner expression first, then push it through the outer function, which is monotonic (decreasing when the log base is below 1). | trap: Not cutting the inner range to where the outer function is defined; x^2/(x^2+1) never reaches 1, so one end stays open.
  variants: log of a trig sum that simplifies to c + k sin x or c + k cos x; sin^-1 of x^2/(x^2+1): half-open range; reverse: range given, find the parameter m sitting in the base and the argument (hard)
  anchor: jee-hostserver001-1lgoxs5ux (medium, 2023)

### Greatest and least values of a function by bounds and AM-GM
- **RF12 Greatest and least values by squaring, AM-GM or a known peak** (level 2-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2024, imp 1.152, picture no 0%)
  idea: For sqrt(a - x) + sqrt(b + x) square it: y^2 = constant + 2 sqrt(product), so bound the product; for forms like x^(1/x) use where the function peaks to compare two numbers. | trap: Giving only the maximum and forgetting the minimum at the end points; using AM-GM where equality cannot hold.
  variants: range of sqrt(3 - x) + sqrt(2 + x); maximum of (1/x)^(2x) at x = 1/e used to compare e^pi and pi^e (needs a derivative, hard)
  anchor: jee-hostserver001-ldqy1wog (medium, 2023)

## Types of functions

### Onto, into and many-one functions: classifying and finding the co-domain
- **RF13 Finding the co-domain (or set) that makes f onto: co-domain = range** (level 2-4, real E/M/H 0/1/1, n=3, 2019-26: 2, last 2025, imp 1.219, picture no 0%)
  idea: A function is onto exactly when its co-domain equals its range, so find the range on the given domain (end values, turning points, values never reached) and read off the set. | trap: Taking only end-point values when the function turns inside the interval; including a value the function never reaches.
  variants: tan^-1(2x/(1-x^2)) on (-1,1): B = (-pi/2, pi/2); x^2/(1-x^2) surjective: A = R - [-1,0); two onto functions (a cubic with turning points on [0,3], x^n/(x^n+1) on [0,inf)): count the integers in A or B (hard)
  anchor: jee-hostserver001-dfuBeaBmWfo5qPrwGI18hoxe66ijvwpyj7h (medium, 2019)
- **RF14 Classifying a real formula function: one-one or many-one, onto or into** x2 (level 2-4, real E/M/H 0/5/1, n=8, 2019-26: 6, last 2026, imp 3.994, picture no 0%)
  idea: One-one: f is strictly monotonic (derivative keeps one sign) or f(a) = f(b) forces a = b; many-one: an even function, or y = f(x) giving two x. Onto: compare the range with the stated co-domain. | trap: Calling x/(1+x^2) or a quadratic-over-quadratic one-one; calling a one-one Mobius function onto although it misses one value.
  variants: cubic with positive derivative: one-one and onto (easy, 2009 form); x/(1+x^2) into [-1/2, 1/2]: onto but not one-one; Mobius type 2x/(x-1), or f(g(x)) that reduces to one: one-one, not onto; quadratic over quadratic on R: many-one, range by discriminant; tanh type (2^x - 2^-x)/(2^x + 2^-x) with a co-domain that is too big; two statements: x/(1+|x|) one-one, a quadratic-over-quadratic many-one (hard, 2026)
  anchor: jee-hostserver001-m6v43dd6 (medium, 2025)
- **RF15 Classifying a function on the natural numbers given by a rule or by cases** (level 1-3, real E/M/H 1/2/0, n=5, 2019-26: 3, last 2024, imp 1.599, picture no 0%)
  idea: List the first few values: a repeated value means many-one, a missed value means not onto; for case-wise rules check that the pieces neither overlap nor leave gaps. | trap: Assuming a case-wise rule is one-one because each piece is; forgetting the domain is N - {1} or that 0 is not in N.
  variants: odd/even cases from N to Z: one-one and onto; x - 5[x/5] (a remainder): neither; three cases by n mod 4: onto but not one-one; highest prime factor of n (easy); f + g with f = largest exponent in the prime factorisation
  anchor: jee-hostserver001-1l56640do (medium, 2022)

### Image and preimage of a set under a function
- **RF16 Image and pre-image of a set under a function** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2019, imp 0.21, picture no 0%)
  idea: g(A) is the pre-image of A (all x with f(x) in A); work out f(S), g(S), then f(g(S)) and g(f(S)) as sets and compare them with each statement. | trap: Treating the pre-image as a value of an inverse function; forgetting the negative x in a pre-image under x^2.
  variants: pre-image of [0,4] under x^2 statements
  anchor: jee-hostserver001-9RGTj3z7ViLdFImDSD3rsa0w2w9jwxrfvb9 (medium, 2019)

### Counting functions between finite sets
- **RF17 Counting one-one and many-one functions (nPm, total minus one-one, a value forced into the range)** (level 2-3, real E/M/H 0/4/0, n=4, 2019-26: 4, last 2025, imp 2.23, picture no 0%)
  idea: All functions n^m, one-one nPm, many-one = total - one-one; 'k is in the range' is counted as (all) - (those that never take k). | trap: Subtracting one-one functions that do not meet the range condition; using the permutation the wrong way round.
  variants: compare one-one counts from A to B and from A to A x B; not one-one and 2 in f(A); many-one with 1 in f(A); set sizes first found from an equation, then count one-one maps
  anchor: jee2025-jee_main_2025_2201_s2_q06 (medium, 2025)
- **RF40 Counting onto functions by inclusion-exclusion** (level 2-4, real E/M/H 0/1/2, n=3, 2019-26: 3, last 2026, imp 3.012, picture no 0%)
  idea: Onto functions from m elements to n elements = n^m - C(n,1)(n-1)^m + C(n,2)(n-2)^m - ...; a side condition like f(a) != 1 is handled by symmetry or cases; 'not onto' = total - onto. | trap: Taking onto = total - one-one; stopping inclusion-exclusion after one term.
  variants: number of functions that are not onto (4 elements to 3); onto from 5 to 4 with f(a) != 1 (hard); the sets A and B must first be found by solving equations, then count onto (hard, 2026)
  anchor: pyq-jm-2026-01-23-s2-q17 (hard, 2026)
- **RF41 Counting functions with a separate condition on each element: multiply the allowed choices** (level 1-3, real E/M/H 1/2/0, n=3, 2019-26: 3, last 2025, imp 2.05, picture no 0%)
  idea: When the condition speaks about each input on its own (f(x) <= a bound, a in f(a), exactly one of some inputs maps to 1), count the allowed images for each input and multiply. | trap: Mixing up which inputs are restricted and which are free; forgetting the factor from the free inputs.
  variants: f(x) <= (x-3)^2 + 1 into the perfect squares; f: A to P(A) with a in f(a), answer written as m^n; 0/1-valued functions with exactly one 1 among the first 98 inputs (easy)
  anchor: jee-hostserver001-1lsgcodrp (medium, 2024)
- **RF18 Counting functions with an equation linking a few values (f(1) + f(2) = f(3) type)** x2 (level 2-4, real E/M/H 0/4/3, n=7, 2019-26: 7, last 2026, imp 4.061, picture no 0%)
  idea: List the value-tuples that satisfy the equation, then give the remaining inputs their free choices (n each, or an arrangement of the unused values for one-one or bijective maps). | trap: Missing or double counting a tuple; for one-one maps forgetting the linked values must differ and the rest come only from unused values.
  variants: all functions with f(1) + f(2) = f(3); bijections with f(1) + f(2) = 3 - f(3); one-one maps with a pair sum fixed, f(1) + f(3) = 14; one-one with a four-term linear relation (hard); relation f(n) + f(n+1)/n = 1 fixes every value from f(1): count the valid starts (hard); sum condition plus inequalities f(1) >= 3, f(3) <= 4 (2026)
  anchor: jee-hostserver001-lv7v4o17 (medium, 2024)
- **RF19 Counting functions under a structural rule (f(mn) = f(m)f(n), g o f = f, symmetric two-variable, chain of subsets)** x2 (level 3-4, real E/M/H 0/0/5, n=5, 2019-26: 5, last 2023, imp 2.089, picture no 0%)
  idea: Use the rule to see which values are forced (f(1) = 1, values at products, g fixed on the range of f) and which stay free, then count the free choices. | trap: Counting an input as free when the rule already fixes it; forgetting a product must stay inside the set for the rule to bind.
  variants: f(mn) = f(m) f(n) on {1..7} or on a set with gaps; g o f = f: g is the identity on the range of f, free elsewhere; onto and symmetric f(a,b) = f(b,a) >= a on S x S; one-one into the power set with f(n) a subset of f(m) for n < m
  anchor: jee-hostserver001-1ldr7zkxa (hard, 2023)
- **RF42 Counting increasing or order-constrained functions: choose the image set, the order is forced** (level 3-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2026, imp 1.66, picture no 0%)
  idea: A strictly increasing function is fixed by its set of values, so count subsets C(n, r); a chain f(a) >= f(b) >= ... on some inputs is one choice of values in one order, and the other inputs are then arranged freely. | trap: Multiplying by r! although the order is forced; ignoring an extra condition such as f(i) != i.
  variants: bijection with f(3) >= f(9) >= ... on a chain of inputs: C(50,17) x 33! (hard); strictly increasing from {1..6} to {1..9} with f(i) != i (hard, 2026); non-decreasing functions: stars and bars
  anchor: pyq-jm-2026-01-21-s1-q08 (hard, 2026)

## Composite and inverse functions

### Composite functions: evaluating fog and gof
- **RF20 Evaluating a composite directly (right order, then solve or simplify)** (level 2-4, real E/M/H 0/0/1, n=2, 2019-26: 1, last 2019, imp 0.344, picture no 0%)
  idea: Work from the inside out: put g(x) into f (not the other way round), then solve the resulting equation or simplify to the asked value. | trap: Composing in the wrong order; in a chain (h o f) o g feeding the raw x to f.
  variants: (f o g)(x) = x for linear f and g with large constants; three-function chain evaluated at an angle, answer written as tan of another angle (hard)
  anchor: jee-hostserver001-l6ARTWKmS9no4QtJ6Q3rsa0w2w9jx5c382k (hard, 2019)
- **RF21 Finding an unknown function from a given composite** (level 2-4, real E/M/H 0/2/1, n=3, 2019-26: 3, last 2023, imp 0.984, picture no 0%)
  idea: When g o f or f o g is given with one of the functions, put t = g(x) (or solve g(f(x)) = given for f(x)), or peel off the known outer and inner functions with their inverses to isolate the unknown one. | trap: Trying g(x) = 0 when that has no solution instead of rewriting in t = g(x); applying the inverses on the wrong side.
  variants: g and g o f given: find f at a point; g and f o g given: rewrite in t = g(x), then find f(0); f2 o J o f1 = f3 with the family 1/x, 1 - x, 1/(1 - x): solve for J (hard)
  anchor: jee-hostserver001-1lgpyd2rn (medium, 2023)
- **RF39 Composite of piecewise or modulus functions: split by where the inner value falls** x2 (level 3-4, real E/M/H 0/1/3, n=4, 2019-26: 4, last 2024, imp 2.56, picture no 0%)
  idea: For each piece of the inner function find which branch of the outer function its values fall in, write the composite piece by piece, then answer what is asked (range, one-one/onto). | trap: Choosing the outer branch from x instead of from the inner value g(x); missing a boundary point.
  variants: range of f o g for two piecewise linear functions (hard); g o f with log and exponential branches: classify one-one/onto (hard); f(g(x)) with f = |x - 1| and a two-branch g; new function built from f(|x|) and |f(x)|, then classify (hard)
  anchor: jee-hostserver001-jaoe38c1lseypzri (hard, 2024)

### Finding the inverse function and its values
- **RF22 Finding the inverse function and using its values** x2 (level 2-4, real E/M/H 0/1/3, n=6, 2019-26: 4, last 2023, imp 1.615, picture no 0%)
  idea: Set y = f(x), solve for x (for a^x forms solve as a quadratic in a^x or use componendo), swap the letters, and keep the branch that matches the given domain and co-domain; then use it in the asked equation. | trap: Keeping the wrong sign of a root on a restricted domain; forgetting the inverse exists only when f is a bijection onto the stated co-domain.
  variants: linear rule on a restricted set (easy, 2008 form); Mobius (x-1)/(x-2): invertible, and its inverse; (a^x - a^-x)/(a^x + a^-x): inverse is a log (hard); equation mixing f^-1 and g^-1: sum of the solutions (hard); (f o g)^-1 given: find the parameters (hard); quadratic on a half-line: choose the branch
  anchor: jee-hostserver001-1ldv2y8dq (hard, 2023)
- **RF43 Solving f(x) = f^-1(x): for an increasing f the meeting points lie on y = x** (level 2-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2026, imp 1.25, picture no 0%)
  idea: For an increasing bijection the graphs of f and f^-1 meet only on the line y = x, so solve f(x) = x instead; a shifted form f(x) = f^-1(x + 1) needs the inverse written out. | trap: Equating f with a messy inverse; using y = x for a decreasing function, which can also meet its inverse off the line.
  variants: set {x : f(x) = f^-1(x)} for (x+1)^2 - 1, x >= -1 (AIEEE 2009); two statements for (x-1)^4 + 1 on [1, inf): f = f^-1 and f(x) = f^-1(x+1) (hard, 2026)
  anchor: pyq-jm-2026-04-04-s2-q01 (hard, 2026)

### Invertibility: bijection test and one-one or onto behaviour of compositions
- **RF23 One-one and onto behaviour of a composition (invertibility statements)** (level 1-4, real E/M/H 1/0/1, n=2, 2019-26: 2, last 2021, imp 0.655, picture no 0%)
  idea: g o f one-one forces f one-one; g o f onto forces g onto; nothing more follows. Test each statement with this, building a small counterexample when needed. | trap: Concluding that both f and g are bijections because g o f is invertible.
  variants: (g o f)^-1 exists: which of f, g must be one-one or onto (easy); f(n) = n f(1) on N with an arbitrary g: pick the false statement (hard)
  anchor: jee-hostserver001-1krzn2o7b (easy, 2021)

### Repeated compositions and fixed points
- **RF24 Repeated composition f^n: find the cycle or the pattern and reduce n** (level 3-4, real E/M/H 0/1/3, n=5, 2019-26: 4, last 2024, imp 1.894, picture no 0%)
  idea: Compute f o f, f o f o f until the identity (a cycle of length 3 or 4) or a clear pattern appears, then reduce the large index by the cycle length or write f^n in closed form. | trap: Computing far past the cycle; miscounting the index (f_0 versus f_1).
  variants: f_0 = 1/(1-x), f_(n+1) = f_0(f_n): cycle of 3 (hard); (x-1)/(x+1): cycle of 4; a 3-cycle map on N with statements about f o g = f (hard); n-fold composite of 2x/sqrt(1+9x^2): pattern for the coefficient (hard); common root of f(x) = 0 and f(f(f(f(x)))) = 0 for a quadratic (hard)
  anchor: jee-hostserver001-lv2erz8l (hard, 2024)
- **RF44 Self-inverse functions f(f(x)) = x (Mobius with a + d = 0, (c - x^n)^(1/n))** (level 2-4, real E/M/H 0/3/2, n=5, 2019-26: 5, last 2024, imp 2.151, picture no 0%)
  idea: Recognise or force f(f(x)) = x: for (ax+b)/(cx+d) it holds exactly when a + d = 0, and (c - x^n)^(1/n) is its own inverse; then every double composite collapses to x. | trap: Expanding f(f(x)) in full instead of using a + d = 0; missing that only one value of the parameter works.
  variants: find the parameter so that (f o f)(x) = x; f(f(x)) + f(f(4/x)) with ugly constants: equals x + 4/x, then AM-GM (hard); g = f o f is the identity, so (g o g o g)(4) = 4; f(f(f(x))) + f(f(x)) at a point for (c - x^n)^(1/n)
  anchor: jee-hostserver001-jaoe38c1lse52f1r (medium, 2024)

## Even-odd and periodic functions

### Even and odd functions: testing, properties and decomposition
- **RF25 Even and odd functions: testing with f(-x) and using the symmetry** (level 1-4, real E/M/H 0/0/1, n=3, 2019-26: 1, last 2022, imp 0.423, picture no 0%)
  idea: Compute f(-x) and compare with f(x) and -f(x) (rationalise for log(x + sqrt(x^2+1))); odd-function values at points symmetric about 0 cancel; symmetry about the line x = a means f(a+x) = f(a-x). | trap: Judging from one or two values; confusing f(a+x) = f(a-x) (mirror line) with f(x+a) = f(x-a) (periodicity).
  variants: log(x + sqrt(x^2+1)) is odd; graph symmetric about the line x = 2: pick the relation (easy, written in words); odd polynomial with an inverse: the sum of f over an AP with mean zero is 0 (hard)
  anchor: jee-hostserver001-1l6m66fbv (hard, 2022)
- **RF45 Writing a function as even part + odd part** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2019, imp 0.21, picture no 0%)
  idea: Every f is f1 + f2 with even part f1(x) = (f(x) + f(-x))/2 and odd part f2(x) = (f(x) - f(-x))/2; write the part asked for and simplify the expression built from it. | trap: Swapping the two parts, or dropping the 1/2.
  variants: a^x: even part (a^x + a^-x)/2, then f1(x+y) + f1(x-y) = 2 f1(x) f1(y); even or odd part of e^x or of a polynomial
  anchor: jee-hostserver001-7Gxl5AoOoGNHBVk7crwGB (medium, 2019)

### Periodic functions: period of expressions and periodicity from conditions
- **RF26 Period of trigonometric expressions and spotting a non-periodic one** (level 1-3, real E/M/H 1/1/0, n=2, 2019-26: 0, last 2002, imp 0.009, picture no 0%)
  idea: Find each term's period (pi for sin^2, |sin|, tan; 2 pi/k for sin kx) and take the LCM for a sum; a term like cos sqrt(x) has no period, so the whole sum is not periodic. | trap: Giving 2 pi for sin^2 x or |sin x|; taking an LCM when one term is not periodic at all.
  variants: period of sin^2 x (easy); which of four sums is not periodic; period of a sum with different multiples of x
  anchor: jee-hostserver001-bIuxRNjZnQV19sc9 (easy, 2002)
- **RF48 Period from a functional condition (f(x+a) = -f(x), f(x) + f(x+a) = constant)** (level 2-3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: Apply the condition twice: f(x + 2a) = f(x), so the period is 2a; then use the period to find f far away or to add up over whole periods. | trap: Taking a itself as the period.
  variants: f(x + a) = -f(x): period 2a; f(x) + f(x + 1) = 2: period 2, used over several periods; graph symmetric about two vertical lines: period is twice the gap

## Functional equations

### Exponential-type equations f(x+y) = f(x)f(y) and additive equations
- **RF27 Additive equation f(x+y) = f(x) + f(y): f(n) = n f(1), then sum an AP** (level 1-4, real E/M/H 1/2/1, n=5, 2019-26: 4, last 2024, imp 1.748, picture no 0%)
  idea: The equation makes f linear on the integers, f(n) = n f(1); put this into the sum or condition and use AP or telescoping sums. | trap: Using the wrong range for the sum (k = 1..n-1 versus 1..n); not splitting f(n)/(n(n+1)(n+2)) into telescoping pieces.
  variants: sum of f(r), r = 1..n; sum up to n-1 equals a number: find n; f(6) given: find f(2) f(3) (easy); sum of f(n)/(n(n+1)(n+2)) telescopes (hard); largest lambda keeping a shifted sum below a bound; log twin f(xy) = f(x) + f(y) (not yet in the bank)
  anchor: jee-hostserver001-luy9clgk (medium, 2024)
- **RF28 Exponential equation f(x+y) = f(x) f(y) (or 2 f(x) f(y)): f(n) = f(1)^n, then sum a GP** x2 (level 2-4, real E/M/H 0/5/2, n=7, 2019-26: 7, last 2026, imp 3.906, picture no 0%)
  idea: The equation makes f a geometric sequence on the integers, f(n) = f(1)^n (with f(x+y) = 2 f(x) f(y) it is 2f that is exponential); put it into the sum and use the GP formula. | trap: Missing the factor 2 in f(x+y) = 2 f(x) f(y); using the finite GP formula for an infinite sum or the reverse.
  variants: sum of f(k), k = 1..n equals a number: find n; shifted sum of f(a + k): find a; infinite sum given: find a ratio of values; f(x+y) = 2 f(x) f(y) (hard); differentiable version f = e^(kx) fed into a differential equation and an area (hard); paired with g(x+y) = g(xy), which is a constant function (2026)
  anchor: pyq-jm-2026-01-22-s2-q18 (medium, 2026)

### Functional equations solved by substituting special values
- **RF29 Other functional relations: plug special values or subtract consecutive cases** (level 3-4, real E/M/H 0/0/3, n=3, 2019-26: 3, last 2023, imp 1.167, picture no 0%)
  idea: Choose inputs that kill terms (x = y = 0, y = x, x replaced by 4 - x), or write the relation for n and n-1 and subtract, to get f at the needed points or a simple recurrence. | trap: Using a value outside the stated domain; in a 'sum up to x' relation forgetting it holds only from x = 2.
  variants: f(x+y) + f(x-y) = 2 f(x) f(y) with f(1/2) = -1: f is a cosine, f(k) = 1, then a telescoping sum; two coupled relations between f and g, then an integral by symmetry; f(1) + 2f(2) + ... + x f(x) = x(x+1) f(x): subtract to get a recurrence
  anchor: jee-hostserver001-1ldsf1d3h (hard, 2023)

### Functional equations with f(x) and f of a related argument: elimination
- **RF30 f(x) with f of a partner argument (1/x, k/x, 1/(1-x)): replace and eliminate** x2 (level 2-4, real E/M/H 0/1/4, n=6, 2019-26: 5, last 2026, imp 4.197, picture no 0%)
  idea: Replace x by its partner to get a second equation (a third one for the 3-cycle x -> 1/(1-x) -> (x-1)/x), then solve the linear system for f(x). | trap: Stopping at two equations when the partner map has a cycle of three; arithmetic slips when the two coefficients differ.
  variants: f(x) + 2 f(1/x) = 3x, then solve f(x) = f(-x); partner k/x (24/x, m/(19x)): only two specific values are needed; f(x) + f(1/(1-x)) = 1 + x: three equations (hard); parameters in the coefficients, answer independent of them (hard); f found, then a limit as x -> 0 (hard)
  anchor: pyq-jm-2026-01-24-s2-q12 (hard, 2026)

### Determining a function of assumed form from given conditions
- **RF31 Polynomial (or given form) fixed by its values or conditions: equations in the coefficients** (level 2-4, real E/M/H 0/2/3, n=5, 2019-26: 5, last 2023, imp 2.068, picture no 0%)
  idea: Write the general form of the stated degree, turn each condition into an equation in the coefficients (compare coefficients for composites) and solve; when f(k) equals a formula at several k, build a helper polynomial with those roots. | trap: Using more unknowns than the degree allows; missing the helper-polynomial shortcut and drowning in a 4 x 4 system.
  variants: quadratic from three values with a parameter; 2x^n + lambda from two values: find n; degree 2 and degree 1 polynomials from f(g(x)) and g(f(x)) (hard); cubic with f(k) = -2/k at four k: k f(k) + 2 has known roots (hard); (x-p)^2 - q with |f| equal at four AP points (hard)
  anchor: jee-hostserver001-1l54ug8v8 (hard, 2022)
- **RF46 Quadratic-type equation f(x+y) = f(x) + f(y) + (xy term or constant): fix the coefficients** (level 2-4, real E/M/H 0/1/3, n=5, 2019-26: 4, last 2026, imp 3.794, picture no 0%)
  idea: Put x = y = 0 to get f(0), then match the xy coefficient (2a = coefficient of xy) and the constant with the given quadratic form to find the parameters; then sum f(n). | trap: Treating it as the plain additive equation (f linear); a sign slip in 2a = coefficient of xy; forgetting the modulus in the final sum.
  variants: ax^2 + bx + c with f(x+y) = f(x) + f(y) + xy and a + b + c given; coefficients written through a parameter, extra constant +1 (hard); form not given: f(x+y) = f(x) + 2y^2 + y + alpha xy, put x = 0 first (2026)
  anchor: jee-hostserver001-m6w9ob7s (hard, 2025)
- **RF47 Polynomial with f(x) f(1/x) = f(x) + f(1/x): f(x) = 1 + x^n or 1 - x^n** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2025, imp 1.0, picture no 0%)
  idea: This relation forces f(x) = 1 + x^n or 1 - x^n; pick the sign and n from the degree and the extra condition (a value or the stated range), then finish. | trap: Taking only the + sign; ignoring the co-domain or the value that decides the sign.
  variants: degree 2 with all values below 1: f = 1 - x^2, then solve f(K) = -2K (hard); f(3) = 28 type: find f at another point
  anchor: jee2025-jee_main_2025_2801_s2_q20 (hard, 2025)

## Special functions and graphs

### Fractional part function: values, properties and equations
- **RF32 Equations in [x] and {x}: write x = [x] + {x} and case on the integer part** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2024, imp 0.64, picture no 0%)
  idea: Put x = n + f with n an integer and 0 <= f < 1, solve for f in each case of n (and each sign of a modulus), and keep only solutions with f in [0,1). | trap: Accepting a root whose fractional part falls outside [0,1); missing a sign case of the modulus.
  variants: |2a - 1| = 3[a] + 2{a}: sum of all solutions (hard); quadratic in [x] such as [x]^2 + 2[x+2] - 7 = 0: each integer value gives a whole interval of solutions
  anchor: jee-hostserver001-lv7v47tt (hard, 2024)

## Relations and binary operations

### Binary operations: closure, commutativity, associativity, identity and inverse
- **RF33 Binary operations: closure, associativity, identity** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2022, imp 0.41, picture no 0%) OUT OF SYLLABUS: Binary operations (closure, associativity, identity, inverse) were removed from the NCERT and NTA JEE Main syllabus from 2024. Q083 only needs a defined operation evaluated, so a teacher may still allow that form: unsure.
  idea: Check the property directly from the definition x*y; solve for a parameter given an identity | trap: Assuming commutativity gives associativity
  variants: (x*1)*1=x*(1*1) solve for x

### Reflexive, symmetric, transitive and equivalence relations
- **RF34 Checking a relation for reflexive, symmetric, transitive (equivalence)** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2025, imp 1.0, picture no 0%)
  idea: Rewrite the defining condition in a simpler form (sec^2 x - tan^2 y = 1 means tan^2 x = tan^2 y), then test the three properties one by one. | trap: Testing the raw form and missing that it reduces to an equality; checking only two of the three properties.
  variants: relation on an interval defined by a trig equation
  anchor: jee2025-jee_main_2025_2901_s1_q01 (medium, 2025)

## Special functions and graphs

### Greatest integer function: values and sums
- **RF49 Sum of greatest-integer terms: find where the value jumps and count the terms** (level 2-3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: In a sum like [a + k/100] over k the bracket takes only two or three integer values; find the k where it jumps, count the terms on each side and add. | trap: Rounding a negative the wrong way ([-0.34] = -1, not 0); off by one at the jump.
  variants: [-1/3] + [-1/3 - 1/100] + ... + [-1/3 - 99/100] (JEE Main 2019); sum of [(-1)^n n/2] for n = 8 to 100 (JEE Main 2021)

## Ranked by importance

1. RF04 Domain: logarithms (argument, base and nested layers) (6.018)
2. RF05 Domain: sin^-1 or cos^-1 of an expression (-1 <= g(x) <= 1), intersected with the other terms (5.709)
3. RF30 f(x) with f of a partner argument (1/x, k/x, 1/(1-x)): replace and eliminate (4.197)
4. RF18 Counting functions with an equation linking a few values (f(1) + f(2) = f(3) type) (4.061)
5. RF14 Classifying a real formula function: one-one or many-one, onto or into (3.994)
6. RF28 Exponential equation f(x+y) = f(x) f(y) (or 2 f(x) f(y)): f(n) = f(1)^n, then sum a GP (3.906)
7. RF46 Quadratic-type equation f(x+y) = f(x) + f(y) + (xy term or constant): fix the coefficients (3.794)
8. RF02 Pair-sum symmetry f(x) + f(a - x) = constant in a long sum (3.249)
9. RF40 Counting onto functions by inclusion-exclusion (3.012)
10. RF07 Domain and range of f o g: the inner output must fit the outer function (2.968)
11. RF10 Range of step-type functions ([x], ceiling, {x}, signum): work piece by piece (2.786)
12. RF39 Composite of piecewise or modulus functions: split by where the inner value falls (2.56)
13. RF38 Domain when x and [x] sit together inside sin^-1 or cos^-1: case on the integer part (2.5)
14. RF17 Counting one-one and many-one functions (nPm, total minus one-one, a value forced into the range) (2.23)
15. RF44 Self-inverse functions f(f(x)) = x (Mobius with a + d = 0, (c - x^n)^(1/n)) (2.151)
16. RF19 Counting functions under a structural rule (f(mn) = f(m)f(n), g o f = f, symmetric two-variable, chain of subsets) (2.089)
17. RF31 Polynomial (or given form) fixed by its values or conditions: equations in the coefficients (2.068)
18. RF41 Counting functions with a separate condition on each element: multiply the allowed choices (2.05)
19. RF03 Domain: roots, fractions and modulus (intersect every condition) (2.003)
20. RF08 Range of trigonometric expressions (bounded sin and cos) (1.927)
21. RF24 Repeated composition f^n: find the cycle or the pattern and reduce n (1.894)
22. RF27 Additive equation f(x+y) = f(x) + f(y): f(n) = n f(1), then sum an AP (1.748)
23. RF42 Counting increasing or order-constrained functions: choose the image set, the order is forced (1.66)
24. RF22 Finding the inverse function and using its values (1.615)
25. RF15 Classifying a function on the natural numbers given by a rule or by cases (1.599)
26. RF09 Range of a rational function by y = f(x) and discriminant >= 0 (1.512)
27. RF11 Range of a log, exponential or inverse-trig of an inner expression (1.352)
28. RF43 Solving f(x) = f^-1(x): for an increasing f the meeting points lie on y = x (1.25)
29. RF13 Finding the co-domain (or set) that makes f onto: co-domain = range (1.219)
30. RF29 Other functional relations: plug special values or subtract consecutive cases (1.167)
31. RF12 Greatest and least values by squaring, AM-GM or a known peak (1.152)
32. RF01 Substituting a value or a related expression into the formula and simplifying (1.091)
33. RF47 Polynomial with f(x) f(1/x) = f(x) + f(1/x): f(x) = 1 + x^n or 1 - x^n (1.0)
34. RF34 Checking a relation for reflexive, symmetric, transitive (equivalence) (1.0)
35. RF21 Finding an unknown function from a given composite (0.984)
36. RF36 Domain with the greatest integer [x] alone: solve for the integer, then turn back into x-intervals (0.84)
37. RF37 Domain: a condition on the VALUE of an inverse-trig function (under a root, in a denominator, inside another inverse trig) (0.737)
38. RF06 Domain: cosec^-1 or sec^-1 (needs |g(x)| >= 1, the opposite of sin^-1) (0.655)
39. RF23 One-one and onto behaviour of a composition (invertibility statements) (0.655)
40. RF32 Equations in [x] and {x}: write x = [x] + {x} and case on the integer part (0.64)
41. RF25 Even and odd functions: testing with f(-x) and using the symmetry (0.423)
42. RF20 Evaluating a composite directly (right order, then solve or simplify) (0.344)
43. RF16 Image and pre-image of a set under a function (0.21)
44. RF45 Writing a function as even part + odd part (0.21)
45. RF26 Period of trigonometric expressions and spotting a non-periodic one (0.009)
46. RF35 Function defined only at whole numbers (nPr, nCr): finite domain, list the range (0.007)
47. RF48 Period from a functional condition (f(x+a) = -f(x), f(x) + f(x+a) = constant) (0)
48. RF49 Sum of greatest-integer terms: find where the value jumps and count the terms (0)
