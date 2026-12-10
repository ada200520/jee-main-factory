# Oscillations (Physics): type map, 45 types

Real JEE Main 2019-26: 117 questions, easy/medium/hard 53/35/12 %, pictures 18%. Anchors (41 types): 54/34/12 %. In scope 42 types, 8 asked twice -> 50 questions if every type is asked; pictures: yes 6 types, depends 5.

Reviewer verdict: major fixes. Splits: O10 (three equal-gap readings, O41), O17 (time averages, O43), O21 (two blocks, reduced mass, O42), O26 (effective length to bob's centre of mass, O44), O28 (sideways vector g_eff, O45). Merged O04 into O13 and O15 into O14. O20 now = cut springs only; words series/parallel moved to O21. Added physical pendulum (O46) and pendulums back in step (O47, no Bhokal question). Drafter put 2026 Q137 (floating cylinder) in O38: moved to O39, so real fit was 12/15. Q145 moved to O23. Damped, forced oscillations out (2024 syllabus). Unsure: O37 Lissajous (not in NCERT, asked 2022, kept); O27 overlaps Units and measurement. Teacher: check O47 and O46 year evidence.

Level = band 1-4 by the level rule; real E/M/H = Bhokal difficulty of the type's real questions (easy 1-2, medium 3, hard 4-5). Picture: yes = draw it; depends = only when the set-up must be seen; no = words. x2 = ask twice in a chapter test.

## Oscillatory motion and the condition for SHM

### Condition for SHM: restoring force and equation of motion
- **O01 Condition for SHM: read omega from a = -omega^2 x or F = -kx** (level 1-2, real E/M/H 1/0/0, n=1, 2019-26: 0, last 2005, imp 0.009, picture no 0%)
  idea: Bring the equation to d2x/dt2 = -omega^2 (x - x0): the coefficient of x is omega^2, x0 is the mean position, so T = 2pi/sqrt(coefficient). | trap: Taking T = 2pi*alpha or 2pi/alpha (forgetting the square root), or missing a shifted mean position x0.
  variants: d2x/dt2 + alpha x = 0: period; F = -kx with given mass: omega; a = -b(x - c): mean position and period; which force law gives SHM (F proportional to -x only)
  anchor: jee-hostserver001-6uyRBI1wBMOJBn9Y (easy, 2005)

### Recognising SHM from a given displacement function
- **O02 Which function is SHM and its period** (level 1-4, real E/M/H 0/1/1, n=3, 2019-26: 2, last 2026, imp 1.587, picture no 0%)
  idea: Reduce the function to one sinusoid of a single frequency about a fixed mean (then SHM); a sum of different commensurate frequencies is periodic but not SHM; incommensurate frequencies give a non-periodic motion. | trap: Calling every periodic function SHM, keeping period 2pi/omega for sin^2(omega t), or missing that omega and pi*omega frequencies never repeat together.
  variants: sin^2(omega t): SHM of period pi/omega about a shifted mean; pick the function with period pi/omega; hard: match list of sin^2, sin^3(2 omega t), sin(omega t)+cos(pi omega t) (non-periodic), cos(omega t)+cos(2 omega t) (periodic, not SHM)
  anchor: jee-hostserver001-FsHhtR64PT7qW01aGE1kmlw7pej (medium, 2021)

### Amplitude, phase and initial conditions of x = A sin(ωt + φ)
- **O03 Combine sin and cos into one amplitude and phase** (level 1-2, real E/M/H 3/0/0, n=4, 2019-26: 3, last 2021, imp 0.871, picture no 0%)
  idea: Rewrite a sinωt + b cosωt as A sin(ωt+φ) with A = √(a²+b²) | trap: Adding a and b directly
  variants: single particle amplitude; compare two SHMs
  anchor: jee-hostserver001-1ktbvioxk (easy, 2021)
- **O05 Initial phase from initial position and direction of motion** (level 1-3, real E/M/H 2/2/0, n=4, 2019-26: 4, last 2025, imp 2.167, picture depends 25%: x-t graph of the oscillation (read x(0) and the slope sign))
  idea: Put t = 0 in x = A sin(omega t + phi): x(0) fixes sin(phi) and the sign of v(0) = A omega cos(phi) picks between phi and pi - phi. | trap: Ignoring the direction of motion (phi vs pi - phi), e.g. A/2 moving towards -x gives 5pi/6, not pi/6.
  variants: x = A/2 moving +x or -x: phase; x(0) and v(0) given: amplitude C and phase; assertion: x0 and p0 fix the whole motion; read phase from an x-t graph
  anchor: jee2025-jee_main_2025_2801_s2_q31 (medium, 2025)

## Kinematics of SHM

### Graphs of x, v and a against time and against each other
- **O13 Phase relations and graphs of x, v and a** (level 1-2, real E/M/H 3/0/0, n=4, 2019-26: 3, last 2022, imp 1.079, picture depends 33%: graph options: v-x ellipse, a-x line, x/v/a-t curves)
  idea: From x = A sin(omega t): v leads x by pi/2 and a = -omega^2 x leads x by pi, so v-x is an ellipse, a-x a straight line of negative slope. | trap: Picking a parabola or circle for v-x, or giving a the same phase as x.
  variants: v against x: ellipse; phase of a written as cos(omega t + delta) relative to x; x, v, a against t
  anchor: jee-hostserver001-1l6gmqiah (easy, 2022)

### Maximum speed and maximum acceleration
- **O06 SHM as projection of uniform circular motion** (level 1-3, real E/M/H 1/1/0, n=2, 2019-26: 2, last 2023, imp 0.84, picture yes 100%: particle P on a circle with its x-projection)
  idea: SHM is the x-projection of circular motion of radius A at angular speed ω | trap: Using arc speed rather than the projection
  variants: x = r cos ωt; 30 degrees in 0.1 s then max acceleration of the projection
  anchor: jee-hostserver001-Xzhqs0lNtgLt4m6Ogy1klt31oz2 (medium, 2021, picture)
- **O07 Max speed and max acceleration** x2 (level 1-3, real E/M/H 6/0/0, n=8, 2019-26: 6, last 2025, imp 3.547, picture no 0%)
  idea: v_max = Aω and a_max = Aω², ω = √(k/m) | trap: Mixing A and ω or forgetting m in ω for two oscillators
  variants: T from v_max and A; a_max/v_max = ω; two springs equal masses ratio of v_max; F = -kx with v_max
  anchor: jee-hostserver001-m6qirec5 (easy, 2025)

### Velocity and acceleration at a given displacement
- **O08 Velocity or acceleration at a given displacement** x2 (level 1-3, real E/M/H 4/5/0, n=9, 2019-26: 9, last 2026, imp 5.235, picture no 0%)
  idea: v = ω√(A²-x²); two (x, v) readings give A and ω | trap: Using v = Aω at every position
  variants: v at x; find A from two readings; v² = 50 - x² form; a from a = -ω²x at x
  anchor: pyq-jm-2026-04-04-s1-q48 (easy, 2026)
- **O09 Speed suddenly changed at a position: new amplitude** (level 2-4, real E/M/H 0/1/1, n=3, 2019-26: 2, last 2024, imp 1.157, picture no 0%)
  idea: After the impulse, x stays but v changes, so use v² = ω²(A'²-x²) with new energy | trap: Keeping the old amplitude
  variants: speed trebled at 2A/3; speed trebled by air jet at x=5 cm
  anchor: jee-hostserver001-1l54813lr (medium, 2022)

### Position, velocity and phase at a given instant
- **O10 Position, velocity or acceleration at a given instant (or the instant of a given state)** (level 1-3, real E/M/H 3/1/0, n=5, 2019-26: 4, last 2026, imp 3.564, picture no 0%)
  idea: Substitute t into x = A sin(omega t + phi) and its derivatives, or solve the phase omega t + phi for the instant when v = 0, a = 0 or PE is maximum. | trap: Degrees vs radians, or forgetting the initial phase when finding the first instant.
  variants: speed at t = 1 s for x = sin pi(t + 1/3); velocity at t = 0 from x = 10 sin(omega t + pi/3); first instant of maximum speed / rest / zero acceleration; instant of maximum PE as a fraction of T
  anchor: pyq-jm-2026-01-28-s1-q48 (easy, 2026)
- **O41 Three positions at equal time gaps give the frequency** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 0, last 2018, imp 0.168, picture no 0%)
  idea: For x = A sin(omega t + phi) at t0, 2t0, 3t0: x(t0) + x(3t0) = 2 x(2t0) cos(omega t0), so cos(omega t0) = (a + c)/2b. | trap: Trying to solve for A and phi separately instead of using the sum-to-product identity.
  variants: positions a, b, c at t0, 2t0, 3t0: frequency
  anchor: jee-hostserver001-CTJxDgKJxL1pyelJYoyhf (hard, 2018)

### Time taken between two positions of SHM
- **O11 Time between two positions** x2 (level 1-3, real E/M/H 4/2/0, n=7, 2019-26: 6, last 2026, imp 3.56, picture no 0%)
  idea: Use phase angle difference/ω (reference circle), especially from mean or extreme | trap: Using the same time for equal displacements from mean and from extreme
  variants: mean to A/2; KE 75% at what time; A/2 to A; time to cover half amplitude
  anchor: pyq-jm-2026-04-06-s1-q37 (easy, 2026)

### Phase difference between two oscillating particles
- **O12 Phase difference between two SHMs** (level 2-4, real E/M/H 0/1/1, n=2, 2019-26: 0, last 2016, imp 0.143, picture no 0%)
  idea: Find each particle's phase from its position and direction, subtract | trap: Reading only positions and not directions
  variants: same amplitude, separation; cross at A/2 moving opposite
  anchor: jee-hostserver001-YgHkasDCKsJtSxFH (medium, 2011)

## Energy in SHM

### Kinetic and potential energy at a given displacement or time
- **O14 Kinetic and potential energy at a displacement (and the displacement for a given energy ratio)** x2 (level 1-3, real E/M/H 9/4/0, n=16, 2019-26: 13, last 2024, imp 5.706, picture no 0%)
  idea: PE = 1/2 k x^2, KE = 1/2 k (A^2 - x^2), total 1/2 k A^2 constant; solve forwards for an energy at x or backwards for the x (or time) giving a ratio. | trap: Using A/2 for KE = PE (it is A/sqrt(2)), or treating total energy as varying with x.
  variants: fraction of energy as KE at A/2; PE:KE ratio at A/2 or A/3; KE = PE at x = A/sqrt(2); KE 25% more than PE; time when KE = PE (T/8) for a hanging mass; amplitude from KE and PE at a given x
  anchor: jee-hostserver001-jaoe38c1lsf2apoc (easy, 2024)

### Total energy: how it scales with mass, frequency and amplitude
- **O16 Total energy scaling: which quantity is held fixed** (level 1-2, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2024, imp 0.64, picture no 100%)
  idea: E = 1/2 k A^2 = 1/2 m omega^2 A^2: with the same spring and amplitude E does not change with mass; with omega fixed it scales with m; it always scales with A^2. | trap: Doubling the energy when the mass is doubled on the same spring at the same amplitude.
  variants: mass doubled, same spring and amplitude; amplitude doubled: energy x4; frequency and amplitude both changed
  anchor: pyq-jm-2024-04-04-s2-phy-14 (easy, 2024, picture)

### Graphs and averages of kinetic and potential energy
- **O17 Energy against time or position: KE and PE oscillate at 2 omega** x2 (level 1-4, real E/M/H 1/1/2, n=4, 2019-26: 4, last 2026, imp 3.09, picture yes 50%: given x-t graph and U-t or K-x graph options)
  idea: KE = E cos^2(omega t) and PE = E sin^2(omega t) oscillate at 2 omega (period T/2); read U-t or K-x graph shapes and slopes from this. | trap: Giving the energy the same frequency as the displacement, or drawing K-x about the wrong mean when the motion is x0 sin^2.
  variants: KE oscillates at 176 rad/s: frequency of the oscillator; U-t graph from a given x-t graph; hard: slope of U-t is maximum at t = T/8; hard: K against x for x = x0 sin^2(t/2) (mean at x0/2)
  anchor: pyq-jm-2021-08-27-s1-q09 (medium, 2021, picture)
- **O43 Time averages of kinetic and potential energy** (level 1-3, real E/M/H 1/0/0, n=2, 2019-26: 1, last 2021, imp 0.342, picture no 0%)
  idea: The time average of sin^2 or cos^2 over a full or quarter cycle is 1/2, so average KE = average PE = E/2 = 1/4 m omega^2 A^2. | trap: Averaging over displacement (gives 2E/3) instead of over time, or saying KE equals PE at every instant.
  variants: average KE from mean to extreme in terms of m, a, frequency; true/false statements on averages and total energy
  anchor: jee-hostserver001-1ktjpuusx (easy, 2021)

### Potential energy function and small oscillations about equilibrium
- **O18 Small oscillations from a potential energy function** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2022, imp 0.41, picture no 0%)
  idea: ω² = U''(x0)/m at the minimum | trap: Using U'(x) (which is zero at equilibrium) instead of U''(x0), or not first finding the equilibrium x0.
  variants: U = 4(1 - cos 4x): small-oscillation period; U(x) with a minimum (e.g. a/x^2 - b/x): find x0 then U''(x0)
  anchor: jee-hostserver001-1l6ntvsk9 (medium, 2022)

