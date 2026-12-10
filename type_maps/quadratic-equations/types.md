# Quadratic Equations and Inequalities (Mathematics): type map, 48 types

Real JEE Main 2019-26: 154 questions, easy/medium/hard 3/43/55 %, pictures 0%. Anchors (44 types): 0/45/55 %. In scope 47 types, 6 asked twice -> 53 questions if every type is asked; pictures: yes 0 types, depends 0.

Reviewer verdict: major fixes. 8 splits (32 to 41 types) plus 6 added = 47 in scope. Q173, Q176, Q183 are Complex Numbers questions: left unplaced on purpose, no types added. Re-placed 2026 questions of split types too. Least important, drop first: QE06c, QE22, QE31, QE37, QE38, QE21, QE01, QE05 (a Vieta + tan(A+B) combo, kept only because it recurs), QE09, QE02b, QE04b. Unsure: QE12/QE13 overlap the Complex Numbers map (keep one there, not both); QE29 and QE18/QE19 kept as in scope. Teacher to check: evidence years for QE34 and QE38, and whether QE08 repeated-root questions (Q030, Q052, Q089) deserve their own type.

Level = band 1-4 by the level rule; real E/M/H = Bhokal difficulty of the type's real questions (easy 1-2, medium 3, hard 4-5). Picture: yes = draw it; depends = only when the set-up must be seen; no = words. x2 = ask twice in a chapter test.

## Solving quadratic equations and equations reducible to them

### Solving a quadratic equation: factorisation, formula and completing the square
- **QE01 Solve a quadratic or use a given root** (level 1-2, real E/M/H 0/0/1, n=3, 2019-26: 1, last 2026, imp 1.425, picture no 0%)
  idea: A root satisfies the equation, so substitute it to fix the unknown, then factorise or use the formula; match the roots with the values the question names. | trap: Stopping after the parameter, or matching the roots with the wrong value (sign of tan A in a triangle).
  variants: substitute a given root to find the parameter; factorise and match roots with a named value; hard: parameter fixed through an A.P. condition first, then judge the roots
  anchor: pyq-jm-2026-01-28-s2-q05 (hard, 2026)
- **QE21 Infinite repeating expression (continued fraction or nested radical)** (level 3, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2021, imp 0.655, picture no 0%)
  idea: The repeating tail equals the whole value x, so x satisfies a quadratic (period two: x=4+1/(5+1/x)); keep the root with the right sign. | trap: Picking the negative root, or using a one-step tail for a period-two pattern.
  variants: period-two continued fraction value (hard)
  anchor: jee-hostserver001-5gwO0y8VqkWaKc4sGK1kmjavirx (hard, 2021)
- **QE22 Rational equation with a hidden structure** (level 3-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2022, imp 0.819, picture no 0%)
  idea: Spot the structure before expanding: telescoping partial fractions (1/(AB)=(1/(B-A))(1/A-1/B)) or equal ratios (if a/b=c/d then it also equals (a-c)/(b-d)), which collapses the equation to a quadratic. | trap: Cross-multiplying to a quartic, or missing the factor that cannot vanish for real x (x²+x+1), or taking the wrong root for the maximum.
  variants: telescoping sum equal to a number (hard); equal-ratio equation of two quadratics (hard)
  anchor: jee-hostserver001-1l6p0or7p (hard, 2022)
- **QE33 Word problem modelled as a quadratic** (level 2, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2026, imp 1.25, picture no 0%)
  idea: Name the unknown, turn the story (work rate 1/x+1/(x+d)=1/T, speed-time, ages, areas) into an equation that clears to a quadratic, and keep the root that makes sense. | trap: Adding times instead of rates, or keeping the negative root.
  variants: two workers work-rate equation (hard)
  anchor: pyq-jm-2026-01-23-s1-q12 (hard, 2026)

## Nature of roots

### Discriminant and nature of roots
- **QE02a Discriminant condition for the nature of roots** (level 2-3, real E/M/H 0/4/2, n=7, 2019-26: 6, last 2025, imp 4.385, picture no 0%)
  idea: D=b²-4ac decides: D=0 equal roots (line touches curve), D<0 no real root, D>=0 real; turn the stated nature into a condition on the parameter. | trap: Forgetting the case where the leading coefficient vanishes, roots of a rational equation that hit an excluded value, or missing that D<=0 for a sum of squares forces each square to be zero (Q124).
  variants: no real or equal roots for a parameter; nature of roots of a sides-of-a-triangle quadratic; one root given, then equal roots of a second equation; hard: sum-of-squares or triangle condition forces extra constraints
  anchor: jee-hostserver001-m6qhg3al (medium, 2025)
