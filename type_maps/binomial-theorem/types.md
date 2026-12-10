# Binomial Theorem (Mathematics): type map, 30 types

Real JEE Main 2019-26: 162 questions, easy/medium/hard 12/39/49 %, pictures 0%. Anchors (28 types): 11/39/50 %. In scope 29 types, 10 asked twice -> 39 questions if every type is asked; pictures: yes 0 types, depends 0.

Reviewer verdict: major fixes. Merged same-idea types: constant term and equal coefficients into BT02; BT06 into BT08 (consecutive-term ratio); count/sum/trinomial rational terms into BT10; G.P.-sum remainder into BT18; weighted Vandermonde into BT29; p,q-from-coefficients into BT31. Split BT18 (mod m^2, last two digits = BT36) and BT28 (denominator r+1 = BT37, asked twice in 2026). Added BT38 number of terms (JEE Main 2014, 2016). Q165 placed in BT34 (hockey stick + absorption combo), Q172 to BT29, Q170 to BT21. BT17 out of syllabus. Unsure: the 2024 syllabus wording dropped 'properties of binomial coefficients' and never names the multinomial theorem, yet both were asked 2024-26, so kept. BT05/BT07 are cross-chapter (AM-GM, logs) but kept as recurring JEE patterns. Q139 is also BT37.

Level = band 1-4 by the level rule; real E/M/H = Bhokal difficulty of the type's real questions (easy 1-2, medium 3, hard 4-5). Picture: yes = draw it; depends = only when the set-up must be seen; no = words. x2 = ask twice in a chapter test.

## General term and particular terms

### General term T(r+1) and a term at a given position
- **BT01 General term T(r+1) and a term from the end** (level 2-3, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2024, imp 1.152, picture no 0%)
  idea: Write T(r+1)=nCr a^(n-r) b^r; the k-th term from the end of an n+1 term expansion is the (n-k+2)-th from the start. | trap: Counting from the end with an off-by-one; ignoring signs/powers in the terms.
  variants: term at a given position from the start; k-th term from the end compared with the same term from the start; coefficients of 7th and 13th terms
  anchor: jee-hostserver001-lsamwj6p (medium, 2024)

### Coefficient of a given power of x in one expansion
- **BT02 Coefficient of x^k or the constant term from T(r+1) (incl. reverse and two expansions)** x2 (level 1-4, real E/M/H 2/17/6, n=26, 2019-26: 25, last 2026, imp 11.891, picture no 0%)
  idea: Set the net power of x in T(r+1) equal to the asked power (0 for the constant term), solve for an integer r in 0..n and read the term; with an unknown in the base or exponent, or two expansions to compare, write each coefficient this way and solve the equation. | trap: Exponent slips with fractional/negative powers; dropping the sign (-1)^r or the numeric factors a^(n-r) b^r; r not an integer means the term does not exist; nCr = nC(n-r) gives a second n.
  variants: coefficient of x^k or the constant term with integer powers (level 1); fractional or negative powers, numeric factors in the base, [alpha] of the constant term (level 2); unknown constant or exponent in the base found from a given coefficient or constant term (level 3); coefficient of x^k in one expansion equals that of x^-k in another: relation such as ab = 1 (level 3); smallest n for which a coefficient equals nC23 (symmetry trap), sum of coefficients of all positive powers with unknown exponent, or the prime-power form 5^k*l of a coefficient (level 4)
  anchor: pyq-jm-2026-04-04-s2-q09 (medium, 2026)

### Term independent of x (constant term)
- **BT04 Simplify a fractional base to a two-term binomial, then take the term** (level 3-4, real E/M/H 0/0/3, n=5, 2019-26: 3, last 2025, imp 1.845, picture no 0%)
  idea: Before expanding, simplify the base: (x+1)/(x^(2/3)-x^(1/3)+1) = x^(1/3)+1 (sum of cubes) and (x-1)/(x-sqrt x) = 1 + x^(-1/2), so the base is x^(1/3) - x^(-1/2); then use T(r+1). | trap: Expanding the unsimplified base; sign slip when the two 1s cancel (the base is x^(1/3) - x^(-1/2), not x^(1/3) + x^(-1/2)).
  variants: term independent of x of the simplified base (answer 210) - level 3; coefficient of a negative power such as x^-5 of the same base, with the condition x != 0, 1 - level 4
  anchor: jee2025-jee_main_2025_02apr_s1_q06 (hard, 2025)
