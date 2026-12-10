# Probability (Mathematics): type map, 47 types

Real JEE Main 2019-26: 164 questions, easy/medium/hard 15/57/28 %, pictures 1%. Anchors (45 types): 13/58/29 %. In scope 45 types, 10 asked twice -> 55 questions if every type is asked; pictures: yes 0 types, depends 1.

Reviewer verdict: major fixes. Draft lumped different ideas; 7 splits (three events, dice, selection vs board geometry, distribution vs derangement, AP/GP vs sorted position, Bayes hidden step vs unknown composition, variance build vs solve unknowns), 15 questions moved. Added P38 position-matters sequences (2019, 2020, 2026) and P39 exact-score tosses (2026). P35 (np, npq) out: binomial distribution dropped in 2024, none asked 2024-26; P40 Poisson out. Unsure: P34 (equated terms, last 2023), P36 waiting time and P37 geometrical kept; repeated trials still asked (2024, 2026): word them as tosses/draws, not B(n, p). Teacher check: Q118 key, P29b equal-prior assumption, P24 'at least two hits' has no Bhokal anchor. Bhokal binomial tags on P24 are mis-tags.

Level = band 1-4 by the level rule; real E/M/H = Bhokal difficulty of the type's real questions (easy 1-2, medium 3, hard 4-5). Picture: yes = draw it; depends = only when the set-up must be seen; no = words. x2 = ask twice in a chapter test.

## Sample space and events

### Types of events and algebra of events
- **P01 Classify events: mutually exclusive, independent or equally likely (check by definition)** (level 2-3, real E/M/H 0/1/0, n=3, 2019-26: 1, last 2023, imp 0.629, picture no 0%)
  idea: List or compute P(A), P(B) and P(A∩B) and test each label by its definition: A∩B empty = mutually exclusive, P(A∩B) = P(A)P(B) = independent, P(A) = P(B) = equally likely. | trap: Calling mutually exclusive events independent; calling three events independent when they are only pairwise independent (the triple product fails).
  variants: events on two dice: which statement is true (count a compound event, check exclusive / independent) (medium); three events on two dice: pairwise independent but not independent together (medium); P(A'), P(A∩B), P((A∪B)') given: independent but not equally likely (medium)
  anchor: jee-hostserver001-1ldo6jbm8 (medium, 2023)

## Axioms and the addition theorem

### Range of an unknown so that given probabilities are valid
- **P02 Valid probabilities: range of an unknown, statements on P = 0 and P = 1** (level 1-3, real E/M/H 1/1/0, n=2, 2019-26: 2, last 2023, imp 0.922, picture no 0%)
  idea: Every probability lies in [0, 1] and the probabilities of mutually exclusive events add to at most 1 (exactly 1 if exhaustive): intersect all these conditions to get the allowed values of the unknown. | trap: Checking only 0 ≤ P ≤ 1 for each event and forgetting the sum ≤ 1 condition; mixing up 'impossible event' with 'probability zero'.
  variants: three mutually exclusive events with probabilities linear in p: largest + smallest p (medium); two statements: P(A) = 0 means A is empty, P(A) = 1 means A is the sample space (easy; official key disputed, teacher to check)
  anchor: jee-hostserver001-1l6givpji (medium, 2022)

### Addition theorem for two events: union, complement, neither, exactly one
- **P03 Addition theorem for two events** (level 1-2, real E/M/H 3/0/0, n=5, 2019-26: 3, last 2024, imp 1.135, picture no 0%)
  idea: Use P(A or B)=P(A)+P(B)-P(A and B) with complements, neither and exactly-one forms. | trap: Forgetting to subtract the overlap; using the 'at least one' formula when 'exactly one' (P(A)+P(B)−2P(A∩B)) is asked.
  variants: P(A'∩B) from the union, the intersection and P(A') (easy); class counts: student opted for neither activity (easy); 'exactly one' and 'A or B' given: find 'both' (easy); worded events (A will not appear, both appear): only one appears (easy)
  anchor: jee-hostserver001-lsamdflq (easy, 2024)

### Three events: inclusion-exclusion and Venn regions
- **P04a Three sets: inclusion-exclusion counts and Venn regions** (level 3-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2024, imp 1.28, picture no 0%)
  idea: Use n(A∪B∪C) = Σn(A) − Σn(A∩B) + n(A∩B∩C) (or fill the Venn regions) to get at least one / exactly one / all three. | trap: Leaving out the triple-overlap term; reading 'at most' data as exact when a maximum is asked.
  variants: integer from 1..n is a multiple of at least one of three numbers (medium); students in 3 subjects with 'at most' pair data: greatest number who passed all three (hard); P(A), P(B), P(C) and some overlaps given, union between two bounds: interval for the unknown overlap (medium; JEE Main Sept 2020)
  anchor: jee-hostserver001-1lsgb3d4o (hard, 2024)
- **P04b Three events: 'exactly one of each pair' data gives P(at least one)** (level 3-4, real E/M/H 0/0/1, n=2, 2019-26: 1, last 2021, imp 0.462, picture no 0%)
  idea: Write P(exactly one of A, B) = P(A) + P(B) − 2P(A∩B) for each pair, add the three equations to get ΣP(A) − ΣP(A∩B), then add P(A∩B∩C). | trap: Using P(A) + P(B) − P(A∩B) (at least one) for 'exactly one'; forgetting to halve the sum of the three equations.
  variants: all three pair values equal, triple overlap given (medium); pair values in terms of k with triple overlap k²: answer as a range (hard)
  anchor: jee-hostserver001-1krrr6wf1 (hard, 2021)

