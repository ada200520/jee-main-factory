import os as _os; PACK = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..'))  # the pack folder
# Writes types.json + types.md for THIS test from the final map (type_maps/differential-equations, read-only) + the scope decisions.
# Adapted from tests/vector-algebra/make_types.py.
import json, os
D = os.path.dirname(os.path.abspath(__file__))
M = json.load(open(PACK + '/type_maps/differential-equations/types.json'))
BEYOND = {'DE03', 'DE04', 'DE34'}   # formation of DEs / second order: dropped from the 2024 NTA text, asked 2024-25: kept, tagged beyond_nta_text
OUT = {'DE02': 'order and degree of the DE of a family = formation of DEs (dropped from the 2024 NTA text); last asked 2021, so OUT by the owner rule (keep only if asked since 2024)',
       'DE33': 'order = number of essential constants = formation of DEs (dropped from the 2024 NTA text); never asked (n_all 0), so OUT'}
COMBOS = [['DE01', 'DE32'], ['DE06', 'DE28'], ['DE09', 'DE31'], ['DE10b', 'DE24'], ['DE14', 'DE25a'], ['DE11a', 'DE13'],
          ['DE11b', 'DE27'], ['DE11c', 'DE30'], ['DE15', 'DE23b'], ['DE16a', 'DE25b'], ['DE18c', 'DE29'], ['DE20', 'DE23a']]
WHY = {('DE01', 'DE32'): 'one MCQ "which equation has degree 4": the key needs the fractional power cleared; one distractor fails only on sin(y\') (degree not defined).',
       ('DE06', 'DE28'): 'the functional equation gives f = e^(2x); the DE dy/dx = 1/(1 + f) is then a pure integral that needs the split 1 - e^(2x)/(1 + e^(2x)).',
       ('DE09', 'DE31'): 'contrast set: one reading, two rate laws (shifted exponential vs square-root law with a finite emptying time).',
       ('DE10b', 'DE24'): 'dy + dx/x = d(y + ln x) makes it separable; then the extremum and the max/min check.',
       ('DE14', 'DE25a'): 'the circle condition fixes the parameters; the area is pi r^2 (geometry, no integration).',
       ('DE11a', 'DE13'): 'shift the origin to the intersection of the lines, then y = vx with partial fractions (separate questions would repeat the y = vx step).',
       ('DE11b', 'DE27'): 'the limit is x f\'(x) - f(x); that DE is homogeneous with f/x inside cos^2.',
       ('DE11c', 'DE30'): 'the tangent\'s y-intercept y - x y\' equals OP = sqrt(x^2 + y^2): a degree-1 homogeneous equation with a radical.',
       ('DE15', 'DE23b'): 'constant-P linear equation, then the 0 x infinity limit of e^(2x) y (only the constant survives, fixed by y(0)).',
       ('DE16a', 'DE25b'): 'IF sec x; then the integral of the solution over symmetric limits (odd part drops).',
       ('DE18c', 'DE29'): 'differentiate the integral equation (hidden value f(e) = 2); the DE has P = 1/(x ln x), IF = ln x.',
       ('DE20', 'DE23a'): 'Bernoulli with z = 1/y; the limit condition (not a point) fixes the constant.'}
where = {}
tf = os.path.join(D, 'differential_equations_chapter_test.json')
if os.path.exists(tf):
    for q in json.load(open(tf))['questions']:
        for t in q['type_ids']: where[t] = q['number']
MERGED = {'DE18a': 'DE16a'}   # audit 28 Nov: P = k g'/g with IF g^k is one deciding idea; DE18a folded into DE16a (its IF step is scored in Q13)
kept = []
for t in sorted(M['types'], key=lambda t: -t['importance']):
    if t['id'] in OUT or t['id'] in MERGED: continue
    t = dict(t); t['beyond_nta_text'] = t['id'] in BEYOND; t['test_q'] = where.get(t['id'])
    if t['id'] in BEYOND: t['in_syllabus'] = 'no'
    kept.append(t)
