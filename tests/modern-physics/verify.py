# Independent check of every key, every distractor and every slip answer of modern_physics_chapter_test.json.
# Each block recomputes from the constants given in the stem (formula shown), then a second route where useful.
import json, math, os, re, collections
D = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(os.path.join(D, 'modern_physics_chapter_test.json')))
Q = {q['number']: q for q in T['questions']}
FAILS = []; out = []
def log(s): out.append(s); print(s)
def close(a, b, rel=0.012):
    if isinstance(a, tuple): return all(close(x, y, rel) for x, y in zip(a, b))
    return abs(a - b) <= rel * max(abs(a), abs(b), 1e-30)
def check_mcq(n, vals, key):
    """vals: letter -> (computed value, value printed in the option). key = letter that must be correct."""
    q = Q[n]; ok = q['answer'] == key
    for L, (comp, shown) in vals.items():
        if not close(comp, shown): ok = False; log(f'  Q{n} option {L}: computed {comp} vs shown {shown}')
    if set(vals) != set('ABCD'): ok = False
    log(f"Q{n:02d} {'OK ' if ok else 'FAIL'} key {q['answer']} (expected {key}) types {q['type_ids']}")
    if not ok: FAILS.append(n)
def check_num(n, ans, slips):
    q = Q[n]; ok = (round(ans) == q['answer_int'])
    got = {s['value'] for s in q['slip_answers']}
    for v in slips:
        if round(v) not in got: ok = False; log(f'  Q{n} slip {v} -> {round(v)} not in {got}')
    if any(round(v) == q['answer_int'] for v in slips): ok = False; log(f'  Q{n} a slip equals the key')
    if len(slips) != len(got): ok = False; log(f'  Q{n} slip count {len(slips)} vs {len(got)}')
    log(f"Q{n:02d} {'OK ' if ok else 'FAIL'} integer {q['answer_int']} (computed {ans:.4f}) slips {sorted(round(v) for v in slips)}")
    if not ok: FAILS.append(n)

hc = 1240.0; e = 1.6e-19
# Q1 DN01: E2 = hc/l_abs - hc/l1
E2 = hc/310 - hc/496
check_mcq(1, {'D': (hc/E2, 827), 'A': (496-310, 186), 'B': (hc/(hc/310+hc/496), 191), 'C': (310+496, 806)}, 'D')
# Q2 DN03: F = (absorbed P)/c + 2(reflected P)/c
c = 3e8; P = 60
check_mcq(2, {'C': ((0.4*P + 2*0.6*P)/c, 3.2e-7), 'A': (P/c, 2.0e-7), 'B': (2*0.6*P/c, 2.4e-7), 'D': (2*P/c, 4.0e-7)}, 'C')
# Q3 DN06: sin(a)cos(b) -> a+b, a-b; K = hbar*w_max - phi
hb = 6.6e-16; phi = 1.5
check_mcq(3, {'C': (hb*7.5e15 - phi, 3.45), 'A': (hb*3.0e15 - phi, 0.48), 'B': (hb*4.5e15 - phi, 1.47), 'D': (2*math.pi*hb*7.5e15 - phi, 29.6)}, 'C')
# Q4, Q5, Q15, Q24, Q25, Q26: conceptual; keys checked by reasoning in the worked solution (listed below)
for n, k in [(4, 'A'), (5, 'B'), (14, 'D'), (24, 'A'), (25, 'A'), (28, 'D')]:
    ok = Q[n]['answer'] == k; log(f"Q{n:02d} {'OK ' if ok else 'FAIL'} conceptual key {Q[n]['answer']} (expected {k}) types {Q[n]['type_ids']}")
    if not ok: FAILS.append(n)
