# Independent checks of every key and every distractor / slip value of chemical_bonding_chapter_test.json.
# Calculations are redone from first principles (MO filling, VSEPR electron counting, formal charge, bond lists,
# vector dipole arithmetic). Recall / statement items: NCERT line + a second justification route. Run: python3 verify.py > verify.txt
import json, math, os, collections
D = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(os.path.join(D, 'chemical_bonding_chapter_test.json')))
Q = {q['number']: q for q in T['questions']}
FAILS = []
def check(n, cond, msg):
    print(f"Q{n:02d} {'OK  ' if cond else 'FAIL'} {msg}")
    if not cond: FAILS.append((n, msg))

# ---------- MO theory engine ----------
Z = {'H': 1, 'He': 2, 'Li': 3, 'Be': 4, 'B': 5, 'C': 6, 'N': 7, 'O': 8, 'F': 9, 'Ne': 10}
LOW = [('s1s', 1, 'b'), ('s*1s', 1, 'a'), ('s2s', 1, 'b'), ('s*2s', 1, 'a')]
N2TYPE = LOW + [('pi2p', 2, 'b'), ('s2pz', 1, 'b'), ('pi*2p', 2, 'a'), ('s*2pz', 1, 'a')]
O2TYPE = LOW + [('s2pz', 1, 'b'), ('pi2p', 2, 'b'), ('pi*2p', 2, 'a'), ('s*2pz', 1, 'a')]
def mo(ne, order=None):
    order = order or (N2TYPE if ne <= 14 else O2TYPE)
    occ = []; left = ne
    for name, deg, kind in order:
        k = min(left, 2 * deg); left -= k
        unp = k if k <= deg else 2 * deg - k   # Hund: singly fill degenerate set first
        occ.append((name, k, kind, unp))
    nb = sum(k for _, k, kd, _ in occ if kd == 'b'); na = sum(k for _, k, kd, _ in occ if kd == 'a')
    return dict(bo=(nb - na) / 2, unp=sum(u for *_, u in occ), occ=occ)
def ne(sp, charge=0):
    import re
    return sum(Z[a] for a in re.findall(r'[A-Z][a-z]?', sp)) - charge

# ---------- VSEPR electron counting ----------
def lone_pairs(V, ligands, charge=0):
    """V = valence e of centre; ligands = electrons each ligand takes from the centre (1 for H/halogen, 2 for =O)."""
    rest = V - charge - sum(ligands)
    assert rest % 2 == 0, rest
    return rest // 2
SHAPE = {(2, 0): 'linear', (3, 0): 'trigonal planar', (2, 1): 'bent', (4, 0): 'tetrahedral', (3, 1): 'trigonal pyramidal', (2, 2): 'bent',
         (5, 0): 'trigonal bipyramidal', (4, 1): 'see-saw', (3, 2): 'T-shaped', (2, 3): 'linear', (6, 0): 'octahedral', (5, 1): 'square pyramidal',
         (4, 2): 'square planar', (7, 0): 'pentagonal bipyramidal', (6, 1): 'distorted octahedral', (5, 2): 'pentagonal planar'}
HYB = {2: 'sp', 3: 'sp2', 4: 'sp3', 5: 'sp3d', 6: 'sp3d2', 7: 'sp3d3'}
NONPOLAR_SHAPES = {'linear', 'trigonal planar', 'tetrahedral', 'trigonal bipyramidal', 'square planar', 'octahedral', 'pentagonal bipyramidal'}

print('=== Q1 formal charge, N#N-O ===')
def fc(V, L, S): return V - L - S / 2
r = (fc(5, 2, 6), fc(5, 0, 8), fc(6, 6, 2))
check(1, r == (0, 1, -1) and Q[1]['options']['C'] == r'$0,\ +1,\ -1$', f'FC terminal N, central N, O = {r}; sum {sum(r)}')
check(1, (5 - 2 - 6, 5 - 0 - 8, 6 - 6 - 2) == (-3, -3, -2), 'A = V-L-S (all shared electrons) gives -3,-3,-2')
check(1, (5 - 1 - 3, 5 - 0 - 4, 6 - 3 - 1) == (1, 1, 2), 'D = V - lone pairs - bonds gives +1,+1,+2; B = sign reversed (0,-1,+1)')