- **BT05 Max / min of a constant term that depends on a parameter** (level 4, real E/M/H 0/0/4, n=4, 2019-26: 4, last 2022, imp 1.409, picture no 0%)
  idea: The constant term comes out as a function of a free parameter (x in (0,1), or alpha, beta tied by a constraint); write it as one expression and optimise it with AM-GM or calculus under the constraint. | trap: Treating the constant term as a fixed number; using AM-GM without splitting the constraint's terms so that equality can hold (alpha^3/2 + alpha^3/2 + beta^2/3 ...).
  variants: constant term = c*x*sqrt(1-x) type, maximise over x in (0,1) by calculus - level 4; alpha^3 + beta^2 = 4 (or 1/a^2 + 1/b^3 = 4) constraint, max or min of the constant term by weighted AM-GM - level 4
  anchor: jee-hostserver001-1l5vzfdaf (hard, 2022)

### Finding n, x or the base from given terms or coefficients
- **BT08 Find n (or x, a/b) from conditions on consecutive terms or coefficients** x2 (level 2-4, real E/M/H 0/6/5, n=13, 2019-26: 11, last 2026, imp 6.269, picture no 0%)
  idea: T(r+1)/T(r) = ((n-r+1)/r)*(b/a) turns each given ratio, A.P., equality or zero-sum of neighbouring terms into a linear equation in n and r (or x); solve, then answer the asked term. | trap: k-th term has r = k-1; for (1+2x)^n or (x + a/x^2)^n the coefficient carries the numeric factor; the A.P. condition gives a quadratic, keep only integer n, r.
  variants: sum of the first three coefficients gives n, then a coefficient (level 2); two coefficients equal, or two terms summing to zero, give n or a/b (level 3); three consecutive coefficients in a given ratio such as 2:5:12, possibly with 2^r in the base (level 3); three consecutive coefficients in A.P. (max n), or 2nd, 3rd, 4th terms given as numbers -> n, x, y; then the largest coefficient or constant term (level 4)
  anchor: jee2025-jee_main_2025_2401_s2_q12 (medium, 2025)
- **BT07 Term whose x has a logarithm in the exponent** (level 4, real E/M/H 0/0/3, n=3, 2019-26: 3, last 2021, imp 0.865, picture no 0%)
  idea: The given term equals a value; take log of both sides after writing T(r+1) with x^(log x) so the equation becomes a quadratic in log x. | trap: Not taking log of both sides (the equation becomes a quadratic in log x); keeping a root that breaks x in N or x > 0.
  variants: fourth term of (2/x + x^(log8 x))^6; ninth term with 3^(log3 sqrt(...)) type terms; x in natural numbers
  anchor: jee-hostserver001-1krxgk2ja (hard, 2021)

### Rational, integral and irrational terms in an expansion
- **BT10 Rational / integral terms: count them or add them** x2 (level 2-4, real E/M/H 2/8/2, n=12, 2019-26: 12, last 2025, imp 7.247, picture no 0%)
  idea: T(r+1) is rational (integral) only when every radical exponent is an integer: solve the divisibility conditions on r in 0..n (LCM step), then count those r or evaluate and add those terms. | trap: Forgetting r = 0 or r = n; total terms is n+1; irrational = (n+1) - rational; in a trinomial base, applying one binomial T(r+1) and missing cases.
  variants: number of integral / rational terms for a big n (level 2); number of irrational terms, or least n giving exactly 33 integral terms (level 3); sum of all rational terms of (2^(1/3) + 3^(1/4))^12 or (2 + sqrt3)^8 (level 3); sum of rational terms of (1 + 2^(1/3) + 3^(1/2))^6 via the multinomial term (level 4)
  anchor: jee-hostserver001-m9dmtesk (easy, 2025)

## Middle term and greatest term

