import os as _os; PACK = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..'))  # the pack folder
# Builds the P&C type map from Bhokal (read-only). Classifier = skill + keywords -> deciding-idea type.
import csv, re, json, collections
SRC=PACK + '/pyq/questions.csv'
T={ # id: (name, deciding idea, usual trap)
'PC01':('Stage-wise counting (multiplication / addition principle)','independent stages multiply, exclusive cases add','adding where one should multiply, or forgetting a stage'),
'PC02':('Counting functions / matrices / tuples under a condition','each entry is a choice; a sum condition becomes cases of entry patterns','treating constrained entries as free'),
'PC03':('Numbers from digits in a range, no repetition','fix the leading digit(s) by the range, fill the rest by P(n,r)','including the range end or a forbidden leading digit'),
'PC04':('Even / divisible by 5 when 0 is among the digits','split on "0 at the end" vs "other even digit at the end" because 0 cannot lead','one formula for all even endings (0 counted as a blocker twice)'),
'PC05':('Divisible by 3 / 9: digit-sum selection','choose the digit sets whose sum is a multiple of 3, then arrange','forgetting sets, or 0 in front'),
'PC06a':('Divisible by 4, 8 or 25: end-digit rule','the last two (three) digits decide; list the allowed endings, then fill the front','using the digit-sum rule, or 0 in front'),
'PC06b':('Divisible by 11: odd-place and even-place sums','(sum in odd places) - (sum in even places) is a multiple of 11; split the digits into two sets','forgetting the -11 case or the 0-in-front check'),
'PC07':('Sum of all numbers formed','each digit appears equally often in each place: (sum of digits) x (count per place) x 111..1','not dividing for repeated digits'),
'PC08':('Digit product / small-digit sum given: list digit multisets','factorise into allowed digit multisets, then n!/(a!b!..) each','missing multisets that use 1s'),
'PC09':('Digit sum given with caps: stars and bars minus overflow','x1+..+xk = s with 0<=xi<=9 (lead >=1): stars and bars, subtract cases xi>=10','forgetting the cap or the leading-digit shift'),
'PC10':('Every given digit used at least once (onto)','split by which digits repeat (pattern), count each as multiset arrangement','counting only one repetition pattern'),
'PC11':('Exactly one digit repeated exactly twice','choose the repeated digit, the others, then n!/2!','not excluding a leading 0 or extra repeats'),
'PC12':('Parity / complement symmetry of digit sums','pairing: changing the last digit by 1 flips parity, so exactly half','direct case counting'),
'PC13':('Fixed order: arrangement = selection (a>b>c>d, alphabetical)','when order is forced, count only the choice of the set','multiplying by r!'),
'PC14':('Arrangements of identical objects with position rules','fill restricted places first, each block as n!/(p!q!)','dividing by repeats in the whole word instead of per block'),
'PC15':('Letters always together (glue) with repeated letters','glue the block, arrange units, arrange inside, divide repeats in each part','dividing once by all repeats'),
'PC16':('Not all together (complement)','total minus all-together','using gaps (that is "no two together")'),
'PC17':('No two together (gap method)','arrange the others, choose gaps for the restricted ones','using the complement of "all together"'),
'PC18':('Circular arrangements','fix one person, (n-1)!; with the gap rule the gaps are n (not n+1)','using (n+1) gaps or n! on a circle'),
'PC19':('Rank of a word, distinct letters (and word at a position)','count words beginning with each smaller letter, letter by letter','starting at 0, or not adding 1'),
'PC20':('Rank of a word with repeated letters','the same count but each block is divided by the factorials of repeats left','forgetting to divide after a repeated letter is used'),
'PC21':('r letters from a word with repeats (select / arrange)','split by pattern (all different, one pair, two pairs, triple...)','treating repeated letters as distinct'),
'PC22':('Selection from groups with "at least" conditions','list the exact-composition cases and add','"choose the minimum first, then any" overcounts'),
'PC23':('Particular objects included / excluded, or two who refuse together','fix the included ones / subtract the cases with both','subtracting once too often'),
'PC24':('Selection then arrangement','choose with C, then arrange the chosen r! (or assign posts)','arranging before choosing, or not arranging'),
'PC25':('Triangles / lines from points with collinear points','C(n,3) minus C(k,3) on each line','forgetting a collinear set or vertices of the figure'),
'PC26':('Polygon counts: diagonals, triangles, n from a count','nC2 - n diagonals, nC3 triangles, solve for n','counting sides as diagonals'),
'PC27':('Triangles in an n-gon with no side of the polygon','circular gap selection: n(n-4)(n-5)/6','subtracting only one-side triangles'),
'PC28a':('nCr / nPr ratio or equation: solve for n, r','ratio of neighbours (n-r+1)/r, nCr = nC(n-r)','using r! where (r+1)! is needed'),
'PC28b':('Pascal rule / hockey-stick sums of nCr','nCr + nC(r+1) = (n+1)C(r+1); sum of kCr over k = (n+1)C(r+1)','wrong lower or upper index'),
'PC28c':('Telescoping factorial sums','write the term as a difference, e.g. r.r! = (r+1)! - r!','summing term by term, off-by-one at the ends'),
'PC28d':('Greatest value of nCr','largest at r = n/2 (n even) or r = (n-1)/2, (n+1)/2 (n odd)','taking r = n/2 for odd n'),
'PC29':('Identical objects to distinct people (stars and bars)','x1+..+xk = n, xi >= m: give m first, then C(n-km+k-1,k-1)','C(n-1,k) or not giving the minimum first'),
'PC30':('Stars and bars with a coefficient (a+b+2c = N)','fix the variable with the coefficient, add C(.,1) terms','treating 2c as a free variable'),
'PC31':('Integer solutions with all values distinct','total minus "two equal" minus "all equal", then divide by 3! for sets or keep for triples','not removing all-equal once'),
'PC32':('Distinct objects into distinct boxes with caps','list size patterns, multinomial for each, times the box orders','dividing by box orders when boxes differ'),
'PC33':('Division into equal groups (labelled vs unlabelled)','n!/((m!)^k k!) for unlabelled, times k! when named','forgetting k! or dividing by it wrongly'),
'PC34':('Identical objects into identical boxes (partitions)','list partitions of n into at most k parts','using stars and bars'),
'PC35':('Derangements','D_n = n!(1-1/1!+1/2!-..)','n!-1 or (n-1)!'),
'PC36':('Inclusion-exclusion on divisibility','|A u B| = |A|+|B|-|A n B|, then remove a third condition','forgetting the overlap'),
'PC37':('gcd condition counts','gcd(m,n)=d: write m=da, n=db with gcd(a,b)=1','counting multiples of d only'),
'PC38':('Divisors with a condition','from the prime exponents: choose exponents meeting the condition','including 1 or forgetting the condition on one prime'),
'PC39':('Ordered factorisations xyz = N','distribute each prime exponent among x,y,z by stars and bars, multiply','counting unordered factorisations'),
'PC40':('Highest power of a prime in n! (Legendre)','sum of [n/p^k]','stopping at [n/p]'),
'PC41':('Highest power of a composite in n!','write the base in primes; the scarcest prime power decides','using the largest prime only'),
'PC42':('Subsets with a condition (complement)','count subsets that fail (all odd...), subtract from 2^n, mind size limits','forgetting empty / singleton sets'),
'PC43':('Last item fixed (series wins, last letter)','the winning game is last: arrange the others before it','counting all arrangements of the games'),
'PC44':('Factorial identities / multinomial integers','(mn)!/(m!)^n is an integer (a multinomial)','thinking it fails because of size'),
'PC45':('Pairs with a modular sum condition','for each a, count b in the residue class','missing the second residue window'),
'PCM1':('Selection from identical objects (alone or with distinct ones)','each identical kind gives (p+1) choices of how many; distinct ones give 2 each','C(n,r) on identical objects; forgetting the -1 for none'),
'PCM2':('Matches / handshakes: pair count gives an equation','every pair once = C(n,2); between two groups = product; solve for n','counting each game twice or once wrongly'),
'PCM3':('Distinct objects to distinct people, nobody empty (onto)','inclusion-exclusion: k^n - C(k,1)(k-1)^n + ...','giving one each first, then the rest freely'),
'PCM4':('Distinct objects into identical boxes','count as onto / size patterns, then divide by the box orders','using k^n or stars and bars'),
'PCM5':('Serial number of a number when digits may repeat','each fixed prefix leaves k^(places left) numbers','factorial blocks as in word rank; off by one'),
'PCM6':('Two block conditions: neither / either (inclusion-exclusion)','glue each block, add, subtract the overlap (both blocks)','forgetting the overlap or that blocks can share letters'),
'PCM7':('Selection with no two consecutive','choose r from n with gaps: C(n-r+1, r)','C(n,r) minus adjacent pairs once'),
'PCM8':('Intersection points of lines / circles','C(n,2) minus parallel pairs; a concurrent bunch gives one point','counting a concurrent bunch as C(k,2) points'),
'PCM9':('Integer solutions of an inequality (slack variable)','x+y+z <= n becomes an equation with a slack w >= 0','forgetting the slack or the strict sign'),
'PCM10':('Chessboard / grid counting (squares, rectangles)','rectangle = 2 vertical x 2 horizontal lines; squares of side k: (m-k+1)(n-k+1)','counting rectangles as squares, or rows instead of lines'),
'PCM11':('Necklace / garland','(n-1)!/2: a flip gives the same necklace','using (n-1)! as for a round table'),
}
OPTIONAL={}
OVR={'n1oWTwJqCyxG22uT':'PC13','2022-06-25-s1-22':'PC09','1lgrefqkf':'PC04','1ldsetdwf':'PC36','1ktisnbyi':'PC16','1kto82i38':'PC31',
 'FrmiixXJ0JcQkToz':'PCM1','wyrLSbxVQxkAIJHo7FrTT':'PCM2','FlAz2HmdDhqlvaBRdA1kmjbf0bo':'PCM2','2023-04-10-s1-q24':'PCM2',
 'nopfCkMOXIUlIZhNggMvD':'PC28b','txW7MxHrrC595ct0':'PC28b','1ldu5w6ww':'PC28b','jaoe38c1lsd4qjvk':'PC28b','uKpYZD2xI25YxVqSvGYd0':'PC28c',
 'Df2NYHYq0uAHcIQV3H7k9k2k5gjegt5':'PC28d','2022-07-26-s2-23':'PC06a','2022-06-24-s2-23':'PC06b'}
