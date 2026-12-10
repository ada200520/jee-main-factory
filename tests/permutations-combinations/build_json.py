# Builds pnc_chapter_test.json (the question data lives here). Run: python3 build_json.py
import json, os
D = os.path.dirname(os.path.abspath(__file__))
Q = []
def mcq(types, level, shape, ideas, q, opts, ans, sol, oi):
    Q.append(dict(kind='mcq', type_ids=types, level=level, shape=shape, ideas=ideas, question=q,
                  options=dict(zip('ABCD', opts)), answer=ans, worked_solution=sol, option_ideas=oi))
def num(types, level, shape, ideas, q, ans, sol, slips):
    Q.append(dict(kind='numerical', type_ids=types, level=level, shape=shape, ideas=ideas, question=q,
                  answer_int=ans, worked_solution=sol, slip_answers=[dict(value=v, idea=i) for v, i in slips]))

# 1
mcq(['PC01'], 2, 'single', ['multiply over stages, add over exclusive lengths'],
 r"A lock code is a string of either $4$ or $5$ digits, each digit taken from $1, 2, \ldots, 9$, in which no two consecutive digits are equal (a digit may appear again later). The number of possible lock codes is",
 ['$18144$', '$36864$', '$41472$', '$65610$'], 'C',
 r"1. Length 4: first digit 9 ways, each next digit 8 ways (anything except the previous one): $9\cdot 8^3=4608$. 2. Length 5: $9\cdot 8^4=36864$. 3. The lengths are exclusive cases, so add: $4608+36864=41472$.",
 {'A': 'read the condition as "all digits different": ${}^9P_4+{}^9P_5$', 'B': 'counted only the 5-digit codes (forgot to add the length-4 case)', 'D': 'ignored the condition: $9^4+9^5$'})
# 2
mcq(['PC03'], 3, 'single', ['leading digit fixed by the range, rest by nPr', 'two lengths, each with its own end of the range'],
 r"Using the digits $0, 2, 3, 5, 6, 8$ without repetition, the number of integers strictly greater than $3000$ and strictly less than $60000$ that can be formed is",
 ['$240$', '$360$', '$600$', '$720$'], 'C',
 r"1. 4-digit numbers above 3000: first digit from $\{3,5,6,8\}$ (4 ways), the other three places ${}^5P_3=60$: $240$. (3000 itself needs two 0s, so no number equals 3000.) 2. 5-digit numbers below 60000: first digit from $\{2,3,5\}$: $3\cdot{}^5P_4=360$. 3. Total $240+360=600$.",
 {'A': 'counted only the 4-digit numbers', 'B': 'counted only the 5-digit numbers', 'D': 'allowed 6 as the first digit of a 5-digit number (ignored the upper end 60000): $240+4\\cdot 120$'})
# 3
mcq(['PC05', 'PC04'], 4, 'chain', ['divisible by 6 = digit sum multiple of 3 and even', '0 among the digits: split on 0 at the end / 0 elsewhere'],
 r"The number of four-digit numbers with all digits different, formed from the digits $0, 1, 2, 3, 4, 5$, that are divisible by $6$ is",
 ['$48$', '$52$', '$60$', '$96$'], 'B',
 r"1. Digit sum must be a multiple of 3. The sum of all six digits is 15, so the two digits left out must sum to a multiple of 3: $\{0,3\},\{1,2\},\{1,5\},\{2,4\},\{4,5\}$. The digit sets are $\{1,2,4,5\}$ (omit 0,3), $\{0,3,4,5\}$ (omit 1,2), $\{0,2,3,4\}$ (omit 1,5), $\{0,1,3,5\}$ (omit 2,4), $\{0,1,2,3\}$ (omit 4,5). 2. Even last digit, no leading 0: $\{1,2,4,5\}$: last digit 2 or 4, $2\cdot 3!=12$. $\{0,3,4,5\}$: last 0: $3!=6$; last 4: $2\cdot2=4$; total 10. $\{0,2,3,4\}$: last 0: 6; last 2: 4; last 4: 4; total 14. $\{0,1,3,5\}$: last 0: 6. $\{0,1,2,3\}$: last 0: 6; last 2: 4; total 10. 3. Sum $12+10+14+6+10=52$.",
 {'A': 'took half of the 96 multiples of 3 to be even (the even endings are not half here)', 'C': 'did not remove the arrangements that start with 0', 'D': 'counted the multiples of 3 only (forgot "even")'})
# 4
mcq(['PC07'], 3, 'single', ['each digit appears equally often per place', '0 cannot lead: count the leading place separately'],
 r"The sum of all four-digit numbers that can be formed by using each of the digits $0, 2, 4, 6$ exactly once is",
 ['$53328$', '$77328$', '$79992$', '$82656$'], 'B',
 r"1. There are $3\cdot 3!=18$ numbers. 2. Thousands place: each of 2, 4, 6 appears $3!=6$ times: $12\cdot6\cdot1000=72000$. 3. Each lower place: 0 appears 6 times, each of 2, 4, 6 appears $(18-6)/3=4$ times: $12\cdot4\cdot111=5328$. 4. Sum $=77328$. (Check: all 24 strings give $12\cdot6\cdot1111=79992$; strings starting with 0 give $12\cdot2\cdot111=2664$; $79992-2664=77328$.)",
 {'A': 'used 4 occurrences for every place, also the thousands place', 'C': 'did not remove the strings that start with 0', 'D': 'added the strings starting with 0 instead of subtracting them'})
# 5
mcq(['PC11'], 3, 'single', ['choose the repeated digit and the three others, arrange with $5!/2!$', 'remove the numbers starting with 0 (exactly one tenth by symmetry)'],
 r"The number of five-digit numbers in which exactly one digit occurs twice and the remaining three digits are different from it and from each other is",
 ['$45360$', '$50400$', '$90720$', '$100800$'], 'A',
 r"1. Strings of length 5 (0 allowed in front): repeated digit 10 ways, the other three ${}^9C_3=84$, arrangements $\frac{5!}{2!}=60$: $50400$. 2. The digits play symmetric roles, so exactly $\frac{1}{10}$ of these strings start with 0. 3. Answer $\frac{9}{10}\cdot 50400=45360$.",
 {'B': 'did not remove the strings beginning with 0', 'C': 'arranged with $5!$ (did not divide by $2!$ for the repeated digit)', 'D': 'did not divide by $2!$ and did not remove the strings beginning with 0'})