### Middle term(s) of an expansion
- **BT13 Middle term(s) of an expansion** (level 2-4, real E/M/H 1/2/2, n=6, 2019-26: 5, last 2026, imp 2.716, picture no 0%)
  idea: Middle term is T(n/2+1) for even n, two middle terms for odd n; then evaluate or compare coefficients. | trap: Using the wrong index; forgetting two middle terms for odd n.
  variants: middle-term coefficients of (1+ax)^m and (1-ax)^k equal, find a (level 2); middle term equals a given value, solve x (level 3); ratio of the middle coefficient of (1+x)^20 to the sum of the two middle coefficients of (1+x)^19 (level 2); middle-term coefficients of three expansions in A.P., or a middle term combined with the odd-power coefficient sum (level 4)
  anchor: pyq-jm-2026-04-06-s1-q08 (medium, 2026)

### Greatest term and greatest coefficient
- **BT14 Greatest coefficient (and the middle coefficient)** (level 2-4, real E/M/H 1/0/1, n=2, 2019-26: 2, last 2025, imp 1.328, picture no 0%)
  idea: Greatest binomial coefficient is nC(n/2) (n even) or nC((n-1)/2) (n odd); get n from the sum of coefficients, A.P. condition etc. | trap: Confusing greatest coefficient with greatest term; when the base has numbers (1+2x)^n the largest coefficient is not nC(n/2); rejecting the excluded root (n != 10) of the A.P. condition.
  variants: sum of coefficients 2^n given -> n -> nC(n/2) (level 2); n found first from three coefficients in A.P. (one root excluded), then the largest coefficient (level 4)
  anchor: pyq-jm-2021-09-01-s2-q86 (easy, 2021)
- **BT15 Greatest term of an expansion for a given x** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2022, imp 0.41, picture no 0%)
  idea: Compare T(r+1)/T(r) with 1 at the given x; find the r where the sequence stops increasing; use it for the least n. | trap: Mixing this with greatest coefficient; boundary case ratio exactly 1.
  variants: numerically greatest term of (a+bx)^n at a given x: |T(r+1)/T(r)| >= 1 (level 3); reverse: the k-th term is greatest at a given x, find the least n, then a ratio of coefficients (level 4)
  anchor: pyq-jm-2022-07-27-s2-mat-23 (hard, 2022)

## Applications of the binomial theorem

### Approximations and binomial series for a fractional or negative index
- **BT16 Bound or compare large powers by expanding (1+small)^n** (level 2-3, real E/M/H 0/1/0, n=2, 2019-26: 1, last 2021, imp 0.332, picture no 0%)
  idea: Expand (1+1/n)^n (positive integer index): every term is positive and the sum stays below 1+1+1/2+1/4+... = 3, so it lies in (2,3); comparisons like 101^50 vs 99^50+100^50 follow by expanding (100 +/- 1)^50. | trap: Rounding to e = 2.718 and answering 2 or 4; treating a huge n as making the value huge.
  variants: integer just greater than (1+0.0001)^10000 or (1+10^-100)^(10^100) (level 2); which is larger, 99^50 + 100^50 or 101^50 (older AIEEE; level 3)
  anchor: jee-hostserver001-1krzmg688 (medium, 2021)
- **BT17 Fractional / negative index series: terms, sign and approximation** (level 2-4, real E/M/H 0/0/1, n=3, 2019-26: 1, last 2021, imp 0.345, picture no 0%) OUT OF SYLLABUS: Binomial series for a fractional or negative index and approximations dropping (b/a)^3 are outside the NTA syllabus (positive integral index only); asked 2003, 2006 and once in 2021.
  idea: For (1+x)^m with m fractional or negative the series is infinite; use the generalised coefficient m(m-1).../r! to find sign changes, or truncate at the second order when b/a is tiny. | trap: Treating it as a terminating expansion; wrong sign change position.
  variants: first negative term of (1+x)^(27/5); approximation by neglecting cubes of b/a; coefficient a_n in 1/((1-ax)(1-bx))

