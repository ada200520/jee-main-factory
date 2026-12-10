# Sets and Relations (Mathematics): type map, 37 types

Real JEE Main 2019-26: 109 questions, easy/medium/hard 9/62/28 %, pictures 1%. Anchors (36 types): 11/61/28 %. In scope 37 types, 11 asked twice -> 48 questions if every type is asked; pictures: yes 1 types, depends 0.

Reviewer verdict: major fixes. All 12 held-out 2026 questions fit (Q108 fits SR28 once renamed to free-pair counting). Splits: SR05 (no-two-consecutive), SR10 (sums of 4,6,9 representability), SR12 (double counting Q017). Added SR34 Cartesian product (syllabus, no Bhokal question). Train moves: Q042 to SR10a (coprime sum = residue classes), Q015 to SR16 (2^(mn)), Q088 to SR17 (SR19 now = chain only), Q086/Q034/Q085 to SR27 (f(a)=f(b) equivalence and classes; Q086/Q106 are duplicates). Levels fixed (SR20 1-2, SR24/SR27 1-3, several to 2-4 with named hard forms). Bhokal duplicates (Q089/Q107, Q092/Q100, Q058/Q103, Q087/Q105) inflate counts. Unsure: SR02 joins two single-question number-theory ideas; teacher could split. Antisymmetric/partial order not in types (out of syllabus).

Level = band 1-4 by the level rule; real E/M/H = Bhokal difficulty of the type's real questions (easy 1-2, medium 3, hard 4-5). Picture: yes = draw it; depends = only when the set-up must be seen; no = words. x2 = ask twice in a chapter test.

## Sets and their representation

### Roster form, set-builder form and elements of a described set
- **SR01 Solve the defining equation or inequality to find the elements of a set** (level 2-4, real E/M/H 0/2/1, n=4, 2019-26: 3, last 2023, imp 1.275, picture no 0%)
  idea: Solve the trig, modulus or exponential condition over the stated domain (Z, N, R, 1..100) to list or count the members, or to compare two such sets. | trap: Removing a modulus without splitting the cases (x<-4, -4<=x<0, x>=0), or keeping a root that lies outside its own case or the stated domain.
  variants: two trig-equation sets P and Q: decide P = Q or P subset Q; integers n with |n^2-10n+19| < 6 (two quadratic inequalities); n in 1..100 with 11^n > 10^n + 9^n (divide by 11^n, decreasing function); hard: number of real x with (|x|-3)|x+4| = 6 (three cases, reject roots outside each case)
  anchor: jee-hostserver001-1lgxwachw (medium, 2023)
- **SR02 Count the elements of a set given by a remainder or gcd condition** (level 3-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2025, imp 1.512, picture no 0%)
  idea: Work modulo a number: remainders of powers repeat in a cycle (3^n mod 7 has period 6), and coprime pairs m<n are counted denominator by denominator (Euler phi). | trap: Using the modulus 7 instead of the cycle length 6 for the exponent; counting 2/4 and 1/2 as different fractions.
  variants: fractions m/n in lowest terms with m < n <= 10 (sum of phi(n)); hard: n in 10..100 with 3^n - 3 a multiple of 7 (cycle of remainders)
  anchor: jee-hostserver001-lgnzb2hr (hard, 2023)

## Subsets and power set

### Subsets, proper subsets and the number of subsets 2^n
- **SR03 Number of subsets with a simple condition (2^n and complement)** (level 1-3, real E/M/H 0/2/0, n=3, 2019-26: 2, last 2022, imp 0.705, picture no 0%)
  idea: Count all 2^n subsets, then remove the family that breaks the condition (all-odd subsets, subsets missing B, subsets with fewer than k elements). | trap: Forgetting to remove the empty set, or subtracting the wrong excluded family.
  variants: subsets of A x B with at least 3 elements (n(A x B) = 8); non-empty subsets of 1..100 with even product = 2^100 - 2^50; subsets C of A with C meeting B = 2^7 - 2^4; sets X with A subset X subset B: 2^(n(B)-n(A))
  anchor: jee-hostserver001-1l6hzials (medium, 2022)