# 6
mcq(['PC12'], 3, 'single', ['for any first four digits, the last digit completes the residue mod 3 in exactly 3 ways'],
 r"The number of five-digit numbers, none of whose digits is $0$, whose sum of digits is divisible by $3$ is",
 ['$6561$', '$19683$', '$30000$', '$59049$'], 'B',
 r"1. Choose the first four digits freely from $1$ to $9$: $9^4$ ways. 2. The digits $1$ to $9$ contain exactly three of each residue mod 3, so whatever the first four digits, exactly 3 choices of the last digit make the sum a multiple of 3. 3. Answer $9^4\cdot3=19683$.",
 {'A': 'took only one choice for the last digit: $9^4$', 'C': 'allowed the digit 0: $90000/3$', 'D': 'ignored the divisibility condition: $9^5$'})
# 7
mcq(['PC13'], 3, 'single', ['strictly increasing digits: choosing the set fixes the number', 'the last digit is the largest chosen digit, so it must be even'],
 r"The number of six-digit even numbers whose digits are strictly increasing from left to right is",
 ['$21$', '$22$', '$84$', '$210$'], 'B',
 r"1. 0 cannot appear (it would have to be the first digit), so the digits form a 6-element subset of $\{1,\ldots,9\}$, and each subset gives exactly one number. 2. The last digit is the largest element; it must be even: 6 or 8 (it is at least 6). 3. Largest 6: the other five from $\{1,\ldots,5\}$: ${}^5C_5=1$; largest 8: ${}^7C_5=21$. Total 22.",
 {'A': 'missed the case where the largest digit is 6', 'C': 'ignored "even": ${}^9C_6$', 'D': 'included 0 among the digits: ${}^{10}C_6$'})
# 8
mcq(['PC10', 'PC08'], 4, 'chain', ['list the digit-count patterns that give the sum', 'each of 1, 2, 3 at least once, then $n!/(a!b!c!)$'],
 r"The number of seven-digit numbers formed by using only the digits $1, 2, 3$, each of them at least once, whose sum of digits is $12$, is",
 ['$105$', '$140$', '$245$', '$266$'], 'C',
 r"1. Let 1, 2, 3 occur $p, q, r$ times: $p+q+r=7$, $p+2q+3r=12$, so $q+2r=5$. 2. With $q, r\ge1$: $(q,r)=(1,2), p=4$ or $(3,1), p=3$. ($r=0$ is not allowed.) 3. Arrangements: $\frac{7!}{4!\,1!\,2!}=105$ and $\frac{7!}{3!\,3!\,1!}=140$. Total $245$.",
 {'A': 'missed the pattern $(p,q,r)=(3,3,1)$', 'B': 'missed the pattern $(p,q,r)=(4,1,2)$', 'D': 'did not require every digit to appear: added the pattern $(2,5,0)$, 21 numbers'})
# 9
mcq(['PC14'], 2, 'single', ['fill the restricted places first, arrange the rest with repeats divided out'],
 r"The number of arrangements of all the letters of the word BANANAS in which the three A's occupy only odd-numbered places is",
 ['$48$', '$96$', '$288$', '$420$'], 'A',
 r"1. The odd places are 1, 3, 5, 7 (four places). Choose 3 of them for the identical A's: ${}^4C_3=4$. 2. The other four places get B, N, N, S: $\frac{4!}{2!}=12$. 3. Total $4\cdot12=48$.",
 {'B': 'did not divide by $2!$ for the two N\'s', 'C': 'treated the three A\'s as different (${}^4P_3$ instead of ${}^4C_3$)', 'D': 'ignored the condition: $\\frac{7!}{3!\\,2!}$'})
# 10
mcq(['PC15'], 2, 'single', ['glue the vowels into one unit; arrange units and the inside, dividing repeats in each'],
 r"The number of arrangements of all the letters of the word PARALLEL in which all the vowels are together is",
 ['$120$', '$180$', '$360$', '$720$'], 'C',
 r"1. Vowels A, A, E form one block: inside $\frac{3!}{2!}=3$ orders. 2. Units: block, P, R, L, L, L: $\frac{6!}{3!}=120$. 3. Total $120\cdot3=360$.",
 {'A': 'forgot to arrange the letters inside the block', 'B': 'divided by $2!$ for the A\'s twice (inside the block and again for the whole word)', 'D': 'took $3!$ inside the block (treated the two A\'s as different)'})
# 11
mcq(['PC24', 'PC18'], 4, 'chain', ['select with C first', 'round table: fix one person, then the gaps force alternation'],
 r"From $6$ boys and $5$ girls, $3$ boys and $3$ girls are chosen and seated around a round table so that no two boys sit next to each other. The number of ways of doing this is",
 ['$2400$', '$4800$', '$7200$', '$14400$'], 'A',
 r"1. Choose: ${}^6C_3\cdot{}^5C_3=20\cdot10=200$. 2. Seat the 3 girls round the table: $(3-1)!=2$. 3. Six seats and no two boys adjacent forces alternation: the 3 boys go into the 3 gaps between girls: $3!=6$. 4. Total $200\cdot2\cdot6=2400$.",
 {'B': 'also multiplied by 2 for "starting with a boy or a girl" (on a circle the rotation already covers it)', 'C': 'did not fix a seat on the circle: $3!\\cdot3!$', 'D': 'arranged in a row: $2\\cdot3!\\cdot3!$ per selection'})
# 12
mcq(['PC19'], 3, 'single', ['count words starting with each smaller unused letter, place by place, then add 1'],
 r"All the words (with or without meaning) formed by using all the letters of the word PLANET are arranged as in a dictionary. The serial number of the word NEPTAL is",
 ['$400$', '$401$', '$407$', '$421$'], 'B',
 r"Letters in order: A, E, L, N, P, T. 1. First letter N: smaller A, E, L: $3\cdot5!=360$. 2. Second E (left A, E, L, P, T): smaller A: $1\cdot4!=24$. 3. Third P (left A, L, P, T): smaller A, L: $2\cdot3!=12$. 4. Fourth T (left A, L, T): smaller A, L: $2\cdot2!=4$. 5. Then A, L: 0. 6. Words before NEPTAL: $400$; serial number $401$.",
 {'A': 'gave the number of words before NEPTAL (forgot to add 1)', 'C': 'at the third place also counted the used letter E as smaller ($3\\cdot3!$)', 'D': 'at every place counted all smaller letters of PLANET, used or not'})