# evidence outside this chapter / outside Bhokal (gap_review.md section A): (type, year)
EXTRA=[('PCM3',2023),('PCM4',2024),('PCM5',2023),('PCM5',2023),('PCM6',2023),('PCM6',2022),('PCM7',2025),('PCM8',2024),('PCM9',2015),('PC28c',2020),('PC06b',2019),('PCM1',2019),('PC17',2022),('PC17',2021),('PC17',2025)]  # PC17: cubes, FARMER, 2025 either/or are gap-method questions filed elsewhere
def cls(x):
    t=cls0(x)
    qq=x['question'].replace('$','')
    if 'divisible by 4' in qq or 'multiples of 4' in qq: return 'PC06a'
    if 'multiples of 11' in qq or 'divisible by 11' in qq: return 'PC06b'
    for k,v in OVR.items():
        if k in x['id']: return v
    if t=='PC06': return 'PC06b' if '11' in x['question'] else 'PC06a'
    if t=='PC28':
        q=x['question'].lower()
        if 'greatest' in q: return 'PC28d'
        if 'sum' in q or '\\sum' in q: return 'PC28b'
        return 'PC28a'
    return t
def cls0(x):
    s=x['skill']; q=x['question'].lower()
    if 'divisible by 11' in q or 'multiples of 11' in q or 'divisible by 4' in q or 'divisible by 25' in q or 'divisible by 8' in q: return 'PC06'
    if s.startswith('Digit divisibility'):
        if 'sum of all' in q: return 'PC07'
        if 'even' in q and '0' in q: return 'PC04'
        if 'palindrome' in q: return 'PC01'
        return 'PC05'
    if s.startswith('Forming numbers'):
        if 'product' in q and 'a > b' in q.replace('\\gt','>'): return 'PC13'
        if 'product' in q: return 'PC08'
        if 'sum of their digits is even' in q: return 'PC12'
        if 'sum of their digits equal to' in q or 'sum of the digits' in q: return 'PC08'
        if 'repeated' in q: return 'PC11'
        if 'all the five digits' in q: return 'PC10'
        if 'even' in q and '0' in q: return 'PC04'
        if 'divisible by the last' in q or 'atm' in q or 'listing' in q: return 'PC01'
        return 'PC03'
    if s.startswith('Distributing distinct'):
        return 'PC10' if 'at least once' in q else 'PC32'
    if s.startswith('Integral solutions'):
        if 'distinct' in q: return 'PC31'
        if 'digits 1, 2 and 3' in q: return 'PC08'
        return 'PC09'
    if s.startswith('Counting outcomes of dice'): return 'PC09'
    if s.startswith('Stars and bars'):
        return 'PC30' if '2c' in q else 'PC29'
    if s.startswith('Rank'):
        letters=re.findall(r'word\s*["\'“‘]?\s*([A-Z]{4,})', x['question'])
        w=letters[0] if letters else ''
        return 'PC20' if w and len(set(w))<len(w) else 'PC19'
    if s.startswith('Words formed by choosing') or s.startswith('Selecting some or all'): return 'PC21'
    if s.startswith('Words from a given word'):
        if 'not come together' in q or 'never' in q: return 'PC16'
        if 'together' in q: return 'PC15'
        if 'at least twice' in q: return 'PC21'
        return 'PC24'
    if s.startswith('Permutations of identical'):
        return 'PC43' if 'series' in q else 'PC14'
    if s.startswith('Arrangements with some'): return 'PC15'
    if s.startswith('Arrangements with objects never'):
        return 'PC16' if 'all the girls are not' in q else 'PC17'
    if s.startswith('Circular'): return 'PC18'
    if s.startswith('Lines, triangles'):
        if 'none of whose sides' in q: return 'PC27'
        if 'polygon' in q or 'metro' in q or 'circle' in q: return 'PC26'
        return 'PC25'
    if s.startswith('nPr and nCr') or s.startswith('Factorial notation'):
        return 'PC44' if '(4!)!' in q or "!)!" in q else 'PC28'
    if s.startswith('Selection followed') : return 'PC24'
    if s.startswith('Selection with particular'): return 'PC23'
    if s.startswith('Selection from groups'):
        if 'alphabetical order' in q: return 'PC13'
        if 'captain' in q: return 'PC24'
        return 'PC22'
    if s.startswith('Highest power'):
        return 'PC41' if '40^n' in q or '40^{n}' in q else 'PC40'
    if s.startswith('Inclusion'):
        return 'PC37' if 'gcd' in q or 'h.c.f' in q or 'common divisor' in q else 'PC36'
    if s.startswith('Number of divisors'):
        return 'PC39' if 'xyz' in q else 'PC38'
    if s.startswith('Counting subsets'): return 'PC42'
    if s.startswith('Counting functions'): return 'PC02'
    if s.startswith('Derange'): return 'PC35'
    if s.startswith('Dividing distinct'): return 'PC33'
    if s.startswith('Distributing identical objects into identical'): return 'PC34'
    if s.startswith('Multiplication'):
        return 'PC45' if 'remainder' in q else 'PC01'
    if s.startswith('Arranging distinct') or s.startswith('Selecting objects without') or s.startswith('Arrangements with fixed'): return 'PC01'
    return 'PC01'
