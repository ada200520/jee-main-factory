# Moving Charges and Magnetism (Physics): type map, 47 types

Real JEE Main 2019-26: 156 questions, easy/medium/hard 37/46/17 %, pictures 22%. Anchors (44 types): 34/45/20 %. In scope 46 types, 10 asked twice -> 56 questions if every type is asked; pictures: yes 13 types, depends 6.

Reviewer verdict: major fixes. 38 draft types became 47 (46 in syllabus). 8 splits by deciding idea (centre/axis, wires/coils, v×B/a·B=0, radius/period, wall/exit, NIA/vector moment, galvanometer deflection/sensitivity), same-KE and same-momentum merged (x2), 13 questions moved. Added: loop near a long wire, single straight wire, Biot-Savart element. Every level band was 1-2 in the draft: all reset to real E/M/H. Cyclotron out; toroid out (no question). Unsure: MCM40 and MCM41 have no Bhokal question; MCM10 last asked 2011; the merge of MCM22/23. Galvanometer to ammeter/voltmeter is in this NTA unit but is held by the Current Electricity map; teacher to confirm it is not wanted here too. Bar magnet and earth's field belong to Magnetism and Matter.

Level = band 1-4 by the level rule; real E/M/H = Bhokal difficulty of the type's real questions (easy 1-2, medium 3, hard 4-5). Picture: yes = draw it; depends = only when the set-up must be seen; no = words. x2 = ask twice in a chapter test.

## Magnetic field due to a current: Biot-Savart law

### Biot-Savart law: field of a current element and of a moving point charge
- **MCM01 Revolving charge as a current: field at the centre of its orbit** (level 2-4, real E/M/H 1/0/1, n=2, 2019-26: 2, last 2023, imp 0.722, picture no 0%)
  idea: A charge going round a circle (orbiting electron or a rotating charged ring) is a current I = q/T = qω/2π = qv/2πr; then the centre field is the loop field B = μ0I/2R. | trap: Forgetting I = q/T and trying B = μ0qv/4πr² with a wrong r, or using the period of the wrong motion; slip in the 2π when ω is given in the form 40π rad/s.
  variants: electron in a Bohr orbit: speed and radius given, B at the nucleus (easy); charged ring rotated at ω, B at the centre; hard form: reverse question, find the charge on the ring from the measured centre field (π and powers of ten must be carried through)
  anchor: jee-hostserver001-lgnyxeca (easy, 2023)
