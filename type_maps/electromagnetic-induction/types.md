# Electromagnetic Induction (Physics): type map, 42 types

Real JEE Main 2019-26: 103 questions, easy/medium/hard 42/43/16 %, pictures 30%. Anchors (40 types): 42/42/15 %. In scope 42 types, 7 asked twice -> 49 questions if every type is asked; pictures: yes 13 types, depends 9.

Reviewer verdict: minor fixes. Draft structure sound. Added 5 types: force/power on a moving rod (Q104, Q066 moved from EI14), integrated motional emf (Q114), energy density (Q116), induced electric field (no Bhokal question, syllabus unsure), wire-loop mutual inductance (syllabus). Broadened EI16 (drag: terminal speed, decay), EI11 (Lenz force), EI30 (KVL with L dI/dt). Raised bands to reach 4 for EI05, EI10, EI18 (2026 hard ones); picture 'no' for EI27, EI28. Teacher check: whether EI41 induced E field is still in the 2027 syllabus; EI03 vs EI04 kept apart (given Φ(t) vs building flux from B, A, θ); transformer EI37 may also sit in the AC chapter.

Level = band 1-4 by the level rule; real E/M/H = Bhokal difficulty of the type's real questions (easy 1-2, medium 3, hard 4-5). Picture: yes = draw it; depends = only when the set-up must be seen; no = words. x2 = ask twice in a chapter test.

## Magnetic flux and Faraday's law

### Magnetic flux through a loop or coil
- **EI01 Magnetic flux as a dot product Φ = B·A (tilted or bent loop, field with components)** (level 1-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2020, imp 0.262, picture no 0%)
  idea: Flux is B·A with the area as a vector normal to each flat part of the loop, so take each face's normal and dot it with every field component, then add the faces | trap: Using |B||A| with the full field, or one normal for a loop bent across two planes
  variants: plane loop at angle θ to the field: Φ = BA cosθ (level 1); loop in a tilted plane with B having i and k parts; loop bent across two planes given by corner coordinates: add the flux through each face (hard)
  anchor: jee-hostserver001-ocbK6wJWvZ7prVZIQB7k9k2k5dvsvz6 (hard, 2020)
- **EI02 Flux of a dipole field: inside vs outside the loop plane** (level 2, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2020, imp 0.262, picture no 0%)
  idea: Field lines of a current loop close on themselves, so flux through the loop area is equal and opposite to flux through the rest of the plane | trap: Treating the outside flux as larger or equal in the same sense
  variants: compare flux through coil area with flux through the rest of the plane
  anchor: jee-hostserver001-RjoDgmNZ1AdNATxKiz7k9k2k5dglzs4 (medium, 2020)

### Faraday's law with flux given as a function of time or graph
- **EI03 Induced emf/current from flux given as Φ(t)** x2 (level 1-3, real E/M/H 4/1/0, n=6, 2019-26: 5, last 2024, imp 2.208, picture depends 40%: circuit with a resistor and the flux relation)
  idea: ε = -dΦ/dt by differentiating the given Φ(t) (or reading a graph), then I = ε/R; heat = ∫ε²/R dt | trap: Not differentiating before substituting t; forgetting the factor of the resistance or the sign
  variants: differentiate a polynomial Φ(t) at an instant, then I = ε/R; flux-time graph: emf is the slope of each segment (match the emf graph); total heat until the flux becomes zero: integrate ε²/R dt (hardest)
  anchor: jee-hostserver001-1l6i3vj9u (medium, 2022)

### Emf from a changing magnetic field in a fixed loop
- **EI04 Fixed loop in a changing field: ε = N A (dB/dt) cosθ** x2 (level 1-3, real E/M/H 2/8/0, n=10, 2019-26: 10, last 2026, imp 6.804, picture no 10%: loop shape with sizes when the area must be read from the figure)
  idea: The loop does not move, so emf = N x area x rate of change of the field component along the loop's normal; then current, heat or power follow from R | trap: Using the full B instead of its component normal to the loop, or using wire diameter as loop size
  variants: B falls at a steady rate to a new value: emf and current; B = B0 sin ωt: peak emf, or heat dissipated in one period; B given as a polynomial in t: current at an instant; normal of the loop at an angle to B: use cosθ; B-t graph: current in each time interval; capacitor in the loop: charge q = C A dB/dt
  anchor: pyq-jm-2026-01-21-s1-q39 (medium, 2026)