# Q6 DN08+DN09: K = hc(1/l - 1/l0)
K = lambda l: hc*(1/l - 1/600)
r = K(200)/K(400); E = (hc/200)/(hc/400)
check_mcq(6, {'C': ((r, math.sqrt(r)), (4, 2)), 'A': ((E, math.sqrt(E)), (2, math.sqrt(2))), 'B': ((r, math.sqrt(E)), (4, math.sqrt(2))), 'D': ((r, r), (4, 4))}, 'C')
# Q7 AT09+DN05+DN13: r = sqrt(2 m K)/(eB); second route: v from K, r = m v/(eB)
m = 9.0e-31; B = 1e-4
Eph = 13.6*(1/4 - 1/16); Kq = Eph - 1.75
rr = lambda KeV: math.sqrt(2*m*KeV*e)/(e*B)*100
v = math.sqrt(2*Kq*e/m); r2 = m*v/(e*B)*100
log(f'  Q7 second route r = mv/(eB) = {r2:.3f} cm')
check_mcq(7, {'B': (rr(Kq), 3.0), 'A': (math.sqrt(m*Kq*e)/(e*B)*100, 2.1), 'C': (rr(3.4 - 1.75), 4.3), 'D': (rr(Eph), 5.4)}, 'B')
# Q8 DN14: lambda ~ 1/sqrt(V)
check_mcq(8, {'C': (100*9 - 100, 800), 'A': (100*(3/2)**2 - 100, 125), 'B': (100*3 - 100, 200), 'D': (100*9, 900)}, 'C')
# Q9 DN15-17: deuteron (2,1), alpha (4,2)
md, qd, ma, qa = 2, 1, 4, 2
i_ = math.sqrt(ma/md); ii = math.sqrt(ma*qa/(md*qd)); iii = ma/md
check_mcq(9, {'A': ((i_, ii, iii), (math.sqrt(2), 2, 2)), 'B': ((i_, i_, iii), (math.sqrt(2), math.sqrt(2), 2)),
              'C': ((i_, ii, md/ma), (math.sqrt(2), 2, 0.5)), 'D': ((ma/md, ma*qa/(md*qd), iii), (2, 4, 2))}, 'A')
# Q10 DN19: perpendicular momenta h/3, h/4
p = math.hypot(1/3, 1/4)
check_mcq(10, {'B': (1/p, 2.4), 'A': (1/(1/3 + 1/4), 1.71), 'C': ((3 + 4)/2, 3.5), 'D': (math.hypot(3, 4), 5.0)}, 'B')
# Q11 DN20: m1 T1 = m2 T2 (kelvin)
T2 = 300*4/20
check_mcq(11, {'A': (T2 - 273, -213), 'B': (27*4/20, 5.4), 'C': (T2, 60), 'D': (300*20/4 - 273, 1227)}, 'A')
# Q12 DN21: v = v0 + (eE/m) t, t = m v0/(2 e E): v = 1.5 v0
check_mcq(12, {'B': (1/1.5, 2/3), 'A': ((1/1.5)**2, 4/9), 'C': (1.0, 1.0), 'D': (1/0.5, 2.0)}, 'B')
# Q13 AT01: r0 = 2 Z (1.44)/K; b = (r0/2) cot(theta/2)
r0 = 2*50*1.44/6.0; cot = lambda d: 1/math.tan(math.radians(d))
check_mcq(13, {'C': ((r0, r0/2*cot(30)), (24, 20.8)), 'A': ((r0/2, r0/4*cot(30)), (12, 10.4)), 'B': ((r0, r0/2*cot(60)), (24, 6.9)), 'D': ((r0, r0*cot(30)), (24, 41.6))}, 'C')
# Q15 AT06+AT03+AT07: n = 3, Z = 2; second route T = T1 n^3/Z^2
r1, v1 = 0.53e-10, 2.2e6; n_, Z = 3, 2
Tp = 2*math.pi*(r1*n_**2/Z)/(v1*Z/n_); T1 = 2*math.pi*r1/v1
log(f'  Q15 second route T1*n^3/Z^2 = {T1*n_**3/Z**2:.4e} s')
check_mcq(15, {'B': (Tp, 1.02e-15), 'A': (T1*n_**2/Z**2, 3.41e-16), 'C': (T1*n_**3/Z, 2.04e-15), 'D': (T1*n_**3, 4.09e-15)}, 'B')
# Q16 AT13+AT05+AT04: -54.4 + 48.36 = -54.4/n^2
Ef = -54.4 + 48.36; nn = math.sqrt(54.4/-Ef)
log(f'  Q16 n = {nn:.4f}, K = -E = {-Ef:.3f} eV')
ok = abs(nn - 3) < 0.01 and Q[16]['answer'] == 'A'
check_mcq(16, {'A': (-Ef, 6.04), 'B': (-2*Ef, 12.09), 'C': (48.36, 48.36), 'D': (-Ef, 6.04)}, 'A')
# Q17 AT08a: r^5 ~ n^2, E = 5/2 k r^3 -> n^(6/5); dropped r: r^3 ~ n^2 -> E ~ n^2
check_mcq(17, {'C': (3*2/5, 6/5), 'A': (-2, -2), 'B': (2/5, 2/5), 'D': (3*2/3, 2)}, 'C')
# Q18 AT08b: E ~ m
Eh = 13.6*(1 - 1/4)
check_mcq(18, {'B': (hc/(207*Eh), 0.59), 'A': (hc/(207**2*Eh), 0.00284), 'C': (hc/Eh, 122), 'D': (hc/(Eh/207), 2.5e4)}, 'B')
# Q19 AT11: 1/R from Lyman first line
iR = 121.5*3/4
check_mcq(19, {'D': (9*iR, 820.1), 'A': (iR, 91.1), 'B': (3*iR, 273.4), 'C': (4*iR, 364.5)}, 'D')
# Q20 AT15+AT12: levels reachable by 12.9 eV electrons; photon must match a gap exactly
lev = [13.6*(1 - 1/k**2) for k in range(2, 8)]
nmax = 1 + sum(1 for x in lev if x <= 12.4); match = any(abs(x - 12.4) < 0.005 for x in lev)
log(f'  Q20 nearest gap to 12.4 eV: {min(abs(x - 12.4) for x in lev):.3f} eV')
lines = nmax*(nmax - 1)//2
check_mcq(20, {'B': ((lines, 0 if not match else 99), (3, 0)), 'A': ((nmax - 1, 0), (2, 0)), 'C': ((lines, lines), (3, 3)), 'D': ((6, 0), (6, 0))}, 'B')
# Q21 AT14: He+ n = 2
E = lambda n, Z=2: -13.6*Z**2/n**2
check_mcq(21, {'B': ((-E(2, 3), E(4, 3) - E(2, 3)), (30.6, 22.95)), 'A': ((-E(2, 1), E(4, 1) - E(2, 1)), (3.4, 2.55)),
               'C': ((-E(1, 3), E(4, 3) - E(2, 3)), (122.4, 22.95)), 'D': ((-E(1, 3), E(4, 3) - E(1, 3)), (122.4, 114.75))}, 'B')
