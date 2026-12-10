# Waves (Physics): type map, 29 types

Real JEE Main 2019-26: 100 questions, easy/medium/hard 44/44/12 %, pictures 2%. Anchors (25 types): 44/44/12 %. In scope 26 types, 11 asked twice -> 37 questions if every type is asked; pictures: yes 1 types, depends 1.

Reviewer verdict: major fixes. Doppler (W23-W25) moved out of scope: dropped from the NTA syllabus, none asked 2024-26. Combos folded in as hard variants: W07 (elasticity) into W06, W19 (different gases) into W18. Splits: W03 into recognise-a-travelling-wave (W03) and write-the-equation-with-phase (W27, also takes Q050, Q027); W12 into read-standing-wave (W12) and reflection at rigid/free end (W28). Q102 moved to W02. Added W29 intensity inverse square (Q114), W30 two-speaker interference (Q110), W31 joined strings with node at joint (2019, from memory). Unsure: W26 decibels (not in NCERT, last asked 2019) kept in scope; resonance tube (W20) kept as an experimental-skills item. Teacher check: W31 evidence and the W03/W27 split.

Level = band 1-4 by the level rule; real E/M/H = Bhokal difficulty of the type's real questions (easy 1-2, medium 3, hard 4-5). Picture: yes = draw it; depends = only when the set-up must be seen; no = words. x2 = ask twice in a chapter test.

## Wave motion and the travelling wave

### Wave parameters: v = fλ, k = 2π/λ and ω = 2πf
- **W01 Nature of mechanical waves: transverse vs longitudinal, what stays fixed in a new medium** (level 1, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2022, imp 0.41, picture no 0%)
  idea: Transverse waves need rigidity (solid, taut string, liquid surface) while longitudinal waves (sound) travel in solids, liquids and gases but not in vacuum; on entering a new medium the frequency, set by the source, stays fixed and v and λ change in proportion. | trap: Thinking the frequency changes on refraction, or that transverse waves travel through gases
  variants: refraction into a denser medium: which of f, v, λ change (2022); statement MCQ: which media carry transverse or longitudinal waves; sound in vacuum
  anchor: jee-hostserver001-1l56vbh22 (easy, 2022)

### Reading the travelling wave equation y = A sin(kx ± ωt + φ)
- **W02 Read speed, frequency, wavelength and direction from a sinusoidal wave equation** x2 (level 1-2, real E/M/H 8/1/0, n=12, 2019-26: 9, last 2026, imp 6.815, picture no 0%)
  idea: Match the equation to y = A sin(kx ± ωt + φ): v = ω/k, f = ω/2π, λ = 2π/k, and the wave moves towards -x when kx and ωt carry the same sign. | trap: Dropping the 2π or π that multiplies the bracket, or forgetting that x is in cm or mm when the answer is wanted in m/s
  variants: speed from ω/k with x in cm or mm (unit conversion); frequency or speed from the 2π(ft - x/λ) or π(200t - x/150) form; least distance between successive crests = λ = 2π/k (2026); statement MCQ on direction, speed and amplitude; λ from a displacement equation x(t) when v is given (2025)
  anchor: jee2025-jee_main_2025_2301_s2_q43 (medium, 2025)
- **W27 Write the wave equation from given data, with the right initial phase** x2 (level 1-3, real E/M/H 2/2/0, n=4, 2019-26: 4, last 2025, imp 1.947, picture depends 25%: a y-x snapshot of the wave at t = 0, only in the read-the-phase form)
  idea: Build y = A sin(kx - ωt + φ): A is half the to-and-fro distance, k = 2π/λ, ω = 2πf = kv, the sign from the direction, φ from where the crest or zero sits at t = 0. | trap: Taking the to-and-fro distance as A instead of 2A; using sin when a crest is at x = 0 at t = 0 (needs cos)
  variants: pick the expression from f, v and total to-and-fro distance (2021); λ, distance travelled in a time, crest at x = 0 at t = 0 -> cos form (2025); λ, ν and +x direction -> choose the equation (2022); phase φ read from a snapshot graph at t = 0 (2019, figure)
  anchor: pyq-jm-2025-04-02-s2-phy-09 (medium, 2025)