- **EI05 Loop inside or around a solenoid: only the area where the field exists counts** (level 2-4, real E/M/H 0/2/1, n=3, 2019-26: 3, last 2026, imp 2.024, picture no 0%)
  idea: B = μ0 n I exists only inside the solenoid, so flux = B x solenoid area (not the loop area); emf follows dI/dt, with I(t) shaped as sin or t(1-t) | trap: Using the larger ring's area, or ignoring that dI/dt changes sign
  variants: small loop inside a solenoid with sinusoidal current: peak emf; ring of larger radius around a solenoid with I = I0 t(1-t): sign and size of the induced current; loop sliding through the solenoid at a speed: motion inside the uniform field adds nothing, give the rms current (hard)
  anchor: jee-hostserver001-1lgvsfgid (medium, 2023)
- **EI06 Power dissipated vs turns, coil area and wire radius (P = ε²/R scaling)** (level 3-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2026, imp 1.66, picture no 0%)
  idea: Emf scales with N x coil area while the wire's resistance scales with N x coil perimeter / (wire radius)², so P = ε²/R changes with all of them together | trap: Counting only emf change and not the resistance change
  variants: N halved and wire radius doubled: ratio of power; second coil with changed N, coil area and wire radius: new power in terms of P (hard)
  anchor: pyq-jm-2026-04-02-s1-q38 (hard, 2026)

### Emf from a changing area, shape or orientation of a loop
- **EI07 Emf from changing area or radius of a loop** (level 2, real E/M/H 0/3/0, n=3, 2019-26: 3, last 2026, imp 2.274, picture no 0%)
  idea: ε = B dA/dt: differentiate the area (A = πr²) using the rate of change of the radius at that instant | trap: Using ΔA/Δt with the initial radius or forgetting the factor 2πr
  variants: circular loop shrinking or expanding at a constant rate of radius; circular loop reshaped into a square of the same wire in a given time: average emf from ΔA/Δt
  anchor: pyq-jm-2026-01-23-s2-q29 (medium, 2026)
- **EI08 Conceptual: what must change to induce an emf** (level 1-2, real E/M/H 1/1/0, n=2, 2019-26: 2, last 2023, imp 0.84, picture depends 50%: coil with field direction shown)
  idea: An emf needs a change in flux (B, area or orientation). Uniform-field translation gives none, and a field parallel to the plane gives no flux to change | trap: Thinking motion alone or any field change induces an emf
  variants: pick the correct ways to induce emf (statement choice); which field direction and change gives induced current in a coil
  anchor: jee-hostserver001-1lh248pml (easy, 2023)

### Induced charge and average emf: q = ΔΦ/R
- **EI09 Induced charge and average emf: q = ΔΦ/R** (level 1-3, real E/M/H 2/1/0, n=4, 2019-26: 3, last 2024, imp 1.369, picture depends 33%: coil moved into or out of a field with galvanometer)
  idea: Charge through a closed circuit = NΔΦ/R, independent of the time taken; average emf = NΔΦ/Δt (sign by convention) | trap: Dividing by time for charge, or ignoring resistance of the galvanometer in series
  variants: field removed or reversed through N turns; charge over part of a sinusoidal field cycle; average emf for a tilted loop removed from field
  anchor: jee-hostserver001-jaoe38c1lsc3ir9a (easy, 2024)

## Lenz's law

### Direction of induced current in loops and coupled circuits
- **EI10 Lenz's law: direction of induced current in coupled loops and circuits** (level 2-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2026, imp 1.578, picture depends 50%: sliding bar on rails with resistor branches, or coils with current directions marked)
  idea: The induced current opposes the change in flux; decide for each loop whether its flux increases or decreases | trap: Using the sign of B instead of the direction of the flux change
  variants: sliding bar with two resistor branches: direction in each; coaxial coils with opposite currents moving towards or away from the middle coil: add both flux changes (hard); loop near a long wire whose current increases or decreases
  anchor: jee-hostserver001-QyNV06QndoSPsUZDwN1kmhp6rk2 (medium, 2021, picture)

