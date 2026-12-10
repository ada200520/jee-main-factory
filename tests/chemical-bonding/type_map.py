import os as _os; PACK = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..'))  # the pack folder
# Builds the Chemical Bonding type map from Bhokal (read-only). Adapted from tests/modern-physics/type_map.py.
# Classifier = skill prefix + regex on the stem -> deciding-idea type. OUT_* = decided out of this test (reason in OUT).
import csv, re, json, collections, os
csv.field_size_limit(10**9)
SRC = PACK + '/pyq/questions.csv'
D = os.path.dirname(os.path.abspath(__file__))
CH = 'Chemical Bonding and Molecular Structure'
T = {  # id: (name, deciding idea, usual trap)
'KL01': ('Kossel: valence electrons from group / lowest oxidation state', 'valence electrons = 8 - |lowest (most negative) oxidation number| for p-block elements', 'taking the oxidation number itself as the valence electron count'),
'KL02': ('Lewis structure: count bonds, lone pairs or non-bonded electrons on all atoms', 'draw the full Lewis structure (octets on every atom, charge in the total) and count what is asked', 'counting only the central atom, or forgetting the ion charge'),
'KL04': ('Formal charge', 'FC = V - L - S/2 (valence e - lone-pair e - half the shared e)', 'counting all shared electrons instead of half'),
'KL05': ('Octet exception: odd-electron molecules', 'an odd total of valence electrons (NO, NO2, ClO2) leaves one atom without an octet', 'treating NO2 or ClO2 as octet molecules'),
'KL06': ('Octet exception: incomplete octet (electron-deficient centre)', 'Be, B, Al compounds (BeCl2, BF3, AlCl3) have fewer than 8 electrons on the centre', 'calling SiF4 or CCl4 an exception'),
'KL07': ('Octet exception: expanded octet only from period 3 onwards', 'an expanded octet needs vacant d orbitals: P, S, Cl, Xe can (PCl5, SF6), N, O, F cannot (no NCl5, no OF6)', 'thinking electronegativity or size alone forbids NCl5'),
'KL08': ('Resonance: equal, intermediate bond lengths and fractional bond order', 'the real structure is a hybrid: equivalent bonds are equal and between single and double (O3, CO3^2-: bond order 4/3)', 'thinking resonance forms interconvert or bonds alternate'),
'IB01': ('Ionic bond formation and lattice enthalpy', 'ionic bond favoured by low ionisation enthalpy of the metal, more negative electron gain enthalpy of the non-metal and a large lattice enthalpy that pays for both', 'thinking a positive electron gain step forbids ionic bonding'),
'BP01': ('Potential energy curve of bond formation (H2)', 'energy falls as atoms approach until attraction = repulsion; the minimum gives bond length (74 pm) and bond enthalpy (435.8 kJ/mol); closer = steep rise', 'putting the bond length at zero energy or at the steep part'),
'BP02': ('Bond order decides bond length and bond enthalpy', 'higher bond order = shorter and stronger bond (C-C > C=C > C triple bond in length)', 'thinking a higher bond order lengthens the bond'),
'BP03': ('Bond length and bond enthalpy down a group (normal rule)', 'larger atom = longer, weaker bond: C-F > C-Cl > C-Br > C-I in bond enthalpy', 'ordering by electronegativity in the wrong direction'),
'BP04': ('Halogen bond enthalpy exception: F2 weaker than Cl2 and Br2', 'small F atoms: lone pair - lone pair repulsion weakens F-F; order Cl2 > Br2 > F2 > I2 (NCERT)', 'applying the size rule and putting F2 first'),
'VS01': ('VSEPR shape with steric number 3-4 (lone pairs change the shape name)', 'electron pairs (bond pairs + lone pairs) fix the geometry; the shape names only atom positions: AB3E pyramidal, AB2E2 bent, AB2E bent', 'naming the electron geometry instead of the shape'),
'VS02': ('Steric number 5: lone pairs go equatorial (see-saw, T-shape, linear)', 'in a trigonal bipyramid lone pairs take equatorial positions: AB4E see-saw, AB3E2 T-shaped, AB2E3 linear', 'putting a lone pair axial and calling SF4 pyramidal or ClF3 trigonal planar'),
'VS03': ('Steric number 6: square pyramidal and square planar', 'octahedral arrangement: AB5E square pyramidal, AB4E2 square planar (lone pairs trans)', 'calling XeF4 tetrahedral or BrF5 trigonal bipyramidal'),
'VS04': ('Lone pairs when the ligands are oxygen (=O) atoms', 'a doubly bonded O uses 2 electrons of the centre but is one electron domain: XeO3 AB3E, XeO2F2 AB4E, XeOF4 AB5E, ClO3^- AB3E', 'counting O like F (one electron) or as two domains'),
'VS05': ('Charged species: the charge changes the electron count', 'add the anion charge / subtract the cation charge before counting lone pairs: I3^- linear but I3^+ bent, ICl4^- square planar, IF4^+ see-saw', 'ignoring the charge'),
'VS06': ('Seven electron domains', 'steric number 7: IF7 pentagonal bipyramidal, XeF5^- pentagonal planar, XeF6 distorted octahedral (NCERT)', 'calling XeF6 a regular octahedron'),
'VS07': ('Isoelectronic species are isostructural', 'same number of atoms + same total valence electrons = same Lewis structure and shape (CH4, NH4+, BH4-; CO, CN-; CO3^2-, NO3^-)', 'judging by the central atom or the charge'),
'VS08': ('Axial vs equatorial bonds in a trigonal bipyramid', 'axial bonds feel three 90 degree bond-pair repulsions, equatorial only two: axial P-Cl bonds in PCl5 are longer; SF4 and ClF3 have unequal bonds', 'thinking all five P-Cl bonds are equal'),
'VS10': ('Bond angle: lone-pair rule', 'same steric number: each extra lone pair squeezes the angle (lp-lp > lp-bp > bp-bp): CH4 109.5 > NH3 107 > H2O 104.5', 'thinking lone pairs widen angles'),
'VS11': ('Bond angle: end-atom electronegativity', 'same centre and lone pairs: more electronegative end atoms pull bond pairs away from the centre, less repulsion, smaller angle: NH3 107 > NF3 102, H2O > F2O', 'thinking bigger end atoms or more electronegative ones widen the angle'),
'VS12': ('Bond angle: centre atom down a group', 'same shape: a larger, less electronegative centre holds bond pairs farther apart, smaller angle: NH3 107.8 > PH3 93.6 (NCERT), H2O > H2S', 'thinking the larger centre gives the larger angle'),
'VS13': ('Bond angle across different electron geometries', 'compare the base angle of the electron geometry first (180 > 120 > 109.5 > 90): SO2 (about 119) > H2O; BF3 120 > PF3 > ClF3', 'ranking only by lone-pair count across different steric numbers'),
'HY01': ('Hybridisation from steric number 2-4 (sp, sp2, sp3)', 'hybrid orbitals = sigma bonds + lone pairs on the atom: 2 sp, 3 sp2, 4 sp3 (pi bonds do not count)', 'counting pi bonds, or using the number of atoms only'),
'HY02': ('Hybridisation with d orbitals (sp3d, sp3d2, sp3d3)', 'steric number 5 = sp3d (dz2), 6 = sp3d2 (dz2 and dx2-y2), 7 = sp3d3', 'ignoring lone pairs (SF4 as sp3) or using the wrong d orbitals'),
'HY03': ('Change of hybridisation in a reaction', 'adding a new sigma bond to an electron-deficient centre changes its hybridisation (BF3 sp2 -> BF4- sp3); a lone pair turning into a bond pair (NH3 -> NH4+) does not', 'thinking protonation changes hybridisation'),
'HY04': ('Counting hybrid orbitals in a molecule', 'every hybridised atom contributes all its hybrid orbitals (used and lone-pair): benzene 6 C x 3 = 18 sp2', 'counting only the bonds formed'),
'VB01': ('Counting sigma and pi bonds', 'every single bond 1 sigma; double 1 sigma + 1 pi; triple 1 sigma + 2 pi; count C-H bonds too', 'forgetting C-H sigma bonds or counting a double bond as 2 sigma'),
'VB02': ('Orbital overlap: positive, negative, zero; sigma vs pi', 'in-phase overlap bonds, out-of-phase (negative) overlap does not, zero overlap = wrong symmetry/orientation; sigma by end-on overlap, stronger than pi (sideways)', 'calling zero overlap an out-of-phase overlap'),
'MO01': ('MO bond order from electron count (and existence)', 'BO = (N_b - N_a)/2 with the MO filling order; BO = 0 means the molecule does not exist (He2, Be2, Ne2)', 'using 2p electrons only, or Nb and Na swapped'),
'MO02': ('Heteronuclear diatomic handled by the homonuclear MO order (CO, NO+, CN-); the question must state this assumption (not in NCERT)', 'a heteronuclear diatomic has the bond order of the homonuclear species with the same total electrons (CO, CN-, NO+ like N2: 3; NO like O2+: 2.5)', 'using the electron count of one atom only'),
'MO03': ('Magnetism of O2-type species (pi* electrons)', 'for O2, F2 and their ions count electrons in the two pi*2p orbitals (Hund): O2 2, O2+ and O2- 1, O2^2- 0 unpaired; includes oxide / peroxide / superoxide magnetism (old MO09 merged here, audit 28 Nov)', 'pairing the two pi* electrons of O2'),
'MO04': ('Magnetism exception: B2 and C2 (N2-type ordering)', 'up to 14 electrons pi2p lies below sigma2p_z: B2 has two unpaired pi electrons (paramagnetic), C2 is diamagnetic', 'using the O2 ordering, which makes B2 diamagnetic and C2 paramagnetic'),
'MO06': ('LCAO conditions and number of MOs', 'combining AOs need similar energy, the same symmetry about the axis and good overlap; n AOs give n MOs, half antibonding (2s, 2p of two atoms: 8 MOs, 4 antibonding)', 'thinking 2p_x mixes with 2p_z, or counting 4 MOs'),
'MO07': ('MO wave functions and electron density', 'sigma = psi_A + psi_B (density between nuclei), sigma* = psi_A - psi_B (node between nuclei); pi has density above and below the axis, pi* has an extra node', 'thinking a pi bonding MO has density on the axis'),
'MO08': ('Spin-only magnetic moment of a diatomic species', 'mu = sqrt(n(n+2)) BM with n = unpaired electrons from the MO configuration (1.73 BM = 1 unpaired)', 'using n instead of sqrt(n(n+2))'),
'PO01': ('Zero or non-zero dipole moment from symmetry', 'bond dipoles cancel in symmetric shapes (linear AB2, trigonal planar AB3, tetrahedral AB4, square planar, octahedral); any lone pair shape or mixed ligands is polar', 'calling CO2 or BF3 polar, or CHCl3 non-polar'),
'PO02': ('Dipole moment exception: NH3 vs NF3 (lone-pair moment)', 'in NH3 the lone-pair moment adds to the bond moments (4.90e-30 C m), in NF3 it opposes them (0.80e-30 C m), although F is more electronegative', 'using electronegativity alone: NF3 > NH3'),
'PO03': ('Net dipole moment as a vector sum of bond moments', 'resultant of bond moments at angle theta: mu = sqrt(mu1^2 + mu2^2 + 2 mu1 mu2 cos theta); also mu = q x d', 'adding bond moments as numbers'),
'CC01': ("Fajans' rules: covalent character of an ionic bond", 'smaller, more highly charged cation polarises more; larger anion is more polarisable: CaI2 more covalent than CaF2, BeCl2 most covalent of the alkaline-earth chlorides', 'thinking a larger anion gives more ionic character'),
'HB01': ('Hydrogen bonding raises boiling point (H on F, O, N)', 'H-bonding needs H on F, O or N; it makes HF, H2O, NH3 boil far higher than the next hydrides (HCl, H2S, PH3)', 'putting H2S above H2O or using molar mass'),
'HB02': ('Intramolecular vs intermolecular H-bond', 'an intramolecular H-bond (o-nitrophenol) stops association: lower boiling point, more volatile than the para isomer', 'thinking the ortho isomer is more associated'),
'HB03': ('Strength of hydrogen bonds by electronegativity', 'the more electronegative the atom holding H and accepting it, the stronger the H-bond: F-H...F > O-H...O > N-H...N', 'ordering by atom size'),
'HB04': ('Extent of H-bonding in solid, liquid, gas', 'H-bonding is maximum in the solid, less in the liquid, minimum in the gas (NCERT)', 'thinking the liquid has more H-bonds than ice'),
'IM01': ('Dispersion forces grow with molecular size (kept as a NCERT Class 12 data trend; ranking of force types stays OUT_SOM)', 'among similar non-H-bonded molecules London forces grow with size: HCl < HBr < HI in boiling point (HF above all by H-bonding)', 'putting HF lowest'),
}
OUT = {
'OUT_PBLOCK': 'p-block chapter fact about one compound (solid PCl5 ionic, aqueous Al3+ octahedral, B2H6 adducts, N-oxide bond types, P-O-P counts, ClF5 state): goes in the p-block test',
'OUT_SBLOCK': 'hydration / ionic mobility of alkaline-earth ions, and finding oxide / peroxide / superoxide from a formula: s-block chapter',
'OUT_COORD': 'needs coordination chemistry (CuSO4.5H2O, d-ion paramagnetism): outside this test by the brief',
'OUT_GOC': 'organic resonance, carbocation shape or packing (GOC): outside this test by the brief',
'OUT_SOM': 'distance dependence and ranking of intermolecular forces: States of Matter, not in the NTA 2024+ syllabus (last asked 2021)',
'OUT_NOTNCERT': 'not stated in NCERT Class 11 (back-bonding in BX3, H2O2 vs O2F2 bond lengths, ice coordination number 4, cellulose vs nylon drying, dipole-moment rankings that need values outside NCERT Table 4.5 such as HBr, H2S, CHCl3 vs NF3)',
}
RULES = [  # (type, skill prefix, regex or None); first match wins
 ('VS11', 'Bond angle', r'F_2O|NF_3'), ('VS13', 'Bond angle', r'BF_3|SO_2'), ('VS12', 'Bond angle', r'PH_3|H_2S'), ('VS10', 'Bond angle', None),
 ('BP01', 'Bond energy', r'potential energy curve for the'), ('OUT_SOM', 'Bond energy', r'intermolecular potential'), ('BP03', 'Bond energy', r'C-Cl'), ('BP04', 'Bond energy', None),
 ('KL08', 'Bond length', r'methyl acetate'), ('OUT_GOC', 'Bond length', r'C-Cl'), ('OUT_NOTNCERT', 'Bond length', None),
 ('MO01', 'Bond order and stability', r'process|anion formation'), ('MO02', 'Bond order and stability', r'CN|NO\^|CO\b|CO,|acetylide'), ('MO01', 'Bond order and stability', None),
 ('MO01', 'Heteronuclear', r'Statement'), ('MO02', 'Heteronuclear', None),
 ('MO01', 'MO configuration', r'incoming electron'), ('MO06', 'MO configuration', r'takes place only when|linear combination|total number of (anti bonding )?molecular orbitals'),
 ('MO07', 'MO configuration', r'pictorial|psi|electron density'), ('MO01', 'MO configuration', None),
 ('MO08', 'Magnetic behaviour', r'B\.M|BM'), ('OUT_COORD', 'Magnetic behaviour', r'Cu\^'), ('MO03', 'Magnetic behaviour', r'oxide|KO_2'), ('MO04', 'Magnetic behaviour', r'B\}?_\{?2|C_2'), ('MO03', 'Magnetic behaviour', None),
 ('OUT_GOC', 'Comparing dipole', r'overset'), ('PO02', 'Comparing dipole', r'NF_3'), ('PO03', 'Comparing dipole', None), ('PO01', 'Polarity', None),
 ('KL07', 'Exceptions to the octet', r'NCl_5'), ('KL06', 'Exceptions to the octet', r'deficient|exceptions to octet'), ('KL05', 'Exceptions to the octet', None),
 ('CC01', 'Fajans', None), ('CC01', 'Ionic vs covalent', None), ('KL04', 'Formal charge', None),
 ('VS08', 'Geometry of specific', r'unequal'), ('VS06', 'Geometry of specific', r'XeF_5\]|IF_7|pentagonal'), ('OUT_PBLOCK', 'Geometry of specific', r'room temperature'),
 ('VS04', 'Geometry of specific', r'AX_4Y|XeO'), ('VS02', 'Geometry of specific', r'I_3'), ('VS03', 'Geometry of specific', None),
 ('HY03', 'Hybridisation and properties', r'reaction'), ('HY01', 'Hybridisation and properties', None),
 ('HY04', 'Hybridisation of the central', r'benzene'), ('HY03', 'Hybridisation of the central', r'Lewis acid'), ('HY01', 'Hybridisation of the central', None),
 ('VS08', 'Hybridisation with d', r'different bond lengths'), ('VS04', 'Hybridisation with d', r'XeOF_4'), ('HY02', 'Hybridisation with d', None),
 ('OUT_SBLOCK', 'Hydration', None), ('IB01', 'Lattice', None), ('IB01', 'Properties of ionic', None),
 ('HB02', 'Hydrogen bonding', r'nitro|ntramolecular'), ('OUT_NOTNCERT', 'Hydrogen bonding', r'ice crystal|cotton'), ('HB04', 'Hydrogen bonding', r'forms of water'),
 ('HB03', 'Hydrogen bonding', r'bond strength'), ('OUT_COORD', 'Hydrogen bonding', r'CuSO'), ('HB01', 'Hydrogen bonding', None),
 ('IM01', 'Van der Waals', r'hydrogen halides'), ('OUT_GOC', 'Van der Waals', r'aromatic'), ('OUT_SOM', 'Van der Waals', None),
 ('KL01', 'Lewis structures and valence', r'oxidation number'), ('VS07', 'Lewis structures and valence', r'pairs among'), ('KL02', 'Lewis structures and valence', None),
 ('KL08', 'Resonance', None), ('VS07', 'Isostructural', None),
 ('PO01', 'Lone pair and bond pair', r'dipole'), ('KL02', 'Lone pair and bond pair', r'ozone|Lewis dot'), ('VS04', 'Lone pair and bond pair', r'Xe'),
 ('VS05', 'Lone pair and bond pair', r'_3\^-|BF_4\^-|ClO_3\^-'), ('VS02', 'Lone pair and bond pair', r'T-shaped|BrF_3'), ('VS01', 'Lone pair and bond pair', None),
 ('OUT_PBLOCK', 'Shapes of molecules', r'solid state|Aluminium|NaH'), ('VS08', 'Shapes of molecules', r'PCl_5'), ('OUT_GOC', 'Shapes of molecules', r'carbocation'),
 ('VS02', 'Shapes of molecules', r'SF_4|ClF_3|two lone pairs|trigonal bipyramidal'), ('VS05', 'Shapes of molecules', r'linear'), ('VS03', 'Shapes of molecules', r'square pyramidal'),
 ('VS04', 'Shapes of molecules', r'pyramidal|bent'), ('VS01', 'Shapes of molecules', None),
 ('BP04', 'Mixed', r'dissociation enthalpy'), ('VS11', 'Mixed', r'F_2O'), ('PO02', 'Mixed', r'NF_3'), ('VS08', 'Mixed', r'unequal'), ('VS10', 'Mixed', r'CH_4'), ('VS03', 'Mixed', r'XeF_4'), ('VS01', 'Mixed', None),
 ('OUT_NOTNCERT', 'Overlap', r'back donation'), ('VB02', 'Overlap', None), ('VB01', 'Sigma and pi', None), ('OUT_PBLOCK', 'Types of bonds', None),
]
def classify(r):
    for t, pre, rx in RULES:
        if r['skill'].startswith(pre) and (rx is None or re.search(rx, r['question'])):
            return t
    return None
