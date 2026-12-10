# Matrices (Mathematics): type map, 38 types

Real JEE Main 2019-26: 152 questions, easy/medium/hard 5/33/62 %, pictures 0%. Anchors (36 types): 3/36/61 %. In scope 37 types, 14 asked twice -> 51 questions if every type is asked; pictures: yes 0 types, depends 0.

Reviewer verdict: major fixes. 6 splits (M02, M03, M04, M17, M22, M28), 2 merges (M01+M08 transpose-and-eliminate; M09+M10 patterned determinants), 2 adds (M33 Cayley transform holding Q052 + 2026 Q156; M34 area of triangle, syllabus), M16 out of syllabus. Moves: skew/A^T-action questions Q146, Q153, Q166 to M18; adj-matrix identities Q164, Q168 to M13; Q050 to M11; Q105 (PAP^-1) to M25; Q148 (I+N) to M26; Q040, Q098 (power reduction) to M23; Q167 to M32. Unsure: properties of determinants left the 2024 syllabus text, yet 2024 still asked M10 (Q124), so M10/M11 kept in scope. M04b's 2024 recall is unverified. Teacher: check M22a/M22b boundary and Bhokal 'hard' tags (88/149 look inflated).

Level = band 1-4 by the level rule; real E/M/H = Bhokal difficulty of the type's real questions (easy 1-2, medium 3, hard 4-5). Picture: yes = draw it; depends = only when the set-up must be seen; no = words. x2 = ask twice in a chapter test.

## Transpose, symmetric and skew-symmetric matrices, trace

### Transpose of a matrix and its reversal law
- **M01 Transpose the given matrix relation and solve it as a linear system in A and A^T** (level 3-4, real E/M/H 0/0/1, n=2, 2019-26: 1, last 2023, imp 0.646, picture no 0%)
  idea: A relation that mixes A with A^T (or B with B^T) is solved by transposing it to get a second equation and eliminating like simultaneous linear equations; the result is a scalar matrix or a symmetric/skew conclusion. | trap: Treating A^T as a known or as A, or stopping after one equation; then |kI| = k^n (not k) for the determinant.
  variants: level 3: A + B = 2B^T and 3A + 2B = I: transpose the first, eliminate, read whether A, B are symmetric (Q013); level 4: A^T = αA + I: transpose again, (1 - α^2)A = (1 + α)I so A = I/(1 - α), then det(A^2 - A) = 4 gives α (Q107)
  anchor: jee-hostserver001-1lguucigm (hard, 2023)

## Types of matrices and matrix algebra

### Matrix multiplication: conformability and the product
- **M02a Product of given matrices: rows into columns, using structure** (level 1-4, real E/M/H 1/1/1, n=4, 2019-26: 3, last 2025, imp 2.416, picture no 0%)
  idea: Multiply rows into columns but use the structure first: a row times a matrix times a column is a scalar (A^T B A with A all ones = sum of entries of B), a_ij = u_i v_j gives a rank-one product, and a row vector times a matrix = O gives linear equations in the unknowns. | trap: Computing the full product when only a sum or one row is asked, or getting the orders (1x3)(3x3)(3x1) wrong.
  variants: level 1: A^2 for [[a,b],[b,a]] (Q002); A^T B A with A = [1,1,1]^T is the sum of entries of B (Q073); level 2: a_ij = (√2)^(i+j): sum of the third row of A^2 (Q149); level 4: row vector [4 a b] times a matrix = O gives a, b, then powers of ω (cube root of unity) give m + n (Q135)
  anchor: jee2025-jee_main_2025_2901_s2_q04 (medium, 2025)
- **M02b Zero product AB = O with A, B non-zero: both are singular** (level 2, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2022, imp 0.41, picture no 0%)
  idea: If AB = O and B is not O, A cannot be invertible (else B = A^-1 O = O); so |A| = |B| = 0, AX = O has infinitely many solutions and adj A is singular. | trap: Scalar habit: concluding A = O or B = O, or that one of them is invertible.
  variants: level 2: which statement is true for non-zero 3x3 A, B with AB = O (Q078)
  anchor: jee-hostserver001-1l6p0ni83 (medium, 2022)

### Algebraic laws of matrices: commuting matrices and identities
- **M03a Expanding (A+B)^2 and (A-B)(A+B) without commuting** (level 1-4, real E/M/H 0/0/1, n=2, 2019-26: 1, last 2022, imp 0.421, picture no 0%)
  idea: (A+B)^2 = A^2 + AB + BA + B^2 and (A-B)(A+B) = A^2 + AB - BA - B^2; a scalar-style identity holds only when AB = BA, so the given identity forces AB = BA or gives equations in the entries. | trap: Writing 2AB for AB + BA.
  variants: level 1: A^2 - B^2 = (A - B)(A + B) forces AB = BA (Q004); level 4: (A + B)^2 = A^2 + a given matrix and (A + B)^2 = B^2 + ...: compare AB + BA + B^2 entrywise, two conditions give α1, α2 (Q076)
  anchor: jee-hostserver001-1l6m6njhu (hard, 2022)