## Spring-mass systems

### Time period of a spring-mass system
- **O19 Time period of a spring-mass system** (level 1-2, real E/M/H 3/0/0, n=4, 2019-26: 3, last 2024, imp 1.798, picture no 0%)
  idea: T = 2pi sqrt(m/k): T scales as sqrt(m) on the same spring; k can come from F = -kx. | trap: Forgetting the square root
  variants: mass increased by m: T becomes 5T/3; mass +3 kg adds one second; frequency ratio with 9m; period from F = -50x
  anchor: jee-hostserver001-lsana2vl (easy, 2024)

### Springs in series, parallel and cut springs
- **O20 Cutting a spring: k inversely proportional to length** (level 1-2, real E/M/H 2/0/0, n=3, 2019-26: 2, last 2026, imp 2.505, picture no 0%)
  idea: k times natural length is constant, so a piece of fraction f of the length has spring constant k/f (n equal parts: nk each, period T/sqrt(n)). | trap: Thinking the cut piece keeps the same k, or giving the smaller piece the smaller k.
  variants: cut into n equal parts: period of each; cut in ratio 1:3: k of smaller piece; cut to half: frequency ratio sqrt(2)
  anchor: pyq-jm-2026-01-24-s1-q31 (easy, 2026)
- **O21 Equivalent spring constant: series, parallel and springs on both sides** x2 (level 1-3, real E/M/H 5/2/0, n=9, 2019-26: 7, last 2024, imp 3.014, picture yes 86%: spring-block arrangement (springs on both sides, in series to a wall, on an incline, mixed network))
  idea: Springs sharing the same extension add (parallel: k1 + k2, including springs on opposite sides of a block); springs carrying the same force add reciprocally (series); then omega = sqrt(k_eq/m). | trap: Treating springs on opposite sides of a block as series, or adding series spring constants directly.
  variants: two springs in series: period from t1, t2; identical springs in parallel on a heavier block; block between two springs (horizontal or on an incline); figure (a) vs (b): series vs parallel periods; hard: mixed series-parallel network in a figure
  anchor: pyq-jm-2023-04-06-s1-q43 (easy, 2023, picture)