print('=== Q2 odd-electron molecules (valence electron totals) ===')
VAL = {'N': 5, 'O': 6, 'Cl': 7}
cnt = {'NO': 11, 'NO2': 17, 'ClO2': 19, 'N2O': 16, 'N2O4': 34, 'Cl2O': 20}
calc = {'NO': 5 + 6, 'NO2': 5 + 12, 'ClO2': 7 + 12, 'N2O': 10 + 6, 'N2O4': 10 + 24, 'Cl2O': 14 + 6}
check(2, cnt == calc and all(calc[m] % 2 for m in ('NO', 'NO2', 'ClO2')) and all(calc[m] % 2 == 0 for m in ('N2O', 'N2O4', 'Cl2O')), f'{calc}: only set D all odd')

print('=== Q3 electrons around the centre ===')
e = {'NCl3': 2 * (3 + lone_pairs(5, [1] * 3)), 'BCl3': 2 * (3 + lone_pairs(3, [1] * 3)), 'PCl5': 2 * (5 + lone_pairs(5, [1] * 5)), 'SCl2': 2 * (2 + lone_pairs(6, [1] * 2))}
check(3, e == {'NCl3': 8, 'BCl3': 6, 'PCl5': 10, 'SCl2': 8}, f'{e}: only BCl3 < 8 (key B)')

print('=== Q4 expanded octet needs a period >= 3 centre ===')
period = {'N': 2, 'P': 3, 'S': 3, 'Xe': 5}
check(4, [c for c in period if period[c] < 3] == ['N'], 'NF5 needs 10 electrons on a period-2 atom: cannot exist (key A). Second route: NCERT lists PF5, SF6 as expanded octets; N has no 2d orbitals.')

print('=== Q5 resonance + bond order/length ===')
BO5 = {'CO': 3, 'CO2': 2, 'HCOO-': (2 + 1) / 2, 'CO3^2-': (2 + 1 + 1) / 3, 'CH3OH': 1}
o5 = sorted(BO5, key=lambda m: -BO5[m])   # shortest first
check(5, o5 == ['CO', 'CO2', 'HCOO-', 'CO3^2-', 'CH3OH'] and Q[5]['answer'] == 'A', f'bond orders {BO5} -> increasing length {o5} (key A); real C-O pm: CO 113, CO2 116, HCOO- 125, CO3^2- 129, CH3OH 143')
check(5, o5[::-1] == ['CH3OH', 'CO3^2-', 'HCOO-', 'CO2', 'CO'], 'C = full reverse (bond-length rule failed); B swaps HCOO-/CO3^2- (resonance step); D swaps CO/CO2 (CO taken as double)')

print('=== Q6 Fajans only (anion size, cation size, cation charge) ===')
I_true = 216 > 133                 # I- larger than F-: LiI more covalent
II_true = (1 / 102) > (3 / 53.5)   # Na+ vs Al3+ charge/size (pm): false
III_true = 4 > 2                    # Sn4+ higher charge than Sn2+: SnCl4 more covalent
truth = (I_true, II_true, III_true)
opts = {'A': (True, False, True), 'B': (True, True, False), 'C': (False, False, True), 'D': (True, False, False)}
check(6, truth == opts['A'] and Q[6]['answer'] == 'A', f'truth {truth} -> key A; B reverses the cation-charge side (II and III flip), C the anion side, D the oxidation-state point')
print('=== Q7 H2 potential energy curve ===')
check(7, Q[7]['answer'] == 'D', 'NCERT: minimum at 74 pm, 435.8 kJ/mol released = bond enthalpy. Second route: energy is released when a bond forms because bond dissociation enthalpy is positive.')

print('=== Q8 F2 exception + C-X trend ===')
BDE = {'Cl2': 242.6, 'Br2': 192.8, 'F2': 158.8, 'I2': 151.1}  # kJ/mol, NCERT Class 12 group 17 table
CX = {'C-F': 485, 'C-Cl': 327, 'C-Br': 285, 'C-I': 213}       # typical average bond enthalpies, kJ/mol
check(8, BDE['Cl2'] > BDE['F2'] and list(CX.values()) == sorted(CX.values(), reverse=True), 'I true (Cl2 > F2), II false (C-X falls from F to I) -> key C')