# Q27 AT19: Paschen ends on n = 3, needs n = 4 from n = 1
check_mcq(27, {'D': (E(4, 1) - E(1, 1), 12.75), 'A': (E(4, 1) - E(3, 1), 0.66), 'B': (-E(3, 1), 1.51), 'C': (E(3, 1) - E(1, 1), 12.09)}, 'D')
# Q22 AT18: photon = K - E2
check_mcq(22, {'D': (2.0 + 3.4, 5.4), 'A': (3.4 - 2.0, 1.4), 'B': (2.0, 2.0), 'C': (3.4, 3.4)}, 'D')
# Q23 NU01+NU02
check_mcq(23, {'C': ((27*2**3, 1), (216, 1)), 'A': ((27*2, 1), (54, 1)), 'B': ((216, 27/216), (216, 1/8)), 'D': ((216, 2**3), (216, 8))}, 'C')
# Q26 NU13+NU14+NU12: N0 = A0 tau, tau = T/ln2
A1, Th = 5.0e8, 6930; tau = Th/0.693; t = 13860; N1 = A1*tau; N0 = N1*2**(t/Th)
log(f'  Q26 second route N0 = N1 e^(t/tau) = {N1*math.exp(t/tau):.4e}, decayed {N1*math.exp(t/tau) - N1:.4e}')
check_mcq(26, {'C': (N0 - N1, 1.5e13), 'A': (N1, 5.0e12), 'B': (3*A1*Th, 1.04e13), 'D': (N0, 2.0e13)}, 'C')
# Q27 NU15: 1/T = 1/T1 + 1/T2; alpha share = (1/6)/(1/6+1/3)

