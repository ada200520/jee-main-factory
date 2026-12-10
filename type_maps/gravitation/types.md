# Gravitation (Physics): type map, 41 types

Real JEE Main 2019-26: 156 questions, easy/medium/hard 51/40/10 %, pictures 6%. Anchors (40 types): 45/40/15 %. In scope 41 types, 9 asked twice -> 50 questions if every type is asked; pictures: yes 1 types, depends 6.

Reviewer verdict: minor fixes. Splits: G03 (fixed COM vs collision-time scaling, new G42), G33 (orbit after collision vs ellipse extremes by energy + L, new G38), G36 (Q060 relative angular speed, new G39). Merged G24 into G22 (KE to infinity = escape speed in energy form). Added G40 (PE of a system of particles, held-out Q174) and G41 (air drag, syllabus). Moved Q061 to G36 (same planet ratio) and Q176 to G22. Bhokal mis-tag: Q083 (dam mgh power, Work-Energy-Power) sits in G21; its variant removed, do not use it as an anchor. Unsure: G26 self-energy 3GM^2/5R is beyond NCERT but asked 2021, kept; G12 tunnel SHM kept. Teacher check: G10 small-h vs exact h = d kept as one type with a level-4 variant.

Level = band 1-4 by the level rule; real E/M/H = Bhokal difficulty of the type's real questions (easy 1-2, medium 3, hard 4-5). Picture: yes = draw it; depends = only when the set-up must be seen; no = words. x2 = ask twice in a chapter test.

## Newton's law of gravitation

### Net gravitational force on a mass by superposition of point masses
- **G01 Force between point masses and superposition** (level 1-3, real E/M/H 1/3/0, n=4, 2019-26: 4, last 2026, imp 2.709, picture depends 25%: square with the masses marked at its corners)
  idea: Net force = Gm1m2/r^2 per pair, added as vectors (also when mass is transferred or distance changed) | trap: adding magnitudes instead of vectors; forgetting that the product of masses changes when mass is transferred; missing the diagonal pair in a square
  variants: mass transferred between two bodies: product m1*m2 changes; collinear or square-corner masses: vector sum including the diagonal pair (easy to medium); two touching uniform spheres: each acts as a point at its centre, mass proportional to density*R^3, so F proportional to R^4
  anchor: jee-hostserver001-jaoe38c1lse61sz2 (medium, 2024)

### Gravitational force due to extended bodies: ring, rod, arc and touching spheres
- **G02 Force by extended bodies: ring, rod, arc** (level 3, real E/M/H 0/3/0, n=3, 2019-26: 3, last 2024, imp 1.177, picture depends 33%: ring and sphere / rod geometry)
  idea: Integrate or use symmetry: ring on axis, rod along a line, semicircular arc at centre | trap: using total mass at centre of mass for a nearby rod/arc; missing symmetry cancellation
  variants: rod with mass at a distance a: integral of dm/x^2; semicircular arc at its centre; ring on axis of a sphere
  anchor: jee-hostserver001-lv0vxkbr (medium, 2024)

### Two bodies attracting each other alone: relative motion and momentum conservation
- **G03 Bodies released from rest under mutual gravity: centre of mass stays fixed** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 0, last 2003, imp 0.006, picture no 0%)
  idea: Only internal forces act, so the centre of mass stays at rest: distances moved are in inverse ratio of the masses; momentum plus energy conservation give the speeds at any separation | trap: forgetting that the surfaces meet (subtract the radii), or letting only one body move
  variants: meeting point of two spheres of different mass and radius; speed of each body, or relative speed of approach, when the separation has dropped to r (momentum + energy)
  anchor: jee-hostserver001-R4pcXzy0527zrAzT (medium, 2003)