### Remainder and last digits of a large power
- **BT18 Remainder or fractional part of a large power: base = multiple of m +/- 1** x2 (level 1-4, real E/M/H 10/10/1, n=23, 2019-26: 21, last 2025, imp 10.237, picture no 0%)
  idea: Write the base (or a small power of it) as km +/- 1 and expand: every term except the last is divisible by m, so the remainder is (+/-1)^n (times leftover factors); fractional part {a^n/m} = remainder/m. | trap: Leaving -1 as the remainder (add m); a poor choice of the power that is +/-1 mod m; for a sum of powers, reducing each power to a different modulus.
  variants: a^n mod a small number, or a tower power like 64^(32^32) mod 9 (level 1); fractional part {2^403/15}, composite modulus such as 35 or 21 (level 2); sum or difference of two powers mod m, or one number to two moduli (level 3); number of two-digit n with 3^n + 7^n a multiple of 10 (level 3); remainder of a G.P. sum of powers after closing the sum (level 4)
  anchor: jee-hostserver001-m9e5j6gp (easy, 2025)
- **BT36 Last two digits / remainder mod m^2: keep the last two terms** (level 3-4, real E/M/H 0/1/2, n=3, 2019-26: 3, last 2025, imp 1.922, picture no 0%)
  idea: For a modulus like 100, 49 or 8, write the base as km +/- 1 (or km +/- a): terms with (km)^2 vanish, so the remainder comes from the last two terms, n*km*(+/-1)^(n-1) + (+/-1)^n. | trap: Keeping only the last term (right mod m, wrong mod m^2); not reducing the n*km term modulo m^2.
  variants: last two digits (or their product) of a power like 1919^1919 (level 3); remainder of a G.P. sum needing 3^2022 mod 100 (level 3); 19^200 + 23^200 mod 49 as (21 -/+ 2)^200, then 2^21 = (7+1)^7 mod 49 (level 4)
  anchor: pyq-jm-2025-04-08-s2-mat-21 (hard, 2025)

### Divisibility of expressions by powers of a number
- **BT20 Divisibility of an expression by a number or its factors** (level 3-4, real E/M/H 0/1/2, n=3, 2019-26: 3, last 2023, imp 1.286, picture no 0%)
  idea: Add and subtract terms so the expression is a sum of a^n-b^n pieces, each divisible by a-b; or expand (1+144)^k kind of binomial forms to show divisibility. | trap: Judging divisibility from small n only; not factoring a^n - b^n.
  variants: a^n - b^n divisible by a - b: 25^190 - 19^190 - 8^190 + 2^190 by grouping (level 3); statements: 13*13^n - 12n - 13 divisible by 144, 2023^2022 - 1999^2022 by 8 (level 3); greatest k with 49^k + 1 a factor of a G.P. sum (level 4)
  anchor: jee-hostserver001-1lgyl43d6 (hard, 2023)

### Integer and fractional parts of (sqrt(a)+b)^n
- **BT21 Integer and fractional part of (sqrt a + b)^n** (level 3-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2026, imp 1.762, picture no 0%)
  idea: With f = (sqrt a + b)^n and its conjugate g = (b - sqrt a)^n or (sqrt a - b)^n in (0,1), f + g or f - g is an integer; this fixes the integer part [f] and its parity. | trap: Forgetting that 0<g<1; sign of conjugate.
  variants: integral part of (7+4 sqrt3)^25 is odd (statement form, 2026; level 3); compare [x] for (8 sqrt3 + 13)^13 and (7 sqrt2 + 9)^9 (level 4); (5+2 sqrt6)^n = I + f, value of (I+f)(1-f) (syllabus; level 3)
  anchor: pyq-jm-2026-01-28-s2-q03 (hard, 2026)

## Binomial theorem and expansion

### Sum and difference of conjugate expansions (a+b)^n and (a-b)^n
- **BT22 Sum and difference of conjugate expansions (a+b)^n +/- (a-b)^n** (level 2-3, real E/M/H 0/2/0, n=3, 2019-26: 2, last 2025, imp 1.306, picture no 0%)
  idea: The sum doubles the even-r terms, the difference doubles the odd-r terms; read off the asked coefficient from the surviving terms. | trap: Using all terms instead of alternate ones; fractional n.
  variants: (sqrt3+1)^(2n) - (sqrt3-1)^(2n) is an even/irrational number (level 2); coefficients of x^4 and x^2 in (x+sqrt(x^2-1))^6 + (x-sqrt(x^2-1))^6 (level 2); sum of coefficients of odd-degree terms in (x+sqrt(x^3-1))^5 + (x-sqrt(x^3-1))^5 (JEE Main 2018; level 3); those coefficients then used in a pair of linear equations (level 3)
  anchor: jee-hostserver001-m6rp5uud (medium, 2025)