if __name__ == '__main__':
    rows = [r for r in csv.DictReader(open(SRC)) if r['exam'] == 'JEE Main' and r['subject'] == 'Chemistry' and r['chapter'] == CH]
    by = collections.defaultdict(list); un = []
    for r in rows:
        t = classify(r)
        (by[t].append(r) if t else un.append(r))
    def stat(t):
        ys = sorted(int(r['year'][:4]) for r in by[t] if r['year'][:4].isdigit())
        imp = sum(0.8 ** (2026 - y) * (1.25 if y >= 2025 else 1) for y in ys)
        return ys, imp
    out = []
    for t, (name, idea, trap) in T.items():
        ys, imp = stat(t)
        out.append(dict(id=t, name=name, deciding_idea=idea, trap=trap, n_all=len(ys), n_2019_26=sum(y >= 2019 for y in ys),
                        years=dict(collections.Counter(ys)), last=max(ys) if ys else None, importance=round(imp, 3),
                        asked_2019_26=any(y >= 2019 for y in ys)))
    out.sort(key=lambda x: -x['importance'])
    outs = [dict(id=k, reason=v, n_all=len(stat(k)[0]), n_2019_26=sum(y >= 2019 for y in stat(k)[0])) for k, v in OUT.items()]
    json.dump(dict(chapter=CH, source='Bhokal JEE Main Chemistry: ' + CH, types=out, out_of_test=outs,
                   unclassified=len(un)), open(os.path.join(D, 'types.json'), 'w'), indent=1)
    for o in out:
        print(f"{o['id']:5} {o['importance']:6.2f} {o['n_2019_26']:3} {o['n_all']:3} last {o['last']}  {o['name'][:60]}")
    for o in outs: print(o['id'], o['n_2019_26'], o['n_all'])
    print('unclassified', len(un), collections.Counter(r['skill'][:30] for r in un).most_common(8))