- **G42 Time to collide under mutual gravity: scaling with size and mass** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2025, imp 1.0, picture no 0%)
  idea: Time for bodies released from rest to collide depends only on G, m and the size a, so T is proportional to sqrt(a^3/(Gm)) (the Kepler-III scaling) | trap: scaling T linearly with a, or using a constant acceleration
  variants: hard: three equal spheres at the corners of an equilateral triangle; new collision time when side and mass change
  anchor: jee-hostserver001-m9fnurp1 (hard, 2025)

### Two masses in circular motion about their common centre: binary stars
- **G04 Equal masses moving on one circle under their mutual attraction** (level 3-4, real E/M/H 0/3/1, n=5, 2019-26: 4, last 2023, imp 1.748, picture no 0%)
  idea: Net inward force from the other masses on one equals m v^2/r (sum of components) | trap: taking the separation equal to the radius r (it is 2r for two particles), or using only the nearest neighbour
  variants: two equal particles on one circle: separation is the diameter 2r (medium); hard: three particles on an equilateral triangle or four at square corners on the circle: add the radial components of all the other forces
  anchor: jee-hostserver001-1ldsnu25e (medium, 2023)
- **G05 Binary stars: common period, unequal masses** (level 1-3, real E/M/H 1/1/0, n=2, 2019-26: 2, last 2021, imp 0.655, picture no 0%)
  idea: Both stars share one angular speed about the COM; radii inversely proportional to masses; force uses full separation | trap: using M and r of one star in Kepler-form without the other mass
  variants: period of two unequal masses at separation d; ratio of periods and radii of the two stars
  anchor: jee-hostserver001-7JnEoGPaIoBFxShumE1klri98sn (medium, 2021)

### Modified force law: orbit when force varies as the nth power of distance
- **G06 Orbit under force proportional to r^-n** (level 3, real E/M/H 0/1/0, n=3, 2019-26: 1, last 2024, imp 0.815, picture no 0%)
  idea: Set force = m v^2/R and read T from R and n; for density 1/r^2 first find the force law | trap: assuming T^2 proportional to R^3 for any force law
  variants: power-law force: T proportional to R^((n+1)/2); force found from a given mass density
  anchor: jee-hostserver001-lsamy2vh (medium, 2024)

## Acceleration due to gravity

### Surface gravity g = GM/R^2: dependence on mass, radius and density of a planet
- **G07 Surface gravity g = GM/R^2 and planet scaling** x2 (level 1-2, real E/M/H 5/1/0, n=7, 2019-26: 6, last 2025, imp 3.411, picture no 0%)
  idea: g depends on M/R^2 or on density times R; scale with ratios | trap: mixing up mass-ratio and density-ratio forms
  variants: g ratio from mass and radius ratios; g from density and radius (g proportional to density*R), or same density with mass k times (g proportional to k^(1/3)); percent change in g when the radius shrinks at constant mass; consequence of a scaled g on another planet: pendulum period, jump height or time of flight
  anchor: jee2025-jee_main_2025_2401_s2_q48 (easy, 2025)

### Variation of g with height above the surface
- **G08 g and weight at height above the surface** x2 (level 1-2, real E/M/H 12/3/0, n=16, 2019-26: 15, last 2026, imp 7.78, picture no 0%)
  idea: g' = g R^2/(R+h)^2 with the distance from the centre; weight and pendulum period follow | trap: using h instead of R+h (distance from the centre), or the small-h form 1 - 2h/R when h is comparable to R
  variants: height for a given fraction of g; percent decrease in weight at small h; pendulum or seconds pendulum at a height; weight/force at multiple of R
  anchor: pyq-jm-2026-04-04-s2-q30 (easy, 2026)

### Variation of g with depth inside the Earth
- **G09 g and weight at depth inside the Earth (uniform density)** x2 (level 1-2, real E/M/H 6/0/0, n=6, 2019-26: 6, last 2024, imp 3.098, picture no 0%)
  idea: g' = g(1 - d/R): linear in distance from the centre, zero at the centre | trap: using the height formula inside the Earth
  variants: weight at a depth d; statements: g is maximum at the surface, zero at centre
  anchor: jee-hostserver001-lvb29ej7 (easy, 2024)
