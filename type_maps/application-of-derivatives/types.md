# Application of Derivatives (Mathematics): type map, 44 types

Real JEE Main 2019-26: 139 questions, easy/medium/hard 5/40/55 %, pictures 1%. Anchors (37 types): 5/41/54 %. In scope 39 types, 8 asked twice -> 47 questions if every type is asked; pictures: yes 0 types, depends 1.

Reviewer verdict: major fixes. 37 -> 44 types (39 in syllabus). AD15 merged into AD11 (same classify-the-stationary-point idea). Splits: AD08, AD19 (limit condition), AD24, AD26. Added AD38 max slope (Q076), AD39 cusp/no-sign-change exceptions (Q115, Q135), AD40 monotonic-helper inequalities and AD41 applied cost/time (no Bhokal question). Moves: Q101 to AD32, Q070/Q093 (Rolle) to AD33, Q059 to AD18, Q143 to AD11, Q010 to AD28, Q106 to AD03 (rest of it is parabola tangents, a Bhokal mis-tag), 2026 Q165/Q166 to AD04. Rolle, LMVT and tangent/normal types out of syllabus (2024 list; matches the continuity map). Unsure: AD25 uses ellipse tangents from conics (kept); approximations not in JEE syllabus, not added. Teacher: check AD40/AD41 are worth a test slot.

Level = band 1-4 by the level rule; real E/M/H = Bhokal difficulty of the type's real questions (easy 1-2, medium 3, hard 4-5). Picture: yes = draw it; depends = only when the set-up must be seen; no = words. x2 = ask twice in a chapter test.

## Rate of change and approximations

### Related rates for growing, shrinking and melting solids
- **AD01 Related rates of solids (sphere, cone, melting, filling)** x2 (level 2-4, real E/M/H 0/3/4, n=9, 2019-26: 7, last 2025, imp 3.701, picture no 0%)
  idea: Write V or S in one variable using the given shape ratio, differentiate w.r.t. t, plug the instant values. | trap: Using the original radius instead of the changing one; forgetting the ice layer is outer radius minus 10; keeping both r and h in a cone instead of eliminating one.
  variants: sphere or balloon: volume or surface-area rate gives dr/dt or r at a later time (level 2); ice or ice-cream layer of uniform thickness on a ball melting at a given rate: thickness rate from the outer radius (level 3); inverted cone filled at a constant rate: level rise, r eliminated with the semi-vertical angle (level 3); cone: rate of the wet curved surface area, needs slant height and h as a function of time (level 4); rate of one quantity with respect to another, e.g. dV/dS through r (level 2)
  anchor: jee-hostserver001-1l5c0t4qw (medium, 2022)

### Related rates for moving points, ladders, shadows and particles on curves
- **AD02 Related rates in plane geometry: points on curves, ladders, shadows, pursuit** (level 2-3, real E/M/H 0/2/0, n=2, 2019-26: 0, last 2005, imp 0.017, picture no 0%)
  idea: Write the fixed relation between the two moving quantities (curve equation, Pythagoras for a ladder, similar triangles for a shadow, gap as a function of t), differentiate it with respect to t and put in the given rate. | trap: Equating coordinates to rates on a curve; for a shadow using the man's distance instead of the shadow tip; differentiating before the relation is fixed.
  variants: point on a parabola whose ordinate grows twice as fast as the abscissa (level 2); ladder sliding down a wall: rate of the top from the rate of the foot (level 2); man walking away from a lamp post: rate of the shadow length or tip (level 3); pursuit with acceleration: gap quadratic in t, meeting time (level 3)
  anchor: jee-hostserver001-ljle24hk (medium, 2005)

## Increasing and decreasing functions

### Intervals where a function increases or decreases
- **AD03 Monotonic intervals from the sign of f'** x2 (level 1-4, real E/M/H 3/6/2, n=15, 2019-26: 11, last 2025, imp 5.541, picture no 0%)
  idea: Find f', factor it, make a sign chart and read the interval where f' is >=0 or <=0 (domain excluded points). | trap: Missing points where f' is undefined (x^(2/3)) or the domain breaks of rational and log functions; reading an interval across a pole as one interval; treating a zero of f' without sign change as a turn.
  variants: polynomial or rational f: plain sign chart (level 1); trig composite (sin^4 x + cos^4 x, tan^-1(sin x + cos x)) on a given interval (level 2); x^x or x e^(x(1-x)): log or exponential factor (level 2); turning point read from given increasing/decreasing intervals, then used elsewhere (level 3); f first found from a functional equation such as 5f(x)+4f(1/x) = x^2 - 2 (level 3); log of a modulus with a pole, or a cusp x^(2/3) inside the interval (level 3-4)
  anchor: jee-hostserver001-m9dmr7qo (easy, 2025)