- **SR04 Equation on the number of subsets 2^m - 2^n** (level 2-3, real E/M/H 0/2/0, n=2, 2019-26: 2, last 2024, imp 0.902, picture no 0%)
  idea: Total subsets are 2^m and 2^n; factor 2^n(2^(m-n)-1) to find m and n | trap: Trying values instead of factorising 2^n(2^(m-n) - 1): 112 = 2^4 x 7 gives n = 4, m = 7.
  variants: 2^m - 2^n = 112; 2^m - 2^n = 56
  anchor: jee-hostserver001-jaoe38c1lscn4dk2 (medium, 2024)
- **SR05a Subsets whose element sum meets a condition** (level 3-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2023, imp 0.922, picture no 0%)
  idea: Sort the elements by remainder (mod 3) or by role, count the subsets whose sum fits by cases, and use the complement for 'either-or' membership rules. | trap: Multiplying choices as if the sum condition were independent across elements; forgetting the empty set is excluded.
  variants: non-empty subsets of {1,2,3,5,7,10,11} with sum a multiple of 3; hard: B (either 1 not in T or 2 in T) union C (sum prime): count C outside B by listing
  anchor: jee-hostserver001-1ldv2tpr1 (hard, 2023)
- **SR05b Subsets with no two consecutive numbers** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2025, imp 1.0, picture no 0%)
  idea: Count by the recurrence a(n) = a(n-1) + a(n-2) (n is in or out) or by the gap method C(n-k+1, k) for k-element subsets. | trap: Dropping the empty set when the question counts it; starting the recurrence with wrong initial values.
  variants: n(S_5): subsets of {1..5} with no two consecutive (13); k-element subsets of {1..n} with no two consecutive
  anchor: jee-hostserver001-m9e5j7ge (medium, 2025)

## Operations on sets

### Algebra of sets: laws and simplifying set expressions
- **SR06 Algebra of sets: decide which set statement must hold** (level 2-4, real E/M/H 0/0/1, n=2, 2019-26: 1, last 2019, imp 0.232, picture no 0%)
  idea: Use the set laws (distributive, De Morgan, absorption) to prove a statement, and a small concrete counterexample to break one. | trap: A n B = A n C alone does not give B = C (cancellation needs the union condition too); one counterexample with tiny sets settles a 'not true' option.
  variants: A n B = A n C and A u B = A u C imply B = C; simplify a set expression with De Morgan's laws; hard: given empty != A n B subset C, pick the statement that need not hold
  anchor: jee-hostserver001-O7qOj5q59aigrfqtMA3rsa0w2w9jxae4toq (hard, 2019)

### Disjoint sets and partitions of a set into groups
- **SR07 Disjoint ordered pairs of subsets** (level 2-3, real E/M/H 0/1/0, n=2, 2019-26: 1, last 2026, imp 1.294, picture no 0%)
  idea: Each element has 3 choices (in Y only, Z only, neither) so count 3^n | trap: Using 2^n x 2^n
  variants: ordered pairs (Y,Z) with Y∩Z empty
  anchor: pyq-jm-2026-01-24-s2-q25 (medium, 2026)

### Intervals and regions: operations on sets of real numbers and points in the plane
- **SR08 Operations on sets of real numbers written as intervals** x2 (level 2-4, real E/M/H 0/3/1, n=4, 2019-26: 4, last 2026, imp 2.102, picture no 0%)
  idea: Solve each modulus, quadratic or discriminant condition into intervals, then take union, intersection, difference or complement on the number line. | trap: Open versus closed ends at the boundary; A - B taken as B - A; complement taken in R when the question restricts to Z.
  variants: A - B, A n B, A u B for modulus sets such as |x^2-10| <= 6 and |x-2| > 1; parameter set from 'both roots real' compared with an interval; hard: (A n B n C) complement intersected with Z, then number of its subsets
  anchor: pyq-jm-2026-01-21-s2-q05 (medium, 2026)
