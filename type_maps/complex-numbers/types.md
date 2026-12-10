# Complex Numbers (Mathematics): type map, 50 types

Real JEE Main 2019-26: 144 questions, easy/medium/hard 7/46/46 %, pictures 0%. Anchors (48 types): 8/46/46 %. In scope 49 types, 6 asked twice -> 55 questions if every type is asked; pictures: yes 0 types, depends 0.

Reviewer verdict: major fixes. Draft sound on big families, loose at the edges: 6 splits (CN17, CN25, CN29, CN30, CN33, CN41), 3 new types (CN42 max argument by tangent, CN43 polynomial with complex factor, CN44 ray arg(z-z0)), 8 train questions moved to the type whose idea they use, CN16 idea corrected (no reflection needed). Unsure: square root of a complex number (CN08) and triangle inequality (CN12, CN14) left the printed 2024 syllabus, but 2024-26 papers still needed them, so kept; De Moivre/omega never printed yet asked yearly. CN25b (Q134) is a Quadratic Equations question. CN44 evidence is from memory. Teacher: check CN27 vs CN29a boundary and CN04 at two questions.

Level = band 1-4 by the level rule; real E/M/H = Bhokal difficulty of the type's real questions (easy 1-2, medium 3, hard 4-5). Picture: yes = draw it; depends = only when the set-up must be seen; no = words. x2 = ask twice in a chapter test.

## Algebra of complex numbers

### Powers of i and sums of powers of i
- **CN01 Powers of i and of (1+i)/(1-i): period 4** (level 1-4, real E/M/H 0/3/1, n=5, 2019-26: 4, last 2024, imp 1.445, picture no 0%)
  idea: i^n depends only on n mod 4, and (1+i)/(1-i) = i; reduce the exponent mod 4 (or find the smallest power that returns 1). | trap: Least n must satisfy every condition at once (m/2 and n/3 both multiples of 4); i^(n!) is 1 for every n >= 4, so only the first three terms matter.
  variants: (1+i)/(1-i) = i, least n or general x with power = 1; ratio of roots of x^2-2x+2=0 is i, least n; sum of (1 - i^(n!)) over n = 1..m; matrix with i whose power must be the identity (period 8, hard); sum of consecutive powers of i: four in a row cancel
  anchor: jee-hostserver001-lv5gsy4m (medium, 2024)

### Sum, product and quotient of complex numbers in a+ib form
- **CN02 Reduce to a + ib and use the two parts** (level 2-4, real E/M/H 0/1/2, n=3, 2019-26: 3, last 2025, imp 1.85, picture no 0%)
  idea: Multiply out, or rationalise with the conjugate of the denominator, to reach a + ib; then use the real and imaginary parts as asked. | trap: i^2 = -1 sign slips in a cube or a conjugate product; when the parts carry sin and cos, the max/min needs the range of a sin 2t + b cos 2t + c, not separate maxima.
  variants: cube of a + ib, read x and y (medium); z^(1/3) = p + iq, then x/p + y/q in terms of p^2 - q^2 (AIEEE 2004); product of two numbers with sin t, cos t coefficients, then max + min of (real + imaginary) (hard, 2025); two-part numerical: count solutions of |1-i|^x = 2^x and simplify a long quotient to get |z|/arg z (hard, 2024)
  anchor: jee-hostserver001-m9fnuslc (hard, 2025)

### Conjugate of a complex number and its properties
- **CN03 Conjugate and its properties** (level 1-3, real E/M/H 0/1/0, n=2, 2019-26: 1, last 2022, imp 0.428, picture no 0%)
  idea: conj(z1 z2) = conj(z1) conj(z2), conj(1/z) = 1/conj(z), and z^n + conj(z)^n = 2 Re(z^n): conjugate the whole expression term by term. | trap: The question gives the CONJUGATE and asks the number (conjugate back); in z^5 + conj(z)^5 only the even powers of i survive.
  variants: conjugate of 1/(i-1); z^5+conj(z)^5 = 2Re(z^5) via expansion
  anchor: jee-hostserver001-1l6p0k7zx (medium, 2022)

### Equality of complex numbers and finding unknown constants
- **CN04 Ratio with sin t or cos t purely imaginary (or real part given): solve for the angle** x2 (level 2-4, real E/M/H 0/5/1, n=7, 2019-26: 6, last 2025, imp 3.206, picture no 0%)
  idea: Multiply by the conjugate of the denominator, set the real part to 0 (or to the given value) to get sin^2 t or cos^2 t, then list every angle in the stated interval. | trap: Missing angles in the interval (both signs of sin t, all quadrants, end points open or closed); purely imaginary also needs the imaginary part non-zero.
  variants: one value of t (medium); sum of all t in an interval such as (-pi/2, pi) or [-pi, 2pi] (medium); real part zero, then a trig expression in t (medium); real part equal to a given number, sum of t^2 (medium, 2025); two angles, each from its own ratio, set of pairs and a sum over it (hard)
  anchor: jee-hostserver001-m9dm9zkg (medium, 2025)
- **CN05 Equate real and imaginary parts to find unknown real constants** (level 2-4, real E/M/H 0/2/1, n=3, 2019-26: 3, last 2024, imp 1.362, picture no 0%)
  idea: Put the given z (or z = x + iy) into the equation, clear the denominator, and equate real parts and imaginary parts: two real equations give the unknowns. | trap: |z + 1| is a real number, not complex; a natural-number or non-zero condition picks one value; cross-multiplying without checking the excluded points.
  variants: linear equation (x + iy)(a + ib) = c + id type, find x and y (easy form); Im z known in a bilinear equation with a natural number n (medium); |z + 1| = alpha z + beta (1 + i) with z given (medium); ratio of two quadratics in z is real at z = alpha + ki, find alpha (hard)
  anchor: jee-hostserver001-jaoe38c1lsf02zvt (medium, 2024)

### Equations mixing z, its modulus and its conjugate
- **CN06 Linear equation mixing z and a modulus: |z + a| = z + c** (level 2-3, real E/M/H 1/1/0, n=2, 2019-26: 2, last 2023, imp 0.722, picture no 0%)
  idea: The modulus is a real number, so with z = x + iy the imaginary parts fix y at once; the real parts then give one equation with a square root for x. | trap: After squaring, a root that makes the real side negative must be thrown out.
  variants: |z| + z = 3 + i, find |z| (easy); |z + 2| = z + 4(1 + i), then a quadratic with roots alpha+beta and alpha*beta (medium); z + sqrt2 |z + 1| + i = 0 type, find |z|
  anchor: jee-hostserver001-ogP6rmBUumLbGPZQG5z8i (easy, 2019)