rows=[x for x in csv.DictReader(open(SRC)) if x['exam']=='JEE Main' and x['subject']=='Mathematics' and x['chapter']=='Permutations and Combinations']
agg=collections.defaultdict(lambda:{'n':0,'years':collections.Counter(),'imp':0.0,'diff':collections.Counter()})
for x in rows:
    t=cls(x); y=int(x['year']) if x['year'].isdigit() else 2000
    a=agg[t]; a['n']+=1; a['years'][y]+=1; a['diff'][x['difficulty'][:1]]+=1
    w=0.8**(2026-y)*(1.25 if y>=2025 else 1); a['imp']+=w
for t,y in EXTRA:
    a=agg[t]; a['n']+=1; a['years'][y]+=1; a['imp']+=0.8**(2026-y)*(1.25 if y>=2025 else 1); a['diff']['m']+=1
out=[]
for tid,(nm,idea,trap) in T.items():
    a=agg.get(tid,{'n':0,'years':{},'imp':0,'diff':{}})
    ys=dict(sorted(a['years'].items()))
    lv=[k for k in 'emh' if a['diff'].get(k)]
    out.append({'id':tid,'name':nm,'deciding_idea':idea,'usual_trap':trap,'asked':a['n'],'by_year':{str(k):v for k,v in ys.items()},
                'importance':round(a['imp'],3),'level_range':{'e':'2','m':'3','h':'4'}[lv[0]]+'-'+{'e':'2','m':'3','h':'4'}[lv[-1]] if lv else 'n/a'})
