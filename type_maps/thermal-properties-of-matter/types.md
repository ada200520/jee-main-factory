# Thermal Properties of Matter (Physics): type map, 36 types

Real JEE Main 2019-26: 80 questions, easy/medium/hard 40/56/4 %, pictures 16%. Anchors (27 types): 41/56/4 %. In scope 36 types, 10 asked twice -> 46 questions if every type is asked; pictures: yes 4 types, depends 3.

Reviewer verdict: major fixes. Split TPM22 (parallel vs junction networks). Merged TPM17 into TPM13 (KE-to-heat plus melting is a combo); its Q085 has no KE and moved to TPM16. Moved Q010 (pressure undone by heating) to TPM08, the blocked-expansion idea. Added 9 types Bhokal lacks: Wien, cooling-rate comparison, black body/Kirchhoff, convection, anomalous water, wrong metal-scale reading, ice layer growth, variable specific heat, pressure vs melting/boiling point (evidence years from memory, a teacher should confirm). Levels fixed to real E/M/H; hard bands on TPM08, TPM22b, TPM24. Newton's law of cooling kept in syllabus (NCERT 10.10, asked 2025) though the NTA list may not name it. TPM27 (mass-energy on freezing, 2002) borderline. Bhokal TPM03 tyre question is really gas laws: fine.

Level = band 1-4 by the level rule; real E/M/H = Bhokal difficulty of the type's real questions (easy 1-2, medium 3, hard 4-5). Picture: yes = draw it; depends = only when the set-up must be seen; no = words. x2 = ask twice in a chapter test.

## Heat, temperature and thermometry

### Temperature scales: Celsius, Fahrenheit and Kelvin conversions
- **TPM01 Celsius-Fahrenheit-Kelvin: a reading vs a change** (level 1, real E/M/H 2/0/0, n=2, 2019-26: 2, last 2025, imp 1.64, picture depends 50%: C vs F straight-line graph options)
  idea: Readings convert by C/5 = (F-32)/9 = (K-273)/5, but a temperature CHANGE converts by 9/5 only (no 32, and 1 K = 1 C degree). | trap: Adding 32 (or 273) when converting a rise in temperature.
  variants: convert a reading; convert a temperature change (difference); identify the C-F line on a graph
  anchor: pyq-jm-2025-01-24-s2-q44 (easy, 2025, picture)

### Reading on a new linear scale and thermometer fixed points
- **TPM02 New or faulty linear scale from its two fixed points** x2 (level 1-2, real E/M/H 2/2/0, n=4, 2019-26: 4, last 2024, imp 1.874, picture no 0%)
  idea: Any linear scale gives the same fraction (reading - ice point)/(steam point - ice point); equate the fractions (also for a resistance thermometer R_t). | trap: Taking 0 and 100 as the faulty scale's fixed points, or forgetting the final conversion to K or F.
  variants: faulty thermometer reads 5 and 95 at fixed points: true temperature; new scale X with given freezing/boiling values: convert to F; platinum resistance thermometer: R at ice and steam points, R at a bath; thermometer reads x0 in steam and x0/3 in ice
  anchor: jee-hostserver001-1lguxgj70 (medium, 2023)

### Gas thermometers and absolute zero
- **TPM03 Constant-volume gas thermometer: P proportional to absolute T** (level 1, real E/M/H 2/0/0, n=2, 2019-26: 2, last 2023, imp 0.922, picture no 0%)
  idea: At fixed volume P/T is constant only with T in kelvin; the P vs t(C) line meets P = 0 at -273.15 C. | trap: Using Celsius temperatures in the ratio.
  variants: tyre pressure after warming; gas thermometer pressure in an unknown liquid; extrapolate a P vs t line to find absolute zero
  anchor: jee-hostserver001-1ldspkn0n (easy, 2023)

## Thermal expansion

