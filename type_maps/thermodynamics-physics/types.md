# Thermodynamics (Physics): type map, 33 types

Real JEE Main 2019-26: 115 questions, easy/medium/hard 52/37/10 %, pictures 17%. Anchors (30 types): 53/37/10 %. In scope 31 types, 8 asked twice -> 39 questions if every type is asked; pictures: yes 6 types, depends 2.

Reviewer verdict: major fixes. Merged per-process sign statements (TX05+16+20), isobaric numerics into TX13 (isochoric ones to TX09), graph reading TX25 into TX02, Carnot-limit TX31 into TX34 (Q067 to TX30). Split TX09 (dU = nCv dT vs U = (f/2)PV) and TX29 (T-S diagram, out of syllabus). Moved Q031 to TX21, Q066 to TX08, Q055/Q079 to TX18, Q068 to TX30. 2026 Q122 (curved closed path) placed in TX26 as its hard form. Added TX38 (work against constant external pressure). TX04 is kinetic theory (mis-tag), out of scope. Unsure: refrigerator COP (TX35) and Carnot types after the 2024 syllabus cut; kept because 2025 papers still ask Carnot engines. Teacher should check Q121's figure (read as an isochoric line).

Level = band 1-4 by the level rule; real E/M/H = Bhokal difficulty of the type's real questions (easy 1-2, medium 3, hard 4-5). Picture: yes = draw it; depends = only when the set-up must be seen; no = words. x2 = ask twice in a chapter test.

## Thermal equilibrium, state variables and the ideal gas

### State variables, state functions and path functions
- **TX01 State vs path functions; intensive vs extensive; what each law defines** (level 1-2, real E/M/H 2/0/0, n=4, 2019-26: 2, last 2026, imp 1.591, picture no 0%)
  idea: P, V, T and U are state functions while heat and work depend on the path; a ratio of two extensive quantities (or extensive per mass) is intensive; the zeroth law gives temperature and the first law gives internal energy. | trap: Calling heat or work a state variable, or calling an extensive-per-mass quantity extensive.
  variants: level 1: which quantity does not describe the state of a system (work); level 1: heat and work are path functions; level 2: five statements mixing zeroth law -> temperature, first law -> internal energy, intensive x extensive, extensive / mass
  anchor: pyq-jm-2026-04-05-s1-q33 (easy, 2026)

### Gas-law graphs: isotherms, isobars and isochores
- **TX02 Ideal-gas law read from a graph: slopes and T proportional to PV** (level 1-2, real E/M/H 3/0/0, n=3, 2019-26: 3, last 2024, imp 1.608, picture yes 100%: V-T, P-T or P-V straight lines with the points or lines to compare marked)
  idea: PV = nRT on a graph: the slope of a V-T line is nR/P (of a P-T line is proportional to density), and at any marked point T is proportional to PV. | trap: Reading the steeper V-T line as the higher pressure, or assuming T constant along a P-V line.
  variants: level 1: two isobars on V-T: which pressure is larger; level 1: P-T lines of three densities: order them; level 1: T2/T1 = P2V2/(P1V1) at the ends of a P-V line with V2 = 2V1; level 2: P given as a function of V (P = P0[1 - (1/2)(V0/V)^2]): dT = d(PV)/(nR) between two volumes; level 2: redraw a cycle given on V-T axes as a P-V cycle
  anchor: pyq-jm-2024-01-31-s1-phy-08 (easy, 2024, picture)
- **TX03 Process from a P-T relation: convert with PV = nRT** (level 2-3, real E/M/H 0/2/0, n=2, 2019-26: 2, last 2025, imp 1.512, picture no 0%)
  idea: Put PV = nRT into the given P-T law to get V(T): P proportional to T means constant volume, PT^2 = constant means V proportional to T^3 so the expansion coefficient is 3/T. | trap: Reading P proportional to T as isobaric, or differentiating P instead of V for the expansion coefficient.
  variants: level 3: PT^2 = constant, volume expansion coefficient (1/V)(dV/dT); level 2: P rises linearly with T, statements (W = 0, Q = dU, isochoric, U increases)
  anchor: jee-hostserver001-m6ulvdpp (medium, 2025)