# 13
mcq(['PC21'], 4, 'single', ['split by repetition pattern: all different / one pair / two pairs / three alike / four alike'],
 r"The number of four-letter words (with or without meaning) that can be formed from the letters of the word ASSESSMENT is",
 ['$606$', '$607$', '$626$', '$627$'], 'D',
 r"Letters: S (4), E (2), A, M, N, T: 6 different letters. 1. All different: ${}^6P_4=360$. 2. One pair (S or E) + 2 others from the remaining 5: $2\cdot{}^5C_2\cdot\frac{4!}{2!}=240$. 3. Two pairs S, S, E, E: $\frac{4!}{2!2!}=6$. 4. Three S + one other (5 choices): $5\cdot4=20$. 5. SSSS: 1. Total $627$.",
 {'A': 'stopped at patterns with at most two equal letters (missed three-alike and four-alike)', 'B': 'missed the three-alike pattern (S, S, S, x)', 'C': 'missed the word SSSS'})
# 14
mcq(['PC22', 'PC23'], 4, 'chain', ['"at least" = list exact compositions and add', 'two who refuse together: subtract the selections with both, inside each case'],
 r"A committee of $5$ is to be chosen from $6$ men and $5$ women so that it has at least $2$ women and at least $1$ man. Two particular women refuse to serve together. The number of such committees is",
 ['$285$', '$296$', '$297$', '$380$'], 'C',
 r"1. Women $k=2,3,4$ (men $3,2,1$). 2. Women choices without both W1, W2: ${}^5C_k-{}^3C_{k-2}$: $k=2$: $10-1=9$; $k=3$: $10-3=7$; $k=4$: $5-3=2$. 3. Total $9\cdot20+7\cdot15+2\cdot6=180+105+12=297$.",
 {'A': 'missed the case of 4 women and 1 man', 'B': 'subtracted all ${}^9C_3=84$ selections containing both W1 and W2 from 380, including the one (W1, W2 and 3 women) that the "at least 1 man" rule had already excluded', 'D': 'ignored the refusal'})
# 15
mcq(['PC02'], 3, 'single', ['a sum condition on entries becomes cases of entry patterns, each a multiset placement'],
 r"The number of $3\times3$ matrices with every entry from $\{0,1,2\}$ and the sum of all entries equal to $4$ is",
 ['$162$', '$378$', '$414$', '$666$'], 'C',
 r"Non-zero entries can be: 1. four 1's: ${}^9C_4=126$; 2. one 2 and two 1's: $9\cdot{}^8C_2=252$; 3. two 2's: ${}^9C_2=36$. Total $414$.",
 {'A': 'missed the pattern 2, 1, 1', 'B': 'missed the pattern 2, 2', 'D': 'placed the two 1\'s in order ($9\\cdot8\\cdot7$ for the 2, 1, 1 pattern)'})
# 16
mcq(['PC25'], 3, 'single', ['$C(n,3)$ minus $C(k,3)$ for every line; each vertex lies on two lines'],
 r"On the sides of a square $ABCD$ the following points are marked: the four vertices, and $2, 3, 4, 5$ further points in the interiors of $AB, BC, CD, DA$ respectively. The number of triangles whose vertices are three of these $18$ points is",
 ['$349$', '$747$', '$801$', '$816$'], 'B',
 r"1. All triples: ${}^{18}C_3=816$. 2. Collinear points per side, vertices included: $AB$: 4, $BC$: 5, $CD$: 6, $DA$: 7. 3. Remove ${}^4C_3+{}^5C_3+{}^6C_3+{}^7C_3=4+10+20+35=69$. 4. Answer $747$.",
 {'A': 'left out the four vertices (used only the 14 interior points)', 'C': 'counted the collinear triples without the vertices on each side', 'D': 'did not remove collinear triples'})
# 17
mcq(['PC26', 'PC27'], 3, 'chain', ['diagonals $n(n-3)/2$ give $n$', 'triangles with no polygon side: $n(n-4)(n-5)/6$'],
 r"A convex polygon has $44$ diagonals. The number of triangles whose vertices are vertices of this polygon and none of whose sides is a side of the polygon is",
 ['$66$', '$77$', '$88$', '$165$'], 'B',
 r"1. $\frac{n(n-3)}{2}=44\Rightarrow n=11$. 2. All triangles ${}^{11}C_3=165$. 3. Exactly one side common: $n(n-4)=77$; two sides common: $n=11$. 4. Answer $165-77-11=77$ $\big(=\frac{11\cdot7\cdot6}{6}\big)$.",
 {'A': 'removed $n(n-2)$ triangles with a side, so the two-side triangles were removed twice', 'C': 'removed only the triangles with exactly one common side', 'D': 'ignored the condition: ${}^{11}C_3$'})
# 18
mcq(['PC28a'], 3, 'single', ['ratio of neighbouring $^nC_r$: $\\frac{n-r+1}{r}$', 'Pascal: $^nC_r+{}^nC_{r+1}={}^{n+1}C_{r+1}$'],
 r"If ${}^{n}C_{r-1} : {}^{n}C_{r} : {}^{n}C_{r+1} = 1 : 3 : 6$, then ${}^{n}C_{r} + {}^{n}C_{r+1}$ is equal to",
 ['$220$', '$330$', '$495$', '$715$'], 'C',
 r"1. $\frac{{}^nC_r}{{}^nC_{r-1}}=\frac{n-r+1}{r}=3\Rightarrow n+1=4r$. 2. $\frac{{}^nC_{r+1}}{{}^nC_r}=\frac{n-r}{r+1}=2\Rightarrow n=3r+2$. 3. So $r=3, n=11$ (check: $55:165:330=1:3:6$). 4. ${}^{11}C_3+{}^{11}C_4={}^{12}C_4=495$.",
 {'A': 'Pascal with the wrong lower index: ${}^{12}C_3$', 'B': 'gave ${}^{n}C_{r+1}$ only, not the sum', 'D': 'took $n=12$ from $n+1=4r$, then ${}^{13}C_4$'})
# 19
mcq(['PC32', 'PC33'], 4, 'chain', ['list the size patterns allowed by the caps', 'equal group sizes: no extra $3!$ for the pattern (3,3,3); unequal (4,3,2): times $3!$ for the hostels'],
 r"Nine students are to be sent to three different hostels $H_1, H_2, H_3$ so that each hostel gets at least $2$ and at most $4$ of them. The number of ways of doing this is",
 ['$2940$', '$7840$', '$9240$', '$17640$'], 'C',
 r"1. Allowed sizes: $\{4,3,2\}$ and $\{3,3,3\}$. 2. $\{4,3,2\}$: $\frac{9!}{4!3!2!}=1260$ ways to form the groups with sizes given to $H_1,H_2,H_3$ in a fixed order, times $3!$ orders of the sizes: $7560$. 3. $\{3,3,3\}$: $\frac{9!}{(3!)^3}=1680$ (hostels named, no further factor). 4. Total $9240$.",
 {'A': 'did not multiply the $\\{4,3,2\\}$ case by $3!$ for which hostel gets which size', 'B': 'divided the $\\{3,3,3\\}$ case by $3!$ as if the hostels were identical', 'D': 'multiplied the $\\{3,3,3\\}$ case by $3!$ as well'})