- **MCM41 Biot-Savart law for a small current element: dB = μ0 I dl sinθ/4πr²** (level 1-2, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: A short element I dl gives dB = μ0 I dl×r̂/4πr²: size falls as 1/r² and as sinθ, direction normal to both the element and the line to the point, zero on the element's own line. | trap: Using 1/r (long wire) instead of 1/r²; giving a field at a point on the line of the element; direction taken along r.
  variants: element Δx along x at the origin carrying 10 A: field at 0.5 m on the y-axis (NCERT Example 4.5 numbers); point on the line of the element: zero; element and position given as vectors: direction of dB; statements comparing Biot-Savart with Coulomb's law

### Field of a circular loop or coil: at the centre and on the axis
- **MCM02a Circular coil: field at the centre, B = μ0NI/2R** (level 1-2, real E/M/H 2/0/0, n=3, 2019-26: 2, last 2022, imp 0.824, picture no 0%)
  idea: B = μ0NI/2R at the centre of a flat circular coil: proportional to turns and current, inversely to radius. | trap: Forgetting the N turns; using the diameter; using the straight-wire form μ0I/2πR.
  variants: ratio of the centre fields of two coils with different R, I or N; current (or turns) from a given centre field, numerical with π = 3.14
  anchor: jee-hostserver001-1l6p68h3j (easy, 2022)
- **MCM02b Circular coil: field on the axis and its ratio to the centre field** x2 (level 1-3, real E/M/H 3/4/0, n=8, 2019-26: 7, last 2026, imp 4.244, picture no 0%)
  idea: On the axis B = μ0NIR²/2(R²+x²)^(3/2), so B_axis/B_centre = [R/√(R²+x²)]³: 1/2√2 at x = R, 1/8 at x = √3R; far away it falls as 1/x³ (dipole). | trap: Using the centre formula on the axis; raising to the power 3/2 wrongly (taking 1/2 or 3); for two axis points, forgetting that R is the unknown inside both brackets.
  variants: centre field given, find the field at x = R/2, R or √3R (easy); 3-4-5 numbers: field at 4 cm on the axis of a 3 cm loop given, find the centre field; ratio B_centre : B_axis asked as √x : 1; medium: fields at two axis points in the ratio 8 : 1, find the radius; medium: fractional change of the field for a small distance r from the centre (3r²/2a²); far point x >> R: B = μ0M/2πx³
  anchor: jee-hostserver001-1lgyrcozl (medium, 2023)
- **MCM03 Same wire rewound: turns, radius and centre field change together** (level 2-3, real E/M/H 0/3/0, n=5, 2019-26: 3, last 2023, imp 1.306, picture no 0%)
  idea: The wire length is fixed, so N turns means R = L/2πN and the centre field B = μ0NI/2R goes as N² (and the moment NIA goes as 1/N). | trap: Keeping R fixed when the wire is rewound (answer n instead of n²); when the moment is changed at constant current, forgetting that the area change changes R.
  variants: one turn rewound into n turns: B becomes n²B; 2 turns to 5 turns, or 4 turns to 1 turn, same current; two identical wires: one loop and one coil of N turns, ratio of centre fields; dipole moment doubled at constant current: new centre field (R changes by √2)
  anchor: jee-hostserver001-1ldsanxdr (medium, 2023)
- **MCM04 Flat spiral coil: add ring by ring over the radius (centre field or magnetic moment)** (level 3-4, real E/M/H 0/0/3, n=3, 2019-26: 3, last 2026, imp 1.987, picture no 0%)
  idea: A tightly wound flat spiral has N/(b-a) turns per unit radius; the rings between r and r+dr give dB = μ0I(N dr/(b-a))/2r or dM = Iπr²(N dr/(b-a)); integrate from a to b: B = μ0NI ln(b/a)/2(b-a), M = πNI(a²+ab+b²)/3. | trap: Using the average radius (a+b)/2 for all N turns; for the moment, using the mean radius squared instead of the mean of r².
  variants: hard: centre field of a spiral with inner radius a, outer radius b (answer has ln(b/a)); hard: magnetic moment of a flat coil of N turns, inner 3 cm and outer 6 cm, numerical (2026)
  anchor: pyq-jm-2026-04-04-s1-q41 (hard, 2026)

### Field of polygon-shaped loops at the centre
- **MCM05 Regular polygon loop (triangle, square, hexagon): field at the centre** x2 (level 3-4, real E/M/H 0/7/0, n=9, 2019-26: 7, last 2026, imp 4.605, picture no 0%)
  idea: Each side is a finite straight wire at the apothem d: B_side = μ0I(sinα+sinβ)/4πd with the half-angles the side subtends at the centre; multiply by the number of sides (and turns). | trap: Using the distance to a corner or half the side instead of the apothem; using the infinite-wire or circle formula; forgetting the N turns or that the side comes from the wire length.
  variants: equilateral triangle of side a: 9μ0I/2πa (centroid); square of side a: 2√2 μ0I/πa; regular hexagon with N turns: √3 μ0NI/πa; polygon bent from a wire of given total length (find the side first); hard form: same wire bent into a circle and into a square, ratio of the two centre fields
  anchor: pyq-jm-2026-01-23-s2-q43 (medium, 2026)

### Field of arcs, semicircles and bent wires at the centre of curvature
- **MCM06 Loop made of arcs and radial lines: field at the common centre** (level 2-3, real E/M/H 0/4/0, n=4, 2019-26: 4, last 2025, imp 2.112, picture yes 100%: the loop of arcs and radial lines with radii, the angle at the centre and the current arrows)
  idea: An arc of angle θ (radians) and radius R gives μ0Iθ/4πR at its centre, a straight part pointing at the centre gives zero; add arcs of the same sense of rotation, subtract arcs of opposite sense. | trap: Adding the two arc fields when the current goes round them in opposite senses (or the reverse); taking θ in degrees; giving the radial lines a field.
  variants: two semicircles of radii R1 and R2 joined into one loop (fields add or subtract by the figure); two arcs joined by two radial lines, angle 30° or 45° at the centre; two separate arc wires with different currents and radii: ratio of their fields at the common centre
  anchor: pyq-jm-2025-04-03-s1-phy-23 (medium, 2025, picture)
- **MCM07 Arc or circular turn joined to long straight wires: field at the centre** x2 (level 3-4, real E/M/H 0/4/1, n=5, 2019-26: 5, last 2026, imp 4.09, picture yes 100%: the long wire with its bend, arc or circular turn, the centre O and the current direction)
  idea: Break the wire into pieces: an arc gives μ0Iθ/4πR, a long straight piece that starts at the foot of the perpendicular (semi-infinite) gives μ0I/4πd, a piece along the line through the point gives zero; add with the right-hand-rule directions. | trap: Treating a semi-infinite piece as a full infinite wire (μ0I/2πd); dropping a straight piece that is not radial; adding the straight-wire field when it is opposite to the arc field.
  variants: hairpin: semicircle with two long parallel legs, μ0I(1+2/π)/4R; long wire with a three-quarter or full circular bend, field at the centre of the bend; two long wires at a right angle joined through a circular turn that they touch tangentially (hard); two bent shapes compared: ratio B1/B2 of the fields at the centres of their semicircles (2026)
  anchor: pyq-jm-2026-01-21-s2-q32 (medium, 2026, picture)

### Field of a straight wire: infinite, finite and semi-infinite
- **MCM08 Straight wire pieces: finite, semi-infinite and L-bent wires (sinα + sinβ rule)** (level 2-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2021, imp 0.537, picture yes 100%: the bent wires on the axes with the field point and the marked distances)
  idea: A straight piece at perpendicular distance d gives B = μ0I(sinα+sinβ)/4πd; from the foot of the perpendicular to infinity it is μ0I/4πd, on the wire's own line it is zero; do each arm of a bent wire separately and add with directions. | trap: Using the infinite-wire formula μ0I/2πd for a finite or semi-infinite arm; giving a field to the arm that points at the field point; wrong signs of the angles when the foot of the perpendicular lies outside the piece.
  variants: finite wire of length L, point on its perpendicular bisector; hard: two infinitely long wires each bent by 90°, find the current and its direction from the field at O; hard: two semi-infinite wires along the axes meeting at the origin, field at P(x, y)
  anchor: pyq-jm-2021-09-01-s2-q11 (hard, 2021, picture)
- **MCM40 One long straight wire: B = μ0I/2πr and its direction** (level 1-2, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: A long straight current gives B = μ0I/2πr in circles around the wire; direction by the right-hand thumb rule. | trap: Using μ0I/2r (loop) or μ0I/4πr; pointing the field along or towards the wire; reversing the direction on the other side of the wire.
  variants: field at a given distance, or the current from the field; ratio of fields at two distances; B versus r graph (1/r); direction of the field at a point north, south, above or below a wire carrying current east or north

### Superposition of fields from several wires and coils
- **MCM09a Two long parallel wires: net field at a point (add or subtract by direction)** x2 (level 2-4, real E/M/H 1/4/2, n=7, 2019-26: 7, last 2026, imp 4.861, picture yes 57%: the two wire cross-sections with current directions, the point P and the distances)
  idea: Each wire gives μ0I/2πd at the point, direction by the right-hand rule: between the wires the fields add for opposite currents and subtract for same-direction currents (outside it is the reverse); off the line joining them add as vectors. | trap: Subtracting when the fields are in the same direction (opposite currents, midpoint) or adding when they oppose; using the wire separation instead of the distance from each wire to the point.
  variants: midpoint between two wires, equal or unequal currents, same or opposite directions (easy to medium); ratio of the fields at two marked points A and C; point where the net field is zero; hard: point equidistant from both wires with the two lines at right angles: √(B1²+B2²); hard: net field at P, then the force on a charge moving through P (F = qv×B)
  anchor: pyq-jm-2025-01-22-s2-phy-25 (medium, 2025, picture)
- **MCM09b Two circular coils together: net field at the common centre or on the common axis** (level 2-3, real E/M/H 1/1/0, n=2, 2019-26: 2, last 2026, imp 1.89, picture yes 100%: the two loops with current arrows and the point O)
  idea: Find each coil's field at the point (centre formula μ0I/2R or axis formula) with its direction along that coil's axis, then add: perpendicular planes give √(B1²+B2²), coaxial or concentric coils add or subtract by the sense of the currents. | trap: Adding the fields of two coils in perpendicular planes directly (2B instead of √2 B); using the centre formula for a point on the axis between two coils; wrong direction when the currents have the same sense.
  variants: two identical loops in perpendicular planes with a common centre: √2 μ0I/2a (easy); two coaxial loops with currents I and 4I, point O midway on the axis: net field and its direction (2026, medium); two concentric coplanar coils with currents in opposite senses
  anchor: pyq-jm-2026-01-24-s2-q33 (medium, 2026, picture)
- **MCM10 Wide conductor (strip or semicircular shell) as many thin wires: integrate** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 0, last 2011, imp 0.035, picture no 0%)
  idea: Cut the conductor into thin long wires each carrying dI = I dθ/π (or I dx/w), write dB = μ0 dI/2πR for each and add only the components that do not cancel by symmetry: semicircular shell gives B = μ0I/π²R on its axis. | trap: Putting all the current at the centre of the section, or adding the magnitudes dB without taking components.
  variants: hard: infinitely long wire whose cross-section is a semicircular ring of radius R, field on its axis (AIEEE 2011, the only real question); flat strip of width w, field at a point in its plane
  anchor: jee-hostserver001-e34tGaWytOB3jjc1 (hard, 2011)

### Fields in current networks: current division and symmetry
- **MCM11 Current divides in a network: field from the branch currents** (level 2-4, real E/M/H 1/0/1, n=2, 2019-26: 2, last 2025, imp 1.328, picture yes 100%: the network or loop with the junction points and the branch resistances)
  idea: First find the current in each branch (parallel branches share current inversely as their resistance), then use B ∝ I for each part and add with directions; equal branches placed symmetrically cancel at the centre. | trap: Putting the full current in every branch; forgetting that the two branches send opposite fields at the centre, so only the difference survives.
  variants: identical solenoids joined in a series-parallel network: field in one from the field in another (easy); hard: square loop fed at opposite corners, arms ABC of resistance r and ADC of 2r, net field at the centre; ring or square fed at two points with a uniform wire: centre field is zero
  anchor: jee-hostserver001-vytOi1aoyfyBo1hwSq1kmkr3o48 (easy, 2021, picture)

## Ampere's circuital law, solenoid and force between currents

### Field of thick wires and cylinders using Ampere's law
- **MCM12 Ampere's law in a solid cylindrical wire: field inside and outside** x2 (level 1-3, real E/M/H 4/3/0, n=8, 2019-26: 7, last 2026, imp 4.776, picture depends 29%: the B versus r graph (as option pictures) only when the question asks for the graph; otherwise words)
  idea: Uniform current in a wire of radius a: the enclosed current goes as r², so B = μ0Ir/2πa² inside (rises linearly from zero on the axis), B = μ0I/2πr outside, greatest at the surface r = a. | trap: Using the outside formula inside the wire; saying the field is greatest on the axis or the same across the section; in a ratio, not noticing one point is inside and the other outside.
  variants: ratio of fields at a/2 and 2a (or a/3 and 2a); B versus r graph: straight line up to r = a, then falling as 1/r; two distances (one inside, one outside) where the field is half the maximum; statement question: where is the field minimum and maximum (2026); two wires of radii a < b with the same current: compare their graphs
  anchor: jee2025-jee_main_2025_2901_s1_q28 (medium, 2025)
- **MCM13 Hollow pipe and coaxial cable: only the enclosed current counts** (level 1-3, real E/M/H 1/1/0, n=4, 2019-26: 2, last 2024, imp 0.989, picture no 0%)
  idea: Ampere's law with the current actually enclosed: inside a thin-walled pipe nothing is enclosed so B = 0; in a coaxial cable use the inner current only between the conductors and the net (zero) current outside. | trap: Applying the solid-wire rule B ∝ r inside a hollow pipe; forgetting that equal and opposite currents make the field zero outside the cable.
  variants: thin-walled tube: field at any point inside is zero, outside μ0I/2πr; coaxial cable with equal opposite currents: where is B zero; coaxial cable: ratio of the field at x < a (inside the inner wire) to the field at a point between the conductors (medium)
  anchor: pyq-jm-2021-08-27-s2-q11 (medium, 2021)

### Ampere's circuital law: line integral and enclosed current
- **MCM14 Ampere's circuital law: ∮B·dl counts only the current threading the loop** (level 2-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2025, imp 1.0, picture yes 100%: the Amperian loops drawn with the currents or the rotating ring of charges)
  idea: ∮B·dl = μ0 I_enclosed with signs by the right-hand rule; it does not depend on the loop's shape or on currents outside it; moving charges count as I = Nq × (revolutions per second). | trap: Counting a current that does not pass through the loop (a ring lying wholly inside a coplanar loop threads it zero times); ignoring opposite signs of currents.
  variants: closed loop around several wires with currents in and out: value of the line integral; hard: N charges on a rotating ring; one Amperian loop links the ring (I = Nqω/2π), a bigger coplanar loop encloses none; difference of the enclosed currents
  anchor: pyq-jm-2025-01-24-s2-q40 (hard, 2025, picture)

### Solenoid and toroid: field inside and at the ends
- **MCM15 Long solenoid: B = μ0nI with turns per metre** (level 1-2, real E/M/H 5/0/0, n=6, 2019-26: 5, last 2025, imp 3.085, picture no 0%)
  idea: Inside a long solenoid B = μ0nI with n = N/L turns per metre (H = nI), uniform and independent of the radius; at an end it is half. | trap: Using total turns N in place of n, or turns per cm without converting to per metre; letting the solenoid radius enter the answer.
  variants: turns per cm and current given, find B; current doubled and turns per cm halved: new B; find the number of turns, the length or the current from the given B (radius is extra data); magnetic intensity H = nI given, find the current
  anchor: jee2025-jee_main_2025_2901_s2_q48 (easy, 2025)

### Force between parallel currents and the definition of the ampere
- **MCM16 Force between two long parallel wires; definition of the ampere** (level 1-2, real E/M/H 3/0/0, n=5, 2019-26: 3, last 2023, imp 1.343, picture no 0%)
  idea: F/l = μ0I1I2/2πd; currents in the same direction attract, opposite currents repel (so the turns of a current-carrying spring pull together). | trap: Getting attract and repel the wrong way round; using the full wire length when only a given length is asked; cm not changed to m.
  variants: force on a given length, or find the current or the separation from the force; one current doubled and reversed, distance changed: new force with sign; current-carrying spring contracts; definition of one ampere (2×10⁻⁷ N/m at 1 m)
  anchor: jee-hostserver001-1ldydajd8 (easy, 2023)
- **MCM17 Three parallel wires: net force on one wire, or where a third wire feels no force** (level 3-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2026, imp 1.46, picture yes 100%: the three parallel wires with currents, directions and spacings)
  idea: The force on a wire is the vector sum of the forces from each of the other wires, each μ0I1I2 l/2πd with attract/repel decided by the current directions; for zero net force the two must be equal and opposite, which fixes the position (between the wires or outside them). | trap: Assuming the balance point is always between the two wires (for opposite currents it is outside, nearer the smaller current); adding the two forces when they are opposite.
  variants: three wires P, Q, R in a row with given currents: force on 15 cm of the middle wire and its direction (2026); hard: position x of a third wire for zero net force, answer with both signs (between or outside)
  anchor: pyq-jm-2026-01-28-s1-q34 (medium, 2026, picture)
- **MCM39 Loop near a long straight wire: force on each side from the wire's own field** (level 3-4, real E/M/H 0/0/2, n=3, 2019-26: 2, last 2020, imp 0.494, picture yes 50%: the long wire and the loop with distances and both current directions)
  idea: The wire's field μ0I/2πr is different at each side of the loop, so find the force on each side separately: for a coplanar rectangle the near and far sides give F = μ0I1I2L/2π (1/d1 - 1/d2) and the other two cancel; a side lying along the field lines feels nothing; a small far-away loop feels F = M dB/dr ∝ a²/d². | trap: Saying the net force on a closed loop is zero as in a uniform field; using the field at the centre of the loop for every side; giving a force to an arc that runs along the wire's circular field lines.
  variants: square or rectangular loop in the plane of a long wire: net attraction or repulsion (JEE Main 2019); hard: small loop of radius a at distance d >> a: how the force depends on a and d; hard: loop of two arcs and two radial lines with a wire through the centre normal to the plane: which sides feel a force; hard: torque on a square loop about an axis due to a long wire parallel to that axis
  anchor: pyq-jm-2019-01-09-s1-phy-09 (hard, 2019, picture)

## Force on a moving charge and its motion in fields

### Magnetic force on a moving charge: size and direction
- **MCM18a Force on a moving charge: F = q v×B worked out in components, with direction** x2 (level 1-3, real E/M/H 2/4/0, n=7, 2019-26: 6, last 2026, imp 4.688, picture no 0%)
  idea: F = q(v×B), found from the cross product in components or from the right-hand rule and then reversed for a negative charge; with an electric field also present F = q(E + v×B). | trap: Sign slip in the cross product (i×k = -j); forgetting to reverse the direction for an electron; for a charge near a wire, not first finding the direction of the wire's field at that point.
  variants: v and B given as vectors: force vector or its magnitude as √α (easy to medium); force given, find an unknown component of v or B; electron along +x, B along -z: direction of the force and the path (statements); negative charge moving near a long current-carrying wire: which way does it move if the force is along the current; E and B both present and the net force given: find the velocity (2026, medium)
  anchor: pyq-jm-2026-04-02-s1-q48 (easy, 2026)
- **MCM18b Magnetic force is perpendicular to B: unknown component from a·B = 0** (level 2-3, real E/M/H 1/1/0, n=2, 2019-26: 2, last 2026, imp 1.66, picture no 0%)
  idea: The magnetic force, and so the acceleration, is perpendicular to both v and B; with B and the acceleration given in components, set a·B = 0 to get the unknown. | trap: Trying to compute a cross product without knowing v; setting the components proportional (a parallel to B) instead of the dot product zero.
  variants: B = 2i+3j, acceleration = αi-4j: find α; B = 3i+2j, acceleration = 4i-(x/2)j: find x (2026); same idea with v: F·v = 0
  anchor: pyq-jm-2026-04-05-s1-q49 (easy, 2026)
- **MCM19 Magnetic force does no work: speed and KE unchanged, only the electric field changes energy** x2 (level 1-3, real E/M/H 5/1/0, n=8, 2019-26: 6, last 2026, imp 3.267, picture no 0%)
  idea: F = qv×B is always perpendicular to v, so it does zero work and changes only the direction of the momentum; any change of kinetic energy comes from the electric field alone, W = q∫E·dr. | trap: Letting B change the speed or adding a 'work by B' term; saying momentum stays constant in a magnetic field (only its magnitude does).
  variants: statement or assertion-reason: electric force changes KE, magnetic force does not; work done by the magnetic field over a displacement or over one full circle is zero; Lorentz force formulas F = qE and F = q(v×B); E and B both given as vectors: total work in moving the charge between two points = qE·d; medium: space-varying E = E0e^(-λx) with a uniform B, change in KE from x = 0 to L (integrate qE dx, B gives nothing) (2026)
  anchor: jee-hostserver001-lv9s23vh (easy, 2024)
- **MCM20 Charge moving along the field: no magnetic force (electron on a solenoid's axis)** (level 1-2, real E/M/H 4/0/0, n=4, 2019-26: 4, last 2026, imp 3.402, picture no 0%)
  idea: F = qvB sinθ is zero when v is parallel or antiparallel to B, so the charge keeps a straight path with unchanged velocity; inside a solenoid the field is along the axis. | trap: Thinking the solenoid's field deflects, speeds up or slows down a charge moving along its axis; in an assertion-reason, missing that constant velocity in a magnetic field means v is along B.
  variants: electron projected along the axis of a current-carrying solenoid: which statements are true; assertion-reason: electron moves in a straight line with constant velocity in a uniform B; charged particle released from rest on the axis of a vertical solenoid: acceleration is g (2026)
  anchor: pyq-jm-2026-01-21-s1-q36 (easy, 2026)

### Circular motion in a perpendicular magnetic field: radius, period, frequency
- **MCM21a Radius of the circular path from speed, kinetic energy or accelerating voltage** (level 1-3, real E/M/H 2/3/0, n=5, 2019-26: 5, last 2025, imp 2.541, picture depends 20%: r versus kinetic energy curves as option pictures, only for the graph form)
  idea: r = mv/qB = √(2mK)/qB = (1/B)√(2mV/q); so r ∝ √K for one particle. | trap: Leaving the energy in eV or keV without converting to joule; using r ∝ K instead of √K; forgetting that a semicircle of 'radius 3 cm' still means r = 3 cm.
  variants: electron accelerated through V volts: radius in a given B; ion of mass number A with kinetic energy in keV: radius; accelerating voltage and radius given: find the mass; kinetic energy made 4 times: radius doubles (easy); graph of r against kinetic energy (parabola opening along the energy axis)
  anchor: pyq-jm-2022-06-29-s1-phy-09 (easy, 2022)
- **MCM21b Period and frequency of revolution: T = 2πm/qB, independent of speed and radius** (level 1-3, real E/M/H 1/1/0, n=4, 2019-26: 2, last 2025, imp 1.424, picture no 0%)
  idea: T = 2πm/qB and f = qB/2πm depend only on q/m and B, not on the speed, energy or radius; inside a solenoid use B = μ0nI. | trap: Bringing the given speed or kinetic energy into the period; using r = mv/qB and then 2πr/v with a wrong v.
  variants: the period is independent of which quantity (easy); time for one revolution in terms of m, q, B; frequency of an electron in the earth's field with its energy given as extra data; medium: electron circling inside a solenoid with a given period: find the turns per metre
  anchor: pyq-jm-2022-07-25-s2-phy-11 (easy, 2022)
- **MCM22 Compare particles in the same field: ratio of radii for equal KE, voltage, momentum or speed** x2 (level 1-3, real E/M/H 8/5/0, n=16, 2019-26: 13, last 2024, imp 5.193, picture no 0%)
  idea: Rewrite r = mv/qB with what the particles share: same KE gives r ∝ √m/q, same accelerating voltage r ∝ √(m/q), same momentum r ∝ 1/q, same speed r ∝ m/q; then put in the mass and charge of each particle (p: 1,1; d: 2,1; α: 4,2). | trap: Using the same-speed ratio when the kinetic energy or the voltage is the same; treating same KE and same voltage as one case (alpha has charge 2e); wrong mass or charge for deuteron and alpha.
  variants: same KE: proton, deuteron, alpha (1 : √2 : 1), or electron, proton, alpha in order; same accelerating voltage: proton and alpha, or two ions of equal charge (mass ratio from radii); same momentum: electron and proton have equal radii; same speed: alpha and proton 2 : 1; reverse form: radii ratio given, find the ratio of kinetic energies or of charges (medium); general ratio with different speeds and charges; same momentum: ratio of the forces and of the speeds; which ion bends more (statement form); in a 2-question test ask one equal-KE or equal-voltage form and one equal-momentum or equal-speed form
  anchor: pyq-jm-2024-04-09-s2-phy-14 (easy, 2024)
- **MCM24a Largest speed for which the particle does not reach a wall: compare the circle with the gap** (level 3-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2020, imp 0.524, picture depends 50%: the solenoid cross-section with the gun at the centre, or the screen and the field region)
  idea: The path is a circle of radius r = mv/qB touching the starting direction; the particle just misses a wall when the farthest reach of the circle equals the gap: r = d for a screen ahead, 2r = R for a particle shot radially from the axis of a solenoid. | trap: Using r = R when the particle starts from the axis (the farthest point is one diameter away, so 2r = R); forgetting B = μ0nI inside the solenoid.
  variants: medium: particle moving towards a large screen at distance d with B parallel to the screen: maximum speed not to hit; hard: electron gun on the axis of a solenoid shoots radially: maximum speed so that it does not hit the wall, eμ0nIR/2m
  anchor: jee-hostserver001-u58TQpoeoKjvwh0SYojgy2xukfrt30bu (medium, 2020)

### Charge crossing a region of magnetic field: deflection angle, time and exit point
- **MCM24b Charge crossing a field region or boundary: deflection angle, time inside and exit point** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2025, imp 1.0, picture yes 100%: the field region(s) with the boundary, the entry point and the entry direction)
  idea: Draw the arc of radius r = mv/qB inside the region: a slab of width d < r turns the particle by θ with sinθ = d/r in time θm/qB; a particle entering normally through a boundary of a wide region comes back after a semicircle, 2r away; with two regions the shifts 2r1 and 2r2 are in opposite senses. | trap: Using a full circle when only an arc lies inside; taking tanθ = d/r; adding the two semicircle diameters when they are in opposite senses (net shift is 2r1 - 2r2).
  variants: hard: two regions with fields B1 and B2 on either side of an interface: net displacement along the interface after one semicircle in each (2025); slab of width d: angle of deviation sinθ = d/r, and where it strikes a screen beyond (JEE Main 2019); time spent inside the field for a given deflection
  anchor: pyq-jm-2025-04-07-s1-phy-11 (hard, 2025, picture)

### Cyclotron: working, frequency and maximum energy
- **MCM25 Cyclotron: maximum energy and frequency** (level 1-2, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2022, imp 0.41, picture no 0%) OUT OF SYLLABUS: Cyclotron was dropped from the NTA JEE Main syllabus from 2024 (the unit now lists only force on a moving charge in uniform magnetic and electric fields); last asked 2022. Q098 (radius when KE is made 4 times) moved to MCM21a.
  idea: In a cyclotron the magnetic field only bends the path, with f = qB/2πm independent of speed; the largest kinetic energy at dee radius R is q²B²R²/2m. | trap: Saying the magnetic field increases the energy; using the dee diameter for R.
  variants: protons, B and dee radius given: kinetic energy in MeV

### Helical path of a charge moving at an angle to the field
- **MCM26 Helical path: pitch and radius from the velocity components along and across B** (level 1-4, real E/M/H 1/3/1, n=5, 2019-26: 5, last 2026, imp 2.798, picture depends 20%: a field region of length l with the particle entering at an angle, only when the region length is asked)
  idea: Resolve v: the component across B gives the circle r = mv⊥/qB, the component along B is unchanged and gives the pitch p = v∥T with T = 2πm/qB; distance along B in n revolutions is n times the pitch. | trap: Using the full speed for the radius or for the pitch (sin and cos swapped); taking the angle from the wrong direction.
  variants: easy: v has components along and across B, name the path; speed and 60° angle given: pitch; region of length l crossed in 10 revolutions: find l; kinetic energy in eV and angle given: pitch or radius; hard form: velocity and B given as vectors, mass in mg and charge with π: distance along B in 5 revolutions (2026)
  anchor: jee-hostserver001-1lh31li4v (medium, 2023)

### Charge in combined electric and magnetic fields: balance and velocity selector
- **MCM27 Crossed E and B with no deflection: v = E/B (velocity selector)** x2 (level 1-3, real E/M/H 0/5/0, n=8, 2019-26: 5, last 2025, imp 2.676, picture no 0%)
  idea: The charge goes straight when qE = qvB with the two forces opposite, so v = E/B with v along E×B, whatever the charge or mass; if E is then switched off the same particle circles with r = mv/qB = mE/qB². | trap: Choosing a field direction that makes the two forces add instead of cancel; forgetting that the speed must first be found from the kinetic energy; letting charge or mass enter v = E/B.
  variants: find the speed, E or B for undeflected motion; direction of B (or E) for an electron moving along +x with E along +y; E and B given as vectors: find E = -v×B; speed from the kinetic energy in eV, then E = vB; undeflected in crossed fields, then E switched off: circle of given radius, find E or the mass (asked 2019, 2025)
  anchor: jee2025-jee_main_2025_2201_s2_q46 (medium, 2025)

### Path of a charge in crossed or parallel electric and magnetic fields
- **MCM28 E parallel to B: speed changes along the field while B only turns the sideways velocity** (level 2-4, real E/M/H 0/0/1, n=2, 2019-26: 1, last 2020, imp 0.271, picture no 0%)
  idea: With E and B along the same line the electric force changes only the velocity component along the field (a = qE/m) and the magnetic force only rotates the perpendicular component without changing its size; if v is along the fields there is no magnetic force at all. | trap: Saying B stops or changes the acceleration; forgetting that the perpendicular speed stays v0, so 'speed doubles' means v∥ = √3 v0, not v0.
  variants: electron projected along parallel E and B: it slows down on a straight line (easy); hard: v0 perpendicular to E and B, time after which the speed doubles (t = √3 mv0/qE0); path is a helix of increasing pitch
  anchor: jee-hostserver001-VPKVoc6rAwW1VD5guH7k9k2k5f5pv7d (hard, 2020)

## Magnetic force on a current-carrying conductor

### Force on a straight current-carrying conductor in a uniform field
- **MCM29 Force on a straight current-carrying wire: F = BIl sinθ** (level 1-3, real E/M/H 1/3/0, n=4, 2019-26: 4, last 2025, imp 2.562, picture depends 25%: the triangular loop with the field direction, when the angle must be read from the figure)
  idea: F = I l×B, size BIl sinθ with θ the angle between the wire and B and l the length inside the field; applies to any one straight side of a loop. | trap: Dropping sinθ or using the angle with the normal; for one side of a triangle, using the wrong side length or the angle of another side; using the whole wire when only part is in the field.
  variants: wire perpendicular to B: force in mN (easy); one side of a triangular loop in a uniform field: force on that side (sinθ from the triangle, e.g. 12/13); long wire lying south-east to north-west in the earth's horizontal field: force per metre
  anchor: jee-hostserver001-m9fnurpn (easy, 2025)
- **MCM30 Bent wire or closed loop in a uniform field: join the ends; a closed loop feels no net force** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2021, imp 0.328, picture depends 0%: the bent wire with its two end points and the field direction, when the shape is not a plain semicircle)
  idea: In a uniform field the force on a wire of any shape equals the force on the straight wire joining its two ends, F = I (L_ends × B); for a closed loop this is zero, and the outward pull on every element makes a flexible loop open into a circle with its plane normal to the field. | trap: Using the full curved length (πR for a semicircle instead of 2R); giving a net force to a closed loop in a uniform field; saying the flexible loop collapses or stays as it is.
  variants: semicircular or L-shaped or zigzag wire: force = BI × (straight distance between the ends); closed loop of any shape in a uniform field: net force zero; flexible loop of irregular shape in a field: becomes a circle with its plane normal to B (2021, the only Bhokal question)
  anchor: jee-hostserver001-ATIiDeCu8dxdAfjFxA1kmkrlf0y (medium, 2021)