- **QE02b Root by inspection: coefficients add to zero** (level 2-3, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2025, imp 1.0, picture no 0%)
  idea: If a+b+c=0 then x=1 is a root (a-b+c=0 gives x=-1) and the other root is c/a; an equal-roots condition then means c/a=1. | trap: Expanding the discriminant of a cyclic expression such as a(b-c)x²+b(c-a)x+c(a-b) instead of spotting the root 1.
  variants: a+b+c=0 gives root 1; equal roots of a cyclic-coefficient equation (hard)
  anchor: jee2025-jee_main_2025_2301_s1_q24 (hard, 2025)

### Rational, irrational and integer roots
- **QE03 Integer or rational roots of a quadratic** (level 2-3, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2025, imp 1.64, picture no 0%)
  idea: Integer roots need D to be a perfect square, or use S and P with integer factor pairs and the stated divisibility conditions. | trap: Checking only D>=0 and not that D is a perfect square; missing factor pairs or the minimum-lambda condition.
  variants: number of n making roots integers (D perfect square); natural-number roots with S and P divisibility (hard)
  anchor: pyq-jm-2024-01-30-s1-q28 (hard, 2024)

## Relations between roots and coefficients

### Sum and product of roots and symmetric expressions of the roots
- **QE04a Symmetric expression of the roots through S and P** x2 (level 2-3, real E/M/H 0/3/4, n=10, 2019-26: 7, last 2026, imp 3.804, picture no 0%)
  idea: Rewrite the asked expression in S=α+β and P=αβ (α²+β²=S²-2P, α³+β³=S³-3PS, 1/α+1/β=S/P, (α-β)²=S²-4P) after the data fix S and P. | trap: Solving for the roots, a sign slip in S=-b/a, or not using the AP/GP data on the coefficients first.
  variants: value of a symmetric expression from S and P; given power or reciprocal condition fixes S and P; complex coefficients with a given difference of roots (hard); coefficients in A.P. or G.P. that fix the roots
  anchor: pyq-jm-2026-04-05-s1-q01 (hard, 2026)
- **QE04b Non-symmetric expression: use the root's own equation** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2020, imp 0.262, picture no 0%)
  idea: When the expression treats α and β differently (β in terms of α, or a high power of α alone), use aα²+bα+c=0 to lower the power and β=S-α or β=P/α to swap roots. | trap: Trying S and P alone on an expression that is not symmetric, or a sign slip when replacing α².
  variants: expression in one root only: reduce with its own equation
  anchor: jee-hostserver001-2VBumVZIDcyB2i8HAGjgy2xukg0cjhh6 (medium, 2020)
- **QE04c Two equations tied through their roots, or roots equal to the coefficients** (level 2-3, real E/M/H 0/0/2, n=3, 2019-26: 2, last 2026, imp 1.517, picture no 0%)
  idea: Write Vieta for every equation; the shared or transformed roots (1/α, α/2, 2β, or the roots p and q being the coefficients) give simultaneous equations for the unknowns. | trap: Dropping a solution branch (p=0 or q=0), or applying Vieta to only one of the equations.
  variants: roots equal to the coefficients; two equations whose roots are transformed forms of each other (hard); condition on 1/alpha and 1/beta linking two quadratics (hard)
  anchor: pyq-jm-2026-04-02-s2-q01 (hard, 2026)
- **QE05 Roots are tan A and tan B: feed S and P into tan(A+B)** (level 2-3, real E/M/H 0/0/1, n=4, 2019-26: 1, last 2020, imp 0.451, picture no 0%)
  idea: With roots tan A and tan B, tan(A+B)=S/(1-P); the angle condition on A+B then becomes a relation among the coefficients. | trap: Using S/(1+P), or missing that A+B is fixed by the triangle (R=90 degrees gives P/2+Q/2=45 degrees).
  variants: tan A and tan B roots with a triangle angle; roots tan 30 and tan 15 style numbers; hard: angle sum fixed (R=90) or tan^2 x equation with two roots
  anchor: jee-hostserver001-B9WR7JawEEY279wmzL7k9k2k5e2h7g2 (hard, 2020)
- **QE14 Optimise a root-based quantity over a parameter** (level 3, real E/M/H 0/2/1, n=4, 2019-26: 3, last 2025, imp 1.787, picture no 0%)
  idea: Write S and P in the parameter, express the asked symmetric quantity as a function (usually a quadratic) of the parameter, then use the vertex within the parameter's allowed range. | trap: Ignoring the allowed range of the parameter (D>0, |cosθ|<=1) or taking the maximum for the minimum.
  variants: minimum of sum of squares of roots over a parameter; sum of cubes minimised in lambda (hard); roots of a trigonometric-parameter quadratic (hard)
  anchor: jee-hostserver001-1l6hxh4o8 (medium, 2022)