- **SR09 Sets of points in the plane: inclusion and intersection of regions** x2 (level 2-4, real E/M/H 1/2/1, n=5, 2019-26: 4, last 2025, imp 4.168, picture no 0%)
  idea: Read each condition as a region (rectangle from |x-a|<1, diamond |x|+|y|<=3, strip |x+y|>=3, ellipse, circle) and test corners or intersection points to decide A subset B or to list A n B. | trap: Checking only the centre: a rectangle's corner can lie outside the ellipse; |x+y| >= 3 is a pair of half-planes, not |x|+|y| >= 3.
  variants: rectangle versus ellipse: which contains which; strip n diamond restricted to the axes, sum of |x+y|; hard: points of circle n ellipse, lattice points in a disc, then the number of one-one functions between them
  anchor: jee-hostserver001-m6t9xss4 (medium, 2025)

### Union, intersection, difference and symmetric difference of given sets
- **SR10a Sum of the elements of a set built from residue classes (APs) by union, intersection, difference** x2 (level 3-4, real E/M/H 0/1/3, n=4, 2019-26: 4, last 2022, imp 1.475, picture no 0%)
  idea: Each set is a residue class (an AP); an intersection is an AP with the LCM as difference, a union or difference follows inclusion-exclusion, and 'coprime to N' means removing multiples of N's primes; then sum by the AP formula. | trap: Wrong first common term or last term in the range; forgetting to add back the multiples of both primes.
  variants: sum of A n (B - C) with B = 3k+1, C = even, A = n <= 100; 3-digit numbers in 9k+2 or 9k+l with a given sum: find l; sum of numbers in 1..100 coprime to 24; hard: sum of even numbers up to 200 coprime to 45
  anchor: jee-hostserver001-1l58apr54 (hard, 2022)
- **SR10b Numbers expressible as sums of given elements** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2022, imp 0.41, picture no 0%)
  idea: List which numbers are sums (with repetition) of the given elements; once as many consecutive numbers as the smallest element are reachable, every larger number is reachable, so only a few numbers are missing. | trap: Assuming every number above the largest element is reachable (11 is not a sum of 4, 6, 9).
  variants: hard: S = {4,6,9}, T = {9..1000}: sum of T - A
  anchor: jee-hostserver001-1l6p3rlat (hard, 2022)

## Venn diagrams and counting elements

### Two-set counting: n(A union B) word problems
- **SR11 Two-set counting n(A u B), 'neither' and percentages** (level 2-3, real E/M/H 0/3/0, n=3, 2019-26: 3, last 2024, imp 1.112, picture no 0%)
  idea: n(A u B) = n(A) + n(B) - n(A n B); 'neither' = total minus n(A u B); multiples of two numbers overlap in multiples of their LCM. | trap: Multiples of both 3 and 4 are multiples of 12; 'A but not B' is n(A) - n(A n B), not n(A) - n(B).
  variants: n in [100, 700] that are multiples of neither 3 nor 4; smallest subset of 1..50 containing the multiples of 2 and of 7 = n(A u B); two newspapers with percentages of each region reading adverts
  anchor: jee-hostserver001-lvc57bbi (medium, 2024)

### Three-set counting by inclusion-exclusion
- **SR12a Three-set inclusion-exclusion with 'exactly' and 'none' counts** (level 2-3, real E/M/H 0/2/0, n=2, 2019-26: 2, last 2023, imp 0.722, picture no 0%)
  idea: Use n(A u B u C) = sum n(A) - sum n(A n B) + n(A n B n C); exactly two = sum n(A n B) - 3 n(A n B n C). | trap: Mixing 'exactly two' with 'at least two'; forgetting the 'none' group in the total.
  variants: students 1..140 by divisibility by 2, 3, 5: how many opted none; medals 48, 25, 18 to 60 men, 5 got all three: how many got exactly two
  anchor: jee-hostserver001-1lguwarzq (medium, 2023)
- **SR12b Double counting element-set memberships** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2020, imp 0.262, picture no 0%)
  idea: Count (element, set) memberships two ways: the sum of the set sizes equals n(T) times the number of sets each element lies in. | trap: Dividing the wrong way (50 x 10 / 20 gives n(T) = 25, then 5n / 6 = 25).
  variants: 50 sets X_i of 10 elements, each element in exactly 20 of them; sets Y_i of 5, each element in 6: find n
  anchor: jee-hostserver001-1p4U7IKhG25B9jE6nSjgy2xukfakf6tf (medium, 2020)