## Classical probability

### Coins, a single die and families with children: favourable over total
- **P05 One simple experiment (n coin tosses, one die, children in a family): favourable over total by the complement** (level 1-2, real E/M/H 1/0/0, n=1, 2019-26: 0, last 2017, imp 0.134, picture no 0%)
  idea: Count the equally likely outcomes (2^n, 6, ...) and get 'at least one' by removing the few unwanted outcomes from the total. | trap: Counting favourable cases one by one instead of removing all-heads and all-tails; removing only one of the two extremes.
  variants: n tosses: at least one head and at least one tail (easy); family of n children: at least one boy and one girl (easy)
  anchor: jee-hostserver001-QRIX9P2KGdebyvwez5VFA (easy, 2017)
- **P39 Reaching an exact total score with repeated tosses (sequences of different lengths)** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2026, imp 1.25, picture no 0%)
  idea: The number of tosses is not fixed: list every mix of heads and tails that gives the exact total and add (number of orders) × (1/2)^(number of tosses) for each mix. | trap: Dividing by one fixed 2^n; forgetting the orders within a mix; missing the all-tails route.
  variants: 10 points per head, 5 per tail: exactly 30 points (hard; also by p(n) = ½p(n−1) + ½p(n−2))
  anchor: pyq-jm-2026-04-02-s2-q08 (hard, 2026)

### Two dice: sum, product, difference and comparison of faces
- **P06 Two fair dice: 36 ordered pairs with a condition on the sum or product** (level 2-3, real E/M/H 0/2/0, n=2, 2019-26: 2, last 2023, imp 1.024, picture no 0%)
  idea: Write the distribution of the sum N over the 36 ordered pairs and count the pairs for which the stated condition on N holds. | trap: Treating (a, b) and (b, a) as one outcome; solving the condition on N wrongly (missing a value of N or keeping one that breaks the G.P. / inequality).
  variants: sum N satisfies an inequality such as 2^N < N! (medium); N−2, √(3N), N+2 in G.P. (medium); plain sum / product / difference condition (easy)
  anchor: jee-hostserver001-1ldu4fpco (medium, 2023)

### Three or more dice and unusual dice: counting outcomes with a given sum
- **P07a Non-standard or biased dice and unequal outcome weights** x2 (level 3-4, real E/M/H 0/2/4, n=6, 2019-26: 6, last 2025, imp 2.884, picture no 0%)
  idea: When faces are unusual, repeated or biased the outcomes are not equally likely: first fix each face's probability (weights add to 1), then add the probabilities of the favourable combinations. | trap: Dividing favourable by total as if all faces were equally likely; forgetting that a repeated face counts twice.
  variants: two fair dice with unusual numbers (1, 2, 3, 5, 7, 11): sum condition (medium); dice with repeated faces: probability of a given sum (medium); die biased by a rule (prime : composite : 1), then a mean over two throws (hard); opposite faces 1/6 ± x: find x from a given two-dice probability (hard); face n has probability 1/n, thrown thrice, given sum (hard); sample points with weights n/36 (or weights in G.P.): count / add the events meeting a bound (hard)
  anchor: jee-hostserver001-1l59kq3cf (hard, 2022)
- **P07b Three or more throws of a die: all different, increasing, largest / smallest, sign of product** (level 2-4, real E/M/H 1/1/1, n=3, 2019-26: 3, last 2024, imp 1.664, picture no 0%)
  idea: Total is 6^n ordered outcomes; count the favourable ones by choosing which values appear (C(6,3) for strictly increasing, 6·5·4 for all different) or by cases on signs and zeros. | trap: Counting one increasing triple 3! times; forgetting that a zero face kills a 'product positive' case.
  variants: three dice show different numbers (easy); each roll greater than the one before (medium); largest / smallest number in n throws is k (medium); die marked −2 to 3 thrown five times: product positive (hard, cases on the number of negatives)
  anchor: jee-hostserver001-luxwcbol (medium, 2024)

### Drawing cards, balls and tickets together using combinations
- **P08a Drawing a group together: product of combinations** (level 1-3, real E/M/H 0/1/0, n=5, 2019-26: 1, last 2025, imp 1.336, picture no 0%)
  idea: Total = C(N, r); favourable = product of C(group size, number taken from that group), added over the allowed cases (or 1 − complement for 'at least'). | trap: Ordered count on top with unordered count below; missing a case in 'at least' / 'more than'.
  variants: balls of three colours: all of different colours (easy); one particular item is among those chosen (easy); cards from a pack: suits / face cards (easy); committee with at least k of one kind, or more women than men (medium); the probability is given: find the unknown group size n (medium)
  anchor: jee-hostserver001-m9ghxlpj (medium, 2025)
- **P08b Choosing squares or vertices at random: count the geometric configurations** (level 2-3, real E/M/H 1/1/0, n=2, 2019-26: 2, last 2021, imp 0.537, picture depends 50%: the plain board of squares (8×8 chessboard or 4×4 grid) when squares are chosen; nothing for polygon vertices)
  idea: Total is C(n, 2) or C(n, 3); the favourable count comes from the figure itself (adjacent pairs of squares counted row by row and column by column, special triangles from the vertices). | trap: Counting each adjacent pair twice or forgetting the vertical pairs; counting only one of the two equilateral triangles of a hexagon.
  variants: three vertices of a regular hexagon form an equilateral triangle (easy); two squares of a chessboard share a side (medium); two squares of a 4×4 board have no side in common (medium; JEE Main Jan 2025, drawn)
  anchor: pyq-jm-2021-09-01-s2-q77 (medium, 2021, picture)

