# Limits (Mathematics): type map, 37 types

Real JEE Main 2019-26: 115 questions, easy/medium/hard 4/34/63 %, pictures 1%. Anchors (33 types): 0/36/64 %. In scope 35 types, 11 asked twice -> 46 questions if every type is asked; pictures: yes 0 types, depends 0.

Reviewer verdict: major fixes. Split L03 (infinity-minus-infinity vs sums in n) and L19 (inverse-function derivative apart); merged L24 into L23. Moved Q017 to L20 (modulus corner), Q081 to L21 (greatest-integer jumps), Q129 to L25 (numerator must vanish), Q130 to L31, Q133 to L09. Added L32 (f'(a)=0, second derivative; Q126), L33 (limit in n, x^(2n); 2022 under Continuity), L34 (0^0, syllabus only). REAL GAPS 2 = Q127 monotonicity and Q132 closed-interval maximum: 2026 Application of Derivatives questions Bhokal put in Limits, out of scope here (L36), covered by that chapter's map. Rolle/LMVT out (removed 2024). Unsure: L14 is a continuity wrapper over limit techniques, kept because often asked. Limit-of-sum-as-integral and integral-in-numerator limits sit in the Integrals map (IN33, IN37). All pictures no (0/119).

Level = band 1-4 by the level rule; real E/M/H = Bhokal difficulty of the type's real questions (easy 1-2, medium 3, hard 4-5). Picture: yes = draw it; depends = only when the set-up must be seen; no = words. x2 = ask twice in a chapter test.

## Meaning of a limit and algebraic limits

### Limits of 0/0 rational functions by factorisation
- **L01 Cancel the vanishing factor: factorisation and x^n-a^n forms** (level 1-4, real E/M/H 1/2/1, n=4, 2019-26: 4, last 2020, imp 0.944, picture no 0%)
  idea: Pull out the common factor (x-a), directly, through x^n-a^n=(x-a)(x^(n-1)+...+a^(n-1)), or after a substitution such as t=3^(x/2), and cancel it before putting x=a. | trap: Substituting the point into a 0/0 form; forgetting that (x^n-a^n)/(x-a) -> n a^(n-1), so (x+x^2+...+x^n-n)/(x-1) -> n(n+1)/2.
  variants: L1-2: (x^4-1)/(x-1) equated to (x^3-k^3)/(x^2-k^2), find k (2019); L3: (x+x^2+...+x^n-n)/(x-1)=820, find n; or the point is first found from the max/min of |.| functions, then a rational 0/0 (2019, 2020); L4: exponential terms (3^x+3^(3-x)-12)/(3^(-x/2)-3^(1-x)) at 2: treat as a quadratic in 3^(x/2) and factor (2020)
  anchor: jee-hostserver001-N2VlnkwaNhHCXerce6jgy2xukewticxv (medium, 2020)

### Limits with roots
- **L02 Rationalisation and binomial approximation of roots** x2 (level 3-4, real E/M/H 0/2/3, n=6, 2019-26: 5, last 2025, imp 3.394, picture no 0%)
  idea: Multiply by the conjugate or use (1+u)^(1/2)~1+u/2 to cancel the vanishing root difference | trap: Direct substitution gives 0/0; forgetting the conjugate of both roots
  variants: L3: one root difference over another at a point, or cosec x times a two-root difference at 0 (2019, 2025); L3-4: nested root (sqrt(1+sqrt(1+y^4))-sqrt2)/y^4, alone or combined with a second root limit (2017, 2024); L4: tan^2 x times a difference of two roots of trig quadratics at pi/2 (2022); L4: ((1+h)^(1/k)-1)/h -> 1/k inside the coefficients of a quadratic, then the limit of its roots (2025)
  anchor: jee-hostserver001-m9dwpu7z (hard, 2025)

### Limits at infinity of algebraic functions
- **L03a Infinity minus infinity at infinity: rationalise and force a finite answer** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2021, imp 0.328, picture no 0%)
  idea: Rationalise sqrt(x^2+bx+c)-ax (or divide a rational function by its highest power); the leading terms must cancel for a finite limit, which fixes a, and the next term gives b. | trap: Not seeing that the leading coefficient is forced (a=1); sqrt(x^2)=|x| when x -> -infinity.
  variants: L3: sqrt(x^2-x+1)-ax=b, find (a,b) (2021); L3: sqrt(n^2-n-1)+n alpha+beta=0 (JEE Main 2022, filed under Continuity and Differentiability); L2-3: (x^2+x+1)/(x+1)-ax-b=4 as x->infinity (AIEEE 2012)
  anchor: jee-hostserver001-1ktg3wzp1 (medium, 2021)