### Force on bent, curved and closed wires in a uniform field
- **MCM31 Wire or loop in a field that changes with position: the side forces no longer cancel** (level 3-4, real E/M/H 0/0/2, n=3, 2019-26: 2, last 2024, imp 1.349, picture yes 50%: the square loop with its edges on the axes and the field direction)
  idea: When B depends on x, the two sides of a loop at different x feel different fields, so F_net = I l [B(x2) - B(x1)] (the other pair cancels); for a wire moved through such a field the work is ∫BIl dx and power = work/time. | trap: Saying the net force on a closed loop is zero as in a uniform field; using one value of B for the whole move instead of integrating.
  variants: hard: square loop in B = B0(1+4x) k: net force (numerical); hard: loop in B = 0.2(1+2x) k with a figure; hard: conductor moved at constant speed through B = B0e^(-0.2x): power needed (AIEEE-JEE 2014)
  anchor: pyq-jm-2024-04-04-s1-phy-23 (hard, 2024, picture)

### Equilibrium and motion of a conductor under magnetic force
- **MCM32 Conductor held in balance by the magnetic force** (level 3-4, real E/M/H 0/2/1, n=3, 2019-26: 3, last 2024, imp 1.562, picture yes 67%: the rod on the incline or the hanging loop with the shaded field region)
  idea: Set the magnetic force BIl (or its component) equal to the weight or its component: rod on a smooth incline BIl cosθ = mg sinθ for a vertical field; hanging wire BIl = mg with I = V/R and l, m from resistivity or linear density. | trap: Balancing against the wrong component on the incline; using the full loop instead of the one side inside the field; not finding the length from R = ρl/A first.
  variants: hard: rod of given linear density on a 45° smooth incline, minimum current to stay at rest; loop hanging with one side in the field supports a mass: voltage needed; wire of given resistance, resistivity, area and mass floating in mid air: B; two long wires hung by threads repel and settle at an angle θ (JEE Main 2015), or a wire floating above another (JEE Main 2014): μ0I²/2πd per metre balances the weight
  anchor: jee-hostserver001-1ldr0sqbd (medium, 2023, picture)