### Distributing objects: birthdays, balls into boxes, letters into envelopes
- **P09a Each object independently picks a place (n^r outcomes)** (level 1-3, real E/M/H 0/2/0, n=3, 2019-26: 2, last 2024, imp 0.977, picture no 0%)
  idea: Distinct objects each choose one of n places, so total = n^r; favourable = choose which objects / places, then count the rest. | trap: Using combinations of identical objects for the total; for 'exactly two places used' forgetting to remove the one-place cases.
  variants: three persons apply for three houses: all for the same house (easy); r letters to n addresses: exactly two addresses used (medium); 9 distinct balls in 4 boxes: a named box gets exactly 3, answer as k(3/4)^9 (medium); two of the boxes get exactly 2 and 3 balls (medium; JEE Main Jan 2020)
  anchor: jee-hostserver001-lvb294g8 (medium, 2024)
- **P09b Matching problem: objects handed back at random (derangements)** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2023, imp 0.512, picture no 0%)
  idea: Exactly k correct matches = C(n, k) × D(n−k) out of n!, where D(m) = m!(1 − 1/1! + 1/2! − ...); 'at least k' = 1 − (cases 0 to k−1). | trap: Arranging the other n−k items freely ((n−k)!) instead of deranging them; forgetting D(1) = 0.
  variants: n players pick up named T-shirts at random: at least 3 correct (hard); 4 or 5 letters into envelopes: none / exactly one in the right envelope (medium)
  anchor: jee-hostserver001-1ldsuemqy (hard, 2023)

### Random arrangements of letters, objects and persons in a row
- **P10 Random arrangement of letters or persons: position, together or order condition** (level 1-2, real E/M/H 2/0/0, n=2, 2019-26: 2, last 2025, imp 1.328, picture no 0%)
  idea: Total = arrangements of all items (divide by repeats); favourable = fix the required position, tie the block, or use the symmetry of order. | trap: Ignoring repeated letters in the total or the favourable count; not using the symmetry that k chosen letters are in one given order in 1/k! of the arrangements.
  variants: a given letter at a given place in a word with repeated letters (easy); vowels NOT in alphabetical order (easy, symmetry); two particular persons sit together / apart in a row (easy)
  anchor: jee-hostserver001-m6rib8zy (easy, 2025)

### Forming numbers from digits: divisibility and digit conditions
- **P11 Random number formed from digits: divisibility or digit condition** (level 3-4, real E/M/H 0/3/2, n=5, 2019-26: 5, last 2022, imp 1.802, picture no 0%)
  idea: Count the numbers slot by slot (total and favourable), with the divisibility rule deciding the last digit(s) or the digit sum, and never let 0 lead. | trap: Letting 0 take the leading place; using the wrong test (3 = digit sum, 4 = last two digits, 11 = alternating sum).
  variants: 3-digit number with at least two odd digits (medium); digits with repeats arranged: divisible by 2 (medium); 6-digit number from 0-6 without repetition divisible by 3: which digit is left out (medium); 4-digit numbers with exactly one 7: remainder 2 on division by 5 (hard); 6-digit numbers of digits 1 and 8 only: multiple of 21 (hard); 5-digit number made of exactly two different digits (hard; JEE Main Sept 2020)
  anchor: jee-hostserver001-1l56744uu (medium, 2022)

### Choosing numbers or subsets at random from a set
- **P12 One integer chosen from a range: count those with a divisibility, coprime or periodic property** (level 2-3, real E/M/H 0/4/0, n=4, 2019-26: 4, last 2025, imp 2.147, picture no 0%)
  idea: Favourable = how many integers in the range have the property, counted by floor division, inclusion-exclusion over the prime factors, or the period of the pattern (mod 2, 3, 4). | trap: Off-by-one at the ends of the range; subtracting the multiples of a product twice or not at all.
  variants: 2-digit n with 2^n − 2 a multiple of 3 (medium, parity pattern); 5-digit number: multiple of 7 but not of 5 (medium); n ≤ 2022 with HCF(n, 2022) = 1 (medium, inclusion-exclusion); i^k1 + i^k2 ≠ 0 for two random natural numbers (medium, residues mod 4)
  anchor: jee-hostserver001-m6w9nlhy (medium, 2025)
- **P13 Two numbers chosen from a set: condition on sum, difference or product** x2 (level 3-4, real E/M/H 0/3/2, n=6, 2019-26: 5, last 2026, imp 4.426, picture no 0%)
  idea: Fix the total first (C(n,2) unordered, n(n−1) ordered, n² with replacement), then count the favourable pairs by residue classes, by the gap, or through the complement. | trap: Unordered total with ordered favourable pairs; ignoring 'with replacement' (equal pair allowed); counting 'product divisible by 3' directly instead of 1 − (neither divisible).
  variants: sum and |difference| both multiples of 4 (medium); with replacement: |x − y| > k (medium); product divisible by 3 (medium, complement); first a then b without replacement: a − b ≥ 10 (hard, ordered count is the sum of an A.P.); two positive integers with a fixed sum: product ≥ a fraction of the greatest product (hard, quadratic inequality)
  anchor: pyq-jm-2026-01-22-s1-q01 (medium, 2026)