### Lenz's law and conservation of energy
- **EI11 Lenz's law with a moving magnet: opposition to approach and recession** (level 1-2, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2020, imp 0.262, picture yes 100%: magnet and coil with galvanometer)
  idea: The induced current opposes the relative motion: it repels an approaching magnet and attracts a receding one, so the galvanometer deflects one way on entry, reads zero while the flux is steady, the other way on exit, and a falling magnet has acceleration below g | trap: Assuming a steady current while the magnet is fully inside, or the same deflection direction at entry and exit
  variants: galvanometer deflection sequence as a magnet passes through a coil; magnet dropped through a ring: acceleration less than g on entry and exit; ring repelled when the current in a nearby coil is switched on
  anchor: pyq-jm-2020-09-04-s1-q15 (easy, 2020, picture)

## Motional emf

### Motional emf of a straight conductor: ε = Bℓv
- **EI12 Motional emf of a straight conductor ε = Bℓv (components)** x2 (level 1-3, real E/M/H 4/3/0, n=8, 2019-26: 7, last 2026, imp 3.896, picture no 0%)
  idea: ε = B⊥ ℓ v with B, v, and the rod mutually perpendicular; use the correct field component (vertical or horizontal) with dip, and the right projection | trap: Using the total earth's field instead of the component perpendicular to the plane swept, or giving an emf to a rod moving along its own length
  variants: direct Bℓv with right-angle motion; earth's field with angle of dip: pick the vertical or horizontal component; horizontal wire falling from rest: v = √(2gh) after height h; rod moving at an angle to the field: use the perpendicular component; which end is at higher potential (v x B)
  anchor: jee-hostserver001-jaoe38c1lsfmego3 (easy, 2024)
- **EI13 Effective length of a bent or growing conductor** (level 2-3, real E/M/H 0/3/0, n=3, 2019-26: 3, last 2025, imp 2.328, picture yes 100%: the bent conductor, rails or ring entering the field)
  idea: The emf depends on the effective length perpendicular to v: the straight chord joining the ends of the conductor, or the length cut by the field edge | trap: Using the full wire length or arc length instead of the chord
  variants: bar moving on diverging rails from a vertex (length grows as t, exponent of t); bent wire ABCDE: chord AE; circular ring entering a field: chord at that instant
  anchor: jee2025-jee_main_2025_2801_s2_q48 (medium, 2025, picture)

### Loop entering or leaving a magnetic field region
- **EI14 Loop entering or leaving a field region: emf only while an edge cuts the boundary** (level 1-3, real E/M/H 2/1/0, n=3, 2019-26: 3, last 2025, imp 1.968, picture yes 100%: loop crossing the field region, or the plot)
  idea: Emf = Bℓv only while one edge is inside the field and the other outside; it is zero once the loop is fully inside or fully outside, and the flux, emf and power graphs against position or time follow from this | trap: Giving a nonzero emf when the loop is fully inside the field
  variants: emf at a given time for a loop crossing a strip of field; emf-time graph for a loop leaving a field; match graphs of flux, emf and power against distance for an arm moving out and back
  anchor: pyq-jm-2025-01-22-s2-phy-20 (easy, 2025, picture)

### Sliding rod with several resistors or a circuit network
- **EI15 Sliding rod or moving loop as a source in a resistor network** (level 3-4, real E/M/H 0/1/1, n=3, 2019-26: 2, last 2021, imp 0.566, picture yes 100%: the circuit or network shown)
  idea: Replace the moving edge by a battery of emf Bℓv with its own resistance and solve the resistor network | trap: Forgetting the internal resistance of the rod or loop, or wrong series-parallel grouping
  variants: sliding rod with two parallel branches: find the branch currents; square loop with a network, steady current gives the speed; loop with a resistor network, partly in the field (hard)
  anchor: pyq-jm-2021-09-01-s2-q04 (medium, 2021, picture)