### Linear expansion of solids: ΔL = αLΔT
- **TPM04 Linear expansion of one length: dL = alpha L dT** (level 1-3, real E/M/H 1/2/0, n=3, 2019-26: 3, last 2026, imp 1.869, picture no 0%)
  idea: Each length (rod, diameter, gap) grows by alpha L dT, with L its own length at the start of that heating step. | trap: For a second heating step using the original length instead of the already-expanded one; forgetting that a hole or ring diameter expands like the metal.
  variants: two rods heated to different temperatures end equal: ratio of alphas; heat a ring to fit over a bangle (diameter expands); successive heatings T1->T2->T3: dL2 = dL1(1 + alpha dT) (2026); gap to leave between rails
  anchor: pyq-jm-2026-04-04-s2-q34 (medium, 2026)

### Area and volume expansion of solids
- **TPM05 Area, volume and density change: beta = 2 alpha, gamma = 3 alpha** x2 (level 1-3, real E/M/H 2/2/0, n=4, 2019-26: 4, last 2025, imp 1.999, picture no 0%)
  idea: A quantity proportional to L^n changes by n alpha dT: area 2 alpha, volume 3 alpha, density falls by 3 alpha dT. | trap: Forgetting the factor 2 or 3, or using the length change alone.
  variants: percentage change in density from percentage change in length; volume rise of a cube from its side or its total surface area; area rise of a sheet after heat Q is supplied (dT = Q/mc first); moment of inertia or radius of a disc on heating (2 alpha dT)
  anchor: jee-hostserver001-m9fnut77 (medium, 2025)

### Pendulum clock and temperature: time gained or lost
- **TPM06 Pendulum clock and temperature** (level 2, real E/M/H 0/1/0, n=1, 2019-26: 0, last 2016, imp 0.107, picture no 0%)
  idea: T is proportional to sqrt(L), so dT/T = (1/2) alpha d(theta); a clock loses time when hot and gains when cold. | trap: Missing the 1/2, or the sign (a hot clock runs slow).
  variants: slope of the change in period vs temperature graph; seconds lost per day at a higher temperature; temperature at which the clock keeps correct time, given gain and loss at two temperatures
  anchor: jee-hostserver001-cE2dTyqEJkwu2BREMOFsV (medium, 2016)

### Real and apparent expansion of liquids; anomalous expansion of water
- **TPM07 Liquid in an expanding vessel: real vs apparent expansion** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2020, imp 0.262, picture no 0%)
  idea: Apparent expansion = (gamma_liquid - gamma_vessel) V dT; the empty volume stays constant when V_liquid gamma_liquid = V_vessel gamma_vessel. | trap: Ignoring the vessel's own expansion.
  variants: constant unfilled volume of a beaker partly filled with mercury; liquid that overflows from a full vessel on heating; upthrust on a sunk solid at two temperatures (liquid and solid both expand)
  anchor: jee-hostserver001-ZFeFZkrk542zaNIPSejgy2xukf250xxc (medium, 2020)
- **TPM32 Anomalous expansion of water: densest at 4 C** (level 1, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture depends 0%: volume or density of water vs temperature near 4 C)
  idea: Water contracts from 0 C to 4 C and expands above, so its density is largest at 4 C; lakes freeze from the top and the bottom stays at 4 C. | trap: Assuming volume rises steadily from 0 C, or picking the graph with the minimum at 0 C.
  variants: volume or density of water vs temperature graph from 0 to 10 C; temperature at the bottom of a frozen lake; a body barely floating in water at 4 C: does it sink or rise when warmed or cooled

### Thermal stress in a rod held between rigid supports
- **TPM08 Blocked expansion: thermal stress Y alpha dT (pressure K gamma dT)** x2 (level 1-4, real E/M/H 3/2/1, n=9, 2019-26: 6, last 2026, imp 3.239, picture no 0%)
  idea: When expansion is prevented, the thermal strain alpha dT becomes elastic strain: stress = Y alpha dT, F = Y A alpha dT (independent of length); for all-round compression P = K (3 alpha) dT. | trap: Making the force depend on length, missing the 1/2 in stored energy, or using gamma where alpha is needed.
  variants: force or stress in a rod or rail held between rigid walls; compressive force that keeps the length unchanged: find alpha or gamma; external pressure undone by heating: dT = P/(3 alpha K); wire cooled between supports: tension proportional to the fall, find the temperature for 1.4T (2026); hard: elastic energy stored per metre = (1/2) Y A (alpha dT)^2
  anchor: pyq-jm-2026-01-24-s1-q35 (medium, 2026)