### Conditions linking the roots: ratio, multiple, power and difference
- **QE06a One root is a multiple or power of the other (ratio of roots)** (level 2-3, real E/M/H 0/1/2, n=4, 2019-26: 3, last 2026, imp 1.675, picture no 0%)
  idea: Take the roots as α and kα (or α and α³, or ratio λ with λ+1/λ=S²/P-2), write S and P, and eliminate α to get the condition on the coefficients. | trap: Using only one assignment of the roots, losing a value of the parameter, or not checking that the roots are real.
  variants: one root twice the other; one root the cube of the other; ratio lambda of roots with a parameter (hard)
  anchor: pyq-jm-2026-04-06-s1-q02 (hard, 2026)
- **QE06b Difference of the roots** (level 2-3, real E/M/H 0/1/3, n=6, 2019-26: 4, last 2026, imp 5.019, picture no 0%)
  idea: |α-β|=√D/|a|, that is (α-β)²=S²-4P; a given difference, a bound on it, consecutive roots or 1/α-1/β=(β-α)/P all become a condition on D. | trap: Forgetting |a| in the denominator, the sign when α<β is stated, or not first collecting a long sum into ax²+bx+c.
  variants: difference of roots fixed by D; integer roots from a sum of products equation (hard); alpha<beta ordered roots with a lambda parameter (hard)
  anchor: pyq-jm-2026-01-21-s2-q15 (hard, 2026)
- **QE06c Root set closed under a map (α a root means g(α) is a root)** (level 4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2021, imp 0.328, picture no 0%)
  idea: The map sends the two-element root set into itself, so list the cases: each root fixed, the roots swapped, or both mapped to one root (repeated root allowed), and count the (a,b) pairs. | trap: Counting only the fixed-point case, or missing the repeated-root cases.
  variants: count pairs (a,b) when roots map into the root set (hard)
  anchor: jee-hostserver001-1kto6yf27 (hard, 2021)

### Forming an equation from given roots or transformed roots
- **QE07 Form an equation from given or transformed roots** (level 2-3, real E/M/H 0/3/2, n=7, 2019-26: 5, last 2024, imp 2.357, picture no 0%)
  idea: The new equation is x²-(new sum)x+(new product)=0, with the new sum and product computed from the old S and P (or from the found roots); a surd root needs its conjugate. | trap: Reusing the old S and P, the sign of the middle term, or forgetting to normalise the leading coefficient.
  variants: new equation from roots like alpha+1/beta; roots given as the squares or reciprocals plus one (hard); numbers from arithmetic and geometric mean; new equation from roots 2 and 6 of a parametric equation
  anchor: jee-hostserver001-luy6z57u (medium, 2024)

### Common roots of two quadratic equations
- **QE08 One common root of two quadratics** x2 (level 2-4, real E/M/H 0/1/7, n=10, 2019-26: 8, last 2023, imp 3.03, picture no 0%)
  idea: The common root satisfies both equations, so combine them to kill the square term or the unknown constant, get the common root, then put it back (Vieta gives the other roots). | trap: Assuming both roots are common, keeping a common root the question excludes, or forgetting that a repeated root of one equation is -b/2a.
  variants: common root of two parametric quadratics; roots sharing alpha across three equations (hard); repeated root equation linked with another quadratic (hard); numerical value of lambda from alpha,beta,gamma chain (hard)
  anchor: jee-hostserver001-1ldsu3cx2 (hard, 2023)
- **QE09 Both roots common: proportional coefficients** (level 3-4, real E/M/H 0/0/1, n=2, 2019-26: 1, last 2024, imp 0.695, picture no 0%)
  idea: If a real-coefficient quadratic has a non-real root in common with another, the conjugate is common too, so the coefficients are proportional. | trap: Treating it as a single common root and eliminating, or not checking that D<0 to justify the proportionality.
  variants: proportional coefficients for a common non-real root; hard: coefficient sums of expansions feeding a common-root condition
  anchor: pyq-jm-2024-01-31-s1-q01 (hard, 2024)

### Power sums αⁿ+βⁿ and recurrence relations
- **QE10a Collapse a combination of power sums with the recurrence** x2 (level 2-3, real E/M/H 1/4/5, n=11, 2019-26: 10, last 2025, imp 5.485, picture no 0%)
  idea: Each root satisfies ax²+bx+c=0, so a·p(n+2)+b·p(n+1)+c·p(n)=0 for αⁿ+βⁿ, αⁿ-βⁿ or any c1·αⁿ+c2·βⁿ; match the asked combination to this and it collapses to a ratio of coefficients. | trap: Expanding the powers, a sign slip when moving terms, or thinking the recurrence fails for αⁿ-βⁿ or unequal weights.
  variants: alpha^n+beta^n combination collapses by recurrence; Sn=c1 alpha^n+c2 beta^n ratio; two quadratics with a recurrence link (hard); alpha^n-beta^n with surd roots (hard)
  anchor: jee-hostserver001-lvb2952b (medium, 2024)
