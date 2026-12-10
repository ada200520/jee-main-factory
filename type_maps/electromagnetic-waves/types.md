# Electromagnetic Waves (Physics): type map, 34 types

Real JEE Main 2019-26: 137 questions, easy/medium/hard 53/39/7 %, pictures 1%. Anchors (33 types): 48/39/12 %. In scope 34 types, 10 asked twice -> 44 questions if every type is asked; pictures: yes 1 types, depends 0.

Reviewer verdict: major fixes. Moves: Q079 (amplitude only) to EW10; Q080 (omega/k = 8e7, so E0 = vB0) to EW11; Q019 joins Q016 in EW19 (intensity carried into the medium); Q032 to EW04 (oblique k); Q123/Q131 (oblique field, k on an axis) to EW05; Q057 to EW13; Q132 to EW01; Q111 to EW28. Splits: EW06 (reflected wave EW33), EW12 (v = omega/k from the equation, EW32: 2 new 2026 questions), EW15 (energy oscillates at 2f, EW34). EW20 merged into EW23. Added EW35 (B between capacitor plates; syllabus, no Bhokal question). Pictures: only EW30 yes. Teacher check: EW07 standing wave needs curl E (beyond NCERT, last asked 2019; unsure, kept); Q044 key ignores the pi phase change on reflection.

Level = band 1-4 by the level rule; real E/M/H = Bhokal difficulty of the type's real questions (easy 1-2, medium 3, hard 4-5). Picture: yes = draw it; depends = only when the set-up must be seen; no = words. x2 = ask twice in a chapter test.

## Production and nature of electromagnetic waves

### General properties of electromagnetic waves
- **EW01 Property statements on EM waves (true/false sets)** x2 (level 1-2, real E/M/H 5/1/0, n=7, 2019-26: 6, last 2025, imp 3.488, picture no 0%)
  idea: Judge statements from the core facts: EM waves are transverse (polarisation proves it), uncharged so not deflected by E or B fields, travel at c in vacuum whatever the source motion or direction, carry energy shared equally by E and B and also carry momentum (exert pressure), and an object much smaller than the wavelength scatters rather than diffracts. | trap: A true-sounding false statement: 'carry energy but not momentum', 'speed in a medium is independent of wavelength', 'interference proves transverse nature', 'an object of size lambda/100 diffracts the wave'.
  variants: which phenomenon proves transverse nature (polarisation); two-statement or multi-statement set on speed, deflection, energy sharing, pressure; assertion-reason: EM waves carry momentum (zero photon mass is no reason they lack it); medium: wave meets an edge of size lambda/100 -> scattering, not diffraction
  anchor: jee-hostserver001-1l58c4m2t (medium, 2022)

### Sources of electromagnetic waves and Hertz experiment
- **EW02 Sources of each band and how EM waves are produced** (level 1-2, real E/M/H 3/0/0, n=3, 2019-26: 3, last 2026, imp 2.09, picture no 0%)
  idea: Only accelerated (oscillating) charges radiate, at their oscillation frequency; match each band to its source: radio = accelerated electrons in aerials, microwave = magnetron/klystron, infrared = vibrations of atoms and molecules, light/UV = outer-electron transitions, X-ray = inner-shell transitions or sudden deceleration of electrons, gamma = nuclear decay. | trap: Swapping X-ray (inner-shell electrons) with gamma (nucleus), or saying a charge moving with constant velocity radiates.
  variants: match list: band -> source mechanism; which charge radiates: at rest / uniform velocity / accelerated; history: Hertz first produced and detected EM waves, J.C. Bose mm waves, Marconi long-distance transmission
  anchor: pyq-jm-2026-01-24-s1-q43 (easy, 2026)

### Transverse nature and directions of E, B and propagation
- **EW03 Directions of E, B and propagation (E x B along k)** x2 (level 1-2, real E/M/H 7/1/0, n=10, 2019-26: 8, last 2026, imp 4.855, picture no 0%)
  idea: E, B and k are mutually perpendicular and the wave travels along E x B; given any two directions the cyclic order gives the third (equivalently B = (k x E)/omega; polarisation is the direction of E). | trap: Taking B x E instead of E x B so the answer comes out reversed, or allowing E or B to have a component along k.
  variants: given E and B directions, find the propagation direction; given propagation (or energy flow along -z) and E, find the B direction; which field-component pairs are possible for a wave along y or +x; vector form B = (k x E)/omega; statement set with +x / +y travelling field expressions
  anchor: jee-hostserver001-1ldyelb09 (medium, 2023)
