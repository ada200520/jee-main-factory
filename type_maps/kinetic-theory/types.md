# Kinetic Theory (Physics): type map, 37 types

Real JEE Main 2019-26: 132 questions, easy/medium/hard 64/28/8 %, pictures 3%. Anchors (32 types): 62/28/9 %. In scope 35 types, 11 asked twice -> 46 questions if every type is asked; pictures: yes 1 types, depends 1.

Reviewer verdict: major fixes. Splits: KT02 (two-state ratio vs process-law expansion coefficient), KT04 (open vessel/balloon vs connected vessels with mole conservation vs dissociation), KT28 (vdW dimensions vs real-gas deviation, out of syllabus). Merges: KT14 into KT15, KT23 into KT24 (same idea, other inputs), KT21 into KT20 (combo). Q031/Q044 moved to KT07 (pressure from KE per molecule). Drafter misplaced 2026 Q141, Q147, Q148: fixed; Q140 (de Broglie) placed in KT10 as its hard form. Added KT37 wall-impact pressure, KT38 discrete rms/mean speed, KT39 compression work (syllabus line), KT40 entropy Q065 (out of scope). Unsure: v_avg/v_p (KT11) not named in the NTA syllabus but asked to 2023; KT28 is really units and dimensions; KT37 year from memory. Teacher: check KT39 overlap with the thermodynamics map.

Level = band 1-4 by the level rule; real E/M/H = Bhokal difficulty of the type's real questions (easy 1-2, medium 3, hard 4-5). Picture: yes = draw it; depends = only when the set-up must be seen; no = words. x2 = ask twice in a chapter test.

## Ideal gas equation and gas laws

### Ideal gas equation PV = nRT = NkT: moles, molecules and density
- **KT01 Ideal gas equation: moles, molecules, density or volume from PV = nRT = NkT** (level 1-2, real E/M/H 2/0/0, n=2, 2019-26: 2, last 2024, imp 1.05, picture no 0%)
  idea: Pick the right form (PV = nRT with R, PV = NkT with k, rho = PM/RT), convert every unit to SI and kelvin, then solve for molecules, moles, temperature, density or vessel volume. | trap: Using R with a molecule count (or k with moles), leaving cm3, litre, cmHg or atm unconverted, or keeping Celsius.
  variants: temperature from molecules per m3 and pressure (Q113); volume of a vessel holding given masses of two gases at STP (Q072); density of a gas at a new P and T (rho proportional to P/T); molecules in a litre at given P and T (Avogadro / Loschmidt number)
  anchor: jee-hostserver001-jaoe38c1lsfls6eq (easy, 2024)

### Boyle's, Charles's and Gay-Lussac's laws and P-V-T graphs of a fixed mass
- **KT02 Fixed-mass gas law between two states (P1V1/T1 = P2V2/T2)** (level 1-2, real E/M/H 3/1/0, n=4, 2019-26: 4, last 2026, imp 3.66, picture no 0%)
  idea: For a fixed mass PV/T is constant: hold the stated variable constant and ratio the two states in kelvin; a small % rise at constant V gives dP/P = dT/T. | trap: Celsius in the ratio, or reading 'pressure rises 0.4% per 1 C' as 250 C instead of 250 K.
  variants: closed vessel: pressure rises 0.4% per 1 C, find initial T (Q078, Q129); fixed volume at 27 C: temperature to double the pressure, in C (Q134); compressed 60 to 20 cm3 while T rises 27 to 77 C: final pressure (Q139, 2026)
  anchor: pyq-jm-2026-01-22-s2-q50 (easy, 2026)
- **KT35 Volume change along a given process: expansion coefficient and equal small changes** (level 2-3, real E/M/H 0/2/0, n=2, 2019-26: 2, last 2026, imp 1.512, picture no 0%)
  idea: Combine the process law with PV = nRT to write V as a power of T (or P), then differentiate: beta = (1/V) dV/dT (1/T at constant P, 4/T for PT^3 = const); dV is V dP/P at constant T and V dT/T at constant P. | trap: Taking beta = 1/T for every process, or losing the power when P is eliminated.
  variants: PT^3 = constant: coefficient of volume expansion 4/T (Q145, 2026); same |dV| from extra pressure dP at constant T and from cooling dT at constant P: dT = T dP/P (Q029); PV^2 = constant or P proportional to T^2: beta
  anchor: pyq-jm-2026-04-05-s2-q34 (medium, 2026)