### Collisions and added masses in oscillating systems
- **O42 Two blocks joined by a spring: reduced mass** (level 2-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2026, imp 1.578, picture yes 100%: two blocks on a smooth floor joined by the spring(s))
  idea: Two free masses joined by a spring oscillate about their centre of mass with omega = sqrt(k/mu), mu = m1 m2/(m1 + m2) (k may first be a k_eq). | trap: Using one mass or the total mass m1 + m2 instead of the reduced mass.
  variants: 1 kg and 0.2 kg joined by one stretched spring: omega; hard: 200 g and 800 g with a system of springs (k_eq then reduced mass)
  anchor: pyq-jm-2026-01-28-s2-q45 (medium, 2026, picture)
- **O22 Mass added or removed during oscillation** (level 2-4, real E/M/H 0/1/2, n=5, 2019-26: 3, last 2022, imp 1.202, picture depends 33%)
  idea: At the mean position the extra mass changes the speed by momentum conservation (Mv = (M+m)v') and omega changes, so A' = v'/omega'; at the extreme position v = 0 so A stays and only T changes. | trap: Changing only omega and keeping the old speed, or treating a mass added at the extreme like one added at the mean.
  variants: mass placed gently at the mean: A1/A2 = sqrt((M+m)/M); half the mass breaks off at the mean; mass added at the extreme: A unchanged; hard: particle sticks every time the oscillator crosses equilibrium, amplitude after n collisions
  anchor: jee-hostserver001-38P6BbDb1DA1trTd3vjgy2xukf3qtlip (medium, 2020)

### Vertical spring oscillations
- **O23 Constant force on a spring oscillator: gravity, incline or lift only shifts the mean** (level 2-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2026, imp 1.512, picture no 0%)
  idea: A constant force shifts the mean position by F/k but not omega; for a hanging mass the static extension x0 = mg/k gives omega = sqrt(g/x0). | trap: Putting g into omega, measuring amplitude from the unstretched length, or using only the amplitude (not static extension + amplitude) for the maximum energy stored in the spring.
  variants: static extension given: frequency; y = y0 sin^2(omega t) from the unstretched end: omega; hard: maximum spring energy = 1/2 k (x0 + A)^2; spring block on an incline or in a lift: period unchanged
  anchor: pyq-jm-2026-04-06-s2-phy-36 (hard, 2026)

### Constant extra force on a spring oscillator: gravity, lift, incline, rotating disc
- **O24 Constant extra force or rotating spring system** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2020, imp 0.262, picture depends 0%: rotating disc with spring) OUT OF SYLLABUS: Not an oscillation idea: Q040 asks the extension of a spring on a rotating disc (spring force = centripetal force), a circular-motion question (Bhokal mis-tag); the constant-force-on-a-spring idea lives in O23
  idea: Constant force shifts mean position; centrifugal extension from mω²r = kΔl | trap: Using natural length instead of stretched radius
  variants: spring on rotating disc