# 20
mcq(['PC34'], 3, 'single', ['identical objects into identical boxes = partitions of the number'],
 r"The number of ways of putting $10$ identical balls into $4$ identical boxes so that every box gets at least $1$ and at most $4$ balls is",
 ['$5$', '$9$', '$44$', '$84$'], 'A',
 r"Partitions of 10 into exactly 4 parts, each at most 4: $4+4+1+1,\ 4+3+2+1,\ 4+2+2+2,\ 3+3+3+1,\ 3+3+2+2$. Answer 5.",
 {'B': 'ignored the cap of 4 balls per box (all partitions of 10 into 4 parts)', 'C': 'treated the boxes as different (solutions of $x_1+\\cdots+x_4=10$, $1\\le x_i\\le4$)', 'D': 'treated the boxes as different and ignored the cap: ${}^9C_3$'})
# 21
mcq(['PC35'], 3, 'single', ['choose the correct ones, derange the rest'],
 r"Six letters are put at random into six envelopes addressed to them, one letter in each envelope. The number of ways in which exactly two letters go into their correct envelopes is",
 ['$135$', '$265$', '$345$', '$360$'], 'A',
 r"1. Choose the two correct letters: ${}^6C_2=15$. 2. The other four must all be wrong: $D_4=4!\left(1-1+\frac12-\frac16+\frac1{24}\right)=9$. 3. Answer $15\cdot9=135$.",
 {'B': 'counted the ways with no letter correct, $D_6$', 'C': 'used $4!-1$ for "the other four not all correct"', 'D': 'did not restrict the other four: $15\\cdot4!$'})
# 22
mcq(['PC39', 'PC38'], 4, 'chain', ['ordered factorisation: share each prime\'s exponent among $a,b,c$ by stars and bars', 'a perfect square: only even exponents for $a$'],
 r"The number of ordered triples $(a, b, c)$ of positive integers with $abc = 2160$ in which $a$ is a perfect square is",
 ['$108$', '$162$', '$180$', '$450$'], 'A',
 r"$2160=2^4\cdot3^3\cdot5$. 1. Prime 2: $a$ gets 0, 2 or 4, then $b, c$ share the rest: $5+3+1=9$. 2. Prime 3: $a$ gets 0 or 2: $4+2=6$. 3. Prime 5: $a$ gets 0: $2$. 4. Answer $9\cdot6\cdot2=108$.",
 {'B': 'let $a$ take the factor 5 as well', 'C': 'did not restrict the exponent of 3 in $a$', 'D': 'ignored the square condition: ${}^6C_2\\cdot{}^5C_2\\cdot3$'})
# 23
mcq(['PC40', 'PC41'], 3, 'chain', ['Legendre: sum of $[n/p^k]$', 'composite base: the scarcest prime power decides'],
 r"The largest natural number $n$ for which $72^{n}$ divides $60!$ is",
 ['$10$', '$14$', '$18$', '$28$'], 'B',
 r"$72=2^3\cdot3^2$. 1. Power of 2 in $60!$: $30+15+7+3+1=56$, so at most $\lfloor56/3\rfloor=18$. 2. Power of 3: $20+6+2=28$, so at most $\lfloor28/2\rfloor=14$. 3. $n=\min(18,14)=14$.",
 {'A': 'stopped Legendre at $[60/p]$: $30/3$ and $20/2$', 'C': 'used only the prime 2', 'D': 'did not divide the power of 3 by 2'})
# 24
mcq(['PC43'], 3, 'single', ['the last game is won by the series winner; arrange only the games before it'],
 r"Two players $P$ and $Q$ play a series of games; the first to win $4$ games wins the series, and no game is drawn. The number of different game-by-game results in which the series lasts at least $6$ games is",
 ['$20$', '$30$', '$40$', '$60$'], 'D',
 r"1. The winner wins the last game. 2. 6 games, winner $P$: among the first 5, $P$ wins 3: ${}^5C_3=10$. 7 games: ${}^6C_3=20$. 3. Either player can win: $2(10+20)=60$.",
 {'A': 'counted only the series of exactly 6 games', 'B': 'counted only the series that $P$ wins', 'C': 'counted only the series of exactly 7 games'})
# 25
mcq(['PC44'], 3, 'single', ['$(mn)!/((m!)^n)$ and $(mn)!/((m!)^n n!)$ count group divisions, so they are integers'],
 r"Which one of the following numbers is NOT an integer?",
 [r'$\dfrac{15!}{(3!)^5\,5!}$', r'$\dfrac{16!}{(4!)^4}$', r'$\dfrac{12!}{(2!)^6}$', r'$\dfrac{12!}{(4!)^4}$'], 'D',
 r"1. (A) counts the ways to split 15 objects into 5 unnamed groups of 3: an integer. 2. (B) and (C) are multinomial coefficients (16 into four named groups of 4; 12 into six named pairs): integers. 3. (D): four groups of 4 need 16 objects; directly $12!/(4!)^4 = 479001600/331776 = 1443.75$, not an integer.",
 {'A': 'thought the extra $5!$ (unnamed groups) spoils divisibility', 'B': 'thought a large power of $4!$ cannot divide $16!$ (it is a multinomial coefficient)', 'C': 'thought $2^6$ dividing $12!$ is doubtful (it is a multinomial coefficient)'})
# 26
num(['PC06b'], 4, 'single', ['divisibility by 11: (sum in odd places) - (sum in even places) is a multiple of 11'],
 r"The number of seven-digit numbers formed by using each of the digits $0, 1, 2, 3, 4, 5, 6$ exactly once that are divisible by $11$ is ______.",
 288,
 r"1. Places 1, 3, 5, 7 (sum $S_o$) and 2, 4, 6 (sum $S_e$); $S_o+S_e=21$ is odd, so $S_o-S_e=\pm11$. 2. $S_o=16, S_e=5$: three digits with sum 5: $\{0,1,4\},\{0,2,3\}$. $S_o=5$ needs four digits with sum 5: impossible (least is $0+1+2+3=6$). 3. In both sets 0 sits in an even place, so no number starts with 0. 4. Count $2\cdot3!\cdot4!=288$.",
 [(216, 'removed "leading zero" cases that cannot occur'), (144, 'found only one of the two sets for the even places'), (576, 'also counted $S_o-S_e=-11$ as if possible')])