- **M03b Hidden commuting: XY = I gives YX = I; functions of one matrix commute** (level 3-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2026, imp 1.762, picture no 0%)
  idea: Rewrite the condition as XY = I (A^2 + B = A^2 B gives (A^2 - I)(B - I) = I), so YX = I too; and B = (I + A)^-1, C = I - A are functions of A, so BC = CB; use this to swap the order. | trap: Computing CB separately from BC, or doubting that a one-sided inverse of a square matrix is two-sided.
  variants: level 3: A^2 + B = A^2 B: (A^2 - I)(B - I) = I, so A^2 B = B A^2 (Q102); level 4: B = (I + A)^-1, C = I - A, BC given: CB = BC, then solve CBx = b for x1 + x2 (2026 Q158)
  anchor: pyq-jm-2026-01-28-s1-q17 (hard, 2026)

### Counting matrices with restricted entries
- **M04a Counting matrices by free entries under a structure (symmetric, skew, commuting, trace)** (level 1-4, real E/M/H 1/0/3, n=4, 2019-26: 4, last 2025, imp 2.84, picture no 0%)
  idea: Turn the condition into which entries are free and which are forced (symmetric: 6 free of 9; skew: zero diagonal and a_ji = -a_ij; commuting with a permutation matrix: equal entries), then multiply the choices per free entry. | trap: Treating all 9 entries as free, or missing that a skew matrix needs 0 on the diagonal (impossible when 0 is not allowed, so that set is empty).
  variants: level 1: symmetric 3x3 with entries from the 10 digits: 10^6 (Q104); level 3: AB = BA with A a permutation matrix: entries forced equal, count (Q032); level 4: sets S1 (symmetric), S2 (skew: empty when 0 is not in S), S3 (a trace or row condition) from S = {-3,-2,-1,1,2}, count a union (Q134, Q147)
  anchor: jee-hostserver001-m6w9nzvq (hard, 2025)
- **M04b Counting matrices with a determinant condition (singular or non-singular)** (level 2-4, real E/M/H 0/0/1, n=1, 2019-26: 0, last 2010, imp 0.028, picture no 0%)
  idea: Non-singular means det is not 0: for 0-1 matrices the 1s must contain a permutation pattern, for 2x2 count ad = bc (singular) and subtract from the total; count by cases on where entries sit. | trap: Counting arrangements without checking the determinant, or missing cases where two rows become equal.
  variants: level 2: number of singular 2x2 matrices with entries from {2,3,6,9}: count ad = bc (recalled JEE Main 2024, unverified); level 4: 3x3 non-singular matrices with exactly four 1s and five 0s: a permutation pattern plus one extra 1 (Q007)
  anchor: jee-hostserver001-vLYN6IboT26J7IDy (hard, 2010)
- **M05 Counting matrices with tr(A^T A) fixed (sum of squares of entries)** (level 2-4, real E/M/H 0/2/3, n=5, 2019-26: 5, last 2026, imp 2.643, picture no 0%)
  idea: tr(A^T A) equals the sum of squares of all entries, so count the ways to write the number as a sum of squares of allowed entries and arrange them in positions. | trap: Missing sign choices or ordered placements; forgetting the 0 entries fill the rest.
  variants: level 2: 2x2 symmetric integer matrix with tr(A^2) = 1 (Q053); level 3: 3x3 entries from {0,1,2} or {-1,0,1} with tr(M^T M) = 7 or 6: split the number into squares of allowed entries and place them (Q046, Q075); level 4: entries {0,1,2,3}, tr(AA^T) = 9 with several square-splits (9, 4+4+1, 4+1+1+1+1+1, nine 1s) (Q047); non-square 3x2 A with entries {-2,...,2}, tr(A^T A) = 5 with sign choices (2026 Q157)
  anchor: jee-hostserver001-LQSeGCs3mNm7ThykWi1klrju1ju (medium, 2021)

## Transpose, symmetric and skew-symmetric matrices, trace

### Symmetric and skew-symmetric matrices: identification and properties
- **M06 Symmetric and skew-symmetric matrices: transpose rules for products, powers and odd-order skew** (level 2-4, real E/M/H 0/1/2, n=3, 2019-26: 3, last 2023, imp 1.249, picture no 0%)
  idea: Apply (AB)^T = B^T A^T with A^T = A and B^T = -B to decide whether a product or power (A^2B^2 - B^2A^2, B^T A B, odd powers of a skew matrix) is symmetric or skew, and use that an odd-order skew matrix has determinant 0; a symmetric unknown matrix has fewer unknowns. | trap: Assuming a product of symmetric matrices is symmetric, or that a skew matrix is invertible (odd order: det = 0, so a homogeneous system with it has non-trivial solutions).
  variants: level 2: which statement on A^2, B^2, AB - BA, A^T B A is NOT true (Q077); level 3: unknown symmetric 2x2 found from a product equation whose left factor is singular (rows proportional), plus |A| = 2 (Q097); level 4: (A^2B^2 - B^2A^2)X = O: the coefficient is skew of order 3, so det 0 and infinitely many solutions (Q030)
  anchor: jee-hostserver001-1ldsgfp13 (hard, 2023)

### Splitting a square matrix into symmetric and skew-symmetric parts
- **M07 Writing A as symmetric plus skew-symmetric** (level 2-3, real E/M/H 0/2/0, n=2, 2019-26: 2, last 2021, imp 0.537, picture no 0%)
  idea: P=(A+A^T)/2 and Q=(A-A^T)/2; the unknown entry is fixed by matching one off-diagonal entry in each part. | trap: Mixing up which half is symmetric.
  variants: given A = P + Q find entries; find unknown in A written as P+Q
  anchor: jee-hostserver001-1krptnjcb (medium, 2021)

## Determinants