- **QE10b Compute a power sum by stepping up** (level 2-3, real E/M/H 0/3/0, n=3, 2019-26: 3, last 2021, imp 0.918, picture no 0%)
  idea: Start from p0=2, p1=S and step with p(n+1)=S·p(n)-P·p(n-1), or square repeatedly (α⁴+β⁴=(α²+β²)²-2P²), to reach the value asked. | trap: Starting with p0=1, a sign slip in P, or not using a neighbouring pair of terms that is given.
  variants: alpha^8+beta^8 by squaring; p_k with alpha+beta=1 stepping up; Fibonacci-type p_k linear combination
  anchor: jee-hostserver001-1ks09h31j (medium, 2021)
- **QE11 Recover the equation from given power sums** (level 3, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2025, imp 2.0, picture no 0%)
  idea: Put the given consecutive power sums into p(n+1)=S·p(n)-P·p(n-1) to solve for S and P (or a, b), then answer about the equation or its reciprocal roots. | trap: Mixing αⁿ+βⁿ with αⁿ-βⁿ, or using the reciprocal roots' S and P un-inverted (S/P and 1/P).
  variants: P10, P9, P8 given: find S and P; hard: complex roots with imaginary part order
  anchor: jee2025-jee_main_2025_02apr_s1_q02 (medium, 2025)

## Complex numbers

### Power sums αⁿ+βⁿ and recurrence relations
- **QE12 High power of non-real roots: polar form or cycle** (level 3-4, real E/M/H 0/1/3, n=4, 2019-26: 4, last 2024, imp 1.992, picture no 0%)
  idea: For non-real roots write r·e^(±iθ) (r²=P, cosθ=S/(2√P)) so αⁿ+βⁿ=2rⁿcos(nθ), or find the cycle (α³ real, α⁶=1) and reduce the index. | trap: Running the recurrence 20+ steps, dropping the factor rⁿ, or a slip in the multiple of 2π.
  variants: alpha^14+beta^14 by polar form; alpha^23-style ratio with 6-cycle (hard); index reduced by the cycle alpha^6=1 (hard)
  anchor: pyq-jm-2024-01-29-s2-q26 (hard, 2024)

### Cube roots and nth roots of unity
- **QE13 Roots of unity and cyclic sums** (level 3, real E/M/H 0/3/2, n=5, 2019-26: 5, last 2022, imp 1.737, picture no 0%)
  idea: Roots of x²+x+1, x⁴+x²+1, x⁴+x³+x²+x+1 are roots of unity: powers cycle with the period (3, 5 or 6) and 1+ω+ω²=0, so reduce the exponent and sum the cycle. | trap: Treating ω as real, a wrong residue of the exponent, or forgetting whether α³ is 1 or -1 (cube root versus primitive sixth root).
  variants: root of x^4+x^2+1 with a long power sum; roots of x^4+x^3+x^2+x+1 raised to powers; polynomial divisibility by x^2+x+1 (hard); sum of 162nd powers of roots of a cubic (hard)
  anchor: jee-hostserver001-1l54aj2cv (medium, 2022)

## Location of roots

### Both roots greater than or less than a given number
- **QE15 Both roots on one side of a number, inside an interval, or of a given sign** (level 3, real E/M/H 0/2/4, n=8, 2019-26: 6, last 2026, imp 5.98, picture no 0%)
  idea: Three conditions together: D>=0, a·f(k)>0 at each bound, and the axis -b/2a on the correct side (for both positive or both negative roots: D>=0 with the signs of S and P). | trap: Leaving out D>=0 or the axis condition, strict versus non-strict ends when roots must be distinct, or a parameter in the leading coefficient.
  variants: both roots positive with a parameter; both roots greater than a number; real roots of x^4-ax^2+9 (hard); set of a with root-bound conditions (hard)
  anchor: pyq-jm-2026-04-04-s2-q05 (hard, 2026)

### Roots on opposite sides of a number and exactly one root in an interval
- **QE16 Roots on opposite sides or exactly one root in an interval** (level 3, real E/M/H 0/2/1, n=3, 2019-26: 3, last 2026, imp 2.024, picture no 0%)
  idea: Exactly one root in (p,q) iff f(p)·f(q)<0; a root on each side of k iff a·f(k)<0; for one root in each of two intervals use the signs of f at the three points. | trap: Reading f(p)f(q)<0 as both roots inside, or missing the case of both roots inside and the boundary f(p)=0.
  variants: one root in an interval for integer k; alpha<1<beta condition; two equations with roots in different intervals (hard)
  anchor: pyq-jm-2026-01-21-s2-q03 (medium, 2026)