### Wave pulses y = f(x ± vt) and superposition of pulses
- **W03 Is it a travelling wave? Functions of x ± vt and pulses** (level 1-3, real E/M/H 1/0/0, n=2, 2019-26: 1, last 2021, imp 0.363, picture no 0%)
  idea: A travelling wave depends on x and t only through one combination x ± vt (it satisfies ∂²y/∂t² = v²∂²y/∂x²); speed = ratio of the t and x coefficients, direction opposite to the sign. | trap: Accepting product forms like sin x·cos t or x² - t² as travelling; missing that ax² + bt² + 2√(ab)xt is a perfect square
  variants: which given function is a travelling wave; hard: pulse e^-(ax²+bt²+2√(ab)xt): complete the square for speed and direction; pulse shape at t = 0 and at a later t -> speed; wave differential equation -> speed
  anchor: pyq-jm-2021-02-24-s2-q09 (easy, 2021)

### Particle velocity, acceleration and graphs of a wave
- **W04 Particle velocity vs wave velocity** (level 1-2, real E/M/H 1/1/0, n=2, 2019-26: 2, last 2022, imp 0.819, picture no 0%)
  idea: Particle velocity is ∂y/∂t with maximum Aω, while wave speed is ω/k; setting Aω = n·(ω/k) gives λ = 2πA/n. | trap: Treating the particle speed and the wave speed as the same quantity; using the longitudinal displacement amplitude as λ
  variants: λ for which the maximum particle speed equals (or is n times) the wave speed; particle velocity or acceleration at a given x and t; slope relation v_particle = -v ∂y/∂x
  anchor: jee-hostserver001-1l547mvg0 (medium, 2022)

### Phase difference, path difference and time difference
- **W05 Phase, path and time difference** (level 1-4, real E/M/H 1/0/1, n=2, 2019-26: 2, last 2023, imp 0.774, picture no 0%)
  idea: Δφ = 2πΔx/λ = 2πΔt/T; two crests are a whole number of wavelengths apart, a crest and a trough an odd number of half-wavelengths apart. | trap: Treating the crest-to-crest and crest-to-trough distances as exactly λ and λ/2 (they can be nλ and (n+1/2)λ)
  variants: distance between points with a given phase difference -> speed; hard: crest-crest and crest-trough distances -> all possible wavelengths (2020)
  anchor: jee-hostserver001-1ldujmgbz (easy, 2023)

## Speed of waves

### Speed of a transverse wave on a string
- **W06 Speed on a stretched string v = √(T/μ), tension given or from stretching** x2 (level 1-4, real E/M/H 5/2/2, n=10, 2019-26: 9, last 2026, imp 4.442, picture no 0%)
  idea: v = √(T/μ) with μ = ρ·A; when the tension comes from stretching, T = Y·A·strain so v = √(Y·strain/ρ). | trap: Using T instead of √T; not converting μ from g/cm; forgetting the tension comes from the wire's stretch
  variants: tension from a wave equation and μ; percent change in v for a small change in T; two wires of same material and tension, different radii: v ∝ 1/r; two strings joined end to end, pulses from both ends: travel time or meeting point (2026); hard: speed -> tension -> extension via Young's modulus, or strain and density -> speed or lowest frequency (2020)
  anchor: pyq-jm-2026-01-21-s1-q40 (medium, 2026)
- **W08 Speed when tension varies: heavy rope, accelerating support** (level 3-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2020, imp 0.472, picture no 0%)
  idea: Find the tension from mechanics first: in a heavy hanging rope it is the weight below the point, in an accelerating car it is M·√(g²+a²); then v = √(T/μ) and, at fixed frequency, λ ∝ v. | trap: Using one constant tension along a heavy rope, or Mg instead of M·g_eff
  variants: rope with a block at its end: λ at the top vs at the bottom (2020); ball on a string in an accelerating car: v ∝ (g²+a²)^(1/4) (2019); time for a pulse to climb a hanging rope t = 2√(L/g)
  anchor: jee-hostserver001-UVhA9cbd0cmeABRTkWjgy2xukf237ezt (hard, 2020)

### Speed of sound in gases, liquids and solids
- **W09 Speed of sound: v = √(E/ρ) in gases, liquids and solids; effect of temperature** x2 (level 1-3, real E/M/H 4/2/0, n=6, 2019-26: 6, last 2026, imp 4.862, picture no 0%)
  idea: v = √(B/ρ) (gas: √(γRT/M), solid rod: √(Y/ρ)); in a gas v ∝ √T in kelvin and ∝ 1/√M, and does not depend on pressure at fixed temperature. | trap: Using temperature in °C (doubling v needs 4 times the kelvin temperature); thinking pressure changes v; thinking gases have the larger bulk modulus
  variants: ratio of speeds in two gases (√M ratio); speed in O2 at STP from γ, R, M; temperature at which speed doubles (2026); speed at T from a pressure-wave equation measured at 0 °C; rod: small % changes in Y and ρ -> new speed (2026); assertion-reason: solids vs gases; v_sound / v_rms = √(γ/3); Newton (isothermal) vs Laplace (adiabatic)
  anchor: pyq-jm-2026-01-28-s2-q31 (medium, 2026)