- **EW04 Oblique propagation read from the phase (k.r with two coordinates)** x2 (level 2-4, real E/M/H 0/2/2, n=4, 2019-26: 4, last 2025, imp 1.682, picture no 0%)
  idea: When the phase holds two coordinates (6x+8z, 3x+4y, 6y-8z) the wave travels along the normalised coefficient vector, with the sign set by (omega t - k.r) versus (omega t + k.r); then B is perpendicular to both k and E, with B0 = E0/c along k x E. | trap: Reading k from the coefficients with the wrong sign for an (omega t + k.r) phase, or not normalising (6i+8k)/10, so the direction or amplitude of B is off.
  variants: medium: only the direction of propagation from E0 n sin[omega t + (6y - 8z)]; medium: propagation given as (i+j)/sqrt2 with polarisation along z, pick the B expression; hard: full B vector for E along (4i - 3j) with phase (3x+4y), or E = 10 j cos(6x+8z): normalise k, cross product, amplitude E0/c and the matching phase
  anchor: jee-hostserver001-HyCaeOcNWIDUKna9s97k9k2k5l1tg9x (medium, 2020)
- **EW08 Lorentz force vector on a charge in the wave** (level 3-4, real E/M/H 0/0/3, n=3, 2019-26: 3, last 2021, imp 0.852, picture no 0%)
  idea: F=q(E+v x B) with B=E/c in the right direction at the given point/time; evaluate both terms as vectors | trap: Ignoring the magnetic force or getting its direction wrong
  variants: hard: E along (i+j)/sqrt2 with phase kz + omega t, charge at a given point at t = 0 moving along z: force vector; hard: two waves along x and along y superposed, charge with given velocity: vector sum of both forces; hard: B given as a vector wave, charge velocity given: find E, then F = q(E + v x B) at the given point and time
  anchor: jee-hostserver001-1ktjp2itf (hard, 2021)

### Equation of a plane electromagnetic wave
- **EW05 Write B from E (or E from B) as a full vector equation** x2 (level 1-3, real E/M/H 2/12/0, n=15, 2019-26: 14, last 2026, imp 9.525, picture no 0%)
  idea: Keep the same phase (the sign of kx +/- omega t shows the travel direction), scale the amplitude by c (B0 = E0/c), and point the new field so that E x B lies along the travel direction; for H use H = B/mu0, i.e. E/H = 377 ohm. | trap: For a wave with (kx + omega t), travelling along -x, the direction of the other field flips; also using E0 = c B0 the wrong way round.
  variants: field along an axis, wave along +x or +z; wave along -x or -y (phase kx + omega t or y + ct): direction of the other field flips; field along an oblique direction in the transverse plane, e.g. (x + y) or (sqrt3/2 i + 1/2 j), wave along z; H vector from E with E/H = 377 ohm; numeric equation (E_y = 69 sin(0.6e3 x - 1.8e11 t)): choose the B expression
  anchor: pyq-jm-2026-01-21-s1-q33 (medium, 2026)
- **EW06 Build the field equation from lambda (or nu) and E0** (level 2-3, real E/M/H 0/3/0, n=3, 2019-26: 3, last 2024, imp 1.259, picture no 0%)
  idea: Turn the given wavelength or frequency into k = 2 pi/lambda and omega = 2 pi nu = ck, take B0 = E0/c, and write E and B with the same phase along the stated axes. | trap: Using nu where omega is needed (missing 2 pi), or putting correct numbers on the wrong axes.
  variants: pick the acceptable E expression for nu = 23.9 GHz, E0 = 60 V/m along +z; write E and B equations for lambda = 4 mm or 8 mm along x; read lambda = 2 pi/k and nu = omega/2 pi from a given equation
  anchor: jee-hostserver001-luy9clsu (medium, 2024)