- **AD04 Monotonicity of piecewise and modulus functions: each piece, then the joint** x2 (level 2-4, real E/M/H 0/2/3, n=5, 2019-26: 5, last 2026, imp 3.483, picture no 0%)
  idea: Remove the modulus or split the cases, get the sign of f' on each piece, and test the joining point separately (continuity and one-sided derivatives) before joining intervals. | trap: Uniting intervals across a break without checking the joint; differentiating |.| as if smooth; an oscillating sin(1/x) piece that still keeps one sign of f' on each side.
  variants: two- or three-piece polynomial/exponential function: increasing interval across x = 0 (level 2); |log x| - |x - 1|: differentiable at the joint plus increasing/decreasing statements (level 3); |t + 1|/t^2 for t < 0: largest decreasing interval, then used in a second function (level 4); |x|(2 - sin(1/x)): monotonic on each side despite the oscillation (level 4)
  anchor: pyq-jm-2026-01-24-s1-q23 (hard, 2026)
- **AD05 Sign of an unfactorable f': settle it with f'' or a standard inequality** (level 3-4, real E/M/H 0/0/3, n=3, 2019-26: 3, last 2024, imp 1.23, picture no 0%)
  idea: When f' mixes trig or log with polynomials, show its sign by differentiating again (f' is monotone, so its end value decides) or by a known inequality such as sin x < x or ln(1+x) < x. | trap: Plugging a few values instead of proving the sign; forgetting the end value f'(0) that the f'' argument needs; mixing up 'f is increasing' with 'f' is increasing' in two-statement questions.
  variants: ln(1+x)/x is decreasing: helper numerator x/(1+x) - ln(1+x) (level 3); f' factorises as (2x - 1)(x - sin x), sign of x - sin x known (level 3); two statements: f increasing and f' decreasing for sin x + 3x - (2/pi)(x^2 + x) on [0, pi/2] (level 4)
  anchor: pyq-jm-2024-04-05-s1-mat-05 (hard, 2024)

### Monotonic function with a parameter
- **AD06 Parameter for which a function is monotonic** (level 2-4, real E/M/H 0/2/3, n=5, 2019-26: 5, last 2025, imp 2.947, picture no 0%)
  idea: Translate monotonic on an interval/all R into f'>=0 (or <=0) there and solve for the parameter (discriminant or extreme of the ratio). | trap: Using strict vs non-strict wrongly; testing only the endpoints; forgetting the interval end is a root of f'.
  variants: quadratic increasing on [1,2]; cubic increasing for all R via discriminant; sqrt expression increasing on [0,3] then maximum; interval endpoint fixes the parameter, second function decreasing interval (hardest)
  anchor: jee-hostserver001-m6v42lew (hard, 2025)

### Conclusions from a given derivative or functional inequality
- **AD07 Monotonicity of f(x)+f(a-x) using f''>0** (level 3-4, real E/M/H 0/1/2, n=3, 2019-26: 3, last 2024, imp 1.362, picture no 0%)
  idea: phi' = f'(x) - f'(a-x); since f'' > 0, f' increases so the sign changes at the midpoint. | trap: Assuming f is monotone; getting the turning point wrong when coefficients are not symmetric (3f(x/3)+f(3-x)).
  variants: phi=f(x)+f(2-x); g=f(x)+f(1-x) then arctan sum; g=3f(x/3)+f(3-x) turning point (hardest)
  anchor: jee-hostserver001-jaoe38c1lscngs3o (hard, 2024)
- **AD08a Bound f and f' from given bounds on f' and f''** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2020, imp 0.262, picture no 0%)
  idea: Integrate (or apply the mean-value idea to) the given bounds f' >= m, f'' >= k from the known point to get bounds on f'(b) and f(b). | trap: Bounding in the wrong direction when b is left of the known point; using f' >= 1 alone for f(5) instead of the stronger bound that comes from f''.
  variants: f(2) = 8, f'(2) = 5, f' >= 1, f'' >= 4: which bound on f(5) + f'(5) holds (level 4); f' >= k on [a, b] with f(a) known: least possible f(b) (level 3)
  anchor: jee-hostserver001-FBiTnaSpw8Lymvky7rjgy2xukf8z47kh (hard, 2020)