### Determinants with sequence, trigonometric or summed entries
- **M10 Evaluating a patterned determinant (AP, trig, summed or linear-in-r entries) by row/column operations** x2 (level 2-4, real E/M/H 0/0/6, n=7, 2019-26: 6, last 2024, imp 2.534, picture no 0%)
  idea: Use the operation the pattern invites (difference of AP rows, adding all columns, a column linear in r or k) to reduce the determinant to a short factorised expression, then solve the equation or sum it. | trap: Expanding blindly (sign slips, long algebra), or missing that a row linear in k makes D_k linear in k, so a sum over k or 2A_10 - A_8 is quick.
  variants: level 2: direct expansion of a 3x3 with one parameter, then its range or minimum (JEE Main 2019: minimum of det(A)/b); level 3: entries in AP (x, y, z or a, b, c, d): R1 + R3 - 2R2 makes a row simple, solve for k or λ (Q044, Q056, Q101); level 3: trig entries 1 + cos^2θ, sin^2θ, 4cos6θ: C1 + C2 gives a simple column, then a trig equation (Q018); level 4: D_k or A_r with one row linear in k (r): the determinant is linear in k, so sum D_k = 96 gives n, or 2A_10 - A_8 (Q106, Q124); level 4: quadratic-form determinant factorises as -(b^2 - ac)(ax^2 + 2bx + c), sign from the discriminant (Q001)
  anchor: jee-hostserver001-lvc57b13 (hard, 2024)

### Determinant of products, multiples, powers and transposes
- **M11 Determinant arithmetic: |AB|, |kA|, |A^-1|, row operations, similar matrices** (level 2-4, real E/M/H 0/1/2, n=3, 2019-26: 3, last 2022, imp 1.065, picture no 0%)
  idea: |AB| = |A||B|, |kA| = k^n|A| for order n, |A^T| = |A|, |A^-1| = 1/|A|, |P^-1 A P| = |A|, and a row operation R_i -> pR_i + qR_j multiplies the determinant by p; reduce the asked determinant to these rules before computing anything. | trap: Using |kA| = k|A| or |A + B| = |A| + |B|; forgetting the factor p in R_i -> pR_i + qR_j.
  variants: level 2: det(B) after R2 -> 2R2 + 5R3 on 2A with det A given (Q050); det(ABA^T) and det(AB^-1) given, find det(BA^-1 B^T) (JEE Main 2019); level 3: det((P^-1 A P - I)^2) = det(A - I)^2 since similarity removes P (Q055); level 4: 2x2 det((A + I)(adj A + I)) = 4 using A + adj A = (tr A)I, find tr A (Q090)
  anchor: pyq-jm-2022-07-26-s1-mat-04 (hard, 2022)

## Adjoint and inverse

### Properties of the adjoint
- **M12 Value of the determinant of an adjoint chain: |adj A| = |A|^(n-1), |adj(kA)|** x2 (level 2-4, real E/M/H 0/3/3, n=6, 2019-26: 6, last 2025, imp 3.638, picture no 0%)
  idea: For order n: |adj A| = |A|^(n-1), adj(kA) = k^(n-1) adj A, |adj(adj A)| = |A|^((n-1)^2); first get |A| (from the given matrix, a row pattern, or AB = I), then raise it to the right power. | trap: Using |adj A| = |A|, or forgetting k^n when a scalar is pulled out of a determinant (|adj(3 adj 2A)| has both 3 and 2 inside).
  variants: level 2: |adj(24A)| = |adj(3 adj(2A))|, find |A|^2 (Q084); AB = I with |A| = 1/8, find |adj(B adj 2A)| (Q088); level 3: sum over a parameter set of det(adj A) for a given A (Q081); det(adj(adj(3A))) = 2^m 3^n for a patterned A (Q136); level 4: B_n = adj(B_(n-1)) iterated four times with B_0 a polynomial in a permutation matrix (Q092); det((a+1) adj((a-1)A)) with a found from A + I (Q138)
  anchor: pyq-jm-2022-06-24-s1-mat-09 (medium, 2022)
- **M13 Matrix identities of adjoint and inverse: A adj A = |A| I, adj(adj A) = |A|^(n-2) A** x2 (level 2-4, real E/M/H 0/1/4, n=6, 2019-26: 5, last 2026, imp 5.247, picture no 0%)
  idea: Turn every adjoint into a multiple of A or A^-1: adj A = |A| A^-1, adj(adj A) = |A|^(n-2) A, adj(A^-1) = A/|A|, adj(AB) = adj B adj A; then simplify the matrix expression or compare entries. | trap: Treating adj(adj A) as A, dropping the |A| factors, or reversing the order in (AB)^-1.
  variants: level 2: A adj A = AA^T gives AA^T = |A| I, compare entries (Q010); level 3: B = adj(adj(2A)) = |2A|(2A), then |B| + tr B (Q143); sum of entries of adj(adj(2(adj A)^-1)) (2026 Q164); level 4: A^2 + α adj(adj A) + β adj A adj(adj A) = given matrix, i.e. A^2 + α|A|A + β|A|^2 I, compare entries (2026 Q168); inverse of A(adj A^-1 + adj B^-1)^-1 B (Q144); diagonal trig matrix, statements on adj (Q125)
  anchor: pyq-jm-2026-04-04-s1-q06 (hard, 2026)