- **EW33 Wave reflected from a perfect reflector** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2021, imp 0.328, picture no 0%)
  idea: On normal reflection the travel direction reverses (the kz and omega t terms get the same sign), while omega, k and the amplitude stay the same and a perfect reflector transmits nothing. | trap: Keeping the incident sign (wave still going +z), offering a transmitted wave, or misreading lambda = 2 pi/k and nu = omega/2 pi from the phase.
  variants: choose the correct statement on lambda, nu, transmitted and reflected wave for E = 3.1 cos(1.8 z - 5.4e6 t) i hitting a wall at z = a
  anchor: jee-hostserver001-1kruly8xw (medium, 2021)
- **EW07 Standing EM wave: B from E = E0 cos kz cos omega t** (level 3-4, real E/M/H 0/0/1, n=2, 2019-26: 1, last 2019, imp 0.344, picture no 0%)
  idea: For E = 2E0 i cos kz cos wt the B field comes from Maxwell curl: B along j with sin kz sin wt (quadrature, not travelling) | trap: Using B = E/c with the same space and time factors (cos kz cos omega t), as if the wave were travelling.
  variants: hard: E = 2E0 i cos kz cos omega t, find B: Faraday's law (dB/dt = -curl E) gives B along j with sin kz sin omega t, a quarter period out of step in both space and time
  anchor: jee-hostserver001-puOt4a2DT6bNbLLn7S18hoxe66ijvznkqu6 (hard, 2019)

## Speed and field relations of electromagnetic waves

### Ratio of electric and magnetic field amplitudes
- **EW09 Maximum magnetic force (and F_E/F_B ratio) on a moving charge** (level 2, real E/M/H 0/3/0, n=3, 2019-26: 3, last 2026, imp 1.84, picture no 0%)
  idea: With B0 = E0/c and v perpendicular to B, the maximum magnetic force is q v B0; the ratio of maximum electric to maximum magnetic force is E0/(v B0) = c/v. | trap: Using qE0 as the magnetic force, or putting the ratio upside down (v/c).
  variants: maximum F_B on an electron moving at 0.1c or 3e7 m/s across the beam; ratio of maximum electric to maximum magnetic force = c/v
  anchor: pyq-jm-2026-04-02-s1-q43 (medium, 2026)
- **EW10 E0 = c B0 in vacuum: convert one field value to the other** x2 (level 1-2, real E/M/H 9/4/0, n=14, 2019-26: 13, last 2026, imp 6.453, picture no 0%)
  idea: In vacuum E and B are in phase with |E| = c|B| at every point; convert a peak, rms or instantaneous value and, when a vector is asked, point it so that E x B is along the travel direction. | trap: Dividing instead of multiplying by c, or giving the B vector along E or along k.
  variants: peak E from peak B (20 nT) or B from E; instantaneous vector at a point: E = 6.3 j for a wave along +x, find the B vector; amplitude read off a field equation in air (E_y = 540 sin pi 1e4 (x - ct))
  anchor: pyq-jm-2026-04-02-s2-q37 (medium, 2026)
- **EW11 E0/B0 = v (not c) for a wave in a medium** (level 2-3, real E/M/H 0/3/0, n=3, 2019-26: 3, last 2022, imp 1.229, picture no 0%)
  idea: Inside a medium the field ratio is E0/B0 = v = c/n = 1/sqrt(mu eps) (E/H = sqrt(mu/eps)); v may be given through mur and er, or read as omega/k from the field equation. | trap: Using c for a wave whose medium or equation gives a smaller speed (e.g. 1000 pi (5x - 4e8 t) means v = 8e7 m/s).
  variants: H given with mur and er: E = v mu H; E0 and B0 given: v = E0/B0, then echo time over a distance; trap: B equation whose omega/k is not c, find the E amplitude = (omega/k) B0
  anchor: jee-hostserver001-1l569d42t (medium, 2022)

### Electromagnetic wave entering a dielectric medium
- **EW12 Entering a medium: frequency fixed, lambda and v shrink by n** (level 1-2, real E/M/H 1/0/0, n=2, 2019-26: 1, last 2021, imp 0.335, picture no 0%)
  idea: Frequency is set by the source and does not change at a boundary; the speed drops to c/sqrt(mur er), so lambda = v/f becomes lambda0/n. | trap: Changing the frequency instead of the wavelength, or doubling lambda when er = 4.
  variants: er = 4: lambda halves, frequency unchanged; lambda in the medium for f = 3 GHz, er = 2.25
  anchor: jee-hostserver001-BUn4ZIxEiwIbjPs3uF1klrord1l (easy, 2021)
