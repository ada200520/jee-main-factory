# Modern Physics type map (JEE Main, Bhokal: Dual Nature 171 + Atoms 112 + Nuclei 98 questions)

Built by type_map.py (skill + keyword classifier, 0 unclassified): 61 types, 60 in the test (each once). Importance = sum 0.8^(2026-year), x1.25 for 2025-26.
Split checks: photoelectric split into one-wavelength Einstein / wave-expression / two-light elimination / speed ratio / observations / graph / photocurrent / magnetic field; de Broglie into energy change / same K / same V (charge enters: exception) / equal lambda / photon vs particle / momentum conservation / thermal / E field vs B field (exception); Bohr into r,v scaling / K-U-E / L quantisation / orbit waves / period-current / other potentials / muon / series minimum / excitation by electron vs photon (exception) / collision with momentum / recoil / capture; decay family into law / activity / mean life / parallel / two samples / successive.
Merges: stopping potential numeric = Einstein (DN05); I-V curves = observations (DN10); Davisson-Germer = wave/particle evidence (DN22); decay-fraction intervals and ln R vs t = decay law (NU12); audit 27 Nov: frequency-multiplied (old DN09) into DN07, ionisation/excitation from a level (old AT14) into AT09.
Scope: radioactivity is not in the NTA 2024+ syllabus text but was asked in 2025-26 -> kept except NU15. Characteristic X-rays / Moseley left out; X-ray cut-off kept (photon energy).