- **G10 g at height and at depth compared** x2 (level 1-4, real E/M/H 1/5/2, n=9, 2019-26: 8, last 2026, imp 4.0, picture no 12%: earth with points A, B, C on a radius)
  idea: Equate (1+h/R)^-2 with (1-d/R) or two points with the same g: exact (quadratic) or small-h approximation | trap: using d = 2h when h is not small
  variants: same g at height h and depth d (small h); same weight at height h and same depth h exactly; two points inside and outside with equal g (figure)
  anchor: pyq-jm-2026-04-05-s1-q28 (medium, 2026)

### Effect of Earth's rotation on g: latitude, poles, equator and apparent weight
- **G11 Rotation of Earth: apparent g and weight** x2 (level 1-3, real E/M/H 1/5/0, n=8, 2019-26: 6, last 2023, imp 2.403, picture no 0%)
  idea: g_eff = g - w^2 R cos^2(lat); maximum at poles, minimum at the equator | trap: applying the reduction at the poles or using cos instead of cos^2
  variants: weight at the equator from pole value; spin rate for a given reduced weight or for floating (day length); qualitative statements
  anchor: jee-hostserver001-1lgvrxzo1 (easy, 2023)

### Motion of a body in a tunnel through the Earth
- **G12 Motion in a tunnel through the Earth** (level 1-2, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2023, imp 0.512, picture no 0%)
  idea: Inside the Earth the force is linear in r, so motion is SHM with T = 2 pi sqrt(R/g) | trap: using constant g or orbital period formula
  variants: time period through a diameter tunnel: T = 2 pi sqrt(R/g), independent of the body's mass; tunnel along a chord: the same period, only the component along the tunnel acts; speed at the centre when released from the surface: v = sqrt(gR)
  anchor: jee-hostserver001-1lduhejk2 (easy, 2023)

## Gravitational field and potential

### Gravitational field strength of point masses and the neutral point
- **G13 Neutral (zero-field) point between two masses** (level 3, real E/M/H 0/1/0, n=2, 2019-26: 1, last 2021, imp 0.363, picture depends 100%: weight versus time graph choices)
  idea: Field vanishes where G m1/r1^2 = G m2/r2^2; weight/potential behaves accordingly | trap: assuming potential is also zero at the neutral point
  variants: position and potential at the neutral point; weight of a traveller between planets
  anchor: jee-hostserver001-1krpo0kkb (medium, 2021, picture)

### Gravitational potential of point masses and systems of particles
- **G14 Potentials of point masses added as scalars: escape from a point between bodies** (level 3, real E/M/H 0/3/0, n=3, 2019-26: 3, last 2024, imp 1.177, picture no 0%)
  idea: Potential at a point is the scalar sum of -GM/r of every body (ring on its axis: -GM/sqrt(R^2+x^2)); to escape from there KE must equal -mV; V and g at one point give r = |V|/g | trap: adding potentials as vectors (getting zero at the midpoint) or confusing field with potential
  variants: minimum speed to escape from the midpoint between two bodies or from the centre of a binary star; distance and height from given V and g at a point; particle released on the axis of a ring: speed at the centre by energy conservation
  anchor: jee-hostserver001-1lsgx6elh (medium, 2024)
- **G15 Minimum speed to cross the neutral point between two planets** (level 4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2021, imp 0.59, picture depends 50%: two planets on a line with separation)
  idea: Particle only needs to reach the point of zero net field; use potential energy difference between surface and neutral point | trap: launching with escape speed or using the straight midpoint
  variants: two planets of different mass and radius, speed from the surface
  anchor: pyq-jm-2021-07-27-s1-phy-05 (hard, 2021, picture)