- **KT03 Read the gas law from a P-V, V-T or P-T graph of a fixed mass** (level 1-2, real E/M/H 2/0/0, n=2, 2019-26: 2, last 2022, imp 0.737, picture yes 100%: P-V, V-T or P-T graph(s) of a fixed mass, often two lines (isobars or isochores) to compare, or graph options)
  idea: Read which variable is constant from the graph shape (PV=const hyperbola, P-T line through origin, isobars slope vs pressure). | trap: Comparing the slopes of two isobars or isochores the wrong way round (steeper V-T line = lower pressure).
  variants: graphs of P-V-T for an ideal gas: pick the correct set (Q066); two isobars P1, P2 on a V-T graph: which pressure is larger (Q090); density against T at constant P, or PV against P at constant T
  anchor: pyq-jm-2022-06-27-s2-phy-07 (easy, 2022, picture)

### Variable amount of gas: gas added, leaked, pumped out or shared between vessels
- **KT04 Open vessel or balloon: amount of gas changes with T and P** (level 2-4, real E/M/H 0/0/1, n=2, 2019-26: 1, last 2021, imp 0.462, picture no 0%)
  idea: With the vessel open (P fixed) or the volume fixed, n = PV/RT at each state, so the number of molecules, or the mass of air displaced, varies as P/T. | trap: Treating the gas as a fixed mass, the sign of N_f - N_i (molecules leave on heating), or Celsius left in P/T.
  variants: open room heated 17 to 27 C at 1 atm: N_f - N_i (Q012); hard form: balloon of fixed volume rises to 45 cmHg and -7 C, load proportional to air density P/T (Q047); gas leaks or is pumped out of a cylinder: fraction of mass left from P and T
  anchor: jee-hostserver001-1ktdyy2yp (hard, 2021)
- **KT33 Connected vessels or mixed samples: total moles conserved** (level 2-3, real E/M/H 0/3/0, n=3, 2019-26: 3, last 2026, imp 3.5, picture no 0%)
  idea: When gas can flow between vessels, or two samples are combined, moles are conserved: sum(P_i V_i / T_i) before = P x sum(V_j / T_j) after, which gives the common pressure or the final temperature. | trap: Averaging pressures or temperatures, or using energy conservation (right only for an insulated mix) when the vessel temperatures are held fixed.
  variants: two equal vessels at 90 kPa, 400 K; one heated to 500 K: common pressure (Q146, 2026); vessels V and 2V at different P and T joined, both held at 600 K (Q126); samples (n1, P1, V1, T1) and (n2, P2, V2, T2) mixed to P, V: T = T1T2PV/(T2P1V1 + T1P2V2) (Q143, 2026)
  anchor: pyq-jm-2026-04-04-s1-q35 (medium, 2026)

## Specific heats of gases and gas mixtures

### Mixture of gases or dissociating gas: equivalent degrees of freedom, Cv, Cp and gamma
- **KT34 Dissociating diatomic gas: moles rise, f and M change** (level 3-4, real E/M/H 0/1/0, n=2, 2019-26: 1, last 2020, imp 0.396, picture no 0%)
  idea: If a fraction alpha of n diatomic moles dissociates, moles become n(1 + alpha) (each molecule gives 2 atoms with f = 3 and half the molar mass); use the new mole count in PV = nRT, U = (f/2)nRT or Cv. | trap: Counting n dissociated molecules as n monatomic moles instead of 2n, or keeping f = 5 for the atoms.
  variants: 25% dissociates while T and V change: P2/P1 (Q033); hard form: n of N diatomic moles become monatomic at constant T, change in internal energy (1/2)nRT (Q014); partly dissociated gas: equivalent Cv or gamma
  anchor: jee-hostserver001-SJnWiaUzWOmZnSwtBKjgy2xukfrv5ssd (medium, 2020)