- **L03b Limit of a ratio of finite sums in n: sum first, then compare leading powers** (level 3-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2024, imp 1.152, picture no 0%)
  idea: Sum the series with the formulas for sum k, k^2, k^3 (or by grouping), then divide by the highest power of n, rationalising any root difference. | trap: Taking the limit term by term, or a wrong leading coefficient after summing.
  variants: L4: grouped sum 1+2-3+4+5-6+...-3n over sqrt(2n^4+4n+3)-sqrt(n^4+5n+4) (2023); L4: sum of (k^2-k)(n-k) over (sum k^3-sum k^2) (2024); L3: (1^2+2^2+...+n^2)/n^3-type ratios (syllabus)
  anchor: pyq-jm-2024-04-06-s2-mat-06 (hard, 2024)

### Limits written as a derivative f'(a)
- **L04 Limit as the derivative f'(a)** x2 (level 1-4, real E/M/H 0/3/1, n=5, 2019-26: 4, last 2021, imp 1.254, picture no 0%)
  idea: Recognise the quotient as the definition of f'(a) (after adding and subtracting a term) | trap: Treating f(x)/x as a limit instead of a derivative; wrong split of x f(a)-a f(x)
  variants: L1-2: lim f(1+h)/h given, read f(1)=0 and f'(1) (2005); L3: x f(a)-a f(x) or x^n f(1)-f(x) over x-a: add and subtract to get a combination of f(a) and f'(a) (2021, three times); L4: (t^2 f^2(x)-x^2 f^2(t))/(t-x)=0 becomes a differential equation for f (2020)
  anchor: jee-hostserver001-1ktoau6kf (medium, 2021)

### Existence of a limit
- **L05 One-sided limits decide existence: modulus or square root of a square** (level 2-3, real E/M/H 0/1/0, n=2, 2019-26: 1, last 2024, imp 0.675, picture no 0%)
  idea: Where |u| or sqrt(u^2) appears (for example sqrt(1-cos 2u)=sqrt2|sin u|), take the left and right limits separately; the limit exists only if they agree, and an even power of the modulus removes the sign. | trap: Writing sqrt(sin^2 u)=sin u on both sides, or declaring a limit non-existent when the modulus only appears squared.
  variants: L3: sqrt(1-cos 2(x-2))/(x-2): left -sqrt2, right sqrt2, so no limit (2011); L3: (e^(2|sin x|)-2|sin x|-1)/x^2 exists because |sin x|^2=sin^2 x (2024); L2-3: e^(1/x) or 1/(1+e^(1/x)) at 0: right side blows up, left side vanishes (syllabus; Bhokal files these under Continuity and Differentiability)
  anchor: jee-hostserver001-jaoe38c1lse4rgly (medium, 2024)

### Limits with greatest integer, fractional part and modulus
- **L06 Greatest integer inside a limit: x[k/x] squeeze** (level 3-4, real E/M/H 0/0/2, n=3, 2019-26: 2, last 2025, imp 2.168, picture no 0%)
  idea: Use k/x-1 < [k/x] <= k/x to squeeze x times the sum of floors | trap: Treating [k/x] as k/x or as zero
  variants: L3: x([1/x]+[2/x]+...+[15/x]) as x->0+ = 120 (2018); L4: least p for which x([1/x]+...+[p/x]) reaches a given value: p(p+1)/2 against the target (2025, twice); L3-4: ([r]+[2r]+...+[nr])/n^2 as n->infinity = r/2 by the same bounds (JEE Main 2021, filed under Continuity and Differentiability)
  anchor: jee-hostserver001-m6qignmp (hard, 2025)
- **L07 One-sided limits with [.], {.}, |.| in the expression** (level 3-4, real E/M/H 0/1/3, n=4, 2019-26: 4, last 2020, imp 0.891, picture no 0%)
  idea: Evaluate each bracket on the side of approach (value of [x] just right/left, |x| sign) before taking the limit | trap: Using [x]=x or the same value of [x] on both sides
  variants: L3: x([x]+|x|)sin[x]/|x| as x->0-: put [x]=-1, |x|=-x (2019); L4: (1-|x|+sin|1-x|)sin(pi[1-x]/2)/|1-x| as x->1+ (2019); L4: (tan(pi sin^2 x)+(|x|-sin(x[x]))^2)/x^2: left and right limits differ (2019); L4: |(1-x+|x|)/(lambda-x+[x])| with a parameter lambda (2020); L2-3: [f(x)] where f tends to an integer from one side, e.g. [sin x/x] -> 0, [tan x/x] -> 1 (syllabus)
  anchor: jee-hostserver001-wcEtMRsaibecOeOmm3jgy2xukf0x5uc1 (hard, 2020)
- **L08 Parameter that makes a greatest-integer limit exist** (level 3-4, real E/M/H 0/0/3, n=3, 2019-26: 3, last 2023, imp 1.331, picture no 0%)
  idea: Limit exists only if the bracket is constant just left and right of the point; choose the parameter so the point is not an integer jump | trap: Checking only the value at the point
  variants: L4: integer a for which lim at 7 of (18-[1-x])/[x-3a] exists (2022); L4: set of a with lim at a of ([x-5]-[2x+2]) = 0, an interval answer (2023); L4: integral alpha for which a left-hand limit with [t] and {t} takes a given value (2022); L3: decide existence of lim ([x]+[-x]) or [x]/x at an integer (syllabus)
  anchor: jee-hostserver001-1ldwwk58p (hard, 2023)