# 27
num(['PC16', 'PC17'], 4, 'chain', ['total minus "all three together" (glue)', 'minus "no two together" (gaps)'],
 r"The number of arrangements of the letters of the word SOLDIER in which exactly two of the three vowels are next to each other (that is, the vowels are neither all together nor all separated) is ______.",
 2880,
 r"1. Total $7!=5040$. 2. All three vowels together: $5!\cdot3!=720$. 3. No two vowels together: arrange S, L, D, R: $4!$; choose 3 of 5 gaps in order: ${}^5P_3=60$; $1440$. 4. Exactly two together $=5040-720-1440=2880$.",
 [(4320, 'removed only the "all together" arrangements'), (3600, 'removed only the "no two together" arrangements'), (1440, 'gave the "no two together" count')])
# 28
num(['PC20'], 4, 'single', ['rank with repeated letters: each block divided by the factorials of the letters left'],
 r"All the words (with or without meaning) formed by using all the letters of the word TOMATO are arranged as in a dictionary. The serial number of the word TOMATO is ______.",
 152,
 r"Letters A, M, O, O, T, T. 1. First letter A or M: each $\frac{5!}{2!2!}=30$; first O: $\frac{5!}{2!}=60$; sum 120. 2. T fixed, second letter A or M (left A, M, O, O, T): each $\frac{4!}{2!}=12$; 24. 3. TO fixed, third letter A (left A, M, O, T): $3!=6$. 4. TOM, then A: 0. 5. TOMA, fifth letter O before T: 1. 6. Before TOMATO: $120+24+6+1=151$; serial number $152$.",
 [(151, 'forgot to add 1'), (122, 'divided the O-block by $2!\\,2!$ though one O was already used'), (416, 'never divided by repeats')])
# 29
num(['PC29', 'PC31'], 4, 'chain', ['positive solutions by stars and bars: ${}^{23}C_2$', 'distinct values: remove two-equal and all-equal, then divide by $3!$'],
 r"The number of sets $\{x, y, z\}$ of three distinct positive integers with $x + y + z = 24$ is ______.",
 37,
 r"1. Ordered positive solutions: ${}^{23}C_2=253$. 2. All equal: $(8,8,8)$, 1. Exactly two equal: $2a+b=24$, $a=1..11$, $a\ne8$: 10 values, 3 positions: 30. 3. All distinct ordered: $253-30-1=222$. 4. Sets: $222/3!=37$.",
 [(222, 'did not divide by $3!$ (counted ordered triples)'), (48, 'allowed 0 (non-negative integers)')])
# 30
num(['PC30', 'PC09'], 4, 'chain', ['fix the variable with coefficient 2, count the rest', 'digit caps: $1\\le a\\le9$, $0\\le b\\le9$'],
 r"The number of three-digit numbers $\overline{abc}$ (hundreds digit $a$, tens digit $b$, units digit $c$) such that $a + b + 2c = 14$ is ______.",
 41,
 r"For each $c$, count $a+b=14-2c$ with $1\le a\le9$, $0\le b\le9$: $c=0$: $a+b=14$: $a=5..9$: 5. $c=1$: 12: $a=3..9$: 7. $c=2$: 10: $a=1..9$: 9. $c=3$: 8: $a=1..8$: 8. $c=4$: 6: 6. $c=5$: 4: 4. $c=6$: 2: 2. $c=7$: 0: none. Total $5+7+9+8+6+4+2=41$.",
 [(56, 'ignored the cap 9 on $a$ and $b$'), (46, 'allowed $a=0$')])
# 31
num(['PC37', 'PC36'], 4, 'chain', ['$\\gcd(n,60)=4$: $n=4m$ with $\\gcd(m,15)=1$', 'count $m$ coprime to 15 by inclusion-exclusion'],
 r"The number of three-digit natural numbers $n$ for which $\gcd(n, 60) = 4$ is ______.",
 120,
 r"1. $60=4\cdot15$; $\gcd(4m,60)=4\gcd(m,15)$, so $n=4m$ with $\gcd(m,15)=1$ ($m$ may be even: $\gcd(8,60)=4$). 2. $100\le4m\le999\Rightarrow25\le m\le249$. 3. Coprime to 15 in $1..249$: $249-83-49+16=133$; in $1..24$: $24-8-4+1=13$. 4. Answer $133-13=120$.",
 [(133, 'counted from $m=1$ (included $n<100$)'), (59, 'took $m$ odd only (thought $8\\mid n$ would make the gcd 8)')])
# 32
num(['PC42'], 4, 'single', ['complement: product not divisible by 4 = no even element, or exactly one even element that is $2\\times$odd'],
 r"Let $S = \{1, 2, 3, \ldots, 10\}$. The number of subsets of $S$ for which the product of all the elements is divisible by $4$ is ______.",
 896,
 r"1. Total subsets $2^{10}=1024$ (the empty set has product 1, not divisible by 4). 2. Not divisible by 4: no even element: subsets of $\{1,3,5,7,9\}$: 32; exactly one even element and it is 2, 6 or 10: $3\cdot32=96$. 3. Answer $1024-128=896$.",
 [(992, 'removed only the subsets with no even element'), (832, 'removed every subset with exactly one even element (4 and 8 alone already give a multiple of 4)'), (895, 'also removed the empty set a second time')])
# 33
num(['PC45'], 4, 'single', ['count by residues mod 5: $b$ is almost uniform, the two extra $b$ residues need matching $a$'],
 r"The number of ordered pairs $(a, b)$ with $a \in \{3, 6, 9, \ldots, 99\}$ and $b \in \{1, 2, 3, \ldots, 42\}$ such that $a + b$ is divisible by $5$ is ______.",
 278,
 r"1. $b$: residues 1 and 2 (mod 5) occur 9 times, residues 0, 3, 4 occur 8 times. 2. For each $a$ there are 8 good $b$, plus 1 more if $-a\equiv1$ or $2$, i.e. $a\equiv4$ or $3 \pmod 5$. 3. $a=3k$, $k=1..33$: $a\equiv3$ when $k\equiv1$: 7 values; $a\equiv4$ when $k\equiv3$: 7 values. 4. Total $33\cdot8+7+7=278$.",
 [(264, 'treated $b$ as uniform mod 5 ($33\\cdot8$)'), (277, 'estimated $33\\cdot42/5$ and rounded down')])

# ---- round 2: the 13 types from gap_review.md ----
mcq(['PCM1'], 3, 'single', ['identical kind with p objects gives p+1 choices; distinct ones 2 each'],
 r"A basket has $4$ identical mangoes, $3$ identical apples and $5$ different oranges. The number of ways of choosing some fruits from the basket so that at least one mango is chosen is",
 ['$96$', '$384$', '$511$', '$512$'], 'D',
 r"1. Mangoes: 1, 2, 3 or 4 of them: 4 ways. 2. Apples: 0 to 3: 4 ways. 3. Oranges (different): each in or out: $2^5=32$. 4. Total $4\cdot4\cdot32=512$ (at least one mango already makes the selection non-empty).",
 {'A': 'treated the 5 different oranges as identical (6 choices)', 'B': 'gave the apples only 3 choices (forgot "no apple")', 'C': 'subtracted 1 for the empty selection, which the mango condition already excludes'})