- **KT24 Gas mixture: equivalent Cv, Cp and gamma weighted by moles** x2 (level 2-3, real E/M/H 4/4/0, n=12, 2019-26: 8, last 2024, imp 3.893, picture no 0%)
  idea: Cv_mix = sum(n_i Cv_i)/sum(n_i) with Cv_i = f_i R/2 or R/(gamma_i - 1); Cp_mix = Cv_mix + R and gamma_mix = Cp_mix/Cv_mix; run it backwards to find an unknown amount. | trap: Averaging gamma (or f) directly by moles, using a mass ratio as a mole ratio, or f = 7 for a rigid diatomic.
  variants: gammas given: 1 mol (7/5) + 1 mol (5/3), or 3:2 / 2:3 moles (Q001, Q004, Q038, Q105); molar Cv of a monatomic + diatomic mixture (Q025, Q086, Q116, Q119); masses given: 16 g He + 16 g O2, gamma (Q005); n He + 2n O2: gamma (Q040); inverse: find n for a given gamma, or N so the mixture behaves as diatomic (Q016, Q114)
  anchor: jee-hostserver001-lsbkmth3 (easy, 2024)

## Ideal gas equation and gas laws

### Gas trapped by a piston, spring or liquid column: pressure balance
- **KT05 Trapped gas in equilibrium: pressure balance on a piston or liquid column** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2019, imp 0.21, picture no 0%)
  idea: Balance the forces on the piston or the liquid thread (weight plus pressure on each face), then apply PV = nRT (or P1V1 = P2V2) to the trapped gas on each side. | trap: Dropping the piston's weight term, or the rho g h of the mercury thread when the tube is turned over.
  variants: vertical closed cylinder, heavy piston, n moles each side at equal T: find the piston mass (Q022); mercury thread trapping air in a tube that is inverted or tilted: new air-column length; piston held by a spring: compression from a pressure change
  anchor: jee-hostserver001-JlIUmv2W7LyEKKFnAIyr5 (medium, 2019)

### Mixture of non-reacting gases: Dalton's law, partial pressures and average molar mass
- **KT06 Mixture of non-reacting gases: Dalton's law and partial pressures** x2 (level 2-3, real E/M/H 3/3/0, n=6, 2019-26: 6, last 2026, imp 3.283, picture no 0%)
  idea: Total pressure is the sum of partial pressures; each gas obeys PV=nRT separately; moles from mass/molar mass. | trap: Using masses instead of moles when comparing pressures.
  variants: total pressure of a mixture from masses or moles of each gas (Q046, Q057); mass or mole ratio of a two-gas mixture from V, T, P and total mass (Q049, Q076); CO2 + O2 mixture: moles of each (Q142, 2026); same mass of H2 and O2 in equal vessels: pressure ratio (Q112); average molar mass of a mixture
  anchor: jee-hostserver001-jaoe38c1lsf1r1av (easy, 2024)

## Kinetic theory: pressure, temperature and molecular speeds

### Postulates of kinetic theory and the pressure of an ideal gas
- **KT07 Kinetic pressure: P = (1/3) rho v_rms^2 = (2/3) x translational KE per unit volume** (level 1-3, real E/M/H 2/2/0, n=4, 2019-26: 4, last 2021, imp 1.127, picture no 0%)
  idea: Pressure comes from momentum carried to the walls by molecular impacts: P = (1/3)(N/V) m v_rms^2 = (2/3)(N/V) x mean KE, so PV = (2/3) E_trans and N = 3PV/(2 x KE per molecule). | trap: Using PV = NkT with the stated temperature when the question gives KE per molecule (the data need not match kT), or writing (3/2)PV as the total energy of a diatomic gas.
  variants: why a gas exerts pressure: postulates of kinetic theory (Q062); energy of thermal motion from P and density, E = (3/2)PV (Q021); number of molecules from P, V and mean KE per molecule (Q031, Q044); v_rms from pressure and density, sqrt(3P/rho); pressure change when molecular mass doubles and speed halves
  anchor: jee-hostserver001-u4N2icvMVOxcFhCpQ51klrocwqf (easy, 2021)