### Motion of a sliding rod under force, gravity or a capacitor
- **EI16 Sliding rod with magnetic drag: terminal speed, speed decay, damped oscillation** (level 2-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2019, imp 0.21, picture yes 100%: rod on rails (vertical, inclined or with a spring) in the field)
  idea: The induced current gives a drag force B²ℓ²v/R proportional to speed, so write m dv/dt = F − B²ℓ²v/R: terminal speed where drag balances the applied force or mg sinθ, exponential fall of speed when no force acts, damping constant for a spring-held rod | trap: Ignoring the drag force, or treating it as constant instead of proportional to speed
  variants: rod falling on vertical rails or sliding down an incline: terminal speed mgR sinθ/B²ℓ²; rod given a push: v = v0 e^(−t/τ) with τ = mR/B²ℓ², total distance m v0 R/B²ℓ²; rod held by a spring: oscillations before the amplitude falls by 1/e (hard)
  anchor: jee-hostserver001-seqhEB9BDu57xBsDYsWqi (hard, 2019, picture)

### Moving rod or loop in a non-uniform field near a long wire
- **EI17 Moving rod or loop in a non-uniform field: B where each moving edge is** (level 3-4, real E/M/H 0/1/2, n=3, 2019-26: 3, last 2024, imp 1.23, picture yes 67%: the long wire, loop or field axes)
  idea: Use the field at each moving edge: a rod parallel to a long wire has emf μ0 I ℓ v/2πr at its distance r, and a loop's emf is the difference of the emfs of its two opposite edges (plus A dB/dt if the field also changes with time) | trap: Using one value of B for the whole loop
  variants: sliding rod parallel to a long straight wire: current as a function of separation; square loop moving in B proportional to x: difference of edge emfs (hard); loop moving in a field with a space gradient that also decreases with time (hard)
  anchor: jee-hostserver001-x9a3dtv5JzPJz409Y3jgy2xukfos38cw (medium, 2020, picture)

### Rotating or swinging rod, disc and loop in a magnetic field
- **EI18 Rod or disc rotating about one end: ε = ½ B ω l²** x2 (level 1-4, real E/M/H 2/2/1, n=6, 2019-26: 5, last 2026, imp 3.819, picture no 0%)
  idea: Average speed of a rod rotating about one end gives ε = ½Bωl², with the right B component (vertical or axial); disc or blades in parallel give the same emf | trap: Using Blv with the end speed or the full earth's field; multiplying emf by the number of blades
  variants: rod rotating in a vertical plane with earth's horizontal field; disc or rod with axial field (centre to rim); ceiling fan with dip angle: vertical component, blades are in parallel; pendulum wire swinging in a field: ω at the lowest point from energy conservation, then ½Bωl² (hard)
  anchor: pyq-jm-2024-01-30-s1-phy-30 (medium, 2024)
- **EI19 Rod rotating about its centre: net potential difference zero** (level 2, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2024, imp 0.64, picture no 0%)
  idea: Two halves develop equal emf with the centre at the same potential for each half, so the ends are at the same potential: potential difference between the two ends is zero | trap: Applying ½Bωl² to the whole length
  variants: rod about its perpendicular bisector: potential difference between ends
  anchor: jee-hostserver001-lv2erkz0 (medium, 2024)
- **EI39 Motional emf by integration: field or speed varies along the rod** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2026, imp 1.25, picture no 0%)
  idea: When B or the speed changes along the rod, add dε = B(r) v(r) dr over its length: a rotating rod in B(r) gives ∫B(r) ω r dr; a rod perpendicular to a long wire moving parallel to it gives (μ0 I v/2π) ln((a+ℓ)/a) | trap: Using ½Bωl², or the field at one end or the middle, for the whole rod
  variants: rod rotating about one end in a radially varying field B(r) (hard); rod perpendicular to a long current-carrying wire moving parallel to it: log formula
  anchor: pyq-jm-2026-04-05-s2-q36 (hard, 2026)

## Induced electric field and eddy currents

### Eddy currents: cause, effects and uses
- **EI20 Eddy currents and electromagnetic damping** (level 1, real E/M/H 2/0/0, n=3, 2019-26: 2, last 2023, imp 1.068, picture no 0%)
  idea: Changing flux in a conductor drives eddy currents that oppose the motion (Lenz), giving damping; used in galvanometers, braking and magnet falling through a tube | trap: Choosing air currents or shielding or thinking a nonmagnetic bar is also slowed
  variants: aluminium plate damping an oscillating coil; magnet dropped in a metal pipe (assertion and reason); metal core in a galvanometer; laminated transformer core to reduce eddy loss
  anchor: jee-hostserver001-1lgswnzlv (easy, 2023)