### Bimetallic strip and two rods with constant difference in length
- **TPM09 Bimetallic strip: which way it bends** (level 1, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2021, imp 0.328, picture yes 100%: strip of metals A and B clamped at one end, options showing it bent up or down)
  idea: On heating the higher-alpha metal ends on the outer (convex) side; on cooling the strip bends the other way. | trap: Applying the heating rule unchanged when the strip is put in a cold bath.
  variants: direction of bending on heating; direction of bending on cooling; radius of curvature R = d/((alpha1 - alpha2) dT)
  anchor: jee-hostserver001-6fCurmHX8XxbNl9yVO1kmipketj (easy, 2021, picture)
- **TPM10 Two rods together: add expansions (joined) or equal expansions (constant difference)** (level 1-2, real E/M/H 1/2/0, n=3, 2019-26: 3, last 2026, imp 1.922, picture no 0%)
  idea: Joined end to end the expansions add: dL = (alpha1 L1 + alpha2 L2) dT, so alpha_eff = (alpha1 L1 + alpha2 L2)/(L1 + L2); a constant length difference needs alpha1 L1 = alpha2 L2. | trap: Averaging the alphas without weighting by length.
  variants: effective alpha of two wires joined end to end; length of a composite rod after heating (2026); scale of fixed length from brass and iron parts
  anchor: pyq-jm-2026-01-21-s1-q27 (medium, 2026)

## Calorimetry and change of state

### Specific heat, heat capacity and water equivalent
- **TPM11 Heat capacity, specific heat, water equivalent: meaning and dimensions** (level 1, real E/M/H 1/0/0, n=2, 2019-26: 1, last 2024, imp 0.645, picture no 0%)
  idea: Heat capacity = heat per degree for the whole body, specific heat = per unit mass, water equivalent = mass of water with the same heat capacity; s has dimensions L^2 T^-2 K^-1. | trap: Calling heat per degree of a body its specific heat; wrong dimensions of R (per mole, not per kg).
  variants: name for heat needed per 1 degree; dimension statements of s and R
  anchor: jee-hostserver001-lvb2957z (easy, 2024)
- **TPM12 Heater, burner or geyser heats water: P t (efficiency) = m s dT** (level 1-2, real E/M/H 2/1/0, n=4, 2019-26: 3, last 2026, imp 2.179, picture no 0%)
  idea: Energy supplied per unit time (power x efficiency, or fuel rate x heat of combustion) equals the rate m s dT taken by the water. | trap: Mixing litres per minute with kg per second, cal with J, or forgetting the efficiency.
  variants: time for a heater to warm 1 L of water; heater with 70% efficiency; flow geyser: fuel burnt per minute or per second (2026)
  anchor: pyq-jm-2026-01-21-s1-q35 (medium, 2026)
- **TPM13 Mechanical energy turned into heat (may also melt)** x2 (level 1-3, real E/M/H 2/4/0, n=6, 2019-26: 6, last 2025, imp 2.619, picture no 0%)
  idea: The given fraction of lost KE or PE (or spring energy) = m s dT, plus m L if the body melts. | trap: Forgetting the given fraction, or the latent heat (and heating up to the melting point) when the bullet melts.
  variants: waterfall: temperature rise g h / s; hammer on a nail: one fourth of KE heats the nail; bullet stops in a target: half the KE heats the bullet; spring oscillation dies out in water; hard: bullet warms to its melting point and melts, find its speed
  anchor: jee-hostserver001-1l56utt40 (medium, 2022)