### Molecular speeds and kinetic energy of a gas
- **TX04 Same gas in two vessels: pressure and rms speed** (level 1, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2022, imp 0.41, picture no 0%) OUT OF SYLLABUS: Kinetic-theory idea (rms speed same, pressure proportional to number of molecules); belongs to the Kinetic Theory chapter map, a Bhokal mis-tag here.
  idea: At same T and V, rms speed is the same and pressure is proportional to number of molecules | trap: Letting rms speed change with number of molecules
  variants: ratio of molecules gives pressure ratio, rms speed same

## Internal energy, work and the first law

### Heat, work and the first law of thermodynamics
- **TX05 Signs of Q, W and dU in each process (qualitative first law)** x2 (level 1-2, real E/M/H 8/1/0, n=9, 2019-26: 9, last 2025, imp 5.334, picture no 0%)
  idea: From dQ = dU + dW: isothermal dU = 0 so Q = W, adiabatic Q = 0 so W = -dU (compression heats the gas, molar heat capacity 0), isochoric W = 0 so Q = dU, isobaric heat goes partly to work. | trap: Thinking heat added must raise the temperature, that no heat means no temperature change, or mixing work done ON and BY the gas.
  variants: level 1: match isothermal, adiabatic, isochoric, isobaric with their Q, W, dU conditions; level 1: process in which internal energy stays constant; heat given in an isothermal process: statements on U and work; level 1: adiabatic compression: which statement is NOT true (U unchanged); level 2: assertion on dQ = dU - dW when dW is work done ON the system; 'heat added must raise T' is false
  anchor: jee-hostserver001-m6v426sm (easy, 2025)
- **TX06 First law numbers: Q = dU + W (rates, heat per minute, piston)** (level 1-3, real E/M/H 2/2/0, n=4, 2019-26: 4, last 2026, imp 2.73, picture no 0%)
  idea: Apply Q = dU + W with W done by the gas, taking dU = nCv dT when the gas and its temperature rise are given, or the rate form when powers are given. | trap: Adding the work instead of subtracting it, using nCp dT for dU, or mixing J/min with W.
  variants: level 1: heat rate 1000 W, work rate 200 W, rate of rise of U; level 2: heater in J/min vs output in W, time to raise U by a given amount; level 2: helium given 48 J and dT = 2 C, work = Q - nCv dT; level 3: gas heated under a light piston of area A at 1 atm: W = Q - dU, then piston shift x = W/(P A)
  anchor: jee-hostserver001-lvb29efa (easy, 2024)

### Work done by a gas: area under the P-V curve
- **TX07 Work as area under a P-V path; compare W and dU along different paths** (level 1-2, real E/M/H 1/1/0, n=2, 2019-26: 2, last 2022, imp 0.672, picture depends 50%: P-V diagram with several paths from one start point, or an open path whose area must be read)
  idea: Work is the signed area under the P-V path (positive when the volume grows), so it changes with the path, while dU depends only on the end temperatures. | trap: Taking equal work for paths with the same end volumes, or different dU for end points on one isotherm.
  variants: level 1: order the works of isobaric, isothermal and adiabatic expansions between the same volumes (isobaric > isothermal > adiabatic); level 2: three paths from A to points on one isotherm: dU equal, W > 0, = 0, < 0 by volume change; level 2: work along an open path D -> E -> F (straight line then isobaric) = signed area (JEE Main 2023 form); level 2: which legs of a drawn path absorb heat (sign of dU from PV, sign of W from dV)
  anchor: jee-hostserver001-1l54uy534 (easy, 2022)
