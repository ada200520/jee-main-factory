# Modern Physics chapter test: whole-test audit (27 Nov 2026)

Files audited (not edited): `tests/modern-physics/types.md`, `tests/modern-physics/modern_physics_chapter_test.json`.
Every key, worked solution, option value and numerical slip value was recomputed: all 40 keys are right, and every distractor value matches the mistake its `option_ideas`/`slip_answers` names.

## 1. Hidden repeats (4)

1. **Q36 and Q37: the same "macroscopic amount" idea (NU07) twice.** Q36 asks for the energy from *one mole* of He-4 (mass defect x N_A x c^2); Q37 asks for the energy from 2.35 mg of U-235 (energy per event x number of nuclei). The per-mole/per-mass scaling is the same deciding step. **Fix:** make Q36 per nucleus: "The binding energy per nucleon of He-4 is ______ x 10^-2 MeV (1 u = 931.5 MeV/c^2)" -> 0.030376 x 931.5 / 4 = 7.074 MeV, answer 707; slips: 2829 (forgot /4, MeV x 100 = total BE 28.29 MeV), 643 (4 proton masses: 0.027598 x 931.5 / 4). Keeps NU04 + NU03, drops the second NU07.
2. **Q4 and Q5: the same two facts.** Q5's correct statements I (no time lag) and IV (K_max independent of intensity) are Q4's statements III and II. A student who solves Q4 gets Q5 free. **Fix:** rewrite Q5 with other phenomena, e.g. I. polarisation of light, II. Davisson-Germer electron diffraction, III. existence of a threshold frequency below which no electrons come out at any intensity, IV. X-ray cut-off wavelength fixed by the tube voltage alone; ask "which need the photon picture of light" -> III and IV. Distractors: III only (missed cut-off), II and III (Davisson-Germer as photon evidence), I and II (swapped).
3. **Q30 and Q31: the same two-equation elimination.** Q31 gives two (nu, V_0) points on one metal and asks phi: it is Q30's "write Einstein for both lights and eliminate" with h/e as the second unknown. DN11's own deciding idea (slope h/e is the same for every metal; nu-intercept = nu_0) is never tested. **Fix:** make Q31 a real graph question: "V_0-nu lines of metals X and Y are parallel; X cuts the nu-axis at 5.0 x 10^14 Hz; Y gives V_0 = 1.30 V at 8.0 x 10^14 Hz; slope of X is 4.125 x 10^-15 V s. Work function of Y in units of 10^-2 eV" -> phi_Y = 3.30 - 1.30 = 2.00 eV, x = 200 (slips: 206 = took Y's threshold as X's, 330 = h nu).
4. **Q16 and Q21: same He+ level-energy arithmetic and the same Z^2 trap.** Both use He+ with 54.4/n^2 and subtract levels; Q21's distractor A ("forgot Z^2") is AT13's trap, already Q16's type. Worse, see item 10: Q21's key equals the hydrogen ground-state numbers. **Fix:** move Q21 to Li2+ (Z = 3), state n = 2: ionise 122.4/4 = 30.6 eV, excite 2->4 = 30.6 - 7.65 = 22.95 eV. Options: 30.6 and 22.95 (key); 3.4 and 2.55 (forgot Z^2); 122.4 and 22.95 (ionised from ground state); 122.4 and 114.75 (both from n = 1).

## 2. Wrong merges / splits in the type map (3)