num(['PCM2'], 4, 'single', ['games among a group of $g$ = ${}^gC_2$; between two groups = product', 'form and solve the equation in $m$'],
 r"In a chess tournament every participant plays every other participant exactly once. Each participant is a boy or a girl. Exactly $3$ games were played between two girls, and the number of games played between two boys exceeds the number of games played between a boy and a girl by $60$. The total number of games played in the tournament is ______.",
 153,
 r"1. ${}^gC_2=3\Rightarrow g=3$ girls. 2. With $m$ boys: ${}^mC_2-3m=60\Rightarrow m^2-7m-120=0\Rightarrow m=15$. 3. Participants $18$; games ${}^{18}C_2=153$.",
 [(18, 'gave the number of participants'), (306, 'counted every game twice ($18\\cdot17$)'), (105, 'gave only the boy-boy games')])
num(['PCM3', 'PCM4'], 4, 'chain', ['onto count by inclusion-exclusion: $3^6-3\\cdot2^6+3$', 'identical bags: divide by $3!$'],
 r"Six different gifts are to be packed into three identical bags so that no bag is empty. The number of ways of doing this is ______.",
 90,
 r"1. Bags labelled, none empty: $3^6-{}^3C_1 2^6+{}^3C_2 1^6=729-192+3=540$. 2. The bags are identical and every bag is non-empty, so each packing was counted $3!$ times: $540/6=90$. (Check by patterns: $\{4,1,1\}$: 15, $\{3,2,1\}$: 60, $\{2,2,2\}$: 15; total 90.)",
 [(540, 'treated the bags as different'), (3, 'counted only the size patterns')])
mcq(['PCM5'], 3, 'single', ['with repetition every fixed prefix leaves $5^{k}$ numbers'],
 r"All four-digit numbers whose digits are taken from $\{1, 3, 5, 7, 9\}$ (repetition allowed) are written in increasing order. The serial number of $7351$ in this list is",
 ['$215$', '$410$', '$411$', '$416$'], 'C',
 r"Numbers before 7351: 1. first digit 1, 3 or 5: $3\cdot5^3=375$. 2. 7 then second digit 1: $5^2=25$. 3. 73 then third digit 1 or 3: $2\cdot5=10$. 4. 735 then fourth digit below 1: 0. 5. $375+25+10=410$ numbers come before, so the serial number is 411.",
 {'A': 'counted from the largest number (decreasing order)', 'B': 'forgot to add 1 for the number itself', 'D': 'at the third place counted the digits up to 5 instead of below 5'})
num(['PCM6'], 4, 'single', ['inclusion-exclusion on two blocks; the blocks overlap, so "both" means the single block BADE'],
 r"The number of arrangements of the seven letters $A, B, C, D, E, F, G$ in a row in which neither the string BAD nor the string ADE appears (as consecutive letters in this order) is ______.",
 4824,
 r"1. Total $7!=5040$. 2. BAD as a block: $5!=120$; ADE as a block: $120$. 3. Both: they share A, D, so both appear only as BADE: $4!=24$. 4. Neither $=5040-120-120+24=4824$.",
 [(4800, 'did not add back the arrangements with both strings'), (4776, 'subtracted the "both" arrangements instead of adding them'), (4848, 'counted BADE twice ($2\\cdot4!$)')])
mcq(['PCM7'], 3, 'single', ['no two consecutive: put the gaps in first, ${}^{n-r+1}C_r$'],
 r"The number of ways of choosing $4$ numbers from $1, 2, 3, \ldots, 14$ so that no two of the chosen numbers are consecutive integers is",
 ['$143$', '$210$', '$330$', '$495$'], 'C',
 r"1. Write the chosen numbers $a<b<c<d$ with gaps of at least 2; put $b'=b-1, c'=c-2, d'=d-3$. 2. Then $a<b'<c'<d'$ is any 4-subset of $\{1,\ldots,11\}$. 3. Answer ${}^{11}C_4=330$.",
 {'A': 'subtracted the selections with an adjacent pair only once: ${}^{14}C_4-13\\cdot{}^{12}C_2$', 'B': 'used ${}^{n-r}C_r={}^{10}C_4$', 'D': 'used ${}^{n-r+2}C_r={}^{12}C_4$'})
mcq(['PCM8'], 3, 'single', ['start from ${}^{n}C_2$; parallel pairs give no point; a concurrent bunch gives one point'],
 r"Fifteen lines are drawn in a plane. Five of them are parallel to one another, four others pass through one common point $P$, and apart from this no two lines are parallel and no three lines pass through one point. The number of points of intersection of these lines is",
 ['$90$', '$95$', '$100$', '$105$'], 'A',
 r"1. If no two were parallel and no three concurrent: ${}^{15}C_2=105$. 2. The 5 parallel lines lose ${}^5C_2=10$ points. 3. The 4 concurrent lines give 1 point instead of ${}^4C_2=6$: lose 5. 4. $105-10-5=90$.",
 {'B': 'forgot that the 4 concurrent lines meet in a single point', 'C': 'forgot the parallel lines', 'D': 'ignored both conditions'})
num(['PCM9'], 2, 'single', ['strict inequality to an equation with a slack variable'],
 r"The number of ordered triples $(x, y, z)$ of positive integers with $x + y + z < 15$ is ______.",
 364,
 r"1. $x+y+z\le14$; put $x=1+x', y=1+y', z=1+z'$ and a slack $w\ge0$: $x'+y'+z'+w=11$. 2. Non-negative solutions ${}^{14}C_3=364$.",
 [(455, 'read the condition as $x+y+z\\le15$'), (78, 'counted only $x+y+z=14$'), (680, 'allowed zero values')])