- **EW32 Speed, n or er of a medium read from the wave equation (v = omega/k)** (level 1-2, real E/M/H 4/0/0, n=4, 2019-26: 4, last 2026, imp 3.155, picture no 0%)
  idea: The ratio of the time coefficient to the space coefficient in the field equation is the wave speed in that medium (v = omega/k); then n = c/v and er = n^2 for a non-magnetic medium. | trap: Assuming the wave travels at c, taking k/omega, or forgetting to square n for er.
  variants: speed as a fraction of c from E = 50 sin(500x - 1e11 t); dielectric constant of a non-magnetic medium from the equation; refractive index from E = 25 sin(2e15 t - 1e7 x)
  anchor: pyq-jm-2026-01-22-s1-q49 (easy, 2026)
- **EW19 Field amplitudes after entering a medium: I = (1/2) n eps0 c E0^2** (level 3-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2019, imp 0.419, picture no 0%)
  idea: The transmitted intensity (all of it, or what is left after reflection) is carried in the medium as I = (1/2) eps v E0^2 = (1/2) n eps0 c E0^2 (mur = 1), so E0 scales as sqrt(I/n) and B0 = n E0/c scales as sqrt(n I). | trap: Keeping E0 unchanged or using the vacuum formula inside the glass; subtracting amplitudes linearly for 4% reflection.
  variants: hard: ratios of E and of B before and after the wave enters index n without loss; hard: 4% reflected at glass n = 1.5, incident E0 = 30 V/m: amplitude inside the glass
  anchor: jee-hostserver001-B4h15SmLI1oiMVNjgrcgK (hard, 2019)

### Speed of light from permittivity and permeability
- **EW13 Speed in a medium from mur and er (v = c/sqrt(mur er))** x2 (level 1-2, real E/M/H 7/0/0, n=7, 2019-26: 7, last 2026, imp 4.467, picture no 0%)
  idea: v = 1/sqrt(mu eps) = c/sqrt(mur er) and n = sqrt(mur er); given any two of v, n, mur, er find the rest. | trap: Using er alone when mur is not 1, or forgetting the square root.
  variants: v in water with er = 81; er from v and mur; ratio er : n when v = 0.2c; ratio of speeds vacuum : medium for k = 3, mu = 2 mu0; v when mur = er = 2
  anchor: pyq-jm-2026-01-23-s2-q32 (easy, 2026)

## Displacement current and Maxwell's equations

### Maxwell's four equations and their meaning
- **EW14 Maxwell's equations and the need for displacement current** (level 1-2, real E/M/H 4/0/0, n=4, 2019-26: 4, last 2026, imp 2.684, picture no 0%)
  idea: Identify the four equations (Gauss for E, Gauss for B, Faraday, Ampere-Maxwell); the displacement-current term eps0 dPhi_E/dt is what makes Ampere's law hold for time-varying fields and lets changing E and B regenerate each other as a wave. | trap: Picking the plain Ampere law (closed B.dl = mu0 I) as the time-varying one, or accepting v = 1/sqrt(mu0 eps0) inside a material medium.
  variants: match each integral form with its law; which equation holds for static but not time-varying fields (or the reverse); statement: a changing E is a source of B and vice versa, so EM waves exist
  anchor: pyq-jm-2026-01-23-s1-q44 (easy, 2026)

## Energy, intensity and momentum of the wave

### Energy density of an electromagnetic wave
- **EW15 Equal sharing of energy between E and B** (level 1, real E/M/H 4/0/0, n=5, 2019-26: 4, last 2023, imp 1.63, picture no 0%)
  idea: In a plane EM wave the average electric and magnetic energy densities are equal, each half of the total (u_E = u_B = u/2). | trap: Choosing u_E = 2 u_B, or u_E/u = 1.
  variants: u_E vs u_B in free space or a medium; ratio of average electric to total energy density = 1/2
  anchor: jee-hostserver001-1ldnw4zqr (easy, 2023)