## Quadratic expressions, graphs and extreme values

### Quadratic expression always positive or always negative
- **QE17 Quadratic expression positive or negative for every real x** (level 2-3, real E/M/H 0/4/0, n=5, 2019-26: 4, last 2026, imp 2.45, picture no 0%)
  idea: ax²+bx+c>0 for all x iff a>0 and D<0 (<0 for all x iff a<0 and D<0); for a ratio check the numerator against the sign of the denominator; completing the square gives bounds. | trap: Dropping the leading-coefficient condition (and a=0), strict versus non-strict, counting the integers in the interval wrongly.
  variants: positive for all x with a parameter; rational expression positive for all x; probability that quadratic is positive for chosen coefficients; imaginary-root implication for all x
  anchor: pyq-jm-2026-04-02-s1-q23 (medium, 2026)

## Inequalities

### Modulus inequalities
- **QE18 Modulus inequalities and set operations** (level 2-3, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2022, imp 0.819, picture no 0%)
  idea: |x-a|<b means a-b<x<a+b and |x-a|>=b means x<=a-b or x>=a+b; for several modulus terms split at the critical points, then combine the solution sets as intervals. | trap: Writing |x-a|>=b as one interval, wrong open or closed ends, complement errors.
  variants: modulus sets A and B and their union or intersection; fractional modulus inequality with excluded points (hard)
  anchor: jee-hostserver001-1l59jocof (medium, 2022)

### Rational (fractional) inequalities
- **QE19 Rational and quadratic inequalities by sign analysis** (level 3, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2022, imp 0.41, picture no 0%)
  idea: Reduce to the sign of a quotient of factors, use a sign chart, exclude zeros of the denominator, and note factors that never vanish (D<0); for 3^x-type inequalities substitute t. | trap: Cross-multiplying by an unknown sign, including points where the denominator is zero, or mis-signing the always-positive quadratic.
  variants: sign chart of a rational inequality with a never-zero quadratic factor (hard)
  anchor: jee-hostserver001-1l5vz0zg9 (hard, 2022)

## Quadratic expressions, graphs and extreme values

### Finding a quadratic from given conditions
- **QE20a Find a quadratic polynomial from conditions** (level 2-3, real E/M/H 0/3/0, n=5, 2019-26: 3, last 2022, imp 1.301, picture no 0%)
  idea: Write f(x)=ax²+bx+c, or a(x-r)(x-s) when a root is known, and turn each condition (value, remainder f(k)=r, integral) into a linear equation; a missing condition leaves a ratio, which is enough for the roots. | trap: Mixing remainder with root, or trying to find a, b, c fully when only the other root is needed.
  variants: f(a)+f(b)=0 with a known root: ratio of roots; integral condition fixing coefficients; value of f at a point from remainder conditions
  anchor: jee-hostserver001-1l55h39ss (medium, 2022)
- **QE20b Polynomial from f(x)f(1/x)=f(x)+f(1/x)** (level 3, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2025, imp 1.0, picture no 0%) OUT OF SYLLABUS: Functional equation f(x)f(1/x)=f(x)+f(1/x) belongs to the Functions chapter; in the NTA syllabus, but not this chapter's test.
  idea: This identity forces f(x)=1±xⁿ; the degree and the range pick the sign. | trap: Taking 1+x² when the range (-∞,1) needs 1-x².

## Solving quadratic equations and equations reducible to them

### Equations reducible to a quadratic by substitution
- **QE23 Substitute a repeated expression to reach a quadratic** (level 3, real E/M/H 0/1/2, n=3, 2019-26: 3, last 2025, imp 2.328, picture no 0%)
  idea: Spot an expression that repeats (y=x²+4x+3, y=1/√x, or a homogeneous quadratic in two factors), solve the quadratic in y, then return to x within the domain. | trap: Expanding fully, forgetting to return to x, or ignoring the domain of y (y>0).
  variants: repeated expression y substitution; y=1/sqrt(x) substitution counting solutions; homogeneous quadratic in two factors with k (hard)
  anchor: jee-hostserver001-m6ulvpd0 (hard, 2025)