## Magnetic dipole and torque on a current loop

### Magnetic moment of a current loop and of revolving charges
- **MCM33a Magnetic moment of a flat coil: M = NIA with the area from the shape or the wire length** (level 1-4, real E/M/H 2/1/1, n=4, 2019-26: 4, last 2023, imp 1.459, picture no 0%)
  idea: M = NIA; for a wire of fixed length the side or radius, and so the area and the number of turns, come from the length (circle from length L: M = IL²/4π). | trap: Using the wire length as the radius; forgetting that winding the same wire with a different side changes the number of turns; wrong area of a triangle.
  variants: wire of given length bent into one circle: M (easy numerical); two coils of different radii: condition for equal moments; square loop reshaped into a circle with the same current: new moment 4m/π; hard: wire of length 24a wound as a triangular coil of side a and then as a square coil of side a (turns 8 and 6): ratio of moments
  anchor: jee-hostserver001-R1fpR3Et0NXNzqMI3k3rsa0w2w9jwziets2 (medium, 2019)
- **MCM33b Net magnetic moment of joined or concentric loops: add the moments as vectors** (level 3-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2022, imp 0.672, picture yes 100%: the bent wire or the two loops with the current arrows)
  idea: Each flat part has its own moment IA along its normal by the right-hand rule; coplanar loops with opposite current sense subtract, loops in perpendicular planes add at right angles. | trap: Adding the areas of two loops whose currents go round in opposite senses; adding the moments of two perpendicular faces directly instead of as vectors.
  variants: two concentric loops in the XY plane with currents in opposite senses: net moment (medium); hard: wire bent into two rectangles in perpendicular planes (ABCDEFA): magnitude √2 Iab and direction of the net moment
  anchor: pyq-jm-2022-07-26-s2-phy-16 (medium, 2022, picture)