## Self-inductance and energy

### Self-inductance and self-induced emf: Φ = LI and ε = −L dI/dt
- **EI21 Self-inductance: Φ = LI and ε = -L dI/dt** x2 (level 1-2, real E/M/H 5/0/0, n=6, 2019-26: 5, last 2024, imp 2.47, picture depends 20%: battery, coil and switch)
  idea: ε = L ΔI/Δt with ΔI the actual change (including sign reversal); get the initial current from V/R if a battery drives it | trap: Taking ΔI as 2 A instead of 4 A when current reverses; not finding the steady current
  variants: current reverses direction in a given time; switch opened: average emf from steady current V/R; L from a given current function and emf
  anchor: jee-hostserver001-lv9s25n4 (easy, 2024)

### Self-inductance of a solenoid, toroid and other coils
- **EI22 Self-inductance of a solenoid L = μ0 n² A ℓ, and what L depends on** (level 1-2, real E/M/H 2/1/0, n=3, 2019-26: 3, last 2026, imp 2.46, picture no 0%)
  idea: L depends only on turns, geometry and medium (μ0 N²A/ℓ for a solenoid), never on the current; compute L from the coil data, then ε = L dI/dt | trap: Thinking L depends on current, not converting turns per cm, or missing that fixed N means L ∝ 1/ℓ
  variants: L proportional to what when the length varies with N and A fixed; true/false statements about self-inductance; L from solenoid data, then the emf for a current change; toroid: L = μ0 N² A / 2πr
  anchor: jee-hostserver001-m6srn3xq (easy, 2025)

### Inductors in series and parallel
- **EI23 Inductors in series and parallel (with mutual coupling)** (level 1-2, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2022, imp 0.41, picture yes 100%: two coils in series)
  idea: Series combination gives L1 + L2 ± 2M: plus when the fluxes aid, minus when they oppose | trap: Adding resistors-style reciprocals or dropping the 2M
  variants: equivalent inductance of two coupled coils in series: L1 + L2 ± 2M; uncoupled inductors in parallel: 1/L = 1/L1 + 1/L2
  anchor: pyq-jm-2022-06-26-s2-phy-13 (easy, 2022, picture)

### Energy stored in an inductor and magnetic energy density
- **EI24 Energy stored in an inductor U = ½LI²** (level 2-3, real E/M/H 1/2/0, n=3, 2019-26: 3, last 2022, imp 0.947, picture no 0%)
  idea: U = ½LI² depends only on the initial and final currents; get the current from ε = L dI/dt or by integrating V/L when the source varies with time | trap: Using ½ ε I or time dependence of I(t) in place of end values
  variants: ΔU from a given self-emf and current change; energy after 4 s when V = 3t is applied (integrate V/L); energy spent while the current goes from 0 to 2 A
  anchor: jee-hostserver001-1l5algfye (easy, 2022)
- **EI40 Magnetic energy density u = B²/2μ0** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2026, imp 1.25, picture no 0%)
  idea: Energy sits in the field at u = B²/2μ0 per unit volume: find B at the place (loop centre μ0I/2R, solenoid μ0nI) and multiply by the small volume | trap: Using ½LI² of the whole circuit, or putting μ0 in the numerator
  variants: energy in a small cube at the centre of a current loop; energy density inside a solenoid; ratio of electric and magnetic energy densities
  anchor: pyq-jm-2026-04-06-s1-q42 (medium, 2026)

## Mutual inductance

### Mutual inductance and induced emf in the neighbouring coil
- **EI25 Mutual inductance: definition, dependence and emf in the neighbour coil** (level 1-2, real E/M/H 3/0/0, n=4, 2019-26: 3, last 2025, imp 1.856, picture no 0%)
  idea: M = Φ2/I1 depends only on geometry, relative position and the medium; the emf in a coil is -L dI/dt - M dI2/dt; peak value for I = I0 sin ωt is M I0 ω | trap: Making M depend on current or its rate of change
  variants: which factors M depends on; M from flux and current; peak mutual emf for a sinusoidal current: M I0 ω; emf in coil 1 with both currents changing; coupling coefficient M = k√(L1 L2)
  anchor: pyq-jm-2025-01-29-s1-phy-18 (easy, 2025)

