# Mechanical Properties of Solids (Physics): type map, 32 types

Real JEE Main 2019-26: 85 questions, easy/medium/hard 58/38/5 %, pictures 7%. Anchors (29 types): 52/38/10 %. In scope 32 types, 9 asked twice -> 41 questions if every type is asked; pictures: yes 2 types, depends 3.

Reviewer verdict: major fixes. Added graph-slope type for unplaced 2026 Q081/Q092. Combos removed: catapult merged into energy (MPS15); vertical-circle and wave-speed tension moved into MPS04 as variants; MPS11 now only the sagging-wire geometry. Splits: MPS12 into load-below-a-section / own-weight half force / tapered wire; MPS21 density change split off; MPS01 is now own-weight stress rho g h (Q006, Q069); Q054 to MPS04; Q067 to a new stress-kinds type; Poisson's ratio type (Q075). Added without Bhokal questions: stress-strain curve regions (JEE 2021), wires side by side (NCERT), beam sag (year unconfirmed, a teacher may drop it). Unsure: Poisson's ratio, moduli relations and elastic energy left rationalised NCERT, but JEE asked them 2025-26, so kept. No torsion or inclined-plane type (not in syllabus).

Level = band 1-4 by the level rule; real E/M/H = Bhokal difficulty of the type's real questions (easy 1-2, medium 3, hard 4-5). Picture: yes = draw it; depends = only when the set-up must be seen; no = words. x2 = ask twice in a chapter test.

## Young's modulus and wires

### Rod or wire stretching under its own weight or acceleration
- **MPS01 Stress from own weight = rho g h: area cancels, stress grows with size** (level 2-3, real E/M/H 0/1/0, n=2, 2019-26: 1, last 2024, imp 0.774, picture no 0%)
  idea: A body's own weight over its cross-section gives stress = rho g h, so the stress does not depend on the area and grows in proportion to height or linear size | trap: Keeping the stress unchanged when a body is scaled up (weight grows as L^3, area only as L^2), or making the maximum hanging length depend on the wire's area
  variants: giant or model scaled by n at the same density: stress at the base becomes n times (2017); maximum length of a wire hanging under its own weight before breaking, L = breaking stress/(rho g), on a planet with a different g (2024); maximum height of a mountain or pillar from the elastic limit of rock (NCERT)
  anchor: pyq-jm-2024-04-05-s1-phy-25 (medium, 2024)
- **MPS12a Load on a section = everything hanging below it** (level 1-3, real E/M/H 2/1/0, n=3, 2019-26: 3, last 2026, imp 3.14, picture no 0%)
  idea: The tension at any section of a wire equals the total weight below that section: loads hung lower down plus the part of the wire below | trap: Using only the load attached directly to a wire (the upper wire carries both loads), or ignoring the wire's own weight below the section
  variants: two loads hung one below the other on two wires: strain ratio of upper to lower (2024); ratio of elongations of two stacked strings with different L and Y (2026); heavy wire with a load: stress at a distance x from the top = (W + w(l - x)/l)/A (2026)
  anchor: pyq-jm-2026-04-04-s2-q31 (medium, 2026)
- **MPS12b Elongation under own weight or acceleration: use half the force** (level 2, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2021, imp 0.328, picture no 0%)
  idea: When tension grows linearly along a rod (own weight, or a rod pulled and accelerating), the total extension is that of the average tension: dL = W L/(2 A Y) | trap: Using the full weight W, which doubles the answer
  variants: heavy rod hanging from a support: elongation due to its own weight (2021); heavy wire with a load at its end: dL = (W + w/2) L/(A Y); rod pulled by F on a smooth floor (accelerating): extension F L/(2 A Y)
  anchor: jee-hostserver001-1kth46c6p (easy, 2021)