- **TPM35 Specific heat that varies with temperature: integrate** (level 2-3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: When s depends on T, the heat is Q = integral of m s(T) dT, not m s dT at one temperature. | trap: Using s at one end (or the average of the ends) times dT.
  variants: s proportional to T^3 at low temperature: heat to cool from 20 K to 4 K; s = a + bT: heat between two temperatures; heat capacity given as a function of T: final temperature for a given heat

### Mixing without change of state: principle of calorimetry
- **TPM14 Calorimetry without change of state: heat lost = heat gained** x2 (level 2-3, real E/M/H 0/4/0, n=6, 2019-26: 4, last 2021, imp 1.225, picture no 0%)
  idea: The sum of all heat changes is zero, including the calorimeter's heat capacity or water equivalent. | trap: Ignoring the calorimeter or vessel, or assuming equal specific heats.
  variants: specific heat of a hot metal dropped into a calorimeter; percentage rise of water temperature with a vessel of given heat capacity; two liquids mixed at other masses or temperatures; three liquids mixed pairwise: third mixture temperature (hardest)
  anchor: jee-hostserver001-1ktbmyhe5 (medium, 2021)

### Mixing with ice or steam: final state of the mixture
- **TPM15 Mixing with ice or steam: decide the final state first** x2 (level 2-3, real E/M/H 5/3/0, n=8, 2019-26: 8, last 2026, imp 3.275, picture no 0%)
  idea: Compare the heat available with the heat needed to reach 0 C (or 100 C); the final state is at 0/100 C with some ice/steam left, or in between. | trap: Assuming all the ice melts (or all steam condenses).
  variants: ice in warm water: mass melted when water reaches 0 C; steam into water or ice to reach a given temperature: steam mass; hot block on a large ice block: maximum ice melted; ice at -10 C added to water: fall in water temperature (2026); ice at -20 C added, some ice left: mass of ice added
  anchor: jee-hostserver001-1l6f5k912 (easy, 2022)

### Latent heat calculations: Q = mL
- **TPM16 Heat budget through stages with latent heat** x2 (level 2-3, real E/M/H 2/4/0, n=6, 2019-26: 6, last 2026, imp 4.381, picture no 0%)
  idea: Add the heat for each stage in order (m s dT up to the change point, m L at it, m s dT after) and see which stage a given heat reaches. | trap: Skipping a phase-change stage or using one specific heat for ice, water and steam.
  variants: ice at -10 C to vapour at 110 C: total heat; given heat to ice at -12 C: final state statements; kettle of known power: time to boil the water away; steam cooled to 20 C: heat rejected per minute; bullet warmed to its melting point and melted: its mass from total heat; heat from cooling x g of water evaporates (1000 - x) g (2026)
  anchor: jee2025-jee_main_2025_2301_s1_q27 (easy, 2025)
- **TPM18 Evaporation under vacuum freezes the rest** (level 3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2019, imp 0.21, picture no 0%)
  idea: The latent heat for the part that evaporates at 0 C comes from the part that freezes: m_v L_v = m_i L_f with m_v + m_i = total mass. | trap: Treating the whole mass as evaporating, or using specific heat instead of latent heats.
  variants: adiabatic pumping of air over water at 0C
  anchor: jee-hostserver001-9scdtfJGNx08W7qOuJB4F (medium, 2019)

### Heating curves: temperature versus heat or time
- **TPM19 Heating curve: slopes and flat parts** (level 1-2, real E/M/H 2/1/0, n=3, 2019-26: 3, last 2026, imp 2.218, picture yes 100%: temperature vs heat or time graphs with flat parts at 0 C and 100 C, or two straight lines for two metals)
  idea: On a T vs heat (or time at constant power) graph the slope is 1/(m s) and the flat parts are changes of state whose length is m L. | trap: Treating a flat part as no heat supply, or drawing ice and water with the same slope (ice has about half the specific heat, so it rises faster).
  variants: qualitative ice to steam curve; water from -20 C to 120 C: temperature vs heat (2026); ratio of specific heats of two metals from slopes
  anchor: pyq-jm-2026-01-28-s1-q38 (easy, 2026, picture)

## Conduction and modes of heat transfer

### Steady-state conduction through one rod or slab: H = KAΔT/L
- **TPM20 One slab or rod: heat current H = K A dT / L** (level 1-2, real E/M/H 1/1/0, n=2, 2019-26: 2, last 2025, imp 1.41, picture no 0%)
  idea: Steady heat current through one conductor is K A dT / L; with ice or water at an end, H = (mass per second) x L. | trap: Wrong thickness or area (which face), or reading a high K as good for keeping a temperature difference.
  variants: ice box wall: ice melted per hour; rod between steam and ice: ice melted per second; which property a thermoelectric harvester needs (low thermal, high electrical conductivity); heat current when length or radius of a rod changes
  anchor: jee-hostserver001-m6qii9iz (easy, 2025)

### Thermal resistance: rods and slabs in series and parallel
- **TPM21 Conductors in series: same heat current, resistances add** x2 (level 1-3, real E/M/H 3/3/0, n=8, 2019-26: 6, last 2023, imp 2.27, picture yes 67%: two slabs/rods joined end to end with end and junction temperatures)
  idea: The same H flows through each part; R = L/(K A) add, and each part's temperature drop is proportional to its R. | trap: Using the parallel formula, or averaging K without weighting by thickness.
  variants: heat rate through a composite slab; interface temperature of two or three sections; equivalent conductivity of two slabs or wires in series; unknown K from given end and junction temperatures; temperature vs position graph: steeper in the lower-K part
  anchor: pyq-jm-2022-06-24-s1-phy-20 (easy, 2022, picture)
- **TPM22a Conductors side by side (parallel): equivalent conductivity** (level 2, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2019, imp 0.21, picture no 0%)
  idea: Each conductor has the same temperature drop and the heat currents add, so K_eq = (K1 A1 + K2 A2)/(A1 + A2). | trap: Using the series formula, or averaging K without weighting by area (core pi R^2 vs shell 3 pi R^2).
  variants: solid cylinder inside a cylindrical shell, heat along the length; two slabs side by side between the same walls; wall of one slab in series with two slabs in parallel
  anchor: jee-hostserver001-IePFxWpif4iMvXIYdhYDr (medium, 2019)
- **TPM22b Junction networks: heat currents balance at a node** x2 (level 2-4, real E/M/H 0/3/1, n=5, 2019-26: 4, last 2026, imp 2.856, picture yes 100%: rods meeting at a junction or a frame of rods with end temperatures marked)
  idea: In steady state the net heat current into any junction is zero: sum of (T_i - theta)/R_i = 0 gives the junction temperature. | trap: Assuming a connecting or bridging rod carries no heat, or treating a branched set-up as one series line.
  variants: Y-shaped joint of three rods with end temperatures: heat current or junction temperature; rod joined at the middle of another, three ends held: heat current in the side rod; bent rod bridging two points of a rod: temperature difference across it; three conductors of different K and area meeting at one point; hard: frame of rods of two materials, two junction temperatures at once (2026)
  anchor: pyq-jm-2026-01-22-s1-q37 (hard, 2026, picture)

### Radial and non-uniform conduction by integration
- **TPM23 Radial and non-uniform conduction by integration** (level 3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2021, imp 0.328, picture no 0%)
  idea: When the area or K changes along the path, add thin layers: dT = H dr/(K A(r)); between spherical shells H = 4 pi K r1 r2 dT/(r2 - r1). | trap: Using the flat-slab formula with an average area.
  variants: heat flow between concentric spherical shells; cylindrical pipe: H = 2 pi K L dT / ln(r2/r1); tapered rod or K varying with x
  anchor: jee-hostserver001-1ktjnr4zg (medium, 2021)
- **TPM34 Ice layer thickening on a pond** (level 3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: Heat conducted up through the ice of thickness x freezes the water below: rho L dx/dt = K theta / x, so time is proportional to x2^2 - x1^2. | trap: Taking time proportional to the thickness added.
  variants: time for ice to grow from x1 to x2 with air at -theta; ratio of times to grow 1->2 cm and 2->3 cm

## Newton's law of cooling

### Newton's law of cooling: time and temperature calculations
- **TPM24 Newton's law of cooling: time or temperature over intervals** x2 (level 2-4, real E/M/H 0/6/1, n=7, 2019-26: 7, last 2025, imp 3.839, picture no 0%)
  idea: Rate of fall is proportional to (mean body temperature in the interval - surroundings); exactly, T - T0 falls exponentially. | trap: Assuming equal drops in equal times, or using an end temperature instead of the mean.
  variants: temperature after the next equal interval (hard form); time to cool through another interval in the same room; ratio of times for small drops at different excess temperatures; statements mixing Newton's law with a Stefan T^4 ratio; exponential form: ln(T - T0) vs t is a straight line
  anchor: jee-hostserver001-m6qipm83 (medium, 2025)

## Thermal radiation

### Stefan–Boltzmann law: power radiated by a hot body
- **TPM25 Stefan-Boltzmann law: power radiated P = e sigma A T^4** (level 1-2, real E/M/H 0/1/0, n=2, 2019-26: 1, last 2025, imp 1.005, picture no 0%)
  idea: Power radiated is e sigma A T^4 with T in kelvin and A the radiating surface; net loss to surroundings is e sigma A (T^4 - T0^4). | trap: Using Celsius, squaring T instead of the fourth power, or taking cross-section instead of surface area.
  variants: ratio of power of two spheres of different radius and temperature; emissivity of a bulb filament from its power and size; net power lost to surroundings at T0; factor by which T must rise to double the power
  anchor: jee-hostserver001-m9e5j908 (medium, 2025)

### Sun, stars and planets: luminosity, solar constant and energy balance
- **TPM26 Radiation from a star received far away** (level 1-2, real E/M/H 1/0/0, n=1, 2019-26: 0, last 2004, imp 0.007, picture no 0%)
  idea: Luminosity 4 pi R^2 sigma T^4 spreads over 4 pi d^2, so received intensity is proportional to R^2 T^4 / d^2; a planet's temperature follows from absorbed = emitted. | trap: Forgetting that R (and d) also enter, not just T^4.
  variants: sun's T and R doubled: ratio received on earth; solar constant from the sun's T, R and distance; equilibrium temperature of a planet
  anchor: jee-hostserver001-EZB4fpmf7oBd1OMJ (easy, 2004)

## Calorimetry and change of state

### Change of state: melting, boiling, evaporation and sublimation
- **TPM27 Change of state at constant temperature: latent heat absorbed or released** (level 1, real E/M/H 1/0/0, n=1, 2019-26: 0, last 2002, imp 0.005, picture no 0%)
  idea: Melting and boiling take in latent heat at constant temperature; freezing and condensing give it out, so a freezing body loses energy (and, by E = mc^2, a tiny mass). | trap: Thinking temperature must change when heat is given, or that the mass is exactly unchanged.
  variants: mass of water on freezing (mass-energy); why steam at 100 C burns more than water at 100 C; why temperature stays constant while ice melts
  anchor: jee-hostserver001-4nuBvzWOAdZ8p2PV (easy, 2002)
- **TPM36 Pressure shifts melting and boiling points** (level 1, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: Boiling point rises with pressure (pressure cooker) and falls at low pressure (hills); the melting point of ice falls with pressure (regelation). | trap: Thinking boiling point is fixed at 100 C, or that pressure raises the melting point of ice.
  variants: pressure cooker cooks faster; water boils below 100 C on a mountain; wire with weights passes through an ice block (regelation); sublimation of dry ice at 1 atm

## Thermal radiation

### Wien's displacement law and the black-body spectrum
- **TPM28 Wien's displacement law: lambda_max T = b** (level 1-2, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture depends 0%: intensity vs wavelength curves at different temperatures)
  idea: The wavelength of peak emission is inversely proportional to absolute temperature (b = 2.9 x 10^-3 m K); hotter bodies peak at shorter wavelength. | trap: Using Celsius, or inverting the ratio when T changes.
  variants: temperature of a star from its lambda_max; shift of the peak when T is doubled; lambda_max given, then intensity sigma T^4 (with Stefan); spectral curves at two temperatures: which is hotter (peak and area)

## Newton's law of cooling

### Rate of cooling: comparing bodies by area, mass and specific heat
- **TPM29 Which body cools faster: rate of cooling proportional to A/(m s)** (level 2, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: Initial rate of fall dT/dt = e sigma A (T^4 - T0^4)/(m s) (or h A dT/(m s)), so bodies are compared by surface area per heat capacity. | trap: Thinking the larger body cools faster because it radiates more power.
  variants: sphere, cube and thin plate of same mass and material: which cools fastest; two spheres of one material, radii r1 and r2: ratio of cooling rates (proportional to 1/r); two liquids in identical vessels: ratio of specific heats from cooling times; hollow and solid spheres of the same radius

## Thermal radiation

### Black body, emissivity and Kirchhoff's law
- **TPM30 Black body and Kirchhoff's law: a good absorber is a good emitter** (level 1, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: At a given wavelength and temperature emissivity equals absorptivity, so the best absorber (black body) is the best emitter. | trap: Thinking a shiny or white surface emits more when hot, or that a black body is always black to the eye.
  variants: which surface is closest to a black body; black spot on a white plate heated in the dark: which glows brighter; emissivity of a body that absorbs a given fraction

## Conduction and modes of heat transfer

### Convection and choosing the mode
- **TPM31 Convection and the three modes of heat transfer** (level 1, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: Convection is bulk flow of a fluid driven by density difference under gravity; conduction needs a medium, radiation needs none. | trap: Expecting convection in a solid or in free fall (no gravity), or radiation to need a medium.
  variants: sea breeze by day, land breeze by night; why a room is heated from below and cooled from above; which mode carries heat in a given situation (vacuum, liquid, solid)

## Thermal expansion

### Linear expansion of solids: dL = alpha L dT
- **TPM33 Metal scale used at another temperature reads wrong** (level 2-3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: Each division of the scale has grown by (1 + alpha_s dT), so true length = reading x (1 + alpha_s dT); if the object also expands, reading = L (1 + (alpha_o - alpha_s) dT). | trap: Correcting in the wrong direction (a hot scale reads LESS than the true length).
  variants: steel tape calibrated at 20 C used at 40 C: true length; copper rod measured with a steel scale at a higher temperature; error per metre of a scale

## Ranked by importance

1. TPM16 Heat budget through stages with latent heat (4.381)
2. TPM24 Newton's law of cooling: time or temperature over intervals (3.839)
3. TPM15 Mixing with ice or steam: decide the final state first (3.275)
4. TPM08 Blocked expansion: thermal stress Y alpha dT (pressure K gamma dT) (3.239)
5. TPM22b Junction networks: heat currents balance at a node (2.856)
6. TPM13 Mechanical energy turned into heat (may also melt) (2.619)
7. TPM21 Conductors in series: same heat current, resistances add (2.27)
8. TPM19 Heating curve: slopes and flat parts (2.218)
9. TPM12 Heater, burner or geyser heats water: P t (efficiency) = m s dT (2.179)
10. TPM05 Area, volume and density change: beta = 2 alpha, gamma = 3 alpha (1.999)
11. TPM10 Two rods together: add expansions (joined) or equal expansions (constant difference) (1.922)
12. TPM02 New or faulty linear scale from its two fixed points (1.874)
13. TPM04 Linear expansion of one length: dL = alpha L dT (1.869)
14. TPM01 Celsius-Fahrenheit-Kelvin: a reading vs a change (1.64)
15. TPM20 One slab or rod: heat current H = K A dT / L (1.41)
16. TPM14 Calorimetry without change of state: heat lost = heat gained (1.225)
17. TPM25 Stefan-Boltzmann law: power radiated P = e sigma A T^4 (1.005)
18. TPM03 Constant-volume gas thermometer: P proportional to absolute T (0.922)
19. TPM11 Heat capacity, specific heat, water equivalent: meaning and dimensions (0.645)
20. TPM09 Bimetallic strip: which way it bends (0.328)
21. TPM23 Radial and non-uniform conduction by integration (0.328)
22. TPM07 Liquid in an expanding vessel: real vs apparent expansion (0.262)
23. TPM18 Evaporation under vacuum freezes the rest (0.21)
24. TPM22a Conductors side by side (parallel): equivalent conductivity (0.21)
25. TPM06 Pendulum clock and temperature (0.107)
26. TPM26 Radiation from a star received far away (0.007)
27. TPM27 Change of state at constant temperature: latent heat absorbed or released (0.005)
28. TPM28 Wien's displacement law: lambda_max T = b (0)
29. TPM29 Which body cools faster: rate of cooling proportional to A/(m s) (0)
30. TPM30 Black body and Kirchhoff's law: a good absorber is a good emitter (0)
31. TPM31 Convection and the three modes of heat transfer (0)
32. TPM32 Anomalous expansion of water: densest at 4 C (0)
33. TPM33 Metal scale used at another temperature reads wrong (0)
34. TPM34 Ice layer thickening on a pond (0)
35. TPM35 Specific heat that varies with temperature: integrate (0)
36. TPM36 Pressure shifts melting and boiling points (0)