### Block on a block or platform: contact and slipping limits
- **O25 Block on block: contact and slipping limit** (level 2-4, real E/M/H 0/0/1, n=2, 2019-26: 1, last 2025, imp 1.107, picture depends 100%: two blocks and spring)
  idea: Top block stays if its max acceleration Aω² ≤ μg (or ≤ g for vertical) | trap: Ignoring whether limit uses μg or g
  variants: washer on piston; two blocks with friction
  anchor: pyq-jm-2025-04-03-s1-phy-01 (hard, 2025, picture)

## Pendulums

### Time period of a simple pendulum
- **O26 Simple pendulum period and its scaling** x2 (level 1-3, real E/M/H 5/1/0, n=7, 2019-26: 6, last 2026, imp 4.571, picture no 17%: only for the graph form: L-T or L-T^2 options)
  idea: T = 2pi sqrt(l/g), independent of mass and (small) amplitude; T scales as sqrt(l), so l is proportional to T^2. | trap: Changing T linearly with l (21% longer gives 10% not 21%), or making T depend on the bob's mass.
  variants: length x1/16 or +21%: new period; g from a 2 m pendulum of period 2 s; length from y = A sin(pi t + phi); length needed to double the number of oscillations; graph of L against T (parabola) or T^2 (line); equal angular accelerations: theta/l equal
  anchor: pyq-jm-2026-01-23-s1-q41 (easy, 2026)