### Field of a spherical shell and solid sphere: inside, on the surface and outside
- **G16 Field of a shell and solid sphere** (level 1-2, real E/M/H 2/0/0, n=2, 2019-26: 2, last 2022, imp 0.737, picture depends 50%: g versus r graph options)
  idea: Shell field zero inside, GM/r^2 outside; solid sphere linear inside; g-versus-r graph | trap: assuming potential is also zero inside
  variants: field inside a uniform shell is zero (statements); g versus r graph for a solid planet: linear inside, 1/r^2 outside; two spheres' E-versus-r graphs: read the masses from the surface (peak) field values
  anchor: pyq-jm-2022-06-26-s1-phy-06 (easy, 2022, picture)

### Gravitational potential of a shell and solid sphere: inside, surface and outside
- **G17 Potential of a shell and solid sphere** (level 1-2, real E/M/H 2/0/0, n=2, 2019-26: 2, last 2023, imp 0.84, picture no 0%)
  idea: Potential inside a shell is constant equal to its surface value; solid sphere inside is -3/2 of surface value | trap: taking potential as zero inside
  variants: potential at the centre of a uniform solid sphere = 1.5 times the surface value; potential inside a shell with an extra mass at the centre; V-versus-r graph shape: constant inside a shell, parabola inside a solid sphere, -1/r outside; work to move a small mass from the centre to the surface
  anchor: jee-hostserver001-1lgsxaxnl (easy, 2023)

### Relation between field and potential: E = -dV/dr and graphs
- **G18 Field and potential relation E = -dV/dr** (level 3, real E/M/H 0/2/0, n=2, 2019-26: 2, last 2023, imp 0.774, picture no 0%)
  idea: Field is minus the gradient of potential; integrate the field to get potential with the given reference | trap: sign and the reference point
  variants: potential from a given field E(r) with a given reference point; field as a function of x from a given potential form; uniform vector field E = a i + b j: V = -(ax + by); no work along a line perpendicular to E
  anchor: jee-hostserver001-1ldr2al1l (medium, 2023)

### Field in a sphere with a cavity or non-uniform density
- **G19 Non-uniform density sphere: enclosed mass** (level 4, real E/M/H 0/0/3, n=3, 2019-26: 3, last 2020, imp 0.734, picture no 0%)
  idea: Gravity at r depends only on mass enclosed within r (integrate density); then use orbit or field | trap: using total mass or constant density
  variants: density K/r: orbit speed; density varying with r^2: field at depth; density K/r^2: T versus R
  anchor: jee-hostserver001-1o6C7Qu4KDyhQmZQQ6jgy2xukev1eaty (hard, 2020)
- **G20 Sphere with a cavity: superposition** (level 3, real E/M/H 0/2/0, n=2, 2019-26: 2, last 2025, imp 1.328, picture yes 100%: sphere with a spherical hollow and the external particle)
  idea: Force = full sphere minus the sphere that would fill the cavity (cavity mass proportional to volume) | trap: taking the cavity as missing mass at the centre
  variants: off-centre cavity attraction ratio F1:F2
  anchor: jee2025-jee_main_2025_2201_s1_q42 (medium, 2025, picture)

## Potential energy and escape speed

### Change in potential energy and work done in lifting a body to a height
- **G21 Change in gravitational PE: lifting a body to a height** (level 1-2, real E/M/H 2/1/0, n=5, 2019-26: 3, last 2026, imp 2.086, picture no 0%)
  idea: Use U = -GMm/r and take the difference between the two radii; mgh only when h is much smaller than R | trap: applying mgh at large heights
  variants: gain in PE raised to h = R, 2R or 3R: mgh/(1 + h/R), not mgh; work to take a small mass from the surface of a small sphere to infinity; PE gain expressed through g and R instead of G and M
  anchor: pyq-jm-2026-04-05-s2-q32 (easy, 2026)