- **MCM34 Magnetic moment of a revolving or rotating charge (M = qωr²/2 = qL/2m)** (level 1-4, real E/M/H 1/0/1, n=3, 2019-26: 2, last 2022, imp 0.84, picture no 0%)
  idea: A charge q going round a circle is a current q/T, so M = IA = qvr/2 = qωr²/2, which is (q/2m) times its angular momentum; a charge circling in a field B has M = mv²/2B directed opposite to B. | trap: Using qωr² without the half; taking the moment of a particle circling in B along B (it is opposite); mixing the ring result with a disc.
  variants: charged ring rotated about its axis: M = qωr²/2 (easy); orbital moment of an electron in terms of L: eL/2m (easy); hard: particle of mass m, speed v circling in B: its moment as a vector, -mv²B/2B²
  anchor: pyq-jm-2022-07-25-s1-phy-19 (easy, 2022)

### Torque on a current loop in a uniform field
- **MCM35 Torque on a current loop in a uniform field: τ = M × B = NIAB sinθ** x2 (level 1-4, real E/M/H 3/3/1, n=7, 2019-26: 7, last 2026, imp 4.149, picture no 0%)
  idea: τ = M×B with M = NIA along the normal of the coil (right-hand rule with the current); size NIAB sinθ where θ is the angle between the normal (axis) and B, largest when the plane is parallel to B. | trap: Using the angle between the plane and B as θ; taking M in the plane of the coil; wrong sign of the cross product for clockwise current.
  variants: coil held in the XZ or YZ plane with B along an axis: torque as a vector; circular coil whose axis makes 30° with B: torque (numerical); triangular coil in a vertical plane between pole pieces; coil parallel to the field: find B from the torque; hard form: unit normal and B both given as vectors, torque = IA n×B (2026); coil kept in balance against a weight or a restoring torque
  anchor: jee-hostserver001-jaoe38c1lsd5orfk (medium, 2024)