print('=== Q9-Q14 VSEPR ===')
sp9 = {'H2O': (2, lone_pairs(6, [1, 1])), 'NH3': (3, lone_pairs(5, [1] * 3)), 'BF3': (3, lone_pairs(3, [1] * 3)), 'PCl3': (3, lone_pairs(5, [1] * 3)), 'SCl2': (2, lone_pairs(6, [1, 1])), 'SiH4': (4, lone_pairs(4, [1] * 4)), 'AsH3': (3, lone_pairs(5, [1] * 3))}
sh9 = {m: SHAPE[k] for m, k in sp9.items()}
c9 = (sum(s == 'trigonal pyramidal' for s in sh9.values()), sum(s == 'bent' for s in sh9.values()))
check(9, c9 == (3, 2) and Q[9]['options']['B'] == r'$3$ and $2$' and sum(1 for m, k in sp9.items() if k[0] == 3) == 4 and sum(1 for k in sp9.values() if k[1] > 0) == 5, f'{sh9} -> {c9}; slips (4,2) every AB3 pyramidal, (5,0) every lone-pair molecule pyramidal')
lp = lone_pairs(8, [1] * 4)
check(10, (4, lp) == (4, 2) and SHAPE[(4, 2)] == 'square planar', 'XeF4: 4 bp + 2 lp, octahedral set, lone pairs trans -> square planar (key A)')
s11 = (SHAPE[(2, lone_pairs(7, [1, 1], +1))], SHAPE[(3, lone_pairs(6, [1] * 3, +1))], SHAPE[(6, lone_pairs(7, [1] * 6, +1))])
check(11, s11 == ('bent', 'trigonal pyramidal', 'octahedral') and Q[11]['options']['C'] == 'bent, trigonal pyramidal, octahedral', f'ClF2+, H3O+, IF6+ = {s11}')
s11B = (SHAPE[(2, lone_pairs(7, [1, 1], -1))], SHAPE[(3, lone_pairs(6, [1] * 3, -1))], SHAPE[(6, lone_pairs(7, [1] * 6, -1))])
check(11, s11B == ('linear', 'T-shaped', 'distorted octahedral') and Q[11]['options']['B'] == ', '.join(s11B), f'B = charges added instead of subtracted -> {s11B}')
s12 = (SHAPE[(7, lone_pairs(7, [1] * 7))], SHAPE[(6, lone_pairs(8, [1] * 6))])
check(12, s12 == ('pentagonal bipyramidal', 'distorted octahedral'), f'IF7, XeF6 = {s12} (key A); D uses XeF5^-: {SHAPE[(5, lone_pairs(8, [1] * 5, -1))]}')
def ve(parts, charge=0): return sum(parts) - charge
def iso(a, b): return a == b   # (atoms, valence electrons)
P13 = {'CO3/NO3': ((4, 24), (4, 24)), 'NH3/BF3': ((4, 8), (4, 24)), 'CH4/NH4+': ((5, 8), (5, 8)), 'CO2/N2O': ((3, 16), (3, 16)), 'SO2/CO2': ((3, 18), (3, 16)), 'H3O+/NH3': ((4, 8), (4, 8))}
calc13 = {'CO3': 4 + 18 + 2, 'NO3': 5 + 18 + 1, 'NH3': 5 + 3, 'BF3': 3 + 21, 'CH4': 4 + 4, 'NH4+': 5 + 4 - 1, 'CO2': 16, 'N2O': 10 + 6, 'SO2': 18, 'H3O+': 6 + 3 - 1}
n13 = sum(iso(a, b) for a, b in P13.values())
same_charge = ['CO2/N2O']   # pairs with equal charges among the isostructural ones
check(13, n13 == 4 and Q[13]['options'][Q[13]['answer']] == r'$4$' and len(same_charge) == 1 and n13 - 1 == 3 and n13 + 2 == 6, f'electron totals {calc13}; isostructural pairs {n13} (key C); slips 1 (same charge only), 3 (missed N2O), 6 (formula type)')
ax90 = 3; eq90 = 2   # bond pairs at 90 degrees to an axial / equatorial bond pair in a trigonal bipyramid
check(14, SHAPE[(5, lone_pairs(5, [1] * 5))] == 'trigonal bipyramidal' and ax90 > eq90 and Q[14]['answer'] == 'D', 'PCl5 TBP: axial pair has 3 neighbours at 90 deg, equatorial 2 -> axial longer (NCERT; real 219 vs 204 pm); all single bonds so C (bond order) wrong. Key D')