### Cofactor matrix and adjoint of a matrix
- **M14 Inverse and cofactors from the adjoint formula A^-1 = adj A / |A|** (level 2-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2024, imp 0.968, picture no 0%)
  idea: A^-1 = adj A/|A| where adj A is the transpose of the cofactor matrix, and A (cofactor matrix)^T = |A| I; so PQ = kI gives Q = k adj P/|P| and one entry of Q is one cofactor of P. | trap: Using the cofactor matrix itself as adj A (forgetting the transpose), or missing that det(cofactor matrix) = |A|^2 for order 3.
  variants: level 2: one entry of A^-1 = cofactor/|A| for a numeric 3x3; level 3: PQ = kI with q23 = -k/8 and |Q| = k^2/2: q23 = k C32/|P| gives α, then k (Q051); level 4: B given as the cofactor matrix of A with unknowns α, β: match cofactors, then det(AB) = |A|^3 (Q127)
  anchor: pyq-jm-2024-04-05-s2-mat-18 (hard, 2024)

### Properties of the inverse and reversal law
- **M15 Inverse of a product / normal matrix reversal law** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 0, last 2014, imp 0.069, picture no 0%)
  idea: (AB)^{-1}=B^{-1}A^{-1} and (A^{-1})^T = (A^T)^{-1}; with AA'=A'A the matrix B=A^{-1}A' is orthogonal so BB'=I. | trap: Forgetting that (A^-1)^T = (A^T)^-1 and that the order reverses, so BB^T is not reduced to I using AA^T = A^T A.
  variants: B = A^{-1}A' with AA'=A'A, find BB'
  anchor: jee-hostserver001-NZE3QvqIskeDsv0i (medium, 2014)

### Inverse by elementary row or column operations
- **M16 Matrices reachable by one elementary row operation** (level 1-2, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2022, imp 0.41, picture no 0%) OUT OF SYLLABUS: Elementary row/column operations (and the inverse by elementary transformations) were dropped from the NTA JEE Main syllabus from 2024 and from rationalised NCERT; last asked 2022.
  idea: One row operation: swap two rows, scale one row, or add a multiple of one row to another; test each option against these. | trap: Counting two operations as one.
  variants: which option is NOT reachable by a single row operation

### Matrix equations AX = B and XA = B
- **M17a Unknown matrix from a matrix equation: X = A^-1 B or B A^-1** (level 2-4, real E/M/H 0/1/1, n=3, 2019-26: 2, last 2026, imp 2.058, picture no 0%)
  idea: Multiply by A^-1 on the correct side: AX = B gives X = A^-1 B, XA = B gives X = B A^-1; AB_i = c_i column by column means B = A^-1 [c1 c2 c3]; A M scalar means A = k M^-1. | trap: Putting A^-1 on the wrong side (PA = B gives P = B A^-1, not A^-1 B).
  variants: level 2: PA = B and AQ = B for 2x2, trace of 2(P + Q) (2026 Q162); level 3: AB_1, AB_2, AB_3 given: B = A^-1 [..], then |B| and trace (Q121); level 4: A M is a scalar matrix and |3A| = 108: A = k M^-1, find k, then A^2 (Q016)
  anchor: pyq-jm-2026-04-02-s2-q22 (medium, 2026)
- **M18 Matrix pinned down by its action on given vectors (linearity), then used** x2 (level 2-4, real E/M/H 0/2/5, n=7, 2019-26: 7, last 2026, imp 5.812, picture no 0%)
  idea: Stack the data: A[v1 v2 v3] = [w1 w2 w3] gives A or the needed entry, or write the target vector as a combination of the v_i and use linearity; extra structure cuts the unknowns (skew-symmetric: only 3 unknowns; A^T v gives combinations of rows), and Av = λv makes A - λI singular. | trap: Solving for all 9 entries when one combination is enough, or mixing A^T v (rows) with Av (columns).
  variants: level 2: x1, x2, x3 solve Ax = b1, b2, b3; the solution for a combination of the b's (Q027); level 3: A given on three vectors, find a23 (Q145); Av = λv for three vectors, so (A - 2I)X = b or (A - 3I)X = b has a unique solution or none (Q082, Q126); level 4: skew-symmetric A (A + A^T = O, or X^T A X = 0 for all X) fixed by Av and A^2 v, then det(adj(2 adj(A + I))) using det(A + I) = 1 + a^2 + b^2 + c^2 (Q146, 2026 Q153); A^T and A given on vectors with det A = 1, then det(adj(A^2 + A)) (2026 Q166)
  anchor: pyq-jm-2026-01-22-s1-q21 (hard, 2026)

## Systems of linear equations

### Solving a system by the matrix inverse method
- **M17b Unique solution of a linear system: X = A^-1 B (adjoint formula) or Cramer's rule** (level 2-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2026, imp 1.89, picture no 0%)
  idea: When |A| is not 0 the solution is X = A^-1 B = (adj A)B/|A|, or x = D_x/D, y = D_y/D, z = D_z/D; when adj A is given, |A|^2 = |adj A| (order 3) fixes |A| up to sign. | trap: Taking |A| = √|adj A| with one sign only, or using B adj A instead of (adj A)B.
  variants: level 2: solve a numeric 3x3 system by Cramer's rule or the inverse, report x + y + z; level 3: adj A given: |A| = ±√(det adj A), X = (adj A)B/|A|, then |x + y + z| (2026 Q154); level 4: 2x2 system with a parameter m solved by Cramer, x < 0 and y < 0 give an interval for m, then an integral over it (Q122)
  anchor: pyq-jm-2026-01-22-s2-q09 (hard, 2026)