### Least and greatest possible overlap and range of counts
- **SR13 Least and greatest overlap of two groups** x2 (level 2-4, real E/M/H 0/2/2, n=4, 2019-26: 4, last 2024, imp 1.492, picture no 0%)
  idea: Bound the overlap: n(A) + n(B) - n(U) <= n(A n B) <= min(n(A), n(B)); with ranges on each group, push every count to its extreme to get the range. | trap: Giving one exact value when only a range is fixed; forgetting the lower bound n(A)+n(B)-100.
  variants: 63% read A, 76% read B: a possible value of x; 73% coffee, 65% tea: the value x cannot take; hard: 89% and 98%, the set K cannot belong to; hard: three subjects with at-least / at-most ranges and given pairwise overlaps: range of 'all three'
  anchor: jee-hostserver001-lv0vxdqq (hard, 2024)

### Venn diagrams: drawing, reading and shading regions
- **SR14 Reading a Venn diagram** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2021, imp 0.328, picture yes 100%: the four answer options are Venn diagrams of three sets; the student picks the one matching the statement)
  idea: Read shaded regions and relate region counts to totals from a figure | trap: Mixing region counts with set totals
  variants: three games, nobody plays all three
  anchor: jee-hostserver001-XyHNmjyUgZXbsPIFQb1kmjb97ia (medium, 2021, picture)

## Cartesian product and relations

### Relation from A to B: elements, domain, range and inverse
- **SR15 Relation from A to B: domain, range and inverse** (level 1-3, real E/M/H 1/1/0, n=2, 2019-26: 2, last 2025, imp 1.262, picture no 0%)
  idea: Write the pairs, then read domain/range/inverse directly | trap: Taking domain from the wrong coordinate
  variants: domain of R inverse for x^2 + 3y^2 <= 8 on integers (read the y-values); range of R from log y = x log(2/5): sum of the infinite GP of y-values
  anchor: jee-hostserver001-m6qh2n9o (medium, 2025)

### Number of relations from A to B, with or without given pairs
- **SR16 Number of relations from A to B = subsets of A x B = 2^(mn)** (level 2-3, real E/M/H 0/2/0, n=2, 2019-26: 2, last 2021, imp 0.537, picture no 0%)
  idea: Find n(A) and n(B) first (lattice points, solving an equation or inequality), then every subset of A x B is a relation, so there are 2^(n(A) n(B)). | trap: Using 2^m x 2^n or m x n; miscounting the lattice points that fix n(A) and n(B).
  variants: lattice points of A n B and A n C for three discs, relations from one to the other = 2^p; A from 2^((x+2)(x^2-5x+6)) = 1 and B from -3 < 2x-1 < 9: number of subsets of A x B
  anchor: pyq-jm-2021-08-27-s2-q61 (medium, 2021)

### Counting the elements of a relation defined by a rule
- **SR17 Count the pairs of a relation given by a rule (casework on one coordinate)** x2 (level 2-4, real E/M/H 0/6/2, n=8, 2019-26: 8, last 2026, imp 6.471, picture no 0%)
  idea: Fix one coordinate, count the partners allowed by the rule, and add over all cases; for a difference R1 - R2 count R1 and remove the shared pairs. | trap: Missing a = b pairs or n = 0 (p^0 = 1) cases, or boundary values of the range.
  variants: (p, p^n) with p prime, R1 - R2 on 1..50; b = pq with primes p, q >= 3 on 1..60; divisibility relations R1 - R2 on 1..20; 2(a-b)^2 + 3(a-b) in {0..4}; lattice points with 4x^2 + y^2 < 52; max{x, y} in {3, 4}; hard: x prime divides y in primes and their products (2^9 per prime); hard: 6^m + 9^n multiple of 5 (cycles of remainders) on a 50 x 50 grid
  anchor: pyq-jm-2026-01-22-s2-q12 (medium, 2026)