### Escape speed: formula, dependence on planet and launch conditions
- **G22 Escape speed and energy to reach infinity: formula and planet scaling** x2 (level 1-3, real E/M/H 11/5/0, n=19, 2019-26: 16, last 2026, imp 10.744, picture no 0%)
  idea: v_e = sqrt(2GM/R) = sqrt(2gR), proportional to R*sqrt(density); the minimum KE to reach infinity is GMm/R = mgR (the same speed a body gains falling in from infinity); from a point at distance r use r, not R | trap: forgetting the factor 2 (orbital speed), writing (1/2)mgR for the energy, or scaling with M/R^2 instead of M/R
  variants: escape speed from mass and radius ratios; from density and radius ratios; radius to compress the Earth to for a multiple of v_e; minimum launch energy on a planet of other size or density (scale GMm/R, proportional to density*R^2); escape from a point at height h above the surface; body falling from infinity reaches v_e; KE = mgR
  anchor: pyq-jm-2026-04-02-s2-q31 (easy, 2026)
- **G23 Escape speed: conceptual facts** (level 1-2, real E/M/H 3/0/0, n=5, 2019-26: 3, last 2023, imp 1.362, picture no 0%)
  idea: Escape speed does not depend on the mass of the body or the direction of projection; and why atmospheres leave planets | trap: thinking projection angle or body mass matters
  variants: independent of mass; oblique launch at 45 degrees; assertion and reason about atmosphere or ratio M/R
  anchor: jee-hostserver001-1lgoyfzdm (easy, 2023)
- **G25 Escape from a circular orbit: extra speed** (level 1-2, real E/M/H 2/1/0, n=4, 2019-26: 3, last 2023, imp 1.091, picture no 0%)
  idea: v_e = sqrt2 times v_o so the extra speed is (sqrt2 - 1) v_o | trap: giving v_e rather than the extra speed
  variants: minimum increase in orbital speed: (sqrt2 - 1) v_o; ratio of orbital speed to escape speed in a low orbit: 1/sqrt2; energy form: extra KE needed to escape from orbit radius r = GMm/2r
  anchor: jee-hostserver001-VHcy9CkWpZG6nMnj4Ajgy2xukfak8dx2 (easy, 2020)

### Gravitational potential energy of a system of particles and work to rearrange it
- **G26 Self-energy of a uniform solid sphere (energy to break up a planet)** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2021, imp 0.328, picture no 0%)
  idea: Energy needed to disperse a uniform sphere to infinity equals 3GM^2/(5R) (its self-energy is -3GM^2/5R) | trap: using GM^2/R or GM^2/2R (the point-mass or shell value)
  variants: energy to disperse the whole Earth
  anchor: jee-hostserver001-R3koN9GdIiZHtOapbr1kmipx3uy (medium, 2021)
- **G40 Potential energy of a system of point masses: assemble, rearrange or separate** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2026, imp 1.25, picture no 0%)
  idea: U = -G * sum of m_i m_j / r_ij over every pair, each pair counted once; work by an external agent = U_final - U_initial | trap: counting a pair twice or missing the diagonal pairs; sign of the work (taking U_initial - U_final)
  variants: three masses moved from a triangle of side a to side b; four masses at square corners: six pairs including the diagonals; work to take one mass of the group to infinity
  anchor: pyq-jm-2026-01-24-s1-q42 (medium, 2026)

### Vertical projection from a planet by energy conservation: maximum height and speed at a he...
- **G27 Vertical projection or fall from a height** x2 (level 3-4, real E/M/H 0/6/1, n=7, 2019-26: 7, last 2023, imp 2.761, picture no 0%)
  idea: Energy conservation with -GMm/r for a body shot up or dropped from height h or R | trap: using mgh or v = sqrt(2gh)
  variants: height reached when launched at a fraction lambda of v_e: h = R lambda^2/(1 - lambda^2); speed on hitting the Earth when released from height R, or arriving from 10R with a given speed; speed far away when launched faster than v_e: v_inf^2 = v^2 - v_e^2; hard: time to reach height h when launched at v_e (integrate dt = dr/v(r))
  anchor: jee-hostserver001-ldquud7t (medium, 2023)