## Powers and special matrices

### Idempotent, involutory and nilpotent matrices
- **M19 A^2=I or A^2=A type conditions (involutory/idempotent)** x2 (level 2-4, real E/M/H 0/0/4, n=5, 2019-26: 4, last 2024, imp 1.907, picture no 0%)
  idea: From A^2=I (or A^2=A) derive trace/det constraints: if A is not +/-I then det=-1 and trace=0; count/solve entries with A^2 = I or A(A-I)=0. | trap: Assuming A=+/-I only; forgetting the two non-scalar cases.
  variants: A^2=I, A not scalar: det and trace; A^2=I with all entries nonzero: relation between a,b; reflection I-2MM^T: eigenvalues/lambda; count upper triangular with (I-A)^3 = I-A^3; A^{n(n+1)}=I for triangular (-1,a;0,b)
  anchor: jee-hostserver001-lsan7qev (hard, 2024)
- **M20 Nilpotent matrix: polynomial in N and its inverse** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2022, imp 0.41, picture no 0%)
  idea: If N^3=O then (alpha I + beta N + gamma N^2)^{-1} = (1/alpha)(I - ..) by matching; use a finite expansion (no cross terms past N^2). | trap: Forgetting N^3=O truncates the inverse, so doing full matrix inversion.
  variants: Y=alpha I+beta X+gamma X^2, compare with given Y^{-1}
  anchor: pyq-jm-2022-06-26-s2-mat-24 (hard, 2022)

### Orthogonal matrices and the condition A^T A = I
- **M21 Orthogonal matrix: AA^T=I conditions and simplification** (level 2-4, real E/M/H 0/2/1, n=3, 2019-26: 3, last 2024, imp 1.112, picture no 0%)
  idea: AA^T=I means rows are orthonormal: sums of squares = 1 and dot products = 0; then A^T=A^{-1} to simplify expressions. | trap: Equating AA^T=I to A^2=I.
  variants: level 2: AA^T = I: rows have length 1 and are perpendicular, gives p, q, r (Q020); scaled form A^T A = 3I, count the (x, y) (JEE Main 2019); level 3: (1/2)A[(A + A^T)^2 + (A - A^T)^2] = A^3 + A^T using AA^T = I (Q118); level 4: circulant [[a,b,c],[b,c,a],[c,a,b]] orthogonal: a^2 + b^2 + c^2 = 1, ab + bc + ca = 0, so a + b + c = ±1, then a^3 + b^3 + c^3 - 3abc gives abc (Q029)
  anchor: jee-hostserver001-jaoe38c1lsezyqu2 (medium, 2024)
- **M33 Cayley transform: (I + A)(I - A)^-1 with A skew-symmetric is orthogonal** (level 2-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2026, imp 1.578, picture no 0%)
  idea: For skew A, I + A and I - A commute and (I ± A)^T = I ∓ A, so B = (I + A)(I - A)^-1 (equivalently B(I - A) = I + A) satisfies B^T B = I; for a 2x2 with tan(θ/2) it is the rotation by θ. | trap: Inverting a 3x3 by brute force instead of seeing B^T B = I, or thinking (I - A)^-1(I + A) differs from (I + A)(I - A)^-1.
  variants: level 2: A = [[0,-tan(θ/2)],[tan(θ/2),0]], (I + A)(I - A)^-1 = [[a,-b],[b,a]]: a^2 + b^2 = 1 (Q052); level 4: 3x3 skew A, B(I - A) = I + A: trace of B^T B = 3 with no inversion (2026 Q156)
  anchor: pyq-jm-2021-02-25-s1-mat-04 (medium, 2021)

### Matrix polynomials and the Cayley-Hamilton relation
- **M22a Inverse (or a linear expression) from a polynomial relation of A** (level 1-3, real E/M/H 1/3/0, n=6, 2019-26: 4, last 2023, imp 1.787, picture no 0%)
  idea: From p(A) = O with a non-zero constant term, factor A out: A(A - 5I) = -7I gives A^-1 = (5I - A)/7; for a given 2x2 first write its relation A^2 - (tr A)A + |A|I = O. | trap: Dropping the sign or the constant when moving terms, or dividing by A instead of multiplying by A^-1.
  variants: level 1: 10A^-1 for a numeric 2x2 via A^2 - 6A - 10I = O (Q025); level 2: A^-1 = αI + βA, find α, β (Q035, Q111); αA^2 + βA = 2I (Q074); level 3: (A - 3I)(A - 5I) = O and αA + βA^-1 = 4I (Q014); statements on A^2 - 5A + 7I = O including reducing a cubic (Q011)
  anchor: jee-hostserver001-WRLXvWOxnX5Sxd5nGV7k9k2k5hjw6xo (easy, 2020)