- **MPS12c Tapering (conical) wire: add up the extension along the length** (level 4, real E/M/H 0/0/1, n=1, 2019-26: 0, last 2016, imp 0.107, picture no 0%)
  idea: With the radius changing along the length, add up dL = F dx/(pi r(x)^2 Y); for a linear taper from r1 to r2 the extension is F L/(pi r1 r2 Y) | trap: Using one end's radius, or the mean radius squared, instead of r1 x r2
  variants: conical wire with radii R and 3R, mass M at the bottom: extended length (2016, hard)
  anchor: jee-hostserver001-zdD0wVmKXtdZg2E0Owa42 (hard, 2016)

## Stress, strain and elastic behaviour

### Elastic and plastic behaviour of materials: hysteresis and factors affecting elasticity
- **MPS02 What elasticity means: more elastic = larger Y; Y falls with temperature** (level 1, real E/M/H 3/0/0, n=3, 2019-26: 3, last 2024, imp 1.792, picture no 0%)
  idea: Elasticity comes from interatomic restoring forces; a material is more elastic when it needs more stress for the same strain (larger Y, higher elastic limit), and Y decreases as temperature rises | trap: Calling rubber more elastic than steel because it stretches more; saying Y rises or stays fixed when temperature rises
  variants: assertion-reason: steel is used in bridges because it is more elastic with a high elastic limit (2023); assertion-reason: elasticity and the interatomic restoring force (2024); effect of temperature on Y (2024); perfectly rigid body has infinite Y; a plastic body does not regain its shape
  anchor: jee-hostserver001-jaoe38c1lscp7t6k (easy, 2024)
- **MPS03 Interatomic potential: equilibrium separation** (level 1-2, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2022, imp 0.41, picture no 0%)
  idea: Equilibrium separation is where dU/dr = 0 for the given U(r) | trap: Setting U = 0 instead of dU/dr = 0, or inverting A/B in the answer
  variants: U = A/r^10 - B/r^5: equilibrium distance (2022); force F = -dU/dr from U(r) and where it is zero; dissociation energy U(infinity) - U(r0)
  anchor: jee-hostserver001-1l5bbwgkf (easy, 2022)

## Young's modulus and wires

### Young's modulus: extension of a wire under a load
- **MPS04 One wire: stress, strain and extension from Y = (F/A)/(dL/L)** x2 (level 1-3, real E/M/H 7/3/0, n=10, 2019-26: 10, last 2025, imp 5.014, picture no 0%)
  idea: For a single wire dL = F L/(A Y), stress = F/A and strain = dL/L; get the load right (mg, another planet's g, a shared load, or the tension the set-up supplies) and the true area | trap: Diameter used as radius; dL taken as the final length; forgetting g or the planet's g; not sharing the load among columns; hollow area taken as pi R^2
  variants: extension or strain from load, length and radius (2023, 2025); stress in a wire holding a mass: find the mass (2023); force to double the length: strain = 1 so F = Y A (2022); elongation on another planet: dL proportional to g (2022, 2023); load shared by four hollow columns: annulus area, compression strain (2021, medium); tension supplied by other physics: vertical circle T = mg + mv^2/r, wave speed T = mu v^2 (2022, medium); Searle's load immersed in a liquid: tension falls to Mg(1 - rho_liquid/rho_body) (2019)
  anchor: jee-hostserver001-1l6ntp3ah (medium, 2022)
- **MPS06 Wire pulled at both ends: tension equals the force at one end** (level 1-2, real E/M/H 1/0/0, n=2, 2019-26: 1, last 2024, imp 0.652, picture no 0%)
  idea: A wire pulled by F at each end (two people, or over a pulley with W on each side) has tension F, the same as one end fixed and the other pulled by F | trap: Taking the tension as 2F (adding both pulls) or zero (forces cancel)
  variants: wire over a pulley with W at both ends: elongation same as with one W hung (2006); two persons pull with 200 N each: extension (2024)
  anchor: jee-hostserver001-luz2u49f (easy, 2024)
- **MPS11 Wire sagging under a load hung at its middle** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2024, imp 0.64, picture yes 100%: horizontal wire between two rigid supports pulled down at the middle by a hung mass, with the angle at the supports marked)
  idea: A taut wire pulled down at its middle stretches by geometry: each half becomes (L/2) sec(theta), so strain = sec(theta) - 1 = theta^2/2, while 2T sin(theta) = mg gives the tension | trap: Using T = mg, or taking the strain as theta instead of theta^2/2
  variants: find the area A from the sag angle and the hung mass (2024, hard); find the sag depth x for a given mass: x^3 = mg L^3/(8 Y A); find the hung mass for a given angle
  anchor: pyq-jm-2024-04-06-s2-phy-27 (hard, 2024, picture)