- **TX38 Irreversible expansion against a constant external pressure** (level 1-2, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: When a gas expands suddenly against a constant outside pressure the work is P_ext x dV, not nRT ln(V2/V1), even if the start and end temperatures are equal. | trap: Using the reversible isothermal formula nRT ln(V2/V1), or the sign of work done ON the gas.
  variants: level 1: gas expands isothermally from 10^-3 to 10^-2 m^3 at 300 K against 10^5 Pa: work on the gas = -900 J; level 2: same expansion done reversibly vs against constant P_ext: compare the works

### Different paths between the same two states
- **TX08 First-law bookkeeping between two states or round a cycle** (level 1-2, real E/M/H 1/2/0, n=4, 2019-26: 3, last 2022, imp 0.838, picture yes 100%: P-V diagram with two paths between A and B, or a triangular cycle with legs labelled)
  idea: dU is the same for every path between two states and zero round a cycle, so Q - W of one path or leg gives the missing Q, W or dU of another. | trap: Equating Q or W of two paths, forgetting dU(cycle) = 0, or the sign of work done ON the gas.
  variants: level 1: dU1 vs dU2 for two drawn paths A to B; level 1: path ACB gives Q and W, path ADB gives W, find Q; level 2: cycle ABCA with heat on each leg, work on one leg and U at A: work on another leg
  anchor: pyq-jm-2019-01-09-s1-phy-24 (easy, 2019, picture)

### Internal energy of an ideal gas and degrees of freedom
- **TX09 dU = nCv dT for any process (Cv from f or from Cp - R)** x2 (level 1-2, real E/M/H 4/2/0, n=7, 2019-26: 6, last 2026, imp 6.118, picture no 17%: P-V or P-T figure only when the temperatures or the isochoric line are given on a drawn process)
  idea: The change of internal energy of an ideal gas is nCv dT = nR dT/(gamma - 1) for every process, so take Cv from f or from Cp - R (in the units given), never the process heat. | trap: Using nCp dT at constant pressure, or subtracting R in J from Cp in cal.
  variants: level 1: 7 mol monoatomic gas, dT = 40 K at constant pressure: dU = (3/2)nR dT; level 1: 10 mol O2 at constant volume with Cp = 7 cal and R = 2 cal: dU in cal; level 2: Cp in cal with R in J: convert, then dU; level 2: isochoric heating drawn on a graph: Q = dU = Cv V dP / R; level 1: assertion dU = nR dT/(gamma - 1); statements on dU of each leg of a drawn cycle
  anchor: pyq-jm-2026-01-21-s1-q50 (easy, 2026)
- **TX37 Internal energy of a gas sample: U = (f/2)PV** (level 1-2, real E/M/H 1/1/0, n=2, 2019-26: 2, last 2025, imp 1.328, picture no 0%)
  idea: The total internal energy of an ideal gas is U = (f/2)nRT = (f/2)PV, so a given U-PV relation fixes f (the type of gas) and PV gives U of a room. | trap: Using f = 3 for air, or keeping the additive constant as part of f.
  variants: level 2: U = 3PV + 4: f = 6, polyatomic; level 1: internal energy of the air in a 4 m x 4 m x 3 m room at 1 atm: (5/2)PV
  anchor: jee-hostserver001-m9e5j3yu (easy, 2025)
- **TX10 Kinetic energy turned into internal energy** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 0, last 2011, imp 0.035, picture no 0%)
  idea: In a sudden stop of an insulated moving vessel, bulk KE becomes internal energy: (1/2)Mv^2 = nCvdT | trap: Using Cp or leaving out the 1/2
  variants: level 2-3: insulated vessel of gas (molar mass M, gamma) moving at v suddenly stopped: (1/2)Mv^2 per mole = Cv dT, so dT = M v^2 (gamma - 1)/(2R)
  anchor: jee-hostserver001-3YZYD3TTq3QaD6mB (medium, 2011)

### First law for liquids and phase change
- **TX11 Heating a liquid: dU = m s dT** (level 1, real E/M/H 2/0/0, n=2, 2019-26: 0, last 2016, imp 0.143, picture no 0%)
  idea: Ignoring expansion, W is about 0 so dU = Q = m s dT | trap: Using Cv of a gas or including work
  variants: heat water from 30 to 50 C, change in internal energy
  anchor: jee-hostserver001-73fG3Emr0PyubcHvpDd5u (easy, 2016)