- **M22b A quadratic that kills a non-scalar 2x2 matrix is its characteristic equation** (level 2-4, real E/M/H 0/1/3, n=4, 2019-26: 4, last 2026, imp 3.55, picture no 0%)
  idea: If a 2x2 A is not a scalar matrix, A^2 + pA + qI = O forces p = -tr A and q = |A| (the only monic quadratic it satisfies), so the relation gives the trace, the determinant or unknown entries; scalar matrices kI are the separate exception. | trap: Forgetting the scalar matrices (kI satisfies the relation when k is a root), or using the rule for a 3x3 where it does not fix trace and det.
  variants: level 2: A = [[4,-2],[α,β]] with A^2 + λA + 18I = O gives |A| = 18 (Q091); level 3: A^2 - 4A + I = O and B^2 - 5B - 6I = O fix α, β, then statements on (B - A)(B + A) and det adj(A + B) (2026 Q161); AB^-1 = A^-1 and C similar to A: C^4 + αC^2 + βI = O is the characteristic equation of B (Q123); level 4: count 2x2 matrices with entries in {0,...,4}, A^2 - 4A + 3I = O and trace 4: non-scalar so tr 4 and det 3, count ad - bc = 3 with a + d = 4 (2026 Q163)
  anchor: pyq-jm-2026-04-02-s1-q04 (hard, 2026)
- **M23 Reducing a high power of A to a low-degree polynomial with its quadratic or cubic relation** x2 (level 2-4, real E/M/H 0/1/7, n=9, 2019-26: 8, last 2026, imp 4.876, picture no 0%)
  idea: Get the relation A satisfies (given, or its Cayley-Hamilton equation A^2 - (tr A)A + |A|I = O for a 2x2), then reduce A^n to uA + vI by substitution or a recurrence, and match coefficients or take the determinant of a factored form. | trap: Multiplying powers directly, a sign slip in the recurrence, or matching coefficients of I and A when A is a scalar matrix.
  variants: level 2: A^2 = 3A + αI and A^4 = 21A + βI: square once and match (Q098); level 3: A(A^3 + 3I) = 2I for A with an unknown K: reduce A^4 by Cayley-Hamilton, match coefficients (Q040); level 4: det(A^2025 - 3A^2024 + A^2023) = |A|^2023 det(A^2 - 3A + I) (2026 Q152, Q009); P^n = 5I - 8P find n (Q048); P^2 = I - P with two power equations (Q115); cubic relation reduced to A^5 (Q139); A^3 = A for a parametric 3x3 (Q108); A^20 + αA^19 + βA for a triangular 3x3 (Q054)
  anchor: pyq-jm-2026-01-22-s1-q08 (hard, 2026)

### Powers of a matrix by pattern and sums of powers
- **M24 Powers of a rotation matrix (and f(x)f(y)=f(x+y))** x2 (level 1-4, real E/M/H 2/2/2, n=6, 2019-26: 6, last 2025, imp 2.584, picture no 0%)
  idea: The rotation [[c,-s],[s,c]] satisfies A^n = rotation by n*theta, A^{-n} rotation by -n*theta; products multiply angles; use the periodicity of cos and sin. | trap: Raising each entry to the n-th power; sign of the angle for inverse.
  variants: A^{-50} for theta=pi/12; A^32=[[0,-1],[1,0]] find alpha; B=A+A^4 determinant (pi/5); rotation with i sin entries, statement not true; 3x3 rotation about an axis, statements on f(-x), f(x+y)
  anchor: jee-hostserver001-Mq79PZTU58QxMIUvbvjgy2xukg0cuvx2 (medium, 2020)
- **M25 Powers of a similar matrix: Q = PAP^-1 gives Q^n = PA^nP^-1** (level 3-4, real E/M/H 0/0/4, n=5, 2019-26: 4, last 2025, imp 2.459, picture no 0%)
  idea: When Q = PAP^-1 (P^T = P^-1 for a rotation, or the inverse is written next to it), Q^n = PA^nP^-1, so P^-1 Q^n P = A^n; compute A^n of the simple middle matrix (unipotent [[1,k],[0,1]] or triangular) instead of powers of Q. | trap: Multiplying out Q first, or not checking that the outer factors are inverses of each other.
  variants: level 3: P a rotation, A = [[1,1],[0,1]], P^T Q^2015 P = A^2015 (Q012, Q113); level 4: trace of C = P^T B^10 P with a triangular A having entries 1/√2 and 1 (Q129); A^T B A with a complex unipotent B, inverse of A Q^2021 A^T (Q038); B = PAP^-1 with P^-1 given explicitly, sum of entries of B + B^2 + ... + B^50 (Q105)
  anchor: jee-hostserver001-m6ripn3u (hard, 2025)
- **M26 Powers and sums of powers of I + N (N nilpotent): binomial expansion** x2 (level 1-4, real E/M/H 1/1/6, n=8, 2019-26: 8, last 2026, imp 5.302, picture no 0%)
  idea: Write A = I + N (or kI + N) with N^2 = O or N^3 = O; since I and N commute, A^n = I + nN + C(n,2)N^2, so powers, products, sums of powers and polynomials in A collapse to a few terms. | trap: Multiplying powers out, or forgetting the C(n,2)N^2 term when N^2 is not O (3x3).
  variants: level 1: P^50 for [[1,0],[1/2,1]] (Q034); level 2: product [[1,1],[0,1]][[1,2],[0,1]]...[[1,n-1],[0,1]] = [[1,78],[0,1]] adds the corner entries (JEE Main 2019); level 3: (I - adj A)^5 written as a binomial sum (Q089); A^100 = 100B + I so B = N and B^100 = O; (A^15 + B)X = O (2026 Q159, Q150); level 4: 3x3 upper unitriangular: b13 of 7A^20 - 20A^7 + 2I (Q057), sum of entries of A + ... + A^20 (Q060), find n, a, b from A^n (Q072); A^(m^2) + A^m = 3I - A^-6 with A = I + N gives m^2 + m = 6 (Q148)
  anchor: pyq-jm-2026-01-21-s2-q12 (hard, 2026)