- **MPS14 Searle's experiment: percentage error in Y** (level 2-3, real E/M/H 1/1/0, n=2, 2019-26: 2, last 2024, imp 1.05, picture no 0%)
  idea: With Y = 4 M g L/(pi d^2 l), relative errors add with their powers: dY/Y = dM/M + dl/l + 2 dd/d (L exact) | trap: Not doubling the diameter error; adding absolute errors instead of relative ones
  variants: error in Y from extension and diameter uncertainties: diameter counts twice (2022); error from the smallest divisions of an M-l graph (2024)
  anchor: jee-hostserver001-1l6gnmpdg (medium, 2022)

### Comparing wires: how extension depends on length, radius and material
- **MPS05 Y is a property of the material** (level 1, real E/M/H 3/0/0, n=3, 2019-26: 3, last 2026, imp 2.3, picture no 0%)
  idea: Y depends only on the material, not on length, area or load | trap: Applying the extension formula and saying Y changes with length or area
  variants: length doubled, radius halved (2022); length doubled, area halved (2024); radius and length both doubled (2026)
  anchor: pyq-jm-2026-04-05-s1-q31 (easy, 2026)
- **MPS07 Compare two wires: ratio of extension** x2 (level 1-3, real E/M/H 8/1/0, n=9, 2019-26: 9, last 2026, imp 5.189, picture no 0%)
  idea: dL = FL/(A Y): write the ratio from the proportionality, area from radius or diameter squared | trap: Using radius instead of radius squared; mixing proportional and inverse
  variants: same material, change length and radius or diameter: new extension (2021-2024); different Y and area, same load: extension ratio (2023); length ratio from extensions and radii (2021); same extension for the same load: find the radius or the Y ratio (2019 medium, 2026)
  anchor: jee-hostserver001-sfjvWDEF1lrWPk7u3xrf2 (medium, 2019)
- **MPS08 Same-volume wires: area and length are linked** (level 2-3, real E/M/H 0/1/0, n=2, 2019-26: 1, last 2024, imp 0.663, picture no 0%)
  idea: With equal volume, A1 L1 = A2 L2, so length changes inversely with area | trap: Treating length as unchanged when area changes
  variants: same volume, area ratio 3:1; same volume same material force ratio
  anchor: jee-hostserver001-jaoe38c1lsfmbbbf (medium, 2024)

### Wires and rods joined in series or in parallel
- **MPS09 Wires joined end to end (series)** x2 (level 2-3, real E/M/H 1/4/0, n=5, 2019-26: 5, last 2026, imp 3.447, picture no 0%)
  idea: Same force through both; elongations add; equivalent Y from total extension | trap: Adding Y values, splitting the load between the wires, or averaging Y when lengths differ
  variants: brass + steel in series: stress for a given total elongation (2019); equivalent Y of two equal-size wires: 2Y1Y2/(Y1 + Y2) (2021); load from the net elongation of steel + copper (2022); net change in length of two strings with different L and Y (2026); equal elongations: L/Y equal for both, find the length of B (2026)
  anchor: pyq-jm-2026-04-04-s1-q34 (medium, 2026)