- **TX12 Phase change: dU = mL - P dV** (level 1-2, real E/M/H 2/1/0, n=3, 2019-26: 3, last 2025, imp 2.024, picture no 0%)
  idea: Latent heat is the heat; part goes to work against atmosphere P dV; dU = Q - P dV | trap: Taking dU equal to the latent heat
  variants: level 1: melting ice: volume falls, the atmosphere does work on the ice-water system, U rises; level 2: 1 kg water boiled to steam at 1 atm: dU = mL - P dV; level 2: liquid to vapour with 10% of the heat used for expansion work: dU = 0.9 Q with Q = P dV / 0.1
  anchor: jee-hostserver001-m9fnurdj (easy, 2025)

## Specific heats of gases

### How heat is shared between ΔU and work at constant pressure
- **TX13 Heat split at constant pressure: dQ : dU : dW** x2 (level 1-2, real E/M/H 14/0/0, n=15, 2019-26: 14, last 2026, imp 8.503, picture no 0%)
  idea: At constant pressure dQ = nCp dT, dU = nCv dT and dW = nR dT = P dV, so W/Q = 1 - 1/gamma = 2/(f + 2) for the given gamma or f. | trap: Using Cv for the heat, or mixing up gamma and f (rotating but not vibrating = 5 degrees of freedom).
  variants: level 1: diatomic gas (gamma 1.4) does W isobarically: heat = 3.5 W; level 1: ratio W/Q for a monoatomic gas, or dQ : dU : dW = 7 : 5 : 2 for diatomic; level 1: W = nR dT for n moles heated at 1 atm from 20 C to 90 C; level 2: f = 8 degrees of freedom, work given: heat; E1/E2 = Cp/Cv as x/9; level 2: ratio in terms of n, R and the heat capacity Cv (nR/(Cv + nR))
  anchor: pyq-jm-2026-01-21-s2-q47 (easy, 2026)

### Molar specific heats Cp and Cv, Mayer's relation and γ
- **TX14 Molar heat capacity of a process: C = Cv + P dV/(n dT)** (level 3-4, real E/M/H 0/1/1, n=3, 2019-26: 2, last 2024, imp 1.075, picture no 0%)
  idea: For any process C = dQ/(n dT) = Cv + P dV/(n dT): for PV^x = K this gives C = Cv + R/(1 - x); a given work fraction or a non-ideal equation of state gives dV/dT the same way. | trap: Using Cv + R for every process, or the ideal-gas Cp for a gas with another equation of state.
  variants: level 3: rigid diatomic gas does work Q/5 when given Q: C = Cv/(1 - W/Q); level 3: constant molar heat capacity C in a PV^x process: x = (C - Cp)/(C - Cv); level 3: process P proportional to V (or V proportional to T^2): C = Cv + R/2; level 4 (hard): real gas PV^2 = RT: Cp = Cv + P(dV/dT) at constant P = Cv + R/(2V)
  anchor: jee-hostserver001-lvc57cty (hard, 2024)

## Thermodynamic processes

### Isothermal process of an ideal gas
- **TX17 Isothermal leg: W = nRT ln(V2/V1) = nRT ln(P1/P2)** (level 2-3, real E/M/H 0/1/0, n=2, 2019-26: 1, last 2025, imp 1.023, picture yes 100%: P-T or P-V diagram with the isothermal leg and its end pressures/volumes marked)
  idea: Along an isothermal leg dU = 0 and the work (and heat) is nRT ln(V2/V1) = nRT ln(P1/P2), read from the diagram and added to the other legs. | trap: Using P dV with a constant P, using T in Celsius, or the wrong sign for work done on the gas.
  variants: level 2: work on the gas along the isothermal leg of a cycle drawn on a P-T diagram (414R vs 690R); level 3: adiabatic leg then isothermal leg with P, V values: net heat absorbed = heat of the isothermal leg
  anchor: jee2025-jee_main_2025_2901_s2_q38 (medium, 2025, picture)