### Mutual inductance of coaxial solenoids, loops and coil pairs
- **EI26 Mutual inductance of coaxial solenoids** (level 2-3, real E/M/H 0/1/0, n=2, 2019-26: 1, last 2019, imp 0.228, picture no 0%)
  idea: M = μ0 N1 N2 A/ℓ for two coaxial solenoids; ratio M/L of the inner coil follows from n and radius | trap: Using the outer coil's area instead of the shared area
  variants: M from turns and area; ratio of M to the inner solenoid's self-inductance
  anchor: jee-hostserver001-cBSvlyrMPPjhU4YyaaDFY (medium, 2019)
- **EI27 Mutual inductance: small loop inside or on the axis of a large loop** x2 (level 2-4, real E/M/H 1/0/4, n=6, 2019-26: 5, last 2026, imp 3.254, picture depends 20%)
  idea: The large loop's field is uniform over the small loop, so M = B(at the small loop) x small area / I (circle centre μ0/2b, square centre 2√2μ0/πb, axial field at distance x) | trap: Using the wrong small-loop area or field at the centre of a square loop
  variants: two concentric circular loops: M; square inside square, or circle inside square: field at the centre of a square (hard); emf in the small loop for a varying outer current; small loop on the axis of a large loop at distance x
  anchor: pyq-jm-2026-04-02-s2-q43 (hard, 2026)
- **EI42 Flux and mutual inductance of a long straight wire and a rectangular loop** (level 2-3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture depends 0%: long wire and coplanar rectangular loop with distances)
  idea: The wire's field μ0I/2πr changes across the loop, so integrate strips: Φ = (μ0 I a/2π) ln((c+b)/c), giving M and the emf when the wire's current changes | trap: Using the field at the loop's centre times its area
  variants: mutual inductance of a long wire and a coplanar loop; emf or current in the loop when the wire's current changes at a given rate

## LR circuits

### Growth of current in an LR circuit
- **EI28 LR growth: current, time and fraction** (level 2-3, real E/M/H 0/2/0, n=3, 2019-26: 2, last 2021, imp 0.665, picture no 50%)
  idea: I = I0(1 - e^(-t/τ)) with τ = L/R; the energy fraction goes as I² (25% energy means I at 50%) | trap: Using the energy fraction as the current fraction or the wrong ln value
  variants: time to reach a fraction of the steady current; time for the magnetic energy to reach 25% (current at 50%); time constant from stored energy and power loss; time when the rate of energy storage is maximum
  anchor: jee-hostserver001-1ktabt77x (medium, 2021, picture)
- **EI29 LR growth: charge through the battery in one time constant** (level 3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2020, imp 0.262, picture yes 100%: L, R in series with battery)
  idea: Charge = ∫ I dt with I = (ε/R)(1 - e^(-t/τ)) integrated from 0 to τ | trap: Taking q = I x τ with the steady current
  variants: charge flowing in the first time constant (integration)
  anchor: jee-hostserver001-qdJckTjSX35vhgIGYf7k9k2k5hh31x9 (medium, 2020, picture)
- **EI30 Kirchhoff loop with an inductor at an instant: ε = IR + L dI/dt** (level 2-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2025, imp 1.0, picture yes 100%: circuit or branch with the inductor, resistor and cell)
  idea: At any instant the inductor's voltage is L dI/dt (sign by whether the current rises or falls), so write the loop or path equation with the given current and rate and solve for the unknown | trap: Using the steady-state V/R, or the wrong sign of L dI/dt when the current is falling
  variants: sliding contact changes R while the current changes at a given rate: current at that instant (hard); potential difference across a branch with R, L and a cell for a given I and dI/dt
  anchor: jee2025-jee_main_2025_2301_s1_q49 (hard, 2025, picture)

### Decay of current in an LR circuit
- **EI31 LR decay after a short circuit** (level 2, real E/M/H 1/0/0, n=1, 2019-26: 0, last 2006, imp 0.012, picture yes 100%: battery, inductor, resistor and switch)
  idea: After the battery is removed the current is I0 e^(-t/τ) with I0 = E/R, τ = L/R | trap: Using the growth formula
  variants: current some ms after short-circuiting the inductor; heat produced in R during the decay = ½ L I0²
  anchor: jee-hostserver001-ksDZGpPdqa85ZXsA (easy, 2006, picture)

