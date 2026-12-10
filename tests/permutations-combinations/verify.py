# Independent check of every key (brute force where possible) and of every claimed distractor / slip value.
import json, os, re
from itertools import permutations as P, product, combinations as C
from math import comb, factorial as F, gcd, perm
D = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(os.path.join(D, 'pnc_chapter_test.json')))
Q = {q['type_ids'][0]: q for q in T['questions']}
OLD = dict(enumerate('PC01 PC03 PC05 PC07 PC11 PC12 PC13 PC10 PC14 PC15 PC24 PC19 PC21 PC22 PC02 PC25 PC26 PC28a PC32 PC34 PC35 PC39 PC40 PC43 PC44 PC06b PC16 PC20 PC29 PC30 PC37 PC42 PC45'.split(), 1))

def rank(word):
    ws = sorted(set(''.join(p) for p in P(word)))
    return ws, ws.index

def der(n): return sum(1 for p in P(range(n)) if all(p[i] != i for i in range(n)))

def bf():
    r = {}
    # 1 brute force strings
    good = lambda s: all(s[i] != s[i+1] for i in range(len(s)-1))
    r[1] = (sum(good(s) for L in (4, 5) for s in product(range(1, 10), repeat=L)),
            {'A': perm(9, 4)+perm(9, 5), 'B': sum(good(s) for s in product(range(1, 10), repeat=5)), 'D': 9**4+9**5})
    nums = lambda digs, L: {int(''.join(p)) for p in P(digs, L) if p[0] != '0'}
    s4, s5 = nums('023568', 4), nums('023568', 5)
    r[2] = (sum(3000 < n < 60000 for n in s4 | s5),
            {'A': sum(n > 3000 for n in s4), 'B': sum(n < 60000 for n in s5), 'D': sum(n > 3000 for n in s4)+len(s5) - 0 if False else sum(n > 3000 for n in s4)+sum(n < 70000 for n in s5)})
    s = nums('012345', 4); all4 = [int(''.join(p)) for p in P('012345', 4)]
    r[3] = (sum(n % 6 == 0 for n in s), {'A': sum(n % 3 == 0 for n in s)//2, 'C': sum(n % 6 == 0 for n in all4), 'D': sum(n % 3 == 0 for n in s)})
    s = nums('0246', 4); strs = [int(''.join(p)) for p in P('0246')]
    r[4] = (sum(s), {'A': 12*4*1111, 'C': sum(strs), 'D': sum(strs)+sum(int(''.join(p)) for p in P('0246') if p[0] == '0')})
    def pat(t): return sorted([t.count(d) for d in set(t)]) == [1, 1, 1, 2]
    strings = sum(pat(t) for t in product(range(10), repeat=5))
    r[5] = (sum(pat(t) for t in product(range(10), repeat=5) if t[0] != 0), {'B': strings, 'C': 10*84*120*9//10, 'D': 10*84*120})
    r[6] = (sum(sum(t) % 3 == 0 for t in product(range(1, 10), repeat=5)), {'A': 9**4, 'C': sum(sum(t) % 3 == 0 for t in product(range(10), repeat=5))//10*9//9 if False else 90000//3, 'D': 9**5})
    inc = [c for c in C(range(10), 6) if c[0] != 0]
    r[7] = (sum(c[-1] % 2 == 0 for c in inc), {'A': sum(c[-1] == 8 for c in inc), 'C': len(inc), 'D': comb(10, 6)})
    seq = [t for t in product((1, 2, 3), repeat=7) if sum(t) == 12]
    r[8] = (sum(set(t) == {1, 2, 3} for t in seq), {'A': sum(t.count(1) == 4 and t.count(3) == 2 for t in seq), 'B': sum(t.count(1) == 3 and t.count(3) == 1 for t in seq), 'D': len(seq)})
    ws = set(P('BANANAS'))
    r[9] = (sum(all(i % 2 == 0 for i, c in enumerate(w) if c == 'A') for w in ws), {'B': 4*F(4), 'C': perm(4, 3)*12, 'D': len(ws)})
    ws = set(P('PARALLEL'))
    def tog(w):
        pos = [i for i, c in enumerate(w) if c in 'AE']; return max(pos)-min(pos) == 2
    r[10] = (sum(tog(w) for w in ws), {'A': F(6)//F(3), 'B': F(6)//F(3)*3//2*1 if False else 120*3//2, 'D': 120*6})
    # 11 brute force: choose, seat in circle (fix girl-rotation by canonical form)
    cnt = 0
    for bs in C(range(6), 3):
        for gs in C(range(5), 3):
            people = [('b', x) for x in bs]+[('g', x) for x in gs]
            seen = set()
            for p in P(people):
                if p[0] != people[0]: continue  # fix one person's seat -> rotations removed
                if all(not (p[i][0] == 'b' and p[(i+1) % 6][0] == 'b') for i in range(6)): seen.add(p)
            cnt += len(seen)
    r[11] = (cnt, {'B': 2*cnt, 'C': 200*36, 'D': 200*2*36})
    ws, idx = rank('PLANET')
    def wrong_rank(word, used_too):
        tot = 0; left = sorted(word)
        for i, ch in enumerate(word):
            pool = sorted('PLANET') if used_too else left
            tot += sum(1 for c in set(pool) if c < ch) * F(len(word)-1-i); left.remove(ch)
        return tot+1
    r[12] = (idx('NEPTAL')+1, {'A': idx('NEPTAL'), 'C': 360+24+18+4+1, 'D': wrong_rank('NEPTAL', True)})
    w4 = set(P('ASSESSMENT', 4))
    def maxrep(w): return max(w.count(c) for c in w)
    r[13] = (len(w4), {'A': sum(maxrep(w) <= 2 for w in w4), 'B': sum(maxrep(w) != 3 for w in w4), 'C': len(w4)-1})
    men = ['m%d' % i for i in range(6)]; wom = ['w%d' % i for i in range(5)]
    comm = [c for c in C(men+wom, 5) if 2 <= sum(x[0] == 'w' for x in c) and sum(x[0] == 'm' for x in c) >= 1]
    ok = [c for c in comm if not ('w0' in c and 'w1' in c)]
    r[14] = (len(ok), {'A': sum(sum(x[0] == 'w' for x in c) < 4 for c in ok), 'B': len(comm)-comb(9, 3), 'D': len(comm)})
    mats = [t for t in product(range(3), repeat=9) if sum(t) == 4]
    r[15] = (len(mats), {'A': sum(2 not in t or t.count(2) == 2 for t in mats), 'B': sum(t.count(2) < 2 for t in mats), 'D': 126+9*8*7+36})
    pts = [('AB', 0, 0), ('AB', 1, 0)]  # build coordinates on a square, side 30
    P_ = [(0, 0), (30, 0), (30, 30), (0, 30)]
    P_ += [(10*i, 0) for i in (1, 2)] + [(30, 7.5*i) for i in (1, 2, 3)] + [(30-6*i, 30) for i in (1, 2, 3, 4)] + [(0, 30-5*i) for i in (1, 2, 3, 4, 5)]
    col = lambda a, b, c: (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]) == 0
    inter = P_[4:]
    r[16] = (sum(not col(*t) for t in C(P_, 3)), {'A': sum(not col(*t) for t in C(inter, 3)), 'C': comb(18, 3)-comb(2, 3)-comb(3, 3)-comb(4, 3)-comb(5, 3), 'D': comb(18, 3)})
    n = next(n for n in range(4, 30) if n*(n-3)//2 == 44)
    adj = lambda i, j: (i-j) % n in (1, n-1)
    tri = list(C(range(n), 3))
    r[17] = (sum(not (adj(a, b) or adj(b, c) or adj(a, c)) for a, b, c in tri),
             {'A': len(tri)-n*(n-2), 'C': len(tri)-sum((adj(a, b)+adj(b, c)+adj(a, c)) == 1 for a, b, c in tri), 'D': len(tri)})
    sol = [(n, r_) for n in range(1, 40) for r_ in range(1, n) if comb(n, r_-1)*3 == comb(n, r_) and comb(n, r_)*2 == comb(n, r_+1)]
    (n_, r_), = sol
    r[18] = (comb(n_, r_)+comb(n_, r_+1), {'A': comb(n_+1, r_), 'B': comb(n_, r_+1), 'D': comb(13, 4)})
    cnt = sum(all(2 <= t.count(h) <= 4 for h in range(3)) for t in product(range(3), repeat=9))
    r[19] = (cnt, {'A': 1260+1680, 'B': 7560+280, 'D': 7560+1680*6})
    parts = {tuple(sorted(t)) for t in product(range(1, 5), repeat=4) if sum(t) == 10}
    r[20] = (len(parts), {'B': len({tuple(sorted(t)) for t in product(range(1, 11), repeat=4) if sum(t) == 10}), 'C': sum(sum(t) == 10 for t in product(range(1, 5), repeat=4)), 'D': comb(9, 3)})
    r[21] = (sum(sum(p[i] == i for i in range(6)) == 2 for p in P(range(6))), {'B': der(6), 'C': 15*(F(4)-1), 'D': 15*F(4)})
    trip = [(a, b, 2160//(a*b)) for a in range(1, 2161) if 2160 % a == 0 for b in range(1, 2161) if (2160//a) % b == 0]
    sq = lambda x: int(x**0.5)**2 == x
    r[22] = (sum(sq(a) for a, b, c in trip), {'B': 9*6*3, 'C': 9*10*2, 'D': len(trip)})
    f60 = F(60); m = 0
    while f60 % 72**(m+1) == 0: m += 1
    r[23] = (m, {'A': min(30//3, 20//2), 'C': 56//3, 'D': 28})
    series = []
    for L in range(4, 8):
        for s in product('PQ', repeat=L):
            w = s[-1]
            if s.count(w) == 4 and s[:-1].count(w) == 3: series.append(s)
    r[24] = (sum(len(s) >= 6 for s in series), {'A': sum(len(s) == 6 for s in series), 'B': sum(len(s) >= 6 and s[-1] == 'P' for s in series), 'C': sum(len(s) == 7 for s in series)})
    vals = {'A': F(15) / (F(3)**5*F(5)), 'B': F(16)/F(4)**4, 'C': F(12)/F(2)**6, 'D': F(12)/F(4)**4}
    nonint = [k for k in 'ABCD' if (F({'A': 15, 'B': 16, 'C': 12, 'D': 12}[k]) % {'A': F(3)**5*F(5), 'B': F(4)**4, 'C': F(2)**6, 'D': F(4)**4}[k]) != 0]
    r[25] = (nonint, {})
    r[26] = (sum(1 for p in P('0123456') if p[0] != '0' and int(''.join(p)) % 11 == 0), {216: 2*6*(24-6), 144: 6*24, 576: 4*6*24})
    def vow(w): return [i for i, c in enumerate(w) if c in 'OIE']
    ws = list(P('SOLDIER'))
    allt = sum(max(vow(w))-min(vow(w)) == 2 for w in ws)
    none = sum(all(abs(a-b) > 1 for a, b in C(vow(w), 2)) for w in ws)
    r[27] = (sum(max(vow(w))-min(vow(w)) != 2 and not all(abs(a-b) > 1 for a, b in C(vow(w), 2)) for w in ws), {4320: 5040-allt, 3600: 5040-none, 1440: none})
    ws, idx = rank('TOMATO')
    r[28] = (idx('TOMATO')+1, {151: idx('TOMATO'), 122: 30+30+30+24+6+1+1, 416: 3*F(5)+2*F(4)+F(3)+F(1)+1})
    r[29] = (len({frozenset(t) for t in product(range(1, 23), repeat=3) if sum(t) == 24 and len(set(t)) == 3}),
             {222: sum(sum(t) == 24 and len(set(t)) == 3 for t in product(range(1, 23), repeat=3)), 48: len({frozenset(t) for t in product(range(25), repeat=3) if sum(t) == 24 and len(set(t)) == 3})})
    r[30] = (sum(1 for n in range(100, 1000) if n//100+(n//10) % 10+2*(n % 10) == 14),
             {56: sum(1 for a in range(1, 15) for b in range(15) for c in range(10) if a+b+2*c == 14), 46: sum(1 for a in range(10) for b in range(10) for c in range(10) if a+b+2*c == 14)})
    r[31] = (sum(gcd(n, 60) == 4 for n in range(100, 1000)), {133: sum(gcd(n, 60) == 4 for n in range(1, 1000)), 59: sum(gcd(n, 60) == 4 and n % 8 == 4 for n in range(100, 1000))})
    subs = [c for k in range(11) for c in C(range(1, 11), k)]
    prod = lambda c: eval('*'.join(map(str, c)) or '1')
    r[32] = (sum(prod(c) % 4 == 0 for c in subs), {992: 1024-32, 832: 1024-32-5*32, 895: sum(prod(c) % 4 == 0 for c in subs)-1})
    r[33] = (sum((a+b) % 5 == 0 for a in range(3, 100, 3) for b in range(1, 43)), {264: 33*8, 277: 33*42//5})
    # ---- round 2 ----
    fruit = [(m, a, o) for m in range(5) for a in range(4) for o in product((0, 1), repeat=5)]
    r['PCM1'] = (sum(m >= 1 for m, a, o in fruit), {'A': 4*4*6, 'B': 4*3*32, 'C': sum(m >= 1 for m, a, o in fruit)-1})
    sols = [(m, g) for m in range(1, 60) for g in range(1, 20) if comb(g, 2) == 3 and comb(m, 2)-m*g == 60]
    (m_, g_), = sols
    r['PCM2'] = (comb(m_+g_, 2), {18: m_+g_, 306: (m_+g_)*(m_+g_-1), 105: comb(m_, 2)})
    parts = {frozenset(frozenset(i for i in range(6) if t[i] == b) for b in range(3)) for t in product(range(3), repeat=6) if len(set(t)) == 3}
    r['PCM3'] = (len(parts), {540: sum(len(set(t)) == 3 for t in product(range(3), repeat=6)), 3: len({tuple(sorted(len(b) for b in x)) for x in parts})})
    lst = sorted(int(''.join(t)) for t in product('13579', repeat=4))
    r['PCM5'] = (lst.index(7351)+1, {'A': len(lst)-lst.index(7351), 'B': lst.index(7351), 'D': 375+25+3*5+1})
    ws = [''.join(p) for p in P('ABCDEFG')]
    r['PCM6'] = (sum('BAD' not in w and 'ADE' not in w for w in ws), {4800: 5040-sum('BAD' in w for w in ws)-sum('ADE' in w for w in ws), 4776: 5040-240-sum('BAD' in w and 'ADE' in w for w in ws), 4848: 5040-240+2*24})
    r['PCM7'] = (sum(all(c[i+1]-c[i] > 1 for i in range(3)) for c in C(range(1, 15), 4)), {'A': comb(14, 4)-13*comb(12, 2), 'B': comb(10, 4), 'D': comb(12, 4)})
    from fractions import Fraction as Fr
    import random; random.seed(7)
    L = [(Fr(1), Fr(c)) for c in range(5)]                      # y = x + c, five parallel lines
    Px, Py = Fr(1000, 7), Fr(333, 11)
    L += [(Fr(k+5, 3), Py-Fr(k+5, 3)*Px) for k in range(4)]   # four lines through P
    L += [(Fr(random.randint(5, 900), random.randint(1, 97)), Fr(random.randint(-999, 999), random.randint(1, 89))) for _ in range(6)]
    def pts(L):
        S = set()
        for (a, b), (c, d) in C(L, 2):
            if a != c: x = (d-b)/(a-c); S.add((x, a*x+b))
        return S
    good = len({a for a, b in L}) == 11 and len(pts(L)) == 90
    r['PCM8'] = (len(pts(L)), {'B': comb(15, 2)-10, 'C': comb(15, 2)-6+1, 'D': comb(15, 2)})
    r['PCM9'] = (sum(x+y+z < 15 for x in range(1, 15) for y in range(1, 15) for z in range(1, 15)),
                 {455: sum(x+y+z <= 15 for x in range(1, 16) for y in range(1, 16) for z in range(1, 16)), 78: sum(x+y+z == 14 for x in range(1, 15) for y in range(1, 15) for z in range(1, 15)), 680: sum(x+y+z <= 14 for x in range(15) for y in range(15) for z in range(15))})
    S = sum(comb(k, 4) for k in range(4, 18)); m = next(m for m in range(5, 40) if comb(m, 5) == S)
    r['PC28b'] = (max(comb(m, k) for k in range(m+1)), {'A': S, 'B': comb(17, 8), 'D': None, 'C': comb(m, 8)})
    tot = sum((k*k+1)*F(k) for k in range(1, 16))
    r['PC28c'] = (tot, {'A': sum((k*k+1)*F(k) for k in range(1, 15)), 'B': F(16)-1, 'C': 15*F(16)-1})
    r['PC06a'] = (sum(1 for p in P('012578', 4) if p[0] != '0' and int(''.join(p)) % 25 == 0),
                  {'A': sum(1 for p in P('012578', 4) if p[0] != '0' and int(''.join(p[2:])) in (25, 75)), 'C': sum(1 for p in P('012578', 4) if int(''.join(p)) % 25 == 0 and not (p[0] == '0' and p[2:] == ('5', '0'))), 'D': sum(1 for p in P('012578', 4) if p[0] != '0' and int(''.join(p)) % 5 == 0)})
    # ---- round 3 ----
    n5 = [int(''.join(p)) for p in P('12345678', 5)]
    sets = [c for c in C('12345678', 5) if sum(map(int, c)) % 3 == 0]
    r['PC05'] = (sum(x % 3 == 0 for x in n5), {2240: len(n5)//3, 2160: 120*sum(1 for c in C('12345678', 3) if sorted(int(d) % 3 for d in c) == [0, 1, 2]), 20: len(sets)})
    e4 = [p for p in P('0123456', 4) if p[0] != '0' and int(p[3]) % 2 == 0]
    r['PC04'] = (len(e4), {'A': sum(p[3] == '0' for p in e4), 'B': sum(p[3] != '0' for p in e4), 'C': 4*5*5*4})
    cons, vow = 'BCDFG', 'AEIO'
    w5 = [w for cs in C(cons, 3) for vs in C(vow, 2) for w in P(cs+vs) if w[0] in cons and w[4] in cons]
    r['PC24'] = (len(w5), {'A': 60*6, 'B': 60*3*6, 'D': 60*120})
    def circ(pred, n=8):
        return sum(1 for p in P(range(1, n)) if pred((0,)+p))   # person 0 fixed: rotations removed
    nxt = lambda s, a, b: any({s[i], s[(i+1) % len(s)]} == {a, b} for i in range(len(s)))
    together_cd = circ(lambda s: nxt(s, 2, 3))
    r['PC18'] = (circ(lambda s: nxt(s, 2, 3) and not nxt(s, 0, 1)), {'B': together_cd-240, 'C': together_cd, 'D': F(7)*2-F(6)*4})
    S_, J_, Fr_ = ['s%d' % i for i in range(5)], ['j%d' % i for i in range(6)], ['f%d' % i for i in range(3)]
    tm = [c for c in C(S_+J_+Fr_, 6) if sum(x[0] == 's' for x in c) >= 2 and sum(x[0] == 'j' for x in c) >= 2]
    r['PC22'] = (len(tm), {'A': sum(any(x[0] == 'f' for x in c) for c in tm), 'B': sum(sum(x[0] == 's' for x in c) != 4 for c in tm), 'D': comb(5, 2)*comb(6, 2)*comb(10, 2)})
    tms = list(C(range(12), 5))   # A=0, B=1, C=2
    r['PC23'] = (sum((0 in t or 1 in t) and 2 not in t for t in tms), {'B': 2*comb(10, 4), 'C': sum(2 not in t for t in tms), 'D': len(tms)})
    ws = set(P('COOKBOOK'))
    def oall(w): pos = [i for i, c in enumerate(w) if c == 'O']; return max(pos)-min(pos) == 3
    r['PC16'] = (sum(not oall(w) for w in ws), {'A': sum(all(abs(a-b) > 1 for a, b in C([i for i, c in enumerate(w) if c == 'O'], 2)) for w in ws), 'B': len(ws)-F(5), 'D': len(ws)})
    seats = list(P('bbbbbggg'.replace('b', 'B'), 8))
    people = ['b1', 'b2', 'b3', 'b4', 'b5', 'g1', 'g2', 'g3']
    ok17 = lambda p: p[0][0] == 'b' and p[-1][0] == 'b' and all(not (p[i][0] == 'g' and p[i+1][0] == 'g') for i in range(7))
    r['PC17'] = (sum(ok17(p) for p in P(people)), {14400: sum(all(not (p[i][0] == 'g' and p[i+1][0] == 'g') for i in range(7)) for p in P(people)), 480: 120*comb(4, 3), 24: perm(4, 3)})
    rect = [(a, b, c, d) for a, b in C(range(8), 2) for c, d in C(range(6), 2)]
    sqs = sum(b-a == d-c for a, b, c, d in rect)
    r['PCM10'] = (len(rect)-sqs, {'A': sqs, 'B': comb(5, 2)*comb(7, 2)-sqs, 'C': comb(5, 2)*comb(7, 2)})
    def neck(pred):
        seen = set(); cnt = 0
        for p in P(range(1, 8)):
            s = (0,)+p
            if not pred(s): continue
            rots = [s[i:]+s[:i] for i in range(8)]; allf = rots+[tuple(reversed(x)) for x in rots]
            key = min(allf)
            if key not in seen: seen.add(key); cnt += 1
        return cnt
    r['PCM11'] = (neck(lambda s: nxt(s, 0, 1)), {'B': circ(lambda s: nxt(s, 0, 1)), 'C': neck(lambda s: True), 'D': F(7)})
    r['_lines_ok'] = good
    return r

def val(s):
    m = re.sub(r'[$\\{}]', '', s)
    return int(m) if m.isdigit() else None

R0 = bf(); R = {OLD.get(k, k): v for k, v in R0.items() if k != '_lines_ok'}; bad = 0; lines = ['PCM8 construction general (11 directions, 90 points): %s' % R0['_lines_ok']]; bad += not R0['_lines_ok']
for q in T['questions']:
    n = q['number']; key, dis = R[q['type_ids'][0]]
    if q['kind'] == 'mcq':
        if q['type_ids'][0] == 'PC28c':
            okkey = {'A': 14*F(15), 'B': F(16)-1, 'C': 15*F(16)-1, 'D': 15*F(16)}[q['answer']] == key
            exp = {'A': 14*F(15), 'B': F(16)-1, 'C': 15*F(16)-1}
            errs = [k for k in exp if exp[k] != dis[k]]
            lines.append(f"Q{n:02d} brute sum={key} key {q['answer']} {'OK' if okkey else 'FAIL'}; distractor values {'ok' if not errs else 'FAIL ' + str(errs)}"); bad += (not okkey) + len(errs); continue
        if q['type_ids'][0] == 'PC44':
            ok = key == [q['answer']]; lines.append(f"Q{n:02d} non-integer options {key} key {q['answer']} {'OK' if ok else 'FAIL'}"); bad += not ok; continue
        ov = {k: val(v) for k, v in q['options'].items()}
        okkey = ov[q['answer']] == key and list(ov.values()).count(key) == 1
        errs = [k for k in ov if k != q['answer'] and dis.get(k) != ov[k]]
        lines.append(f"Q{n:02d} brute={key} key {q['answer']}={ov[q['answer']]} {'OK' if okkey else 'FAIL'}; distractors " + ', '.join(f"{k}:{ov[k]}{'=ok' if k not in errs else '!=' + str(dis.get(k))}" for k in ov if k != q['answer']))
        bad += (not okkey) + len(errs)
        if len(set(ov.values())) < 4: lines.append('  FAIL duplicate options'); bad += 1
    else:
        okkey = q['answer_int'] == key
        errs = [s['value'] for s in q['slip_answers'] if dis.get(s['value']) != s['value'] or s['value'] == key]
        lines.append(f"Q{n:02d} brute={key} key={q['answer_int']} {'OK' if okkey else 'FAIL'}; slips " + ', '.join(f"{s['value']}{'=ok' if s['value'] not in errs else '!=' + str(dis.get(s['value']))}" for s in q['slip_answers']))
        bad += (not okkey) + len(errs)
# mix checks
qs = T['questions']; types = [t for q in qs for t in q['type_ids']]
from collections import Counter
lines.append(f"types touched {len(types)}, distinct {len(set(types))}, repeated {[t for t, c in Counter(types).items() if c > 1]}")
tj = json.load(open(os.path.join(D, 'types.json')))['types']
lines.append(f"types in map not covered: {sorted({t['id'] for t in tj} - set(types))}")
lines.append(f"levels {sorted(Counter(q['level'] for q in qs).items())}; shapes {dict(Counter(q['shape'] for q in qs))}; kinds {dict(Counter(q['kind'] for q in qs))}; keys {dict(Counter(q.get('answer') for q in qs if q['kind']=='mcq'))}")
lines.append(f"TOTAL FAILS: {bad}")
out = '\n'.join(lines); print(out); open(os.path.join(D, 'verify.txt'), 'w').write(out + '\n')