## Trigonometric limits

### Standard limits sin x/x, tan x/x and (1 - cos x)/x^2
- **L09 Standard limits sin x/x, tan x/x, (1-cos x)/x^2 with the right scaling** x2 (level 1-4, real E/M/H 1/0/2, n=5, 2019-26: 3, last 2026, imp 2.851, picture no 0%)
  idea: Reduce to the standard limits by dividing and multiplying by the right power of x | trap: Wrong constants: 1-cos 2x ~ 2x^2, tan 4x ~ 4x; 1-cos(ax)cos(bx)cos(cx) ~ (a^2+b^2+c^2)x^2/2, not a product of separate limits.
  variants: L1-2: products and quotients of sin, tan, cot and 1-cos with different multiples of x (2013, 2015, 2019); L4: (1-cos(alpha x)cos((alpha+1)x)cos((alpha+2)x))/sin^2((alpha+1)x)=2: expand each cosine to x^2 and solve for alpha (2026); L4: a limit in y defines f(x)=x^3/2, then count solutions of f(x)=sin x from graphs (2026)
  anchor: pyq-jm-2026-04-05-s2-q17 (hard, 2026)
- **L10 1-cos(quadratic) at its root: standard limit with a polynomial** (level 3-4, real E/M/H 0/0/3, n=4, 2019-26: 3, last 2023, imp 1.295, picture no 0%)
  idea: Write the quadratic as a(x-a)(x-b), so 1-cos(P) ~ P^2/2 and the (x-a)^2 cancels; keep the sign/modulus of (x-b) | trap: Forgetting the root-factorised form, losing the modulus when taking the square root
  variants: L3: (1-cos(ax^2+bx+c))/(x-alpha)^2 at a root alpha = a^2(alpha-beta)^2/2 (2005); L4: sqrt(1-cos p(x)) as x->alpha+ keeping the sign of x-beta (2020); L4: root conditions fix p, q (or a, b) first, then the limit at the root, possibly inside [.] or a continuity check (2023, twice)
  anchor: jee-hostserver001-1ldswip6v (hard, 2023)

### Trigonometric limits needing identities and substitution
- **L11 sin or tan of pi times a trigonometric expression** (level 3, real E/M/H 0/2/0, n=3, 2019-26: 2, last 2021, imp 0.724, picture no 0%)
  idea: Use sin(pi cos^2 x)=sin(pi sin^2 x) (or similar identity) to bring it to standard form | trap: Substituting x=0 directly into sin(pi) and stopping
  variants: L3: sin(pi cos^2 x)/x^2 via sin(pi-pi sin^2 x) (2014); L3: tan(pi cos^2 th)/sin(2pi sin^2 th) (2021); L3: sin^2(pi cos^4 x)/x^4 (2021)
  anchor: pyq-jm-2021-03-17-s2-q65 (medium, 2021)
- **L12 Shift the point to zero: trigonometric limit at a non-zero point** (level 3-4, real E/M/H 0/2/0, n=3, 2019-26: 2, last 2022, imp 0.825, picture no 0%)
  idea: Put x=a+h (or factor first), apply identities, then standard limits | trap: Expanding around 0 when the point is pi/2, pi/4 or 1
  variants: L3: (x^2-1)sin^2(pi x)/(x^4-2x^3+2x-1) at 1: put x=1+h, factor (x-1)^3(x+1) (2022); L3: (8sqrt2-(cos x+sin x)^7)/(sqrt2-sqrt2 sin 2x) at pi/4: t=cos x+sin x, 1+sin 2x=t^2 (2022); L4: (1-tan(x/2))(1-sin x)/((1+tan(x/2))(pi-2x)^3) at pi/2 (2003)
  anchor: pyq-jm-2022-06-29-s2-mat-05 (medium, 2022)

### Limits involving inverse trigonometric functions
- **L13 Inverse trigonometric limits** (level 3-4, real E/M/H 0/2/1, n=3, 2019-26: 3, last 2022, imp 0.947, picture no 0%)
  idea: Substitute x=sin t / cos t (or use arcsin value at 1) to convert to a standard trigonometric limit | trap: Applying L'Hopital blindly or using sin^-1 x ~ x at x=1
  variants: L3: (sin(cos^-1 x)-x)/(1-tan(cos^-1 x)) at 1/sqrt2: put x=cos t (2022); L3: cos^-1(x-[x]^2) sin^-1(x-[x]^2)/(x-x^3) as x->0+ (2021); L4: (sqrt(pi)-sqrt(2 sin^-1 x))/sqrt(1-x) at 1-: rationalise, then cos^-1 x ~ sqrt(2(1-x)) (2019)
  anchor: pyq-jm-2022-06-26-s1-mat-06 (medium, 2022)

## Continuity