- **EW34 Energy in a small volume oscillates at twice the wave frequency** (level 1-2, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2023, imp 0.512, picture no 0%)
  idea: Energy density goes as E^2, i.e. as sin^2(omega t), which repeats at 2 omega, so the stored energy oscillates at double the wave frequency. | trap: Answering 'the frequency of the wave', or 'zero frequency' (thinking of the average).
  variants: frequency at which the energy in a small volume oscillates
  anchor: jee-hostserver001-1lgxwty7j (easy, 2023)
- **EW16 Energy density from the field amplitude** x2 (level 1-2, real E/M/H 2/4/0, n=8, 2019-26: 6, last 2025, imp 3.822, picture no 0%)
  idea: u = eps0 E_rms^2 = (1/2) eps0 E0^2 (=B0^2/2mu0); energy in a volume = u V; the frequency is a distractor | trap: Using E0 in place of E_rms, forgetting the 1/2
  variants: average total energy density from E_rms (sunlight 720 N/C); from E0 with a frequency given as a distractor; B0 from a given energy density; energy in a cylinder of volume V, or ratio for two cylinders of different radius; formula: u = eps0 E^2/2 + B^2/(2 mu0)
  anchor: jee-hostserver001-m6w9nsib (medium, 2025)

### Intensity and power of electromagnetic radiation
- **EW17 Intensity from field amplitude: I = (1/2) eps0 c E0^2** x2 (level 1-2, real E/M/H 2/8/0, n=10, 2019-26: 10, last 2026, imp 6.346, picture no 0%)
  idea: I = u c = (1/2) eps0 c E0^2 = E0^2/(2 x 377 ohm) = c B0^2/(2 mu0); convert between I (or laser power/area) and E0, B0 or E_rms. | trap: Mixing E_rms with E0 (a factor of 2 in I), or dropping c.
  variants: I from E0 of a given equation; B0 or B_rms from sunlight or laser intensity; laser of power P and beam area A: E0; average power per area using sqrt(mu0/eps0) = 377 ohm; unit of sqrt(2I/(eps0 c)) is N/C (it is E0)
  anchor: jee-hostserver001-lvb29elu (easy, 2024)
- **EW18 Point source: power, efficiency and inverse square** x2 (level 2-3, real E/M/H 2/3/0, n=6, 2019-26: 5, last 2023, imp 2.055, picture no 0%)
  idea: I = eta P /(4 pi r^2); then E0 from I; compare fields or intensities at two distances | trap: Forgetting the efficiency or inverse square
  variants: peak E or B at distance r from a bulb of given efficiency; E for a 100 W vs a 60 W bulb at the same distance (E proportional to sqrt P); change in average intensity from 1 m to 5 m
  anchor: jee-hostserver001-1l6riap6v (easy, 2022)

### Radiation pressure and force on absorbing and reflecting surfaces
- **EW23 Reflecting and partly reflecting surface: momentum 2U/c** (level 1-3, real E/M/H 0/2/0, n=3, 2019-26: 2, last 2021, imp 0.545, picture no 0%)
  idea: A perfect reflector receives momentum 2U/c (pressure 2I/c); with a fraction R reflected the force is (1 + R) I A/c; I may first come from E0. | trap: Using U/c (the absorber value) for a reflector, or (1 - R) instead of (1 + R).
  variants: easy: energy E falls on a perfect reflector: momentum 2E/c; 25% reflected solar panel: (1 + R) I A/c; perfect reflector with I from an E-field equation; statement set: pressure I/c absorbed, 2I/c reflected, in between for partial
  anchor: jee-hostserver001-1ktag20eg (medium, 2021)
- **EW21 Force and pressure on an absorbing surface** (level 1-2, real E/M/H 2/2/0, n=4, 2019-26: 4, last 2024, imp 1.587, picture no 0%)
  idea: F = I A/c (pressure I/c) for full absorption; get I from energy flux, force over time or force given | trap: Using 2I/c for an absorber, or forgetting to multiply force by time for momentum.
  variants: energy flux and area: momentum delivered in 40 min; force and area: energy flux; force, flux and time span: area of the surface
  anchor: jee-hostserver001-3c4eolf0hGdecIPLjE1kmj4bxcs (easy, 2021)
- **EW22 Radiation pressure in a medium** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2024, imp 0.64, picture no 0%)
  idea: In a medium of index n, absorbed pressure = I/v = nI/c | trap: Using the vacuum value I/c; in a medium the absorbed pressure is I/v = n I/c.
  variants: absorbed in medium n=3
  anchor: jee-hostserver001-jaoe38c1lscpkphx (medium, 2024)
