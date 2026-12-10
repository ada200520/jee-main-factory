# P&C type map (JEE Main, Bhokal 171 q + gap review): 60 types
Importance = sum 0.8^(2026-year), x1.25 if 2025-26. Split checks: rank distinct vs repeated letters; not-all-together vs no-two-together; prime vs composite Legendre; stars-bars plain vs coefficient vs distinct values; collinear vs no-common-side polygon. Merge checks: word-at-position merged into rank; dice sum merged into capped digit sum; select vs arrange r letters merged.

| rank | id | type | asked | years | imp | deciding idea | trap |
|---|---|---|---|---|---|---|---|
| 1 | PC22 | Selection from groups with "at least" conditions | 14 | 10x1 19x2 20x2 21x3 22x1 23x1 24x2 25x1 26x1 | 6.407 | list the exact-composition cases and add | "choose the minimum first, then any" overcounts |
| 2 | PC19 | Rank of a word, distinct letters (and word at a position) | 8 | 20x1 23x4 24x1 25x2 | 4.95 | count words beginning with each smaller letter, letter by letter | starting at 0, or not adding 1 |
| 3 | PC05 | Divisible by 3 / 9: digit-sum selection | 10 | 02x1 18x1 21x1 22x2 23x3 24x1 26x1 | 4.745 | choose the digit sets whose sum is a multiple of 3, then arrange | forgetting sets, or 0 in front |
| 4 | PC25 | Triangles / lines from points with collinear points | 7 | 11x1 21x2 24x1 25x2 26x1 | 4.581 | C(n,3) minus C(k,3) on each line | forgetting a collinear set or vertices of the figure |
| 5 | PC01 | Stage-wise counting (multiplication / addition principle) | 9 | 19x1 20x1 21x2 22x3 23x1 26x1 | 4.118 | independent stages multiply, exclusive cases add | adding where one should multiply, or forgetting a stage |
| 6 | PC21 | r letters from a word with repeats (select / arrange) | 7 | 16x1 18x1 20x1 24x2 25x1 26x1 | 4.067 | split by pattern (all different, one pair, two pairs, triple...) | treating repeated letters as distinct |
| 7 | PC28a | nCr / nPr ratio or equation: solve for n, r | 6 | 20x1 21x2 24x1 25x1 26x1 | 3.808 | ratio of neighbours (n-r+1)/r, nCr = nC(n-r) | using r! where (r+1)! is needed |
| 8 | PC24 | Selection then arrangement | 5 | 09x1 23x1 25x2 26x1 | 3.785 | choose with C, then arrange the chosen r! (or assign posts) | arranging before choosing, or not arranging |
| 9 | PC20 | Rank of a word with repeated letters | 7 | 16x1 17x1 21x1 22x1 24x2 26x1 | 3.509 | the same count but each block is divided by the factorials of repeats left | forgetting to divide after a repeated letter is used |
| 10 | PC16 | Not all together (complement) | 5 | 20x1 21x1 23x1 25x1 26x1 | 3.352 | total minus all-together | using gaps (that is "no two together") |
| 11 | PC15 | Letters always together (glue) with repeated letters | 5 | 20x1 23x2 25x2 | 3.286 | glue the block, arrange units, arrange inside, divide repeats in each part | dividing once by all repeats |
| 12 | PC42 | Subsets with a condition (complement) | 4 | 21x1 23x1 25x1 26x1 | 3.09 | count subsets that fail (all odd...), subtract from 2^n, mind size limits | forgetting empty / singleton sets |
| 13 | PC03 | Numbers from digits in a range, no repetition | 10 | 02x2 15x1 18x1 19x1 20x1 21x1 23x2 25x1 | 3.087 | fix the leading digit(s) by the range, fill the rest by P(n,r) | including the range end or a forbidden leading digit |
| 14 | PC09 | Digit sum given with caps: stars and bars minus overflow | 5 | 20x1 22x1 24x2 25x1 | 2.952 | x1+..+xk = s with 0<=xi<=9 (lead >=1): stars and bars, subtract cases xi>=10 | forgetting the cap or the leading-digit shift |
| 15 | PC29 | Identical objects to distinct people (stars and bars) | 4 | 04x1 22x1 24x1 26x1 | 2.307 | x1+..+xk = n, xi >= m: give m first, then C(n-km+k-1,k-1) | C(n-1,k) or not giving the minimum first |
| 16 | PC13 | Fixed order: arrangement = selection (a>b>c>d, alphabetical) | 3 | 04x1 25x1 26x1 | 2.257 | when order is forced, count only the choice of the set | multiplying by r! |
| 17 | PC40 | Highest power of a prime in n! (Legendre) | 2 | 25x1 26x1 | 2.25 | sum of [n/p^k] | stopping at [n/p] |
| 18 | PC14 | Arrangements of identical objects with position rules | 3 | 23x2 25x1 | 2.024 | fill restricted places first, each block as n!/(p!q!) | dividing by repeats in the whole word instead of per block |
| 19 | PC02 | Counting functions / matrices / tuples under a condition | 4 | 22x3 24x1 | 1.869 | each entry is a choice; a sum condition becomes cases of entry patterns | treating constrained entries as free |
| 20 | PC08 | Digit product / small-digit sum given: list digit multisets | 3 | 21x1 22x1 25x1 | 1.737 | factorise into allowed digit multisets, then n!/(a!b!..) each | missing multisets that use 1s |
| 21 | PC17 | No two together (gap method) | 3 | 21x1 22x1 25x1 | 1.737 | arrange the others, choose gaps for the restricted ones | using the complement of "all together" |
| 22 | PC37 | gcd condition counts | 3 | 21x1 22x1 25x1 | 1.737 | gcd(m,n)=d: write m=da, n=db with gcd(a,b)=1 | counting multiples of d only |
| 23 | PC11 | Exactly one digit repeated exactly twice | 2 | 22x1 26x1 | 1.66 | choose the repeated digit, the others, then n!/2! | not excluding a leading 0 or extra repeats |
| 24 | PC10 | Every given digit used at least once (onto) | 2 | 20x1 26x1 | 1.512 | split by which digits repeat (pattern), count each as multiset arrangement | counting only one repetition pattern |
| 25 | PC26 | Polygon counts: diagonals, triangles, n from a count | 2 | 20x1 26x1 | 1.512 | nC2 - n diagonals, nC3 triangles, solve for n | counting sides as diagonals |
| 26 | PC28b | Pascal rule / hockey-stick sums of nCr | 4 | 03x1 19x1 23x1 24x1 | 1.368 | nCr + nC(r+1) = (n+1)C(r+1); sum of kCr over k = (n+1)C(r+1) | wrong lower or upper index |
| 27 | PC30 | Stars and bars with a coefficient (a+b+2c = N) | 1 | 26x1 | 1.25 | fix the variable with the coefficient, add C(.,1) terms | treating 2c as a free variable |
| 28 | PC41 | Highest power of a composite in n! | 1 | 26x1 | 1.25 | write the base in primes; the scarcest prime power decides | using the largest prime only |
| 29 | PC43 | Last item fixed (series wins, last letter) | 1 | 26x1 | 1.25 | the winning game is last: arrange the others before it | counting all arrangements of the games |
| 30 | PCM2 | Matches / handshakes: pair count gives an equation | 3 | 19x1 21x1 23x1 | 1.049 | every pair once = C(n,2); between two groups = product; solve for n | counting each game twice or once wrongly |
| 31 | PCM5 | Serial number of a number when digits may repeat | 2 | 23x2 | 1.024 | each fixed prefix leaves k^(places left) numbers | factorial blocks as in word rank; off by one |
| 32 | PC12 | Parity / complement symmetry of digit sums | 1 | 25x1 | 1.0 | pairing: changing the last digit by 1 flips parity, so exactly half | direct case counting |
| 33 | PCM7 | Selection with no two consecutive | 1 | 25x1 | 1.0 | choose r from n with gaps: C(n-r+1, r) | C(n,r) minus adjacent pairs once |
| 34 | PC33 | Division into equal groups (labelled vs unlabelled) | 2 | 21x1 24x1 | 0.968 | n!/((m!)^k k!) for unlabelled, times k! when named | forgetting k! or dividing by it wrongly |
| 35 | PC06a | Divisible by 4, 8 or 25: end-digit rule | 2 | 22x1 23x1 | 0.922 | the last two (three) digits decide; list the allowed endings, then fill the front | using the digit-sum rule, or 0 in front |
| 36 | PCM6 | Two block conditions: neither / either (inclusion-exclusion) | 2 | 22x1 23x1 | 0.922 | glue each block, add, subtract the overlap (both blocks) | forgetting the overlap or that blocks can share letters |
| 37 | PC04 | Even / divisible by 5 when 0 is among the digits | 2 | 21x1 23x1 | 0.84 | split on "0 at the end" vs "other even digit at the end" because 0 cannot lead | one formula for all even endings (0 counted as a blocker twice) |
| 38 | PC07 | Sum of all numbers formed | 2 | 21x1 23x1 | 0.84 | each digit appears equally often in each place: (sum of digits) x (count per place) x 111..1 | not dividing for repeated digits |
| 39 | PC31 | Integer solutions with all values distinct | 2 | 21x1 23x1 | 0.84 | total minus "two equal" minus "all equal", then divide by 3! for sets or keep for triples | not removing all-equal once |
| 40 | PC38 | Divisors with a condition | 2 | 21x2 | 0.655 | from the prime exponents: choose exponents meeting the condition | including 1 or forgetting the condition on one prime |
| 41 | PC18 | Circular arrangements | 3 | 03x1 17x1 23x1 | 0.652 | fix one person, (n-1)!; with the gap rule the gaps are n (not n+1) | using (n+1) gaps or n! on a circle |
| 42 | PC27 | Triangles in an n-gon with no side of the polygon | 1 | 24x1 | 0.64 | circular gap selection: n(n-4)(n-5)/6 | subtracting only one-side triangles |
| 43 | PC34 | Identical objects into identical boxes (partitions) | 1 | 24x1 | 0.64 | list partitions of n into at most k parts | using stars and bars |
| 44 | PC44 | Factorial identities / multinomial integers | 1 | 24x1 | 0.64 | (mn)!/(m!)^n is an integer (a multinomial) | thinking it fails because of size |
| 45 | PCM4 | Distinct objects into identical boxes | 1 | 24x1 | 0.64 | count as onto / size patterns, then divide by the box orders | using k^n or stars and bars |
| 46 | PCM8 | Intersection points of lines / circles | 1 | 24x1 | 0.64 | C(n,2) minus parallel pairs; a concurrent bunch gives one point | counting a concurrent bunch as C(k,2) points |
| 47 | PC06b | Divisible by 11: odd-place and even-place sums | 2 | 19x1 22x1 | 0.619 | (sum in odd places) - (sum in even places) is a multiple of 11; split the digits into two sets | forgetting the -11 case or the 0-in-front check |
| 48 | PC23 | Particular objects included / excluded, or two who refuse together | 2 | 19x1 22x1 | 0.619 | fix the included ones / subtract the cases with both | subtracting once too often |
| 49 | PC36 | Inclusion-exclusion on divisibility | 2 | 02x1 23x1 | 0.517 | |A u B| = |A|+|B|-|A n B|, then remove a third condition | forgetting the overlap |
| 50 | PC32 | Distinct objects into distinct boxes with caps | 1 | 23x1 | 0.512 | list size patterns, multinomial for each, times the box orders | dividing by box orders when boxes differ |
| 51 | PC35 | Derangements | 1 | 23x1 | 0.512 | D_n = n!(1-1/1!+1/2!-..) | n!-1 or (n-1)! |
| 52 | PC45 | Pairs with a modular sum condition | 1 | 23x1 | 0.512 | for each a, count b in the residue class | missing the second residue window |
| 53 | PCM3 | Distinct objects to distinct people, nobody empty (onto) | 1 | 23x1 | 0.512 | inclusion-exclusion: k^n - C(k,1)(k-1)^n + ... | giving one each first, then the rest freely |
| 54 | PC28c | Telescoping factorial sums | 2 | 16x1 20x1 | 0.37 | write the term as a difference, e.g. r.r! = (r+1)! - r! | summing term by term, off-by-one at the ends |
| 55 | PC39 | Ordered factorisations xyz = N | 1 | 21x1 | 0.328 | distribute each prime exponent among x,y,z by stars and bars, multiply | counting unordered factorisations |
| 56 | PC28d | Greatest value of nCr | 1 | 20x1 | 0.262 | largest at r = n/2 (n even) or r = (n-1)/2, (n+1)/2 (n odd) | taking r = n/2 for odd n |
| 57 | PCM1 | Selection from identical objects (alone or with distinct ones) | 2 | 12x1 19x1 | 0.254 | each identical kind gives (p+1) choices of how many; distinct ones give 2 each | C(n,r) on identical objects; forgetting the -1 for none |
| 58 | PCM9 | Integer solutions of an inequality (slack variable) | 1 | 15x1 | 0.086 | x+y+z <= n becomes an equation with a slack w >= 0 | forgetting the slack or the strict sign |
| 59 | PCM10 | Chessboard / grid counting (squares, rectangles) | 0 |  | 0 | rectangle = 2 vertical x 2 horizontal lines; squares of side k: (m-k+1)(n-k+1) | counting rectangles as squares, or rows instead of lines |
| 60 | PCM11 | Necklace / garland | 0 |  | 0 | (n-1)!/2: a flip gives the same necklace | using (n-1)! as for a round table |

Counts include evidence outside this chapter / outside Bhokal from gap_review.md (A) (EXTRA list in type_map.py). 8 misfiled PYQs moved per the wrong-cuts table (OVR).

## Round 3 (owner: 50 questions, 3 h)
- PCM10 and PCM11 are now INCLUDED (no pure-P&C JEE Main question found; standard syllabus parts, importance 0).
- The 4 chains on the most important types were split so each type gets its own question: PC22+PC23, PC05+PC04, PC24+PC18, PC16+PC17 (PC22, PC05, PC24, PC16 rank in the top 10).
- 60 types, 50 questions: 40 single + 10 two-key chains.