- **MPS28 Wires side by side or a rigid bar on wires: equal extension shares the load** (level 2-3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture depends 0%: a rigid bar hung by two or three vertical wires with the load position marked)
  idea: Wires holding one rigid bar side by side stretch by the same amount, so each carries Y A dL/L, in proportion to Y A/L; for equal tension or equal stress choose the areas, or place the load by torques | trap: Giving every wire the same tension by default, or using the series rule (adding extensions)
  variants: rigid bar on copper end wires and an iron middle wire: diameter ratio for equal tension (NCERT); rod hung by a steel and a brass wire: where to hang a load for equal stress or equal strain; equivalent Y of two wires side by side: (Y1 A1 + Y2 A2)/(A1 + A2)

### Force-extension and load-strain graphs of wires
- **MPS10 Natural length from two tension readings** x2 (level 2-4, real E/M/H 0/6/1, n=7, 2019-26: 7, last 2025, imp 3.545, picture no 0%)
  idea: Length is linear in tension: l = l0 + T k, so solve two equations for l0 (or tension for a given length) | trap: Taking the first length as natural length; averaging
  variants: two tensions, two lengths: natural length l0 = (l1 T2 - l2 T1)/(T2 - T1) (2021-2025); two masses hung: L = 2L1 - L2 (2022); tension for a given length (3a - 2b) (2024); given 10 l2 = 11 l1, find l0 (2023); hard form: symbolic answer with options that swap T1 and T2 or flip a sign (2021, tagged hard)
  anchor: jee-hostserver001-m9e5j3uq (medium, 2025)

### Breaking stress, breaking force and safe load
- **MPS13 Breaking stress: the true tension must stay below breaking stress x area** x2 (level 1-4, real E/M/H 2/4/1, n=7, 2019-26: 7, last 2026, imp 4.184, picture depends 43%: two wires in a chain holding masses and a pan; two blocks over a pulley)
  idea: Maximum tension = breaking (or elastic-limit) stress x area; find the true tension at the critical moment (pulley, circle, lift) and, with two wires, check each wire and take the smaller limit | trap: Using the hung weight instead of the true tension; radius for diameter; checking only one of two wires
  variants: minimum diameter for a load within the elastic limit (2019); rope area for a larger crane capacity (2022); two blocks over a pulley: T = 2 m1 m2 g/(m1 + m2), minimum radius (2021, hard); mass whirled in a horizontal circle: maximum speed or angular speed (2022); two wires in a chain with a pan: maximum mass before either breaks (2021, 2026); lift hung on a wire: maximum acceleration, T = m(g + a) (2026)
  anchor: pyq-jm-2026-04-06-s1-q30 (medium, 2026)

## Elastic potential energy

### Elastic potential energy of a stretched wire and energy per unit volume
- **MPS15 Elastic energy stored in a stretched wire** x2 (level 1-3, real E/M/H 2/3/0, n=7, 2019-26: 5, last 2026, imp 2.828, picture no 0%)
  idea: Energy stored = 1/2 F dL = 1/2 x stress x strain x volume = Y A dL^2/(2L); per unit volume = stress^2/(2Y) | trap: Using F x dL (missing the half), or thinking all of gravity's loss mg dL is stored (only half is)
  variants: work done in stretching a wire (2004); energy per unit volume from stress and Y, or from strain (2005, 2023); area of a wire from the stored energy (2023); energy stored from length, stretch and volume (2026); catapult: stored energy becomes the stone's kinetic energy, find v or Y (2019, 2021); ratio of energy densities of two wires under the same load from their diameters (2020)
  anchor: jee-hostserver001-1lgq3rfvr (easy, 2023)

### Energy balance for a mass hanging on an elastic wire
- **MPS17 Wire as a spring: k = YA/L** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2020, imp 0.262, picture no 0%)
  idea: The wire acts as a spring of constant YA/L, so frequency f = (1/2 pi) sqrt(YA/mL) | trap: Forgetting the area or the length in k
  variants: frequency of vertical oscillation of a mass on a wire (2020); period ratio for two wires of different L, A or Y; energy stored = k x^2/2 with k = Y A/L
  anchor: pyq-jm-2020-09-06-s1-q06 (medium, 2020)