- **KT37 Pressure from molecules hitting a wall: momentum change per second** (level 2-3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: Each elastic hit gives the wall 2mv cos(theta) of normal momentum; pressure = (hits per second) x 2mv cos(theta) / area. | trap: Using mv instead of 2mv, or v instead of v cos(theta) for an oblique hit.
  variants: 10^23 molecules per second of mass 3.32e-27 kg hit a 2 cm2 wall at 45 deg with 10^3 m/s: pressure about 2.35 kPa; molecules hitting normally: force on the wall

### Root mean square speed: v_rms = sqrt(3RT/M) and its dependence on T, M and P
- **KT08 rms speed varies as square root of T (same gas)** x2 (level 1-3, real E/M/H 5/1/0, n=6, 2019-26: 6, last 2025, imp 3.073, picture no 17%: graph options of mean-square speed (or v_rms) against T)
  idea: v_rms proportional to sqrt(T) at fixed gas; pressure alone does not change it. | trap: Using Celsius, or letting a pressure change alter v_rms.
  variants: temperature raised so v_rms doubles (T x4); P and T both changed: only T matters (Q027 trap); statement: heated from -73 C to 527 C, v_rms doubles (Q096); graph of mean-square speed against T (Q135, picture)
  anchor: jee-hostserver001-1ldugujbl (easy, 2023)
- **KT09 rms speed varies as 1/sqrt(M): compare gases** x2 (level 1-3, real E/M/H 12/1/0, n=14, 2019-26: 13, last 2026, imp 6.961, picture no 0%)
  idea: At same T, v_rms is proportional to 1/sqrt(M); equal v_rms needs T proportional to M. | trap: Using atomic mass for diatomic gas; M from vapour density needs a factor 2; forgetting dissociation halves M.
  variants: ratio of v_rms of two gases at the same T; temperature at which H2 matches O2 or N2 (Q002, Q036, Q138 with mass ratio given); each gas in a mixture keeps its own v_rms (Q020, Q123); T doubles and O2 dissociates to O: both T and M change (Q073, Q084); vapour density ratio given instead of molar mass (Q133)
  anchor: pyq-jm-2026-01-21-s2-q42 (easy, 2026)
- **KT10 Absolute v_rms from k and molecular mass (or R and M), and the thermal de Broglie wavelength** (level 1-4, real E/M/H 2/0/1, n=4, 2019-26: 3, last 2026, imp 2.339, picture no 0%)
  idea: Evaluate v_rms = sqrt(3kT/m) = sqrt(3RT/M) in SI units for a molecule or a Brownian particle; the momentum sqrt(3mkT) gives the thermal de Broglie wavelength h/sqrt(3mkT). | trap: M in g/mol instead of kg/mol, mass per molecule mixed up with molar mass, or Celsius left in.
  variants: thermal speed of a helium atom at 300 K (Q015); v_rms of N2 from molecular mass (Q099); Brownian smoke particle of 5e-17 kg (Q087); hard form: de Broglie wavelength of an O2 molecule at 27 C, lambda = h/sqrt(3mkT) (Q140, 2026); temperature at which v_rms equals the Earth's escape speed
  anchor: jee-hostserver001-1lgsxcf9c (easy, 2023)

### Average speed, most probable speed and the Maxwell speed distribution
- **KT11 Relation among v_rms, v_avg and v_p** (level 2-3, real E/M/H 2/2/0, n=4, 2019-26: 4, last 2023, imp 1.761, picture no 0%)
  idea: v_p : v_avg : v_rms = sqrt2 : sqrt(8/pi) : sqrt3 (all proportional to sqrt(T/M)). | trap: Mixing up which ratio carries pi (v_avg = sqrt(8RT/(pi M))), or taking v_p as the largest of the three.
  variants: ratio v_rms/v_avg and solve for unknown parameter; v_rms in terms of v_p for oxygen at 300 K
  anchor: jee-hostserver001-1l5akciog (easy, 2022)
- **KT38 rms and mean speed of a given set of molecular speeds** (level 1-2, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: For listed speeds, v_avg = sum(v)/N and v_rms = sqrt(sum(v^2)/N), so v_rms >= v_avg; the mean velocity (a vector) of random motion is zero. | trap: Squaring the mean instead of averaging the squares, or using the Maxwell ratios (KT11) for a discrete set.
  variants: speeds 1, 2, 3, 4, 5 km/s: v_rms and v_avg; statement: mean velocity and mean momentum of gas molecules are zero

## Specific heats of gases and gas mixtures

### Molar specific heats Cv and Cp, gamma and Mayer's relation
- **KT12 Speed of sound in a gas: v = sqrt(gamma R T/M)** (level 2-4, real E/M/H 0/1/1, n=3, 2019-26: 2, last 2025, imp 1.428, picture no 0%)
  idea: Sound speed depends on gamma and M as well as T; v_sound is a fixed fraction of v_rms. | trap: Using sqrt(T/M) alone and forgetting gamma.
  variants: same T: sound speed ratio of O2 and He (Q008); same P/rho for He, CH4, CO2: ratio set by sqrt(gamma) (Q127); hard form: v_rms = sqrt2 x sound speed in a He-H2 mixture, find n (needs mixture gamma) (Q082); v_rms / v_sound = sqrt(3/gamma)
  anchor: jee-hostserver001-1l6f51n2q (hard, 2022)
- **KT19 gamma in terms of degrees of freedom: 1 + 2/f** x2 (level 1-2, real E/M/H 5/0/0, n=6, 2019-26: 5, last 2025, imp 2.793, picture no 0%)
  idea: gamma = 1 + 2/f; Cv = fR/2, Cp = (f+2)R/2. | trap: Inverting the ratio (Cv/Cp) or using f=3 for diatomic.
  variants: gamma for f=5; Cv/Cp in terms of n DOF; gamma of monatomic vs diatomic comparison; match gas type with Cp/Cv
  anchor: pyq-jm-2025-04-07-s1-phy-14 (easy, 2025)
- **KT20 Heat at constant volume or constant pressure: Q = n Cv dT or n Cp dT** x2 (level 1-4, real E/M/H 4/3/1, n=9, 2019-26: 8, last 2022, imp 2.462, picture no 0%)
  idea: Identify the process (rigid vessel or no work = constant V; free piston = constant P), take Cv = fR/2 and Cp = Cv + R, count moles (22.4 L per mole at STP, or mass/M), then Q = n C dT; per unit mass cp - cv = R/M. | trap: Cp for a rigid container, f = 3 for a diatomic gas, or doubling T when the rms speed doubles (T becomes 4 times).
  variants: helium in a fixed 44.8 or 67.2 L cylinder at STP: heat for 20 C (Q018, Q071); 4 mol rigid diatomic, no work done (Q060); heat at constant P from heat at constant V: x gamma (Q028); heats at constant P and constant V given: find gamma or f (Q032); cp - cv per unit mass of N2 = R/28 (Q006); hard form: heat to double the rms speed of a given mass of N2 (T x4) (Q026, Q081, Q085); fraction of heat at constant P that raises U (f/(f+2)) or does work (2/(f+2))
  anchor: jee-hostserver001-1l6nri3bg (medium, 2022)
- **KT22 Bulk kinetic energy converted to heat on sudden stop** (level 3-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2022, imp 0.737, picture no 0%)
  idea: Insulated moving vessel suddenly stopped: (1/2) m v^2 of the gas goes into n Cv dT (or via gamma). | trap: Using Cp, or ignoring that only gas mass counts.
  variants: monatomic gas, container stopped; gamma=1.4 gas, speed v: temperature rise Mv^2/(5R)
  anchor: jee-hostserver001-yPFnNl9HyCTpiXAvGE1klryterv (medium, 2021)

## Kinetic theory: pressure, temperature and molecular speeds

### Kinetic interpretation of temperature: average translational kinetic energy
- **KT13 Mean translational KE per molecule depends only on T** x2 (level 1-2, real E/M/H 11/0/0, n=12, 2019-26: 11, last 2026, imp 6.103, picture no 0%)
  idea: Average translational KE per molecule = (3/2)kT = (1/2)kT per DOF, independent of gas and mass; so it ratios as T only. | trap: Thinking heavier molecules carry more KE, or that a moving container heats the gas.
  variants: same T for different gases: ratio of average KE is 1 (Q089, Q104); T at which KE doubles or equals a given value (Q101, Q117); T from KE in eV, or equal to the KE of an electron accelerated through V (Q107, Q051); energy per DOF and for a monatomic molecule (Q061, Q067); moving container does not change T (Q003); Assertion-Reason: equal average KE means equal T, but v_rms of H2 and O2 differ (Q144, 2026)
  anchor: pyq-jm-2026-04-04-s2-q33 (easy, 2026)

## Degrees of freedom and equipartition of energy

### Law of equipartition of energy and internal energy of an ideal gas
- **KT15 Energy of a given amount of one gas: total (f/2)nRT or translational (3/2)nRT** x2 (level 1-2, real E/M/H 5/0/0, n=5, 2019-26: 5, last 2025, imp 2.952, picture no 0%)
  idea: Energy = (DOF counted / 2) x nRT (or x NkT for N molecules): all f for internal energy, only 3 for translational KE; a non-rigid diatomic has f = 7. | trap: Giving (f/2)nRT when only translational KE is asked (or 3/2 for the total), RT for N molecules instead of kT, or f = 5 for a non-rigid diatomic.
  variants: internal energy of 2 mol of monatomic gas at 300 K (Q074); translational KE of 50 g CO2 at 17 C (Q136); total KE of 1 mol O2 at 27 C (Q109); 10 non-rigid diatomic molecules: 35kT (Q122); 3 translational + 2 rotational DOF: U and gamma (Q037)
  anchor: pyq-jm-2025-01-28-s2-phy-17 (easy, 2025)
- **KT16 Internal energy of a gas mixture (additivity)** (level 1-2, real E/M/H 3/0/0, n=3, 2019-26: 3, last 2024, imp 1.112, picture no 0%)
  idea: U of a mixture is the sum of each gas's (f/2) n RT with its own f (rigid O2 f=5, Ar f=3). | trap: Using a common f for the mixture.
  variants: 3 mol O2 + 5 mol Ar; 8 mol Ar + 6 mol O2, vibration neglected
  anchor: jee-hostserver001-jaoe38c1lsd66tqi (easy, 2024)

### Degrees of freedom of atoms, molecules and solids
- **KT17 Degrees of freedom of a molecule (translational + rotational)** (level 1-2, real E/M/H 2/0/0, n=2, 2019-26: 2, last 2024, imp 0.902, picture depends 50%: the triangular rigid molecule (atoms at the vertices, massless rods))
  idea: Count translational (3) and rotational (2 linear, 3 non-linear) DOF; rigid triatomic non-linear = 6. | trap: Treating CH4 or triatomic as linear.
  variants: rotational and translational DOF of CH4; triangular rigid triatomic: internal energy; match gas type with gamma
  anchor: jee-hostserver001-YB1fHHIUFrxgNzeheIjgy2xukf24rxlm (easy, 2020, picture)
- **KT18 Vibrational modes add 2 DOF each (non-rigid gases)** x2 (level 2-4, real E/M/H 3/3/1, n=7, 2019-26: 7, last 2025, imp 4.495, picture no 0%)
  idea: Each vibrational mode adds kT (2 quadratic terms): f = f_trans + f_rot + 2 x modes; use it in Cv, gamma, work. | trap: Counting a vibrational mode as 1 DOF.
  variants: gamma of gas with 24 vibrational modes; rigid vs vibrating diatomic: gamma1 vs gamma2; specific heat ratio of mono vs polyatomic with 1 vibrational mode; adiabatic work for polyatomic with 4 vibrational modes (hardest)
  anchor: jee2025-jee_main_2025_02apr_s1_q47 (medium, 2025)

## Specific heats of gases and gas mixtures

### Mixing gases at different temperatures: final temperature and pressure
- **KT25 Mixing gases at different temperatures: final T by energy conservation** (level 2-4, real E/M/H 2/1/0, n=5, 2019-26: 3, last 2026, imp 1.893, picture no 0%)
  idea: With no energy loss, sum of internal energies is conserved: n1 f1 T1 + n2 f2 T2 = (n1 f1 + n2 f2) T. | trap: Averaging T by moles alone when the gases have different f (weight by n x f), or using P1V1 without converting to moles.
  variants: same gas: 0.1 mol at 200 K + 0.05 mol at 400 K (Q039); 2 mol at T + 6 mol at 2T, both monatomic (Q148, 2026); insulated two-chamber vessel, P1V1T1 and P2V2T2: final T (Q007, hard); polyatomic gases of different f: T = sum(n f T)/sum(n f) (Q064)
  anchor: pyq-jm-2026-04-06-s2-phy-35 (easy, 2026)

## Mean free path and real gases

### Mean free path and collision frequency of gas molecules
- **KT26 Mean free path: formula and its dependence** x2 (level 1-3, real E/M/H 5/2/0, n=7, 2019-26: 7, last 2026, imp 4.107, picture no 0%)
  idea: lambda = kT/(sqrt2 pi d^2 P) = 1/(sqrt2 n pi d^2); depends on d, n (or P/T), not on speed. | trap: Using d instead of d^2; forgetting the sqrt2.
  variants: lambda for O2 at 27 C and 1 atm from d (Q056); lambda from d, T, P: kT/(sqrt2 pi d^2 P) (Q141, 2026); ratio of lambda for different diameters at the same n (Q068); lambda at constant P when T changes (Q097); statements on lambda, diameter and density (Q075, Q118)
  anchor: jee-hostserver001-lv9s23wk (easy, 2024)
- **KT27 Collision frequency and mean collision time** x2 (level 2-4, real E/M/H 2/2/1, n=6, 2019-26: 5, last 2025, imp 2.71, picture no 0%)
  idea: Collision frequency z = v_avg/lambda, mean time tau = lambda/v_avg; use n, T dependence and adiabatic changes of V and T. | trap: Using only T or only n; in an adiabatic change both n and T change.
  variants: number density increased: ratio of collision frequency; tau when P doubled and T raised; lambda and v_avg given: find frequency; adiabatic expansion: tau scales as V^q with gamma (hardest)
  anchor: jee-hostserver001-lv7v4o98 (medium, 2024)

### Real gases: deviation from ideal behaviour and van der Waals equation
- **KT28 Dimensions of van der Waals constants a and b** (level 1-2, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2024, imp 0.64, picture no 0%)
  idea: Only like quantities add: a/V^2 has the dimensions of pressure and b of volume, so [a] = [P V^2], [b] = [V], and a/b^2 has the dimensions of pressure. | trap: Treating a/V^2 or b as dimensionless corrections.
  variants: dimensions of a/b^2 or a/b from (P + a/V^2)(V - b) = RT (Q108); SI units of a and b
  anchor: jee-hostserver001-jaoe38c1lscpgjpr (easy, 2024)
- **KT36 Real-gas deviation: Cp - Cv differs from R away from ideal conditions** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2021, imp 0.328, picture no 0%) OUT OF SYLLABUS: Real-gas deviation is not in the NTA JEE Main 2024+ physics syllabus for kinetic theory (perfect gas only); not asked since 2021.
  idea: Cp - Cv = R only for an ideal gas; a larger departure from R marks a less ideal state (lower T or higher P). | trap: Assuming Cp - Cv = R holds for every state.
  variants: Cp - Cv = R in state P and 1.10R in state Q: T_P > T_Q (Q042)

## Thermodynamic processes of an ideal gas

### Adiabatic process and free expansion: PV^gamma = constant
- **KT29 Adiabatic process: PV^gamma, TV^(gamma-1) and work** (level 2-4, real E/M/H 1/2/0, n=4, 2019-26: 3, last 2026, imp 1.991, picture no 0%)
  idea: Use TV^(gamma-1) = const, PV^gamma = const, W = (P1V1 - P2V2)/(gamma - 1) with gamma from f. | trap: Using isothermal relations; gamma of the wrong gas.
  variants: monatomic expansion by releasing a piston: T1/T2 from lengths (Q043); work in an adiabatic compression with gamma = 1.5 (Q050); adiabatic piston: one side heated, the other side compressed adiabatically to 27P/8, new volume (Q147, 2026); hard form: photon gas p = u/3 with u proportional to T^4, T against R (Q010)
  anchor: jee-hostserver001-1kruk24vq (easy, 2021)

### Polytropic process PV^n = constant and general processes: molar heat capacity and extremes
- **KT30 Polytropic process: molar heat capacity** (level 4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2022, imp 0.619, picture no 0%)
  idea: For a process with a given relation, find C = Cv + R/(1 - n) or Q = dU + dW; work fraction given gives C. | trap: Using Cp or Cv for a general process.
  variants: VT = K for a monatomic gas: heat absorbed (Q023); work done is Q/4: molar heat capacity (Q080); C = Cv + R/(1 - n): isothermal C infinite, adiabatic C = 0, isobaric Cp
  anchor: jee-hostserver001-1l5bco4rh (hard, 2022)
- **KT31 General P(V) process: temperature change or maximum temperature** (level 3-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2021, imp 0.537, picture no 0%)
  idea: Use T = PV/(nR) on the given P(V) and differentiate for the maximum. | trap: Skipping the calculus step for the maximum of PV.
  variants: P = P0[1 - (V0/V)^2/2]: change in T; dp/dv = -ap: maximum temperature
  anchor: jee-hostserver001-1jQOswd9eND7CNI0xG3rsa0w2w9jwzi4s2x (medium, 2019)

### Isothermal, isobaric and isochoric processes: work and heat
- **KT32 Name the process from its defining feature (match list)** (level 1-2, real E/M/H 2/0/0, n=2, 2019-26: 2, last 2025, imp 1.328, picture no 0%)
  idea: Isothermal: T constant (PV const); isochoric: no work; isobaric: P constant; adiabatic: no heat. | trap: Swapping isothermal and adiabatic definitions.
  variants: match process with property; match list I with list II
  anchor: jee2025-jee_main_2025_2301_s1_q31 (easy, 2025)
- **KT39 Work done on compressing an ideal gas: isothermal and isobaric** (level 2-3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: Isothermal: work on the gas = nRT ln(V1/V2) = nRT ln(P2/P1); isobaric: W = P dV = nR dT; work is the area under the P-V curve. | trap: Sign of work (on vs by the gas), the log of the wrong ratio, or P dV used when P changes.
  variants: isothermal compression to half the volume: work on the gas; isobaric heating of n moles by dT: work nR dT; same compression isothermal vs adiabatic: which needs more work

## Heat engines, second law and entropy

### Second law of thermodynamics and entropy change of an ideal gas
- **KT40 Entropy when a partition between two gas parts is removed** (level 2, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2021, imp 0.328, picture no 0%) OUT OF SYLLABUS: Entropy is not in the rationalised NTA syllabus (second law only qualitatively, with the Carnot engine).
  idea: Entropy is additive and grows in an irreversible change of an isolated system: removing the piston gives S > S1 + S2. | trap: Answering S1 + S2 or S1 - S2.
  variants: piston separating parts of entropy S1 and S2 removed (Q065)

## Ranked by importance

1. KT09 rms speed varies as 1/sqrt(M): compare gases (6.961)
2. KT13 Mean translational KE per molecule depends only on T (6.103)
3. KT18 Vibrational modes add 2 DOF each (non-rigid gases) (4.495)
4. KT26 Mean free path: formula and its dependence (4.107)
5. KT24 Gas mixture: equivalent Cv, Cp and gamma weighted by moles (3.893)
6. KT02 Fixed-mass gas law between two states (P1V1/T1 = P2V2/T2) (3.66)
7. KT33 Connected vessels or mixed samples: total moles conserved (3.5)
8. KT06 Mixture of non-reacting gases: Dalton's law and partial pressures (3.283)
9. KT08 rms speed varies as square root of T (same gas) (3.073)
10. KT15 Energy of a given amount of one gas: total (f/2)nRT or translational (3/2)nRT (2.952)
11. KT19 gamma in terms of degrees of freedom: 1 + 2/f (2.793)
12. KT27 Collision frequency and mean collision time (2.71)
13. KT20 Heat at constant volume or constant pressure: Q = n Cv dT or n Cp dT (2.462)
14. KT10 Absolute v_rms from k and molecular mass (or R and M), and the thermal de Broglie wavelength (2.339)
15. KT29 Adiabatic process: PV^gamma, TV^(gamma-1) and work (1.991)
16. KT25 Mixing gases at different temperatures: final T by energy conservation (1.893)
17. KT11 Relation among v_rms, v_avg and v_p (1.761)
18. KT35 Volume change along a given process: expansion coefficient and equal small changes (1.512)
19. KT12 Speed of sound in a gas: v = sqrt(gamma R T/M) (1.428)
20. KT32 Name the process from its defining feature (match list) (1.328)
21. KT07 Kinetic pressure: P = (1/3) rho v_rms^2 = (2/3) x translational KE per unit volume (1.127)
22. KT16 Internal energy of a gas mixture (additivity) (1.112)
23. KT01 Ideal gas equation: moles, molecules, density or volume from PV = nRT = NkT (1.05)
24. KT17 Degrees of freedom of a molecule (translational + rotational) (0.902)
25. KT03 Read the gas law from a P-V, V-T or P-T graph of a fixed mass (0.737)
26. KT22 Bulk kinetic energy converted to heat on sudden stop (0.737)
27. KT28 Dimensions of van der Waals constants a and b (0.64)
28. KT30 Polytropic process: molar heat capacity (0.619)
29. KT31 General P(V) process: temperature change or maximum temperature (0.537)
30. KT04 Open vessel or balloon: amount of gas changes with T and P (0.462)
31. KT34 Dissociating diatomic gas: moles rise, f and M change (0.396)
32. KT05 Trapped gas in equilibrium: pressure balance on a piston or liquid column (0.21)
33. KT37 Pressure from molecules hitting a wall: momentum change per second (0)
34. KT38 rms and mean speed of a given set of molecular speeds (0)
35. KT39 Work done on compressing an ideal gas: isothermal and isobaric (0)