- **P14a Three chosen numbers are in A.P. or G.P.** x2 (level 3-4, real E/M/H 0/1/2, n=3, 2019-26: 3, last 2026, imp 2.512, picture no 0%)
  idea: Total = C(n, 3); an A.P. is fixed by its two ends (same parity) or its common difference, a G.P. by its first term and ratio (whole and fractional ratios). | trap: Counting ordered triples against C(n, 3); for G.P. missing ratios such as 3/2 or 4/3; for A.P. forgetting the two ends must have the same parity.
  variants: three of 11 consecutive numbers, or three of 31 dates, in A.P. (medium to hard); three of 1..40 in increasing G.P., fractional ratios included (hard); four numbers from 1..20 form an A.P. (medium; AIEEE 2010)
  anchor: pyq-jm-2026-04-04-s2-q21 (hard, 2026)
- **P14b Sorted sample: a given value sits at a given position (smallest, largest, k-th)** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2022, imp 0.41, picture no 0%)
  idea: If the k-th smallest chosen number must equal v, choose k−1 numbers below v and the rest above v (between two fixed positions choose from the gap). | trap: Choosing the other numbers from the whole set instead of only below / between / above the fixed values.
  variants: five numbers from 1..18 sorted: x2 = 7 and x4 = 11 (medium); three numbers chosen: smallest is a and largest is b (easy to medium)
  anchor: jee-hostserver001-1l57onrrd (medium, 2022)
- **P15 Randomly chosen subset(s) of a set** (level 3-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2021, imp 0.537, picture no 0%)
  idea: Each element is in or out, so one subset has 2^n choices (a pair of subsets 4^n); count the favourable ones element by element or through the small sum that is left out. | trap: For a large required sum counting directly instead of counting the left-out sum; treating the two subsets as an unordered pair.
  variants: subset of {1..20} with element sum 203: count subsets with left-out sum 7 (hard); two subsets of a 5-element set with exactly two common elements (hard)
  anchor: jee-hostserver001-JvSQmAt1Odx2wCs08v1klrlyrob (hard, 2021)

### Algebraic conditions on randomly chosen coefficients, matrices and functions
- **P16 Quadratic with random coefficients: discriminant condition** x2 (level 2-3, real E/M/H 0/6/0, n=6, 2019-26: 6, last 2024, imp 2.985, picture no 0%)
  idea: Turn the root condition into a discriminant inequality (real: ≥ 0, equal: = 0, distinct: > 0, positive for all x: < 0) and count the coefficient pairs or triples that satisfy it. | trap: Strict vs non-strict inequality (equal roots counted or not); missing an (a, c) pair when listing b² = 4ac or b² ≥ 4ac cases.
  variants: two dice give α, β: x² + αx + β > 0 for all x (medium); three dice, a 4-faced die or the set 1..8 give a, b, c: equal / real / distinct roots (medium); integer a in an interval: quadratic in x positive for all x (medium)
  anchor: jee-hostserver001-luy9clq6 (medium, 2024)
- **P17 Linear system with random coefficients: unique, no or infinitely many solutions** (level 3-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2023, imp 0.84, picture no 0%)
  idea: Unique solution ⇔ coefficient determinant ≠ 0; when it is 0 check consistency to separate 'no solution' from 'infinitely many', then count the dice outcomes. | trap: Stopping at determinant = 0 without checking consistency; counting the pair (λ, μ) out of 6 instead of 36.
  variants: one die value N in a 3×3 system: unique solution (medium); two dice give λ and μ: probability of a unique solution and of no solution (hard)
  anchor: jee-hostserver001-1ktd0dr87 (hard, 2021)
- **P18 Random 2×2 matrix: singular or invertible** (level 3-4, real E/M/H 0/2/2, n=4, 2019-26: 4, last 2025, imp 2.249, picture no 0%)
  idea: Total = (number of allowed entries)^4; singular ⇔ ad = bc, so count the ordered (a, b, c, d) with ad = bc and subtract for invertible. | trap: Counting patterns instead of ordered matrices (ad = bc has many ordered solutions); forgetting the cases with zero entries.
  variants: entries 0 or 1: invertible (medium); entries 0, 1, 2: invertible (medium); entries from the first 10 primes: singular (hard); four dice fill the matrix: all entries different and non-singular (hard)
  anchor: pyq-jm-2025-01-24-s2-q17 (medium, 2025)
- **P19 Random function or relation with a property** (level 3-4, real E/M/H 0/1/2, n=3, 2019-26: 3, last 2022, imp 1.147, picture no 0%)
  idea: Total = number of all functions of the stated kind (n^m, n!, P(n, m)) or of all relations (2^(mn)); count those meeting the condition by listing the allowed value sets. | trap: Wrong total (all functions vs one-one vs onto; onto from S to S is n!); for relations forgetting that the empty relation is symmetric and transitive.
  variants: onto g from S to S with g(3) = 2g(1) (medium); one-one f with a linear condition on its values (hard); relation on a 2-element set both symmetric and transitive (hard)
  anchor: jee-hostserver001-1l54tbhne (hard, 2022)

## Conditional probability and independence

### Conditional probability by reducing the sample space
- **P20 Conditional probability by counting inside the given event (reduced sample space)** x2 (level 2-3, real E/M/H 1/6/0, n=9, 2019-26: 7, last 2025, imp 2.895, picture no 0%)
  idea: Restrict the sample space to the given condition and count favourable inside it: P(A|B)=n(A∩B)/n(B). | trap: Dividing by the whole sample space; counting the 'given' set wrongly (for example 'at least two girls' among 16 outcomes).
  variants: two dice: a 4 appeared, given the sum is a multiple of 4 (medium); two families: all girls given at least two girls (medium); numbers chosen: both even given the sum is even; minimum given the maximum (medium); ticket 00-49: digit sum 8 given digit product 0 (medium); percent data (female / male qualifiers): chosen from the qualified (medium); distribution table: P(a < X < b | X ≤ c) (easy-medium); two balls one by one: first black given the second is black (medium)
  anchor: jee2025-jee_main_2025_2201_s1_q14 (medium, 2025)