- **O44 Effective length runs to the bob's centre of mass** (level 1-3, real E/M/H 1/1/0, n=2, 2019-26: 0, last 2005, imp 0.014, picture no 0%)
  idea: The pendulum length is measured from the support to the centre of mass of the bob (or swinging person), so a shift of that centre changes T. | trap: Saying T is unchanged because mass does not matter (leaking bob: T first increases, then returns as the centre of mass falls and rises).
  variants: child stands up on a swing: T decreases; hollow bob full of water leaks: T first increases then decreases to the original
  anchor: jee-hostserver001-MFDKspc0MnNCPOLv (easy, 2002)
- **O27 Error in g measured with a simple pendulum** (level 2-3, real E/M/H 0/2/0, n=3, 2019-26: 2, last 2021, imp 0.676, picture no 0%)
  idea: g = 4 pi^2 L / T^2, so dg/g = dL/L + 2 dT/T, with dT taken from the clock resolution over the total time of N oscillations. | trap: Forgetting the factor 2 on dT/T, or dividing the clock resolution by the time of one oscillation instead of the total time.
  variants: percentage error in g from L accuracy and time of 100 oscillations; stop-watch resolution 1 s over 40 or 200 oscillations
  anchor: jee-hostserver001-AAufQa38qwmRel8etd1kmlhlvfe (medium, 2021)