### Sound as a pressure wave: displacement and pressure amplitude
- **W10 Pressure amplitude of a sound wave** (level 2-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2020, imp 0.262, picture no 0%)
  idea: A sound wave is also a pressure wave, π/2 out of phase with displacement, with pressure amplitude Δp0 = B·k·s0 = ρ·v·ω·s0. | trap: Placing pressure maxima at displacement maxima (a pressure node sits at a displacement antinode)
  variants: Δp0 from s0 (or s0 from Δp0) using B and k or ρ, v, ω; hard: get s ∝ Δp/(ρ v f) by dimensions and estimate its size (2020); pressure node and antinode positions vs displacement in a pipe
  anchor: jee-hostserver001-K67KN8aXxmZ0aVS0LNjgy2xukff4m7wg (hard, 2020)

## Superposition and interference

### Superposition of two waves of the same frequency
- **W11 Resultant amplitude and phase of two or more same-frequency waves** x2 (level 1-3, real E/M/H 2/6/0, n=8, 2019-26: 8, last 2025, imp 4.535, picture no 0%)
  idea: Add as phasors: A² = A1² + A2² + 2A1A2 cosΔφ, tan δ = A2 sinΔφ/(A1 + A2 cosΔφ); get Δφ from a path or x-shift as kΔx. | trap: Adding amplitudes (or intensities) directly; dropping the 2π in Δφ = kΔx; not rewriting a sin + b cos as one sine first
  variants: two amplitudes with a phase or path difference; sin ωt + cos ωt or 5(sin ωt + √3 cos ωt) rewritten first; equal amplitudes giving the same resultant -> Δφ = 2π/3; amplitude and phase of the resultant (2025); three equal-intensity waves with phases 0, ±π/4; Imax/Imin = ((A1+A2)/(A1-A2))²
  anchor: jee-hostserver001-1ldspztjv (easy, 2023)

## Standing waves and resonance

### Formation of a standing wave: nodes and antinodes
- **W12 Read a standing-wave equation: nodes, antinodes, amplitude at a point** (level 1-2, real E/M/H 2/0/0, n=3, 2019-26: 2, last 2022, imp 0.871, picture no 0%)
  idea: y = 2A sin(kx) cos(ωt) (or cos kx): amplitude 2A sin kx varies with x, nodes are λ/2 apart and λ/4 from antinodes; the component waves have speed ω/k and amplitude A. | trap: Taking node spacing as λ; with a cos kx form the first node is at λ/4, not at x = 0
  variants: node closest to the origin for a cos kx form; amplitude of the particle at a given x; speed of the component travelling waves; particles between adjacent nodes move in phase, across a node in opposite phase
  anchor: jee-hostserver001-1l5bchhvr (easy, 2022)
- **W28 Reflection at a rigid or free end: the reflected wave** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 0, last 2002, imp 0.005, picture no 0%)
  idea: At a rigid end (or denser medium) the reflected wave gains a π phase change and the end is a node; at a free end (or rarer medium) there is no phase change and the end is an antinode; the reflected wave runs the opposite way. | trap: Reversing only the direction and forgetting the π phase change at a rigid end (or adding it at a free end)
  variants: which wave makes a node at x = 0 with y = a sin(ωt - kx); write the reflected wave from a rigid wall or a free end; pulse reflected from a heavier or lighter joined string: inverted or upright
  anchor: jee-hostserver001-9Ich0KInX8771D3Q (medium, 2002)

### Vibrating string fixed at both ends: harmonics
- **W13 String fixed at both ends: harmonics** (level 1-3, real E/M/H 2/1/0, n=4, 2019-26: 3, last 2023, imp 0.937, picture no 0%)
  idea: A string fixed at both ends holds n loops: f_n = n·v/2L, λ_n = 2L/n, all integers n allowed. | trap: Assuming only the fundamental is possible; for a wire carrying AC between a permanent magnet's poles, the string frequency equals the AC frequency
  variants: frequency of the nth harmonic or speed from the mode; length from the equation of the 4th harmonic; string driven by a vibrator in its 3rd harmonic -> speed and fundamental; AC through a wire in a magnetic field: resonance at the fundamental
  anchor: jee-hostserver001-lgnyy5pt (easy, 2023)