### Adiabatic process of an ideal gas
- **TX18 Adiabatic relations: final T, P, V or gamma** x2 (level 1-3, real E/M/H 11/5/0, n=17, 2019-26: 16, last 2026, imp 9.044, picture no 0%)
  idea: Use PV^gamma, TV^(gamma-1) or T^gamma P^(1-gamma) = constant (gamma from f) to get the final state, or the exponent to get gamma and identify the gas. | trap: Using Boyle's law for a sudden change, or the wrong exponent (gamma vs gamma - 1).
  variants: level 1: sudden compression to V/8 or V/4: final P or T; level 1: density 32 times: pressure ratio; TV^x = const for rigid diatomic: x; level 1: fractional change dP/P = -gamma dV/V; level 2: volume x8 and T x1/4: gamma = 5/3, identify He; level 2: same start, isothermal vs adiabatic compression to V/8: ratio of final pressures; level 3: chain: isothermal doubling then adiabatic redoubling (or adiabatic then isobaric): final P or T
  anchor: jee-hostserver001-m9dn10o7 (easy, 2025)
- **TX19 Adiabatic work and dU: W = nR(T1 - T2)/(gamma - 1) = -dU** x2 (level 2-4, real E/M/H 2/7/1, n=11, 2019-26: 10, last 2026, imp 7.553, picture no 10%: P-V cycle with P and V values when the adiabatic leg is part of a drawn cycle)
  idea: In an adiabatic process W = (P1V1 - P2V2)/(gamma - 1) = nCv(T1 - T2) = -dU, so find the final temperature or PV first, then the work. | trap: Using nRT ln(V2/V1), or dropping the sign of dU in an expansion.
  variants: level 1: adiabatic work depends only on the change in temperature; level 2: gas expanded adiabatically to double volume with gamma = 3/2: W in RT; level 2: 1 L of air at STP to 3 L, or 0.15 m^3 at 8 bar to 1 bar: W from P1V1 - P2V2; level 2: monoatomic gas expanded to 27V: dU = -(4/3)PV; level 2: identify the gas from W, n and dT of an adiabatic compression; level 4 (hard): isothermal work RT ln2 equals adiabatic work nCv(T1 - T2) over the same expansion: find the final temperature
  anchor: jee-hostserver001-m6qmywrj (easy, 2025)
- **TX21 Carnot-type cycle: two adiabats between the same two isotherms** (level 3-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2024, imp 0.968, picture yes 100%: two adiabats cutting two isotherms on a P-V diagram, points labelled)
  idea: Two adiabats joining the same two isotherms have equal volume ratios (TV^(gamma-1) = const gives Va/Vd = Vb/Vc) and equal-and-opposite works nCv(T1 - T2), so the adiabatic works cancel round the cycle. | trap: Inverting the volume ratios, or thinking the two adiabatic works add.
  variants: level 3: ratio Va/Vd vs Vb/Vc for two adiabats cutting two isotherms; level 4 (hard): cycle ABCDA with isothermal AB, CD and adiabatic BC, DA: W_AD = W_BC, W_BC + W_DA = 0, compare isothermal works
  anchor: jee-hostserver001-1kryvqhj8 (hard, 2021, picture)

### Free expansion and insulated containers
- **TX22 Free expansion into vacuum / burst** (level 1, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2020, imp 0.262, picture no 0%)
  idea: Sudden expansion with no heat and no work: irreversible adiabatic (no external work); for ideal gas dT=0 | trap: Calling it reversible isothermal
  variants: level 1: balloon of helium bursts: irreversible adiabatic expansion; level 1: free expansion into vacuum in an insulated vessel: Q = 0, W = 0, dU = 0, so T unchanged for an ideal gas
  anchor: jee-hostserver001-6z2uwDk0IqiA27WtDHjgy2xukf169bn6 (easy, 2020)