## Bulk modulus, Poisson's ratio and relations between moduli

### Bulk modulus: volume change under hydraulic pressure
- **MPS18 Bulk modulus: direct B = -P/(dV/V)** x2 (level 1, real E/M/H 5/0/0, n=5, 2019-26: 5, last 2025, imp 3.922, picture no 0%)
  idea: Pressure change = B x fractional volume change | trap: Using the volume itself instead of the fractional change; % and unit slips (cm^3, mm^3, atm)
  variants: pressure to reduce a liquid's volume by 2% (2022); ratio of bulk moduli of two liquids from their compressions (2023); volume contraction of a copper cube in mm^3 (2025); initial volume from a volume change at 4 atm extra (2025); compressibility = 1/B
  anchor: jee2025-jee_main_2025_2401_s2_q47 (easy, 2025)
- **MPS19 Bulk modulus of a gas from P(V)** (level 1-2, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2023, imp 0.512, picture no 0%)
  idea: B = -V dP/dV: differentiate the given P-V relation | trap: Taking B = P regardless of the law
  variants: isothermal gas with P = a V^-3: B = 3P (2023); isothermal ideal gas B = P, adiabatic B = gamma P
  anchor: jee-hostserver001-1lgq2fq2p (easy, 2023)
- **MPS20 Linear strain and volume strain connection** (level 2-3, real E/M/H 1/0/0, n=2, 2019-26: 1, last 2020, imp 0.43, picture no 0%)
  idea: dV/V = 3 dr/r (or 3 dL/L) for small changes | trap: Using dV/V = dL/L
  variants: % change in a cube's side under hydrostatic pressure (2020); sphere in a liquid under a loaded piston: dr/r = mg/(3Ka) (2018); fractional change in radius of a sphere at a depth
  anchor: jee-hostserver001-QHDq0apaUDoblbX1Z9jgy2xukfajwke5 (easy, 2020)

### Compressibility of liquids: depth of ocean, density change and piston problems
- **MPS21a Deep sea: pressure rho g h compresses a body by P/B** x2 (level 2-3, real E/M/H 4/1/0, n=5, 2019-26: 5, last 2025, imp 2.935, picture no 0%)
  idea: The extra pressure at depth h is rho g h (of the water), and the fractional volume change is rho g h/B | trap: Adding atmospheric pressure, or using the body's density instead of the water's
  variants: depth at which a rubber ball loses 0.5% or 0.02% of its volume (2021, 2024); fractional compression of water at the ocean bottom (2024, 2025); ratio of hydraulic stress to hydraulic strain (= B) from depth and compression (2021)
  anchor: jee2025-jee_main_2025_2901_s1_q39 (easy, 2025)
- **MPS21b Density rises when a body is compressed: d rho/rho = P/B** (level 1-2, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2021, imp 0.328, picture no 0%)
  idea: Mass stays fixed, so the fractional increase in density equals the fractional decrease in volume: d rho = rho P/B | trap: Writing d rho = P/(rho B) or rho B/P, or thinking the density is unchanged
  variants: increase in density under a uniform pressure P (2021); density of sea water at the ocean bottom from depth and B
  anchor: jee-hostserver001-HJBUayuAzuAhaoYvJH1kltjallu (easy, 2021)

### Relations between Y, G, K and Poisson's ratio
- **MPS22 Relations among Y, K, eta and Poisson's ratio** (level 1-3, real E/M/H 1/1/0, n=2, 2019-26: 2, last 2023, imp 0.84, picture no 0%)
  idea: Recall Y = 3K(1-2 sigma) = 2 eta (1+sigma) and sigma from K and eta | trap: Mixing which modulus goes with which expression
  variants: choose sigma from K and eta: (3K - 2 eta)/(6K + 2 eta) (2023); Y = 9K eta/(3K + eta) by eliminating sigma (2021, medium); Y = 3K(1 - 2 sigma) = 2 eta(1 + sigma): find one modulus from two others
  anchor: jee-hostserver001-1ldr0y4nb (easy, 2023)