### Inductor at the instant of switching and in steady state
- **EI32 Inductor just after the switch closes (open circuit)** (level 1-3, real E/M/H 1/2/0, n=3, 2019-26: 3, last 2026, imp 1.987, picture yes 100%: network with inductors)
  idea: At t = 0+ the inductor carries no current and acts like a break: find the battery current through the remaining resistors | trap: Treating the inductor as a short
  variants: battery current just after closing in a resistor-inductor network
  anchor: pyq-jm-2026-01-22-s2-q34 (easy, 2026, picture)
- **EI33 Inductor in steady state (acts as a wire)** (level 1-2, real E/M/H 2/0/0, n=2, 2019-26: 2, last 2021, imp 0.537, picture yes 100%: circuit with resistors and inductor)
  idea: After a long time dI/dt = 0, so the inductor has zero resistance: short it out and find the battery current | trap: Treating the inductor as a break
  variants: current through the battery long after closing
  anchor: pyq-jm-2021-09-01-s2-q05 (easy, 2021, picture)

## Generators, motors and transformers

### AC generator: emf of a rotating coil
- **EI34 AC generator: peak and instantaneous emf of a rotating coil** x2 (level 1-3, real E/M/H 4/1/0, n=7, 2019-26: 5, last 2026, imp 3.225, picture no 0%)
  idea: Emf = NBAω sin ωt, so the peak is NBAω with ω = 2πf (or from the time per half-turn) and the emf at an angle θ from the zero-emf position is ε0 sin θ; the field may come from another coil | trap: Using revolutions per second as ω or mixing the units of area
  variants: peak emf from N, B, A and rpm; half rotation in a given time gives ω; emf when the coil has turned a given angle from the start; small coil rotating at the centre of a big coil's field
  anchor: jee-hostserver001-lsank91r (easy, 2024)
- **EI35 Rotating coil: phase of flux and emf** (level 1, real E/M/H 2/0/0, n=2, 2019-26: 2, last 2025, imp 1.262, picture no 0%)
  idea: Flux and emf are 90° out of phase: when the plane is perpendicular to B flux is maximum and emf zero; parallel to B flux zero and emf maximum | trap: Taking both maximum together
  variants: emf maximum and minimum from the starting position; flux and emf when B is parallel to the plane
  anchor: jee-hostserver001-m6qkgtpo (easy, 2025)
- **EI36 Mean power in a rotating loop of odd shape** (level 3, real E/M/H 0/1/0, n=2, 2019-26: 1, last 2020, imp 0.27, picture yes 100%: loop shape and the axis shown)
  idea: Take only the projected area into flux, emf = BAω sin ωt, mean power = ε0²/2R (semicircle: half circle area; ellipse: πab) | trap: Using the full circle area or peak instead of mean power
  variants: semicircle wire rotating about its diameter; elliptical loop rotating about an axis
  anchor: jee-hostserver001-SdtVDvgJi6waffHOI8jgy2xukf22whdt (medium, 2020, picture)

### Transformer: turns ratio, voltage, current and losses
- **EI37 Transformer: turns ratio, voltage, current and efficiency** (level 1-2, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2024, imp 0.64, picture no 0%)
  idea: Efficiency = output power/input power, current in secondary = P_out / V_s | trap: Using the primary current formula without efficiency
  variants: secondary current for a given efficiency; turns ratio from voltages (step-up or step-down); why power is sent at high voltage (line loss I²R)
  anchor: jee-hostserver001-lsan61ku (easy, 2024)

## Motional emf

### Rod sliding on rails: current, force and power
- **EI38 Force and power to keep a conductor moving at constant speed: F = B²ℓ²v/R** (level 2-3, real E/M/H 0/2/0, n=2, 2019-26: 2, last 2026, imp 1.762, picture depends 50%: rod on rails closing a circuit in the field)
  idea: The induced current I = Bℓv/R feels a force BIℓ against the motion, so the pulling force is B²ℓ²v/R and the mechanical power Fv equals the heat ε²/R; work to pull a loop out = heat produced | trap: Stopping at the emf (missing the extra factor Bℓ/R), or forgetting that work done equals heat ε²t/R
  variants: force needed to move a rod on rails at constant speed; power supplied or heat per second; work done in pulling a loop slowly out of a field in time t
  anchor: pyq-jm-2026-01-21-s1-q42 (medium, 2026, picture)