- **QE24a Reciprocal (palindromic) equation: u = t + 1/t** x2 (level 3, real E/M/H 0/2/4, n=6, 2019-26: 6, last 2023, imp 2.535, picture no 0%)
  idea: Coefficients read the same both ways (or t and 1/t are paired): divide by the middle power, set u=t+1/t (or t-1/t), solve the quadratic in u, and accept u only if a real t exists (u>=2 for t=e^x>0, |u|>=2 for real t). | trap: Accepting |u|<2 or negative u when t>0, double counting t=1, or missing the t-1/t version where every u works.
  variants: x^2+1/x^2 and x+1/x equation; e^x palindromic quartic in e^x (hard); number of points where a curve cuts the x-axis; e^4x+4e^3x-58e^2x+4e^x+1 count of roots (hard)
  anchor: jee-hostserver001-ldo7nrak (hard, 2023)

### Exponential and logarithmic equations
- **QE24b Conjugate-surd bases are reciprocals** (level 3, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2024, imp 1.152, picture no 0%)
  idea: (√a+√b)(√a-√b)=1 when a-b=1, so the two terms are t and 1/t: solve t+1/t=k as a quadratic in t and return to x from both roots. | trap: Missing the reciprocal link, keeping only one value of t, or losing the ± when the exponent is x²-4.
  variants: (sqrt3+sqrt2)^x+(sqrt3-sqrt2)^x=10; exponent x^2-4 version (hard)
  anchor: jee-hostserver001-lsaolop2 (medium, 2024)
- **QE25a Exponential equation as a quadratic in t = aˣ** (level 2-3, real E/M/H 1/1/1, n=4, 2019-26: 3, last 2024, imp 1.593, picture no 0%)
  idea: Substitute t=aˣ>0, solve the quadratic (or factor), reject t<=0; the sum of the x-roots is the log of the product of the valid t-roots, and a^f=1 means f=0. | trap: Keeping t<=0, or using the product of all t-roots when one is rejected.
  variants: 8^(2x) quadratic in 8^x; e^x with e^-x terms: sum log p (hard); factored product with exp terms; a^f=1 with a cubic exponent
  anchor: jee-hostserver001-1l5b7s8ay (medium, 2022)
- **QE25b Logarithmic equation reduced to a quadratic** (level 3-4, real E/M/H 0/0/3, n=3, 2019-26: 3, last 2026, imp 1.905, picture no 0%)
  idea: Factor the arguments, use log laws and log_A B=1/log_B A to get one unknown y, solve the quadratic in y, then check every value against base>0, base≠1 and argument>0. | trap: Skipping the domain check, or treating a sum of logs as the log of a sum.
  variants: log base x+3 with changed bases (hard); log with 2^x and 4^x arguments (hard); count of solutions with base-argument logs (hard)
  anchor: pyq-jm-2026-01-23-s2-q05 (hard, 2026)

### Radical (irrational) equations and extraneous roots
- **QE26 Radical equations and extraneous roots** (level 3, real E/M/H 0/0/1, n=2, 2019-26: 1, last 2023, imp 0.619, picture no 0%)
  idea: Isolate or use the conjugate, square, solve, then test every root in the original equation and inside the domain of each radical. | trap: Keeping extraneous roots from squaring or ignoring the domain of the radicals.
  variants: sqrt(2x+1)-sqrt(2x-1)=1; three radicals: count the real roots (hard)
  anchor: jee-hostserver001-1ldpre7c6 (hard, 2023)

### Modulus (absolute value) equations
- **QE27 Modulus equation that is a quadratic in |x|** x2 (level 2-3, real E/M/H 1/2/4, n=8, 2019-26: 7, last 2026, imp 5.05, picture no 0%)
  idea: Replace |x| by t>=0 (using x²=|x|²) and solve the quadratic in t, reject t<0, each t>0 gives two values of x; for a shifted form centre the variable first so that |y-1||y+1|=|y²-1|. | trap: Forgetting the plus or minus, keeping t<0, or counting x=0 twice.
  variants: x^2-|x|-12=0; (x-1)^2-5|x-1|+6=0 shifted centre; |x+1||x+3|-4|x+2|+5=0 (hard); root-of-modulus form with sqrt x (hard)
  anchor: pyq-jm-2026-01-23-s1-q06 (hard, 2026)
- **QE28a One modulus: two cases** (level 2-3, real E/M/H 0/3/1, n=4, 2019-26: 4, last 2025, imp 2.049, picture no 0%)
  idea: Split at the single zero of the modulus (or use t=2ˣ first), solve the two ordinary equations and keep only roots lying in their own case. | trap: Keeping a root outside its case, or forgetting that |g|=h needs h>=0.
  variants: x^2+|2x-3|-4=0; |x^2-8x+15| with a linear term; 2^x with a modulus (hard)
  anchor: jee-hostserver001-m6w9oa13 (medium, 2025)