- **CN07 Nonlinear equation in z and conj z: find ALL solutions** x2 (level 3-4, real E/M/H 0/4/6, n=10, 2019-26: 10, last 2026, imp 5.27, picture no 0%)
  idea: Take the modulus of both sides to get the possible |z| (0 or one fixed value), then multiply by z (z conj z = |z|^2) to get z^n = constant; or put z = x + iy and solve the two real equations. Then count or add over all solutions. | trap: Losing z = 0 on dividing by z; counting only real or only non-real roots; ignoring a stated exclusion (z non-zero, xy non-zero).
  variants: z^2 + k conj z = 0: number of solutions or sum of |z|^2 (0 and three points on a circle); conj z = i z^2: area of the polygon of the non-real roots (hard); mixed terms such as conj z = i(z^2 + Re conj z) or conj z = iz^2 + z^2 - z, by x + iy (hard); z^2 = i|z|^2 gives a line (locus form, medium); (conj z)^2 + |z| = 0: sum and product of the non-zero solutions; z^2 = conj z * 2^(1-|z|) forces |z| = 1 and z^3 = 1, then a second condition (hard)
  anchor: pyq-jm-2026-01-22-s2-q14 (hard, 2026)

### Square root of a complex number
- **CN08 Square root of a complex number; quadratic with complex coefficients solved fully** (level 3-4, real E/M/H 0/2/1, n=3, 2019-26: 3, last 2026, imp 2.512, picture no 0%)
  idea: sqrt(a + ib) = +-(p + iq) from p^2 - q^2 = a, 2pq = b, p^2 + q^2 = |a + ib|. A quadratic with complex coefficients is solved by the usual formula with this square root of the discriminant, giving the actual roots. | trap: Sign of pq must match the sign of b; both +- roots count; roots of a complex-coefficient quadratic are NOT conjugates, so |z1|^2 + |z2|^2 or Re z1 Re z2 + Im z1 Im z2 needs the actual roots, not Vieta.
  variants: imaginary part of sqrt(3 + 2 sqrt(-54)) - sqrt(3 - 2 sqrt(-54)): all sign cases (hard); solve z^2 + 4z - (1 + 12i) = 0, then |z1|^2 + |z2|^2 (2026, medium); roots alpha + i beta and gamma + i delta of a complex-coefficient quadratic, then alpha*gamma + beta*delta (2025, medium)
  anchor: pyq-jm-2026-04-05-s2-q02 (medium, 2026)

## Modulus and argument

### Modulus of a complex number and its properties
- **CN09 Modulus of a product, quotient or power without expanding** (level 1-4, real E/M/H 1/2/1, n=4, 2019-26: 4, last 2026, imp 2.381, picture no 0%)
  idea: |z1 z2| = |z1||z2|, |z1/z2| = |z1|/|z2|, |z^n| = |z|^n: take the modulus factor by factor; a ratio of modulus 1 means |numerator| = |denominator|. | trap: Splitting |z1 + z2| as |z1| + |z2|; expanding a long product instead of multiplying the moduli.
  variants: |(1+i)(1+2i)...(1+ni)|^2 = product of (1+k^2) = given number, find n (2026, medium); all points (alpha + i)/(alpha - i) lie on |w| = 1 (easy); |alpha^8 + beta^8| when alpha^2 = beta^2 is known from the equation (medium); modulus given, find a real parameter a, then conj z (2019); unit-modulus ratio plus a circle condition with ab < 0, greatest-integer answer (hard)
  anchor: pyq-jm-2026-01-24-s2-q22 (medium, 2026)
- **CN25a Inequality in |z| alone: put |z| = t >= 0** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2021, imp 0.328, picture no 0%)
  idea: z appears only through |z|: set t = |z| >= 0, simplify the log or exponential (it is monotonic), solve the real inequality for t and read the least or greatest |z|. | trap: A base between 0 and 1 reverses the inequality; t >= 0 removes the negative branch; the constant side (log of a modulus such as |5 sqrt7 + 9i| = 16) must be evaluated first.
  variants: exp(((|z|+3)(|z|-1)/(|z|+1)) ln 2) >= log base sqrt2 of |5 sqrt7 + 9i|: least |z| (2021, hard); log of a rational expression in |z| less than a constant: the disc |z| < r
  anchor: jee-hostserver001-ye1emd881Y8Z3i9nuW1kmiwzsy1 (hard, 2021)

### Argument of a complex number and its properties
- **CN10 Modulus and argument conditions on two numbers: write z in terms of w** (level 2-4, real E/M/H 0/0/1, n=4, 2019-26: 1, last 2021, imp 0.346, picture no 0%)
  idea: arg(z1 z2)=arg z1+arg z2, arg(conj z) = -arg z; combine with a modulus relation to identify z in terms of w | trap: arg(conj z) = -arg z and arg(1/w) = -arg w; a difference of 3pi/2 must be brought back into the principal range (-pi, pi].
  variants: |z| = |w| and arg z + arg w = pi, so z = -conj w (medium); |zw| = 1 and arg z - arg w = pi/2, so conj(z) w = -i (medium); conj z + i conj w = 0 with arg(zw) = pi, find arg z (hard); difference 3pi/2, then the argument of (1 - 2 conj(z) w)/(1 + 3 conj(z) w) (hard)
  anchor: pyq-jm-2021-07-20-s1-mat-11 (hard, 2021)
- **CN42 Greatest / least argument of z on a disc: tangent from the origin** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2026, imp 1.25, picture no 0%)
  idea: arg z is extreme where a line from the origin TOUCHES the circle |z - c| = r: tangent length sqrt(|c|^2 - r^2) and sin(angle with Oc) = r/|c| give the touching point; then evaluate what is asked. | trap: Taking the top point c + ir of the circle instead of the touching point; the touching point has |z| = tangent length, not |c|.
  variants: |z - 5| <= 3, z with the greatest principal argument is (16 + 12i)/5, then a modulus expression (2026, hard); |z - 25i| <= 15: greatest and least arg z; difference between the greatest and least argument = 2 arcsin(r/|c|)
  anchor: pyq-jm-2026-01-21-s2-q02 (hard, 2026)