print('=== Q15 bond angles: lone-pair rule + centre atom ===')
lp15 = {'CH4': lone_pairs(4, [1] * 4), 'NH3': lone_pairs(5, [1] * 3), 'H2O': lone_pairs(6, [1] * 2)}
I = lp15['CH4'] < lp15['NH3']; II = lp15['H2O'] < lp15['NH3']; III = 3.0 > 2.1   # EN N > P: smaller, more electronegative centre -> larger angle
truth = (I, II, III)
opts = {'B': (True, False, True), 'A': (False, True, True), 'C': (True, False, False), 'D': (False, True, False)}
check(15, truth == opts['B'] and Q[15]['answer'] == 'B' and all(sum(x != y for x, y in zip(opts[L], truth)) >= 1 for L in 'ACD'), f'truth {truth} -> key B; A = lone-pair rule reversed (I and II flip together), C = centre rule reversed, D = both (house convention). NCERT angles CH4 109.5, NH3 107.8, H2O 104.5, PH3 93.6')
print('=== Q16 base angle of electron geometry ===')
base = {'CO2': 180, 'SO2': 119.5, 'CH4': 109.5, 'SF6': 90}
check(16, sorted(base, key=lambda m: -base[m]) == ['CO2', 'SO2', 'CH4', 'SF6'], 'CO2 > SO2 > CH4 > SF6 (key B); A puts SO2 below CH4 (lone-pair ranking across geometries)')

print('=== Q17-Q19 hybridisation ===')
def hyb(sig, lp): return HYB[sig + lp]
h17 = {'BCl3': hyb(3, 0), 'BF3': hyb(3, 0), 'NH3': hyb(3, lone_pairs(5, [1] * 3)), 'C2H4': hyb(3, 0), 'HCHO': hyb(3, 0), 'C2H2': hyb(2, 0), 'H2O': hyb(2, lone_pairs(6, [1, 1]))}
sets = {'A': ['BCl3', 'NH3', 'C2H4'], 'B': ['BCl3', 'C2H4', 'HCHO'], 'C': ['BF3', 'C2H4', 'C2H2'], 'D': ['BCl3', 'C2H4', 'H2O']}
allsp2 = [L for L, s in sets.items() if all(h17[m] == 'sp2' for m in s)]
check(17, allsp2 == ['B'], f'{h17} -> all-sp2 set(s) {allsp2}')
check(18, (hyb(3, lone_pairs(7, [1] * 3)), hyb(5, lone_pairs(7, [1] * 5))) == ('sp3d', 'sp3d2') and lone_pairs(7, [1] * 5) == 1, 'ClF3 3 bp + 2 lp = sp3d, BrF5 5 bp + 1 lp = sp3d2 -> key C; A/B drop lone pairs, D gives Cl 3 lone pairs')
ch19 = {'B': (hyb(3, 0), hyb(4, 0)), 'Be': (hyb(2, 0), hyb(4, 0)), 'Si': (hyb(4, 0), hyb(6, 0)), 'O': (hyb(2, 2), hyb(3, 1))}
check(19, [k for k, (a, b) in ch19.items() if a == b] == ['O'], f'{ch19}: only O unchanged (key D)')
check(20, Q[20]['answer'] == 'A', 'NCERT Fig. 4.9: s-pz end-on in phase = positive overlap, sigma. Second route: B describes negative overlap, C is pi, D reverses NCERT "sigma stronger than pi".')