## Induced electric field and eddy currents

### Induced electric field
- **EI41 Induced electric field of a changing field confined to a cylinder** (level 2-3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture depends 0%: circular field region with the point marked)
  idea: A changing B makes a circulating electric field with ∮E·dl = −dΦ/dt: inside the region E = (r/2) dB/dt, outside E = (R²/2r) dB/dt, so E rises with r then falls as 1/r | trap: Taking E = 0 outside the field region, or using the area of the circle through the point instead of the field's area
  variants: E at a point inside or outside the region; graph of E against r; force on a charge or electron placed in the region

## Ranked by importance

1. EI04 Fixed loop in a changing field: ε = N A (dB/dt) cosθ (6.804)
2. EI12 Motional emf of a straight conductor ε = Bℓv (components) (3.896)
3. EI18 Rod or disc rotating about one end: ε = ½ B ω l² (3.819)
4. EI27 Mutual inductance: small loop inside or on the axis of a large loop (3.254)
5. EI34 AC generator: peak and instantaneous emf of a rotating coil (3.225)
6. EI21 Self-inductance: Φ = LI and ε = -L dI/dt (2.47)
7. EI22 Self-inductance of a solenoid L = μ0 n² A ℓ, and what L depends on (2.46)
8. EI13 Effective length of a bent or growing conductor (2.328)
9. EI07 Emf from changing area or radius of a loop (2.274)
10. EI03 Induced emf/current from flux given as Φ(t) (2.208)
11. EI05 Loop inside or around a solenoid: only the area where the field exists counts (2.024)
12. EI32 Inductor just after the switch closes (open circuit) (1.987)
13. EI14 Loop entering or leaving a field region: emf only while an edge cuts the boundary (1.968)
14. EI25 Mutual inductance: definition, dependence and emf in the neighbour coil (1.856)
15. EI38 Force and power to keep a conductor moving at constant speed: F = B²ℓ²v/R (1.762)
16. EI06 Power dissipated vs turns, coil area and wire radius (P = ε²/R scaling) (1.66)
17. EI10 Lenz's law: direction of induced current in coupled loops and circuits (1.578)
18. EI09 Induced charge and average emf: q = ΔΦ/R (1.369)
19. EI35 Rotating coil: phase of flux and emf (1.262)
20. EI39 Motional emf by integration: field or speed varies along the rod (1.25)
21. EI40 Magnetic energy density u = B²/2μ0 (1.25)
22. EI17 Moving rod or loop in a non-uniform field: B where each moving edge is (1.23)
23. EI20 Eddy currents and electromagnetic damping (1.068)
24. EI30 Kirchhoff loop with an inductor at an instant: ε = IR + L dI/dt (1.0)
25. EI24 Energy stored in an inductor U = ½LI² (0.947)
26. EI08 Conceptual: what must change to induce an emf (0.84)
27. EI28 LR growth: current, time and fraction (0.665)
28. EI19 Rod rotating about its centre: net potential difference zero (0.64)
29. EI37 Transformer: turns ratio, voltage, current and efficiency (0.64)
30. EI15 Sliding rod or moving loop as a source in a resistor network (0.566)
31. EI33 Inductor in steady state (acts as a wire) (0.537)
32. EI23 Inductors in series and parallel (with mutual coupling) (0.41)
33. EI36 Mean power in a rotating loop of odd shape (0.27)
34. EI01 Magnetic flux as a dot product Φ = B·A (tilted or bent loop, field with components) (0.262)
35. EI02 Flux of a dipole field: inside vs outside the loop plane (0.262)
36. EI11 Lenz's law with a moving magnet: opposition to approach and recession (0.262)
37. EI29 LR growth: charge through the battery in one time constant (0.262)
38. EI26 Mutual inductance of coaxial solenoids (0.228)
39. EI16 Sliding rod with magnetic drag: terminal speed, speed decay, damped oscillation (0.21)
40. EI31 LR decay after a short circuit (0.012)
41. EI41 Induced electric field of a changing field confined to a cylinder (0)
42. EI42 Flux and mutual inductance of a long straight wire and a rectangular loop (0)
