# Writes types.md from types.json + the test JSON (which question covers each type). Adapted from tests/modern-physics/make_types_md.py.
import json
T = json.load(open('types.json')); Q = json.load(open('chemical_bonding_chapter_test.json'))['questions']
where = {t: q['number'] for q in Q for t in q['type_ids']}
L = ['# Chemical Bonding type map (JEE Main, Bhokal: 242 questions, about 195 from 2019-26)', '',
 f"Built by type_map.py (skill + keyword classifier, 0 unclassified): {len(T['types'])} types, {len(where)} in the test (each once). Importance = sum 0.8^(2026-year), x1.25 for 2025-26.",
 'Pilot fixes: bond angle split into VS10 lone-pair rule / VS11 end-atom electronegativity / VS12 centre atom (plus VS13 across electron geometries); pilot CB-27 "bond order and magnetism together" is a combo, dissolved into MO01 + MO03 (+ BP02 for bond length). Audit 28 Nov: MO05 (bond order up or down on adding/removing an electron) merged into MO01; MO09 (oxide/peroxide/superoxide magnetism) merged into MO03, its anion-from-formula step is s-block (OUT_SBLOCK). MO02 = heteronuclear diatomic handled by the homonuclear MO order; its question states that assumption. IM01 kept only as a NCERT Class 12 data trend (hydrogen-halide boiling points); ranking of force types stays OUT_SOM. Normal rule vs exception pairs: MO03 (O2-type) vs MO04 (B2/C2, N2-type order); BP03 (size rule) vs BP04 (F2 exception); PO01 (symmetry) vs PO02 (NH3/NF3 lone-pair moment); KL06 vs KL07 octet exceptions.',
 'Merges: isoelectronic bond-order shortcut for heteronuclear species = MO02; electrons in bonding MOs / pi* counts = MO01; "AB4 polar geometry" = PO01; Lewis bond counts (Cl=O in HClO4) = KL02; canonical-form counting = KL08; hydrogen-bond condition = HB01; Fajans cation and anion sides = CC01 (pseudo-noble-gas exception never asked 2019-26).',
 'BP02 and VS12 show 0 primary hits: both are asked as the second idea (bond length from MO bond order 2019/2020/2026; group-15 hydride angles 2026 p-block paper) and the brief demands the 13C split.', '',
 '## Decided OUT of this test (asked under this Bhokal chapter, decided once)', '']
for o in T['out_of_test']:
    L.append(f"- {o['id']} ({o['n_2019_26']} asked 2019-26, {o['n_all']} all years): {o['reason']}")
L += ['', '| rank | id | type | deciding idea | usual trap | 2019-26 | all | last | importance | test Q |', '|---|---|---|---|---|---|---|---|---|---|']
for i, t in enumerate(T['types'], 1):
    L.append(f"| {i} | {t['id']} | {t['name']} | {t['deciding_idea']} | {t['trap']} | {t['n_2019_26']} | {t['n_all']} | {t['last']} | {t['importance']} | Q{where[t['id']]} |")
open('types.md', 'w').write('\n'.join(L) + '\n')
print('types.md', len(T['types']), 'types,', len(where), 'in test')