mcq(['PC28b', 'PC28d'], 3, 'chain', ['hockey stick: $\\sum_{k=4}^{17}{}^kC_4={}^{18}C_5$', 'greatest ${}^{18}C_r$ at $r=9$'],
 r"If ${}^{4}C_{4} + {}^{5}C_{4} + {}^{6}C_{4} + \cdots + {}^{17}C_{4} = {}^{m}C_{5}$, then the greatest value of ${}^{m}C_{r}$, $0 \le r \le m$, is",
 ['$8568$', '$24310$', '$43758$', '$48620$'], 'D',
 r"1. Repeated Pascal (${}^4C_4={}^5C_5$, then ${}^5C_5+{}^5C_4={}^6C_5$, ...): the sum is ${}^{18}C_5$, so $m=18$. 2. $m$ even: the greatest is ${}^{18}C_9=48620$.",
 {'A': 'gave the sum ${}^{18}C_5$ instead of the greatest coefficient', 'B': 'took $m=17$ (the last upper index), then ${}^{17}C_8$', 'C': 'took $r=8$: ${}^{18}C_8$'})
mcq(['PC28c'], 4, 'single', ['telescoping: $(r^2+1)\\,r!=r\\,(r+1)!-(r-1)\\,r!$'],
 r"The value of $\displaystyle\sum_{r=1}^{15} (r^{2}+1)\cdot r!$ is",
 [r'$14\cdot 15!$', r'$16!-1$', r'$15\cdot 16!-1$', r'$15\cdot 16!$'], 'D',
 r"1. $r(r+1)!-(r-1)r!=r!\,[r(r+1)-(r-1)]=(r^2+1)\,r!$. 2. Summing from $r=1$ to $15$ the terms cancel: $15\cdot16!-0\cdot1!=15\cdot16!$. (Check $n=2$: $2+10=12=2\cdot3!$.)",
 {'A': 'stopped one term early (the sum up to $r=14$)', 'B': 'used $\\sum r\\cdot r!=(n+1)!-1$ as if the term were $r\\cdot r!$', 'C': 'carried the $-1$ from the $r\\cdot r!$ formula'})
mcq(['PC06a'], 3, 'single', ['divisible by 25: the last two digits are 00, 25, 50 or 75', '0 cannot lead in the 25 and 75 cases'],
 r"The number of four-digit numbers with all digits different, formed from the digits $0, 1, 2, 5, 7, 8$, that are divisible by $25$ is",
 ['$18$', '$30$', '$36$', '$108$'], 'B',
 r"1. Possible endings: 25, 50, 75 (00 needs two 0s). 2. Ending 50: first two digits from $\{1,2,7,8\}$: ${}^4P_2=12$. 3. Ending 25: left $\{0,1,7,8\}$, first digit not 0: $3\cdot3=9$; ending 75: likewise 9. 4. Total 30.",
 {'A': 'missed the ending 50', 'C': 'allowed 0 as the first digit in the endings 25 and 75', 'D': 'used the rule for 5 (last digit 0 or 5)'})

# ---- round 3: 4 chains split (most important types get their own question) + PCM10, PCM11 ----
Q[:] = [q for q in Q if q['type_ids'] not in (['PC05', 'PC04'], ['PC24', 'PC18'], ['PC22', 'PC23'], ['PC16', 'PC17'])]
num(['PC05'], 4, 'single', ['digit sum: choose which 3 digits to leave out (sum of the left-out digits a multiple of 3)', 'count left-out triples by residues mod 3'],
 r"The number of five-digit numbers with all digits different, formed from the digits $1, 2, 3, 4, 5, 6, 7, 8$, that are divisible by $3$ is ______.",
 2400,
 r"1. $1+2+\cdots+8=36$ is a multiple of 3, so the 3 digits left out must have a sum that is a multiple of 3. 2. Residues: 0: $\{3,6\}$, 1: $\{1,4,7\}$, 2: $\{2,5,8\}$. Left-out triples: $(1,1,1)$: 1; $(2,2,2)$: 1; one of each residue: $2\cdot3\cdot3=18$; total 20 digit sets. 3. Each set of 5 digits gives $5!=120$ numbers: $20\cdot120=2400$.",
 [(2240, 'took one third of all ${}^8P_5=6720$ numbers'), (2160, 'counted only the left-out triples with one digit of each residue'), (20, 'gave the number of digit sets, not numbers')])
mcq(['PC04'], 3, 'single', ['0 can end the number but cannot lead: split "ends in 0" from "ends in 2, 4, 6"'],
 r"The number of four-digit even numbers with all digits different that can be formed from the digits $0, 1, 2, 3, 4, 5, 6$ is",
 ['$120$', '$300$', '$400$', '$420$'], 'D',
 r"1. Last digit 0: the other three places ${}^6P_3=120$. 2. Last digit 2, 4 or 6: first digit from the 5 left that are not 0: 5 ways, then $5\cdot4$ for the middle: $3\cdot100=300$. 3. Total $420$.",
 {'A': 'counted only the numbers ending in 0', 'B': 'forgot that 0 itself is an even ending', 'C': 'used the "first digit not 0" correction for the ending 0 too ($4\\cdot5\\cdot5\\cdot4$)'})
mcq(['PC24'], 4, 'single', ['select the letters first with C', 'then arrange with the position rule: ends ordered, middle free'],
 r"Five-letter words with all letters different are formed by choosing $3$ consonants from $B, C, D, F, G$ and $2$ vowels from $A, E, I, O$. The number of such words that begin and end with a consonant is",
 ['$360$', '$1080$', '$2160$', '$7200$'], 'C',
 r"1. Choose letters: ${}^5C_3\cdot{}^4C_2=10\cdot6=60$. 2. The two ends get 2 of the 3 chosen consonants in order: $3\cdot2=6$. 3. The middle three letters (one consonant, two vowels) in any order: $3!=6$. 4. Total $60\cdot36=2160$.",
 {'A': 'forgot to arrange the middle three letters', 'B': 'chose the two end consonants without ordering them', 'D': 'ignored the position rule: $60\\cdot5!$'})
mcq(['PC18'], 4, 'single', ['round table: $(n-1)!$ with a glued pair', 'not together = total minus together (both inside the circle count)'],
 r"Eight persons, among them $A, B, C, D$, sit around a round table. The number of arrangements in which $C$ and $D$ sit next to each other but $A$ and $B$ do not is",
 ['$960$', '$1200$', '$1440$', '$7200$'], 'A',
 r"1. Glue $C, D$: 7 units round a table: $6!\cdot2=1440$. 2. Of these, $A, B$ also together: 6 units: $5!\cdot2\cdot2=480$. 3. Answer $1440-480=960$.",
 {'B': 'forgot the factor 2 for the order of $A, B$ when subtracting', 'C': 'forgot to remove the arrangements with $A, B$ together', 'D': 'treated it as a row: $7!\\cdot2-6!\\cdot4$'})