- **EW24 Force on a curved reflecting surface from a point source** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2023, imp 0.512, picture no 0%)
  idea: Each ray from a source at the centre hits the hemisphere normally and is reflected straight back (2 x momentum); the sideways components cancel and only the axial components add, giving F = P/(2c). | trap: Using 2P/c without resolving the direction
  variants: hard: point source of power P at the centre of a perfectly reflecting hemisphere: net force P/(2c)
  anchor: jee-hostserver001-1ldr379ya (hard, 2023)

## The electromagnetic spectrum

### Order and ranges of the electromagnetic spectrum
- **EW25 Order of the EM spectrum by wavelength, frequency or photon energy** (level 1, real E/M/H 4/0/0, n=6, 2019-26: 4, last 2024, imp 2.0, picture no 0%)
  idea: Order by wavelength/frequency/photon energy: radio > microwave > IR > visible > UV > X-ray > gamma in wavelength; energy reverse | trap: Reversing wavelength with energy
  variants: ascending wavelength; increasing photon energy; assertion-reason on IR vs microwave
  anchor: jee-hostserver001-lv2erjny (easy, 2024)
- **EW26 Wavelength ranges of the bands** (level 1-2, real E/M/H 2/0/0, n=2, 2019-26: 2, last 2024, imp 0.902, picture no 0%)
  idea: Know typical wavelength (e.g. AM 100 m, microwave mm, X-ray 0.1 nm, gamma 1e-15 m) and ranges in nm | trap: Mixing X-ray and UV range edges
  variants: match bands with typical wavelengths; match bands with wavelength ranges in nm; photon energy or lambda given: name the band (often with EW28)
  anchor: jee-hostserver001-lv9s20u5 (easy, 2024)

### Visible and ultraviolet light: sources and uses
- **EW27 Uses and applications of bands** (level 1-2, real E/M/H 2/0/0, n=2, 2019-26: 2, last 2023, imp 0.922, picture no 0%)
  idea: Match band with use: UV sterilisation, IR greenhouse, microwave radar, X-ray crystal structure, physiotherapy | trap: Mixing IR with UV uses
  variants: match bands with uses: UV sterilisation / Lasik, IR greenhouse / physiotherapy, microwave radar / aircraft navigation, X-ray crystal structure, gamma cancer treatment
  anchor: jee-hostserver001-ldo6iorp (easy, 2023)

### Wavelength, frequency and photon energy of radiation
- **EW28 lambda = c/f and photon energy E = hc/lambda calculations** (level 1-3, real E/M/H 2/2/0, n=4, 2019-26: 4, last 2026, imp 2.627, picture no 0%)
  idea: Use lambda = c/f (bands, bandwidths) and photon energy E = hf = hc/lambda (photons per second = P/E, mass equivalent E/c^2) to get a number or name the band. | trap: Taking the wavelength bandwidth as c/(f2 - f1) instead of c/f1 - c/f2.
  variants: wavelength bandwidth of a 6-10 MHz radio band; lambda for a 60 MHz wave; X-ray photon energy expressed as a mass; source power and photon rate: energy per photon -> lambda -> band
  anchor: jee-hostserver001-lsan1vgp (easy, 2024)

## Displacement current and Maxwell's equations

### Displacement current in a capacitor
- **EW29 Displacement current in a capacitor (Id = C dV/dt)** x2 (level 1-2, real E/M/H 7/1/0, n=8, 2019-26: 8, last 2026, imp 5.677, picture no 12%)
  idea: Id = eps0 dPhi_E/dt = C dV/dt equals conduction current in the leads; use amplitude w C V0, rms or rate of change of V | trap: Using rms vs amplitude wrongly
  variants: AC amplitude: Id0 = omega C V0 (or eps0 A omega V0/d); rms conduction current equals rms displacement current; Id and dV/dt given: plate area or separation; dV/dt from a given Id and C; constant charging current: rate of change of V gives d
  anchor: pyq-jm-2026-04-05-s1-q37 (easy, 2026)