### Constants that make a piecewise function continuous
- **L14 Value at a point for continuity: f(a) equals the limit (removable discontinuity)** x2 (level 1-4, real E/M/H 2/1/1, n=7, 2019-26: 4, last 2022, imp 1.725, picture no 0%)
  idea: A one-formula function is continuous at a only if f(a) equals the limit there, so evaluate that limit (1^infinity, log, series or fractional part) and set f(a) to it; if the left and right limits differ, no value works. | trap: Reading f(a) off the formula at a, or missing that the one-sided limits differ (fractional part) so that no value makes f continuous. Use a limit technique not already used by another question of the same test.
  variants: L1-2: k from a 1^infinity or log-ratio limit: (x-1)^(1/(2-x)) at 2, (1/x)ln((1+3x)/(1-2x)), (ln(1+5x)-ln(1+ax))/x=10 (2018, 2020, 2022); L3: f(0) for 1/x-2/(e^(2x)-1), or (ln(1-x+x^2)+ln(1+x+x^2))/(sec x-cos x) (2007, 2022); L4: (4/5)^(tan 4x/tan 5x) at pi/2 (2017); L4: fractional-part formula whose left and right limits differ, so no alpha exists (2021)
  anchor: jee-hostserver001-1l6ggon0k (medium, 2022)
- **L15 Piecewise function with unknown constants across several pieces** x2 (level 3-4, real E/M/H 0/4/1, n=5, 2019-26: 5, last 2025, imp 2.947, picture no 0%)
  idea: Set left-limit = value = right-limit at each break, giving equations in the constants | trap: Equating only one side or missing a break point
  variants: L3: pieces 5, a+bx, b+5x, 30 between breaks 1, 3, 5: equate at each break (2019); L3: f and g piecewise and continuous, then (g o f)(2)+(f o g)(-2) (2022); L3: 1^infinity and e^(cot 4x/cot 2x) pieces around 0; sin and log pieces with k1, k2 (2021, 2025); L4: (1+ax)^(1/x), 1+b and a root quotient with c: three unknowns at one point (2025)
  anchor: jee-hostserver001-m6srn0eh (medium, 2025)

### Continuity with greatest integer, fractional part and modulus
- **L16 Discontinuities of functions built with [.] and |.|** x2 (level 3-4, real E/M/H 0/2/5, n=7, 2019-26: 7, last 2025, imp 3.516, picture no 0%)
  idea: The function jumps where the bracket argument crosses an integer; count or classify those points in the interval | trap: Missing integer crossings of x^2 or sqrt(x) in the range, or counting a point where the jump cancels
  variants: L3: count discontinuities of x[x/2] in (-10,10) or |[x]|+sqrt(x-[x]) in (-2,1) (2020, 2023); L4: [x^2/2]-[sqrt x] on [0,4], or the sum of discontinuity points of [x/2+3]-[sqrt x]: two brackets jump, check where the jumps coincide (2024, 2025); L4: [x]|x^2-1|+sin(pi/([x]+3))-[x+1] in (-2,2), where a vanishing factor kills a jump (2021); L4: [x^2-x]+|-x+[x]|: choose the true continuity statement (2023)
  anchor: jee-hostserver001-m9e5j7el (hard, 2025)

### Continuity and functional equations
- **L17 Continuity with a functional equation** (level 3-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2025, imp 1.41, picture no 0%)
  idea: Unroll f(kx)-f(x)=g(x) repeatedly; continuity gives f(x)=f(0)+sum, evaluating the telescoped limit | trap: Using differentiability or forgetting that f(x/k^n)->f(0)
  variants: L3: f(2x)-f(x)=x with f(0)=1: f(x)-f(x/2^n) telescopes to a geometric sum (2025); L4: f(3x)-f(x)=x with f(8)=7: f(x)=f(0)+x/2, find f(14) (2022)
  anchor: jee-hostserver001-1l6ggcf4g (hard, 2022)

## Differentiability

### Derivative values from functional relations and the chain rule
- **L18 Lipschitz-square inequality forces a constant function** (level 3-4, real E/M/H 0/0/1, n=2, 2019-26: 1, last 2021, imp 0.337, picture no 0%)
  idea: |f(x)-f(y)|<=(x-y)^2 gives f'(x)=0, so f is constant | trap: Looking for f(x)=x^2 type solutions
  variants: L3: |f(x)-f(y)|<=(x-y)^2, f(0)=0: f'=0, so f(1)=0 (2005); L4: same with f(0)=1: pick the true statement about f (2021)
  anchor: pyq-jm-2021-02-26-s1-mat-14 (hard, 2021)
- **L19a Differentiate the given relation and evaluate (chain rule, functional recurrence)** (level 3-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2021, imp 0.537, picture no 0%)
  idea: Differentiate the relation as given (h=f(f(x)) by the chain rule; f(x+1)=x f(x) after taking logs) and evaluate at the point, telescoping when the relation links x and x+1. | trap: Writing (f(f(x)))' as f'(f(x)) only, or not telescoping g''(x+1)-g''(x)=-1/x^2 over several steps.
  variants: L3: h(x)=f(f(x)) with f'=f and f(1)=2: h'(1)=f'(2)f'(1) (2019); L4: f(x+1)=x f(x), g=ln f: |g''(5)-g''(1)| by telescoping 1/x^2 (2021)
  anchor: jee-hostserver001-5A659Mvl7seLH4Q37Z1kmiwihi3 (hard, 2021)