- **MPS29 Poisson's ratio: lateral strain = sigma x longitudinal strain** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2025, imp 1.0, picture no 0%)
  idea: Poisson's ratio sigma = lateral strain / longitudinal strain links the change in diameter to the change in length (and dV/V = strain x (1 - 2 sigma)) | trap: Inverting the ratio (longitudinal/lateral), or using the lateral strain directly in Y = stress/strain
  variants: longitudinal strain from the transverse strain and sigma, then energy density (2025); change in diameter of a stretched wire; sigma = 0.5 means no change in volume
  anchor: jee2025-jee_main_2025_02apr_s1_q50 (medium, 2025)

## Shear modulus, torsion and bending

### Shear modulus (modulus of rigidity): shear strain and tangential force
- **MPS23 Shear modulus: F/A = eta x theta** x2 (level 1-3, real E/M/H 1/3/0, n=4, 2019-26: 4, last 2026, imp 3.66, picture no 0%)
  idea: Tangential force acts on the narrow face (area = length x thickness) and displacement = theta x thickness | trap: Using the wrong face area; theta vs displacement
  variants: displacement of the upper edge of a slab with force on the narrow face (2022); angle of a vertical rod under a top shear force (2025); two slabs with thickness and angle ratios: ratio of shear moduli (2025); cube: displacement of the upper face from F, side and eta (2026)
  anchor: jee-hostserver001-m9fnut8s (easy, 2025)

## Thermal expansion and thermal stress

### Thermal stress: rod or wire prevented from expanding
- **MPS24 Thermal stress: the blocked strain alpha dT becomes elastic strain** (level 1-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2023, imp 0.512, picture no 0%)
  idea: When a rod is stopped from expanding or contracting, the blocked thermal strain alpha dT becomes elastic strain, so stress = Y alpha dT and force = Y A alpha dT | trap: Using the length change without dividing by L, or not making the load supply exactly the blocked thermal strain
  variants: rod between rigid walls heated: compressive force F = Y A alpha dT, find Y (2019); rod cooled but prevented from contracting by a hung mass: find the mass (2020); rod cooled, then a mass restores the original length (2023, hard)
  anchor: jee-hostserver001-1ldpn28e5 (hard, 2023)

## Stress, strain and elastic behaviour

### Stress and strain: types, units and stress on an inclined section
- **MPS25 Kinds of stress and strain and the modulus each one defines** (level 1, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2024, imp 0.64, picture no 0%)
  idea: Longitudinal (tensile or compressive) stress goes with Young's modulus, tangential (shearing) stress with the shear modulus, and uniform normal pressure (hydraulic stress) with the bulk modulus; liquids and gases have only a bulk modulus | trap: Matching shearing forces with Young's modulus, or giving a liquid a Young's or shear modulus
  variants: match descriptions of forces with stress, Young's, shear and bulk modulus (2024); which moduli a solid, a liquid and a gas have; units and dimensions of stress, strain and modulus
  anchor: jee-hostserver001-lv9s212a (easy, 2024)

### Hooke's law and reading the stress-strain curve
- **MPS26 Y from the slope of a stress-strain or load-extension graph** (level 1-2, real E/M/H 2/0/0, n=2, 2019-26: 2, last 2026, imp 2.5, picture yes 100%: straight stress-strain (or strain-stress) lines for several materials through the origin; an extension-load line with marked values)
  idea: On a stress-strain line Y is the slope; on a strain-stress or extension-load line Y comes from 1/slope (Y = L/(A x slope of dL vs W)), so first read which quantity is on which axis | trap: Picking the steepest line as the largest Y when strain is on the y-axis; forgetting the factor L/A for an extension-load graph
  variants: strain-stress plot of four materials: which has the largest Y (2026); extension vs load line for a 1 m wire of given area: find Y (2026); load-extension lines of wires of the same material and length: which is thickest
  anchor: pyq-jm-2026-01-23-s1-q27 (easy, 2026, picture)