- **EW30 Displacement current through part of the plates' area** (level 1-2, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2025, imp 1.0, picture yes 100%: hypothetical surface inside capacitor)
  idea: Displacement current density is uniform: through a smaller area A0 it is I x A0/A | trap: Taking full current
  variants: hypothetical plane of area 3.2 cm2
  anchor: jee2025-jee_main_2025_2201_s2_q48 (easy, 2025, picture)
- **EW31 Conduction vs displacement current density in a lossy medium** (level 2-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2026, imp 1.578, picture no 0%)
  idea: J_c = sigma E = E/rho while J_d = eps dE/dt, so the ratio of their maxima is sigma/(omega eps); at a given instant the sin and cos phases also enter. | trap: Using eps0 instead of er eps0, f instead of omega, or ignoring the phase at the given time.
  variants: medium: ratio of maximum J_c to J_d for sigma = 10 S/m at 100 MHz; hard: seawater (eps = 80 eps0, rho = 0.25 ohm m) at a given time t: sin and cos phases both matter
  anchor: pyq-jm-2026-01-21-s2-q46 (medium, 2026)
- **EW35 Magnetic field between the plates of a charging capacitor** (level 2-3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: Apply Ampere-Maxwell to a circle of radius r between circular plates: inside (r < R) B = mu0 Id r/(2 pi R^2), zero on the axis; outside (r >= R) B = mu0 Id/(2 pi r), with Id equal to the conduction current in the leads. | trap: Using mu0 I/(2 pi r) for a point inside the plates, or saying B = 0 between the plates because no charge flows there.
  variants: B at r < R from the charging current; B on the axis is zero; B at r > R equals that of the lead wire

## Ranked by importance

1. EW05 Write B from E (or E from B) as a full vector equation (9.525)
2. EW10 E0 = c B0 in vacuum: convert one field value to the other (6.453)
3. EW17 Intensity from field amplitude: I = (1/2) eps0 c E0^2 (6.346)
4. EW29 Displacement current in a capacitor (Id = C dV/dt) (5.677)
5. EW03 Directions of E, B and propagation (E x B along k) (4.855)
6. EW13 Speed in a medium from mur and er (v = c/sqrt(mur er)) (4.467)
7. EW16 Energy density from the field amplitude (3.822)
8. EW01 Property statements on EM waves (true/false sets) (3.488)
9. EW32 Speed, n or er of a medium read from the wave equation (v = omega/k) (3.155)
10. EW14 Maxwell's equations and the need for displacement current (2.684)
11. EW28 lambda = c/f and photon energy E = hc/lambda calculations (2.627)
12. EW02 Sources of each band and how EM waves are produced (2.09)
13. EW18 Point source: power, efficiency and inverse square (2.055)
14. EW25 Order of the EM spectrum by wavelength, frequency or photon energy (2.0)
15. EW09 Maximum magnetic force (and F_E/F_B ratio) on a moving charge (1.84)
16. EW04 Oblique propagation read from the phase (k.r with two coordinates) (1.682)
17. EW15 Equal sharing of energy between E and B (1.63)
18. EW21 Force and pressure on an absorbing surface (1.587)
19. EW31 Conduction vs displacement current density in a lossy medium (1.578)
20. EW06 Build the field equation from lambda (or nu) and E0 (1.259)
21. EW11 E0/B0 = v (not c) for a wave in a medium (1.229)
22. EW30 Displacement current through part of the plates' area (1.0)
23. EW27 Uses and applications of bands (0.922)
24. EW26 Wavelength ranges of the bands (0.902)
25. EW08 Lorentz force vector on a charge in the wave (0.852)
26. EW22 Radiation pressure in a medium (0.64)
27. EW23 Reflecting and partly reflecting surface: momentum 2U/c (0.545)
28. EW34 Energy in a small volume oscillates at twice the wave frequency (0.512)
29. EW24 Force on a curved reflecting surface from a point source (0.512)
30. EW19 Field amplitudes after entering a medium: I = (1/2) n eps0 c E0^2 (0.419)
31. EW07 Standing EM wave: B from E = E0 cos kz cos omega t (0.344)
32. EW12 Entering a medium: frequency fixed, lambda and v shrink by n (0.335)
33. EW33 Wave reflected from a perfect reflector (0.328)
34. EW35 Magnetic field between the plates of a charging capacitor (0)
