# Integrals (Mathematics): type map, 53 types

Real JEE Main 2019-26: 310 questions, easy/medium/hard 3/37/60 %, pictures 0%. Anchors (51 types): 2/37/61 %. In scope 53 types, 7 asked twice -> 60 questions if every type is asked; pictures: yes 1 types, depends 0.

Reviewer verdict: major fixes. 43 -> 53 types: 7 splits (IN03, IN04, IN17, IN18, IN28, IN36, IN43), IN25+IN26 merged, 3 added (IN44 inverse rectangle, IN45 ln sin x, IN46 quadratic denominator). Drafter's out_of_scope (Q131, Q236) agreed. Unsure: IN33 limit-of-sum is not named in the 2024+ NTA list but was asked in 2024, kept. Misfits to check: Q096 (really by parts), Q006 (plain parts), Q243 (no integral-defined F), Q217. IN39 needs ODE solving. Least important, drop first for the 70 cap: IN43b, IN28c, IN32, IN01, IN09, IN13, IN29, IN45, IN46, IN41, IN12, IN03b.

Level = band 1-4 by the level rule; real E/M/H = Bhokal difficulty of the type's real questions (easy 1-2, medium 3, hard 4-5). Picture: yes = draw it; depends = only when the set-up must be seen; no = words. x2 = ask twice in a chapter test.

## Indefinite integrals: standard forms and substitution

### Standard integrals and rewriting the integrand
- **IN01 Standard formulas after basic rewriting** (level 1-2, real E/M/H 1/1/0, n=4, 2019-26: 2, last 2026, imp 2.064, picture no 0%)
  idea: Recover or simplify the integrand (divide out, find f from f(g(x))=h(x)) until it is a standard form such as 1/(1-x) or 1/sqrt(a^2-u^2), then apply the formula with the inner constant factor. | trap: Integrating f(g(x)) as if g were x, or dropping the 1/k factor from a linear inner term (arcsin(2x/3)).
  variants: f given by f(g(x))=h(x): recover f, then integrate; 1/sqrt(a^2-k^2x^2) with a constant from limits; hard form: f of a Mobius argument, find f first then integrate to A log|1-x|+Bx
  anchor: jee-hostserver001-1ldwx9a09 (medium, 2023)

### Trigonometric identities used before integrating
- **IN02 Trig identity before integrating** (level 1-2, real E/M/H 0/5/1, n=7, 2019-26: 6, last 2024, imp 2.128, picture no 0%)
  idea: Rewrite with a trig identity (half or double angle, power reduction, sin(nx)/sin x as a cosine sum, cot/(cot+cosec)) so every term has a direct antiderivative. | trap: Trying substitution or by parts on the unsimplified form, or wrong power-reduction coefficients.
  variants: power reduction (cos^4 x); half angle in the denominator (1/(1+cos x)); sin(nx)/sin x as a cosine sum; hard form: cot/(cot+cosec) or tan2theta+sec2theta rewritten by identity
  anchor: jee-hostserver001-lsam93zl (medium, 2024)

## Definite integrals: evaluation and special functions