### Polar form and Euler form
- **CN11 Polar form and principal argument** (level 2-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2024, imp 1.152, picture no 0%)
  idea: Convert to r(cos theta + i sin theta) and fix the principal argument by the quadrant of the point | trap: tan of an obtuse angle is negative, so the sign of each part and hence the quadrant changes; r must come out positive (2 sec(3pi/8), not 2 sec(5pi/8)).
  variants: polar form of (i - 1)/(cos pi/3 + i sin pi/3) (medium); modulus and amplitude of 2 - 2i tan(5pi/8): tan is negative there (hard); simplify a long quotient to a + ib first, then (12/pi) arg z (2023)
  anchor: jee-hostserver001-jaoe38c1lsfkvcni (hard, 2024)

### Triangle inequality and greatest and least values of a modulus
- **CN12 Equality case of the triangle inequality** (level 1-4, real E/M/H 0/0/1, n=3, 2019-26: 1, last 2024, imp 0.657, picture no 0%)
  idea: |z1+z2|=|z1|+|z2| iff same argument; |z1-z2| = ||z1|-|z2|| iff opposite; apply to simplify a locus or a statement | trap: Equality needs the SAME direction (argument difference 0), not equal moduli; |z1 - z2| = |z1| + |z2| needs opposite directions (difference pi).
  variants: |z1 + z2| = |z1| + |z2|, so arg z1 - arg z2 = 0 (easy); |z^2 - 1| = |z|^2 + 1, so z^2 is a negative real: imaginary axis (medium); statement pair: sum of two unit vectors z/|z| has modulus at most 2, beside a false identity (hard, 2024)
  anchor: pyq-jm-2024-04-05-s1-mat-14 (hard, 2024)
- **CN13 Greatest / least |z - a| over a disc, circle or ring** (level 1-3, real E/M/H 1/2/0, n=4, 2019-26: 3, last 2026, imp 2.232, picture no 0%)
  idea: The extreme points lie on the line through a and the centre: distance from a to the centre plus or minus the radius. | trap: First divide to read centre and radius (|2z - 3(1+i)| = 2|z - 3(1+i)/2|); for a ring or the outside of a disc the nearest point may be on the other circle, or the minimum is 0 when a is inside the region.
  variants: |z + 4| <= 3, max |z + 1| (easy); |z| <= 1, min |z + (3+4i)/2| (easy); point a + ib where max |3iz + 6| is attained (medium); ring 3 <= |2z - 3(1+i)| <= 7, least distance to an outside point (2026, medium); |z| >= 2, least |z + 1/2| (2014)
  anchor: jee-hostserver001-lsam3k7w (easy, 2024)
- **CN14 Extreme |z| given |z - k/z| = c** (level 3-4, real E/M/H 0/1/0, n=2, 2019-26: 1, last 2022, imp 0.432, picture no 0%)
  idea: | |z| - k/|z| | <= |z - k/z| = c: with r = |z| this is a quadratic inequality r^2 - cr - k <= 0, whose larger root is the greatest |z|. | trap: Using |z - k/z| <= |z| + k/|z| (true but useless); the least |z| comes from the other inequality r^2 + cr - k >= 0.
  variants: |z-4/z|=2 max |z|; |z-1/z|=2 max |z|
  anchor: jee-hostserver001-1l6rdnyvc (medium, 2022)
- **CN15 Range of |z| on the diamond |Re z| + |Im z| = k** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2020, imp 0.262, picture no 0%)
  idea: |Re z| + |Im z| = k is a square with corners on the axes: |z| runs from k/sqrt2 (mid-side) up to k (corner), so any value outside that range is impossible. | trap: Allowing every |z| up to k (forgetting the lower limit k/sqrt2), or reading the locus as a circle.
  variants: value that |z| cannot take for k = 4 (2020, medium); greatest and least |z| on the diamond
  anchor: jee-hostserver001-lOLmjWCdgMiaiJ2BWW7k9k2k5khn9k5 (medium, 2020)
- **CN16 Least value of |z - a| + |z - b|** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2022, imp 0.41, picture no 0%)
  idea: For free z, |z - a| + |z - b| >= |a - b| with equality anywhere on the segment ab, so the minimum is the distance between the two fixed points. | trap: Differentiating or forcing an ellipse; if z is restricted to a line (say the real axis) with a and b on the same side, one point must be reflected in the line first.
  variants: minimum given as 5 sqrt2, find p in the point p sqrt2 i (2022, medium); direct minimum for two given points; z on the real axis and both points above it: reflect one point (one more step)
  anchor: jee-hostserver001-1l6f0l8mz (medium, 2022)

### Identities on |z1+z2| and |z1-z2| and unit-modulus numbers
- **CN17a Square the modulus: |w|^2 = w conj w to factorise a condition** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2024, imp 0.64, picture no 0%)
  idea: Square both sides, write each |.|^2 as the number times its conjugate, expand and factorise into (|z1|^2 - a)(|z2|^2 - b) = 0. | trap: The stated exclusion (z2 not unimodular, z1 and z2 distinct) decides which factor is zero; never cancel a factor that can vanish.
  variants: |(z1 - 2 z2)/(1/2 - z1 conj z2)| = 2, so |z1| = 1 or |z2| = 1/2 (2024, hard); (z1 - 2 z2)/(2 - z1 conj z2) unimodular and z2 not unimodular: z1 on a circle of radius 2 (JEE Main 2015); |z1 + z2|^2 + |z1 - z2|^2 = 2(|z1|^2 + |z2|^2) to find a missing modulus; |z1 + z2|^2 = |z1|^2 + |z2|^2 means z1 conj z2 is purely imaginary
  anchor: pyq-jm-2024-04-06-s2-mat-09 (hard, 2024)
- **CN17b Numbers of modulus 1: conj z = 1/z and z = cos t + i sin t** (level 2-4, real E/M/H 0/3/2, n=5, 2019-26: 5, last 2025, imp 4.64, picture no 0%)
  idea: On |z| = 1 replace conj z by 1/z (or write z = cos t + i sin t), so z/conj z = cis 2t and every expression with conjugates collapses or becomes a trig equation. | trap: |2 cos 2t| = 1 has 8 solutions in one full turn, not 4; z1 conj z2 has argument t1 - t2, not t1 + t2.
  variants: number of z with |z| = 1 and |z/conj z + conj z/z| = 1 (2025, medium); three points on the unit circle with given arguments: |z1 conj z2 + z2 conj z3 + z3 conj z1|^2 (2025, medium); |z1| = |z2| = |z3| = |1/z1 + 1/z2 + 1/z3| = 1, so |z1 + z2 + z3| = 1 (AIEEE); Im((w - 1)/w) with |w| = 1 is Im w itself (2024, hard); an equation with conj z and a real k on |z| = 1 collapses to a value of k, then a distance (2025, hard)
  anchor: jee-hostserver001-m6qvbw1f (medium, 2025)