### Rotation and oscillation of a magnet or loop in a field
- **MCM36 Small oscillations of a current loop in a field: T = 2π√(I_moment/MB)** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2020, imp 0.262, picture no 0%)
  idea: Displaced by a small angle from the stable position the loop feels a restoring torque -MBθ, so it does angular SHM with T = 2π√(I_inertia/MB), where M = current × area and I_inertia is about the axis of rotation (ring about a diameter: ma²/2). | trap: Using the moment of inertia about the ring's axis (ma²) instead of about a diameter; confusing the current I with the moment of inertia.
  variants: hard: small circular loop of mass m, radius a, current I, plane normal to B: period of small oscillations = √(2πm/IB); coil or magnet with given moment of inertia and magnetic moment: frequency
  anchor: jee-hostserver001-TsixCqbp2jAzncJxD07k9k2k5l2kg1k (hard, 2020)

### Potential energy and work done in turning a magnetic dipole
- **MCM37 Potential energy of a magnetic dipole and work to turn it: U = -MB cosθ** (level 1-4, real E/M/H 1/1/1, n=3, 2019-26: 3, last 2024, imp 1.542, picture no 0%)
  idea: U = -M·B, so the work to turn the coil from θ1 to θ2 is MB(cosθ1 - cosθ2) with θ between the moment (normal) and B; a coil set free converts this into rotational energy, ½Iω² = MB(cosθ2 - cosθ1). | trap: Taking θ from the plane of the coil; sign error between stable (θ = 0) and unstable (θ = 180°) positions; forgetting N in M = NIA.
  variants: work to turn a coil through 90° or 180° from the stable position; energy difference between the stable and unstable positions; hard: coil with given moment of inertia released with M perpendicular to B: angular speed after turning 60° (energy conservation)
  anchor: jee-hostserver001-lvb29fxq (medium, 2024)