### Conditional probability from given probabilities of events
- **P21 Conditional probability from given P(A), P(B), P(A∩B) (set identities)** x2 (level 2-4, real E/M/H 1/5/1, n=10, 2019-26: 7, last 2025, imp 4.011, picture no 0%)
  idea: P(A|B) = P(A∩B)/P(B): first simplify the compound events with set identities and the addition theorem, then divide. | trap: Swapping P(A|B) and P(B|A); expanding the compound event wrongly (A ∩ (A'∪B') is A ∩ B').
  variants: A ⊂ B: which inequality on P(A|B) is always true (easy); P(A | A'∪B') or P(B | A∪B') from P(A), P(B), P(A∩B) (medium); P(A|B), P(B|A) and P(A∩B) given (or as roots of a quadratic): find union / complements, check statements (medium); pairwise independent events with P(A∩B∩C) = 0: P(A'∩B' | C) as an expression (hard)
  anchor: jee-hostserver001-m9dmnfmy (medium, 2025)

### Independent events: testing independence and its properties
- **P22 Independent events given: the product rule gives equations** (level 3-4, real E/M/H 0/2/2, n=5, 2019-26: 4, last 2021, imp 1.379, picture no 0%)
  idea: For independent events P(A∩B) = P(A)P(B) and their complements are independent too: turn the 'both', 'neither', 'only one' data into product equations and solve. | trap: Using the add-up rule of mutually exclusive events; forgetting P(neither) = (1−a)(1−b); keeping the wrong root.
  variants: P(both) and P(neither) given: find P(E)/P(F) (medium); P(A) = p, P(B) = 2p, P(exactly one) given: largest p (medium); P(A), P(B) given: which conditional statement is true (medium); three independent events with 'only one occurs' probabilities α, β, γ and relations between them: ratio of two probabilities (hard)
  anchor: jee-hostserver001-1ktbbtchx (medium, 2021)

### Independent attempts: at least one success and system reliability
- **P23 Independent attempts: at least one succeeds / exactly which ones succeed** (level 1-3, real E/M/H 2/0/0, n=5, 2019-26: 2, last 2021, imp 0.684, picture no 0%)
  idea: Multiply independent probabilities; at least one = 1 minus all fail; series/parallel units. | trap: Adding the probabilities instead of 1 − product of the failures; for 'contradict each other' taking only one of the two cases.
  variants: problem solved by at least one of three students (easy); target hit by at least one of four persons (easy); A and B contradict each other (easy); hit by P or Q but not by R (medium); each missile must escape interception and then hit; three fired (easy)
  anchor: jee-hostserver001-aXHQRXYYpHINc0geBR1kls3ppy8 (easy, 2021)
- **P24 Least number of trials (or range of p) for 'at least one success' to reach a target** (level 2-4, real E/M/H 3/1/0, n=4, 2019-26: 4, last 2021, imp 1.009, picture no 0%)
  idea: P(at least one success) = 1 − q^n: set it against the target and solve the inequality for the smallest whole n (or for p). | trap: Rounding n the wrong way; mixing 'more than' with 'at least' when q^n equals the bound; for 'at least two hits' forgetting to remove the one-hit term as well.
  variants: fair coin: at least one head with probability ≥ 90% or > 99% (easy); hit chance 1/10: least shots for probability > 1/4 (medium); 5 trials, P(at least one failure) ≥ 31/32: interval for p (medium; AIEEE 2011); at least TWO hits needed with 99% chance: least number of bombs (hard; JEE Main Sept 2020, no Bhokal anchor)
  anchor: jee-hostserver001-TlVWYzrt0ahn22L9h7jgy2xukf901fr4 (medium, 2020)

### Multiplication theorem: successive draws with and without replacement
- **P25 Successive draws: multiplication theorem with / without replacement** (level 1-3, real E/M/H 1/1/0, n=2, 2019-26: 2, last 2024, imp 1.28, picture no 0%)
  idea: P(first then second) = P(first) × P(second | first): without replacement the bag changes after each draw, with replacement it does not. | trap: Keeping the same denominators when the draw is without replacement; multiplying by an order factor when the order is already fixed.
  variants: two marbles in succession with replacement: first red, second white (easy); two successive draws of 4 balls without replacement: all white, then all black (medium); string of 0s and 1s with different chances at odd and even places: a given pattern (medium; JEE Main Mar 2021)
  anchor: jee-hostserver001-jaoe38c1lscn159w (medium, 2024)
- **P38 Toss or draw sequences where position matters: ends exactly on the n-th trial, runs, overlapping blocks** (level 3-4, real E/M/H 0/0/3, n=3, 2019-26: 3, last 2026, imp 1.722, picture no 0%)
  idea: Fix what the deciding trials must show (the last one or two, or the tosses shared by both blocks) and count the allowed patterns of the remaining trials. | trap: Using a plain 'r successes in n' count that ignores where they fall; letting the stopping pattern occur earlier; not splitting on the shared tosses.
  variants: die rolled until two fours in a row: experiment ends on the 5th throw (hard); cards with replacement: the second A comes before the third B (hard); 8 tosses: exactly 4 heads in the first six and exactly 3 heads in the last five (hard, cases on the shared tosses)
  anchor: pyq-jm-2026-04-04-s1-q21 (hard, 2026)

### Turn-taking games and infinite series of independent trials
- **P26 Turn-taking games and 'first success on an even / odd throw': infinite G.P.** (level 3-4, real E/M/H 0/0/2, n=3, 2019-26: 2, last 2024, imp 1.07, picture no 0%)
  idea: The wanted event can happen on turn 1, 3, 5, ... so its probability is an infinite G.P. a/(1−r), with r = probability that one full round passes with no result. | trap: Taking r as one player's failure instead of the product of both failures; starting the series with the wrong player's term.
  variants: A and B throw two dice in turn: A needs a total of 6 before B gets 7 (hard); X has a biased coin, Y a fair coin, equal chances of winning: find p (hard); die thrown until a 2 appears: it appears on an even-numbered throw (hard)
  anchor: jee-hostserver001-jaoe38c1lseygjua (hard, 2024)

## Total probability and Bayes' theorem

### Total probability: bags, urns, machines and transition tables
- **P27 Total probability: add over every first-stage result** x2 (level 2-3, real E/M/H 1/6/0, n=8, 2019-26: 7, last 2026, imp 5.849, picture no 0%)
  idea: Split on every possible first-stage result B_i and add P(B_i) × P(E | B_i). | trap: Leaving out the first-stage weights or one branch; not updating the second bag's count after a transfer.
  variants: captain A or B is chosen, then the team wins (easy); ball moved from one bag to another, then a draw (medium); drawn ball returned with extra balls of the same / other colour, then a second draw (medium); a die or coin decides how many balls are drawn or which experiment is done (medium); the probability is given: find the unknown number of balls or coins (medium)
  anchor: pyq-jm-2026-04-05-s2-q08 (easy, 2026)

### Bayes' theorem: finding the cause from the observed outcome
- **P28 Bayes' theorem: which source, given the result** x2 (level 2-4, real E/M/H 6/6/2, n=15, 2019-26: 14, last 2026, imp 9.329, picture no 0%)
  idea: P(source | result) = P(source) × P(result | source) ÷ the sum of the same product over all sources. | trap: Answering with P(result | source) or with the total probability; forgetting unequal priors (20% / 30% / 50%).
  variants: two or three bags, one ball drawn: which bag (easy); machines or plants with output shares and defect rates (easy); likelihood found by counting: two balls drawn, a non-prime card, letters 'AN' visible on an envelope (medium); one double-headed coin among fair coins (medium); '27 times more likely' ratio data, groups with disease rates (medium); posterior given: find the unknown number of balls n (hard); two-unit instrument has failed: probability that only the first unit failed (hard); a witness who speaks the truth 3 times in 4 reports the result (medium, NCERT standard)
  anchor: pyq-jm-2026-04-05-s1-q07 (medium, 2026)
- **P29a Bayes for a hidden first step: lost card or transferred ball** (level 3-4, real E/M/H 0/1/2, n=3, 2019-26: 3, last 2025, imp 1.737, picture no 0%)
  idea: The unseen first step (which card was lost, which ball was moved) is the cause: take each possibility with its prior, find the chance of what was then observed, and apply Bayes. | trap: Using the full-pack chance (13/52) for the later draws as if nothing was lost; answering with the total probability instead of the posterior.
  variants: ball moved from bag I to bag II, drawn ball is black: the moved ball was red (medium); one card lost, two drawn cards are spades: lost card is not a spade (hard); lost card, n drawn cards are spades, posterior given: find n (hard)
  anchor: jee-hostserver001-m9fnuszk (hard, 2025)
- **P29b Bayes with unknown composition: every possible count equally likely** (level 3-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2026, imp 1.762, picture no 0%)
  idea: When the bag's make-up is not told, take each possible number of black balls as equally likely, weight each by the chance of the observed draw, and apply Bayes. | trap: Leaving out a composition that is still possible or keeping an impossible one; dropping the C(k, r) weight of each composition.
  variants: 6 balls, two drawn are both black: bag has at least 5 black (hard); 10 balls with k red, three drawn are all black: exactly 1 red (hard)
  anchor: pyq-jm-2026-01-28-s1-q06 (hard, 2026)

## Random variables and distributions

### Building and checking a probability distribution table
- **P30 Probability distribution with a constant: all probabilities add to 1** (level 2-3, real E/M/H 0/4/0, n=4, 2019-26: 4, last 2026, imp 3.024, picture no 0%)
  idea: Σp = 1 fixes the constant k (reject the negative root; for an infinite list sum the series), then add the asked probabilities. | trap: Keeping the negative root of the quadratic in k; summing the arithmetico-geometric series wrongly; misreading strict and non-strict bounds such as 3 < X ≤ 6.
  variants: table with k and k² entries: P(X > 2) or P(3 < X ≤ 6) (medium); P(X = x) = k(x+1)3^(−x), x = 0, 1, 2, ...: P(X ≥ 2) (medium, A.G.P. sum)
  anchor: pyq-jm-2026-01-22-s1-q02 (medium, 2026)

### Mean (expectation) of a discrete random variable
- **P31 Mean of a random variable built from an experiment** (level 3-4, real E/M/H 0/3/1, n=4, 2019-26: 4, last 2024, imp 1.742, picture no 0%)
  idea: List every value of X with its probability from the experiment, then E(X) = Σ x·p. | trap: Missing a value of X or using probabilities that do not add to 1; in 'stop at a head or after 3 tosses' forgetting that the last count covers two outcomes.
  variants: biased coin tossed until a head or three tails: mean number of tosses (medium); blue and yellow balls in a draw of three: combination of the two means (medium); P(X = j) = 1/3^j, infinite list: mean and P(X is positive and even) (medium); X = k for a run of k heads in 5 tosses, otherwise −1: expected value (hard); money game with dice: expected gain or loss, also with a 'stop after 3 throws' rule (medium; JEE Main 2019)
  anchor: jee-hostserver001-lv5gs180 (medium, 2024)

### Variance and standard deviation of a random variable
- **P32a Variance of a random variable built from an experiment (defectives in a sample)** x2 (level 3-4, real E/M/H 0/8/1, n=9, 2019-26: 9, last 2025, imp 6.842, picture no 0%)
  idea: Build the table of X (number of defectives = C(d, x)·C(g, n−x)/C(N, n), or by listing outcomes), then Var(X) = Σx²p − (Σxp)². | trap: Giving Σx²p as the variance (not subtracting the square of the mean); using with-replacement probabilities for a sample drawn without replacement.
  variants: 2 drawn from 10 with 3 defective: variance (medium); 3 drawn from 4 white + 6 black: 100σ² (medium); sample of 5 from 10 or 12 items with 3 defective: four values of X (medium to hard); variance of α − β for two dice (medium); number of times a tail follows a head in 3 tosses: mean + variance (medium)
  anchor: jee-hostserver001-m6w9o4pz (medium, 2025)
- **P32b Distribution table with unknown entries: solve them from Σp = 1 and the given mean / variance relation** (level 3-4, real E/M/H 0/3/2, n=5, 2019-26: 5, last 2026, imp 3.858, picture no 0%)
  idea: Two unknowns need two equations: Σp = 1 and the given moment condition (mean, E(X²) = 2E(X), σ² + μ² = 2, σ − μ = ...); solve, then compute the asked variance or ratio. | trap: Not seeing that σ² + μ² is simply E(X²); keeping a root that makes a probability negative.
  variants: mean given, entries a and b unknown: find the variance (medium); E(X²) = 2E(X) with probabilities in terms of p (medium); unknown value α in the X row with σ − μ given (hard); σ² + μ² = 2 with entries in a and b: find a/b (hard)
  anchor: jee-hostserver001-m9dw6pfo (medium, 2025)

## Binomial and repeated trials

### Binomial probability P(X = r) in Bernoulli trials
- **P33 Repeated independent trials: exactly / at least r successes in n** x2 (level 2-4, real E/M/H 1/3/1, n=5, 2019-26: 5, last 2026, imp 3.267, picture no 0%)
  idea: P(exactly r successes in n independent trials) = C(n, r) p^r q^(n−r); translate the condition into the allowed values of r and add. | trap: Dropping C(n, r) (taking one order only); wrong p for a biased coin (2 : 1 means 2/3); adding the wrong tail for 'at least'.
  variants: biased coin tossed 3 times: two tails and one head (easy); 8 draws with replacement: at least 7 defective (medium); 10 matches, |wins − losses| ≤ 2: which r are allowed (medium); 8 true-false guesses: smallest n with P(at least n correct) < 1/2 (medium); two groups of questions with different p: exactly 8 of 10 correct (hard); A and B each toss three coins: same number of heads (medium; JEE Main Aug 2021)
  anchor: pyq-jm-2026-01-24-s1-q15 (medium, 2026)
- **P40 Poisson distribution probabilities** (level 1-2, real E/M/H 1/0/0, n=1, 2019-26: 0, last 2006, imp 0.012, picture no 0%) OUT OF SYLLABUS: Poisson distribution is not in the NTA JEE Main syllabus (asked only in AIEEE 2006).
  idea: P(X = r) = e^(−m) m^r / r! for a count with mean m. | trap: Forgetting the r = 0 term in 'at most one'.
  variants: at most one call in an interval (easy)

### Comparing binomial probabilities: terms in A.P., most likely number of successes
- **P34 Two repeated-trial probabilities equated or in a ratio: find n or p first** (level 3-4, real E/M/H 0/4/1, n=5, 2019-26: 5, last 2022, imp 1.884, picture no 0%)
  idea: Write both terms as C(n, r) p^r q^(n−r), divide so the powers cancel, get n or p, then compute what is asked. | trap: Cancelling the C(n, r) factors as if they were equal; forgetting q = 1 − p after finding p/q.
  variants: fair coin: P(7 heads) = P(9 heads) gives n; find P(2 heads) (medium); biased coin, 5 tosses: P(4 heads) = P(5 heads); find P(at most 2 heads) (medium); P(exactly 1) and P(exactly 2) given for 5 trials: find P(exactly 3) (medium); 3P(X = 0) = P(X = 1) with n = 33: value of a ratio of terms (hard)
  anchor: pyq-jm-2022-06-26-s1-mat-17 (medium, 2022)

### Mean, variance and parameters of a binomial distribution
- **P35 Binomial mean and variance** (level 3-4, real E/M/H 0/1/4, n=5, 2019-26: 5, last 2023, imp 2.15, picture no 0%) OUT OF SYLLABUS: Mean np and variance npq of a binomial distribution: 'Bernoulli trials and binomial distribution' was removed from the NTA JEE Main syllabus from 2024; none asked in 2024-26 (last Jan 2023).
  idea: Use np and npq to find n, p, then compute P or a given expression. | trap: Forgetting q=1-p when solving.
  variants: sum and product of mean and variance (hard); mean 4, variance 4/3; mean alpha, variance alpha/3 (hard)

### Geometric distribution: trials until the first success
- **P36 Trials until the first success (waiting time)** (level 2-3, real E/M/H 1/3/0, n=4, 2019-26: 4, last 2024, imp 1.992, picture no 0%)
  idea: First success on trial k has probability q^(k−1) p and P(X > k) = q^k; 'given X > m' simply restarts the count; mean number of trials = 1/p. | trap: Using q^k p (off by one); working out P(X ≥ 5 | X > 2) the long way and not seeing it equals P(X ≥ 3) = q².
  variants: die until a six: P(X ≥ 5 | X > 2) (medium); a = P(X = 3), b = P(X ≥ 3), c = P(X ≥ 6 | X > 3): (b + c)/a (medium); n-faced die, mean number of throws given: find n (easy); number of tosses N until a head decides a quadratic's roots: P(no real root) (medium)
  anchor: jee-hostserver001-1lgrgkm6x (easy, 2023)

## Geometrical probability

### Geometrical probability with lengths, areas and random points
- **P37 Geometrical probability: favourable length or area over total** (level 2-3, real E/M/H 0/2/0, n=2, 2019-26: 2, last 2023, imp 0.922, picture no 0%)
  idea: For a point or real numbers chosen at random, probability = length or area of the favourable region ÷ that of the whole region; for two numbers use the square and the band |x − y| ≤ a. | trap: Wrong corner points of the region; taking the band |x − y| ≤ a as area 2aL instead of L² − (L − a)².
  variants: point in a triangle bounded by given lines: P(y < 1) as an area ratio (medium); two real numbers in [0, 60] differ by at most a, probability given: find a (medium)
  anchor: jee-hostserver001-ldoatpci (medium, 2023)

## Ranked by importance

1. P28 Bayes' theorem: which source, given the result (9.329)
2. P32a Variance of a random variable built from an experiment (defectives in a sample) (6.842)
3. P27 Total probability: add over every first-stage result (5.849)
4. P13 Two numbers chosen from a set: condition on sum, difference or product (4.426)
5. P21 Conditional probability from given P(A), P(B), P(A∩B) (set identities) (4.011)
6. P32b Distribution table with unknown entries: solve them from Σp = 1 and the given mean / variance relation (3.858)
7. P33 Repeated independent trials: exactly / at least r successes in n (3.267)
8. P30 Probability distribution with a constant: all probabilities add to 1 (3.024)
9. P16 Quadratic with random coefficients: discriminant condition (2.985)
10. P20 Conditional probability by counting inside the given event (reduced sample space) (2.895)
11. P07a Non-standard or biased dice and unequal outcome weights (2.884)
12. P14a Three chosen numbers are in A.P. or G.P. (2.512)
13. P18 Random 2×2 matrix: singular or invertible (2.249)
14. P12 One integer chosen from a range: count those with a divisibility, coprime or periodic property (2.147)
15. P36 Trials until the first success (waiting time) (1.992)
16. P34 Two repeated-trial probabilities equated or in a ratio: find n or p first (1.884)
17. P11 Random number formed from digits: divisibility or digit condition (1.802)
18. P29b Bayes with unknown composition: every possible count equally likely (1.762)
19. P31 Mean of a random variable built from an experiment (1.742)
20. P29a Bayes for a hidden first step: lost card or transferred ball (1.737)
21. P38 Toss or draw sequences where position matters: ends exactly on the n-th trial, runs, overlapping blocks (1.722)
22. P07b Three or more throws of a die: all different, increasing, largest / smallest, sign of product (1.664)
23. P22 Independent events given: the product rule gives equations (1.379)
24. P08a Drawing a group together: product of combinations (1.336)
25. P10 Random arrangement of letters or persons: position, together or order condition (1.328)
26. P04a Three sets: inclusion-exclusion counts and Venn regions (1.28)
27. P25 Successive draws: multiplication theorem with / without replacement (1.28)
28. P39 Reaching an exact total score with repeated tosses (sequences of different lengths) (1.25)
29. P19 Random function or relation with a property (1.147)
30. P03 Addition theorem for two events (1.135)
31. P26 Turn-taking games and 'first success on an even / odd throw': infinite G.P. (1.07)
32. P06 Two fair dice: 36 ordered pairs with a condition on the sum or product (1.024)
33. P24 Least number of trials (or range of p) for 'at least one success' to reach a target (1.009)
34. P09a Each object independently picks a place (n^r outcomes) (0.977)
35. P02 Valid probabilities: range of an unknown, statements on P = 0 and P = 1 (0.922)
36. P37 Geometrical probability: favourable length or area over total (0.922)
37. P17 Linear system with random coefficients: unique, no or infinitely many solutions (0.84)
38. P23 Independent attempts: at least one succeeds / exactly which ones succeed (0.684)
39. P01 Classify events: mutually exclusive, independent or equally likely (check by definition) (0.629)
40. P08b Choosing squares or vertices at random: count the geometric configurations (0.537)
41. P15 Randomly chosen subset(s) of a set (0.537)
42. P09b Matching problem: objects handed back at random (derangements) (0.512)
43. P04b Three events: 'exactly one of each pair' data gives P(at least one) (0.462)
44. P14b Sorted sample: a given value sits at a given position (smallest, largest, k-th) (0.41)
45. P05 One simple experiment (n coin tosses, one die, children in a family): favourable over total by the complement (0.134)