## De Moivre's theorem and roots of unity

### Cube roots of unity: properties of omega
- **CN18 Cube roots of unity: 1 + w + w^2 = 0 and w^3 = 1 to reduce an expression** (level 1-4, real E/M/H 0/2/2, n=7, 2019-26: 4, last 2026, imp 3.331, picture no 0%)
  idea: Replace 1 + w by -w^2 (and so on) and w^3 by 1 until the expression is A + Bw, a determinant value, or a simple equation such as z^3 = constant. | trap: 1 + w = -w^2 (the sign); A + Bw form needs w^2 replaced by -1 - w; a number given as 2w + 1 = sqrt(-3) is still a cube root of unity.
  variants: (1 + w)^7 = A + Bw (easy); (2 + w)^4 = a + bw (medium); roots of (x - 1)^3 + 8 = 0 as 1 - 2w^k (medium); determinant with w entries equal to 3k, find k (hard); cyclic forms a + bw + cw^2: multiplying by w permutes them, so their 20th powers add to zero (2026, hard); determinant gives z^3 = 1, then count integer pairs (a, b) with |z - a| = |z + b| (2025, hard)
  anchor: pyq-jm-2026-01-22-s1-q22 (hard, 2026)

### High powers and series of omega and roots of z^2+z+1=0 or z^2-z+1=0
- **CN19 High powers and block sums with w (roots of z^2 + z + 1 or z^2 - z + 1)** x2 (level 2-4, real E/M/H 1/4/1, n=8, 2019-26: 6, last 2026, imp 4.016, picture no 0%)
  idea: Roots of z^2 + z + 1 = 0 are w, w^2 (period 3); roots of z^2 - z + 1 = 0 are -w, -w^2 (period 6). Reduce every exponent mod the period; z^n + 1/z^n repeats as -1, -1, 2, so add block by block. | trap: Using period 3 for z^2 - z + 1 = 0; when n is a multiple of 3 the term is 2, not -1; the leftover terms after the last full block.
  variants: alpha^101 + beta^107 for x^2 - x + 1 = 0 (medium); sum of (z^n + 1/z^n)^k for n = 1..N with k = 2, 3 or 4 (medium to hard); find N from the value of the sum (2025); argument of 3 + 6i z0^81 - 3i z0^93 (easy); number of common roots of z^1985 + z^100 + 1 and a cubic with root w; geometric series in w: (1 + a) sum of a^(2k) and sum of a^(3k) (2020); alternating sign form z^n + (-1)^n / z^n
  anchor: pyq-jm-2026-01-21-s1-q02 (medium, 2026)

### De Moivre's theorem for powers of complex numbers
- **CN20 De Moivre: a high power through polar form** x2 (level 2-4, real E/M/H 0/4/4, n=9, 2019-26: 8, last 2026, imp 3.712, picture no 0%)
  idea: Write each factor in polar form, raise to the power, then simplify angles to read the answer | trap: Wrong quadrant for the argument (-1 + i sqrt3 is 2pi/3, 1 - i is -pi/4); moduli of numerator and denominator raised to different powers must be tracked separately.
  variants: least n with (ratio)^n = 1 (easy); least n making (2i)^n/(1 - i)^(n-2) a positive integer (hard); (sqrt3 + i)^100 = 2^99 (p + iq), then an equation with roots built from p, q; sum of two quotients of 21st and 24th powers, then a second step with the integer part (hard); z = cis(pi/6): value of (1 + iz + z^5 + iz^8)^9 or (z^201 - i)^8; z^n + conj(z)^n = 2 r^n cos(n theta): sign of the real part (2019); locus fixes w first, then least n with w^n real (hard, two ideas)
  anchor: jee-hostserver001-1ldyaoer4 (hard, 2023)
- **CN21 Unit-modulus shortcut (1 + w)/(1 + conj w) = w, then De Moivre** (level 2-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2020, imp 0.262, picture no 0%)
  idea: For |w| = 1, (1 + w)/(1 + conj w) = w (multiply top and bottom by w). So the quotient is just w, written as cis of an angle, and its power follows from De Moivre. | trap: sin a + i cos a is cis(pi/2 - a), not cis a; rationalising the quotient directly is long and error-prone.
  variants: ((1 + sin(2pi/9) + i cos(2pi/9))/(1 + sin(2pi/9) - i cos(2pi/9)))^3 (2020, hard); arg((1 + z)/(1 + conj z)) for |z| = 1 and arg z = theta (JEE Main 2013, easier); ((1 + cos t + i sin t)/(1 + cos t - i sin t))^n = cos nt + i sin nt
  anchor: jee-hostserver001-LLy49LlJXzSsk8gnfijgy2xukewspm3b (hard, 2020)

### nth roots of unity: sum, product and factorisation
- **CN22 nth roots of unity: sum zero, product and factor form** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 0, last 2006, imp 0.012, picture no 0%)
  idea: The n roots of z^n = 1 are cis(2k pi/n); they add to 0 and x^n - 1 = product of (x - alpha_k). Rewrite the given sum as (sum of all the roots) minus the missing root. | trap: sin t + i cos t = i(cos t - i sin t): pull out i first; a sum starting at k = 1 misses the root 1.
  variants: sum over k = 1..10 of (sin 2k pi/11 + i cos 2k pi/11) = -i (2006); product of (2 - alpha_k) = 2^n - 1 from the factor form; roots of z^n = (z + 1)^n lie on the line Re z = -1/2
  anchor: jee-hostserver001-Ppy3N7ZDNZ9Ix0Av (medium, 2006)

## Quadratic equations

### Quadratic equations with complex roots
- **CN23 Real-coefficient quadratic with non-real roots: a conjugate pair** (level 1-4, real E/M/H 2/0/1, n=4, 2019-26: 3, last 2026, imp 1.875, picture no 0%)
  idea: Real coefficients force roots p + iq and p - iq: sum = 2p = -b/a, product = p^2 + q^2 = |z|^2 = c/a, and the discriminant is negative. | trap: The product of the roots is |z|^2, so a modulus condition fixes b or c directly; forgetting D < 0 gives the wrong range (beta > 1 for roots on Re z = 1).
  variants: one root 1 - 2i given, find alpha - beta (easy); both roots on the line Re z = 1: beta in (1, infinity) (hard); conjugate roots satisfying |z + 1| = 2 sqrt10, find b (hard); solve z^2 + 4z + 16 = 0 and add |z + sqrt3 i|^2 over the roots (2026, easy); cubic with real coefficients and one non-real root given
  anchor: pyq-jm-2026-04-04-s2-q02 (easy, 2026)