### Isothermal versus adiabatic: comparing the two
- **TX23 Isothermal vs adiabatic curves: slopes and graph shapes** (level 2-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2025, imp 1.328, picture depends 50%: P-V, P-T and V-T graphs with an isothermal and an adiabatic curve (only for the graph-picking form))
  idea: On P-V the adiabatic slope -gamma P/V is steeper than the isothermal -P/V, and on P-T or V-T axes the isotherm is a vertical line while the adiabat is a curve. | trap: Reversing which curve is steeper, or drawing the isotherm horizontal on P-T or V-T axes.
  variants: level 2: assertion: with rising pressure the volume falls faster in which process; level 2: adiabatic bulk modulus gamma P vs isothermal P (ratio gamma); level 4 (hard): pick the correct pair among P-V, P-T and V-T graphs labelled isothermal and adiabatic
  anchor: jee2025-jee_main_2025_2901_s2_q33 (medium, 2025)

### Polytropic process PV^n = constant
- **TX24 Polytropic work for PV^x = K** (level 3-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2024, imp 0.968, picture no 0%)
  idea: For PV^x = K the work is (P1V1 - P2V2)/(x - 1) = nR(T1 - T2)/(x - 1); a law like P = kV^m or V proportional to T^k is first rewritten as PV^x = K. | trap: Using the adiabatic gamma or the ln formula, or the sign of x when P = kV^m (x = -m).
  variants: level 3: PV^(3/2) = K, work from A to B; level 3: V proportional to T^(2/3) (x = -1/2): work for dT = 60 K is 40R; level 4 (hard): P = kV^3 (x = -3): work in nR when T goes 100 C to 300 C
  anchor: jee-hostserver001-lsbl72nk (medium, 2024)

## Cyclic processes

### Cyclic process on a P-V diagram: net work and net heat
- **TX26 Net work of a closed cycle = signed enclosed area** x2 (level 1-4, real E/M/H 1/3/1, n=5, 2019-26: 5, last 2026, imp 4.828, picture yes 100%: circle/ellipse or closed shape on P-V)
  idea: Round a closed cycle dU = 0, so net heat = net work = the area enclosed on the P-V diagram, positive clockwise and negative anticlockwise, with each axis in its own units. | trap: Ignoring the direction (sign) of the loop, or using the same unit for both axes of an ellipse.
  variants: level 1: triangular or rectangular cycle ABC: work = area; level 2: circle or ellipse with different axis scales: heat = pi a b in J; level 4 (hard): one side is a curve given by an equation such as (V - 2)^2 = 4ap: integrate for the area and take the sign from the direction
  anchor: jee2025-jee_main_2025_2401_s2_q31 (medium, 2025, picture)
- **TX27 Cycle of named legs: net work or heat leg by leg** (level 3-4, real E/M/H 0/2/1, n=3, 2019-26: 3, last 2025, imp 1.655, picture yes 67%: P-V loop with the legs labelled by process)
  idea: Add the legs with their own formulas (isothermal nRT ln, isobaric P dV, isochoric zero work, adiabatic -dU); round the cycle dU = 0 so net Q = net W. | trap: Dropping a leg, or the sign of work on a compression leg.
  variants: level 3: isothermal expansion to 2V (or 4V), isobaric compression back, isochoric return: net heat P0V0(2 ln2 - 0.75) type; level 4 (hard): isothermal expansion, isochoric cooling, adiabatic compression back: net work RT(ln2 - 1/(2(gamma - 1)))
  anchor: pyq-jm-2021-02-24-s1-q09 (medium, 2021, picture)

## Second law, heat engines and refrigerators

### Second law statements and reversibility
- **TX28 Second law statements and reversibility** (level 1, real E/M/H 1/0/0, n=1, 2019-26: 0, last 2003, imp 0.006, picture no 0%)
  idea: Heat cannot flow by itself from cold to hot (Clausius) and no cycle turns heat fully into work (Kelvin); only slow, frictionless (quasi-static) processes are reversible. | trap: Calling it conservation of energy, or calling a sudden or friction process reversible.
  variants: level 1: name the law behind 'heat cannot by itself flow from cold to hot'; level 1: pick the reversible process from a list (quasi-static, no friction, no free expansion)
  anchor: jee-hostserver001-DaO8lQ0ROBSNJEVc (easy, 2003)