- **M27 Periodic / recurrence patterns of powers (A^3=I, A^n=A, A^n=A^{n-2}+...)** x2 (level 2-4, real E/M/H 0/2/4, n=6, 2019-26: 6, last 2025, imp 2.819, picture no 0%)
  idea: Compute the first few powers to find the cycle or the recurrence (A^3=I, A^n=A with n mod period, or a relation A^n=A^{n-2}+A^2-I), then reduce the exponent. | trap: Skipping the small powers and guessing a pattern; off-by-one in exponent mod the period.
  variants: level 2: entries of A^4 for [[x,1],[1,0]] with a11 = 109 (Q026); level 3: A^3 = A or a short cycle: A^2025 - A^2020 (Q039); X^T A^k X = 33 with A^2 = I + 6E13 (Q080); level 4: number of n <= 100 with A^n = A for a complex A (cycle of length 4) (Q064); A^n + (ωB)^n = A + B with ω a cube root of unity (Q070); given recurrence A^n = A^(n-2) + A^2 - I, sum of entries of A^50 (Q140)
  anchor: jee-hostserver001-m9fnusgt (hard, 2025)
- **M28a Collapsing powers when A^2 = kA or A^2 = kI** x2 (level 2-4, real E/M/H 0/1/5, n=6, 2019-26: 6, last 2025, imp 3.741, picture no 0%)
  idea: Spot A^2 = kA (rank one: a_ij = u_i v_j, or a 2x2 with det 0 so A^2 = (tr A)A) or A^2 = kI (a 2x2 with trace 0 so A^2 = -|A|I); then A^n = k^(n-1)A or alternates between multiples of I and A, and sums of powers become geometric series. | trap: Computing each power, or writing A^n = k^n A instead of k^(n-1) A.
  variants: level 2: 2x2 with det A = 0 and tr A = 1, so A^2 = A and (I + A)^8 = I + 255A (Q137, Q142); level 3: a_ij = 2^(j-i): A^2 = 3A, so A^2 + ... + A^10 = (3 + 3^2 + ... + 3^9)A (Q062); level 4: skew 2x2 [[0,-α],[α,0]] with M^2 = -α^2 I: sums of even and odd powers, (I - M^2)N = -2I (Q063, Q066); block matrix whose 2x2 block is idempotent, trace of (A + I)^11 (Q096)
  anchor: jee-hostserver001-m9dunndi (hard, 2025)
- **M28b Constant row sums: the all-ones vector is fixed by A** (level 2-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2021, imp 0.328, picture no 0%)
  idea: If every row of A sums to r then A[1,...,1]^T = r[1,...,1]^T, so every row of A^n sums to r^n and the sum of all entries of A^n is (order) r^n, without knowing A. | trap: Thinking the entries of A are needed, or using column sums when the condition is on rows.
  variants: level 2: row sums 1, sum of all entries of A^3 = 3 (Q058); level 4: row sums r inside a longer expression, e.g. sum of entries of A^n + 2A^m or X^T A^n X with X all ones, entries never given
  anchor: pyq-jm-2021-07-22-s2-q64 (hard, 2021)

## Systems of linear equations

### No solution (inconsistent systems): finding the parameters
- **M29 System with no solution: find the parameter values** x2 (level 2-4, real E/M/H 0/10/6, n=18, 2019-26: 16, last 2026, imp 8.65, picture no 0%)
  idea: Set det(coefficient) = 0 to find the critical parameter, then check the constants: the system is inconsistent when the augmented equation fails (row combination gives 0 = nonzero). Both conditions (det=0 and inconsistent constant) are needed. | trap: Stopping at det=0 (that gives no solution OR infinitely many); not checking the constant column.
  variants: alpha x + y + z = alpha-1 symmetric, find alpha; find (a,b) with det=0 and constant mismatch; count values of alpha / theta in a range for no solution; system with trig coefficients, number of theta in (0,4pi); count of real lambda (hardest: det=0 with a parameter-dependent constant)
  anchor: pyq-jm-2026-01-21-s2-q20 (medium, 2026)

### Infinitely many solutions: finding the parameters
- **M30 System with infinitely many solutions: find the parameters** x2 (level 2-4, real E/M/H 0/6/1, n=7, 2019-26: 7, last 2026, imp 5.545, picture no 0%)
  idea: det = 0 AND the constants are in the same relation as the rows (augmented rank = coefficient rank); solve for both parameters, often by linear combination of rows. | trap: Using det = 0 only; or not matching constants with the same row combination.
  variants: find alpha, beta so infinitely many; parameters lambda, mu with three-parameter coefficients; after finding parameters, ask an expression like a+b
  anchor: pyq-jm-2026-04-04-s2-q03 (medium, 2026)

### Number of solutions of a parametric system: case analysis
- **M31 Number of solutions of a parametric system: unique / none / infinite by cases** x2 (level 2-4, real E/M/H 0/4/7, n=11, 2019-26: 11, last 2026, imp 6.211, picture no 0%)
  idea: Case analysis in the parameters: det != 0 gives unique; det = 0 splits into inconsistent or infinitely many by the constants; check each option statement against these cases. | trap: Treating det = 0 as a single case, or choosing statements without checking beta for the special alpha.
  variants: for alpha, beta list statements true/false; find set of lambda values with exactly one/unique solution; parametric trio with greatest-integer or ordered pair; system with transformed matrix and solution count
  anchor: pyq-jm-2026-01-23-s2-q01 (medium, 2026)