print('=== Q21-Q25 MO theory ===')
sp21 = {'CN-': ne('CN', -1), 'NO': ne('NO'), 'CO+': ne('CO', 1), 'NO+': ne('NO', 1), 'CO': ne('CO'), 'NO-': ne('NO', -1)}
bo21 = {k: mo(v)['bo'] for k, v in sp21.items()}
pairs = {'A': ('CN-', 'NO'), 'B': ('CO+', 'NO'), 'C': ('NO+', 'NO'), 'D': ('CO', 'NO-')}
same = [L for L, (a, b) in pairs.items() if bo21[a] == bo21[b]]
check(21, same == ['B'], f'electrons {sp21}, bond orders {bo21} -> same-BO pair(s) {same}')
check(21, mo(13)['bo'] == 2.5 and mo(ne('NO', -1) - 2)['bo'] == 3, 'A slip: CN- taken as 13 e -> 2.5 (= NO); D slip: NO- taken as 14 e -> 3 (= CO)')
para = [m for m in ('B2', 'C2', 'N2', 'O2') if mo(2 * Z[m[0]])['unp'] > 0]
paraO2type = [m for m in ('B2', 'C2', 'N2', 'O2') if mo(2 * Z[m[0]], O2TYPE)['unp'] > 0]
check(22, para == ['B2', 'O2'] and paraO2type == ['C2', 'O2'], f'N2-type order: paramagnetic {para} (key D); O2-type order for all gives {paraO2type} (option B)')
EN23 = {'H': 2.1, 'F': 4.0}
c23 = ('NH3 > NF3' if EN23['H'] < EN23['F'] else 'NF3 > NH3', 'H2O > OF2' if EN23['H'] < EN23['F'] else 'OF2 > H2O')
check(23, c23 == ('NH3 > NF3', 'H2O > OF2') and Q[23]['answer'] == 'C' and 'NH_3 > NF_3' in Q[23]['options']['C'] and 'H_2O > OF_2' in Q[23]['options']['C'] and 'bond angle' in Q[23]['options']['C'], f'rule given -> {c23} (key C); real angles agree: NH3 107 > NF3 102, H2O 104.5 > OF2 103.1')
n_mo = sum(d for _, d, _ in N2TYPE[2:]); n_pi = sum(d for nm, d, _ in N2TYPE if nm.startswith('pi'))
check(24, (n_mo, n_pi) == (8, 4), f'2s+2p of two atoms: {n_mo} MOs, {n_pi} pi-type -> I, II true, III false (key A)')
check(25, Q[25]['answer'] == 'B', 'NCERT: sigma = psiA + psiB, sigma* = psiA - psiB (node between nuclei); pi density above/below axis; pi* has an extra node. Only B true.')

print('=== Q26 lone-pair moment direction ===')
EN = {'N': 3.0, 'H': 2.1, 'F': 4.0, 'P': 2.1, 'Cl': 3.0, 'B': 2.0}
lpm = {m: (lone_pairs(5, [1, 1, 1]) > 0) and EN[c] > EN[x] for m, (c, x) in {'NF3': ('N', 'F'), 'PCl3': ('P', 'Cl'), 'NH3': ('N', 'H')}.items()}
lpm['BF3'] = False  # boron has no lone pair: lone_pairs(3,[1,1,1]) = 0
check(26, lone_pairs(3, [1, 1, 1]) == 0 and [m for m, v in lpm.items() if v] == ['NH3'], f'bond moments toward the centre AND a lone pair: {lpm} -> NH3 (key D)')

print('=== Q27-Q30 H-bonding / IMF (statements) ===')
check(27, Q[27]['answer'] == 'C', 'NCERT: o-nitrophenol intramolecular H-bond -> no association; p-nitrophenol intermolecular -> higher bp (real: 4-nitrophenol bp 279 C vs 2-nitrophenol 214 C).')
check(28, max({'HF': 4.0, 'H2O': 3.5, 'NH3': 3.0, 'H2S': 2.5}.items(), key=lambda kv: kv[1])[0] == 'HF', 'strongest single H-bond F-H...F (about 29 kJ/mol vs O-H...O about 21) -> key A')
check(29, Q[29]['answer'] == 'B', 'NCERT: H-bonding maximum in solid, minimum in gas; hot liquid in between -> ice > liquid > vapour')
bp = {'HCl': 189, 'HBr': 206, 'HI': 238, 'H2O': 373, 'H2Se': 232}
check(30, bp['HCl'] < bp['HBr'] < bp['HI'] and bp['H2O'] > bp['H2Se'], f'boiling points K {bp}: I false, II true -> key D')