## Satellites

### Weightlessness and conceptual facts about a satellite in circular orbit
- **G28 Weightlessness and conceptual facts of an orbit** (level 1-2, real E/M/H 1/0/0, n=2, 2019-26: 1, last 2023, imp 0.517, picture no 0%)
  idea: Inside an orbit the body is in free fall, weightless; period and speed independent of the satellite mass | trap: thinking gravity is zero
  variants: what happens if gravity suddenly vanished: moves along the tangent; quantity same for two satellites of different mass in one orbit: speed, period; geostationary facts: 24 h period, equatorial plane, west to east, about 36,000 km high; polar satellite passes over the poles
  anchor: jee-hostserver001-1lgrhl0d6 (easy, 2023)

### Orbital speed of a satellite and its dependence on orbit radius
- **G29 Orbital speed versus radius** (level 1-2, real E/M/H 2/1/0, n=3, 2019-26: 3, last 2024, imp 1.377, picture depends 33%: graph options of r versus v)
  idea: v = sqrt(GM/r): v goes as r^-1/2; from potential U = -C/r | trap: taking v proportional to r
  variants: speed ratio at two radii; radius-velocity graph for U = -C/r
  anchor: jee-hostserver001-lv3vefj4 (easy, 2024)

### Time period of a satellite and comparing orbits
- **G30 Period from T = 2 pi sqrt(r^3/GM): absolute values, central mass, density, geostationary** x2 (level 1-3, real E/M/H 3/5/0, n=8, 2019-26: 8, last 2026, imp 5.157, picture no 12%: earth with two circular orbits)
  idea: T = 2 pi sqrt(r^3/GM) with r = R + h and GM = gR^2: use it in numbers, to find the central mass or density, or to compare orbits around different central masses; a near-surface orbit gives T = sqrt(3 pi/(G rho)) | trap: using h for r; applying T^2 proportional to r^3 when the central masses differ; missing that a near-surface period depends only on density
  variants: revolutions per day or period at a given height from M, R or g; mass of a planet from its moon's period and radius; stationary orbit of a planet of different mass and spin period; near-surface period depends only on the planet's density (statements); planets around stars of different mass: T proportional to r^(3/2)/sqrt(M)
  anchor: pyq-jm-2026-04-02-s1-q30 (easy, 2026)
- **G39 Two satellites in coplanar orbits: relative angular speed and closest approach** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2021, imp 0.328, picture no 0%)
  idea: Find both radii and speeds from Kepler's third law; the angular speed of one seen from the other at closest approach is (relative velocity)/(separation) = (v1 - v2)/(r2 - r1); successive closest approaches repeat after 2 pi/(w1 - w2) | trap: subtracting the two angular speeds when asked for the angular speed seen from the other satellite, or adding speeds for the same sense of motion
  variants: hard: periods 1 h and 8 h, inner radius given: angular speed of the outer one seen from the inner at closest approach; time between two successive closest approaches
  anchor: jee-hostserver001-1ktmuaixh (hard, 2021)

### Energy of a satellite: kinetic, potential, total and binding energy
- **G31 Energy relations of a circular orbit** (level 1-2, real E/M/H 3/1/0, n=4, 2019-26: 4, last 2025, imp 2.362, picture no 0%)
  idea: K = -E = U/2 in circular orbit; total energy negative, binding energy = -E | trap: using U instead of E or signs
  variants: ratio of kinetic and potential energy (K = -E = -U/2); KE of a satellite at a given height; list match of K, U, E and binding energy; K, U and E versus r graphs of a satellite
  anchor: jee-hostserver001-m9e5j416 (easy, 2025)