- **AD08b Inequality valid for all x, y: swap x and y to force f** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2024, imp 0.64, picture no 0%)
  idea: Write the inequality for (x, y) and for (y, x); together they force equality (or, divided by x - y with y -> x, they force f'), which gives f' and then f. | trap: Using only one ordering and ending with an inequality, not f'; dropping the constant of integration when f itself is needed.
  variants: f(x) - f(y) >= ln(x/y) + x - y: f'(x) = 1/x + 1, then a sum over x = 1/n^2 (level 4); |f(x) - f(y)| <= (x - y)^2: f' = 0, so f is constant (level 3)
  anchor: jee-hostserver001-lsblgir9 (hard, 2024)

### Strictly monotonic, one-one and inverse functions
- **AD09 Strictly monotonic functions: one-one, onto, inequalities, limits** (level 3-4, real E/M/H 0/0/3, n=3, 2019-26: 3, last 2024, imp 1.69, picture no 0%)
  idea: A strictly monotonic function is one-one: compare inputs instead of outputs, or find range from end values. | trap: Applying inequality direction wrongly for decreasing g; not using monotonic bounds for the limit squeeze.
  variants: f(g(a)) > f(g(b)) reduces to g(a) vs g(b); range of e^(x^3-3x+1) on (-inf,-1]; limit f(5x)/f(x) squeezed by monotonicity (hardest)
  anchor: jee-hostserver001-jaoe38c1lsd4jja0 (hard, 2024)

## Critical points and local extrema

### Stationary and critical points
- **AD10 Stationary and critical points: existence, count, absence** (level 2-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2024, imp 1.28, picture no 0%)
  idea: Critical points are where f'=0 or f' does not exist; count them or demand none. | trap: Counting only f'=0; for 'no critical point' forgetting the condition is on the sign of f' including a parameter-dependent amplitude.
  variants: count critical points of (x-2)^(2/3)(2x+1); parameter range for no critical point (hardest)
  anchor: jee-hostserver001-lv5grwiz (medium, 2024)

### First and second derivative tests for local maxima and minima
- **AD11 Local maxima and minima of a given function: solve f' = 0 and classify** x2 (level 1-4, real E/M/H 0/2/3, n=8, 2019-26: 5, last 2024, imp 2.277, picture no 0%)
  idea: Find the stationary points, then classify each by the sign change of f' or by the sign of f''; read local maximum/minimum points or values. | trap: Using f'' at a point where it is 0; losing a chain factor (sin x in a polynomial of cos x) and so missing stationary points; giving a local value when the absolute value is asked.
  variants: x/2 + 2/x or a quartic: points of local max and min (level 1); cubic x^3 - px + q with three real roots: where max and min lie (level 2); function built from a determinant or a scalar triple product, then sum of max and min values (level 3); f(x)/g(x) with substitution t = x - 1/x: local minimum value (level 3); polynomial in cos x on (0, 2pi): number of local maxima, chain factor sin x (level 4); local minimum point depending on lambda must satisfy a rational inequality (level 4)
  anchor: jee-hostserver001-luy9clmh (hard, 2024)

### First derivative test for local maxima and minima
- **AD12 Monotonicity and extrema of a function defined by an integral** (level 2-3, real E/M/H 0/1/0, n=2, 2019-26: 1, last 2025, imp 1.035, picture no 0%)
  idea: f'(x) is the integrand at the upper limit times the derivative of that limit (Leibniz rule); the sign changes of this product give increase, decrease, maxima and minima. | trap: Forgetting the chain factor 2x for the upper limit x^2 (it adds the point x = 0); counting zeros of the integrand that lie outside the given interval.
  variants: integral of sqrt(t) sin t from 0 to x: local max and min on (0, 5pi/2) (level 2); integral up to x^2 of (t^2 - 8t + 15)e^t: number of local maxima and minima (level 3); interval where an integral-defined function increases (level 2)
  anchor: jee-hostserver001-m6rp62j4 (medium, 2025)
- **AD13 Local extremum of a variable power u(x)^v(x): take logs** (level 3-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2023, imp 0.84, picture no 0%)
  idea: Take the log of f (or substitute t = sin^2 x), differentiate, find the stationary point and evaluate f there. | trap: Differentiating u^v by the power rule; forgetting to exponentiate back to the value of f; ignoring the domain of sin x.
  variants: (2/x)^(x^2), x > 0: local maximum value (level 3); (c/(2 sin x))^(sin^2 x): substitute t = sin^2 x, value then an expression (level 4); x^(1/x) greatest at x = e: compare n^(1/n) terms (level 3)
  anchor: pyq-jm-2023-04-12-s1-q09 (hard, 2023)
- **AD14 Parameter condition on where extrema lie** (level 2-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2023, imp 0.774, picture no 0%)
  idea: Convert 'maximum for x<0, minimum for x>0' or 'exactly one max and one min' into conditions on the roots of f' (sign, distinctness). | trap: Using only the discriminant and ignoring root signs/location; forgetting lambda=0 case.
  variants: roots of f' of opposite sign gives p range; exactly one max and one min with trig and parameter (hardest)
  anchor: jee-hostserver001-1ldu57hdx (medium, 2023)
- **AD39 Extremum exceptions: cusp where f' does not exist, or f' = 0 without a sign change** (level 2-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2024, imp 1.05, picture no 0%)
  idea: A point is an extremum only where f' changes sign: a cusp where f' does not exist can be one, and a stationary point from an even power in f' is not; decide by one-sided signs or by the parity of the powers. | trap: Calling every root of f' an extremum; skipping x = 0 in 2x + 3x^(2/3) because f'(0) does not exist; not checking n even versus odd in (x - 3)^n1 (x - 5)^n2.
  variants: 2x + 3x^(2/3): local max at -1 and local min at the cusp 0 (level 2); f' given as (x - 1)^2 (x - 2)^3 (x - 3): count extrema (level 3); (x - 3)^n1 (x - 5)^n2: which statement on extrema is NOT true, by parity of n1, n2 (level 4)
  anchor: jee-hostserver001-jaoe38c1lsfksmfv (medium, 2024)

### Points of inflection and concavity
- **AD16 Points of inflection and concavity** (level 3-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2022, imp 0.672, picture no 0%)
  idea: Inflection = f'' changes sign; f' increasing/decreasing intervals come from the sign of f''. | trap: Treating f''=0 as automatically inflection; sign of f'' near x=0 for |x| functions.
  variants: x cos^-1(-sin|x|) f' behaviour; 3^((x^2-2)^3+4) P, Q, R statements (hardest)
  anchor: jee-hostserver001-1l6p31rwv (hard, 2022)

### Local extrema of piecewise, modulus and greatest integer functions
- **AD17 Local extrema of modulus, piecewise and greatest-integer functions** (level 2-4, real E/M/H 0/1/2, n=4, 2019-26: 3, last 2025, imp 2.438, picture no 0%)
  idea: Sketch/analyse each branch, then test kinks and breaks directly from the left/right behaviour. | trap: Ignoring the kink point of |.|; applying derivative test at a non-differentiable point; counting maxima/minima in the wrong number.
  variants: local min at the break with parameter k; |(x-1)(x^2-2x-3)| + x - 3 count of minima and maxima; piecewise sum of local minimum values; ||x+2| - 2|x|| count (hardest)
  anchor: jee-hostserver001-m9gxgb7g (hard, 2025)

### Finding unknown constants or the function from extremum and tangent data
- **AD18 Find constants from extremum or turning-point data, then use them** x2 (level 1-4, real E/M/H 1/6/1, n=10, 2019-26: 8, last 2025, imp 4.436, picture no 0%)
  idea: Put f'(x0) = 0 at each given extreme or turning point (or use the given extreme value), solve for the constants, then classify or evaluate what is asked. | trap: Mixing up which point is the maximum and which the minimum (p^2 = q only works one way); forgetting a > 0; using f(x0) = 0 instead of f'(x0) = 0.
  variants: max at p and min at q with p^2 = q, or x1 x2 relation (2x^3 - 9ax^2 + 12a^2 x + 1): find a (level 2); x = -1, 2 extreme points of a log|x| + b x^2 + x: a, b (level 1); critical point given: find a, then the nature of the other point (level 2); two functions with a common extreme point (level 3); minimum value given (5x^2/2 + alpha/x^5 has min 14): alpha (level 2); increasing in (0,1] and decreasing in [1,5): f'(1) = 0 fixes a, then a root of another equation (level 4); f increasing then decreasing at x0 fixes a; classify the extremum of a second function (level 1)
  anchor: jee-hostserver001-1krpzb31f (easy, 2021)
- **AD19a Rebuild a polynomial from its critical points and values** x2 (level 2-4, real E/M/H 0/1/6, n=7, 2019-26: 7, last 2022, imp 2.127, picture no 0%)
  idea: Write f' from its known zeros (f' = k(x - a)(x - b)...) or take a general polynomial, integrate, and fix the constants from the given values or touching conditions; then evaluate. | trap: Forgetting the leading constant k or the constant of integration; reading 'touches the x-axis at P' as only y(P) = 0 (y'(P) = 0 too); in f(x) = x^3 - 3x^2 - (3/2)f''(2)x + f''(1) not differentiating first to find the self-referenced numbers.
  variants: cubic with a local max value and a local min value given: p(0) (level 2); cubic with f(1), f(-1) given, min at 1 and f' min at -1: f(3) (level 3); quartic with extreme points -1, 0, 1: solve f(x) = f(0) (level 3); curve touches the x-axis at P and has a given slope at Q (level 3); cubic vanishing at -3, extrema at 1 and -1 and an integral given (level 4); f defined with its own f''(1), f''(2): differentiate, solve, then sum of local minimum values (level 4)
  anchor: pyq-jm-2022-07-25-s1-mat-07 (hard, 2022)
- **AD19b Polynomial fixed by a limit at 0 plus its critical points** (level 3-4, real E/M/H 0/0/3, n=4, 2019-26: 3, last 2026, imp 1.926, picture no 0%)
  idea: A finite limit of f(x)/x^k as x -> 0 kills every term below x^k and fixes the x^k coefficient; the critical points then fix the rest (f' = c x^m (x^2 - 1) style). | trap: Keeping the constant or linear terms; reading lim (2 + f(x)/x^3) = 4 as f(x)/x^3 -> 4 instead of 2; wrong degree count after the limit.
  variants: degree 4, extrema at 1 and 2, lim [1 + f(x)/x^2] = 3: f(2) (level 3); degree 5, critical points +-1, lim f(x)/x^3 given: f(2) - f(-2) (level 4); degree 6 monic, extrema +-1, lim f(x)/x^3 = 1: 5f(2) (level 4)
  anchor: pyq-jm-2026-04-02-s2-q18 (hard, 2026)

## Absolute extrema and range

### Absolute maximum and minimum on a closed interval
- **AD20 Absolute extrema of a smooth function on a closed interval** x2 (level 1-4, real E/M/H 0/4/3, n=9, 2019-26: 7, last 2026, imp 4.539, picture no 0%)
  idea: Compare f at critical points inside the interval with f at the endpoints; the interval itself may be defined by an inequality. | trap: Skipping an endpoint; forgetting to solve the interval from x^2+30<=11x; local vs absolute.
  variants: cubic on a closed interval: M and m (level 1); interval given as an inequality such as x^2 + 30 <= 11x (level 2); (x + 3)^2 (x - 2)^3 on [-4, 4] or x^2025 - x^2000 on [0, 1] (level 3); f(x) = (x^2 - 2x + 7)e^(cubic): the exponent decides (level 3); quartic with only x = 0 as root of P' and P(-1) < P(1) (level 4); critical points from given data, then absolute values with a log term (level 4)
  anchor: jee-hostserver001-1lsg4fvwc (medium, 2024)
- **AD21 Absolute extrema with modulus or greatest integer** (level 2-4, real E/M/H 0/1/3, n=4, 2019-26: 4, last 2023, imp 1.741, picture no 0%)
  idea: Split the modulus at its zeros and compare candidate values on each piece and at the kinks. | trap: Differentiating |.| as if smooth; forgetting kink points as candidates.
  variants: |x^2-5x+6| - 3x + 2; |3x-x^2+2| - x with sqrt(17) kink; |2x^2+3x-2| + sin x cos x; |5x-7| + [x^2+2x] (hardest, greatest integer jumps)
  anchor: jee-hostserver001-1l589itwu (hard, 2022)

### Maximum, minimum and range of trigonometric, inverse trigonometric and exponential express...
- **AD22 Range or extreme value of a one-variable trig, inverse-trig or surd expression** (level 2-4, real E/M/H 0/1/2, n=4, 2019-26: 3, last 2024, imp 1.382, picture no 0%)
  idea: Reduce to one variable on its true domain (substitute t = sin x, or differentiate) and compare the stationary values with the end values or limits. | trap: Ignoring the domain (sin x in (0,1), x in [-1,1], surds needing 2 <= x <= 4); missing that inverse-trig terms are monotonic so the range comes from the end values.
  variants: 4/sin x + 1/(1 - sin x) = alpha has a solution: least alpha (level 2); 3 sqrt(x - 2) + sqrt(4 - x): minimum and maximum (level 3); 2cos^-1 x + 4cot^-1 x - 3x^2 - 2x + 10 on [-1, 1]: range [a, b] (level 4); maximum distance from the origin of a parametric (trig) curve (level 4)
  anchor: jee-hostserver001-lv2er3i1 (hard, 2024)

## Optimization problems

### Greatest area and least perimeter of plane figures
- **AD23 Largest area of a figure inscribed in a curve, triangle or rectangle** x2 (level 2-4, real E/M/H 0/4/3, n=8, 2019-26: 7, last 2025, imp 3.847, picture no 14%: only for a rectangle inscribed in an equilateral triangle (base on a side) or one rectangle tilted inside another; ellipse, parabola, circle and region cases are written in words)
  idea: Choose one variable for the free vertex, write the area, and maximise (symmetry fixes the other vertices). | trap: Using two variables without relating them; area of triangle with both vertices (x,y), (-x,y); angle parametrisation for rectangle in rectangle.
  variants: rectangle in an ellipse or under a parabola with base on the x-axis (level 2); triangle of greatest area in a circle, or with vertex at the origin and two vertices on a parabola (level 2); rectangle in the region between a parabola and a line x = k (level 3); rectangle inscribed in an equilateral triangle, figure given (level 3); rectangle in the region x <= y <= 9 - (11/3)x^2 (level 4); rectangle ABCD tilted inside rectangle PQRS: area as a function of the angle (level 4)
  anchor: jee-hostserver001-1lsg91cac (medium, 2024)
- **AD24a Wire cut into two shapes: least (or greatest) total area** (level 2-4, real E/M/H 0/0/3, n=4, 2019-26: 3, last 2022, imp 1.172, picture depends 33%)
  idea: Let one piece be x, write each shape's area from its perimeter (square side x/4, circle radius, hexagon or triangle side), add, and set the derivative of the sum to zero; the greatest total is at an end (all wire to one shape). | trap: Wrong area of the regular hexagon (3*sqrt(3)/2 a^2) or the equilateral triangle (sqrt(3)/4 a^2); giving the piece length when the side or a ratio is asked; calling the stationary point a maximum.
  variants: square and circle: side-to-radius relation at the minimum (level 2); square and equilateral triangle: side or ratio at the minimum (level 3); square and regular hexagon: length of the square piece (level 3)
  anchor: jee-hostserver001-1l545dst9 (hard, 2022)
- **AD24b Fixed fence around one figure: greatest area** (level 1-3, real E/M/H 0/2/0, n=2, 2019-26: 0, last 2017, imp 0.146, picture no 0%)
  idea: Write the area with the fence length as the constraint (sector: 2r + l = P and area = rl/2; two equal sides x at angle theta: area = x^2 sin(theta)/2) and maximise in one variable. | trap: Writing the sector area with theta in degrees; fencing the river side too; fixing the wrong variable.
  variants: circular sector with perimeter P: greatest area P^2/16 (level 2); park with two equal fenced sides and a river bank: greatest area (level 2); rectangle of fixed perimeter: the square gives the greatest area (level 1)
  anchor: jee-hostserver001-JRHASG5PZuMAMaza (medium, 2017)
- **AD25 Minimum area or intercept sum of a triangle cut by a line** (level 3-4, real E/M/H 0/0/2, n=3, 2019-26: 2, last 2021, imp 0.699, picture no 0%)
  idea: Write the line (through a fixed point, or tangent at a parametric point), find its intercepts, form area or sum, and minimise. | trap: Using wrong parametrisation of the tangent; minimising a product when asked for sum.
  variants: line through (1,2) least area triangle; tangent to ellipse: sum of intercepts minimum at theta; tangent to ellipse minimum area kab (hardest)
  anchor: pyq-jm-2021-03-18-s2-q68 (hard, 2021)

### Nearest point and shortest distance problems
- **AD26a Nearest or farthest point of a curve from a fixed point** (level 2-3, real E/M/H 0/1/0, n=2, 2019-26: 1, last 2020, imp 0.37, picture no 0%)
  idea: Write the squared distance from the fixed point to a general point of the curve in one variable (or a parameter) and extremise it within the curve's allowed range. | trap: Using a value outside the curve (y beyond the ellipse); missing that the extreme can sit at a vertex; forgetting the square root at the end.
  variants: origin to y = x^2 - 4: minimum distance (level 2); farthest point of an ellipse from a point on its axis: PQ^2 (level 3); nearest point of a parabola to a point on its axis (level 2)
  anchor: jee-hostserver001-hOgXPc5U67INRRRyO9jgy2xukfg6uw39 (medium, 2020)
- **AD26b Shortest distance from a curve to a line or a circle** (level 2-4, real E/M/H 0/1/2, n=3, 2019-26: 3, last 2025, imp 1.902, picture no 0%)
  idea: To a line, the nearest point has tangent slope equal to the line's slope; to a circle, minimise the distance from its centre to the curve (normal through the centre) and subtract the radius; an expression like (sqrt(...) - a)^2 + (x - b)^2 is a squared distance to a circle. | trap: Forgetting to subtract the radius; not seeing that the square-root expression is only a semicircle, so the extremes come from the centre line or the arc's ends.
  variants: point of y = x^2 + 7x + 2 nearest to y = 3x - 3, then the normal there (level 2); shortest distance between a parabola and a circle (level 4); max and min of (sqrt(8x - x^2 - 12) - 4)^2 + (x - 7)^2 read as a distance to a semicircle (level 4)
  anchor: jee-hostserver001-m9gxgbv7 (hard, 2025)
- **AD27 Extremise a sum of distances along a segment or line** (level 2-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2023, imp 0.774, picture no 0%)
  idea: Write the quantity in one variable along the segment/line and use its minimum, or compare endpoints for maximum. | trap: Missing that the maximum may be at an endpoint of the allowed t.
  variants: MD^2+MC^2 on AB between two poles; triangle perimeter with C(t,4) max and min (hardest)
  anchor: pyq-jm-2020-09-06-s1-q73 (medium, 2020)

### Extremum of an expression under a constraint
- **AD28 Extreme value of a two-variable expression under a constraint** (level 1-4, real E/M/H 0/0/1, n=2, 2019-26: 1, last 2022, imp 0.424, picture no 0%)
  idea: Use the constraint to write the expression in one variable (or a trig substitution, or weighted AM-GM) and extremise it. | trap: Maximising each variable separately; ignoring positivity; for x y^4 on x + y = k the maximum is at y = 4x, not x = y.
  variants: p + q when p^2 + q^2 = 1: trig substitution (level 1); x y^2 or x^2 y when 2x + 3y = k (level 2); x y^4 maximum on the line through (k, 0) and (0, k): which line the point lies on (level 3)
  anchor: jee-hostserver001-1l5vzjzdv (hard, 2022)

### Greatest volume and least surface area of solids
- **AD29 Solid of greatest volume or least surface under a fixed constraint** (level 2-4, real E/M/H 0/1/1, n=3, 2019-26: 2, last 2019, imp 0.587, picture no 0%)
  idea: Write the volume (or surface) of the cone or cylinder in one variable using the constraint (inscribed in a sphere: r^2 = h(2R - h); fixed slant height; fixed volume or surface) and extremise. | trap: Wrong sphere relation for a cone (r^2 = h(2R - h)) versus a cylinder (r^2 = R^2 - h^2/4); answering h when the curved surface area is asked.
  variants: cylinder of greatest volume in a sphere: its height (level 2); cone of greatest volume in a sphere, then its curved surface area (level 3); cone with fixed slant height: greatest volume (level 3); closed cylinder of fixed volume: least surface when h = 2r (level 2)
  anchor: jee-hostserver001-2wavbu9DmtWZrZAiqfr4E (medium, 2019)
- **AD30 Open box from a sheet: maximum volume and its surface** (level 2-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2023, imp 0.84, picture no 0%)
  idea: Volume of the folded box V = x(a-2x)(b-2x); maximise x, then compute asked quantity. | trap: Taking larger root of V' = 0 outside (0, min(a,b)/2); forgetting the box has no top for surface area.
  variants: square sheet 30 cm then total surface area; rectangular a x b general x (hardest)
  anchor: jee-hostserver001-1lgxt9s39 (medium, 2023)

## Mean value theorems and roots of equations

### Number of real roots of an equation using monotonicity and extrema
- **AD31 Number of real roots when f is strictly monotonic** (level 1-4, real E/M/H 1/2/2, n=6, 2019-26: 5, last 2024, imp 2.363, picture no 0%)
  idea: If f' has a fixed sign (odd polynomial, e^x terms) there is exactly one root; locate it by sign change. | trap: Counting complex roots; not proving f' is positive; ignoring the domain [1/2,1].
  variants: x^7+5x^3+3x+1 = 0 number of solutions; e^(4x)+2e^(3x)-e^x-6 roots; polynomial degree 5 root in (a,a+1) (hardest); 4sqrt2x^3-3sqrt2x-1 on [1/2,1] and cos(pi/12); cos x - x + 1 only one root statement
  anchor: jee-hostserver001-lv5gt1vv (medium, 2024)
- **AD32 Number of real roots using local extrema values** (level 2-4, real E/M/H 0/2/3, n=5, 2019-26: 5, last 2025, imp 2.889, picture no 0%)
  idea: Find local max/min of the polynomial and use their signs (and IVT) to count the crossings; for 'three distinct roots' put the parameter between the two extreme values. | trap: Counting turning points not crossings; forgetting end behaviour; equal extreme value gives a repeated root.
  variants: 3x^4 + 4x^3 - 12x^2 + 4 = 0: distinct real roots (level 2); x^5 - 20x^3 + 50x + 2: crossings of the x-axis (level 3); 5x^3 - 15x - a = 0 has three distinct roots: a between the two extreme values (level 3); 2^x - x^2 and its derivative: number of zeros of each (level 4); NOT-correct statement among: monotonic intervals, f(x) = k has exactly two solutions, a root in (e, e+1) by sign change (level 4)
  anchor: jee-hostserver001-jaoe38c1lsf0sbol (hard, 2024)

### Rolle's theorem
- **AD33 Rolle's theorem: equal end values force f'(c) = 0** (level 2-3, real E/M/H 0/1/2, n=3, 2019-26: 3, last 2021, imp 0.983, picture no 0%) OUT OF SYLLABUS: Rolle's theorem was removed from the NTA JEE Main syllabus from 2024 (applications of derivatives = rate of change, monotonicity, maxima and minima); last asked 2021
  idea: Impose f(a) = f(b) (and the stated c with f'(c) = 0) to find the constants, or use the equal values to claim a zero of f' (and by IVT other values of f') inside the interval. | trap: Skipping the condition f(a) = f(b); claiming existence statements without checking the range of f' on the interval.
  variants: Rolle on [1,2] with f'(4/3) = 0: (a, b) (level 2); f(2) = f(4) = 0: statements on where f' takes the values -1 and 0 in (2, 4) (level 4)

### Lagrange's mean value theorem
- **AD34 Lagrange mean value theorem: find c** (level 1-3, real E/M/H 1/1/0, n=2, 2019-26: 2, last 2020, imp 0.524, picture no 0%) OUT OF SYLLABUS: Lagrange's mean value theorem was removed from the NTA JEE Main syllabus from 2024; last asked 2020
  idea: Set f'(c) = (f(b)-f(a))/(b-a) and solve for c. | trap: Reading average speed attained as the midpoint without computing.
  variants: average speed of car attained at c (quadratic); c for x log x on [1,e]

## Tangents and normals

### Equation of tangent and normal at a point or with a given slope
- **AD35 Equation of tangent or normal at a point, or parallel to a line** (level 1-4, real E/M/H 1/3/1, n=5, 2019-26: 5, last 2022, imp 1.589, picture no 0%) OUT OF SYLLABUS: Tangents and normals (calculus) were removed from the NTA JEE Main syllabus from 2024; last asked 2022
  idea: Differentiate (often implicitly), find the slope at the point, write tangent y-y0 = m(x-x0) or normal -1/m, or impose slope condition. | trap: Using tangent slope for the normal; implicit differentiation with y in the exponent; forgetting the point must lie on the curve.
  variants: y = x + sin y parallel to a given chord; normal of (1+x)^(2y)+cos^2(sin^-1 x) at x=0 (hardest); which curve has the given line as tangent; find a,b,c from tangent at origin and a point; tangent at (a,b) for x^n family

### Tangents from an external point and tangent-normal combinations
- **AD36 Tangent through a given or external point, and tangent meeting the curve again** (level 2-4, real E/M/H 0/2/0, n=2, 2019-26: 2, last 2022, imp 0.737, picture no 0%) OUT OF SYLLABUS: Tangents and normals (calculus) were removed from the NTA JEE Main syllabus from 2024; last asked 2022
  idea: Take a general point (t,f(t)), form its tangent, and impose the given condition (passes through a point, meets the curve again) to find t. | trap: Taking the given external point as the point of tangency; missing the second intersection (cubic factor (x-t)^2).
  variants: tangent to y=x^3 at t meets curve again, ratio point; tangent of cubic passes through origin, check which curve it lies on; tangent from a point to parabola whose normal is intercept form (hardest)

### Angle between two curves, orthogonal and touching curves
- **AD37 Angle between curves, orthogonality and touching curves** (level 3-4, real E/M/H 0/0/3, n=3, 2019-26: 3, last 2021, imp 0.983, picture no 0%) OUT OF SYLLABUS: Angle between curves (tangents and normals) was removed from the NTA JEE Main syllabus from 2024; last asked 2021
  idea: Find the point of intersection, compute both slopes, then use tan(angle) = |(m1-m2)/(1+m1m2)| or m1*m2 = -1. | trap: Using slopes at different points; for orthogonal ellipses use the confocal condition a-b = c-d.
  variants: x=y^4 and xy=k right angle gives (4k)^6; ellipse and circle x^2+y^2=ab angle; confocal-type orthogonality a-b=c-d (hardest)

## Critical points and local extrema

### Second derivative test and higher-order derivative test
- **AD38 Greatest or least slope of a curve: extremise f', not f** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2021, imp 0.328, picture no 0%)
  idea: The slope is f'(x); set f''(x) = 0 and check the sign change of f'' (or f''') to find where the slope is greatest or least, then give the point or the slope. | trap: Setting f'(x) = 0, which extremises f, not the slope; giving x when the point (x, y) or the slope value is asked.
  variants: point of maximum slope of a quartic (level 2); greatest slope of y = -x^3 + 3x^2 + 9x - 27 (level 2); least slope with a parameter, and where it occurs (level 3)
  anchor: jee-hostserver001-cPe9u55dm7F2RKDxWx1kluh1ma0 (medium, 2021)

## Increasing and decreasing functions

### Inequalities and comparisons from monotonic functions
- **AD40 Compare two numbers or prove an inequality with a monotonic helper function** (level 2-4, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: Build the helper whose monotonicity settles the claim (ln x / x for a^b versus b^a, tan x / x or sin x / x, ln(1 + x) versus x), find where it increases or decreases, and compare its values. | trap: Comparing by rough decimals instead of the helper; using the helper across a turning point (ln x / x turns at e).
  variants: e^pi versus pi^e (or 2^3 versus 3^2) via ln x / x, greatest at e (level 2); for 0 < x < pi/2: sin x > 2x/pi or tan x / x versus x / sin x (level 3); x/(1 + x) < ln(1 + x) < x for x > 0 inside a statement question (level 3)

## Optimization problems

### Applied optimisation: cost, profit, revenue and time
- **AD41 Applied optimisation: cost, time or profit in one variable** (level 2-3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: Write the quantity to optimise (cost of a journey, time, profit) from the story as a function of one variable, differentiate, and keep only a root the real situation allows. | trap: Minimising the cost per hour instead of the cost per journey (divide by the speed); dropping the fixed cost; keeping a negative or impossible root.
  variants: running cost a + b v^2 per hour: most economical speed for a fixed distance (level 3); profit = revenue - cost from a demand law: units for maximum profit (level 2); least time to reach a point with two different speeds on two stretches (level 3)

## Ranked by importance

1. AD03 Monotonic intervals from the sign of f' (5.541)
2. AD20 Absolute extrema of a smooth function on a closed interval (4.539)
3. AD18 Find constants from extremum or turning-point data, then use them (4.436)
4. AD23 Largest area of a figure inscribed in a curve, triangle or rectangle (3.847)
5. AD01 Related rates of solids (sphere, cone, melting, filling) (3.701)
6. AD04 Monotonicity of piecewise and modulus functions: each piece, then the joint (3.483)
7. AD06 Parameter for which a function is monotonic (2.947)
8. AD32 Number of real roots using local extrema values (2.889)
9. AD17 Local extrema of modulus, piecewise and greatest-integer functions (2.438)
10. AD31 Number of real roots when f is strictly monotonic (2.363)
11. AD11 Local maxima and minima of a given function: solve f' = 0 and classify (2.277)
12. AD19a Rebuild a polynomial from its critical points and values (2.127)
13. AD19b Polynomial fixed by a limit at 0 plus its critical points (1.926)
14. AD26b Shortest distance from a curve to a line or a circle (1.902)
15. AD21 Absolute extrema with modulus or greatest integer (1.741)
16. AD09 Strictly monotonic functions: one-one, onto, inequalities, limits (1.69)
17. AD22 Range or extreme value of a one-variable trig, inverse-trig or surd expression (1.382)
18. AD07 Monotonicity of f(x)+f(a-x) using f''>0 (1.362)
19. AD10 Stationary and critical points: existence, count, absence (1.28)
20. AD05 Sign of an unfactorable f': settle it with f'' or a standard inequality (1.23)
21. AD24a Wire cut into two shapes: least (or greatest) total area (1.172)
22. AD39 Extremum exceptions: cusp where f' does not exist, or f' = 0 without a sign change (1.05)
23. AD12 Monotonicity and extrema of a function defined by an integral (1.035)
24. AD13 Local extremum of a variable power u(x)^v(x): take logs (0.84)
25. AD30 Open box from a sheet: maximum volume and its surface (0.84)
26. AD14 Parameter condition on where extrema lie (0.774)
27. AD27 Extremise a sum of distances along a segment or line (0.774)
28. AD25 Minimum area or intercept sum of a triangle cut by a line (0.699)
29. AD16 Points of inflection and concavity (0.672)
30. AD08b Inequality valid for all x, y: swap x and y to force f (0.64)
31. AD29 Solid of greatest volume or least surface under a fixed constraint (0.587)
32. AD28 Extreme value of a two-variable expression under a constraint (0.424)
33. AD26a Nearest or farthest point of a curve from a fixed point (0.37)
34. AD38 Greatest or least slope of a curve: extremise f', not f (0.328)
35. AD08a Bound f and f' from given bounds on f' and f'' (0.262)
36. AD24b Fixed fence around one figure: greatest area (0.146)
37. AD02 Related rates in plane geometry: points on curves, ladders, shadows, pursuit (0.017)
38. AD40 Compare two numbers or prove an inequality with a monotonic helper function (0)
39. AD41 Applied optimisation: cost, time or profit in one variable (0)