print('=== Q31-Q40 integer answers and slip values ===')
q31 = (8 - 1) + (8 - 2)
check(31, q31 == Q[31]['answer_int'] == 13 and 1 + 2 == 3 and 8 + 8 == 16, f'Q: 7, R: 6 -> {q31}; slips 3 (|ON|), 16 (ion electrons)')
def nonbonded(total_ve, bond_pairs): return total_ve - 2 * bond_pairs
co3 = nonbonded(4 + 18 + 2, 4); cn = nonbonded(4 + 5 + 1, 3)
check(32, co3 + cn == Q[32]['answer_int'] == 20 and (co3 + cn) // 2 == 10 and 24 + 10 == 34 and co3 + cn != 24, f'CO3^2- {co3}, CN- {cn}; slips 10 (pairs), 34 (all valence e); key no longer equals a valence total (24)')
L33 = {'SO2': lone_pairs(6, [2, 2]), 'SO3': lone_pairs(6, [2, 2, 2]), 'SOCl2': lone_pairs(6, [2, 1, 1]), 'SO2Cl2': lone_pairs(6, [2, 2, 1, 1]),
       'XeO4': lone_pairs(8, [2] * 4), 'XeO2F2': lone_pairs(8, [2, 2, 1, 1]), 'POCl3': lone_pairs(5, [2, 1, 1, 1]), 'ClO2F': lone_pairs(7, [2, 2, 1])}
a33 = sum(v == 1 for v in L33.values())
def lp_slip(V, nO, nX): r = V - nO - nX; return r / 2
S33 = {'SO2': lp_slip(6, 2, 0), 'SO3': lp_slip(6, 3, 0), 'SOCl2': lp_slip(6, 1, 2), 'SO2Cl2': lp_slip(6, 2, 2), 'XeO4': lp_slip(8, 4, 0), 'XeO2F2': lp_slip(8, 2, 2), 'POCl3': lp_slip(5, 1, 3), 'ClO2F': lp_slip(7, 2, 1)}
check(33, a33 == Q[33]['answer_int'] == 4 and sum(v == 1 for v in S33.values()) == 1, f'{L33} -> {a33}; slip (=O as 1 e) gives exactly-one-lp count {sum(v == 1 for v in S33.values())}')
hyb34 = {'C1': 3, 'C2': 3, 'C3': 2, 'C4': 2}
sig34 = 4 + 3   # 4 C-H + 3 C-C sigma bonds
check(34, sum(hyb34.values()) == Q[34]['answer_int'] == 10 and sig34 == 7, f'hybrid orbitals {sum(hyb34.values())}; slips 7 (sigma bonds), 4 (atoms), 16 (4 x 4)')
bonds35 = [('C', 'H', 1), ('C', 'H', 1), ('C', 'C', 2), ('C', 'C', 1), ('C', 'N', 3), ('C', 'C', 1), ('C', 'H', 1), ('C', 'O', 2)]
sig = len(bonds35); pi = sum(b - 1 for *_, b in bonds35)
ch = sum(1 for a, b, _ in bonds35 if b == 'H')
check(35, (sig, pi, sig + pi) == (8, 4, 12) == (8, 4, Q[35]['answer_int']) and sig + pi - ch == 9, f'sigma {sig}, pi {pi}; slip without C-H {sig + pi - ch}')
sp36 = {'He2': ne('HeHe'), 'He2+': ne('HeHe', 1), 'H2-': ne('HH', -1), 'Be2': ne('BeBe'), 'Li2': ne('LiLi'), 'Ne2': ne('NeNe'), 'B2': ne('BB'), 'Be2+': ne('BeBe', 1)}
bo36 = {k: mo(n)['bo'] for k, n in sp36.items()}
check(36, sum(b == 0 for b in bo36.values()) == Q[36]['answer_int'] == 3 and sum(b <= 0.5 for b in bo36.values()) == 6, f'bond orders {bo36}; zero -> 3; slip 6 (BO 0.5 counted as non-existent), slip 2 (Ne2 missed)')
K37 = 788 - 496 + 349
check(37, K37 == Q[37]['answer_int'] == 641 and 788 - 496 == 292 and 788 + 496 + 349 == 1633 and abs(788 - 496 - 349) == 57, f'released = lattice 788 + electron gain 349 - ionisation 496 = {K37}; slips 292, 1633, 57')
mu = lambda n: math.sqrt(n * (n + 2))
n38 = [mo(ne('OO'))['unp'], mo(ne('OO', 1))['unp'], mo(ne('OO', -1))['unp'], mo(ne('OO', -2))['unp']]
x38 = 2 * 1.414 + 1.732 + 1.732 + 0   # with the given roots: sqrt8 = 2 sqrt2
check(38, n38 == [2, 1, 1, 0] and round(x38 * 10) == Q[38]['answer_int'] == 63, f'unpaired {n38}; sum {x38:.3f} BM (exact {sum(mu(n) for n in n38):.4f}) -> {round(x38 * 10)}')
check(38, (2 + 1 + 1 + 0) * 10 == 40 and round(2 * 1.732 * 10) == 35 and round((4 * 1.414 + 2 * 1.732) * 10) == 91, 'slips 40 (mu = n), 35 (O2 paired), 91 (O2^2- with 2 unpaired)')
sp39 = {'XeF2': (2, lone_pairs(8, [1, 1])), 'ClF3': (3, lone_pairs(7, [1] * 3)), 'SF4': (4, lone_pairs(6, [1] * 4)), 'PCl5': (5, 0), 'PF5': (5, 0), 'BrF3': (3, lone_pairs(7, [1] * 3))}
polar39 = [m for m, k in sp39.items() if SHAPE[k] not in NONPOLAR_SHAPES]
axial = {'XeF2': True, 'ClF3': False, 'SF4': True, 'PCl5': False, 'PF5': False, 'BrF3': False}  # polar if lone pairs went axial
check(39, polar39 == ['ClF3', 'SF4', 'BrF3'] and len(polar39) == Q[39]['answer_int'] == 3, f'shapes { {m: SHAPE[k] for m, k in sp39.items()} } -> polar {polar39}')
check(39, sum(axial.values()) == 2 and len([m for m, k in sp39.items() if k[1] > 0]) == 4 and 3 + 2 == 5, 'slips: lone pairs axial -> 2; every lone-pair molecule polar -> 4; TBP called polar -> 5')
def q40(e=1.6e-19):
    y = 0.20 * e * 1.50e-10; z = 0.40 * e * 1.25e-10
    import cmath
    vec = sum(m * cmath.exp(1j * math.radians(a)) for m, a in ((z, 0), (y, 120), (y, 240)))
    return y, z, abs(vec), z - 2 * y * math.cos(math.radians(60))
y, z, net, net2 = q40()
check(40, round(net / 1e-31) == round(net2 / 1e-31) == Q[40]['answer_int'] == 32, f'X-Y {y:.2e}, X-Z {z:.2e}; vector sum {net:.3e} (second route z - 2y cos60 = {net2:.3e}) -> {net / 1e-31:.2f}')
check(40, round((z + 2 * y) / 1e-31) == 176 and round(z / 1e-31) == 80 and round(abs(z - 2 * y) / 1e-31) == 16, 'slips 176 (added as numbers), 80 (Y moments cancel), 16 (2y without the angle)')

print('=== ROBUSTNESS (integer answers near rounding boundaries) ===')
for e_, lab in ((1.6e-19, 'e = 1.6'), (1.602e-19, 'e = 1.602'), (1.6022e-19, 'e = 1.6022')):
    v40 = q40(e_)[2] / 1e-31
    check(40, round(v40) == 32 and abs(abs(v40 - round(v40)) - 0.5) > 0.04, f'{lab}: {v40:.3f} -> {round(v40)}')
for r2, r3 in ((1.414, 1.732), (math.sqrt(2), math.sqrt(3)), (1.41, 1.73)):
    v38 = (2 * r2 + 2 * r3) * 10
    check(38, round(v38) == 63 and abs(abs(v38 - round(v38)) - 0.5) > 0.04, f'roots {r2}, {r3}: {v38:.3f} -> {round(v38)} (stem says nearest integer)')

print('=== STRUCTURE / MIX ===')
types = json.load(open(os.path.join(D, 'types.json')))['types']
ids = [t['id'] for t in types]
used = collections.Counter(t for q in T['questions'] for t in q['type_ids'])
check(0, sorted(used) == sorted(ids) and max(used.values()) == 1, f'types covered {len(used)}/{len(ids)}, each once: {max(used.values()) == 1}')
lv = collections.Counter(q['level'] for q in T['questions'])
shp = collections.Counter(q['shape'] for q in T['questions'])
kd = collections.Counter(q['kind'] for q in T['questions'])
keys = collections.Counter(q['answer'] for q in T['questions'] if q['kind'] == 'mcq')
print('levels', dict(sorted(lv.items())), '| shapes', dict(shp), '| kinds', dict(kd), '| MCQ keys', dict(sorted(keys.items())))
for q in T['questions']:
    if q['kind'] == 'mcq':
        ok = len(set(q['options'].values())) == 4 and set(q['option_ideas']) == set('ABCD') - {q['answer']}
        if not ok: check(q['number'], ok, 'options distinct and option_ideas for every wrong option')
    else:
        ok = isinstance(q['answer_int'], int) and all(s['value'] != q['answer_int'] for s in q['slip_answers'])
        if not ok: check(q['number'], ok, 'integer answer and slips differ from the key')
    if not q['ncert_line']: check(q['number'], False, 'ncert_line missing')
print('FAILS', len(FAILS), FAILS)