- **O32 Maximum tension in a pendulum string** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2023, imp 0.512, picture no 0%)
  idea: T_max = mg + mv²/l at the mean position with v from energy | trap: Taking mg only
  variants: amplitude 10 cm, l=100 cm
  anchor: jee-hostserver001-1lh31mrk8 (hard, 2023)
- **O47 Two pendulums back in step** (level 2-3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: Two pendulums started together are next in the same phase after the smallest whole numbers n1, n2 with n1 T1 = n2 T2 (T proportional to sqrt(l)). | trap: Using the length ratio instead of its square root, or counting the longer pendulum's swings.
  variants: lengths 121 cm and 100 cm: swings of the shorter one until in phase again; lengths 1.44 m and 1 m

### Pendulum in an accelerating frame or with an extra force
- **O28 Pendulum in a lift or with a vertical extra force: g_eff = g +/- a** (level 1-2, real E/M/H 2/0/0, n=2, 2019-26: 2, last 2022, imp 0.737, picture no 0%)
  idea: In a vertically accelerating frame (or with a vertical constant force) g_eff = g + a for upward acceleration and g - a for downward; T = 2pi sqrt(l/g_eff). | trap: Wrong sign of a (lift accelerating up makes T smaller); free fall gives g_eff = 0, no oscillation.
  variants: lift up with g/2 or g/6; lift down with a; freely falling lift; charged bob in a vertical field: g +/- qE/m
  anchor: jee-hostserver001-1l58bke0g (easy, 2022)
- **O45 Pendulum with a sideways acceleration or force: vector g_eff** (level 1-3, real E/M/H 1/1/0, n=2, 2019-26: 2, last 2026, imp 1.66, picture no 0%)
  idea: Add the sideways pseudo-force or extra force to gravity as vectors: g_eff = |g - a_frame + F/m| (e.g. sqrt(g^2 + (qE/m)^2), or g cos(alpha) down a smooth incline); the string tilts to the new mean and T = 2pi sqrt(l/g_eff), tension there = m g_eff. | trap: Adding magnitudes (g + a) for a sideways force, or using mg for the tension at the tilted equilibrium.
  variants: vehicle sliding down a smooth incline: g cos(alpha); car accelerating horizontally: sqrt(g^2 + a^2); charged bob in a horizontal field: tension sqrt(m^2 g^2 + q^2 E^2) and period
  anchor: pyq-jm-2026-01-22-s1-q41 (easy, 2026)
- **O29 Pendulum in a liquid (buoyancy)** (level 2-3, real E/M/H 0/2/0, n=3, 2019-26: 2, last 2022, imp 0.745, picture no 0%)
  idea: g_eff = g(1 - ρ_liquid/ρ_bob) | trap: Forgetting buoyancy lowers g_eff
  variants: bob in water; bob in liquid of density; relative density 5
  anchor: jee-hostserver001-1l6rivslm (medium, 2022)

### Pendulum at different places and pendulum clocks
- **O30 Pendulum at another height or planet** x2 (level 1-3, real E/M/H 2/4/0, n=6, 2019-26: 6, last 2025, imp 3.771, picture no 0%)
  idea: g' = GM/R² at planet; g' = g(R/(R+h))² at height; T ∝ 1/√g | trap: Using g ∝ 1/h
  variants: height R; planet mass 4x radius 2x; space station clock; assertion-reason on mountain
  anchor: jee2025-jee_main_2025_2901_s1_q41 (easy, 2025)
- **O31 Seconds pendulum: period 2 s** (level 1-3, real E/M/H 1/1/0, n=2, 2019-26: 2, last 2024, imp 0.968, picture no 0%)
  idea: A seconds pendulum has period 2 s (1 s from one extreme to the other), so l = g/pi^2 for the local g. | trap: Taking its period as 1 s.
  variants: definition statements; length with g=π²
  anchor: pyq-jm-2021-02-26-s2-phy-16 (easy, 2021)

### Torsional pendulum and angular SHM
- **O33 Torsional oscillations and moment of inertia** (level 2-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2019, imp 0.419, picture depends 50%: rod suspended by wire)
  idea: T = 2π√(I/C); added masses change I; energy and tension at mean position | trap: Using mass instead of I
  variants: masses added on rod change frequency 20 percent; tension at mean position; dumbbell on wire
  anchor: jee-hostserver001-BYsxQYSbAykOPe28jcSIQ (medium, 2019)
- **O34 Angular SHM of a rod with springs** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2019, imp 0.21, picture yes 100%: rod AB with springs at ends)
  idea: Restoring torque from springs gives τ = -Cθ, ω² = C/I | trap: Treating as linear SHM
  variants: rod pivoted with springs at ends
  anchor: jee-hostserver001-XpymcNq7IaX5vgnpWBR4G (hard, 2019, picture)