### Sum and product of roots, symmetric functions and new equations
- **CN24 Symmetric functions and power sums of the roots (Vieta / recurrence)** (level 3-4, real E/M/H 0/2/2, n=4, 2019-26: 4, last 2025, imp 3.28, picture no 0%)
  idea: From S = alpha + beta and P = alpha*beta build what is asked: alpha^2 + beta^2 = S^2 - 2P, alpha^3 + beta^3 = S^3 - 3PS, or lower high powers with the equation itself. It works the same with complex coefficients. | trap: With complex coefficients the roots are not conjugates, so |alpha|^2 is not alpha*beta; in a ratio of power sums use the equation to factor (for example alpha^4 = constant) instead of computing powers.
  variants: z1 + z2 and z1^3 + z2^3 given, find z1 z2, then |z1^4 + z2^4| (hard); ratio of power sums for 2z^2 - 3z - 2i = 0, real part (hard); an equation in z that reduces to a quadratic: sum of all possible z^2 = S^2 - 2P (medium); alpha^6 + alpha^4 + beta^4 - 5 alpha^2 using alpha^2 = alpha - 2 (medium)
  anchor: jee-hostserver001-m6ulv94k (hard, 2025)

### Quadratic expressions and quadratic inequalities
- **CN25b Range of a real rational function by the discriminant (not a complex-number type)** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2024, imp 0.64, picture no 0%) OUT OF SYLLABUS: Not a complex-number question (Bhokal mis-tag): range of a real rational function belongs to the Quadratic Equations chapter map; in JEE syllabus there, not asked from this chapter.
  idea: Put y = f(x), cross-multiply to a quadratic in x and use D >= 0 for real x to get the range of y. | trap: Forgetting the case where the coefficient of x^2 becomes zero.
  variants: max + min of (2x^2 - 3x + 8)/(2x^2 + 3x + 8) (2024, hard)

## Locus and regions in the Argand plane

### Locus |z-z1| = k|z-z2|: line or circle
- **CN26 Locus |z - z1| = k |z - z2|: bisector line (k = 1) or circle (k not 1)** x2 (level 1-4, real E/M/H 2/4/2, n=10, 2019-26: 8, last 2026, imp 4.939, picture no 0%)
  idea: k=1 gives the perpendicular bisector (line); k not 1 gives an Apollonius circle; find its centre and radius | trap: For k not 1 the centre is NOT the midpoint: square and collect to x^2 + y^2 + ...; with conj z the centre's imaginary part flips sign; a bisector that touches |z| = r gives one point only.
  variants: |z - i| = |z - 1| is a line through the origin (easy); |(z - 2)/(z - 3)| = 2: centre and radius (medium); bisector together with |z| = r, then another modulus or the point (medium); three equal distances |z - i| = |z + i| = |z - 1|: one point (easy); conj z in place of z, centre C, then a triangle area gives alpha (2025, hard); bisector and an Apollonius circle together, sum of |z|^2 over the common points (2026, hard)
  anchor: jee-hostserver001-1ldomvcuf (medium, 2023)

### Locus from an argument condition
- **CN27 Ratio (z - a)/(z - b) real or purely imaginary: line through a, b or circle on diameter ab** x2 (level 2-4, real E/M/H 0/4/3, n=8, 2019-26: 7, last 2025, imp 3.573, picture no 0%)
  idea: (z - a)/(z - b) real means z, a, b are collinear (a line); purely imaginary (real part zero) means angle azb is 90 degrees, a circle with ab as diameter. Then use that line or circle for what is asked. | trap: The point b (and a, for purely imaginary) is excluded, which decides statements like 'exactly two elements'; real gives the line and imaginary the circle, not the other way round.
  variants: ratio real: which statement about the line is NOT correct (medium); purely imaginary: least or greatest distance from the circle to a point (medium to hard); (z - alpha)/(z + alpha) purely imaginary with |z| = 2, so alpha = +-2 (medium); z^2/(z - 1) real: real axis or a circle (hard); two statements counting points of |z| = 1 with a real or imaginary ratio (2025, hard); circle from the ratio combined with a second curve x + y^2 = 0 (hard)
  anchor: jee-hostserver001-1lgvpa470 (medium, 2023)
- **CN28 Locus arg((z-a)/(z-b)) = constant (arc of a circle)** (level 3-4, real E/M/H 0/0/4, n=4, 2019-26: 4, last 2026, imp 2.315, picture no 0%)
  idea: arg((z - a)/(z - b)) = theta means the segment ab subtends the angle theta at z: an arc of a circle through a and b, on one side of ab only; its centre and radius follow from the angle 2 theta at the centre. | trap: Taking the full circle instead of the arc
  variants: arg((z - 1)/(z + 1)) = pi/4: centre and radius (hard); arc, then the least distance squared to an outside point (hard); half-plane |(z+1)/(z-1)| < 1 with the arc for 2pi/3: is the intersection empty, an arc, or part of it (hard); bisector |z + 2| = |z - 2| with an arc condition: single point, |z|^2 (2026, hard)
  anchor: pyq-jm-2026-04-04-s1-q03 (hard, 2026)