- **SR18 Count the elements of a relation on A x B (pairs of pairs)** x2 (level 3-4, real E/M/H 0/5/2, n=7, 2019-26: 7, last 2026, imp 5.926, picture no 0%)
  idea: Each element is a pair of pairs; when the condition splits into independent conditions on the coordinates multiply the counts, otherwise list the values of each side and match them. | trap: Counting pairs (a, b) instead of pairs of pairs; adding instead of multiplying independent counts.
  variants: a1 <= b2 and b1 <= a2 (independent: multiply); a1 divides b2 and a2 divides b1; x divides z and y <= w; 2a + 3b = 4c + 5d: list values of each side and match; hard: a1 + a2 = b1 + b2 or a1 + b2 divides a2 + b1 (full listing)
  anchor: pyq-jm-2026-01-24-s1-q06 (medium, 2026)
- **SR19 Longest chain of linked pairs in a relation** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2025, imp 1.0, picture no 0%)
  idea: Follow the rule backwards from the smallest possible element (a = 2b + 1: 1, 3, 7, 15, ...) until the next value leaves the set; the number of links is the chain length. | trap: Counting elements instead of links (pairs), or starting from a value that is not the smallest end of the chain.
  variants: a = 2b + 1 on 1..100: largest k for a chain of k pairs; a = 3b on 1..100 (same method)
  anchor: jee-hostserver001-m9e5j1eu (hard, 2025)

## Properties of relations

### Reflexive, symmetric and transitive: relation listed as pairs
- **SR20 Reflexive, symmetric, transitive for a relation listed as pairs** (level 1-2, real E/M/H 1/0/0, n=4, 2019-26: 1, last 2023, imp 0.696, picture no 0%)
  idea: Check each property directly against the listed pairs: every (a,a), every reverse, every chain (a,b),(b,c). | trap: A chain (a,b),(b,a) forces (a,a) for transitivity; x + y = 7 has no (a,a) pairs, so it is symmetric only.
  variants: relation of 5 pairs on {1,2,3,4}; reflexive and transitive only on {3,6,9,12}; x + y = 7 on {1..7}; two listed relations R1, R2 on {a,b,c}
  anchor: jee-hostserver001-1lgyld2f2 (easy, 2023)

### Properties of a relation on numbers given by a formula
- **SR21 Properties of a relation on numbers given by a formula or inequality: prove or break each property** x2 (level 2-4, real E/M/H 0/5/1, n=7, 2019-26: 6, last 2024, imp 2.645, picture no 0%)
  idea: Test reflexive (a R a), symmetric (swap) and transitive (chain) one at a time; one numerical counterexample breaks a property, and factorising the rule shows exactly which pairs satisfy it. | trap: |a - b| <= 13 is reflexive and symmetric but not transitive (1 R 14, 14 R 27, not 1 R 27); ab >= 0 fails transitivity through 0.
  variants: two relations compared: |a-b| <= 13 vs |a-b| != 13; ab >= 0 vs a >= b; a^2+b^2 = 1 vs a+d = b+c; factorisable rule x^3 - 3x^2y - xy^2 + 3y^3 = 0 on N; gcd(a,b) = 1 and 2a != b on Z; S: y = x + 1 on (0,2) vs T: x - y an integer; hard: four modulus relations such as 0 < |x| - |y| <= 1, pick the false claim
  anchor: jee-hostserver001-lsam6kw5 (medium, 2024)
- **SR22 Relation by divisibility of a linear form: reduce to a congruence** (level 3-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2023, imp 0.922, picture no 0%)
  idea: Rewrite 'pa + qb is a multiple of m' as a congruence a = kb (mod m); it is an equivalence relation exactly when it reduces to a = b (mod m). | trap: Only alpha mod 7 matters: 3x + alpha y is a multiple of 7 for all x = y exactly when alpha = 4 (mod 7), so alpha = 7k + 4.
  variants: 2a + 3b multiple of 5 reduces to a = b (mod 5); hard: for which alpha is 3x + alpha y a multiple of 7 an equivalence relation
  anchor: jee-hostserver001-1ldselj5c (medium, 2023)
