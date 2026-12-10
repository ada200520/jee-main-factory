import os as _os; PACK = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..'))  # the pack folder
# Writes types.json + types.md for THIS test from the final map (type_maps/determinants, read-only) + the scope decisions.
# Adapted from tests/straight-lines/make_types.py.
import json, os
D = os.path.dirname(os.path.abspath(__file__))
M = json.load(open(PACK + '/type_maps/determinants/types.json'))
DROPPED = {'DT01': 'the reviewer\'s first "drop first" type: a Matrices-chapter idea (commuting / symmetric products; the Matrices chapter gets its own later map), 0 questions in 2019-26 (last 2011), importance 0.047; keeping it would need an 8th combo, and every natural partner (DT35) made its idea non-deciding'}
COMBOS = [['DT24c', 'DT25', 'one parameter on both sides; the roots of Delta = 0 are put back: one gives infinitely many solutions, the other none (the two types share the "put each root back" step, so they are asked together, once)'],
          ['DT27', 'DT28', 'non-trivial solution iff Delta = 0, and Delta simplifies to the G.P. relation b^2 = ac'],
          ['DT20', 'DT19', 'C = |A| I from the cofactor identity gives |A|; then an entry of A^-1 through the transposed cofactor'],
          ['DT02', 'DT05', 'AA^T = 10I (orthogonal rows of length sqrt 10), then count by the sign of |A|'],
          ['DT04', 'DT03', 'roots of |A - xI| = 0 give tr A and |A| (Cayley-Hamilton), then reduce A^6'],
          ['DT33', 'DT15', 'coefficients of a determinant polynomial: a0 = Delta(0), a1 = Delta\'(0) row by row (DT15\'s derivative step), top coefficient from the highest powers'],
          ['DT09', 'DT16', 'equal row sums take out (a + 2b), then the maximum on the constraint a + b = 6 is at an end, not at the diagonal matrix']]
where = {}
tf = os.path.join(D, 'determinants_chapter_test.json')
if os.path.exists(tf):
    for q in json.load(open(tf))['questions']:
        for t in q['type_ids']: where[t] = q['number']
kept = []
for t in sorted(M['types'], key=lambda t: -t['importance']):
    if t['id'] in DROPPED: continue
    t = dict(t); t['beyond_nta_text'] = False; t['test_q'] = where.get(t['id']); kept.append(t)
T = len(kept)
out = dict(chapter=M['chapter'], subject=M['subject'], slug='determinants', source='type_maps/determinants/types.json (final map, unchanged)',
           T_in_scope=T, N=30, duration_minutes=120, class_='12', N_rule=f'nearest ten of {T}/1.25 = {T/1.25:.1f} -> 30 (120 min)',
           combos=[c[:2] for c in COMBOS], out_of_test=[],
           dropped=[dict(id=k, name=next(t['name'] for t in M['types'] if t['id'] == k), reason=v) for k, v in DROPPED.items()],
           changes_to_map=[], types=kept)
json.dump(out, open(os.path.join(D, 'types.json'), 'w'), indent=1, ensure_ascii=False)
L = ['# Determinants chapter test: type map for this test (JEE Main, Mathematics)', '',
 f"Source: the final map `type_maps/determinants/types.json` (38 types, all in_syllabus yes). Scope = {T} types: all 38 minus DT01 (dropped, below). DT33-DT35 (n_all 0, added by the reviewer, clearly testable) are kept; DT04 (Cayley-Hamilton, reviewer: unsure) is kept. No type is beyond the NTA text.",
 f"N = nearest ten of {T}/1.25 = {T/1.25:.1f} -> **30 questions, 120 minutes**, class 12. 30 slots for {T} types: 7 questions carry two types each; every other question carries one.",
 'Q065 and Q143 of the map files (flawed / cut off) were not used. Every question is new; the 2019-26 stems of every type were read (200 characters) to avoid the same data, frame or answer.', '',
 '## Combos (two types in one question, chosen so no deciding step is scored twice)', *[f"- {a} + {b}: {why}." for a, b, why in COMBOS], '',
 '## Dropped', *[f"- {o['id']} {o['name']}: {o['reason']}." for o in out['dropped']], '',
 '## Changes to the map', '- None. (DT24c and DT25 share their deciding step, "put each root of Delta = 0 back"; instead of merging them in the map they are asked together in one question.)',
 '- Judgement notes (shared tools, not shared deciding steps): every system question computes a determinant; DT24a, DT24b and DT26 all use a row dependence, but DT24a fixes one coefficient then one constant (Delta = 0, then Delta_z = 0), DT24b needs the constants to fix two coefficients, and DT26 has Delta = 0 for every m and decides consistency from the constants only. DT27 (non-trivial iff Delta = 0) is also the last step of DT29 and DT30, whose deciding steps are the ratio cross product and spotting (A - 2I)X = 0. DT21 has no scalar inside any adjoint, so |kA| = k^n |A| (DT18) is scored only in DT18. DT22 is the only question that needs adj(adj A) = |A|^(n-2) A as a matrix.', '',
 '| rank | id | type | deciding idea | trap | 2019-26 | last | importance | test Q |', '|---|---|---|---|---|---|---|---|---|']
for i, t in enumerate(kept, 1):
    L.append(f"| {i} | {t['id']} | {t['name']} | {t['deciding_idea']} | {t['trap']} | {t['n_2019_26']} | {t['last']} | {t['importance']} | {('Q' + str(t['test_q'])) if t['test_q'] else '-'} |")
open(os.path.join(D, 'types.md'), 'w').write('\n'.join(L) + '\n')
print(T, 'types; in test:', len(where))