- **W31 Two joined strings vibrating together: node at the joint** (level 2-3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: Both parts share the frequency and the tension, and each holds a whole number of loops: p·v1/2L1 = q·v2/2L2 with v ∝ 1/r for one material, giving the loop ratio or the lowest common frequency. | trap: Taking the same wave speed in both parts; forgetting the joint must be a node so each part has an integer number of loops
  variants: same lengths, radii r and 2r: ratio of antinodes p:q (2019); different materials or lengths: lowest frequency with a node at the joint

### Fundamental and mode number from consecutive resonant frequencies
- **W14 Mode number from consecutive resonant frequencies** (level 2-3, real E/M/H 0/3/0, n=4, 2019-26: 3, last 2022, imp 1.011, picture no 0%)
  idea: Consecutive resonances differ by f1; n=f_n/(difference) | trap: Assuming the lower given frequency is the fundamental; consecutive resonances of a string differ by f1, so n = f_n/(difference)
  variants: two consecutive frequencies -> fundamental/length/tension; nth harmonic from given frequencies
  anchor: jee-hostserver001-1l6koful5 (medium, 2022)

### Sonometer and how string frequency changes
- **W15 Sonometer: frequency vs length, tension, mass** x2 (level 1-3, real E/M/H 4/1/0, n=5, 2019-26: 5, last 2024, imp 2.566, picture no 0%)
  idea: f = (1/2L)√(T/μ), so scale by ratios: f ∝ √T, ∝ 1/L, ∝ 1/√μ; a hanging mass m gives T = mg. | trap: Using T instead of √T; forgetting L is in the denominator
  variants: new length for a new frequency; hanging mass changed -> new frequency or mass; ratio of tensions in two identical strings; tension raised, then beats with the same fork (2024)
  anchor: jee-hostserver001-lv9s25iu (easy, 2024)

### Open organ pipe: harmonics and frequencies
- **W16 Open organ pipe harmonics** x2 (level 1-3, real E/M/H 2/2/0, n=5, 2019-26: 4, last 2026, imp 2.832, picture no 0%)
  idea: An open pipe has antinodes at both ends: f_n = n·v/2L with all harmonics, so adjacent harmonics differ by v/2L. | trap: Using the closed-pipe formula; forgetting v ∝ 1/√ρ when the gas is denser
  variants: frequency of the nth harmonic; difference of two harmonics (ν6 - ν3) -> length (2026); fundamental in a denser gas; two open pipes in different harmonics: frequency difference; beats with a tuning fork -> length
  anchor: pyq-jm-2026-01-22-s2-q27 (easy, 2026)

### Closed organ pipe: odd harmonics
- **W17 Closed pipe: odd harmonics, overtones, water filling** x2 (level 1-3, real E/M/H 2/3/0, n=6, 2019-26: 5, last 2025, imp 2.797, picture no 0%)
  idea: f=(2n-1)v/4L; only odd harmonics; adding water reduces effective length; open pipe dipped in water becomes closed with half length | trap: Counting overtones as harmonics; ignoring change of length with water
  variants: shortest pipe for a given fork; ratio 1:3:5 gives fundamental; water poured reduces length; open pipe dipped vertically in water; number of audible overtones
  anchor: jee-hostserver001-m9ghxmmj (easy, 2025)

### Comparing two pipes: length, gas, temperature and end conditions
- **W18 Match harmonics of two pipes (open vs closed, different gases)** x2 (level 1-4, real E/M/H 2/4/2, n=9, 2019-26: 8, last 2026, imp 5.912, picture no 0%)
  idea: Open pipe f = n·v/2L (all n), closed pipe f = (2n-1)·v/4L (odd only); set the two named modes equal, or their difference equal to the beats; if the gases differ, v = √(B/ρ) differs too. | trap: Counting overtones as harmonics (a closed pipe's first overtone is its 3rd harmonic); using one v when the gases differ
  variants: ratio of fundamentals of same-length open and closed pipes; closed fundamental = open first overtone -> length ratio; 5th harmonic of closed in unison with 1st of open (2026); ratio of 7th overtones of same-length pipes; beats between two pipes -> speed of sound; hard: different gases with equal B (or compressibility), e.g. 9th harmonic of closed = 4th of open -> length ratio
  anchor: pyq-jm-2026-01-24-s2-q31 (medium, 2026)

### Resonance tube experiment and end correction
- **W20 Resonance column: speed of sound and end correction** x2 (level 1-4, real E/M/H 1/2/1, n=6, 2019-26: 4, last 2022, imp 1.395, picture no 0%)
  idea: L1 + e = λ/4 and L2 + e = 3λ/4, so λ = 2(L2 - L1) and e = (L2 - 3L1)/2; end correction e ≈ 0.3d (0.6r). | trap: Using the bare column length without e; taking the second length as 3L1
  variants: speed of sound from two resonance lengths; next or third resonance length from the first and e; first resonance length from diameter (e = 0.3d); winter vs summer: v rises, so the resonance length grows; hard: old jagged tube, two forks, unknown end correction (2019)
  anchor: jee-hostserver001-1l54vnq26 (medium, 2022)

## Beats

### Beat frequency of two close frequencies
- **W21 Beat frequency from two close frequencies or wavelengths** (level 2-3, real E/M/H 0/3/0, n=3, 2019-26: 3, last 2025, imp 1.819, picture no 0%)
  idea: f_beat=|f1-f2|; from wavelengths via f=v/λ; from amplitude-modulated product form beat = Δω/2π; series of forks with fixed beat gap | trap: Taking the envelope period 2π/1.5 as the beat period (there are two beats per envelope cycle); using |λ1 - λ2| instead of |v/λ1 - v/λ2|
  variants: two wavelengths and beats in 12 s; 20 forks each 4 beats apart; wave of form a cos(pt)cos(qt): beat period
  anchor: jee-hostserver001-m9e5j7xb (medium, 2025)

### Finding an unknown frequency from beats
- **W22 Unknown frequency: loading, filing, tension change** x2 (level 2-4, real E/M/H 1/1/0, n=5, 2019-26: 2, last 2026, imp 1.761, picture no 0%)
  idea: Loading/lengthening lowers f, filing/tightening raises f; use the direction of beat change to choose f0+b or f0-b | trap: Not using the direction of change to pick the sign
  variants: wax or tape on a fork lowers its frequency (2026); filing a fork raises it; tension raised in a piano string; hard: sonometer at 0.95 m and 1 m gives 5 beats each, one above and one below the fork
  anchor: jee-hostserver001-0zXuZhUDKLmKtGvzuf1klunfw2z (easy, 2021)

## Doppler effect

### Doppler effect: moving source, stationary observer
- **W23 Moving source, stationary observer (or one moving only)** (level 1-4, real E/M/H 1/1/1, n=3, 2019-26: 3, last 2022, imp 1.029, picture no 0%) OUT OF SYLLABUS: Doppler effect in sound is not in the NTA JEE Main syllabus (deleted with the rationalised syllabus); last asked 2022, none 2024-26
  idea: f'=f·v/(v∓vs) for source, f'=f(v±vo)/v for observer; ratio from approach-recede frequencies | trap: Using the same formula for source and observer motion
  variants: observer approaches source at v/5; approach and recede frequencies give source speed (hard); observer moves with source gives rest frequency; observer runs towards a flute second harmonic

### Doppler effect: source and observer both moving, wind
- **W24 Source and observer both moving, with wind** (level 2-3, real E/M/H 1/4/0, n=5, 2019-26: 5, last 2023, imp 2.007, picture no 0%) OUT OF SYLLABUS: Doppler effect in sound is not in the NTA JEE Main syllabus (deleted with the rationalised syllabus); last asked 2023, none 2024-26
  idea: f'=f(v±vo)/(v∓vs) with signs by direction; wind adds to v | trap: Sign conventions for approach vs recede
  variants: two cars approaching; source and detector moving apart; train whistle to a moving observer; wind speed added

### Echo and reflection from a moving surface
- **W25 Echo from a wall: reflector as observer then source** (level 2-4, real E/M/H 0/4/1, n=5, 2019-26: 5, last 2022, imp 1.671, picture no 0%) OUT OF SYLLABUS: Doppler echo from a reflector is part of the deleted Doppler effect; last asked 2022, none 2024-26
  idea: Wall acts first as a moving observer then a moving source: f_echo=f(v+vs... ) chain; use observed frequency before/after to find speed | trap: Using one Doppler step instead of two
  variants: horn frequency changes 420 -> 490 Hz near wall: car speed; echo with moving source and moving observer; observer on bicycle towards hill; hard: given frequencies and speed of sound find speed

## Energy, intensity and loudness

### Sound level in decibels
- **W26 Sound level in decibels and inverse-square** (level 1-3, real E/M/H 0/1/0, n=2, 2019-26: 1, last 2019, imp 0.224, picture no 0%)
  idea: β=10log(I/I0); 20 dB attenuation = factor 100; I=P/4πr² | trap: Reading a 20 dB drop as 20 times less intensity (it is 100 times); forgetting the 10 in 10 log(I/I0)
  variants: dB change gives intensity ratio; power and 120 dB threshold give distance
  anchor: jee-hostserver001-EGhlHU9UoLuqxFE6E63rsa0w2w9jx7i5dk8 (medium, 2019)

### Spherical waves and the inverse square law
- **W29 Intensity of a wave: inverse square and I ∝ A²ω²** (level 1-2, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2026, imp 1.25, picture no 0%)
  idea: A point source spreads its power over 4πr², so I = P/4πr² ∝ 1/r² (amplitude ∝ 1/r); in one medium I ∝ A²ω². | trap: Scaling intensity with volume or with r instead of r² (volume x8 means r x2, so I falls 4 times)
  variants: enclosing sphere's volume or area scaled -> intensity change (2026); distance for a given intensity from the source power; amplitude ratio at two distances; intensity ratio of two waves with different A and f
  anchor: pyq-jm-2026-01-24-s2-q39 (easy, 2026)

## Superposition and interference

### Interference: maxima, minima and intensity ratio
- **W30 Two-source interference of sound: maxima and minima from path difference** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2026, imp 1.25, picture yes 100%: the two speakers, their separation and the detector's path (line AB))
  idea: For two in-phase coherent sources a maximum sits where the path difference is nλ and a minimum where it is (n+1/2)λ; count maxima or minima from the change in path difference along the detector's path. | trap: Counting minima from the distance moved instead of the change in path difference; forgetting out-of-phase sources swap maxima and minima
  variants: hard: detector moved along a line, number of minima -> λ or frequency (2026); minima on the line joining two speakers are λ/2 apart; sources out of phase: maxima and minima swap
  anchor: pyq-jm-2026-01-22-s1-q50 (hard, 2026, picture)

## Ranked by importance

1. W02 Read speed, frequency, wavelength and direction from a sinusoidal wave equation (6.815)
2. W18 Match harmonics of two pipes (open vs closed, different gases) (5.912)
3. W09 Speed of sound: v = √(E/ρ) in gases, liquids and solids; effect of temperature (4.862)
4. W11 Resultant amplitude and phase of two or more same-frequency waves (4.535)
5. W06 Speed on a stretched string v = √(T/μ), tension given or from stretching (4.442)
6. W16 Open organ pipe harmonics (2.832)
7. W17 Closed pipe: odd harmonics, overtones, water filling (2.797)
8. W15 Sonometer: frequency vs length, tension, mass (2.566)
9. W27 Write the wave equation from given data, with the right initial phase (1.947)
10. W21 Beat frequency from two close frequencies or wavelengths (1.819)
11. W22 Unknown frequency: loading, filing, tension change (1.761)
12. W20 Resonance column: speed of sound and end correction (1.395)
13. W29 Intensity of a wave: inverse square and I ∝ A²ω² (1.25)
14. W30 Two-source interference of sound: maxima and minima from path difference (1.25)
15. W14 Mode number from consecutive resonant frequencies (1.011)
16. W13 String fixed at both ends: harmonics (0.937)
17. W12 Read a standing-wave equation: nodes, antinodes, amplitude at a point (0.871)
18. W04 Particle velocity vs wave velocity (0.819)
19. W05 Phase, path and time difference (0.774)
20. W08 Speed when tension varies: heavy rope, accelerating support (0.472)
21. W01 Nature of mechanical waves: transverse vs longitudinal, what stays fixed in a new medium (0.41)
22. W03 Is it a travelling wave? Functions of x ± vt and pulses (0.363)
23. W10 Pressure amplitude of a sound wave (0.262)
24. W26 Sound level in decibels and inverse-square (0.224)
25. W28 Reflection at a rigid or free end: the reflected wave (0.005)
26. W31 Two joined strings vibrating together: node at the joint (0)