- **L19b Derivative of an inverse function: g'(f(a)) = 1/f'(a)** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2024, imp 0.64, picture no 0%)
  idea: For g the inverse of f, find x0 with f(x0) equal to the given value, then g'(f(x0)) = 1/f'(x0). | trap: Using 1/f'(7) instead of 1/f'(x0) where f(x0)=7.
  variants: L3: f(x)=x^5+2x^3+3x+1, g(f(x))=x: g(7)/g'(7) with x0=1 (2024); L2: derivative of the inverse of a strictly increasing cubic at one point (syllabus)
  anchor: pyq-jm-2024-04-05-s1-mat-17 (medium, 2024)

### Points of non-differentiability of modulus and greatest integer functions
- **L20 Corners of modulus functions: where |g| is not differentiable** (level 3-4, real E/M/H 0/1/1, n=3, 2019-26: 2, last 2022, imp 0.84, picture no 0%)
  idea: |g(x)| has a corner at a simple zero of g; the corner disappears when g has a double zero or the term is multiplied by a factor that also vanishes there, so test each zero. | trap: Counting every zero of g, including double zeros and points where a vanishing factor (sin|x-1|, |lambda|-mu) smooths the corner.
  variants: L3: nested |2-|x-3||: corners at x=1, 3, 5, then a sum over them (2022); L4: |x-1|cos|x-2|sin|x-1|+(x-3)|x^2-5x+4|: some zeros are smoothed (2020); L4: parameters that remove the corner: (|lambda|e^|t|-mu)sin 2|t| differentiable iff |lambda|=mu (2018)
  anchor: jee-hostserver001-1l6p2shrs (hard, 2022)
- **L21 Non-differentiability of greatest-integer functions (jumps and killed jumps)** (level 3-4, real E/M/H 0/0/3, n=3, 2019-26: 3, last 2023, imp 1.434, picture no 0%)
  idea: A [.] term makes f non-differentiable wherever its argument crosses an integer (a jump); a factor that vanishes there can remove the jump but usually leaves a corner, so check the left and right derivatives at each such point. | trap: Assuming a point of continuity is a point of differentiability, e.g. (x-1)[x] at x=1, or missing the touch point where 13 sin x reaches 13 at pi/2.
  variants: L4: [a+13 sin x] on (0,pi): count integer crossings, including the top x=pi/2 (2023); L4: x[x] and (x-1)[x] pieces: count discontinuities and non-differentiable points of |f| (2023); L4: 4|2x+3|+9[x+1/2]-12[x+20] in (-20,20): jumps at half-integers and integers plus one modulus corner (2022); L3: x[x] or [x]+|x| at an integer: continuous but not differentiable? (syllabus)
  anchor: jee-hostserver001-1lgxw8rjx (hard, 2023)

## Advanced methods for limits

### Limits by series expansion
- **L22 Series expansion of trigonometric/exponential limits of higher order** x2 (level 3-4, real E/M/H 0/2/4, n=8, 2019-26: 6, last 2025, imp 3.668, picture no 0%)
  idea: Expand numerator and denominator to the first non-cancelling power (x^3, x^4, x^5) and compare coefficients | trap: Truncating one term too early so a cancelling term is lost
  variants: L3: (x tan 2x-2x tan x)/(1-cos 2x)^2 or its inverse, using tan x = x+x^3/3 (2016, 2018); L3: (sin^-1 x-tan^-1 x)/(3x^3) (2021); L3: (e^(2u)-1-2u)/(x-beta)^2 with u a quadratic having root beta (2021); L4: (cos(sin x)-cos x)/x^4, also as a continuity value (2021, 2022); L4: (tan^-1 x+ln sqrt((1+x)/(1-x))-2x)/x^5: x^3 terms cancel, x^5 decides (2025); L4: (tan(tan x)-sin(sin x))/(tan x-sin x) (2025)
  anchor: jee-hostserver001-m9dmbz1i (hard, 2025)