### Heat engine: work, heat and efficiency
- **TX29 Efficiency of a general cycle: eta = W(net) / heat absorbed** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2020, imp 0.262, picture no 0%)
  idea: Over one cycle W(net) = sum of all heats, and efficiency = W(net) divided by the heat absorbed only (the positive Q's). | trap: Dividing by the net heat or by all heats, or counting rejected heat as input.
  variants: level 2: heats 1915, -40, +125, -Q J in one cycle at 50% efficiency: find Q; level 3: monoatomic gas round a rectangle (P0, 2P0, V0, 2V0) described in words: heat absorbed on the two input legs, efficiency
  anchor: pyq-jm-2020-09-02-s2-q08 (medium, 2020)
- **TX36 Efficiency from a T-S diagram** (level 3, real E/M/H 0/0/1, n=1, 2019-26: 0, last 2005, imp 0.009, picture yes 100%: T-S diagram of the cycle) OUT OF SYLLABUS: Entropy and T-S diagrams are not in the NTA JEE Main syllabus (NCERT gives no entropy); asked only in 2005.
  idea: On a temperature-entropy diagram heat is the area under the curve, so the efficiency is the enclosed area over the area under the heat-input leg. | trap: Reading the T-S diagram as a P-V diagram.
  variants: level 3: triangular T-S cycle of a reversible engine: efficiency

### Carnot engine efficiency: source and sink temperatures
- **TX30 Carnot efficiency: eta = 1 - T2/T1 = W/Q1 = 1 - Q2/Q1** x2 (level 1-2, real E/M/H 5/2/0, n=7, 2019-26: 7, last 2023, imp 2.888, picture no 0%)
  idea: For a Carnot (reversible) engine eta = 1 - T2/T1 in kelvin and also W/Q1 = 1 - Q2/Q1, so any one of W, Q1, Q2 or a reservoir temperature follows. | trap: Using Celsius temperatures, or mixing kcal and J.
  variants: level 1: efficiency between steam point and ice point; level 1: W per cycle given between 400 K and 800 K: heat from source; level 2: 5000 kcal from 727 C to 127 C: work in J; level 2: Q1 and Q2 given with the source at 227 C: sink temperature from Q2/Q1 = T2/T1; level 2: ratio of efficiencies for two pairs of temperatures
  anchor: pyq-jm-2023-04-08-s2-q34 (easy, 2023)
- **TX32 Changing source or sink temperature** (level 3-4, real E/M/H 0/1/3, n=4, 2019-26: 4, last 2022, imp 1.475, picture no 0%)
  idea: Set eta1 = 1 - T2/T1 and the changed one; solve for the temperature (Kelvin differences equal Celsius differences) | trap: Using Celsius or changing both temperatures
  variants: level 3: sink at 27 C, efficiency 25%: change of source temperature for 50%; level 4 (hard): efficiency 1/6 doubles when the sink drops 62 C: source temperature (a Celsius drop is the same kelvin drop); level 4 (hard): 50% efficiency 'increases by 30%' when the sink drops 40 C: read the increase correctly, then solve
  anchor: pyq-jm-2022-07-28-s1-phy-07 (hard, 2022)
- **TX33 Carnot engines in series or split in two** x2 (level 3-4, real E/M/H 0/3/1, n=4, 2019-26: 4, last 2025, imp 2.537, picture no 0%)
  idea: In series, same heat passes on: equal work gives T2=(T1+T3)/2 type; overall efficiency is not additive | trap: Adding efficiencies of the two stages
  variants: level 3: two engines in series with equal work: T2 = (T1 + T3)/2; level 3: equal efficiencies in series: T2 = sqrt(T1 T3); level 3: E1 473-373 K and E2 373-273 K vs E 473-273 K: eta is not eta1 + eta2; level 4 (hard): engine B takes only half of the heat rejected by A: relation for the middle temperature
  anchor: jee-hostserver001-m6w9ob5c (medium, 2025)

### Carnot cycle: four stages and its properties
- **TX34 Carnot efficiency as the upper limit for a real engine** (level 2-4, real E/M/H 1/1/1, n=3, 2019-26: 3, last 2023, imp 1.249, picture no 0%)
  idea: No engine between T1 and T2 can beat 1 - T2/T1, so a real engine's W/Q1 gives an inequality: a minimum source (or maximum sink) temperature, and claims above the Carnot value are false. | trap: Using equality instead of the inequality, or saying a real engine can equal or beat Carnot.
  variants: level 2: engine between boiling and freezing points: efficiency below 27% and below Carnot (statements); level 2: takes 300 J, delivers 180 J, cold side 324 K: minimum hot-reservoir temperature; level 4 (hard): cold side 400 K, takes 300 J and rejects 240 J: least possible T1 (inequality, not equality)
  anchor: pyq-jm-2023-04-12-s1-q38 (medium, 2023)

### Refrigerator and heat pump: coefficient of performance
- **TX35 Refrigerator and heat pump: coefficient of performance** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2020, imp 0.262, picture no 0%)
  idea: For a reversible refrigerator COP = Q2/W = T2/(T1 - T2), and the heat given to the hot side is Q2 + W. | trap: Using the engine efficiency formula, or forgetting to add W to Q2.
  variants: level 3: minimum work to freeze 100 g water at 0 C with surroundings at 27 C: heat released = mL + W; level 2: Carnot engine of efficiency eta run as a refrigerator: COP = (1 - eta)/eta, heat taken from the cold side for given W; level 2: heat pump COP = T1/(T1 - T2)
  anchor: pyq-jm-2020-09-03-s2-phy-21 (medium, 2020)