- **SR23 Rational and irrational conditions** (level 3-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2023, imp 0.774, picture no 0%)
  idea: Use closure of rationals/irrationals under addition to decide the properties | trap: Assuming irrational + irrational is irrational
  variants: a^2+b^2 rational vs a^2+b^2 irrational?; 3a-3b+sqrt7 irrational; hard form: extra idea / trap
  anchor: jee-hostserver001-1ldomayox (hard, 2023)

### Properties of relations on ordered pairs, functions and geometric objects
- **SR24 Relations on words, matrices and functions: test each property in words** (level 1-3, real E/M/H 1/2/0, n=4, 2019-26: 3, last 2025, imp 2.339, picture no 0%)
  idea: Translate the rule for the objects and test each property: 'common letter' fails transitivity, matrix similarity is an equivalence, f(0) = g(1) and f(1) = g(0) is symmetric but neither reflexive nor transitive. | trap: Assuming f R f because the rule looks symmetric: f R f needs f(0) = f(1).
  variants: words having at least one letter in common; similar matrices PAP^-1 = B; f(0) = g(1) and f(1) = g(0) on functions Z -> Z
  anchor: jee-hostserver001-m9dunod0 (medium, 2025)
- **SR25 Relations on subsets of a set (power set)** (level 2-4, real E/M/H 1/0/1, n=2, 2019-26: 2, last 2024, imp 1.152, picture no 0%)
  idea: Translate each rule about subsets (A n B != empty; symmetric difference empty means A = B; cardinality conditions) and test the properties, using the empty set as the first counterexample. | trap: A n B != empty is not reflexive because the empty set meets nothing; (A n B^c) u (B n A^c) = empty means A = B, an equivalence.
  variants: A n B != empty on the power set of 1..10; hard: R1 by empty symmetric difference and R2 by A u B^c = B u A^c on P(S)
  anchor: jee-hostserver001-lsbkh6se (easy, 2024)
- **SR26 Relations on pairs of numbers (N x N, Z x Z, A x B)** x2 (level 3-4, real E/M/H 0/0/4, n=4, 2019-26: 4, last 2024, imp 2.432, picture no 0%)
  idea: Simplify the rule first (divide ad(b-c) = bc(a-d) by abcd, use parity or remainders mod 5), then test each property with small pairs; for an 'or' rule look for a chain that breaks transitivity. | trap: Believing an 'or' rule (x1 <= x2 or y1 <= y2) is transitive; missing that ad - bc divisible by 5 fails transitivity through pairs with a zero.
  variants: ad(b-c) = bc(a-d) on N x N; ad - bc divisible by 5 on Z x Z; x1 <= x2 or y1 <= y2 on N x N; 3ad - 7bc even on A x B (parity of the elements)
  anchor: jee-hostserver001-jaoe38c1lseymk2g (hard, 2024)

### Equivalence relations, equivalence classes and congruence modulo n
- **SR27 Rule of the form f(a) = f(b): equivalence relation and its classes** x2 (level 1-3, real E/M/H 4/5/0, n=9, 2019-26: 9, last 2026, imp 7.315, picture no 0%)
  idea: Rewrite the rule as 'same value of one quantity' (same parity, same ratio a/b, same y-coordinate, same distance from the origin, same remainder mod n, same tan^2 x); such a relation is an equivalence and each class is the set sharing that value. | trap: The class of (1,-1) under 'same distance from origin' is the whole circle x^2 + y^2 = 2; |x - y| multiple of 3 on {0..9} has 4^2 + 3^2 + 3^2 = 34 pairs, not 36.
  variants: x + y even on Z; ad = bc on A x A: number of pairs equivalent to (4,3); relation from a partition A1..Ak; b1 = b2 on R x R: the class is a horizontal line; |x - y| multiple of 3: n(R) = sum of squares of class sizes; sec^2 x - tan^2 y = 1 on [0, pi/2) reduces to x = y
  anchor: jee-hostserver001-m6w9o8yy (easy, 2025)