- **G32 Energy needed to change or reach an orbit** (level 3, real E/M/H 0/4/0, n=5, 2019-26: 4, last 2026, imp 2.907, picture no 0%)
  idea: Compare initial and final total energies -GMm/2r (plus launch from the surface) | trap: forgetting initial energy on the ground
  variants: raise from 2R to new radius with given energy; launch from the surface to a given orbit; split into two orbits
  anchor: pyq-jm-2026-01-21-s1-q41 (medium, 2026)

## Kepler's laws and planetary motion

### Speed and energy at different points of an elliptical orbit
- **G33 Orbit after a collision or ejection: momentum conservation, then compare with circular and escape speed** (level 3-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2020, imp 0.472, picture no 0%)
  idea: Conserve momentum (in both radial and tangential components) at the instant of the change, then compare the new speed and direction with v_c = sqrt(GM/r) and v_e = sqrt2 v_c: circular, ellipse, or escape | trap: assuming the orbit stays circular, or that the body falls straight down when it gains a radial velocity
  variants: hard: satellite hit by an equal-mass meteorite falling radially (perfectly inelastic); hard: body joining a satellite along its velocity at half its speed; part ejected so the rest goes into a circular orbit: KE of the ejected part
  anchor: jee-hostserver001-mYzxw4TiukOxKfgLep7k9k2k5i769zr (hard, 2020)
- **G38 Elliptical orbit extremes: energy and angular momentum conservation together** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2020, imp 0.262, picture no 0%)
  idea: At the nearest and farthest points velocity is perpendicular to the radius, so v1 r1 = v2 r2 and (1/2)v1^2 - GM/r1 = (1/2)v2^2 - GM/r2; solve both together | trap: using only one conservation law, or treating the new orbit as a circle
  variants: hard: speed of a low-orbit satellite boosted by a factor: farthest distance reached; speeds at perigee and apogee from r_min, r_max and GM; total energy of an elliptical orbit = -GMm/(r_min + r_max)
  anchor: jee-hostserver001-jMy0gsVS8L9Ul6e15Zjgy2xukf16efbg (hard, 2020)
- **G37 Speeds in an elliptical orbit: angular momentum conservation** (level 1-2, real E/M/H 3/0/0, n=3, 2019-26: 3, last 2021, imp 0.918, picture no 0%)
  idea: v1 r1 = v2 r2 at perihelion and aphelion | trap: using ratio of speeds equal to ratio of distances not inverse
  variants: max speed from min speed and distances; speed ratio at farthest and nearest; comet speed
  anchor: jee-hostserver001-1krumgywu (easy, 2021)

## Satellites

### Angular momentum of a satellite and effect of air drag on its orbit
- **G34 Angular momentum of circular orbits** (level 3-4, real E/M/H 0/2/1, n=3, 2019-26: 3, last 2025, imp 2.64, picture no 0%)
  idea: L = m sqrt(GM r), constant in a central force | trap: forgetting mass dependence
  variants: compare planets of different mass and radius; angular momentum of a satellite above surface; period ratio using L
  anchor: jee2025-jee_main_2025_2301_s2_q48 (medium, 2025)