## Ranked by importance

1. TX18 Adiabatic relations: final T, P, V or gamma (9.044)
2. TX13 Heat split at constant pressure: dQ : dU : dW (8.503)
3. TX19 Adiabatic work and dU: W = nR(T1 - T2)/(gamma - 1) = -dU (7.553)
4. TX09 dU = nCv dT for any process (Cv from f or from Cp - R) (6.118)
5. TX05 Signs of Q, W and dU in each process (qualitative first law) (5.334)
6. TX26 Net work of a closed cycle = signed enclosed area (4.828)
7. TX30 Carnot efficiency: eta = 1 - T2/T1 = W/Q1 = 1 - Q2/Q1 (2.888)
8. TX06 First law numbers: Q = dU + W (rates, heat per minute, piston) (2.73)
9. TX33 Carnot engines in series or split in two (2.537)
10. TX12 Phase change: dU = mL - P dV (2.024)
11. TX27 Cycle of named legs: net work or heat leg by leg (1.655)
12. TX02 Ideal-gas law read from a graph: slopes and T proportional to PV (1.608)
13. TX01 State vs path functions; intensive vs extensive; what each law defines (1.591)
14. TX03 Process from a P-T relation: convert with PV = nRT (1.512)
15. TX32 Changing source or sink temperature (1.475)
16. TX37 Internal energy of a gas sample: U = (f/2)PV (1.328)
17. TX23 Isothermal vs adiabatic curves: slopes and graph shapes (1.328)
18. TX34 Carnot efficiency as the upper limit for a real engine (1.249)
19. TX14 Molar heat capacity of a process: C = Cv + P dV/(n dT) (1.075)
20. TX17 Isothermal leg: W = nRT ln(V2/V1) = nRT ln(P1/P2) (1.023)
21. TX21 Carnot-type cycle: two adiabats between the same two isotherms (0.968)
22. TX24 Polytropic work for PV^x = K (0.968)
23. TX08 First-law bookkeeping between two states or round a cycle (0.838)
24. TX07 Work as area under a P-V path; compare W and dU along different paths (0.672)
25. TX22 Free expansion into vacuum / burst (0.262)
26. TX29 Efficiency of a general cycle: eta = W(net) / heat absorbed (0.262)
27. TX35 Refrigerator and heat pump: coefficient of performance (0.262)
28. TX11 Heating a liquid: dU = m s dT (0.143)
29. TX10 Kinetic energy turned into internal energy (0.035)
30. TX28 Second law statements and reversibility (0.006)
31. TX38 Irreversible expansion against a constant external pressure (0)