- **QE28b Several moduli or x|x-a|: interval-by-interval** x2 (level 3-4, real E/M/H 1/2/6, n=9, 2019-26: 9, last 2026, imp 7.066, picture no 0%)
  idea: Mark all critical points, write the equation on each interval (x|x-a| changes the sign of the square term), solve each piece and keep roots inside their interval; with a parameter, compare the piecewise graph with the level -a. | trap: Losing an interval, keeping a root outside its interval, counting a boundary root twice, or choosing the wrong branch of min{ }.
  variants: x|x+a| plus a second modulus; three or four moduli in one equation (hard); x(x^2+...|x-1|...)=0 count of solutions
  anchor: pyq-jm-2026-01-22-s1-q19 (hard, 2026)
- **QE35 Equality case |A+B| = |A|+|B|** (level 3, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2026, imp 1.25, picture no 0%)
  idea: Spot that one side is the modulus of the sum of the terms on the other side; equality holds exactly when A·B>=0 (for |A-B|=|A|+|B| when A·B<=0), so solve one sign inequality instead of a case split. | trap: Doing the full case split and losing an interval, or writing A·B>0 and losing the end points.
  variants: |A+B|=|A|+|B| solution set as intervals (hard)
  anchor: pyq-jm-2026-04-04-s1-q02 (hard, 2026)

### Greatest integer and fractional part equations
- **QE29 Equation in [x] or {x} solved as a quadratic** (level 3, real E/M/H 0/3/1, n=4, 2019-26: 4, last 2026, imp 2.352, picture no 0%)
  idea: Put [x]=n (integer) or {x}=f in [0,1), solve the quadratic, keep only allowed values, then x fills the whole interval [n,n+1). | trap: Treating [x] as x, giving isolated points instead of intervals, or forgetting [x+k]=[x]+k for integer k.
  variants: [x]^2 equation with shifted integer part; two quadratics with [x] and count of roots (hard); values of x filling an interval
  anchor: pyq-jm-2026-01-22-s2-q13 (medium, 2026)

## Polynomial equations of higher degree

### Roots and coefficients of cubic and higher degree equations
- **QE30 Cubic or quartic: Vieta and Newton for all the roots** (level 3-4, real E/M/H 0/2/2, n=4, 2019-26: 4, last 2024, imp 1.889, picture no 0%)
  idea: For degree 3 or 4 use e1, e2, e3 with the signs (-b/a, +c/a, -d/a) and Newton's identities for power sums, and Π(c-αᵢ)=P(c)/a for products of shifted roots. | trap: Wrong signs of e1, e2, e3 for the cubic or quartic, or missing the 3·e3 term in Newton's identity.
  variants: power sums of a quartic's roots (Newton); product of (4+xi^2) shifted roots (hard); cubic with given beta*gamma=1 conditions (hard); symmetric sums with a+b+c, ab+bc+ca, abc given
  anchor: jee-hostserver001-1l58advm7 (medium, 2022)

### Factor theorem, rational roots and solving cubic and quartic equations
- **QE31 Solve a higher-degree equation by factoring** (level 3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2023, imp 0.512, picture no 0%)
  idea: Use the factor theorem, rational-root test or x²=t to split the equation into linear and quadratic factors, and list all roots, including non-real ones, with their moduli. | trap: Dropping x=0 or the non-real pairs, or ordering the roots by size instead of modulus.
  variants: roots of x^7+3x^5-13x^3-15x=0 and moduli sum
  anchor: jee-hostserver001-1ldsgawzn (medium, 2023)

### Number of real roots of a polynomial equation
- **QE32 Count the real roots of a polynomial equation** (level 3-4, real E/M/H 0/2/2, n=4, 2019-26: 4, last 2022, imp 1.556, picture no 0%)
  idea: The zeros of f' cut the line into monotonic pieces; a real root lies in a piece only if f changes sign there, so check the signs of f at the extrema (for t=e^x count only t>0, Descartes' rule or the IVT). | trap: Counting the zeros of f' as roots, not checking the sign of f at the extrema, or counting t<=0 for t=e^x.
  variants: x^4-4x+1 and x^7-7x-2 count via derivative; degree-6 exponential count (hard); degree-8 polynomial with factor structure (hard)
  anchor: jee-hostserver001-1l57o4z2c (medium, 2022)

## Nature of roots

### Conjugate roots of equations with real or rational coefficients
- **QE34 Non-real or surd roots come in conjugate pairs** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2026, imp 1.25, picture no 0%)
  idea: With real coefficients a root p+iq brings p-iq (with rational coefficients p+√q brings p-√q), so the missing root is known and Vieta or the product of factors gives the coefficients. | trap: Using it when the coefficients are not real (or not rational), or forgetting the third root of a cubic.
  variants: real-coefficient cubic with a complex root
  anchor: pyq-jm-2026-04-04-s2-q04 (medium, 2026)