## Galvanometer, ammeter and voltmeter

### Moving coil galvanometer: working and sensitivity
- **MCM38a Moving coil galvanometer: deflection from NIAB = kθ** (level 1-3, real E/M/H 3/1/0, n=4, 2019-26: 4, last 2024, imp 2.002, picture no 0%)
  idea: With a radial field the torque NIAB is balanced by the spring torque kθ, so θ = NIAB/k and the deflection is proportional to the current. | trap: Leaving the deflection in degrees where radians are needed; area in cm² not changed to m²; putting a sinθ in the radial-field torque.
  variants: current for another deflection (θ ∝ I), degrees and radians mixed; turns, area, torsion constant, current and deflection given: find B; find the torsion constant or the deflection; why the field is made radial (linear scale)
  anchor: jee-hostserver001-lsanefm9 (easy, 2024)
- **MCM38b Galvanometer sensitivity: current sensitivity NAB/k and voltage sensitivity NAB/kR** (level 2-3, real E/M/H 0/2/0, n=2, 2019-26: 2, last 2025, imp 2.0, picture no 0%)
  idea: Current sensitivity θ/I = NAB/k; voltage sensitivity θ/V = NAB/kR. Doubling the turns doubles the current sensitivity but also doubles R, so the voltage sensitivity does not change. | trap: Saying the voltage sensitivity doubles when N is doubled; leaving the coil resistance out of the voltage sensitivity.
  variants: statement set on the galvanometer: dimensions of the torsion constant, effect of doubling N, shunt for an ammeter; two coils with given R, N, A, B and the same spring: ratio of voltage sensitivities; percentage change of sensitivity when N or R is changed
  anchor: jee2025-jee_main_2025_2301_s1_q40 (medium, 2025)