- **CN44 arg(z - z0) = alpha: a ray from z0 (direction of the join)** (level 2-4, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: arg(z - z0) = alpha puts z on the half-line from z0 at angle alpha (z0 itself excluded); arg(z1 - z2) = alpha says the join of z2 to z1 has slope tan alpha. Write y - y0 = tan alpha (x - x0) on the correct side and combine with the other locus. | trap: It is a half-line, not the whole line: a meeting point on the other side of z0 is rejected; arg(z1 - z2) is not arg z1 - arg z2.
  variants: Re z = |z - 1| for z1 and z2 (a parabola) with arg(z1 - z2) = pi/6: Im(z1 + z2) (JEE Main Sep 2020, hard); ray arg(z - 1) = pi/4 meeting a circle: the point, or how many points; sector pi/4 <= arg z <= 3pi/4 inside a disc: area or extreme |z - a|

### Complex equation of a line and of a circle
- **CN29a Re or Im of (az + b)/(cz + d) equal to a constant: circle or line by x + iy** (level 3-4, real E/M/H 0/1/1, n=3, 2019-26: 2, last 2020, imp 0.659, picture no 0%)
  idea: Put z = x + iy, multiply by the conjugate of the denominator, take the real (or imaginary) part and set it equal to the constant: a circle or line in x, y; read centre, radius, diameter or intercepts. | trap: The zero of the denominator is excluded (hence 'part of a circle'); divide by the coefficient of x^2 + y^2 before reading the radius; options mix radius and diameter.
  variants: Im((iz - 2)/(z - i)) + 1 = 0: radius (medium); Re((z - 1)/(2z + i)) = 1: circle with a given diameter (medium); Re(u) + Im(u) = 1 with a parameter k, chord of length 5 on the y-axis gives k (hard)
  anchor: jee-hostserver001-TBLslHD22EPp6lLBJjjgy2xukf8z8vmo (hard, 2020)
- **CN29b Lines and circles written with z and conj z: centre, radius, slope** (level 3-4, real E/M/H 0/2/2, n=4, 2019-26: 4, last 2023, imp 1.495, picture no 0%)
  idea: conj(a) z + a conj z + d = 0 is a line; z conj z + conj(a) z + a conj z + d = 0 is a circle with centre -a and radius sqrt(|a|^2 - d); |z - p|^2 +- |z - q|^2 = k opens to a circle or a line. Use z + conj z = 2x and z - conj z = 2iy when easier. | trap: Divide by the coefficient of |z|^2 first, and the radius needs |a|^2 - d >= 0; the centre is -a, not a; lines 'normal to a circle' pass through its centre.
  variants: condition for a|z|^2 + conj(alpha) z + alpha conj z + d = 0 to be a circle (medium); two normals meet at the centre, a tangent line gives the radius (hard); |z - alpha|^2 + |z - beta|^2 = 2 lambda has radius sqrt(lambda - 1): find |alpha - beta| (hard); |z - z1|^2 - |z - z2|^2 = |z1 - z2|^2 is a line: intercepts (2023); Re(z^2) + 2(Im z)^2 + 2 Re z = 0 is a circle, then a line through its centre (medium)
  anchor: jee-hostserver001-1lh2z0axk (hard, 2023)

### Ellipse and hyperbola loci from sums and differences of distances
- **CN30a Sum or difference of distances from two fixed points: ellipse, hyperbola, segment or nothing** (level 3-4, real E/M/H 0/0/1, n=2, 2019-26: 1, last 2026, imp 1.255, picture no 0%)
  idea: |z - a| + |z - b| = k is an ellipse with foci a, b and major axis k when k > |a - b| (the segment when equal, nothing when less); a constant difference less than |a - b| is a hyperbola. Then use its centre, vertices and axes. | trap: Not comparing k with |a - b|; the farthest or nearest point of the ellipse from a point on its axis is a VERTEX (centre plus or minus k/2), not a focus.
  variants: centre of a circle touching two given circles externally: difference of distances is constant, a hyperbola (hard); greatest |z1 - z2| for z1 in a disc and z2 on an ellipse with the same axis (2026, hard); |z - 1| + |z + 1| = 2 is only the segment from -1 to 1; eccentricity or axis lengths of |z - a| + |z - b| = k
  anchor: pyq-jm-2026-01-28-s2-q18 (hard, 2026)
- **CN30b Image curve: locus of w = f(z) while z moves on a circle** (level 2-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2023, imp 0.512, picture no 0%)
  idea: Put z = r cis t into w (for example w = z + 1/z), separate the x and y of w and eliminate t; or solve z in terms of w and use |z| = r. | trap: For |z| = 1, z + 1/z is only the real segment [-2, 2]; for r not 1 the semi-axes are r + 1/r and |r - 1/r|, not r and 1/r.
  variants: z + 1/z for |z| = 4: statements on the ellipse's axes, foci, eccentricity (2023, hard); w = (z - 1)/(z + 1) for |z| = 1: Re w = 0 (AIEEE 2003, easier); z = 3z1/(2z2) + 2z2/(3z1) with 3|z1| = 4|z2|: possible |z| (2019)
  anchor: jee-hostserver001-1ldpswr3h (hard, 2023)

### Regions defined by inequalities, intersection of sets and areas
- **CN31 Simple region defined by one inequality** (level 1-3, real E/M/H 0/1/0, n=2, 2019-26: 1, last 2020, imp 0.267, picture no 0%)
  idea: Read a half-plane or a parabola-region from |z-a|<|z-b| or |z|-Re z <= 1 | trap: Dropping the inequality direction
  variants: |z - 4| < |z - 2| is the half-plane Re z > 3 (easy); |z| - Re z <= 1 is the inside of a parabola y^2 <= 2x + 1 (medium); Re or Im of a simple expression positive: which half-plane or disc
  anchor: pyq-jm-2020-09-06-s1-q51 (medium, 2020)
- **CN32 Disc cut by a half-plane: nearest / farthest point from a given point** (level 3-4, real E/M/H 0/0/5, n=5, 2019-26: 5, last 2024, imp 2.115, picture no 0%)
  idea: The region is a disc cut by a line (z(1+i) + conj z (1-i) = 2(x - y)). The extreme point from P is on the line through P and the centre if that point survives the cut; otherwise it is a corner where the line meets the circle. | trap: Using centre-distance plus or minus radius when that end point lies in the removed part of the disc; wrong conversion of the z, conj z form to x and y.
  variants: max |z - a|^2 over the cut disc, answer alpha + beta sqrt2 (hard); both the max point z1 and the min point z2, then a combination of |z1|^2 and |z2|^2 (hard); closest point alpha + i beta of the region to a point outside, 25(alpha + beta) (hard)
  anchor: jee-hostserver001-lsaq2wp0 (hard, 2024)
- **CN33a Area of a region cut from a disc by lines or rays** (level 3-4, real E/M/H 0/0/3, n=3, 2019-26: 3, last 2025, imp 2.28, picture no 0%)
  idea: Convert each condition to x, y (a disc and half-planes); the region is a sector or a segment: area = r^2 theta/2 for a sector, plus or minus a triangle, with the angle from where the lines meet the circle or from their slopes. | trap: A chord not through the centre cuts a segment, not a sector; the angle between two boundary lines through the centre comes from their slopes (a 60 degree line and the y-axis give 30 degrees, not 60).
  variants: disc with a slanted half-plane and Im z >= 0: area (hard); disc of radius 5 with Im((z + 1 - sqrt3 i)/(1 - sqrt3 i)) >= 0 and Re z >= 0: sector area (hard); a line cuts the disc |z - 3| <= 1 into two parts: difference of the areas (2025, hard)
  anchor: jee-hostserver001-m6rp5p3h (hard, 2025)
- **CN33b How many points satisfy all the conditions: none, one, two or infinitely many** (level 3-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2021, imp 0.655, picture no 0%)
  idea: Draw every set; a circle (curve) meeting closed regions can leave just a touching point or a corner, so test the boundary points one by one before answering. | trap: A circle with Re z >= 5 and |Im z| >= 4 type regions can survive at exactly one point; an intersection of regions is infinite, an intersection with a curve may be finite.
  variants: S1 (disc), S2 and S3 (half-planes): is the intersection a singleton, two points, infinite or empty (2021, medium); S1 a circle with two half-plane type sets: number of elements (2021, hard)
  anchor: jee-hostserver001-tYCQViOYWriDal2fUG1kmklebtf (medium, 2021)
- **CN34 Lattice points in a region (integer coordinates)** (level 2-3, real E/M/H 0/2/0, n=2, 2019-26: 2, last 2024, imp 1.05, picture no 0%)
  idea: Count a+ib with integer a,b in an annulus or disc; list them and add squares of moduli | trap: Missing the boundary points
  variants: number of integer points with 1<|z-3+2i|<..; sum of squares of moduli of lattice points
  anchor: jee-hostserver001-luy9clkm (medium, 2024)

### Intersection and shortest distance between two loci
- **CN35 Least / greatest distance between two discs or circles (or a circle and a line)** (level 1-3, real E/M/H 2/1/0, n=3, 2019-26: 3, last 2025, imp 2.21, picture no 0%)
  idea: Least distance = distance between centres minus both radii (0 if they overlap); greatest = distance between centres plus both radii. | trap: Subtracting only one radius; not noticing that the regions overlap or that one circle lies inside the other (then least = R - d - r).
  variants: two discs, least |z1 - z2| (easy); |z1| = 9 and |z2 - 3 - 4i| = 4, least distance with one circle inside the other (medium); greatest |z1 - z2| = d + r1 + r2; a circle and a line: distance from the centre to the line minus the radius
  anchor: jee-hostserver001-m6qhjxh1 (easy, 2025)
- **CN36 Do two loci meet? Count the common points (circle with an arc, ellipse, ring, segment)** (level 3-4, real E/M/H 0/0/4, n=4, 2019-26: 4, last 2022, imp 1.638, picture no 0%)
  idea: Reduce each condition to a known curve (circle, arc, ellipse, ring, axis or segment), then compare the centre distance with the radii or test the key points (vertices, end points) to decide 0, 1 or 2 common points, or the least gap. | trap: An arg condition keeps only an arc, so a circle cutting the full circle twice may meet the arc once or never; internal touching (d = R - r) gives exactly one point.
  variants: |z| = 3 with the arc arg(z - 1) - arg(z + 1) = pi/4 (hard); circle and ellipse |z| + |z - 4| = 6: number of common points (hard); ring A and the part of a circle lying in it: empty, finite or infinite (hard); a strange modulus equation that reduces to an axis plus a segment, then least distance to a circle (hard)
  anchor: jee-hostserver001-1l54akox4 (hard, 2022)
- **CN37 Find the common point(s) of two loci and compute with them** (level 3-4, real E/M/H 0/2/2, n=4, 2019-26: 4, last 2026, imp 3.402, picture no 0%)
  idea: Solve the line with the circle (for two circles, subtract to get the common chord; if d = r1 + r2 they touch at one point on the line of centres) to get the actual points, then evaluate the asked sum or expression. | trap: Touching gives ONE point; z(...) + conj z(...) forms must be converted to x, y correctly; a ratio-type set has excluded points.
  variants: circle and line, sum of |z|^2 over the common points (medium); points of greatest and least |z| on the chord, then |sqrt2 z1 - z2|^2 (hard); a ratio equal to 1 reduces to a line with points removed, cut with a circle (hard); two equal circles touching externally: z is the midpoint of the centres, then a cubic in z (2026, medium)
  anchor: pyq-jm-2026-01-28-s1-q12 (medium, 2026)

## Geometry of complex numbers

### Triangles and quadrilaterals from complex numbers
- **CN38 Equilateral triangle from complex numbers** (level 2-4, real E/M/H 0/1/0, n=2, 2019-26: 1, last 2025, imp 1.006, picture no 0%)
  idea: Equilateral iff z1^2+z2^2+z3^2 = z1z2+z2z3+z3z1, or origin case gives a^2=3b; centroid case | trap: With the origin as a vertex, z1^2 + z2^2 = z1 z2 gives a^2 = 3b (not a^2 = b or a^2 = 4b); about the centroid the squares add to 0, not to 3 z0^2.
  variants: origin, Z1, Z2 equilateral with Z^2 + aZ + b = 0: a^2 = 3b (hard); centroid z0: sum of (z_k - z0)^2 = 0 (2025, medium); |z1| = |z2| = |z3| and z1 + z2 + z3 = 0 means equilateral
  anchor: pyq-jm-2025-04-03-s2-mat-15 (medium, 2025)
- **CN39 Triangle or square from complex numbers: sides, angle at a vertex, area** (level 2-4, real E/M/H 0/3/1, n=4, 2019-26: 4, last 2025, imp 1.918, picture no 0%)
  idea: Use modulus and argument to compute side lengths, area 1/2|z1||z2| sin angle, or the type of quadrilateral | trap: arg z - arg w = pi/2 makes the angle at the origin 90 degrees (area = |z||w|/2); multiplying by i turns by 90 degrees without changing length, so z, iz, z + iz is a right isosceles triangle of area |z|^2/2.
  variants: z, conj z, ... vertices of a polygon; area with w=1-sqrt3 i, arg z - arg w = pi/2; A(z), B(iz), C(z+iz); O,z1,z2 with arg shift pi/6
  anchor: jee-hostserver001-ACZzZlXbS3L9a3R9ns1kmm2z0b8 (medium, 2021)

### Rotation and angle between lines using complex numbers
- **CN40 Rotation and angle between lines** (level 3-4, real E/M/H 0/2/2, n=4, 2019-26: 4, last 2023, imp 1.659, picture no 0%)
  idea: Multiply by e^{i theta} to rotate; use arg((z3-z1)/(z2-z1)) for the angle between lines; circle chords and perpendiculars | trap: Anticlockwise is multiplication by cis(+theta), clockwise by cis(-theta); rotate about the given vertex (z - z0), not about the origin; a right isosceles triangle has two possible third vertices and Re z < 0 picks one.
  variants: rotate a vector by 45 degrees; chord perpendicular to another, find arg; right-angled isosceles triangle from origin; rotation by right angle then another point
  anchor: jee-hostserver001-1lgutz71b (medium, 2023)

### Points, distance, section formula and collinearity
- **CN41a Least value of a sum of squared distances |z - a|^2 + |z - b|^2 + |z - c|^2** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2022, imp 0.41, picture no 0%)
  idea: Write z = x + iy and complete the squares in x and y; the minimum is at the centroid (a + b + c)/3. | trap: Confusing it with the sum of plain distances (where the centroid is not the answer); the question then asks an expression in z0 and the minimum value, so both are needed.
  variants: minimum v0 of |z|^2 + |z - 3|^2 + |z - 6i|^2 at z0, then an expression in z0 and v0 (2022, hard); two-point form |z - a|^2 + |z - b|^2: least at the midpoint
  anchor: jee-hostserver001-1l6jb3png (hard, 2022)