- **G41 Satellite in thin air: drag lowers the orbit and speeds it up** (level 2, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: Drag removes energy, so E = -GMm/2r falls and r decreases; then speed and KE rise, PE falls by twice the KE rise, angular momentum m sqrt(GMr) falls | trap: thinking drag slows the satellite down or keeps its angular momentum constant
  variants: which of K, U, E, L, speed increase or decrease as the orbit decays

## Kepler's laws and planetary motion

### Kepler's first and second laws: elliptical orbit, areal velocity and angular momentum
- **G35 Kepler's first and second laws** (level 1-4, real E/M/H 4/0/0, n=5, 2019-26: 4, last 2025, imp 2.275, picture no 0%: ellipse path with the Sun at focus)
  idea: Areal velocity L/2m is constant; planet moves faster when nearer the Sun | trap: believing speed is constant
  variants: areal velocity from angular momentum; triangle area fraction of an ellipse (time); true/false law statements
  anchor: jee-hostserver001-m9e4iu4s (easy, 2025)

### Kepler's third law: T^2 proportional to a^3 and comparing planets or moons
- **G36 Kepler's third law: comparing orbits around the same central body** x2 (level 1-2, real E/M/H 13/1/0, n=16, 2019-26: 14, last 2025, imp 7.369, picture no 0%)
  idea: T^2/r^3 is the same for every orbit around one central body (r = R + h, semi-major axis for an ellipse): compare periods, radii and angular speeds | trap: using the wrong power, h in place of R + h, or thinking the satellite's mass matters
  variants: period at a new distance (4 times, 9 times, one fourth); percent change in T for a small change in r: dT/T = 1.5 dr/r; distance from a given period; angular speed ratio from periods; statements: period independent of the satellite's mass; Kepler's laws list; elliptical orbit: use the semi-major axis (r_min + r_max)/2
  anchor: jee2025-jee_main_2025_2301_s2_q38 (easy, 2025)

## Ranked by importance

1. G22 Escape speed and energy to reach infinity: formula and planet scaling (10.744)
2. G08 g and weight at height above the surface (7.78)
3. G36 Kepler's third law: comparing orbits around the same central body (7.369)
4. G30 Period from T = 2 pi sqrt(r^3/GM): absolute values, central mass, density, geostationary (5.157)
5. G10 g at height and at depth compared (4.0)
6. G07 Surface gravity g = GM/R^2 and planet scaling (3.411)
7. G09 g and weight at depth inside the Earth (uniform density) (3.098)
8. G32 Energy needed to change or reach an orbit (2.907)
9. G27 Vertical projection or fall from a height (2.761)
10. G01 Force between point masses and superposition (2.709)
11. G34 Angular momentum of circular orbits (2.64)
12. G11 Rotation of Earth: apparent g and weight (2.403)
13. G31 Energy relations of a circular orbit (2.362)
14. G35 Kepler's first and second laws (2.275)
15. G21 Change in gravitational PE: lifting a body to a height (2.086)
16. G04 Equal masses moving on one circle under their mutual attraction (1.748)
17. G29 Orbital speed versus radius (1.377)
18. G23 Escape speed: conceptual facts (1.362)
19. G20 Sphere with a cavity: superposition (1.328)
20. G40 Potential energy of a system of point masses: assemble, rearrange or separate (1.25)
21. G02 Force by extended bodies: ring, rod, arc (1.177)
22. G14 Potentials of point masses added as scalars: escape from a point between bodies (1.177)
23. G25 Escape from a circular orbit: extra speed (1.091)
24. G42 Time to collide under mutual gravity: scaling with size and mass (1.0)
25. G37 Speeds in an elliptical orbit: angular momentum conservation (0.918)
26. G17 Potential of a shell and solid sphere (0.84)
27. G06 Orbit under force proportional to r^-n (0.815)
28. G18 Field and potential relation E = -dV/dr (0.774)
29. G16 Field of a shell and solid sphere (0.737)
30. G19 Non-uniform density sphere: enclosed mass (0.734)
31. G05 Binary stars: common period, unequal masses (0.655)
32. G15 Minimum speed to cross the neutral point between two planets (0.59)
33. G28 Weightlessness and conceptual facts of an orbit (0.517)
34. G12 Motion in a tunnel through the Earth (0.512)
35. G33 Orbit after a collision or ejection: momentum conservation, then compare with circular and escape speed (0.472)
36. G13 Neutral (zero-field) point between two masses (0.363)
37. G26 Self-energy of a uniform solid sphere (energy to break up a planet) (0.328)
38. G39 Two satellites in coplanar orbits: relative angular speed and closest approach (0.328)
39. G38 Elliptical orbit extremes: energy and angular momentum conservation together (0.262)
40. G03 Bodies released from rest under mutual gravity: centre of mass stays fixed (0.006)
41. G41 Satellite in thin air: drag lowers the orbit and speeds it up (0)