### Finding unknown constants from a given limit
- **L23 Unknown constants from a given limit: lower-order terms must vanish** x2 (level 3-4, real E/M/H 0/2/9, n=11, 2019-26: 11, last 2026, imp 8.005, picture no 0%)
  idea: Expand numerator and denominator (or one fraction formed from an infinity-minus-infinity) to the order of the denominator; every lower-order coefficient must be zero and the surviving coefficient ratio equals the given value. | trap: Setting only the constant term to zero, or misjudging the order of the denominator (x sin^2 x is x^3; x cos x-ln(1+x) is x^2/2).
  variants: L3: (cos 2x+a cos 4x-b)/x^4 finite; (a e^x-b cos x+c e^-x)/(x sin x)=2 (2021, 2023); L4: three unknowns over x^3 or x^2 sin x: alpha e^x+beta e^-x+gamma sin x, a x^2 e^x-b ln(1+x)+c x e^-x (2022, 2024); L4: one-sided at 1: ((x-1)(6+lambda cos(x-1))+mu sin(1-x))/(x-1)^3=-1 (2025); L4: (ax-(e^(4x)-1))/(ax(e^(4x)-1)) exists: the x term fixes a, then b (2021, 2022); L4: denominator x cos x-ln(1+x) ~ x^2/2 with e^((a-1)x), cos bx, e^-x terms (2026)
  anchor: pyq-jm-2026-01-22-s2-q17 (hard, 2026)
- **L25 Finite limit at a zero of the denominator: the numerator must vanish too (find coefficients)** x2 (level 3-4, real E/M/H 0/0/3, n=4, 2019-26: 3, last 2026, imp 3.077, picture no 0%)
  idea: If the denominator vanishes at a (to order k) and the limit is finite, the numerator must vanish there to the same order, giving equations for the unknown coefficients; then cancel and evaluate. | trap: Using only p(a)=0 when the denominator has a double zero (p'(a)=0 is also needed), or ignoring the given extreme points.
  variants: L3-4: rational function continuous at a zero of its denominator: numerator zero there fixes a, the cancelled value gives b, then solve f(f(x))=7/5 (2026); L4: (sin(3x^2-4x+1)-x^2+1)/(2x^3-7x^2+ax+b) at 1 equals -2 (2022); L4: denominator (sqrt(x-1)-1)ln(x-1) ~ (x-2)^2/2, so the cubic inside sin has a double root at 2 (2026); L4: degree-4 polynomial with f(x)/x^2 finite at 0 and extreme points 1, 2 (2018)
  anchor: pyq-jm-2026-04-02-s1-q16 (hard, 2026)

### Limits of sums and series by telescoping
- **L26 Limits of sums and series by telescoping** x2 (level 3-4, real E/M/H 0/2/4, n=6, 2019-26: 6, last 2025, imp 3.495, picture no 0%)
  idea: Rewrite each term as a difference (tan^-1 A - tan^-1 B, 1/k! type, 1/(n(n+1)) type, tan identity) so the sum collapses | trap: Trying to sum directly or skipping the telescoping decomposition
  variants: L3: tan^-1(1/(1+r+r^2)) = tan^-1(r+1)-tan^-1 r, then tan of the sum (2021); L3: AP terms with 1/(sqrt a_k+sqrt a_(k+1)) rationalised to a difference (2023); L4: tan^-1(6^r/(2^(2r+1)+3^(2r+1))) as a difference of tan^-1 of powers of 3/2 (2021); L4: x/(n(n+1)x^2+2(2n+1)x+4) split into partial fractions in n, at x=2 (2021); L4: (k^3+6k^2+11k+5)/(k+3)! as factorial differences (2025); L4: tan(x/2^(r+1)) terms via tan 2t-tan t, then a further limit in x (2025)
  anchor: jee-hostserver001-m6qhcwz5 (hard, 2025)

### Sandwich (squeeze) theorem
- **L27 Squeeze and dominant term: (1^p+2^p+...+n^p)^(1/p) tends to n** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2023, imp 0.512, picture no 0%)
  idea: Bound the expression between two simpler ones with the same limit; for a sum of powers raised to 1/p the largest base dominates as p -> infinity. | trap: Taking each term's limit separately (answers like n! or n(n+1)/2) instead of factoring out the largest term.
  variants: L4: (1^(1/sin^2 t)+...+n^(1/sin^2 t))^(sin^2 t) as t->0 (2023); L3: (a^n+b^n)^(1/n) -> max(a,b) as n->infinity (syllabus); L3: bounded times vanishing: x sin(1/x) -> 0, (sin x)/x -> 0 as x->infinity (syllabus)
  anchor: jee-hostserver001-1ldyaxaot (hard, 2023)

## Exponential and logarithmic limits

### The 1 to the power infinity form
- **L28 The 1 to the power infinity form with explicit functions** x2 (level 3-4, real E/M/H 0/3/3, n=8, 2019-26: 6, last 2025, imp 4.132, picture no 0%)
  idea: For (1+u)^v with u->0, v->inf the limit is e^(lim u v); find u v exactly (including x->infinity cases) | trap: Assuming the answer is 1, or dropping the lower term of u
  variants: L3: (tan(pi/4+x))^(1/x), (1+tan^2 sqrt x)^(1/2x), (cos x)^(cot x): e^(lim u v) (2016, 2021); L3: (1+a/x-4/x^2)^(2x)=e^3, find a; x->infinity ratio (3x-1)^(x/2)/(3x+2)^(x/2) (2016, 2025); L3: (tan x/x)^(1/x^2): u needs the series tan x/x-1 ~ x^2/3 (2025); L4: (1+H_n/n^2)^n with the harmonic sum H_n (2021); L4: ((e/(1-e))(1/e-x/(1+x)))^x at infinity (2025)
  anchor: jee-hostserver001-m6t9xsqc (medium, 2025)