- **BT23 Sums of alternate or every-k-th coefficients with powers via complex numbers** (level 3-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2025, imp 2.0, picture no 0%)
  idea: A sum like sum (-3)^(r-1) nC(2r-1), nC0 - nC2 + nC4 - ..., or nC0 + nC3 + nC6 + ... is the real/imaginary part of (1 + i sqrt3)^n, (1+i)^n or an average over cube roots of unity; evaluate with the polar form. | trap: Summing term by term; wrong power of i or omega; forgetting to divide by sqrt3 (or 3) at the end.
  variants: alpha = 1 + sum (-3)^(r-1) 12C(2r-1), then used in another chapter (distance of a point from a line) - level 4; nC0 - nC2 + nC4 - ... = 2^(n/2) cos(n pi/4) via (1+i)^n (syllabus; level 3); nC0 + nC3 + nC6 + ... via 1, omega, omega^2 (syllabus; level 4)
  anchor: jee-hostserver001-m6w9o12b (hard, 2025)

## Properties and sums of binomial coefficients

### Identities among binomial coefficients: Pascal's rule and symmetry
- **BT24 Symmetry and ratio identities of neighbouring coefficients** (level 1-4, real E/M/H 0/1/1, n=3, 2019-26: 2, last 2026, imp 1.895, picture no 0%)
  idea: Use nCr = nC(n-r), nCr/nC(r-1) = (n-r+1)/r and nCr + nC(r-1) = (n+1)Cr to turn a relation, ratio or product of coefficients into a simple expression in n and r. | trap: From nCr = nCs taking only r = s (the other case is r + s = n); ratio written upside down.
  variants: coefficients of x^p and x^q in (1+x)^(p+q) are equal (level 1); (n-1)Cr = (k^2-8) nC(r+1) gives 0 < (r+1)/n <= 1, so a range of k (level 3); sum of (nC(i-1)/(nCi + nC(i-1)))^3 = sum (i/(n+1))^3 (JEE Main 2019; level 3); product of (1/15Cr + 1/15C(r+1)) by Pascal + ratio identity (2026; level 4)
  anchor: jee-hostserver001-lsbl0a9f (medium, 2024)