- **CN41b Point on a line through z0: z = z0 + t(z1 - z0), with a length condition** (level 2-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2023, imp 0.512, picture no 0%)
  idea: Collinear with z0 and z1 means z2 - z0 = t(z1 - z0) for a real t; the length condition fixes |t|, and both signs of t (both sides of z0) must be tried. | trap: Taking only the point on the same side as z1; using |z2| in place of |z2 - z0| in the product condition.
  variants: |z1 - z0||z2 - z0| = 1 with z2 outside the circle and collinear: the smaller |z2|^2 (2023, hard); point dividing the join of z1 and z2 in a ratio m : n (section formula); three points collinear when (z3 - z1)/(z2 - z1) is real
  anchor: jee-hostserver001-1lgrehu31 (hard, 2023)

## Polynomial equations

### Polynomial division, remainder and factors using complex roots
- **CN43 Polynomial divisible by a quadratic with non-real roots** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2026, imp 1.25, picture no 0%)
  idea: If p(x) is divisible by x^2 + k (or x^2 + x + 1), its non-real roots +-i sqrt k (or w, w^2) satisfy p: substitute the root and set real and imaginary parts to zero, or write p = (x^2 + k)(x + a) and compare coefficients. | trap: Every coefficient must stay in its allowed range (c = 2a <= 20 allows only a <= 10); both the real-part and the imaginary-part condition must hold.
  variants: count cubics x^3 + ax^2 + bx + c with natural a, b, c <= 20 divisible by x^2 + 2 (2026, medium); a polynomial in high powers divisible by x^2 + x + 1: substitute w; remainder on division by x^2 + 1: put x = i to get Ax + B
  anchor: pyq-jm-2026-01-28-s1-q03 (medium, 2026)