- **MPS27 Stress-strain curve: limits, ductile, brittle and elastomers** (level 1-2, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture depends 0%: stress-strain curves with labelled points (proportional limit, yield, ultimate, fracture) or two materials on the same axes)
  idea: On a stress-strain curve Hooke's law holds up to the proportional limit, then come the yield point, ultimate stress and fracture; a wide gap between ultimate and fracture means ductile, a small gap brittle; elastomers (rubber, aorta) have no linear region but recover | trap: Calling a material brittle because it is stiff (steep slope), or mixing up the elastic limit with the ultimate stress
  variants: two stress-strain curves on the same scale: which is more elastic and which more brittle (JEE Main 2021); name the point or region on a labelled curve where Hooke's law ends or a permanent set begins; elastomer curve: large strain, no linear part

## Shear modulus, torsion and bending

### Bending of a beam: sag under a central load
- **MPS30 Bending of a beam: sag = W l^3/(4 b d^3 Y)** (level 1-2, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: A beam of breadth b and depth d loaded at its centre sags by W l^3/(4 b d^3 Y), so depth matters most (sag falls as 1/d^3) | trap: Treating breadth and depth alike, or using d instead of d^3
  variants: sag of a bar loaded at its centre: choose the formula; sag ratio when the depth or the length is doubled; why I-section beams: depth gives stiffness

## Ranked by importance

1. MPS07 Compare two wires: ratio of extension (5.189)
2. MPS04 One wire: stress, strain and extension from Y = (F/A)/(dL/L) (5.014)
3. MPS13 Breaking stress: the true tension must stay below breaking stress x area (4.184)
4. MPS18 Bulk modulus: direct B = -P/(dV/V) (3.922)
5. MPS23 Shear modulus: F/A = eta x theta (3.66)
6. MPS10 Natural length from two tension readings (3.545)
7. MPS09 Wires joined end to end (series) (3.447)
8. MPS12a Load on a section = everything hanging below it (3.14)
9. MPS21a Deep sea: pressure rho g h compresses a body by P/B (2.935)
10. MPS15 Elastic energy stored in a stretched wire (2.828)
11. MPS26 Y from the slope of a stress-strain or load-extension graph (2.5)
12. MPS05 Y is a property of the material (2.3)
13. MPS02 What elasticity means: more elastic = larger Y; Y falls with temperature (1.792)
14. MPS14 Searle's experiment: percentage error in Y (1.05)
15. MPS29 Poisson's ratio: lateral strain = sigma x longitudinal strain (1.0)
16. MPS22 Relations among Y, K, eta and Poisson's ratio (0.84)
17. MPS01 Stress from own weight = rho g h: area cancels, stress grows with size (0.774)
18. MPS08 Same-volume wires: area and length are linked (0.663)
19. MPS06 Wire pulled at both ends: tension equals the force at one end (0.652)
20. MPS11 Wire sagging under a load hung at its middle (0.64)
21. MPS25 Kinds of stress and strain and the modulus each one defines (0.64)
22. MPS19 Bulk modulus of a gas from P(V) (0.512)
23. MPS24 Thermal stress: the blocked strain alpha dT becomes elastic strain (0.512)
24. MPS20 Linear strain and volume strain connection (0.43)
25. MPS03 Interatomic potential: equilibrium separation (0.41)
26. MPS12b Elongation under own weight or acceleration: use half the force (0.328)
27. MPS21b Density rises when a body is compressed: d rho/rho = P/B (0.328)
28. MPS17 Wire as a spring: k = YA/L (0.262)
29. MPS12c Tapering (conical) wire: add up the extension along the length (0.107)
30. MPS27 Stress-strain curve: limits, ductile, brittle and elastomers (0)
31. MPS28 Wires side by side or a rigid bar on wires: equal extension shares the load (0)
32. MPS30 Bending of a beam: sag = W l^3/(4 b d^3 Y) (0)