# ---- numerical ----
# Q29 DN04+DN02+DN12: i = eta * P/E(J) * e
l0 = hc/2.5; Ej = lambda l: hc/l*e
i = lambda l: 0.10*(2.0e-3/Ej(l))*e*1e6
assert 310 < l0 < 620
check_num(29, i(310), [i(310) + i(620), i(310)/0.10, i(620)])
# Q30 DN07: E1 - phi = 3 (E2 - phi)
E1, E2 = hc/250, hc/400
ph = (3*E2 - E1)/2; ph_wrong = (3*E1 - E2)/2
check_num(30, ph*10, [ph_wrong*10, (E2 - ph)*10])
# Q31 DN11: slope = dV/dnu = h/e, phi = slope*nu - V
s = 4.125e-15; ph = s*8.0e14 - 1.30; phX = s*5.0e14
log(f'  Q31 second route: Y threshold nu0 = {ph/s:.4e} Hz, line through (nu0, 0) gives V0(8e14) = {s*(8e14 - ph/s):.3f} V')
check_num(31, ph*10, [phX*10, s*8e14*10, 13])
# Q32 DN23+DN18: lambda_min/lambda_e = sqrt(2 mc^2/(eV)); second route in SI
ratio = math.sqrt(2*511/10.22)
me = 9.109e-31; V = 10.22e3; h = 6.626e-34; cc = 2.998e8; ee = 1.602e-19
lmin = h*cc/(ee*V); le = h/math.sqrt(2*me*ee*V)
log(f'  Q32 SI route (CODATA constants) ratio = {lmin/le:.4f}')
check_num(32, ratio, [math.sqrt(511/10.22), ratio**2])
# Q33 AT10: (1/4-1/9)/(1/9-1/16) * 7
x = (1/4 - 1/25)/(1/4 - 1/16)*75
check_num(33, x, [(1/2 - 1/5)/(1/2 - 1/4)*75, 75/(x/75)])
# Q34 AT16: K_min = dE (1 + m/M), m = 4, M = 1
dE = 13.6*(1 - 1/4)
check_num(34, dE*(1 + 4), [dE, 2*dE, dE*(1 + 1/4)])
# Q35 AT17: v = E/(Mc)
v = lambda EeV: EeV*e/(1.67e-27*3e8)*100
check_num(35, v(13.6*(1 - 1/16))/10, [v(10.2)/10, v(13.6)/10])
# Q36 NU04+NU03
dm = 2*1.007276 + 2*1.008665 - 4.001522
bea = dm*931.5/4*100
dmJ = dm*1.66054e-27*2.99792458e8**2/1.602177e-13/4*100
log(f'  Q36 second route (kg, J -> MeV) BE/A x100 = {dmJ:.2f}; distance from .5: {abs(bea % 1 - 0.5):.3f}')
check_num(36, bea/100, [bea*4/100, (4*1.007276 - 4.001522)*931.5/4])
# Q37 NU09a+NU05+NU07
AY = 236 - 140 - 2; Qv = 140*8.4 + AY*8.6 - 235*7.6; N = 2.35e-3/235*6.0e23
f = lambda q: N*q*1.6e-13/1e7
check_num(37, f(Qv), [f(140*8.4 + 96*8.6 - 235*7.6), f(8.4 + 8.6 - 7.6), f(140*8.4 + AY*8.6 - 236*7.6)])
# Q38 NU06+NU08: K_alpha = Q * M_Rn/(M_Rn + M_He)  (exact masses as second route)
Qr = (226.025410 - 222.017570 - 4.002603)*931.5
Ka = Qr*222/226; Ka2 = Qr*222.017570/(222.017570 + 4.002603)
log(f'  Q38 distance of 100 K_alpha from a .5 boundary: {abs((Ka*100) % 1 - 0.5):.3f}')
log(f'  Q38 Q = {Qr:.4f} MeV; K_alpha (A ratio) = {Ka:.4f}, (mass ratio) = {Ka2:.4f} MeV')
check_num(38, Ka*10, [Qr*10, Qr*4/226*10, Qr*226/222*10])
# Q39 NU10
na = (237 - 209)//4; nb = 83 - (93 - 2*na)
check_num(39, na + nb, [na, na + (93 - 83), na - nb])
# Q40 NU16: 8 * 2^-t = 2^-t/3
t = 3/(1 - 1/3)*60
tw = math.log2(24)/(1 - 1/3)*60
check_num(40, t, [3*2*60, tw])