## Damped and forced oscillations

### Forced oscillations and resonance
- **O35 Forced oscillation and resonance** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 0, last 2004, imp 0.007, picture no 0%) OUT OF SYLLABUS: Forced oscillations and resonance were removed from the rationalised NCERT (2023) and the NTA JEE Main 2024+ syllabus; last asked 2004
  idea: Driven amplitude ∝ 1/(ω0²-ω²), resonance at ω = ω0 | trap: Using sum ω0²+ω²
  variants: response amplitude

### Damped oscillations
- **O36 Damped oscillation amplitude** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2021, imp 0.328, picture no 0%) OUT OF SYLLABUS: Damped oscillations were removed from the rationalised NCERT (2023) and the NTA JEE Main 2024+ syllabus; last asked 2021
  idea: A = A0 e^{-bt/2m}; read the decay constant | trap: Using b instead of b/2m
  variants: time for amplitude to halve

## Superposition of SHMs

### Perpendicular SHMs and Lissajous figures
- **O37 Perpendicular SHMs and Lissajous figures** (level 1-2, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2022, imp 0.41, picture no 0%)
  idea: Eliminate t between x and y: equal amplitude phases π/2 give circle, in phase a line | trap: Calling any two-axis equation an ellipse
  variants: x = 4 sin(π/2 - ωt), y = 4 sin ωt
  anchor: jee-hostserver001-1l568jzrd (easy, 2022)

### Resultant of two SHMs along the same line with the same frequency
- **O38 Resultant of two SHMs on one line** (level 1-3, real E/M/H 1/1/0, n=2, 2019-26: 2, last 2025, imp 1.41, picture no 0%)
  idea: Two same-frequency SHMs on one line add like vectors (phasors): A^2 = A1^2 + A2^2 + 2 A1 A2 cos(delta); the result is SHM of the same omega. | trap: Adding amplitudes directly, or forgetting that a_max of the resultant uses the resultant amplitude.
  variants: equal amplitude and frequency, resultant; phase π/3 with √7 amplitudes
  anchor: pyq-jm-2022-07-25-s2-phy-27 (easy, 2022)

## Other systems executing SHM

### Floating bodies and liquid columns
- **O39 Floating body or liquid column oscillation** (level 1-3, real E/M/H 1/2/0, n=3, 2019-26: 3, last 2026, imp 2.46, picture no 0%)
  idea: Extra depth x gives extra buoyancy rho g A x as the restoring force, so omega^2 = rho g A / m (for a U-tube column, restoring force 2 rho g A x on the whole column). | trap: Using the body's own density or forgetting that only the extra immersed volume restores; for a U-tube forgetting the factor 2.
  variants: cylinder floating vertically: T = 2pi sqrt(M/(rho A g)); bottle of water in a pond; light hollow cube in water; liquid column in a U-tube: T = 2pi sqrt(L/2g)
  anchor: pyq-jm-2026-01-24-s1-q33 (easy, 2026)