mcq(['PC22'], 4, 'single', ['"at least" conditions: list every exact composition and add'],
 r"A team of $6$ is to be chosen from $5$ seniors, $6$ juniors and $3$ freshers (all different persons) so that it has at least $2$ seniors and at least $2$ juniors. The number of such teams is",
 ['$1500$', '$1850$', '$1925$', '$6750$'], 'C',
 r"Compositions (seniors, juniors, freshers): $(2,2,2)$: $10\cdot15\cdot3=450$; $(2,3,1)$: $10\cdot20\cdot3=600$; $(2,4,0)$: $10\cdot15=150$; $(3,2,1)$: $10\cdot15\cdot3=450$; $(3,3,0)$: $10\cdot20=200$; $(4,2,0)$: $5\cdot15=75$. Total $1925$.",
 {'A': 'missed the compositions with no fresher', 'B': 'missed the composition with 4 seniors', 'D': 'chose 2 seniors and 2 juniors first, then any 2 of the remaining 10 (overcounts)'})
mcq(['PC23'], 3, 'single', ['one person excluded: shrink the pool', '"at least one of A, B": complement of "neither"'],
 r"A team of $5$ is to be chosen from $12$ players, among them $A$, $B$ and $C$. The team must contain at least one of $A$ and $B$, and $C$ must not be in it. The number of such teams is",
 ['$336$', '$420$', '$462$', '$792$'], 'A',
 r"1. Leave $C$ out: 11 players, ${}^{11}C_5=462$ teams. 2. Teams with neither $A$ nor $B$: ${}^9C_5=126$. 3. Answer $462-126=336$.",
 {'B': 'took one of $A, B$ first, then any 4 of the other 10 ($2\\cdot{}^{10}C_4$, counts teams with both twice)', 'C': 'ignored "at least one of $A$ and $B$"', 'D': 'ignored both conditions: ${}^{12}C_5$'})
mcq(['PC16'], 4, 'single', ['"not all together" = total minus "all together" (not the gap method)', 'divide by the repeats in both counts'],
 r"The number of arrangements of all the letters of the word COOKBOOK in which the four O's are not all together is",
 ['$60$', '$720$', '$780$', '$840$'], 'C',
 r"1. Total: $\frac{8!}{4!\,2!}=840$. 2. All four O's together: one block with C, K, K, B: $\frac{5!}{2!}=60$. 3. Answer $840-60=780$.",
 {'A': 'used the gap method ("no two O\'s together") instead of "not all together"', 'B': 'did not divide by $2!$ for the K\'s in the "all together" count', 'D': 'ignored the condition'})
num(['PC17'], 4, 'single', ['gap method: arrange the boys, put the girls into gaps', 'end seats taken by boys: only the inner gaps are allowed'],
 r"Five boys and three girls (all different) sit in a row of $8$ seats. The number of arrangements in which no two girls sit next to each other and both end seats are occupied by boys is ______.",
 2880,
 r"1. Arrange the boys: $5!=120$. 2. The ends must be boys, so the girls may use only the 4 gaps between boys: ${}^4P_3=24$. 3. Total $120\cdot24=2880$.",
 [(14400, 'used all 6 gaps (ignored the end-seat rule)'), (480, 'did not arrange the girls (${}^4C_3$)'), (24, 'did not arrange the boys')])
mcq(['PCM10'], 3, 'single', ['a rectangle = 2 vertical lines and 2 horizontal lines', 'squares of side $k$ on an $m\\times n$ board: $(m-k+1)(n-k+1)$'],
 r"A board is divided into $5 \times 7$ unit squares by its grid lines ($5$ rows and $7$ columns). The number of rectangles formed by the grid lines that are not squares is",
 ['$85$', '$125$', '$210$', '$335$'], 'D',
 r"1. Rectangles: 6 horizontal and 8 vertical lines: ${}^6C_2\cdot{}^8C_2=15\cdot28=420$. 2. Squares: $5\cdot7+4\cdot6+3\cdot5+2\cdot4+1\cdot3=85$. 3. Answer $420-85=335$.",
 {'A': 'gave the number of squares', 'B': 'chose lines as ${}^5C_2\\cdot{}^7C_2$ (rows and columns instead of lines), then removed the squares', 'C': 'chose ${}^5C_2\\cdot{}^7C_2$ and forgot to remove the squares'})
mcq(['PCM11'], 2, 'single', ['necklace: $(n-1)!/2$, a flip gives the same necklace', 'glue the two beads'],
 r"Eight different beads are strung on a necklace. The number of necklaces in which two particular beads are next to each other is",
 ['$720$', '$1440$', '$2520$', '$5040$'], 'A',
 r"1. Glue the two beads: 7 units on a necklace: $\frac{(7-1)!}{2}=360$. 2. The two beads in either order: $\times2$. 3. Answer $720$.",
 {'B': 'did not divide by 2 for the flip (round-table count)', 'C': 'ignored the condition: $\\frac{7!}{2}$', 'D': 'ignored the condition and the flip: $7!$'})

hdr = dict(title='JEE Main Chapter Test: Permutations and Combinations', section='JEE Main', **{'class': '11'}, subject='Mathematics',
           chapter='Permutations and Combinations', exam_target='jee_main', duration_minutes=180,
           marks=dict(correct=4, wrong=-1, blank=0), author='claude', date='2026-11-17',
           note='50 new questions covering 60 types (types.json), each type once; numerical answers are integers, wrong = -1.')
ORDER = ['PC01','PC03','PC04','PC06a','PC07','PC11','PC12','PCM5','PC13','PC10','PC14','PC15','PC16','PC24','PC18','PCM11','PC19','PC21','PCM1','PC22','PC23','PCM7','PC02','PC25','PCM8','PCM10','PC26','PC28a','PC28b','PC28c','PC32','PC34','PC35','PC39','PC40','PC43','PC44',
         'PC05','PC06b','PC17','PC20','PCM6','PC29','PC30','PCM9','PCM3','PCM2','PC37','PC42','PC45']
assert sorted(ORDER) == sorted(q['type_ids'][0] for q in Q)
Q.sort(key=lambda q: ORDER.index(q['type_ids'][0]))
assert all(q['kind'] == 'mcq' for q in Q[:37]) and all(q['kind'] == 'numerical' for q in Q[37:])
for i, q in enumerate(Q, 1):
    q['id'] = f'pnc-ct-{i:02d}'; q['number'] = i
    q['subject'] = 'Mathematics'; q['chapter'] = 'Permutations and Combinations'; q['type'] = q['type_ids'][0]
    q['ncert_line'] = ''; q['inspired_by'] = []
    q['originality_note'] = 'New question written for the type; not a copy or number swap of any Bhokal PYQ.'
json.dump(dict(header=hdr, questions=Q), open(os.path.join(D, 'pnc_chapter_test.json'), 'w'), indent=1, ensure_ascii=False)
print(len(Q), 'questions written')