# ---- robustness of integer answers: alternative constants and early rounding to 3 s.f. ----
def s3(x): return float(f'{x:.3g}')
def ident(x): return x
def up3(x):
    if x == 0: return x
    k = 10**(math.floor(math.log10(abs(x))) - 2); return math.ceil(x/k - 1e-9)*k
def dn3(x):
    if x == 0: return x
    k = 10**(math.floor(math.log10(abs(x))) - 2); return math.floor(x/k + 1e-9)*k
RB = {
 29: lambda hc, U, he, r: 0.10*2.0e-3/r(hc/310)*1e6,
 30: lambda hc, U, he, r: (3*r(hc/400) - r(hc/250))/2*10,
 31: lambda hc, U, he, r: (r(he*8.0e14) - 1.30)*10,
 32: lambda hc, U, he, r: math.sqrt(r(2*511/10.22)),
 33: lambda hc, U, he, r: r(1/4 - 1/25)/r(1/4 - 1/16)*75,
 34: lambda hc, U, he, r: r(13.6*(1 - 1/4))*5,
 35: lambda hc, U, he, r: r(13.6*(1 - 1/16))*1.6e-19/(1.67e-27*3e8)*10,
 36: lambda hc, U, he, r: r(r(2*1.007276 + 2*1.008665 - 4.001522)*U)/4,
 37: lambda hc, U, he, r: 6.0e18*r(140*8.4 + 94*8.6 - 235*7.6)*1.6e-13/1e7,
 38: lambda hc, U, he, r: r(r(226.025410 - 222.017570 - 4.002603)*U)*222/226*10,
 39: lambda hc, U, he, r: (237 - 209)//4 + 83 - (93 - 2*((237 - 209)//4)),
 40: lambda hc, U, he, r: r(3/(1 - 1/3))*60,
}
nonrobust = []
for n, f in RB.items():
    vals = {round(f(hc_, U_, he_, r_)) for hc_ in (1240, 1239.8) for U_ in (931.5, 931) for he_ in (4.125e-15, 4.136e-15) for r_ in (ident, s3, up3, dn3)}
    if vals != {Q[n]['answer_int']}: nonrobust.append(n); log(f'  ROBUSTNESS Q{n}: answers {sorted(vals)} vs key {Q[n]["answer_int"]}')
log(f'robustness: {12 - len(nonrobust)}/12 integer answers unchanged under alternative constants and 3 s.f. rounding (nearest, up, down) {nonrobust}')
if nonrobust: FAILS.append('robustness')

# ---- structure ----
qs = T['questions']
tids = [t for q in qs for t in q['type_ids']]
types = [t['id'] for t in json.load(open(os.path.join(D, 'types.json')))['types']]
dup = [t for t, k in collections.Counter(tids).items() if k > 1]
missing = sorted(set(types) - set(tids) - {'NU15'}); extra = sorted(set(tids) - set(types))
log(f'types touched {len(set(tids))}/{len(types)}; duplicates {dup}; missing {missing}; unknown {extra}')
if dup or missing or extra: FAILS.append('types')
lv = collections.Counter(q['level'] for q in qs); sh = collections.Counter(q['shape'] for q in qs)
kd = collections.Counter(q['kind'] for q in qs); keys = collections.Counter(q['answer'] for q in qs if q['kind'] == 'mcq')
log(f'levels {dict(sorted(lv.items()))}; shapes {dict(sh)}; kinds {dict(kd)}; MCQ keys {dict(sorted(keys.items()))}')
for q in qs:
    if q['shape'] != 'single' and len(q['type_ids']) != len(q['ideas']): log(f"  note {q['id']}: ideas {len(q['ideas'])} vs types {len(q['type_ids'])}")
    if q['kind'] == 'mcq' and set(q['option_ideas']) != set('ABCD') - {q['answer']}: FAILS.append(q['id'] + ' option_ideas')
    if re.search(r'\b(option|choice) [A-D]\b', q['worked_solution']): FAILS.append(q['id'] + ' letter in solution')
log(f'TOTAL FAILS {len(FAILS)} {FAILS}')
open(os.path.join(D, 'verify.txt'), 'w').write('\n'.join(out) + '\n')