## Ranked by importance

1. MCM22 Compare particles in the same field: ratio of radii for equal KE, voltage, momentum or speed (5.193)
2. MCM09a Two long parallel wires: net field at a point (add or subtract by direction) (4.861)
3. MCM12 Ampere's law in a solid cylindrical wire: field inside and outside (4.776)
4. MCM18a Force on a moving charge: F = q v×B worked out in components, with direction (4.688)
5. MCM05 Regular polygon loop (triangle, square, hexagon): field at the centre (4.605)
6. MCM02b Circular coil: field on the axis and its ratio to the centre field (4.244)
7. MCM35 Torque on a current loop in a uniform field: τ = M × B = NIAB sinθ (4.149)
8. MCM07 Arc or circular turn joined to long straight wires: field at the centre (4.09)
9. MCM20 Charge moving along the field: no magnetic force (electron on a solenoid's axis) (3.402)
10. MCM19 Magnetic force does no work: speed and KE unchanged, only the electric field changes energy (3.267)
11. MCM15 Long solenoid: B = μ0nI with turns per metre (3.085)
12. MCM26 Helical path: pitch and radius from the velocity components along and across B (2.798)
13. MCM27 Crossed E and B with no deflection: v = E/B (velocity selector) (2.676)
14. MCM29 Force on a straight current-carrying wire: F = BIl sinθ (2.562)
15. MCM21a Radius of the circular path from speed, kinetic energy or accelerating voltage (2.541)
16. MCM06 Loop made of arcs and radial lines: field at the common centre (2.112)
17. MCM38a Moving coil galvanometer: deflection from NIAB = kθ (2.002)
18. MCM38b Galvanometer sensitivity: current sensitivity NAB/k and voltage sensitivity NAB/kR (2.0)
19. MCM04 Flat spiral coil: add ring by ring over the radius (centre field or magnetic moment) (1.987)
20. MCM09b Two circular coils together: net field at the common centre or on the common axis (1.89)
21. MCM18b Magnetic force is perpendicular to B: unknown component from a·B = 0 (1.66)
22. MCM32 Conductor held in balance by the magnetic force (1.562)
23. MCM37 Potential energy of a magnetic dipole and work to turn it: U = -MB cosθ (1.542)
24. MCM17 Three parallel wires: net force on one wire, or where a third wire feels no force (1.46)
25. MCM33a Magnetic moment of a flat coil: M = NIA with the area from the shape or the wire length (1.459)
26. MCM21b Period and frequency of revolution: T = 2πm/qB, independent of speed and radius (1.424)
27. MCM31 Wire or loop in a field that changes with position: the side forces no longer cancel (1.349)
28. MCM16 Force between two long parallel wires; definition of the ampere (1.343)
29. MCM11 Current divides in a network: field from the branch currents (1.328)
30. MCM03 Same wire rewound: turns, radius and centre field change together (1.306)
31. MCM14 Ampere's circuital law: ∮B·dl counts only the current threading the loop (1.0)
32. MCM24b Charge crossing a field region or boundary: deflection angle, time inside and exit point (1.0)
33. MCM13 Hollow pipe and coaxial cable: only the enclosed current counts (0.989)
34. MCM34 Magnetic moment of a revolving or rotating charge (M = qωr²/2 = qL/2m) (0.84)
35. MCM02a Circular coil: field at the centre, B = μ0NI/2R (0.824)
36. MCM01 Revolving charge as a current: field at the centre of its orbit (0.722)
37. MCM33b Net magnetic moment of joined or concentric loops: add the moments as vectors (0.672)
38. MCM08 Straight wire pieces: finite, semi-infinite and L-bent wires (sinα + sinβ rule) (0.537)
39. MCM24a Largest speed for which the particle does not reach a wall: compare the circle with the gap (0.524)
40. MCM39 Loop near a long straight wire: force on each side from the wire's own field (0.494)
41. MCM30 Bent wire or closed loop in a uniform field: join the ends; a closed loop feels no net force (0.328)
42. MCM28 E parallel to B: speed changes along the field while B only turns the sideways velocity (0.271)
43. MCM36 Small oscillations of a current loop in a field: T = 2π√(I_moment/MB) (0.262)
44. MCM10 Wide conductor (strip or semicircular shell) as many thin wires: integrate (0.035)
45. MCM40 One long straight wire: B = μ0I/2πr and its direction (0)
46. MCM41 Biot-Savart law for a small current element: dB = μ0 I dl sinθ/4πr² (0)