### Homogeneous systems: trivial and non-trivial solutions
- **M32 Homogeneous system with non-trivial solutions: det = 0** x2 (level 2-4, real E/M/H 0/1/4, n=6, 2019-26: 5, last 2026, imp 2.779, picture no 0%)
  idea: A homogeneous system has non-trivial solutions exactly when det(coefficients) = 0; solve this for the parameter (trig/complex values included) and use it. | trap: Forgetting that det != 0 gives only the trivial solution; or solving the wrong det (extra sign).
  variants: level 2: numeric homogeneous system: det not 0 so only the trivial solution, or det = 0 (Q028); level 3: trig coefficients, det = 0 gives θ in an interval (Q037, Q112); x = cy + bz type gives a^2 + b^2 + c^2 + 2abc = 1 (Q005); level 4: complex coefficients, det = 0 gives α/β (Q087); an unknown function in one coefficient and infinitely many solutions for ALL t: det = 0 identically gives f(t), then its monotonicity (2026 Q167); infinitely many solutions restricted to x^2 + y^2 + z^2 = 1: exactly two points (JEE Main 2020)
  anchor: pyq-jm-2026-04-05-s1-q04 (hard, 2026)

## Determinants

### Area of a triangle using determinants
- **M34 Area of a triangle and collinearity by a determinant** (level 1-2, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: Area = (1/2)|det[[x1,y1,1],[x2,y2,1],[x3,y3,1]]|; area 0 means collinear; a given area gives det = ±2(area), so two values of the unknown. | trap: Dropping the modulus and missing the second value of k, or forgetting the factor 1/2.
  variants: level 1: area of a triangle with given vertices, or condition for three points to be collinear; level 2: area given, find all values of k (± case)

## Ranked by importance

1. M29 System with no solution: find the parameter values (8.65)
2. M31 Number of solutions of a parametric system: unique / none / infinite by cases (6.211)
3. M18 Matrix pinned down by its action on given vectors (linearity), then used (5.812)
4. M30 System with infinitely many solutions: find the parameters (5.545)
5. M26 Powers and sums of powers of I + N (N nilpotent): binomial expansion (5.302)
6. M13 Matrix identities of adjoint and inverse: A adj A = |A| I, adj(adj A) = |A|^(n-2) A (5.247)
7. M23 Reducing a high power of A to a low-degree polynomial with its quadratic or cubic relation (4.876)
8. M28a Collapsing powers when A^2 = kA or A^2 = kI (3.741)
9. M12 Value of the determinant of an adjoint chain: |adj A| = |A|^(n-1), |adj(kA)| (3.638)
10. M22b A quadratic that kills a non-scalar 2x2 matrix is its characteristic equation (3.55)
11. M04a Counting matrices by free entries under a structure (symmetric, skew, commuting, trace) (2.84)
12. M27 Periodic / recurrence patterns of powers (A^3=I, A^n=A, A^n=A^{n-2}+...) (2.819)
13. M32 Homogeneous system with non-trivial solutions: det = 0 (2.779)
14. M05 Counting matrices with tr(A^T A) fixed (sum of squares of entries) (2.643)
15. M24 Powers of a rotation matrix (and f(x)f(y)=f(x+y)) (2.584)
16. M10 Evaluating a patterned determinant (AP, trig, summed or linear-in-r entries) by row/column operations (2.534)
17. M25 Powers of a similar matrix: Q = PAP^-1 gives Q^n = PA^nP^-1 (2.459)
18. M02a Product of given matrices: rows into columns, using structure (2.416)
19. M17a Unknown matrix from a matrix equation: X = A^-1 B or B A^-1 (2.058)
20. M19 A^2=I or A^2=A type conditions (involutory/idempotent) (1.907)
21. M17b Unique solution of a linear system: X = A^-1 B (adjoint formula) or Cramer's rule (1.89)
22. M22a Inverse (or a linear expression) from a polynomial relation of A (1.787)
23. M03b Hidden commuting: XY = I gives YX = I; functions of one matrix commute (1.762)
24. M33 Cayley transform: (I + A)(I - A)^-1 with A skew-symmetric is orthogonal (1.578)
25. M06 Symmetric and skew-symmetric matrices: transpose rules for products, powers and odd-order skew (1.249)
26. M21 Orthogonal matrix: AA^T=I conditions and simplification (1.112)
27. M11 Determinant arithmetic: |AB|, |kA|, |A^-1|, row operations, similar matrices (1.065)
28. M14 Inverse and cofactors from the adjoint formula A^-1 = adj A / |A| (0.968)
29. M01 Transpose the given matrix relation and solve it as a linear system in A and A^T (0.646)
30. M07 Writing A as symmetric plus skew-symmetric (0.537)
31. M03a Expanding (A+B)^2 and (A-B)(A+B) without commuting (0.421)
32. M02b Zero product AB = O with A, B non-zero: both are singular (0.41)
33. M20 Nilpotent matrix: polynomial in N and its inverse (0.41)
34. M28b Constant row sums: the all-ones vector is fixed by A (0.328)
35. M15 Inverse of a product / normal matrix reversal law (0.069)
36. M04b Counting matrices with a determinant condition (singular or non-singular) (0.028)
37. M34 Area of a triangle and collinearity by a determinant (0)
