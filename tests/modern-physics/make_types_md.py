# Writes types.md from types.json + the test JSON (which question covers each type).
import json
T = json.load(open('types.json')); Q = json.load(open('modern_physics_chapter_test.json'))['questions']
where = {t: q['number'] for q in Q for t in q['type_ids']}
DROP = {'NU15': 'not in the test: last asked 2022, outside the NTA syllabus text (audit item 11, coordinator 27 Nov)'}
L = ['# Modern Physics type map (JEE Main, Bhokal: Dual Nature 171 + Atoms 112 + Nuclei 98 questions)', '',
 f"Built by type_map.py (skill + keyword classifier, 0 unclassified): {len(T['types'])} types, {len(where)} in the test (each once). Importance = sum 0.8^(2026-year), x1.25 for 2025-26.",
 'Split checks: photoelectric split into one-wavelength Einstein / wave-expression / two-light elimination / speed ratio / observations / graph / photocurrent / magnetic field; de Broglie into energy change / same K / same V (charge enters: exception) / equal lambda / photon vs particle / momentum conservation / thermal / E field vs B field (exception); Bohr into r,v scaling / K-U-E / L quantisation / orbit waves / period-current / other potentials / muon / series minimum / excitation by electron vs photon (exception) / collision with momentum / recoil / capture; decay family into law / activity / mean life / parallel / two samples / successive.',
 'Merges: stopping potential numeric = Einstein (DN05); I-V curves = observations (DN10); Davisson-Germer = wave/particle evidence (DN22); decay-fraction intervals and ln R vs t = decay law (NU12); audit 27 Nov: frequency-multiplied (old DN09) into DN07, ionisation/excitation from a level (old AT14) into AT09.',
 'Scope: radioactivity is not in the NTA 2024+ syllabus text but was asked in 2025-26 -> kept except NU15. Characteristic X-rays / Moseley left out; X-ray cut-off kept (photon energy).', '',
 '| rank | id | type | deciding idea | usual trap | 2019-26 | all | last | importance | test Q |', '|---|---|---|---|---|---|---|---|---|---|']
for i, t in enumerate(T['types'], 1):
    L.append(f"| {i} | {t['id']} | {t['name']} | {t['deciding_idea']} | {t['trap']} | {t['n_2019_26']} | {t['n_all']} | {t['last']} | {t['importance']} | {('Q' + str(where[t['id']])) if t['id'] in where else DROP[t['id']]} |")
open('types.md', 'w').write('\n'.join(L) + '\n')
print('types.md', len(T['types']), 'types,', len(where), 'in test')