out.sort(key=lambda t:-t['importance'])
for i,t in enumerate(out,1): t['rank']=i
D=PACK + '/tests/permutations-combinations/'
json.dump({'chapter':'Permutations and Combinations','source':'Bhokal JEE Main, 171 questions','types':out},open(D+'types.json','w'),indent=1)
with open(D+'types.md','w') as f:
    f.write('# P&C type map (JEE Main, Bhokal 171 q + gap review): 60 types\nImportance = sum 0.8^(2026-year), x1.25 if 2025-26. Split checks: rank distinct vs repeated letters; not-all-together vs no-two-together; prime vs composite Legendre; stars-bars plain vs coefficient vs distinct values; collinear vs no-common-side polygon. Merge checks: word-at-position merged into rank; dice sum merged into capped digit sum; select vs arrange r letters merged.\n\n| rank | id | type | asked | years | imp | deciding idea | trap |\n|---|---|---|---|---|---|---|---|\n')
    pass
    for t in out: f.write(f"| {t['rank']} | {t['id']} | {t['name']} | {t['asked']} | {' '.join(f'{k[2:]}x{v}' for k,v in t['by_year'].items())} | {t['importance']} | {t['deciding_idea']} | {t['usual_trap']} |\n")
with open(D+'types.md','a') as f:
    f.write('\nCounts include evidence outside this chapter / outside Bhokal from gap_review.md (A) (EXTRA list in type_map.py). 8 misfiled PYQs moved per the wrong-cuts table (OVR).\n\n## Round 3 (owner: 50 questions, 3 h)\n- PCM10 and PCM11 are now INCLUDED (no pure-P&C JEE Main question found; standard syllabus parts, importance 0).\n- The 4 chains on the most important types were split so each type gets its own question: PC22+PC23, PC05+PC04, PC24+PC18, PC16+PC17 (PC22, PC05, PC24, PC16 rank in the top 10).\n- 60 types, 50 questions: 40 single + 10 two-key chains.\n')
    for k,(nm,idea) in OPTIONAL.items(): f.write(f'- {k} {nm}: {idea}\n')
print(len(out),'types')
for t in out: print(t['rank'],t['id'],t['asked'],t['importance'],t['level_range'],t['name'][:50])