## ?

### ?
- **QE36 Range of a rational quadratic expression for real x** (level 3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: Put y=(ax²+bx+c)/(px²+qx+r), cross-multiply to a quadratic in x and demand D>=0: that inequality in y is the range (for a plain quadratic use the vertex value). | trap: Forgetting to treat the value of y that makes the x² coefficient zero, or reading max for min.
  variants: range of (ax^2+bx+c)/(px^2+qx+r); range of a plain quadratic by vertex
- **QE37 More than two roots: the quadratic is an identity** (level 2, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: A quadratic with more than two roots (true for all x) has every coefficient zero, so solve the coefficient equations together for the parameter. | trap: Setting only D=0, or taking a value that makes only some of the coefficients zero.
  variants: quadratic with three roots is an identity
- **QE38 Sign of f at a point when f has no real roots (reading the parabola)** (level 2-3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: With no real roots f(x) keeps one sign for all x, so a known sign at one point (a+b+c=f(1), c=f(0), a-b+c=f(-1), 4a+2b+c=f(2)) fixes the sign everywhere; with real roots read a, c, -b/2a and D from the graph. | trap: Not recognising a+b+c as f(1), or assuming a>0.
  variants: sign of a+b+c style value when f has no real roots

## Ranked by importance

1. QE28b Several moduli or x|x-a|: interval-by-interval (7.066)
2. QE15 Both roots on one side of a number, inside an interval, or of a given sign (5.98)
3. QE10a Collapse a combination of power sums with the recurrence (5.485)
4. QE27 Modulus equation that is a quadratic in |x| (5.05)
5. QE06b Difference of the roots (5.019)
6. QE02a Discriminant condition for the nature of roots (4.385)
7. QE04a Symmetric expression of the roots through S and P (3.804)
8. QE08 One common root of two quadratics (3.03)
9. QE24a Reciprocal (palindromic) equation: u = t + 1/t (2.535)
10. QE17 Quadratic expression positive or negative for every real x (2.45)
11. QE07 Form an equation from given or transformed roots (2.357)
12. QE29 Equation in [x] or {x} solved as a quadratic (2.352)
13. QE23 Substitute a repeated expression to reach a quadratic (2.328)
14. QE28a One modulus: two cases (2.049)
15. QE16 Roots on opposite sides or exactly one root in an interval (2.024)
16. QE11 Recover the equation from given power sums (2.0)
17. QE12 High power of non-real roots: polar form or cycle (1.992)
18. QE25b Logarithmic equation reduced to a quadratic (1.905)
19. QE30 Cubic or quartic: Vieta and Newton for all the roots (1.889)
20. QE14 Optimise a root-based quantity over a parameter (1.787)
21. QE13 Roots of unity and cyclic sums (1.737)
22. QE06a One root is a multiple or power of the other (ratio of roots) (1.675)
23. QE03 Integer or rational roots of a quadratic (1.64)
24. QE25a Exponential equation as a quadratic in t = aˣ (1.593)
25. QE32 Count the real roots of a polynomial equation (1.556)
26. QE04c Two equations tied through their roots, or roots equal to the coefficients (1.517)
27. QE01 Solve a quadratic or use a given root (1.425)
28. QE20a Find a quadratic polynomial from conditions (1.301)
29. QE33 Word problem modelled as a quadratic (1.25)
30. QE34 Non-real or surd roots come in conjugate pairs (1.25)
31. QE35 Equality case |A+B| = |A|+|B| (1.25)
32. QE24b Conjugate-surd bases are reciprocals (1.152)
33. QE02b Root by inspection: coefficients add to zero (1.0)
34. QE10b Compute a power sum by stepping up (0.918)
35. QE18 Modulus inequalities and set operations (0.819)
36. QE22 Rational equation with a hidden structure (0.819)
37. QE09 Both roots common: proportional coefficients (0.695)
38. QE21 Infinite repeating expression (continued fraction or nested radical) (0.655)
39. QE26 Radical equations and extraneous roots (0.619)
40. QE31 Solve a higher-degree equation by factoring (0.512)
41. QE05 Roots are tan A and tan B: feed S and P into tan(A+B) (0.451)
42. QE19 Rational and quadratic inequalities by sign analysis (0.41)
43. QE06c Root set closed under a map (α a root means g(α) is a root) (0.328)
44. QE04b Non-symmetric expression: use the root's own equation (0.262)
45. QE36 Range of a rational quadratic expression for real x (0)
46. QE37 More than two roots: the quadratic is an identity (0)
47. QE38 Sign of f at a point when f has no real roots (reading the parabola) (0)