- **SR30 Counting equivalence relations** (level 1-2, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2025, imp 1.0, picture no 0%)
  idea: Equivalence relations on a set match its partitions one to one; count the partitions (5 for 3 elements, 15 for 4). | trap: Every equivalence relation contains the diagonal, so 'non-empty' removes nothing.
  variants: equivalence relations on {1,2,3}; equivalence relations on {1,2,3} containing (1,2)
  anchor: jee2025-jee_main_2025_2201_s1_q03 (easy, 2025)

### Counting relations with given properties
- **SR28 Counting relations with a property by free pairs (reflexive, symmetric, both)** (level 2-3, real E/M/H 0/2/0, n=2, 2019-26: 2, last 2026, imp 1.89, picture no 0%)
  idea: Of the n^2 pairs, diagonal pairs are forced or free and off-diagonal pairs are free singly or in symmetric couples: reflexive 2^(n^2-n), symmetric 2^(n(n+1)/2), reflexive and symmetric 2^(n(n-1)/2); subtract for 'not' conditions. | trap: Symmetric but not reflexive = 2^(n(n+1)/2) - 2^(n(n-1)/2), not 2^(n(n+1)/2) - 1; using 2^(n^2).
  variants: symmetric but not reflexive on {1,2,3,4} (960); reflexive and symmetric on {a,b,c,d} (64); reflexive relations on n elements
  anchor: pyq-jm-2026-01-21-s1-q06 (medium, 2026)
- **SR29 Counting reflexive and transitive but not symmetric relations containing given pairs** (level 3-4, real E/M/H 0/0/3, n=3, 2019-26: 3, last 2025, imp 2.512, picture no 0%)
  idea: Start from the diagonal plus the given pairs, add the pairs transitivity forces, then try each remaining pair and keep only transitive results that are not symmetric. | trap: Adding (2,1) and (3,2) back makes the relation symmetric; forgetting that (1,2),(2,3) force (1,3).
  variants: containing (1,2) and (2,3) on {1,2,3}; hard: at most 6 elements, containing (1,2), on {1,2,3}
  anchor: jee-hostserver001-m9e5j7co (hard, 2025)

### Fewest pairs to add to reach a property or equivalence relation
- **SR31 Smallest equivalence (or symmetric-transitive) relation containing given pairs** x2 (level 2-3, real E/M/H 0/5/0, n=5, 2019-26: 5, last 2025, imp 3.304, picture no 0%)
  idea: Join the linked elements into classes; the equivalence relation has the sum of k^2 pairs over class sizes k, then subtract the pairs already present. | trap: Symmetric plus transitive forces (a,a) for every element that appears in a pair, even when reflexive is not asked; forgetting the singleton class's (4,4).
  variants: minimum pairs to add to {(a,b),(b,c),(b,d)} to get an equivalence; number of elements of the smallest equivalence containing (1,2),(1,3); symmetric and transitive only, from {(a,b),(b,c)}
  anchor: jee2025-jee_main_2025_2301_s1_q07 (medium, 2025)
- **SR32 List a relation from its rule on a small set, then count the pairs missing for reflexive or symmetric** x2 (level 2-3, real E/M/H 0/8/0, n=8, 2019-26: 8, last 2026, imp 7.164, picture no 0%)
  idea: Tabulate R pair by pair from the rule; reflexive needs the missing diagonal pairs, symmetric needs the reverse of each non-diagonal pair whose partner is absent. | trap: Counting a pair whose reverse is already in R as missing; skipping negative elements or 0 of A when listing.
  variants: 4x <= 5y or 2x <= 3y: size of R plus additions for symmetric; 0 <= x^2 + 2y <= 4 or 2x + y <= 2: l + m (+ n) for reflexive and symmetric; y = max{x, 1} or 2x - y in {0, 1}; b = |a| or b^2 = a + 1; x - y odd positive or x - y = 2
  anchor: pyq-jm-2026-01-21-s2-q01 (medium, 2026)