### Motion through a tunnel in Earth and other gravitational or electric forces
- **O40 Tunnel through the Earth** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2021, imp 0.328, picture no 0%)
  idea: Component of gravity along chord is mg x/R, so T = 2π√(R/g) for any chord | trap: Thinking T depends on chord distance
  variants: chord at R/2
  anchor: jee-hostserver001-hD12lNb0C5ziDINBjA1klthpg5z (medium, 2021)

## Pendulums

### Physical (compound) pendulum
- **O46 Physical (compound) pendulum** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2026, imp 1.25, picture yes 100%: the rigid body (disc, rod or ring) with the pivot axis marked)
  idea: A rigid body swinging about a fixed axis has T = 2pi sqrt(I/(m g d)), with I about the pivot (parallel axis theorem) and d the pivot-to-centre-of-mass distance. | trap: Using the length to the centre (simple pendulum l = d) or I about the centre of mass instead of about the pivot.
  variants: disc about a point on its rim: 2pi sqrt(3R/2g); rod about one end: 2pi sqrt(2L/3g); ring on a nail, in its plane vs perpendicular to it; minimum period when d equals the radius of gyration
  anchor: pyq-jm-2026-04-04-s2-q35 (medium, 2026, picture)

## Ranked by importance

1. O14 Kinetic and potential energy at a displacement (and the displacement for a given energy ratio) (5.706)
2. O08 Velocity or acceleration at a given displacement (5.235)
3. O26 Simple pendulum period and its scaling (4.571)
4. O30 Pendulum at another height or planet (3.771)
5. O10 Position, velocity or acceleration at a given instant (or the instant of a given state) (3.564)
6. O11 Time between two positions (3.56)
7. O07 Max speed and max acceleration (3.547)
8. O17 Energy against time or position: KE and PE oscillate at 2 omega (3.09)
9. O21 Equivalent spring constant: series, parallel and springs on both sides (3.014)
10. O20 Cutting a spring: k inversely proportional to length (2.505)
11. O39 Floating body or liquid column oscillation (2.46)
12. O05 Initial phase from initial position and direction of motion (2.167)
13. O19 Time period of a spring-mass system (1.798)
14. O45 Pendulum with a sideways acceleration or force: vector g_eff (1.66)
15. O02 Which function is SHM and its period (1.587)
16. O42 Two blocks joined by a spring: reduced mass (1.578)
17. O23 Constant force on a spring oscillator: gravity, incline or lift only shifts the mean (1.512)
18. O38 Resultant of two SHMs on one line (1.41)
19. O46 Physical (compound) pendulum (1.25)
20. O22 Mass added or removed during oscillation (1.202)
21. O09 Speed suddenly changed at a position: new amplitude (1.157)
22. O25 Block on block: contact and slipping limit (1.107)
23. O13 Phase relations and graphs of x, v and a (1.079)
24. O31 Seconds pendulum: period 2 s (0.968)
25. O03 Combine sin and cos into one amplitude and phase (0.871)
26. O06 SHM as projection of uniform circular motion (0.84)
27. O29 Pendulum in a liquid (buoyancy) (0.745)
28. O28 Pendulum in a lift or with a vertical extra force: g_eff = g +/- a (0.737)
29. O27 Error in g measured with a simple pendulum (0.676)
30. O16 Total energy scaling: which quantity is held fixed (0.64)
31. O32 Maximum tension in a pendulum string (0.512)
32. O33 Torsional oscillations and moment of inertia (0.419)
33. O18 Small oscillations from a potential energy function (0.41)
34. O37 Perpendicular SHMs and Lissajous figures (0.41)
35. O43 Time averages of kinetic and potential energy (0.342)
36. O40 Tunnel through the Earth (0.328)
37. O34 Angular SHM of a rod with springs (0.21)
38. O41 Three positions at equal time gaps give the frequency (0.168)
39. O12 Phase difference between two SHMs (0.143)
40. O44 Effective length runs to the bob's centre of mass (0.014)
41. O01 Condition for SHM: read omega from a = -omega^2 x or F = -kx (0.009)
42. O47 Two pendulums back in step (0)