- **BT25 Hockey-stick (Pascal's rule) sums of binomial coefficients** (level 3-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2022, imp 0.672, picture no 0%)
  idea: Repeated Pascal's rule nCr + nC(r-1) = n+1Cr collapses a sum with a shifting upper index. | trap: Applying symmetric sum formulas instead; missing end terms.
  variants: Σ 50-r C6, r=0..20; 40C0+41C1+...+60C20 equals m/n times 60C20
  anchor: pyq-jm-2022-06-26-s2-mat-26 (medium, 2022)

### Sum of coefficients: putting x = 1, x = -1 or another value
- **BT26 Sum of coefficients and even/odd coefficient sums (x=1, x=-1)** x2 (level 2-4, real E/M/H 1/3/4, n=8, 2019-26: 8, last 2026, imp 5.549, picture no 0%)
  idea: Put x=1 (and x=-1) in the polynomial to get total, even-power or odd-power coefficient sums; mean = sum/count. | trap: Putting x = 1 when only positive/even powers are asked (subtract the constant term or use x = -1 too); in factorial-form sums not multiplying by n! first.
  variants: sum of all coefficients A, B of two expansions compared (level 1); mean of a set of coefficients, or sum of coefficients of positive even powers (level 2-3); a1 + a3 + ... - 11 a2 in (1+x+x^2)^10 using x = 1 and x = -1 (level 4); 1/25! + 1/(3! 23!) + ... : multiply by 26! to get the odd-index sum 2^25 (2026; level 3); sum of coefficients of integral powers of x in (1 - 2 sqrt x)^50 (JEE Main 2015; level 3); half sum by symmetry: (21C1 - 10C1) + ... + (21C10 - 10C10) = 2^20 - 2^10 (JEE Main 2017; level 3)
  anchor: jee-hostserver001-1lguwxkf8 (medium, 2023)
- **BT27 Binomial sums with weights x^r or geometric powers (evaluate (1+x)^n at a value)** (level 3-4, real E/M/H 0/0/3, n=3, 2019-26: 3, last 2025, imp 2.328, picture no 0%)
  idea: A weighted sum like Σ nCr/10^r or Σ(-1)^k nCk (1/2)^k is (1+x)^n at the weight x; split a combined weight into pieces. | trap: Wrong x value; mixing r and r+1 indices.
  variants: Σ (r+3)/2^r 9Cr; Σ((10^(r+1)-1)/10^r) 11C(r+1); Σ(-1)^k nCk [(1/2)^k+(3/4)^k+...]
  anchor: jee-hostserver001-m9fnuqxj (hard, 2025)

### Sums of binomial coefficients with a factor r, r^2 or 1/(r+1)
- **BT28 Binomial sums with a factor r, r^2, r(r-1) or (ar+b)** x2 (level 2-4, real E/M/H 0/2/5, n=7, 2019-26: 7, last 2025, imp 3.951, picture no 0%)
  idea: Use r*nCr = n*(n-1)C(r-1) and r(r-1)*nCr = n(n-1)*(n-2)C(r-2) (split r^2 = r(r-1) + r), or differentiate (1+x)^n, to turn the weighted sum into plain sums of coefficients. | trap: Using the r identity for r^2 without splitting; index shift of the lower limit; alternating signs left over.
  variants: sum r^2 nCr = n(n+1)2^(n-2), then factorise 2^m 3^n 5^k (level 2); weights (2r+1) or (n-r) via symmetry, then solve for n (level 3); alternating sum with r(r-1) and a shifted lower index (level 4); an r-weighted alternating sum plus a partial odd-index sum (level 4)
  anchor: jee-hostserver001-m9dwffr7 (hard, 2025)
- **BT37 Binomial sums with a denominator r+1: absorb into (n+1)C(r+1) or integrate** (level 3-4, real E/M/H 0/0/3, n=3, 2019-26: 3, last 2026, imp 3.5, picture no 0%)
  idea: nCr/(r+1) = (n+1)C(r+1)/(n+1) (or integrate (1+x)^n), so sum nCr x^r/(r+1) becomes a plain sum of (n+1)C coefficients; then use the full, alternate or half sum. | trap: Forgetting the missing (n+1)C0 term; wrong integration limits when weights like (-2)^r appear; for a half range, not using symmetry of (n+1)C.
  variants: sum nCr/(r+1) = (2^(n+1) - 1)/(n+1) (level 2-3); odd-index terms only, sum 11C(2r+1)/(2r+2) (level 4); weights (-2)^r/(r+1) give P_n, then a further sum over n (level 4); half range 100C50/51 + ... + 100C100/101 by symmetry (level 4)
  anchor: pyq-jm-2026-01-22-s2-q11 (hard, 2026)

### Sums of squares and products of binomial coefficients
- **BT29 Sums of products of two binomial coefficients (Vandermonde)** x2 (level 1-4, real E/M/H 2/1/3, n=6, 2019-26: 6, last 2026, imp 3.873, picture no 0%)
  idea: A sum of mCr * nC(k-r) with a fixed index total is the coefficient of x^k in (1+x)^m (1+x)^n = (m+n)Ck (so sum (nCr)^2 = 2nCn); first absorb a weight like 1/(k+1) or r into the coefficients so a plain product sum remains. | trap: The index total must be constant (rewrite nCk as nC(n-k)); boundary terms under the zero convention; applying Vandermonde before removing the weight.
  variants: sum (20Ck)^2 or sum 6Cr 6C(6-r) (level 1); coefficients 1, 3, 3, 1 = 3Ck so 30C(30-r) + 3*30C(31-r) + 3*30C(32-r) + 30C(33-r) = 33Cr (level 2); sums A_k of products with the zero convention (level 3); weighted: sum (nCk)^2/(k+1), sum r^2 (nCr)^2 / nC(r-1) (level 4); alternating sum (-1)^r (nCr)^2 or the double sum over i<j of nCi nCj (syllabus; level 3)
  anchor: pyq-jm-2026-04-02-s2-q06 (medium, 2026)

## Products and multinomial expansions

### Coefficient of x^k in a product or sum of expansions
- **BT31 Coefficient in a product of expansions (forward, or unknowns from given coefficients)** x2 (level 2-4, real E/M/H 0/3/8, n=12, 2019-26: 11, last 2026, imp 7.296, picture no 0%)
  idea: The coefficient of x^k in a product is the sum over pairs (r, s) with matching total power of the products of the two coefficients; when exponents p, q or a, b, c are unknown, write the first few coefficients this way and solve. | trap: Missing a pair (r, s); the sign of the (1-x)^q terms; the cross term -pq in the x^2 coefficient; not first rewriting a perfect-cube base (1 + 3/x + 3/x^2 + 1/x^3) = (1 + 1/x)^3.
  variants: polynomial times a binomial: coefficient or constant term, (1+x)(1-x)^n (level 2); product of three expansions, or a perfect-cube base rewritten first (level 3); coefficients of x and x^2 in (1+x)^p (1-x)^q given -> p, q, then another coefficient (level 3-4); unknown quadratic factor (ax^2+bx+c)(1-2x)^26 from given coefficients (2026; JEE Main 2014 similar) (level 4); coefficients of x, x^2, x^3 in (1+x^2)^2 (1+x)^n in A.P. -> n (level 4)
  anchor: pyq-jm-2026-01-21-s1-q01 (hard, 2026)
- **BT32 Combine factors using (1-x)(1+x+x^2)=1-x^3** (level 4, real E/M/H 0/0/3, n=3, 2019-26: 3, last 2024, imp 1.177, picture no 0%)
  idea: Pair (1-x) with (1+x+x^2) to get 1-x^3 and expand the new binomial; the asked coefficient then comes from one or two terms. | trap: Expanding (1+x+x^2)^n directly; sign errors.
  variants: coefficient of x^18 in (1+x)(1-x)^10(1+x+x^2)^9; coefficient of x^256 in (1-x)^101(x^2+x+1)^100; coefficient of x^2012 in (1-x)^2008 (1+x+x^2)^2007
  anchor: jee-hostserver001-jaoe38c1lscoeie7 (hard, 2024)
- **BT34 Coefficient in a sum of a series of binomial powers** x2 (level 3-4, real E/M/H 0/0/6, n=6, 2019-26: 6, last 2026, imp 5.44, picture no 0%)
  idea: Close the series first: a G.P. of binomials with ratio x/(x+a) or (x+b)/(x+a) sums to ((x+a)^n - (x+b)^n)/(a-b) type forms, and sum (1+x)^k gives coefficients sum kCr = hockey stick; with a weight k use k*kCr = (r+1)(k+1)C(r+1) - kCr; then read the coefficient from one or two binomials. | trap: Wrong number of terms in the series; dividing by x (or (a-b)) shifts the power by one; dropping the first or last term of a truncated series.
  variants: sum x^k (5+x)^(500-k): coefficient of x^101 (level 3); (x+3)^(n-1) + (x+3)^(n-2)(x+2) + ... : sum of all coefficients beta^n - gamma^n (level 3); truncated series x^2(1+x)^98 + ... + x^54(1+x)^46, or the sum of two coefficients (level 4); sum (1+x)^k + (1+kx)^100 with an unknown k: hockey stick then solve (level 4); weighted sum (1+x) + 2(1+x)^2 + ... + 100(1+x)^100 (2026; level 4)
  anchor: pyq-jm-2026-01-28-s2-q06 (hard, 2026)

### Multinomial theorem and trinomial expansions
- **BT35 Multinomial (trinomial) coefficient** x2 (level 2-4, real E/M/H 0/3/4, n=7, 2019-26: 7, last 2023, imp 2.798, picture no 0%)
  idea: Coefficient of x^k in (a+bx+cx^2)^n is Σ n!/(p!q!r!) a^p b^q c^r over (p,q,r) with p+q+r=n and exponent condition. | trap: Missing a (p,q,r) triple; wrong multinomial factor.
  variants: coefficient of x^4 in (1+x+x^2)^10; ratio a7/a13 for (2x^2+3x+4)^10; constant term in (2x+1/x^7+3x^2)^5; coefficient of x^7 in (1-x+2x^3)^10; find a+b+c from p1 and p2
  anchor: jee-hostserver001-1lgxwe9tk (medium, 2023)

## Binomial theorem and expansion

### Number of terms in an expansion
- **BT38 Number of distinct terms in an expansion** (level 2-3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: Count terms after like powers combine: (a+b)^n + (a-b)^n keeps only alternate terms, a product that collapses (e.g. (1+x)(1+x^3)^100) is counted after simplifying, and a trinomial (a+b+c)^n has (n+2)C2 terms. | trap: Answering n+1 without combining like terms; counting cancelled odd terms; in (1 - 2/x + 4/x^2)^n the terms are distinct, so (n+2)C2 = 28 gives n = 6.
  variants: (1+x)^101 (1+x^2-x)^100 = (1+x)(1+x^3)^100 has 202 terms (level 3); number of terms 28 in (1 - 2/x + 4/x^2)^n -> n, then the sum of coefficients 729 (level 3); terms of (a + b)^n + (a - b)^n, or distinct powers of (x + 1/x + x^2 + 1/x^2)^n (level 2-3)

## Ranked by importance

1. BT02 Coefficient of x^k or the constant term from T(r+1) (incl. reverse and two expansions) (11.891)
2. BT18 Remainder or fractional part of a large power: base = multiple of m +/- 1 (10.237)
3. BT31 Coefficient in a product of expansions (forward, or unknowns from given coefficients) (7.296)
4. BT10 Rational / integral terms: count them or add them (7.247)
5. BT08 Find n (or x, a/b) from conditions on consecutive terms or coefficients (6.269)
6. BT26 Sum of coefficients and even/odd coefficient sums (x=1, x=-1) (5.549)
7. BT34 Coefficient in a sum of a series of binomial powers (5.44)
8. BT28 Binomial sums with a factor r, r^2, r(r-1) or (ar+b) (3.951)
9. BT29 Sums of products of two binomial coefficients (Vandermonde) (3.873)
10. BT37 Binomial sums with a denominator r+1: absorb into (n+1)C(r+1) or integrate (3.5)
11. BT35 Multinomial (trinomial) coefficient (2.798)
12. BT13 Middle term(s) of an expansion (2.716)
13. BT27 Binomial sums with weights x^r or geometric powers (evaluate (1+x)^n at a value) (2.328)
14. BT23 Sums of alternate or every-k-th coefficients with powers via complex numbers (2.0)
15. BT36 Last two digits / remainder mod m^2: keep the last two terms (1.922)
16. BT24 Symmetry and ratio identities of neighbouring coefficients (1.895)
17. BT04 Simplify a fractional base to a two-term binomial, then take the term (1.845)
18. BT21 Integer and fractional part of (sqrt a + b)^n (1.762)
19. BT05 Max / min of a constant term that depends on a parameter (1.409)
20. BT14 Greatest coefficient (and the middle coefficient) (1.328)
21. BT22 Sum and difference of conjugate expansions (a+b)^n +/- (a-b)^n (1.306)
22. BT20 Divisibility of an expression by a number or its factors (1.286)
23. BT32 Combine factors using (1-x)(1+x+x^2)=1-x^3 (1.177)
24. BT01 General term T(r+1) and a term from the end (1.152)
25. BT07 Term whose x has a logarithm in the exponent (0.865)
26. BT25 Hockey-stick (Pascal's rule) sums of binomial coefficients (0.672)
27. BT15 Greatest term of an expansion for a given x (0.41)
28. BT16 Bound or compare large powers by expanding (1+small)^n (0.332)
29. BT38 Number of distinct terms in an expansion (0)