T = len(kept)
out = dict(chapter=M['chapter'], subject=M['subject'], slug='differential-equations', source='type_maps/differential-equations/types.json (final map; in_syllabus of DE03, DE04, DE34 set to "no", see changes)',
           T_in_scope=T, N=30, duration_minutes=120, N_rule=f'nearest ten of {T}/1.25 = {T/1.25:.1f} -> 30',
           combos=COMBOS, out_of_test=[dict(id=k, name=next(t['name'] for t in M['types'] if t['id'] == k), reason=v) for k, v in OUT.items()],
           merged=[dict(id=k, into=v, reason='P = k g\'/g with IF = g^k is one deciding idea (audit 28 Nov); scored once, in Q13') for k, v in MERGED.items()], dropped=[], changes_to_map=['DE18a merged into DE16a (same deciding idea: P = k g\'/g, IF = g^k); its slot now tests DE26 (uniqueness), which Q5 did not really test.', 'DE03, DE04 (formation of DEs) and DE34 (second-order equation): in_syllabus "yes" -> "no" (not in the 2024 NTA text); kept because asked in 2024 / 2024 / 2025; tagged beyond_nta_text.'],
           types=kept)
json.dump(out, open(os.path.join(D, 'types.json'), 'w'), indent=1, ensure_ascii=False)
L = ['# Differential Equations chapter test: type map for this test (JEE Main, Mathematics)', '',
 f"Source: the final map `type_maps/differential-equations/types.json` (45 types, 225 Bhokal questions placed). Scope = {T} types: every map type except DE02 and DE33 (formation of DEs, not asked since 2024), with DE18a merged into DE16a. DE03 and DE04 (formation, asked 2024) and DE34 (second-order equation, asked 2025) are outside the 2024 NTA text: kept and tagged `beyond_nta_text`. DE30, DE31, DE32 (n_all 0) are in the syllabus and clearly testable: kept, each inside a combo.",
 f"N = nearest ten of {T}/1.25 = {T/1.25:.1f} -> **30 questions, 120 minutes**. 30 slots for {T} types: 12 questions carry two types each (40% layered, under the 45% limit); every other question carries one type. No type dropped.", '',
 '## Combos (two types in one question, chosen so no deciding step is scored twice)',
 *[f"- {a} + {b}: {WHY[(a, b)]}" for a, b in COMBOS], '',
 '## Decided OUT of this test',
 *[f"- {o['id']} {o['name']}: {o['reason']}" for o in out['out_of_test']], '',
 '## Changes to the map',
 '- DE03, DE04, DE34: in_syllabus "yes" -> "no" in this copy (formation of DEs and second-order equations are not in the 2024 NTA text); kept because JEE asked them in 2024-25 (owner rule); questions tagged `beyond_nta_text`.',
 '- DE18a merged into DE16a (audit 28 Nov 2026): both are "P = k g\'/g, so IF = g^k"; a student who does one does the other. Its IF step is scored in Q13. The freed slot (Q16) now tests DE26 (distinct solutions never meet), which Q5 did not really test (the initial point fixes the sign).',
 '- Overlaps noted, not merged (no spare in-syllabus map type to fill a freed slot): DE11a/DE11b/DE11c share the deciding step y = vx and differ only in the standard integral left after it; each test question carrying them is saved by its second type (Q9 shift of origin, Q10 the limit, Q11 the tangent intercept). DE15 and DE18c also use IF = g^k; their questions (Q26, Q27) score a second type (long-run limit, hidden value of an integral equation).',
 '- Judgement notes (no change): Bernoulli (DE20) and z = f(y) (DE21) are kept as in-syllabus (they reduce to the linear form the syllabus names; asked every year). DE14 (circle condition) needs only the d(x^2 + y^2)-type grouping, so it is not tested twice with DE10b (whose question uses d(y + ln x)). DE06 is kept apart from DE07 (the map teacher flag): its question has no y on the right at all.', '',
 '| rank | id | type | deciding idea | trap | 2019-26 | last | importance | beyond NTA text | test Q |', '|---|---|---|---|---|---|---|---|---|---|']
for i, t in enumerate(kept, 1):
    L.append(f"| {i} | {t['id']} | {t['name']} | {t['deciding_idea']} | {t['trap']} | {t['n_2019_26']} | {t['last']} | {t['importance']} | {'yes' if t['beyond_nta_text'] else ''} | {('Q' + str(t['test_q'])) if t['test_q'] else '-'} |")
open(os.path.join(D, 'types.md'), 'w').write('\n'.join(L) + '\n')
print(T, 'types; in test:', len(where))