- **L29 The 1 to the power infinity form with an unknown differentiable f** (level 3-4, real E/M/H 0/0/3, n=3, 2019-26: 3, last 2025, imp 1.619, picture no 0%)
  idea: Form u = f(a+x)-f(a), so the limit is e^(constant times f'(a)); use given derivative values | trap: Using f(x) itself instead of f'(a)
  variants: L3: (f(a+x)/f(a))^(1/x) = e^(f'(a)/f(a)) directly (syllabus); L4: ((1+f(3+x)-f(3))/(1+f(2-x)-f(2)))^(1/x) with f'(3)+f'(2)=0 (2019); L4: (g(x+2cos x)/g(x+2))^(100/x) with g a given cubic-plus-sine (2022); L4: (f(2+x))^(3/x)=e^alpha, then count roots of a curve (2025)
  anchor: jee-hostserver001-m9fnusyr (hard, 2025)
- **L30 Next-order term of the number e: (e-(1+x)^(1/x))/x** (level 3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2024, imp 0.64, picture no 0%)
  idea: Expand (1+2x)^(1/2x)=e(1 - x + ...) with the log series to get the second term | trap: Stopping at the e limit and reporting 0
  variants: (e-(1+2x)^(1/2x))/x
  anchor: jee-hostserver001-luxwdeld (medium, 2024)

### Standard exponential and logarithmic limits
- **L31 Standard exponential and logarithmic limits with composition** (level 3-4, real E/M/H 0/1/2, n=3, 2019-26: 3, last 2026, imp 2.512, picture no 0%)
  idea: Match each factor to (e^u-1)/u, ln(1+u)/u, tan u/u with its own u and multiply | trap: Using one scale for all factors; forgetting ln sec u ~ u^2/2 and e^2-e^(2cos x) ~ e^2 x^2.
  variants: L3: tan(5x^(1/3))ln(1+3x^2)/((tan^-1 3sqrt x)^2 (e^(5x^(4/3))-1)) (2025); L4: x(e^((sqrt(1+x^2+x^4)-1)/x)-1)/(sqrt(1+x^2+x^4)-1) (2020); L4: ln(sec(ex)sec(e^2 x)...sec(e^10 x))/(e^2-e^(2cos x)): ln sec u ~ u^2/2 term by term, then a GP sum (2026)
  anchor: pyq-jm-2026-01-28-s1-q11 (hard, 2026)

## Advanced methods for limits

### L'Hopital's rule
- **L32 Abstract f with f'(a)=0: the second derivative decides (L'Hopital twice / Taylor)** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2026, imp 1.25, picture no 0%)
  idea: When f'(a)=0 the first-order term vanishes, so f(a+h)-f(a) ~ f''(a)h^2/2; use this (or L'Hopital twice) inside the limit, often after taking logs of a 1^infinity form. | trap: Concluding the limit is 0 or 1 because f'(a)=0, or dropping the 1/2 in f''(a)h^2/2.
  variants: L4: ln((f(2+x)/f(3))^(18/(x-1)^2)) at x=1 with f(3)=18, f'(3)=0, f''(3)=4 (2026); L3: (f(a+h)+f(a-h)-2f(a))/h^2 = f''(a), or (f(a+h)-f(a))/h^2 with f'(a)=0 (syllabus)
  anchor: pyq-jm-2026-01-21-s1-q03 (hard, 2026)

## Meaning of a limit and algebraic limits