## Ranked by importance

1. CN07 Nonlinear equation in z and conj z: find ALL solutions (5.27)
2. CN26 Locus |z - z1| = k |z - z2|: bisector line (k = 1) or circle (k not 1) (4.939)
3. CN17b Numbers of modulus 1: conj z = 1/z and z = cos t + i sin t (4.64)
4. CN19 High powers and block sums with w (roots of z^2 + z + 1 or z^2 - z + 1) (4.016)
5. CN20 De Moivre: a high power through polar form (3.712)
6. CN27 Ratio (z - a)/(z - b) real or purely imaginary: line through a, b or circle on diameter ab (3.573)
7. CN37 Find the common point(s) of two loci and compute with them (3.402)
8. CN18 Cube roots of unity: 1 + w + w^2 = 0 and w^3 = 1 to reduce an expression (3.331)
9. CN24 Symmetric functions and power sums of the roots (Vieta / recurrence) (3.28)
10. CN04 Ratio with sin t or cos t purely imaginary (or real part given): solve for the angle (3.206)
11. CN08 Square root of a complex number; quadratic with complex coefficients solved fully (2.512)
12. CN09 Modulus of a product, quotient or power without expanding (2.381)
13. CN28 Locus arg((z-a)/(z-b)) = constant (arc of a circle) (2.315)
14. CN33a Area of a region cut from a disc by lines or rays (2.28)
15. CN13 Greatest / least |z - a| over a disc, circle or ring (2.232)
16. CN35 Least / greatest distance between two discs or circles (or a circle and a line) (2.21)
17. CN32 Disc cut by a half-plane: nearest / farthest point from a given point (2.115)
18. CN39 Triangle or square from complex numbers: sides, angle at a vertex, area (1.918)
19. CN23 Real-coefficient quadratic with non-real roots: a conjugate pair (1.875)
20. CN02 Reduce to a + ib and use the two parts (1.85)
21. CN40 Rotation and angle between lines (1.659)
22. CN36 Do two loci meet? Count the common points (circle with an arc, ellipse, ring, segment) (1.638)
23. CN29b Lines and circles written with z and conj z: centre, radius, slope (1.495)
24. CN01 Powers of i and of (1+i)/(1-i): period 4 (1.445)
25. CN05 Equate real and imaginary parts to find unknown real constants (1.362)
26. CN30a Sum or difference of distances from two fixed points: ellipse, hyperbola, segment or nothing (1.255)
27. CN42 Greatest / least argument of z on a disc: tangent from the origin (1.25)
28. CN43 Polynomial divisible by a quadratic with non-real roots (1.25)
29. CN11 Polar form and principal argument (1.152)
30. CN34 Lattice points in a region (integer coordinates) (1.05)
31. CN38 Equilateral triangle from complex numbers (1.006)
32. CN06 Linear equation mixing z and a modulus: |z + a| = z + c (0.722)
33. CN29a Re or Im of (az + b)/(cz + d) equal to a constant: circle or line by x + iy (0.659)
34. CN12 Equality case of the triangle inequality (0.657)
35. CN33b How many points satisfy all the conditions: none, one, two or infinitely many (0.655)
36. CN17a Square the modulus: |w|^2 = w conj w to factorise a condition (0.64)
37. CN30b Image curve: locus of w = f(z) while z moves on a circle (0.512)
38. CN41b Point on a line through z0: z = z0 + t(z1 - z0), with a length condition (0.512)
39. CN14 Extreme |z| given |z - k/z| = c (0.432)
40. CN03 Conjugate and its properties (0.428)
41. CN16 Least value of |z - a| + |z - b| (0.41)
42. CN41a Least value of a sum of squared distances |z - a|^2 + |z - b|^2 + |z - c|^2 (0.41)
43. CN10 Modulus and argument conditions on two numbers: write z in terms of w (0.346)
44. CN25a Inequality in |z| alone: put |z| = t >= 0 (0.328)
45. CN31 Simple region defined by one inequality (0.267)
46. CN15 Range of |z| on the diamond |Re z| + |Im z| = k (0.262)
47. CN21 Unit-modulus shortcut (1 + w)/(1 + conj w) = w, then De Moivre (0.262)
48. CN22 nth roots of unity: sum zero, product and factor form (0.012)
49. CN44 arg(z - z0) = alpha: a ray from z0 (direction of the join) (0)