| rank | id | type | deciding idea | usual trap | 2019-26 | all | last | importance | test Q |
|---|---|---|---|---|---|---|---|---|---|
| 1 | AT03 | Bohr orbit scaling: radius and speed with n and Z | r proportional to n^2/Z, v proportional to Z/n | r proportional to n, or Z^2 | 13 | 13 | 2026 | 9.077 | Q15 |
| 2 | NU05 | Energy released from binding energies | Q = BE(products) - BE(reactants) (BE per nucleon x A) | subtracting the per-nucleon values directly | 11 | 12 | 2026 | 8.945 | Q37 |
| 3 | DN10 | Photoelectric observations: intensity vs frequency | intensity sets the photocurrent / saturation current; frequency sets K_max and V_0; no time lag | thinking intensity changes V_0 | 15 | 16 | 2025 | 8.944 | Q4 |
| 4 | DN07 | Two wavelengths or frequencies on one metal: phi stays fixed | write Einstein for both lights and eliminate; K_max is not proportional to photon energy (doubling nu more than doubles K_max) | taking V_0 proportional to 1/lambda (forgetting phi) | 16 | 18 | 2026 | 8.402 | Q30 |
| 5 | DN14 | de Broglie lambda = h/sqrt(2mK): change of energy | lambda is proportional to 1/sqrt(K); a change in lambda fixes the new K | taking lambda proportional to 1/K | 13 | 14 | 2026 | 7.66 | Q8 |
| 6 | DN05 | Einstein equation: K_max, V_0, v_max from one wavelength | K_max = hc/lambda - phi = eV_0 | using lambda_0 for lambda, or eV and J mixed | 9 | 11 | 2026 | 6.401 | Q7 |
| 7 | AT10 | Spectral series: Rydberg ratios | 1/lambda = R Z^2 (1/n1^2 - 1/n2^2); ratios of lines within and between series | wrong lower level of a series | 14 | 15 | 2026 | 6.25 | Q33 |
| 8 | DN15 | Comparing particles at the same K (or speed) | same K: lambda proportional to 1/sqrt(m); same speed: 1/m | using the same-V rule (charge) where it does not apply | 12 | 12 | 2026 | 6.13 | Q9 |
| 9 | NU01 | Nuclear radius R = R_0 A^(1/3) | R proportional to A^(1/3) | R proportional to A | 9 | 9 | 2026 | 6.041 | Q23 |
| 10 | AT11 | Series limit vs first line | shortest lambda = series limit (n2 -> infinity); longest = first line (n2 = n1 + 1) | swapping shortest and longest | 7 | 7 | 2026 | 5.932 | Q19 |
| 11 | NU04 | Mass defect and binding energy per nucleon from masses | Delta m = Z m_p + N m_n - M; BE/A | using A m_p, or forgetting /A | 8 | 11 | 2026 | 5.876 | Q36 |
| 12 | DN04 | Work function, threshold frequency, cut-off wavelength | phi = h nu_0 = hc/lambda_0; emission only if lambda < lambda_0 | thinking intensity can make up for long wavelength | 7 | 8 | 2026 | 5.561 | Q29 |
| 13 | AT05 | Angular momentum quantisation | L = nh/(2pi): find n from the energy, then L (or E from L) | using n of the initial level | 8 | 9 | 2026 | 5.405 | Q16 |
| 14 | DN02 | Photon flux from source power | photons per second n = P lambda/(hc); at equal power n is proportional to lambda | taking n proportional to frequency | 7 | 9 | 2026 | 4.876 | Q29 |
| 15 | AT09 | Energy levels, transitions, ionisation and excitation from a level | energy needed or emitted = difference of levels E_n = -13.6 Z^2/n^2 (ionisation = n -> infinity) | using the ground-state value, adding level energies | 10 | 16 | 2025 | 4.67 | Q21 |
| 16 | AT13 | Hydrogen-like ions: energy proportional to Z^2 | E_n = -13.6 Z^2/n^2: find Z or n from given energy or frequency | Z instead of Z^2 | 10 | 13 | 2024 | 4.194 | Q16 |
| 17 | DN11 | V_0 (or K_max) vs frequency graph | slope h/e is the same for every metal; intercept on nu axis = nu_0; h from two points | different slopes for different metals | 6 | 7 | 2026 | 3.771 | Q31 |
| 18 | NU12 | Radioactive decay law and half-life | N = N_0 (1/2)^(t/T); fraction left and time for a fraction | decayed vs remaining fraction | 10 | 10 | 2023 | 3.641 | Q26 |
| 19 | AT07 | Orbital period, frequency, current, magnetic moment, field at nucleus | T proportional to n^3/Z^2; I proportional to Z^2/n^3; mu proportional to n; B proportional to Z^3/n^5 | wrong power of n | 5 | 6 | 2026 | 3.614 | Q15 |
| 20 | NU07 | Energy or power from a macroscopic amount | number of nuclei = (mass/molar mass) N_A, times energy per event (or per pair) | per nucleus vs per reaction confusion | 5 | 6 | 2026 | 3.438 | Q37 |
| 21 | DN03 | Radiation force and pressure | F = P/c when absorbed, 2P/c when perfectly reflected; pressure = I/c or 2I/c | forgetting the factor 2 for reflection | 4 | 4 | 2025 | 3.152 | Q2 |
| 22 | AT01a | Alpha scattering: distance of closest approach | K = k(2e)(Ze)/r_0, so r_0 proportional to Z/K | forgetting the alpha charge 2e | 3 | 3 | 2026 | 3.14 | Q13 |
| 23 | NU10 | Counting alpha and beta decays | alpha changes A by 4; A fixes the alphas, then Z fixes the betas | betas counted from A | 6 | 6 | 2026 | 3.119 | Q39 |
| 24 | DN08 | Speed ratio of photoelectrons | v_max is proportional to sqrt(K_max) = sqrt(E - phi), not to sqrt(E) | ratio of photon energies used for speeds | 8 | 11 | 2023 | 3.116 | Q6 |
| 25 | NU09a | Conservation of A and Z in nuclear reactions | mass number and charge balance identify the missing particle or fragment | balancing only A | 4 | 4 | 2025 | 2.92 | Q37 |
| 26 | DN16 | Comparing particles accelerated by the same V | K = qV, so lambda proportional to 1/sqrt(mq): the charge enters | forgetting the charge of alpha (2e) | 6 | 6 | 2026 | 2.852 | Q9 |
| 27 | DN18 | Photon versus material particle | photon E = pc, particle K = p^2/2m; same E gives lambda_e/lambda_ph = sqrt(E/2mc^2) | using p = E/c for the electron | 6 | 6 | 2025 | 2.737 | Q32 |
| 28 | AT15 | Excitation by electron impact vs by photon | an electron can give any part of its energy (excites every level up to its energy); a photon must match a level gap exactly | treating the electron like a photon | 5 | 5 | 2024 | 2.642 | Q20 |
| 29 | DN21a | Charged particle in an electric field: lambda changes with time | v(t) changes (eE/m) so lambda(t) = h/(m v(t)) | thinking lambda stays fixed | 3 | 3 | 2026 | 2.512 | Q12 |
| 30 | AT02 | Rutherford model, its limits, Bohr postulates (concepts) | tiny massive nucleus (few rebound); classical orbit should radiate; Bohr: stationary orbits, L = nh/2pi, photon = level difference | mixing Rutherford and Bohr statements | 4 | 4 | 2025 | 2.459 | Q14 |
| 31 | DN17 | Equal de Broglie wavelengths | equal lambda means equal momentum; K = p^2/2m is proportional to 1/m | equal lambda read as equal K or equal speed | 5 | 5 | 2024 | 2.447 | Q9 |
| 32 | NU13 | Activity A = lambda N | activity proportional to number left; N from activity and half-life | activity treated as constant | 7 | 7 | 2022 | 2.422 | Q26 |
| 33 | DN22 | Wave or particle nature: which phenomenon shows which | interference, diffraction, polarisation = wave; photoelectric, Compton = particle; Davisson-Germer = electron waves | calling photoelectric effect a wave effect | 4 | 5 | 2025 | 2.382 | Q5 |
| 34 | DN13 | Photoelectrons in a magnetic field | r = mv/(eB) = sqrt(2mK)/(eB) gives K_max, then phi | using r = mv/B without e, or K = (eBr)^2/m | 5 | 5 | 2025 | 2.327 | Q7 |
| 35 | NU03 | Mass-energy equivalence | E = mc^2; 1 u = 931.5 MeV | using c instead of c^2 | 3 | 3 | 2025 | 2.28 | Q36 |
| 36 | NU09b | Binding-energy curve and nuclear force (concepts) | BE/A nearly constant for A 30-170 (short-range, saturated force); fission of heavy and fusion of light release energy | calling nuclear force long-range | 3 | 3 | 2025 | 2.152 | Q24 |
| 37 | DN06 | Light given as a wave expression with several frequencies | the highest frequency component (nu = omega/2pi) sets K_max | using omega as nu, or the lower frequency | 4 | 4 | 2026 | 2.079 | Q3 |
| 38 | AT08a | Bohr quantisation in another potential | force balance with the given U(r) + mvr = nh/2pi gives r proportional to n^x | using Coulomb results | 4 | 5 | 2025 | 2.055 | Q17 |
| 39 | NU06 | Q-value from masses | Q = (mass in - mass out) c^2 | sign reversed | 4 | 6 | 2024 | 1.972 | Q38 |
| 40 | AT17 | Recoil of the atom on photon emission | p_atom = E/c, v = E/(Mc); photon energy slightly less than the level gap | ignoring recoil or using sqrt(2E/M) | 4 | 4 | 2024 | 1.935 | Q35 |
| 41 | NU08 | Momentum sharing in a decay at rest | fragments share momentum equally: K proportional to 1/m; K_alpha = Q (A-4)/A | giving all Q to the alpha | 2 | 3 | 2026 | 1.918 | Q38 |
| 42 | NU16 | Two radioactive substances compared over time | N_1/N_2 = (N_01/N_02) e^{-(lambda_1 - lambda_2) t}; equal activity at a time | comparing with one half-life | 4 | 4 | 2025 | 1.865 | Q40 |
| 43 | DN19 | de Broglie and momentum conservation | momentum conserved: break-up at rest gives equal and opposite p, equal lambda; collisions add p as vectors (1/lambda) | lambda proportional to 1/mass of fragments | 5 | 7 | 2022 | 1.721 | Q10 |
| 44 | AT04 | K, U and E in a Bohr orbit | K = -E, U = 2E, K/U = -1/2 | K/U = 2 or sign errors | 3 | 4 | 2024 | 1.708 | Q16 |
| 45 | AT01b | Alpha scattering: impact parameter | b proportional to cot(theta/2) | using cot(theta) or tan | 2 | 2 | 2026 | 1.66 | Q13 |
| 46 | NU14 | Mean life vs half-life | tau = T/ln 2 = 1/lambda | tau = T or T ln 2 upside down | 4 | 4 | 2023 | 1.577 | Q26 |
| 47 | AT12 | Number of spectral lines from a sample | a sample excited to n gives n(n-1)/2 lines | n - 1 lines or n lines | 3 | 4 | 2024 | 1.524 | Q20 |
| 48 | DN23 | X-ray cut-off wavelength (Duane-Hunt) | all of eV goes to one photon: lambda_min = hc/(eV), independent of the target | thinking the target metal changes lambda_min | 4 | 4 | 2023 | 1.495 | Q32 |
| 49 | DN01 | Photon energy and momentum | E = hc/lambda, p = h/lambda = E/c; energy bookkeeping of absorbed and emitted photons | using p = mv or mixing nm and m | 3 | 4 | 2024 | 1.494 | Q1 |
| 50 | DN20 | Thermal de Broglie wavelength | lambda = h/sqrt(3mkT) for rms speed: proportional to 1/sqrt(mT) | using kT/2 or 1/T instead of 1/sqrt(T) | 4 | 4 | 2023 | 1.43 | Q11 |
| 51 | NU11 | Beta decay processes | beta-minus: n -> p + e- + antineutrino; beta-plus: p -> n + e+ + neutrino | wrong neutrino type or a free proton decaying | 2 | 2 | 2025 | 1.328 | Q25 |
| 52 | NU17 | Successive decay P -> Q -> R | Q rises, peaks, then falls; R rises to N_0; P falls exponentially | Q growing without limit | 2 | 2 | 2025 | 1.328 | Q28 |
| 53 | NU15 | Two decay modes in parallel | lambda = lambda_1 + lambda_2, so 1/T = 1/T_1 + 1/T_2 | adding half-lives | 4 | 4 | 2022 | 1.327 | not in the test: last asked 2022, outside the NTA syllabus text (audit item 11, coordinator 27 Nov) |
| 54 | DN21b | Charged particle in a magnetic field: lambda constant | magnetic force does no work, speed constant, lambda unchanged | thinking lambda changes with the bending | 1 | 1 | 2025 | 1.0 | Q12 |
| 55 | AT18 | Electron capture: photon energy = K + binding energy | free electron captured into level n emits K + 13.6 Z^2/n^2 | emitting only K or only 13.6 | 2 | 2 | 2021 | 0.655 | Q22 |
| 56 | AT19 | Minimum energy for a given series to appear | a series ending on level k appears only if atoms reach n >= k+1: E_min = E(k+1) - E(1) | raising the atom only to the lower level k of the series | 1 | 1 | 2024 | 0.64 | Q27 |
| 57 | NU02 | Nuclear density independent of A | mass proportional to A, volume proportional to A, density same for all nuclei | density proportional to A | 2 | 2 | 2022 | 0.619 | Q23 |
| 58 | DN12 | Photocurrent from intensity and efficiency | i = eta e (P/h nu); only light above threshold ejects electrons | counting below-threshold light | 2 | 2 | 2020 | 0.472 | Q29 |
| 59 | AT06 | de Broglie waves in a Bohr orbit | 2 pi r_n = n lambda: the orbit holds n wavelengths | using lambda = 2 pi r | 1 | 2 | 2019 | 0.377 | Q15 |
| 60 | AT08b | Heavier orbiting particle (muonic atom) | r proportional to 1/m, E proportional to m | r proportional to m | 1 | 1 | 2021 | 0.328 | Q18 |
| 61 | AT16 | Inelastic collision excitation with momentum conservation | minimum K to excite = Delta E (1 + m/M) because momentum must be kept | K_min = Delta E | 1 | 1 | 2020 | 0.262 | Q34 |