### Functions defined by a limit as n tends to infinity
- **L33 Function defined as a limit in n: cases |x|<1, |x|=1, |x|>1** (level 3-4, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: x^(2n) tends to 0, 1 or infinity as |x|<1, |x|=1, |x|>1, so write f piece by piece, then read its values or its continuity at x=1 and x=-1. | trap: Forgetting the separate value at |x|=1, or that x^(2n+1) keeps the sign of x at x=-1.
  variants: L3: f(x)=lim (x^(2n)-1)/(x^(2n)+1): pieces -1, 0, 1 (syllabus); L4: f(x)=lim (cos 2pi x-x^(2n) sin(x-1))/(1+x^(2n+1)-x^(2n)): continuity at x=1 and x=-1 (JEE Main 2022)

## Exponential and logarithmic limits

### Indeterminate forms 0^0 and infinity^0
- **L34 0^0 and infinity^0 forms: take logs** (level 2-3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: For f^g with f -> 0+ or infinity and g -> 0, write e^(g ln f) and find lim g ln f (x ln x -> 0, sin x ln x -> 0). | trap: Using the 1^infinity rule e^(lim (f-1)g) on a base that does not tend to 1, or saying 0^0 = 0.
  variants: L2: x^x or (sin x)^(tan x) as x->0+ equals 1 (syllabus); L3: (1/x)^(sin x) or (cot x)^(sin x) as x->0+ (syllabus)

## Applications of derivatives

### Rolle's theorem and Lagrange's mean value theorem
- **L35 Rolle's and Lagrange's mean value theorems** (level 3-4, real E/M/H 0/0/3, n=3, 2019-26: 3, last 2022, imp 0.999, picture depends 33%) OUT OF SYLLABUS: Rolle's theorem and Lagrange's mean value theorem were removed from the NTA JEE Main syllabus from 2024; last asked 2022
  idea: Use Rolle's theorem (a root of f' between equal values) or LMVT (a chord slope equals f'(c)) with concavity to compare values or count roots. | trap: Applying the theorem without checking continuity and differentiability, or reversing the inequality for a concave function.
  variants: L4: f'>0, f''<0 compare (f(c)-f(a))/(f(b)-f(c)) with (c-a)/(b-c) (2020); L4: roots of g g'=0 from 5 roots of f (2021); L4: line meets the graph at two points, so f'' vanishes somewhere (2022, figure)

### Monotonicity, local and absolute extrema, tangents
- **L36 Monotonicity, maxima-minima and tangents (Application of Derivatives questions tagged into Limits)** (level 3-4, real E/M/H 0/1/4, n=5, 2019-26: 5, last 2026, imp 3.647, picture no 0%) OUT OF SYLLABUS: Application of Derivatives ideas (monotonicity, extrema, tangents) mis-tagged into Limits by Bhokal; in syllabus but tested from the application-of-derivatives map, not a Limits type
  idea: Sign of f' (or f'' for convexity) decides increase, decrease and extrema; slope dy/dx decides horizontal and vertical tangents. | trap: Not an idea of this chapter; kept only so that every Bhokal question has a home.
  variants: L4: range of a with no critical points (2021); L4: piecewise f with a local maximum at 1 (2022); L4: tangents parallel to the axes of y^5-9xy+2x=0 (2022); L4: g=f(tan^2 x-2tan x+a) increasing or decreasing with f''>0 (2026); L3: maximum of 16 sin(x/2)cos^3(x/2) on [0,pi] (2026)

## Ranked by importance

1. L23 Unknown constants from a given limit: lower-order terms must vanish (8.005)
2. L28 The 1 to the power infinity form with explicit functions (4.132)
3. L22 Series expansion of trigonometric/exponential limits of higher order (3.668)
4. L16 Discontinuities of functions built with [.] and |.| (3.516)
5. L26 Limits of sums and series by telescoping (3.495)
6. L02 Rationalisation and binomial approximation of roots (3.394)
7. L25 Finite limit at a zero of the denominator: the numerator must vanish too (find coefficients) (3.077)
8. L15 Piecewise function with unknown constants across several pieces (2.947)
9. L09 Standard limits sin x/x, tan x/x, (1-cos x)/x^2 with the right scaling (2.851)
10. L31 Standard exponential and logarithmic limits with composition (2.512)
11. L06 Greatest integer inside a limit: x[k/x] squeeze (2.168)
12. L14 Value at a point for continuity: f(a) equals the limit (removable discontinuity) (1.725)
13. L29 The 1 to the power infinity form with an unknown differentiable f (1.619)
14. L21 Non-differentiability of greatest-integer functions (jumps and killed jumps) (1.434)
15. L17 Continuity with a functional equation (1.41)
16. L08 Parameter that makes a greatest-integer limit exist (1.331)
17. L10 1-cos(quadratic) at its root: standard limit with a polynomial (1.295)
18. L04 Limit as the derivative f'(a) (1.254)
19. L32 Abstract f with f'(a)=0: the second derivative decides (L'Hopital twice / Taylor) (1.25)
20. L03b Limit of a ratio of finite sums in n: sum first, then compare leading powers (1.152)
21. L13 Inverse trigonometric limits (0.947)
22. L01 Cancel the vanishing factor: factorisation and x^n-a^n forms (0.944)
23. L07 One-sided limits with [.], {.}, |.| in the expression (0.891)
24. L20 Corners of modulus functions: where |g| is not differentiable (0.84)
25. L12 Shift the point to zero: trigonometric limit at a non-zero point (0.825)
26. L11 sin or tan of pi times a trigonometric expression (0.724)
27. L05 One-sided limits decide existence: modulus or square root of a square (0.675)
28. L19b Derivative of an inverse function: g'(f(a)) = 1/f'(a) (0.64)
29. L30 Next-order term of the number e: (e-(1+x)^(1/x))/x (0.64)
30. L19a Differentiate the given relation and evaluate (chain rule, functional recurrence) (0.537)
31. L27 Squeeze and dominant term: (1^p+2^p+...+n^p)^(1/p) tends to n (0.512)
32. L18 Lipschitz-square inequality forces a constant function (0.337)
33. L03a Infinity minus infinity at infinity: rationalise and force a finite answer (0.328)
34. L33 Function defined as a limit in n: cases |x|<1, |x|=1, |x|>1 (0)
35. L34 0^0 and infinity^0 forms: take logs (0)