- **SR33 Linear rule on a large set: parametrise the pairs, then symmetric closure** (level 2-4, real E/M/H 0/2/1, n=3, 2019-26: 3, last 2026, imp 2.53, picture no 0%)
  idea: Solve the linear equation in integers inside the range (2x = 3y gives (3k, 2k), k <= 33), then every pair with x != y needs its reverse added. | trap: Counting a fixed pair x = y (e.g. (3,3) for 4y = 5x - 3) as needing a reverse; wrong upper limit for k.
  variants: 2x - 3y = 2 and -5x + 4y = 0 on 1..20: M + N; 4y = 5x - 3 on 1..16; hard: 2x = 3y on 1..100, size of the smallest symmetric R1 containing R
  anchor: pyq-jm-2026-01-22-s1-q09 (medium, 2026)

## Cartesian product and relations

### Cartesian product of sets
- **SR34 Cartesian product: number of elements and identities** (level 1-2, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: n(A x B) = n(A) n(B), and products distribute over set operations: (A x B) n (C x D) = (A n C) x (B n D), A x (B u C) = (A x B) u (A x C). | trap: (A x B) n (B x A) has n(A n B)^2 elements, not n(A) n(B); A x B != B x A unless A = B or one is empty.
  variants: n((A x B) n (B x A)) from given A and B; find A from A x A with 9 elements, two of them given; which product identity is true

## Ranked by importance

1. SR27 Rule of the form f(a) = f(b): equivalence relation and its classes (7.315)
2. SR32 List a relation from its rule on a small set, then count the pairs missing for reflexive or symmetric (7.164)
3. SR17 Count the pairs of a relation given by a rule (casework on one coordinate) (6.471)
4. SR18 Count the elements of a relation on A x B (pairs of pairs) (5.926)
5. SR09 Sets of points in the plane: inclusion and intersection of regions (4.168)
6. SR31 Smallest equivalence (or symmetric-transitive) relation containing given pairs (3.304)
7. SR21 Properties of a relation on numbers given by a formula or inequality: prove or break each property (2.645)
8. SR33 Linear rule on a large set: parametrise the pairs, then symmetric closure (2.53)
9. SR29 Counting reflexive and transitive but not symmetric relations containing given pairs (2.512)
10. SR26 Relations on pairs of numbers (N x N, Z x Z, A x B) (2.432)
11. SR24 Relations on words, matrices and functions: test each property in words (2.339)
12. SR08 Operations on sets of real numbers written as intervals (2.102)
13. SR28 Counting relations with a property by free pairs (reflexive, symmetric, both) (1.89)
14. SR02 Count the elements of a set given by a remainder or gcd condition (1.512)
15. SR13 Least and greatest overlap of two groups (1.492)
16. SR10a Sum of the elements of a set built from residue classes (APs) by union, intersection, difference (1.475)
17. SR07 Disjoint ordered pairs of subsets (1.294)
18. SR01 Solve the defining equation or inequality to find the elements of a set (1.275)
19. SR15 Relation from A to B: domain, range and inverse (1.262)
20. SR25 Relations on subsets of a set (power set) (1.152)
21. SR11 Two-set counting n(A u B), 'neither' and percentages (1.112)
22. SR05b Subsets with no two consecutive numbers (1.0)
23. SR19 Longest chain of linked pairs in a relation (1.0)
24. SR30 Counting equivalence relations (1.0)
25. SR05a Subsets whose element sum meets a condition (0.922)
26. SR22 Relation by divisibility of a linear form: reduce to a congruence (0.922)
27. SR04 Equation on the number of subsets 2^m - 2^n (0.902)
28. SR23 Rational and irrational conditions (0.774)
29. SR12a Three-set inclusion-exclusion with 'exactly' and 'none' counts (0.722)
30. SR03 Number of subsets with a simple condition (2^n and complement) (0.705)
31. SR20 Reflexive, symmetric, transitive for a relation listed as pairs (0.696)
32. SR16 Number of relations from A to B = subsets of A x B = 2^(mn) (0.537)
33. SR10b Numbers expressible as sums of given elements (0.41)
34. SR14 Reading a Venn diagram (0.328)
35. SR12b Double counting element-set memberships (0.262)
36. SR06 Algebra of sets: decide which set statement must hold (0.232)
37. SR34 Cartesian product: number of elements and identities (0)