### Changing the variable and the limits
- **IN03a Substitution u=g(x) with g' visible** (level 2, real E/M/H 0/5/4, n=9, 2019-26: 9, last 2024, imp 4.147, picture no 0%)
  idea: The other factor is, up to a constant, the derivative of an inner function (sec x tan x, 2x-1, cosec^2 x, f''(t) beside f'(t)); put u = g(x), change the limits and integrate a power or standard form. | trap: Choosing the wrong inner function, dropping the constant in du, or keeping the old limits (also: simplify e^(k ln x) to x^k first).
  variants: u=g(x) with g' visible (sec x tan x, 2x-1, cosec^2 x); rewrite e^(k ln x) as x^k then substitute; f''(t) beside f'(t) with tangent-angle data; hard form: iterated f(f(f(f(x)))) collapses to a pattern before substituting
  anchor: jee-hostserver001-1lsg3stoy (medium, 2024)

## Indefinite integrals: standard forms and substitution

### Substitution u = f(x) when f'(x) is present
- **IN03b Hidden substitution: build the derivative first** (level 3-4, real E/M/H 0/0/4, n=4, 2019-26: 4, last 2023, imp 1.43, picture no 0%)
  idea: No derivative is visible: multiply and divide (by e^x so t = x e^x appears), regroup the integrand as u^n u' of a product, or choose x = cos 2theta / t = cos x yourself to reach the stated target form. | trap: Trying partial fractions or parts on the raw form; after the substitution, not matching the limits and constants of the target integral.
  variants: multiply and divide by e^x so t=xe^x appears; choose t=cos x or x=cos2theta to reach the target integral; regroup as u^n u' of a product; hard form: no derivative visible, answer needs a second integral or matched limits
  anchor: jee-hostserver001-1lgzzmzjh (hard, 2023)
- **IN04a Divide by a power of x so the bracket's derivative appears** (level 3, real E/M/H 0/0/5, n=6, 2019-26: 5, last 2025, imp 2.484, picture no 0%)
  idea: Divide numerator and denominator by x^k (or push x^k inside the bracket or root) so that the bracket becomes t = a + b x^-m + c x^-n and the numerator is dt. | trap: Expanding the high power, or taking t = the bracket before dividing (no dt appears).
  variants: divide by x^k so bracket becomes a+bx^-m+cx^-n; (x^21+x^14+x^7)(2x^14+3x^7+6)^(1/7); trig version with sin^2 powers inside a root; hard form: all real ones are hard, bracket must be reshaped before dt appears
  anchor: jee-hostserver001-m9dwktzy (hard, 2025)
- **IN06 t = sin x +- cos x substitution** (level 3, real E/M/H 0/1/3, n=4, 2019-26: 4, last 2025, imp 2.737, picture no 0%)
  idea: When (cos x - sin x)dx or (sin x + cos x)dx is present put t = sin x + cos x (or sin x - cos x) and use sin 2x = t^2-1 (or 1-t^2) to reach a standard 1/(a^2-t^2) or 1/sqrt(a^2-t^2) form. | trap: Sign slip between sin 2x = t^2-1 and 1-t^2, or integrating in x with tan(x/2).
  variants: (cos x - sin x) present: t=sin x+cos x, sin2x=t^2-1; (sin+cos) present: t=sin-cos, sin2x=1-t^2; definite form on [0,pi/4] with changed limits; hard form: 9+16 sin2x denominators, sign slip in sin2x
  anchor: jee-hostserver001-m6qi3rgw (hard, 2025)

## Indefinite integrals: parts, partial fractions and special forms

### Rational functions of x^2 and x^n
- **IN04b Palindromic form: t = x + 1/x or x - 1/x** (level 3, real E/M/H 0/0/4, n=4, 2019-26: 4, last 2024, imp 2.017, picture no 0%)
  idea: For (x^2 +- 1) over a reciprocal-symmetric expression (x^4+kx^2+1, sqrt(x^4+a^4), x^3+1/x^3 inside), divide by x^2 and put t = x - 1/x when the numerator has 1+1/x^2, t = x + 1/x when it has 1-1/x^2. | trap: Pairing the wrong t with the numerator sign; for x^2+a^2 forms using t = x + 1/x instead of x + a/x.
  variants: t=x-1/x when numerator is x^2-1; t=x+1/x when numerator is x^2+1; x^3+1/x^3 inside arctan with x^8-x^2; hard form: trig or arctan version hides the palindromic structure
  anchor: jee-hostserver001-jaoe38c1lscnrzev (hard, 2024)

## Indefinite integrals: standard forms and substitution

### Powers of sin x, cos x, tan x and sec x
- **IN05 Trig powers via t=tan x or cot x** (level 2-3, real E/M/H 0/3/4, n=9, 2019-26: 7, last 2026, imp 5.115, picture no 0%)
  idea: For sin^m cos^n with m+n a negative even integer (and sec/cosec fractional powers, 1/(a^2 sin^2+b^2 cos^2)) divide by cos^k to get sec^2 x tan^j x and put t=tan x (or cot x); factor sums like sin^3+cos^3 first. | trap: Using t=sin x or expanding instead of dividing by cos^k; losing the sec^2 x = dt factor.
  variants: sin^m cos^n with m+n negative even: t=tan x or cot x; sin^3+cos^3 in the denominator; fractional powers (sin x)^-11/2 (cos x)^-5/2; hard form: sqrt(sin(x-theta)) shape needing a double substitution
  anchor: pyq-jm-2026-01-22-s1-q23 (hard, 2026)

### Linear ratios of sin x and cos x
- **IN07 Numerator = A*denominator + B*derivative of denominator** (level 2, real E/M/H 0/3/0, n=6, 2019-26: 3, last 2024, imp 1.677, picture no 0%)
  idea: For (p sin x + q cos x)/(a sin x + b cos x), its tan form, or (p e^x + q e^-x)/(a e^x + b e^-x), write numerator = A(den)+B(den') so the integral is Ax + B ln|den|. | trap: Forcing t=tan(x/2) or a sign slip while solving for A and B.
  variants: (p sin x+q cos x)/(a sin x+b cos x); tan form (2-tan x)/(3+tan x); exponential (pe^x+qe^-x)/(ae^x+be^-x); definite value from Ax+B ln|den|
  anchor: jee-hostserver001-luy6z4yq (medium, 2024)

### Weierstrass substitution t = tan(x/2)
- **IN08 Universal substitution for 1/(a + b sin x + c cos x)** (level 2-3, real E/M/H 0/2/1, n=5, 2019-26: 3, last 2024, imp 1.583, picture no 0%)
  idea: For a rational function of sin x and cos x with a linear denominator put t = tan(x/2) (or write a sin x + b cos x = R sin(x+phi) when there is no constant term) and integrate the rational function in t. | trap: Forgetting the 2/(1+t^2) factors or the new limits.
  variants: t=tan(x/2) for 1/(a+b sin x+c cos x); 1/(1-2a cos x+a^2) on [0,pi]; (2+3 sin x)/(sin x(1+cos x)); 1/(cos x+sqrt3 sin x) via R sin(x+phi)
  anchor: jee-hostserver001-1ldpt0own (medium, 2023)

### Substitution for fractional powers and radicals
- **IN09 Conjugate rationalisation of 1/(sqrtA +- sqrtB)** (level 2, real E/M/H 0/2/1, n=3, 2019-26: 3, last 2025, imp 2.152, picture no 0%)
  idea: Multiply by the conjugate so the denominator becomes a polynomial difference and the integrand splits into separate radicals with direct antiderivatives (also x/(sqrt(x+a)-sqrt(x)) and sqrt(x^2+a^2) forms). | trap: Substituting under a sum of two radicals instead of rationalising first.
  variants: 1/(sqrt(3+x)+sqrt(1+x)) by conjugate; x/(sqrt(x+a)-sqrt x) with parameter a; hard form: solve for a from the given value
  anchor: jee-hostserver001-m9e5j1y0 (medium, 2025)
- **IN10 Remove a single radical by substitution** (level 2-3, real E/M/H 0/5/4, n=10, 2019-26: 9, last 2026, imp 6.354, picture no 0%)
  idea: Substitute u = sqrt(linear or ratio), x = t^n (LCM of the fractional powers) or t = sqrt(e^x-1) so the radical becomes rational, then integrate. | trap: Wrong power in the substitution or forgetting dx = n t^(n-1) dt.
  variants: u=sqrt(linear) or x=t^n for fractional powers; x^3 sqrt(3-x^2); t=sqrt(e^x-1); hard form: x^(2/3)+2x^(1/2) needs LCM power then partial fractions
  anchor: jee-hostserver001-m6riijlf (medium, 2025)
- **IN11 Powers whose exponents sum to -2 (binomial forms)** (level 3, real E/M/H 0/0/4, n=5, 2019-26: 4, last 2026, imp 2.808, picture no 0%)
  idea: For (x-a)^p (x-b)^q with p+q=-2 put t=(x-a)/(x-b); for x^m (1+x^n)^p factor out x^n so that t = 1+x^-n and dt appears. | trap: Expanding binomially or choosing t=1+x^n, which does not produce dt.
  variants: (x-a)^p(x-b)^q with p+q=-2: t=(x-a)/(x-b); x^m(1+x^n)^p: factor x^n, t=1+x^-n; 1/((4x+6)sqrt(4x^2+8x+3)) reciprocal substitution; hard form: all real ones hard, exponents like 11/13 and 15/13 must be seen to sum to -2
  anchor: pyq-jm-2026-01-23-s2-q03 (hard, 2026)

### Trigonometric substitution for sqrt(a^2 ± x^2) and sqrt(x^2 − a^2)
- **IN12 Trig substitution for powers of a quadratic or sqrt(1-x^2)** (level 3, real E/M/H 0/0/3, n=4, 2019-26: 3, last 2021, imp 0.881, picture no 0%)
  idea: Complete the square and put x-h = a tan(theta) (or a sin, a sec) for (quadratic)^(3/2), (quadratic)^2 or sqrt(1-x^2)/x^4, then integrate in theta. | trap: Errors back-substituting theta, or applying a reduction formula blindly.
  variants: (x^2+x+1)^-2 with arctan plus rational part; (x^2-2x+4)^(-3/2) by tan substitution; sqrt(1-x^2)/x^4 by x=sin theta; hard form: two-term reduction with coefficients asked
  anchor: jee-hostserver001-1ktepadjh (hard, 2021)

## Indefinite integrals: parts, partial fractions and special forms

### Quadratic expressions: completing the square
- **IN13 (Linear or quadratic)/sqrt(quadratic)** (level 3, real E/M/H 0/0/3, n=3, 2019-26: 3, last 2025, imp 2.512, picture no 0%)
  idea: Write the numerator as A(quadratic)'+B plus a multiple of the quadratic so the integral splits into sqrt(quad) terms and a multiple of 1/sqrt(quad), which is a log after completing the square. | trap: Treating 1/sqrt(quad) as an arctan, or missing the (x+1/2) shift inside the log.
  variants: (2x^2+5x+9)/sqrt(x^2+x+1) split as A quad' + B; sqrt((x+7)/x) form; hard form: three-part split with x+1/2 log shift and constants asked
  anchor: jee-hostserver001-m6v42gc3 (hard, 2025)
- **IN46 (px+q)/(ax^2+bx+c) and 1/(quadratic): complete the square** (level 2, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: For an irreducible quadratic write px+q = A(2ax+b)+B: first part gives A ln(quadratic), second after completing the square gives arctan; if the quadratic has real roots the same step gives a ln ratio. | trap: Giving arctan when the completed square is a difference (should be ln), or dropping the 1/a factor of the arctan.
  variants: (px+q)/(ax^2+bx+c) irreducible: ln plus arctan; 1/(quadratic) with real roots: ln ratio

### Partial fractions
- **IN14 Partial fractions (also after u=x^2, t=e^x, t=tan x)** x2 (level 2-3, real E/M/H 0/4/7, n=11, 2019-26: 11, last 2026, imp 7.201, picture no 0%)
  idea: Reduce to a proper rational function (optionally after u=x^2, t=e^x or t=tan x) and split into A/(x-a) and (Bx+C)/(quadratic) terms with the cover-up rule. | trap: Missing the irreducible-quadratic or repeated-factor term, or a sign slip in the coefficients.
  variants: proper fraction (16x+24)/(x^2+2x-15) by cover-up; after u=x^2 or t=e^x; after t=tan x or trig rewrite (1-5cos^2)/(sin^5 cos^2); hard form: reduce to rational form first, then irreducible-quadratic or repeated factor
  anchor: pyq-jm-2026-01-28-s1-q19 (hard, 2026)

## Definite integrals: evaluation and special functions

### Perfect-square radicals turned into a modulus
- **IN15 Perfect-square radicand: sqrt(A^2) = |A|** (level 2-3, real E/M/H 0/1/1, n=4, 2019-26: 2, last 2024, imp 1.171, picture no 0%)
  idea: Recognise the radicand as a perfect square (1-sin 2x, 1+2 cot x (cosec x+cot x), the squared difference of two reciprocal ratios), take |A| and split where A changes sign. | trap: Writing sqrt(A^2)=A when A changes sign inside the interval.
  variants: sqrt(1-sin2x)=|sin x-cos x| on an interval; ((x+1)/(x-1))^2+((x-1)/(x+1))^2-2 under sqrt; sqrt(1+4sin^2(x/2)-4sin(x/2)) with sign change; hard form: hidden square plus sign change inside the limits
  anchor: jee-hostserver001-1ktbey39j (hard, 2021)

## Indefinite integrals: parts, partial fractions and special forms

### Integration by parts
- **IN16 Integration by parts: ILATE order, repeated or cyclic** (level 2, real E/M/H 0/4/1, n=5, 2019-26: 5, last 2025, imp 2.931, picture no 0%)
  idea: Choose u by ILATE and apply by parts once or repeatedly (tabular) for polynomial x exp/trig, log or inverse-hyperbolic x algebraic, or a cyclic case solved for I. | trap: u and dv the wrong way round, or sign errors in repeated application.
  variants: x^3 sin x or x^5 e^-x^2 repeated by parts; log or inverse-hyperbolic times algebraic; cyclic e^x sin x solved for I; hard form: e^x log(e^x+sqrt(1+e^2x)) on symmetric limits
  anchor: jee-hostserver001-m6t9xsut (medium, 2025)
- **IN17a By parts on an unknown f using given values** (level 2-3, real E/M/H 0/0/2, n=5, 2019-26: 2, last 2025, imp 2.066, picture no 0%)
  idea: For int x f'(x), int x^2 F''(x) or int x^5 f(x^3), integrate by parts so only the given endpoint values, area or antiderivative psi are needed; f is never found. | trap: Trying to find f, dropping the boundary term [x f], or forgetting the inner substitution u = x^3 before parts.
  variants: int x f'(x) from endpoint values; int x^2 F''(x) twice by parts; int x^5 f(x^3) in terms of psi; hard form: F=xf with two integral conditions to combine
  anchor: jee-hostserver001-m6ri1a2g (hard, 2025)
- **IN17b By parts with dv chosen as a hidden derivative** (level 3-4, real E/M/H 0/0/4, n=4, 2019-26: 4, last 2025, imp 2.286, picture no 0%)
  idea: Split the integrand so one factor is exactly the derivative of 1/(x sin x + cos x), 1/(x tan x + 1) or tan^n x/n (sec^2 x tan^(n-1) x), take that as dv; the leftover integral cancels or is trivial. | trap: Using ILATE mechanically, or expanding the square instead of isolating the derivative of the denominator.
  variants: dv=derivative of 1/(x sin x+cos x); dv=derivative of 1/(x tan x+1); tan^n x with sec^2 tan^(n-1) and x f(x); hard form: all real ones hard, hidden derivative must be spotted
  anchor: jee-hostserver001-m6qvb5uy (hard, 2025)

### e^x[f(x) + f'(x)] and exact product forms
- **IN18a Exact derivative of a product: e^x[f+f'] and e^g[f g'+f']** x2 (level 3, real E/M/H 0/1/9, n=11, 2019-26: 10, last 2026, imp 6.234, picture no 0%)
  idea: Rearrange the integrand to e^x(f+f') (after t = ln x if needed) or e^g(f g' + f'), or see f' sec t + f sec t tan t = (f sec t)'; the answer is the product, nothing is integrated. | trap: Integrating term by term; wrong split so the second piece is not the derivative of the first (rational pieces need add-and-subtract).
  variants: e^x(f+f') after t=ln x; e^g(f g'+f') e.g. e^sec x; (1-sin ln t)/(1-cos ln t) by half angle then e^x(f+f'); hard form: add and subtract to make rational or sqrt pieces f and f'
  anchor: pyq-jm-2026-01-23-s1-q11 (hard, 2026)

## Indefinite integrals: standard forms and substitution

### Exponential and logarithmic substitution
- **IN18b x^x family: t = (x/e)^x or x^x** (level 3, real E/M/H 0/1/3, n=4, 2019-26: 4, last 2023, imp 1.496, picture no 0%)
  idea: Since d/dx (x/a)^x = (x/a)^x ln(ex/a), a factor ln x or ln(ex/a) beside (x/e)^kx, (e/x)^x or x^x means put t = that power; the integral becomes int t^(k-1) dt. | trap: Treating x^x as a power or an exponential; sign slip for the reciprocal (e/x)^x, whose derivative carries a minus.
  variants: t=(x/e)^x with ln x beside (x/e)^2x+(e/x)^2x; e^x x^x(2+ln x); (x/2)^x+(2/x)^x with ln(ex/2); hard form: reciprocal power derivative carries a minus
  anchor: jee-hostserver001-1lgvpqqkm (hard, 2023)

### Inverse trigonometric functions inside the integrand
- **IN19 Simplify an inverse-trig integrand first** (level 3, real E/M/H 0/3/3, n=7, 2019-26: 6, last 2026, imp 3.981, picture no 0%)
  idea: Use inverse-trig identities (tan^-1 a - tan^-1 b, cot^-1 = pi/2 - tan^-1, sin^-1 sqrt(x/(1+x)) = tan^-1 sqrt(x), cos(2 cot^-1 ...)) to collapse the integrand before integrating. | trap: Integrating the inverse function by parts when an identity collapses it, or a wrong branch.
  variants: tan^-1 a - tan^-1 b collapse on [0,1]; cot^-1(1+x+x^2); cos(2 cot^-1 sqrt((1-x)/(1+x))); f'=tan^-1(sec x+tan x)
  anchor: jee-hostserver001-luxwehsa (medium, 2024)

## Definite integrals: evaluation and special functions

### Evaluating a definite integral from its antiderivative
- **IN20 Direct evaluation, then solve for a parameter** (level 1-2, real E/M/H 0/4/2, n=6, 2019-26: 6, last 2024, imp 2.361, picture no 0%)
  idea: The antiderivative is immediate (polynomial, e^kx, simple partial fraction); evaluate between the limits and use the resulting equation with the other given conditions to find the unknown or a sum over a family. | trap: Treating one integral condition as enough for two unknowns; sign slip at the lower limit when it is negative.
  variants: polynomial or e^kx antiderivative then solve a constant; family S_k recursion; a_n over a set of n; real part of a complex number then integral of sin
  anchor: jee-hostserver001-1lsg47bl6 (medium, 2024)

## Properties of definite integrals

### Even and odd functions on symmetric limits
- **IN21 Even and odd parts on symmetric limits** (level 2, real E/M/H 1/2/6, n=11, 2019-26: 9, last 2026, imp 4.936, picture no 0%)
  idea: Show part of the integrand is odd (log(x+sqrt(x^2+1)), ln((2+sin x)/(2-sin x)), odd x even, g odd times odd) so it integrates to 0, and double the even part; shift the limits to symmetric first if needed. | trap: Assuming parity without checking f(-x), or forgetting to double the even part.
  variants: odd part vanishes on symmetric limits (log(x+sqrt(x^2+1))); x+pi/4 shift split into even and odd; g odd times log((1-t)/(1+t)); hard form: |x| inside sine plus odd x^11 term
  anchor: pyq-jm-2026-01-21-s1-q05 (hard, 2026)

### f(x)/(1 + k^x) type integrals on symmetric limits
- **IN22 1/(1+k^g(x)) pairing on symmetric limits** x2 (level 2-3, real E/M/H 0/5/10, n=15, 2019-26: 15, last 2026, imp 9.028, picture no 0%)
  idea: For int h(x)/(1+k^g(x)) with g odd about the reflection point and h symmetric, add the integral to its reflection (1/(1+k^g)+1/(1+k^-g)=1) to get half of int h, then evaluate. | trap: Integrating the exponential denominator directly, or forgetting the half and that h must be symmetric.
  variants: h(x)/(1+e^x) on symmetric limits; other base 5^x with limits from a curve intersection; 32cos^4 x/(1+e^sin x); hard form: sqrt(|x|-x) and e^x/e^-x blend need parity splitting
  anchor: pyq-jm-2026-04-06-s1-q18 (hard, 2026)

### King property: replacing x by a+b−x
- **IN23 King property: ratio f(x)/(f(x)+f(a+b-x))** (level 2, real E/M/H 1/4/1, n=8, 2019-26: 6, last 2025, imp 3.59, picture no 0%)
  idea: When the denominator is f(x)+f(a+b-x), I and its reflection add to int 1, so I=(b-a)/2; first find a+b from the logs, domain or squared factor such as (6-x)^2. | trap: Miscomputing a+b or trying to integrate the ratio directly.
  variants: f(x)/(f(x)+f(a+b-x)) = (b-a)/2 with a+b from logs; (cos x)^n/(sin^n+cos^n); log x^2/(log x^2+log(x^2-44x+484)) with (22-x)^2 hint
  anchor: jee-hostserver001-m6srn17x (medium, 2025)
- **IN24 King property: I + reflected I is simple** (level 3, real E/M/H 2/1/5, n=10, 2019-26: 8, last 2024, imp 3.524, picture no 0%)
  idea: Replace x by a+b-x and add: the sum is constant or simple because g(x)+g(a+b-x)=c is given or follows from f'(x)=f'(a-x), the integrand is odd about the midpoint (answer 0), or sin^3+cos^3 factors over sin+cos; then 2I = that easy integral. | trap: Missing that f'(x)=f'(a-x) means f(x)+f(a-x)=f(0)+f(a); not testing oddness about the midpoint before integrating a cube root.
  variants: f(x)+f(pi-x)=const given; sin^3x/(sin x+cos x) pair; x^2 sin x cos x/(sin^4+cos^4); hard form: (2x^3-3x^2-x+1)^(1/3) with midpoint symmetry
  anchor: jee-hostserver001-jaoe38c1lsd4ywg3 (hard, 2024)
- **IN45 int_0^(pi/2) ln sin x = -(pi/2) ln 2 and integrals reduced to it** (level 3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: Use King plus sin 2x = 2 sin x cos x (and int_0^pi = 2 int_0^(pi/2)) to get the ln sin x value, or reduce ln(tan x + cot x), x cot x by parts, ln(1+tan x) on [0,pi/4] to it or to (pi/8) ln 2. | trap: Trying by parts on ln sin x directly; sign of the result (the value is negative); wrong factor when halving the range.
  variants: int_0^(pi/2) ln sin x via King; ln(1+tan x) on [0,pi/4]; x cot x or ln(tan+cot) reduced to it

### Integrals of x·f(sin x) from 0 to π
- **IN25 int x g(x) with g symmetric about the midpoint (x f(sin x) on [0, pi] included)** (level 2-3, real E/M/H 0/2/7, n=15, 2019-26: 9, last 2026, imp 7.655, picture no 0%)
  idea: If g(a+b-x)=g(x) then int_a^b x g = ((a+b)/2) int_a^b g; on [0,pi] with g=f(sin x) this is (pi/2) int f = pi int_0^(pi/2) f; find the midpoint from side data if hidden, then finish the x-free integral. | trap: By parts on x f(sin x); applying it when g is not symmetric (cos x odd power, limits -pi to pi need the odd part removed first); wrong midpoint.
  variants: int_0^pi x f(sin x) = pi/2 int f; (x+3) sin x/(1+3cos^2 x) with extra odd piece; 8x/(4cos^2 x+sin^2 x); hard form: x|sin pi x| summed r=1..20 with period count
  anchor: pyq-jm-2026-01-28-s1-q24 (hard, 2026)

### Periodic functions and integrals over many periods
- **IN27 Periodic integrand over many periods** x2 (level 3, real E/M/H 1/3/7, n=12, 2019-26: 11, last 2026, imp 5.782, picture no 0%)
  idea: Find the period (|sin x|, x-[x], f(x)+f(x+k)=c giving period 2k, parity of [x]) and use int_0^(nT) f = n int_0^T f, evaluating one period and any leftover piece. | trap: Using the wrong period (pi vs 2 pi, 1 vs 2) or an incomplete last period.
  variants: |sin x| or sin^4+cos^4 over multiples of pi; fractional part x-[x] with period 1; f(x)+f(x+k)=n gives period 2k; hard form: nested x^(1/3)-[x^(1/3)] mixed with theta integral
  anchor: pyq-jm-2026-01-22-s2-q24 (hard, 2026)

## Definite integrals: evaluation and special functions

### Splitting the interval: modulus, piecewise, min and max functions
- **IN28a Single modulus: split at the roots** (level 2, real E/M/H 1/7/2, n=11, 2019-26: 10, last 2025, imp 5.08, picture no 0%)
  idea: Find the zeros of the expression inside |.| that lie in the interval (polynomial, ln x, trig, x sin(pi x), e^-a|x|), integrate each piece with its sign; for |trig| use the period to count equal pieces. | trap: Missing a root inside the interval, including a root outside it, or integrating without the modulus (answer 0 or too small).
  variants: |log x| or |x sin pi x| split at roots; |sin 2x| using the period; greatest integer plus sin|4x-pi/12|; hard form: many roots of x sin pi x
  anchor: jee-hostserver001-1ldu6241m (medium, 2023)
- **IN28b Nested, added or composed moduli: build the piecewise function** (level 3, real E/M/H 1/4/0, n=5, 2019-26: 5, last 2024, imp 1.836, picture no 0%)
  idea: For ||x-1|-x|, |pi-|x||, f(f(x)) with f=|x-2|, f(|x|)+|f(x)| or a sum of several |x-a|, open the moduli from the inside out on each sub-interval (or draw the graph) and integrate the piecewise-linear result as areas. | trap: Opening only the outer modulus, or using the inner sign on the wrong sub-interval; confusing f(|x|) with |f(x)|.
  variants: ||x-1|-x| or |pi-|x||; f(|x|)+|f(x)| piecewise; sum of several |x-a|; f(f(x)) with f=|x-2|
  anchor: jee-hostserver001-9sxJlaYOooElkHjpOCjgy2xukf0q9pa8 (easy, 2020)
- **IN28c Modulus with a parameter: integral as a function of x** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2023, imp 0.512, picture no 0%)
  idea: In int_a^b |x-t| dt or int e^|x-t| dt the break point t = x moves with the parameter: take cases x<a, a<=x<=b, x>b, get F(x) in each and then find its minimum or value. | trap: Treating x as fixed inside (a,b) only, or minimising one case and missing the symmetric midpoint.
  variants: F(x)=int_0^2 e^|x-t| dt: cases x<0, 0..2, >2 then minimise (hard form)
  anchor: jee-hostserver001-1ldv16kbb (hard, 2023)
- **IN29 max/min of several functions: build the envelope** (level 3-4, real E/M/H 0/1/2, n=3, 2019-26: 3, last 2022, imp 1.229, picture no 0%)
  idea: Compare the functions (running max of t^3-3t, max of |x+k|, max of a rational function and x) to find which is largest on each sub-interval, write the explicit piecewise function and integrate. | trap: Wrong ordering of the functions on a sub-interval or a missed crossing point.
  variants: max of |x+1|..|x+5|; running max of t^3-3t; max of (9-x^2)/(5-x) and x with alpha,beta limits; hard form: max/min values feed the limits
  anchor: jee-hostserver001-1l544p8qe (hard, 2022)

### Greatest integer and fractional part functions in integrals
- **IN30 [g(x)] with non-linear g: breakpoints from g(x)=k** x2 (level 3, real E/M/H 0/2/13, n=17, 2019-26: 15, last 2026, imp 9.129, picture no 0%)
  idea: Find where g(x) crosses each integer k (solve g(x)=k for quadratic, trig, reciprocal or fractional-linear g), take [g]=k on each piece and sum k times the length. | trap: Missing a breakpoint (a value of k) or using [g] at the wrong end of a piece.
  variants: [x^2] on [0,2.4]; [1/e^(x-1)] with logarithmic breakpoints; [x sin x] on symmetric limits; hard form: domain of nested logs gives limits, then [x^2] breakpoints
  anchor: pyq-jm-2026-04-04-s1-q19 (hard, 2026)
- **IN31 Step [x] or [kx] times a smooth function: split at the jumps** x2 (level 2-3, real E/M/H 0/8/6, n=15, 2019-26: 14, last 2026, imp 7.245, picture no 0%)
  idea: On each unit (or 1/k) interval [x] is constant, so split at the jump points, integrate the smooth part piece by piece and sum the pieces (series if the range is long, limit conditions fix any parameter). | trap: Treating [x] as x, or forgetting the first or last partial interval.
  variants: [x]+4 in the denominator on symmetric limits; cos(pi(x-[x/2])); (e^x+e^-x)/[x]!; hard form: [sin x],[cos x] in the denominator piecewise
  anchor: pyq-jm-2026-01-22-s1-q15 (medium, 2026)
- **IN32 Greatest-integer identities [n+t]=n+[t], [t]+[-t]=-1** (level 3, real E/M/H 0/0/4, n=4, 2019-26: 4, last 2021, imp 1.193, picture no 0%)
  idea: Pair x with its reflection (x -> -x or 2a-x) so the integrand becomes [t]+[-t] = -1 for non-integer t, or pull an integer out with [n+t]=n+[t]; no breakpoints are needed. | trap: Using [t]+[-t]=0, or solving for breakpoints of an expression that cannot be solved.
  variants: [[x^2]-cos x] using [n+t]=n+[t]; [x]+[-x]=-1 pairing; [sin2x(1+cos3x)]; hard form: |x|+|x-2| given to find a first
  anchor: jee-hostserver001-AZS5ox5Pdy8Y10mvNF1kmjccvuv (hard, 2021)

## Definite integral as a limit of a sum and as area

### Limits of sums and products turned into integrals
- **IN33 Limit of a sum as a definite integral** (level 2, real E/M/H 0/3/6, n=9, 2019-26: 9, last 2024, imp 3.82, picture no 0%)
  idea: Take 1/n out so the sum is (1/n) sum f(r/n); read the limits from r/n at the first and last term (r up to 2n gives 0 to 2), take logs first for a product, then evaluate the integral. | trap: Upper limit 1 when r runs to 2n or kn; leaving a stray power of n so the sum is not (1/n) f(r/n).
  variants: sum (1/n) f(r/n) with limits 0 to 1; limit with r up to 2n or 2^n; product turned into a log sum; hard form: two-factor denominators n^2+k^2 and n^2+3k^2, or a k parameter
  anchor: jee-hostserver001-1lsg8xaqg (hard, 2024)

## Properties of definite integrals

### Reduction formulas and Beta-type integrals
- **IN34 Beta-type int (1-x^k)^n and I(m,n) identities** (level 3, real E/M/H 0/2/6, n=9, 2019-26: 8, last 2025, imp 4.437, picture no 0%)
  idea: Relate consecutive int_0^1 (1-x^k)^n dx or int t^m (1+ct)^n by parts or the Beta substitution x^k=t to get a ratio such as nk/(nk+1), or use Beta symmetry and I(m,n)=I(m+1,n)+I(m,n+1). | trap: Expanding the power, or wrong constants in the by-parts recurrence.
  variants: int (1-x^k)^n recurrence ratio; I(m,n)=I(m+1,n)+I(m,n+1) Beta symmetry; x(1-x)^n; hard form: find k from a ratio condition on I_n
  anchor: jee-hostserver001-lv5grw2g (hard, 2024)
- **IN35 Recurrence for I_n and telescoping differences** (level 3, real E/M/H 0/0/6, n=8, 2019-26: 6, last 2024, imp 2.581, picture no 0%)
  idea: Derive the relation between consecutive I_n by a trig identity or by parts (I_n+I_(n+2)=1/(n+1), cosec^5 reduction, (ln x)^n, (t^2+a)^-n) and use it for the limit, ratio or progression; or telescope the difference of consecutive terms. | trap: Wrong recurrence coefficients, or evaluating each I_n separately.
  variants: I_n+I_(n+2) recurrence for tan^n; cosec^5 reduction; limit n[I_n+I_(n+2)]; hard form: b_n=int cos^2 nx/sin x by telescoping difference
  anchor: pyq-jm-2024-04-04-s2-mat-22 (hard, 2024)

## Fundamental theorem, integral functions and integral equations

### Leibniz rule: derivative of an integral with variable limits
- **IN36a Derivative of F(x)=int_a^x f with x inside the integrand** (level 2-3, real E/M/H 0/2/1, n=4, 2019-26: 3, last 2026, imp 2.073, picture no 0%)
  idea: Take every x out of the integrand first (expand sin(x-t), split sin x - sin t), then F' = product rule + f(x); use F' for slopes of tangent or normal, or F'' to turn the relation into an equation. | trap: Writing F'(x) = integrand at t = x while x is still inside it (gives 0 or a wrong term).
  variants: F(x)=int_0^x t(sin x - sin t) dt with x outside; tangent or normal slope from F'; int_0^x t^2 sin(x-t) dt equation, count roots; hard form: x-t kernel must be split first
  anchor: jee-hostserver001-kS6QZFldzuh02L2VvE1kmhzjbbd (medium, 2021)
- **IN36b Piecewise function defined by an integral: continuity and differentiability at the junction** (level 3, real E/M/H 0/2/2, n=4, 2019-26: 4, last 2024, imp 1.705, picture no 0%)
  idea: Evaluate the integral branch at the junction (splitting |.| or [.] inside it), match value for continuity and F' = f(junction) for differentiability to fix constants or decide the true statement. | trap: Assuming the integral branch is automatically differentiable where its integrand jumps ([y] at integers), or matching slopes without first matching values.
  variants: f(x)=int_0^x (5+|1-t|)dt branch at x=2; continuity then differentiability; greatest integer [y] inside the integral; hard form: both branches must match value and derivative
  anchor: jee-hostserver001-1lsg420oq (medium, 2024)

### Limits involving integrals
- **IN37 Limit with an integral in the numerator** (level 2, real E/M/H 1/5/3, n=10, 2019-26: 9, last 2025, imp 4.575, picture no 0%)
  idea: For a 0/0 limit whose numerator is int_a^g(x) f, differentiate by Leibniz and apply L'Hopital (or expand), including the (int f^t)^(1/t) form. | trap: Evaluating the integral first, or forgetting the chain factor g'(x).
  variants: 0/0 limit with int_a^x numerator by L'Hopital; x int_0^x f/(e^x^2-1); (int_0^1 (3x+5)^t dx)^(1/t); hard form: parameter from a line slope feeds the limit constants
  anchor: jee-hostserver001-1lsga9myw (medium, 2024)

### Integral equations with variable limits
- **IN38 Variable-limit equation: differentiate to read off f** (level 3, real E/M/H 0/3/5, n=8, 2019-26: 8, last 2025, imp 4.893, picture no 0%)
  idea: Differentiate both sides with respect to the limit variable (Leibniz) and read f (or f' at a point) directly, then evaluate the requested value or sum. | trap: Forgetting the chain factor (2t, 3x^2) or the extra factor t in the integrand.
  variants: g(x^2)=x^4+x^5 so f from derivative with factor t; int_0^t^2 (f+x^2)=4/3 t^3; sum f(r^3) after chain factor 3x^2; evaluate f at a requested point
  anchor: jee-hostserver001-m6ripn67 (hard, 2025)
- **IN39 Variable-limit equation leading to a differential equation** x2 (level 3-4, real E/M/H 0/3/9, n=13, 2019-26: 12, last 2026, imp 10.5, picture no 0%)
  idea: Differentiate to remove the integral and obtain a separable or linear first-order equation for f (also int_0^1 f(lambda x) d lambda by u = lambda x), solve it and fix the constant with the given value. | trap: Dropping the remaining integral term, or forgetting the initial condition.
  variants: int_0^x t f=x^2 f(x): separable equation; f(x)^2=25+int(...) gives linear ODE; int f(tx/36) dt by u=tx/36; hard form: tan(t-x) kernel split then ODE
  anchor: pyq-jm-2026-01-23-s1-q23 (hard, 2026)

### Integral equations with fixed limits and functional relations
- **IN40 Fixed-limit integral equation: constants to solve** (level 3, real E/M/H 0/2/4, n=6, 2019-26: 6, last 2026, imp 3.421, picture no 0%)
  idea: Expand the kernel (sin(x+y), (x-t)), note that each int f(y) times a fixed function is a constant, give f the form A g(x)+B h(x), and solve the linear equations for the constants. | trap: Treating the integral as a function of x, or not splitting the kernel into constants.
  variants: f(x)=x+int_0^1 (x-t) f(t) dt constants; kernel sin(x+y) splits into two constants; f'+f=int_0^2 f then solve ODE; hard form: A g+B h forms with two unknowns
  anchor: pyq-jm-2026-01-24-s2-q24 (hard, 2026)
- **IN41 Reciprocal pairing x <-> 1/x** (level 3, real E/M/H 0/1/3, n=4, 2019-26: 4, last 2025, imp 2.249, picture no 0%)
  idea: Replace x by 1/x (in a functional equation to eliminate f(1/x), or t -> 1/t in F(x)=int_1^x g so that F(x)+F(1/x) is a simple integral), then solve or integrate. | trap: Not using the second equation, or a sign slip in dt = -ds/s^2.
  variants: f(x)+2f(1/x) pair of equations; int_1^x ln t/(1+t) dt gives F(x)+F(1/x); 5f(x)+4f(1/x) then integrate; f and g both reciprocal, combined sum
  anchor: jee-hostserver001-m9fnusw6 (hard, 2025)

### Monotonicity and extrema of F(x) = ∫_a^x f(t)dt
- **IN42 Monotonic and extrema of F(x)=int_a^x f(t)dt** (level 3, real E/M/H 0/3/3, n=6, 2019-26: 6, last 2026, imp 4.562, picture no 0%)
  idea: F'(x)=f(x) (times g'(x) for a variable limit), so critical points are the zeros of f; classify by sign change (even multiplicity gives none) and check endpoints for range. | trap: Ignoring multiplicity or the chain factor 2x, or forgetting endpoints for the range.
  variants: F'(x)=f(x) zeros and range on a closed interval; even multiplicity factors give no extremum; variable upper limit g(x); hard form: huge powers (e^t-1)^11(2t-1)^5... counted by sign change
  anchor: jee-hostserver001-m6qhuiyk (medium, 2025)

## Properties of definite integrals

### Bounds and inequalities for definite integrals
- **IN43a Compare or bound integrals without evaluating** (level 2, real E/M/H 0/1/0, n=3, 2019-26: 1, last 2021, imp 0.505, picture no 0%)
  idea: Order the integrands pointwise on the interval (x^2 > x^3 on (0,1), reversed on (1,2)) or use m(b-a) <= int <= M(b-a) piece by piece to rank integrals or get the largest/smallest possible value. | trap: Using the (0,1) ordering on (1,2), or forgetting a negative exponent reverses the order.
  variants: rank I1..I4 by pointwise comparison; m(b-a)<=int<=M(b-a) piecewise on [0,3]; e^-x^3 vs e^-x^2 on (0,1)
  anchor: jee-hostserver001-LAeG6W8QyF222p0jls1kmm38pjl (medium, 2021)

## Definite integral as a limit of a sum and as area

### Definite integral as signed area and geometric evaluation
- **IN43b Definite integral read as a geometric area** (level 2-3, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2022, imp 0.737, picture yes 50%: graph of sin x and cos x with the enclosed region between two consecutive intersections; region between y=sqrt(2x) and a circle arc)
  idea: Recognise the integrand as a circle arc, triangle or region between curves and evaluate by geometry or by switching dx strips to dy strips. | trap: Sign of the area below the axis; wrong limits after switching to dy.
  variants: area between sin and cos between consecutive intersections; region sqrt(2x)-sqrt(2x-x^2) switched to dy strips
  anchor: pyq-jm-2021-02-25-s1-mat-02 (medium, 2021, picture)
- **IN44 Integral of f plus integral of its inverse = rectangle** (level 3, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2026, imp 1.25, picture no 0%)
  idea: When two integrands are inverse functions and the limits correspond (c=f(a), d=f(b)), int_a^b f + int_c^d f^-1 = b f(b) - a f(a); check the inverse relation and the limits, then just subtract rectangles. | trap: Evaluating each integral by parts and substitution (long), or using the formula when the limits do not match f(a), f(b).
  variants: int f + int f^-1 = rectangle: log2(x^2+4) with sqrt(2^x-4) (hard)
  anchor: pyq-jm-2026-04-02-s1-q25 (hard, 2026)

## Ranked by importance

1. IN39 Variable-limit equation leading to a differential equation (10.5)
2. IN30 [g(x)] with non-linear g: breakpoints from g(x)=k (9.129)
3. IN22 1/(1+k^g(x)) pairing on symmetric limits (9.028)
4. IN25 int x g(x) with g symmetric about the midpoint (x f(sin x) on [0, pi] included) (7.655)
5. IN31 Step [x] or [kx] times a smooth function: split at the jumps (7.245)
6. IN14 Partial fractions (also after u=x^2, t=e^x, t=tan x) (7.201)
7. IN10 Remove a single radical by substitution (6.354)
8. IN18a Exact derivative of a product: e^x[f+f'] and e^g[f g'+f'] (6.234)
9. IN27 Periodic integrand over many periods (5.782)
10. IN05 Trig powers via t=tan x or cot x (5.115)
11. IN28a Single modulus: split at the roots (5.08)
12. IN21 Even and odd parts on symmetric limits (4.936)
13. IN38 Variable-limit equation: differentiate to read off f (4.893)
14. IN37 Limit with an integral in the numerator (4.575)
15. IN42 Monotonic and extrema of F(x)=int_a^x f(t)dt (4.562)
16. IN34 Beta-type int (1-x^k)^n and I(m,n) identities (4.437)
17. IN03a Substitution u=g(x) with g' visible (4.147)
18. IN19 Simplify an inverse-trig integrand first (3.981)
19. IN33 Limit of a sum as a definite integral (3.82)
20. IN23 King property: ratio f(x)/(f(x)+f(a+b-x)) (3.59)
21. IN24 King property: I + reflected I is simple (3.524)
22. IN40 Fixed-limit integral equation: constants to solve (3.421)
23. IN16 Integration by parts: ILATE order, repeated or cyclic (2.931)
24. IN11 Powers whose exponents sum to -2 (binomial forms) (2.808)
25. IN06 t = sin x +- cos x substitution (2.737)
26. IN35 Recurrence for I_n and telescoping differences (2.581)
27. IN13 (Linear or quadratic)/sqrt(quadratic) (2.512)
28. IN04a Divide by a power of x so the bracket's derivative appears (2.484)
29. IN20 Direct evaluation, then solve for a parameter (2.361)
30. IN17b By parts with dv chosen as a hidden derivative (2.286)
31. IN41 Reciprocal pairing x <-> 1/x (2.249)
32. IN09 Conjugate rationalisation of 1/(sqrtA +- sqrtB) (2.152)
33. IN02 Trig identity before integrating (2.128)
34. IN36a Derivative of F(x)=int_a^x f with x inside the integrand (2.073)
35. IN17a By parts on an unknown f using given values (2.066)
36. IN01 Standard formulas after basic rewriting (2.064)
37. IN04b Palindromic form: t = x + 1/x or x - 1/x (2.017)
38. IN28b Nested, added or composed moduli: build the piecewise function (1.836)
39. IN36b Piecewise function defined by an integral: continuity and differentiability at the junction (1.705)
40. IN07 Numerator = A*denominator + B*derivative of denominator (1.677)
41. IN08 Universal substitution for 1/(a + b sin x + c cos x) (1.583)
42. IN18b x^x family: t = (x/e)^x or x^x (1.496)
43. IN03b Hidden substitution: build the derivative first (1.43)
44. IN44 Integral of f plus integral of its inverse = rectangle (1.25)
45. IN29 max/min of several functions: build the envelope (1.229)
46. IN32 Greatest-integer identities [n+t]=n+[t], [t]+[-t]=-1 (1.193)
47. IN15 Perfect-square radicand: sqrt(A^2) = |A| (1.171)
48. IN12 Trig substitution for powers of a quadratic or sqrt(1-x^2) (0.881)
49. IN43b Definite integral read as a geometric area (0.737)
50. IN28c Modulus with a parameter: integral as a function of x (0.512)
51. IN43a Compare or bound integrals without evaluating (0.505)
52. IN45 int_0^(pi/2) ln sin x = -(pi/2) ln 2 and integrals reduced to it (0)
53. IN46 (px+q)/(ax^2+bx+c) and 1/(quadratic): complete the square (0)