5. **DN09 is not a separate type from DN07.** "Frequency multiplied, K_max grows more than in proportion" is exactly DN07's deciding idea (phi stays fixed, so K is not proportional to photon energy); DN07's own trap is DN09's idea. Merge test: a student who solves DN07 solves DN09. **Fix:** merge DN09 into DN07 in `types.md`/`types.json`; Q6 then carries DN08 only (its speed-ratio step is the new idea), no question text change needed.
6. **AT14 duplicates AT09.** Ionisation from level n is the transition n -> infinity of AT09 (energy difference of levels); "using the ground-state value" is a reading slip, not an exception. **Fix:** merge AT14 into AT09 (or keep AT14 only if its question tests something AT09 does not; after item 4 Q21 still fits AT09 + AT13).
7. **AT10 and AT11 overlap in the test.** Q19 (AT11) needs "longest = first line, shortest = limit"; Q33 (AT10) again needs "first line of Paschen = 4->3, of Balmer = 3->2". **Fix:** change Q33 to members that are not the first line or limit, e.g. "lambda(H_beta, 4->2) / lambda(H_gamma, 5->2) = x/75" -> (21/100)/(3/16) = 28/25 = 84/75, x = 84 (slip with 1/n: (1/2-1/5)/(1/2-1/4) = 6/5 = 90/75 -> 90).

No missing exception split found: the electron-vs-photon (AT15) and E-field-vs-B-field (DN21) exceptions are already separate and tested.

## 3. Coverage gaps from Bhokal 2022-26 (3, all minor)

8. **Minimum energy for a series to appear** (atom must reach the series' lower level + 1; Balmer needs n = 3, 12.09 eV). Example: `jee-hostserver001-lsbkxrye` (2024). Not tested in any question. Fix: add as a fourth statement or a distractor idea in Q20, or a one-line MCQ if a slot frees up after item 1-7.
9. **Endoergic reaction condition K_projectile + Q > 0.** Example: `jee-hostserver001-1l569n6dx` (2022). Not covered by NU05/NU06. Fix: optional; one asked question only, low priority.
- (Also asked, deliberately not added: relativistic E^2 = p^2c^2 + m^2c^4, `jee-hostserver001-m6v42ldk` 2025, outside NCERT; Moseley, already excluded in `types.md`.)

## 4. Soundness (5)

10. **Q21: key reachable by a wrong method.** For He+ n = 2, |E_2| = 13.6 eV and E_2 - E_4 = 10.2 eV, the same numbers as hydrogen's ground-state ionisation and 1->2 excitation. A student who ignores both Z and the given level, or just remembers "13.6 and 10.2", picks B. **Fix:** item 4 (Li2+, n = 2).
11. **Radioactivity weight vs NTA syllabus.** Radioactivity is not in the NTA 2024+ syllabus text (types.md says so), yet Q25, Q26, Q27, Q28, Q39, Q40 = 6 questions, 24 of 160 marks. Q27 (parallel modes, NU15, last 2022) and Q28 (successive decay, NU17) are JEE-Advanced flavour. **Fix:** keep Q26, Q39, Q40 (and Q25 as a quick concept); replace Q27 and Q28 with in-syllabus items (e.g. the item-8 series-minimum idea and a nuclear-force/BE-curve statement question), or at least tag Q27 and Q28 as "beyond NTA syllabus text" in the json.
12. **Q34 is JEE-Advanced style** (inelastic-collision excitation with momentum; asked once, 2020). Physics and key (51) are right. **Fix:** acceptable as the hardest numerical; no change needed unless item 11 frees a slot, then drop AT16 first.
13. **Q39 wording:** Bi-209 is very weakly alpha-radioactive (half-life ~2 x 10^19 y), so "the stable nucleus" can be disputed. **Fix:** "...to ²⁰⁹₈₃Bi, the end of its decay series."
14. **Q32 / Q13 rely on formulas not in the rationalised NCERT** (X-ray cut-off; b = (r_0/2) cot(theta/2)). Both were asked in JEE Main (2023; 2022 and 2026), keys are right. **Fix:** none required; optionally give "b = (r_0/2)cot(theta/2)" in Q13 only if the test is meant to stay strictly NCERT.

`option_ideas` check: every wrong option names one mistake and the numbers match it. No other wording ambiguities found (Q12 field directions, Q18 "proton infinitely heavy", Q20 photon "matches no gap and is below 13.6 eV", Q31 "using only these data" are all stated correctly).
