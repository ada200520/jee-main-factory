# Motion in a Plane (Physics): type map, 50 types

Real JEE Main 2019-26: 137 questions, easy/medium/hard 41/45/14 %, pictures 8%. Anchors (47 types): 40/45/15 %. In scope 49 types, 6 asked twice -> 55 questions if every type is asked; pictures: yes 3 types, depends 2.

Reviewer verdict: major fixes. Merged MAP04 into MAP02 and MAP23 into MAP18 (45 +/- alpha pairs are complementary angles). Split MAP01 (component form), MAP05 (figure components vs polygon symmetry), MAP29 (opposite point vs general heading), MAP46 (a_t = a_c integration vs power). Moved 13 questions to their deciding idea: ratio questions into MAP14, Q004/Q033 into MAP34 (equal horizontal velocity), Q131/Q142 into MAP15 (time symmetry), Q082 into MAP20. Added MAP47 (net acceleration, circular) and MAP48 (range of resultant), no Bhokal question. MAP13 dimensions is out of scope (Units and Measurements mis-tag): that is the 1 REAL GAP. Unsure: projectile on an incline not added (not NCERT); MAP38 rolling and MAP45 angular acceleration overlap Rotational Motion; a teacher should check MAP47/MAP48 frequency.

Level = band 1-4 by the level rule; real E/M/H = Bhokal difficulty of the type's real questions (easy 1-2, medium 3, hard 4-5). Picture: yes = draw it; depends = only when the set-up must be seen; no = words. x2 = ask twice in a chapter test.

## Vectors: representation, addition and resolution

### Resolution of a vector into components
- **MAP01a Resolution by an angle from a stated axis** (level 1-2, real E/M/H 1/1/0, n=2, 2019-26: 2, last 2023, imp 0.722, picture no 0%)
  idea: The component along an axis is R cos(angle with that axis) and the other is R sin of it; first read which axis the angle is measured from | trap: Using cos for the x-component when the angle is given from the y-axis
  variants: angle given from the y-axis, one component given -> the other; sound of a plane heard from an angle while the plane is overhead: v_plane = v_sound cos(angle)
  anchor: jee-hostserver001-lgnyee6z (easy, 2023)
- **MAP01b Vector in component form: magnitude, unit vector, add or subtract** (level 1, real E/M/H 2/0/0, n=2, 2019-26: 2, last 2024, imp 1.152, picture no 0%)
  idea: Work with i, j, k components: |A| = sqrt(Ax^2 + Ay^2 + Az^2), unit vector = A/|A|, a vector of magnitude m along B is m times the unit vector of B, and sums or differences go component by component | trap: Not normalising B before scaling, or subtracting in the wrong order (B - A vs A - B)
  variants: vector with the magnitude of A along B -> its components; B - A given -> |B|; unit vector along the displacement between two points
  anchor: jee-hostserver001-1lsg77p5k (easy, 2024)

### Resultant of two vectors by triangle and parallelogram law
- **MAP02 Resultant of two vectors: magnitude and direction** (level 1-2, real E/M/H 3/2/0, n=5, 2019-26: 5, last 2024, imp 2.529, picture no 0%)
  idea: R^2 = A^2 + B^2 + 2AB cos(theta) with tan(alpha) = B sin(theta)/(A + B cos(theta)); for equal magnitudes |A+B| = 2A cos(theta/2) and |A-B| = 2A sin(theta/2) | trap: Using +2AB cos(theta) for |A-B|, or measuring the resultant's angle from the wrong vector
  variants: perpendicular forces A and A/2 -> resultant; equal magnitudes: half-angle forms, |A-B| = |A+B| tan(theta/2); resultant of (2Q+2P) and (2Q-2P) and its angle with Q; statement on the resultant of (P+Q) and (P-Q) at two angles
  anchor: jee-hostserver001-jaoe38c1lsd5t0u4 (easy, 2024)

### Vector subtraction and special conditions on sum and difference
- **MAP03 Condition on |A+B|, |A-B| or the resultant gives the angle** x2 (level 2-3, real E/M/H 0/7/0, n=7, 2019-26: 7, last 2024, imp 3.077, picture no 0%)
  idea: Write the given condition (|A+B| = n|A-B|, resultant perpendicular to A, resultant equal to one force, doubling one force doubles R) with R^2 = A^2 + B^2 +/- 2AB cos(theta) and solve for cos(theta) | trap: Using +2AB cos(theta) for |A-B|, or reading 'resultant perpendicular to A' as theta = 90 degrees instead of A + B cos(theta) = 0
  variants: equal magnitudes, |A+B| = n|A-B| (or |A-B| = n|A+B|); resultant perpendicular to A with |R| = B/2; |a+b| = sqrt2 |a-b| with cos(theta) given -> ratio of magnitudes; one force three times the other, resultant equals the larger -> angle; doubling one force doubles the resultant -> angle
  anchor: jee-hostserver001-luxwe02b (medium, 2024)

### Resultant of three or more vectors and zero resultant
- **MAP05a Resultant of vectors drawn in a figure: add components** (level 1-4, real E/M/H 1/2/1, n=4, 2019-26: 4, last 2024, imp 1.623, picture yes 100%: the vectors drawn from one point with their magnitudes and angles to the axes)
  idea: Resolve each drawn vector along x and y using its marked angle, add the components, then R = sqrt(Rx^2 + Ry^2) and tan(alpha) = Ry/Rx | trap: Taking an angle from the wrong axis, or dropping the sign of a component in another quadrant
  variants: three equal vectors at marked angles -> |R|; five forces drawn -> resultant vector; direction of OA + OB - OC with the x-axis; hard: angle between A and A - B from a figure
  anchor: jee-hostserver001-1ktdys8df (medium, 2021, picture)
- **MAP05b Polygon law and symmetry in a regular figure** (level 2-3, real E/M/H 0/2/0, n=2, 2019-26: 2, last 2021, imp 0.655, picture yes 100%: the regular polygon or semicircle with the chord vectors drawn)
  idea: Use head-to-tail closure and symmetry: vectors from the centre to the vertices of a regular polygon add to zero, so sums like AB + AC + ... reduce to a multiple of AO | trap: Adding chord lengths as numbers, or missing the AO term in each vector
  variants: octagon: AB + AC + ... + AH given AO; points on a semicircular arc: AB + AC + AD in terms of AO; regular hexagon: sum of the vectors from one vertex
  anchor: jee-hostserver001-coJDE6JjSbzPsbQVPC1klryjdga (medium, 2021, picture)
- **MAP48 Range of the resultant and forces that can balance** (level 1-2, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: The resultant of A and B lies between |A - B| and A + B; three forces can add to zero only if each is at most the sum of the other two (they close a triangle) | trap: Allowing a resultant above A + B or below |A - B|, or forgetting the equality cases (parallel, antiparallel)
  variants: which value cannot be the resultant of two given forces; which set of three forces can be in equilibrium; maximum and minimum resultant given -> the two magnitudes

## Dot product and cross product

### Dot product: angle, perpendicularity, projection and work
- **MAP06 Dot product: angle, perpendicularity, projection** x2 (level 1-4, real E/M/H 4/2/1, n=7, 2019-26: 7, last 2025, imp 4.171, picture no 0%)
  idea: A.B = AB cos(theta) = AxBx + AyBy + AzBz: zero means perpendicular, cos(theta) = A.B/(AB), the component of A along B is A.B/|B| and the vector projection is (A.B/|B|^2) B | trap: Dividing by |A| instead of |B|, or giving the scalar component when the vector projection is asked
  variants: vector projection of A on B; magnitude of the component of A along B; projection zero -> unknown component; perpendicular vectors -> unknown m; perpendicular plus a linear condition -> ratio a:b; angle between two vectors from components; hard: equal magnitudes and perpendicular together -> two equations in two unknowns
  anchor: jee2025-jee_main_2025_2301_s1_q50 (medium, 2025)

### Cross product: magnitude, direction and area
- **MAP07 Cross product properties: anticommutative, zero for parallel vectors** (level 1, real E/M/H 2/0/0, n=3, 2019-26: 2, last 2022, imp 0.745, picture no 0%)
  idea: A x B = -(B x A), so A x B = B x A only when A x B = 0, i.e. the vectors are parallel or antiparallel (theta = 0 or 180 degrees); A x A = 0 for every vector | trap: Answering 90 degrees, or missing 180 degrees when the answer range is 0-360 degrees
  variants: angle when A x B = B x A; value of theta in (0, 360) degrees; which statement is true for A x A or A.A of a constant-magnitude vector
  anchor: jee-hostserver001-1l5ak67ib (easy, 2022)
- **MAP08 Cross product by determinant: perpendicular unit vector and area** (level 1-2, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2023, imp 0.512, picture no 0%)
  idea: Evaluate A x B as a determinant; it is perpendicular to both, |A x B| = AB sin(theta) = area of the parallelogram on A and B, and the unit normal is (A x B)/|A x B| | trap: Forgetting to divide by |A x B|, or reversing the order and so the sign
  variants: unit vector along P x Q; unit vector perpendicular to two given vectors; area of a parallelogram or triangle (half of |A x B|)
  anchor: jee-hostserver001-1ldui6nio (medium, 2023)

### Dot and cross product together, triple product and coplanar vectors
- **MAP09 Dot and cross product in one question** (level 2-3, real E/M/H 0/3/0, n=3, 2019-26: 3, last 2024, imp 1.295, picture no 0%)
  idea: Use both products together: A.B = |A x B| gives tan(theta) = 1 (45 degrees); the normal to the plane of A and B is A x B; A.(B x C) = 0 means A, B, C are coplanar | trap: Taking A.B = |A x B| as perpendicular, or a sign slip in the determinant of B x C
  variants: A.B = |A x B| -> |A - B|; A.(B x C) = 0 -> unknown x; new directions normal to the planes of A,B and A,C -> angle between them
  anchor: jee-hostserver001-lvc57cvn (medium, 2024)

## Kinematics in a plane

### Motion with constant acceleration in a plane
- **MAP10 Constant acceleration in a plane** (level 1-2, real E/M/H 2/1/0, n=4, 2019-26: 3, last 2024, imp 1.187, picture no 0%)
  idea: Apply v = u + at and s = ut + at^2/2 separately along x and y; the two directions share only the time t | trap: Adding the magnitudes of u and a instead of working component by component
  variants: speed after t from u and a vectors; x-coordinate when y reaches a value; time and y when x reaches a value; speed when the x-coordinate is given; projectile with a constant horizontal wind acceleration
  anchor: jee-hostserver001-ZxjUBxMWqDW8EEUc0z7k9k2k5l8xvqh (easy, 2020)

### Velocity and acceleration vectors from position as a function of time
- **MAP11 Velocity and acceleration from position vector** x2 (level 1-2, real E/M/H 4/2/0, n=6, 2019-26: 6, last 2025, imp 2.849, picture no 0%)
  idea: Differentiate the position vector component by component (v = dr/dt, a = dv/dt); speed is |v| and the direction is the angle of v with the stated axis | trap: Differentiating the magnitude |r| instead of the components, or measuring the angle from the wrong axis
  variants: x = a cos(wt), y = a sin(wt), z = awt -> speed; r = cos(wt) i + sin(wt) j: v perpendicular to r, a antiparallel to r; direction of v at t = 2 s from v(t); acceleration at t = 1 s from x(t), y(t); magnitude and direction of v at t from r(t); reverse: integrate a(t) or v(t) with the initial condition
  anchor: jee-hostserver001-jaoe38c1lsc2sfsy (easy, 2024)

### Equation of the path of a particle
- **MAP12 Equation of path of motion** (level 2, real E/M/H 0/1/0, n=2, 2019-26: 1, last 2024, imp 0.668, picture no 0%)
  idea: Eliminate t between x(t) and y(t), or write dy/dx = vy/vx and integrate, to get the path; a constant acceleration not parallel to the initial velocity gives a parabola | trap: Calling the motion straight-line just because the acceleration is constant
  variants: v = k(y i + x j) -> y^2 - x^2 = constant; x = 2 + 4t, y = 3t + 8t^2 -> nature of the motion; x(t), y(t) given -> equation of the path
  anchor: jee-hostserver001-lv0vxm48 (medium, 2024)

## Units and dimensions used in kinematics

### Dimensional analysis: checking and deriving relations
- **MAP13 Dimensional analysis of kinematic quantities** (level 2, real E/M/H 0/2/0, n=2, 2019-26: 2, last 2026, imp 2.25, picture no 0%) OUT OF SYLLABUS: Dimensional analysis belongs to Units and Measurements (Bhokal tag 'Units and dimensions used in kinematics'); Q136 and the 2026 Q146 (potential energy V = A sqrt(x)/(x + B)) test no motion-in-a-plane idea
  idea: Every term of a sum has the same dimension, so find each constant's dimension from that | trap: Not recognising that sin t needs dimensionless argument
  variants: x=A sin t + B cos^2 t + C t^2 + D

## Projectile motion

### Projectile from the ground: time of flight, maximum height and range
- **MAP14 Ground projectile: T, H, R by formula, scaling and ratios** x2 (level 1-4, real E/M/H 7/1/1, n=9, 2019-26: 9, last 2026, imp 5.803, picture no 11%: only the graph-choice form: sketches of H (or R) against the angle of projection as options)
  idea: With ux = u cos(theta) and uy = u sin(theta) use T = 2u sin(theta)/g, H = u^2 sin^2(theta)/2g, R = u^2 sin(2 theta)/g; compare two cases by dividing the formulas (H and R scale as u^2) | trap: Angle given from the vertical (swap sin and cos), or using sin(theta) instead of sin(2 theta) in R
  variants: H and time to the top for given u and theta; new H when the speed is halved; range at 15 degrees given -> range at 45 degrees; ratio of ranges or heights of two projectiles at given angles and speeds; angle measured from the vertical: H against the angle (graph options); average velocity from launch to the top; hard: speed taken from uniform circular motion (v = 2 pi R/T) with H = 4R -> angle
  anchor: pyq-jm-2025-04-03-s1-phy-09 (medium, 2025, picture)
- **MAP15 Time to the top and symmetry of the vertical motion** (level 2-4, real E/M/H 0/3/1, n=4, 2019-26: 4, last 2026, imp 3.172, picture no 0%)
  idea: Time to the top is u sin(theta)/g; the vertical motion is symmetric about it, so two times at the same height add to T and the last second before the top mirrors the first second of fall (g/2) | trap: Averaging the two times as the time of flight, or forgetting that the last second before the top covers only g/2
  variants: same height at 3 s and 5 s -> speed of projection; inclination zero after t s -> theta in terms of R and t; height in the first second vs the last second before the top; top at 2 s, lands on a roof at 3 s -> roof height; hard: R and t given symbolically -> theta
  anchor: pyq-jm-2026-01-24-s1-q26 (medium, 2026)

### Maximum range, complementary angles and relation between range and height
- **MAP16 Maximum range and greatest height with the same speed** (level 1-2, real E/M/H 4/0/0, n=6, 2019-26: 4, last 2026, imp 2.763, picture no 0%)
  idea: With the same throwing speed, R_max = u^2/g at 45 degrees and the greatest height (thrown straight up) is u^2/2g, so R_max = 2 H_max; the wetted area of a fountain is pi R_max^2 | trap: Using the height at 45 degrees (u^2/4g) as the greatest height a person can throw
  variants: greatest height from the maximum range; maximum range from the greatest height; area wetted by a fountain; assertion: 45 degrees gives maximum range because sin(2 theta) = 1; farthest reach of bullets fired in all directions -> speed
  anchor: pyq-jm-2026-04-04-s2-q47 (easy, 2026)
- **MAP17 Range-height relation fixes the angle** (level 1-2, real E/M/H 2/1/0, n=3, 2019-26: 3, last 2025, imp 2.05, picture no 0%)
  idea: Set R = k H to get tan theta = 4/k | trap: Using sin2 and sin^2 identities wrongly
  variants: R=H; R=3H find the range; same range and height angle
  anchor: jee-hostserver001-lv3vec4o (easy, 2024)
- **MAP18 Same range at the same speed: complementary angles** x2 (level 1-4, real E/M/H 1/5/1, n=8, 2019-26: 7, last 2026, imp 4.716, picture no 0%)
  idea: At the same speed equal range needs theta and 90 - theta (or 45 +/- alpha); then H1/H2 = tan^2(theta), T1/T2 = tan(theta), H1 + H2 = u^2/2g, R = 4 sqrt(H1 H2) and T1 T2 = 2R/g | trap: Assuming equal heights or equal times because the ranges are equal
  variants: T1 T2 = 2R/g: R from the two times of flight; one angle 60 degrees -> sum of the two heights; 42 vs 48 degrees: compare R and H; 45 +/- alpha: ratio of heights or of times of flight; R^2 = 16 h1 h2; hard: assertion-reason linking R, h1, h2
  anchor: pyq-jm-2026-04-08-s2-phy-31 (medium, 2026)

### Equation of trajectory, wall and obstacle problems
- **MAP19 Equation of trajectory** (level 1-3, real E/M/H 0/4/0, n=5, 2019-26: 4, last 2023, imp 1.514, picture no 0%)
  idea: Match y = x tan(theta) - g x^2/(2u^2 cos^2(theta)) (or y = x tan(theta)(1 - x/R)) to the given equation to read tan(theta), u, R and H | trap: Matching the x^2 coefficient to g/2u^2 without the cos^2(theta)
  variants: initial velocity (i + 2j) -> equation of the path; y = 2x - 9x^2 -> theta0 and v0; y = alpha x - beta x^2 -> theta and H; unit horizontal velocity and y = 5x(1 - x) -> vertical velocity; y = x - x^2/20 -> H; ball just clears a wall of height h at distance x
  anchor: jee-hostserver001-1lgyqw4iu (medium, 2023)

### Velocity, speed and direction of a projectile at a given time or height
- **MAP20 Projectile velocity at any instant: vx constant, vy = u sin(theta) - gt** x2 (level 1-4, real E/M/H 4/2/1, n=7, 2019-26: 7, last 2026, imp 4.671, picture no 14%: only when the angle is read from the drawn path: the trajectory with launch angle and points A, B marked)
  idea: The horizontal velocity u cos(theta) never changes and vy = u sin(theta) - gt, so speed, direction, momentum change and speed at the top follow from these two parts | trap: Letting the horizontal part change, or taking the speed at the top as zero
  variants: velocity at t = 2 s; inclination after t s: tan(beta) = tan(alpha) - gt/(u cos(alpha)); speed at the top = u cos(theta) -> theta -> time of flight; speed when the direction is 45 degrees -> u (u cos(theta) = v cos 45); angle with the horizontal at t from x(t), y(t); change in momentum between two marked points = change of the vertical part only; hard: speed known after 2 s, u unknown -> quadratic, then H
  anchor: jee-hostserver001-1l57pde0b (medium, 2022)
- **MAP21 Radius of curvature of the path: r = v^2/a_normal** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2019, imp 0.21, picture no 0%)
  idea: Only the acceleration part perpendicular to the velocity bends the path: for a projectile a_n = g cos(alpha) (alpha = angle of the velocity with the horizontal at that instant) and r = v^2/a_n; at the top r = u^2 cos^2(theta)/g | trap: Using the full g, or the initial speed and angle at a later instant
  variants: radius of curvature at t = 1 s; radius at the top; radius just after launch: u^2/(g cos(theta))
  anchor: jee-hostserver001-NqvTe2S7LfrbBiP8jttgK (hard, 2019)

### Comparing two projectiles: equal range, equal time or equal speed
- **MAP22 Equal time of flight or equal height: equal vertical velocity** (level 1-2, real E/M/H 2/2/0, n=4, 2019-26: 4, last 2025, imp 2.229, picture no 0%)
  idea: T, H and the time to the top depend only on u sin(theta) (and H = gT^2/8), so equal T or H means u1 sin(theta1) = u2 sin(theta2), and a ratio of heights gives the ratio of times as its square root | trap: Equating the whole speeds, or using an angle from the vertical as if from the horizontal
  variants: speeds in ratio sqrt3:sqrt2 reach the same height -> angle; vertical throw and angled throw stay in air equally long -> ratio of heights; same time to the top at 30 and 45 degrees -> ratio of speeds; H1 = 8 H2 at the same speed -> T1/T2
  anchor: jee-hostserver001-1l5w1xu86 (easy, 2022)

### Horizontal projection and projectile from a height
- **MAP24 Horizontal projection from a height** (level 1-2, real E/M/H 2/2/0, n=4, 2019-26: 4, last 2025, imp 2.48, picture no 0%)
  idea: From a height h the fall time is sqrt(2h/g) whatever the horizontal speed; horizontal distance = v t and the landing speed is sqrt(v^2 + 2gh) | trap: Using the total speed for the fall time, or adding the two speeds as numbers
  variants: landing speed of a stone thrown from a cliff; distance of a helicopter from the target when the packet is dropped; landing distance when the speed and tower height change; displacement of the landing point from the release point
  anchor: jee-hostserver001-m9e3ocqp (easy, 2025)
- **MAP25 Projectile at an angle from a height** (level 1-3, real E/M/H 1/0/0, n=1, 2019-26: 0, last 2003, imp 0.006, picture no 0%)
  idea: Measure y from the launch point with the height as a drop: y = u sin(theta) t - g t^2/2; back at the launch level the ground formulas apply, below it solve the quadratic in t | trap: Using the ground range formula for a landing below the launch point, or bringing in the height when the ball is back at launch level
  variants: distance when the ball is back at the launch height; time to reach the ground when thrown at an angle from a tower; landing speed sqrt(u^2 + 2gh); greatest height above the ground
  anchor: jee-hostserver001-LRr2aKrWHi1D7pDg (easy, 2003)
- **MAP26 Ball rolling off a stairway: which step it hits** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2024, imp 0.64, picture no 0%)
  idea: The path from the top step is y = g x^2/(2u^2); the least speed to reach step n makes the path just pass the edge of step n-1 at (x, y) = ((n-1)w, (n-1)h) | trap: Putting the ball at the edge of step n itself, or checking only the first step
  variants: minimum speed to clear steps
  anchor: jee-hostserver001-jaoe38c1lsf2c9hr (hard, 2024)
- **MAP27 Elastic bounce turns the velocity horizontal: maximise the fall time** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2024, imp 0.64, picture no 0%)
  idea: A horizontal velocity after the bounce does not change the remaining vertical fall, so the total time sqrt(2(H-h)/g) + sqrt(2h/g) is maximised over h | trap: Thinking the horizontal speed after the bounce changes the time to fall
  variants: falling body hits an inclined plane and travels horizontally
  anchor: pyq-jm-2024-01-31-s1-phy-25 (hard, 2024)

### Projectile thrown from a moving vehicle, boat or lift
- **MAP28 Projectile thrown from a moving frame** (level 2, real E/M/H 0/3/0, n=3, 2019-26: 3, last 2025, imp 2.41, picture no 0%)
  idea: Add the vehicle's velocity to the throw's horizontal component; time depends only on vertical speed | trap: Forgetting that the ball keeps the vehicle's velocity at release (not its acceleration), or giving zero range for the bank observer
  variants: ball released from an accelerating truck -> velocity on hitting the ground; ball thrown vertically from a boat going downstream -> range seen from the bank; ball thrown up from a moving train
  anchor: jee-hostserver001-m6qn64o3 (medium, 2025)

## Relative motion in two dimensions

### River-boat: shortest path, heading upstream and reaching a point
- **MAP29a River: reach the point directly opposite (shortest path)** (level 1-2, real E/M/H 3/0/0, n=3, 2019-26: 3, last 2021, imp 0.865, picture no 0%)
  idea: Head upstream so the drift cancels: sin(alpha) = v_river/v_boat (angle with the flow 90 + alpha), possible only if v_boat > v_river; time = d/sqrt(vb^2 - vr^2) | trap: Heading straight across, or giving the angle with the normal when the angle with the flow is asked
  variants: direction with respect to the flow (120 or 150 degrees); angle with the flow given -> river speed; time to cross along the shortest path
  anchor: jee-hostserver001-anTz96GHNUDdELsewo1kmkrt6h4 (easy, 2021)
- **MAP29b River: general heading or reaching a given point** (level 2-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2025, imp 1.328, picture depends 50%: the river with A, B and the angle of AB to the flow, when B is not directly opposite)
  idea: Split the boat's velocity: only the part perpendicular to the bank crosses (t = d/(vb sin(theta))), the along-bank parts with the river give the drift; to reach a point B the resultant velocity must point along AB | trap: Using the full boat speed for the crossing time, or forgetting the river adds to the along-bank part
  variants: heading at 150 degrees to the flow, crossing time -> river width; hard: AB at 30 degrees to the flow, equal speeds -> heading with AB (velocity triangle)
  anchor: jee-hostserver001-m9dunrgf (medium, 2025)

### River-boat: shortest time to cross and drift
- **MAP30 River: shortest time and drift** (level 1-2, real E/M/H 1/1/0, n=2, 2019-26: 2, last 2026, imp 1.762, picture no 0%)
  idea: Heading perpendicular to the flow gives the least time t = d/v_boat; the drift along the bank is v_river times t | trap: Using the resultant speed for the crossing time, or letting the drift cancel on a return trip (it adds)
  variants: strokes normal to the flow, drift given -> river speed; round trip in least time -> total time and total drift
  anchor: jee-hostserver001-1ldpmvb3w (easy, 2023)

### Closest approach, collision and crossing conditions
- **MAP31 Closest approach of two ships** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2019, imp 0.21, picture no 0%)
  idea: In the frame of one ship the other moves with v_rel = vB - vA; the least distance is the perpendicular from the first ship to the line of relative motion, reached at t = -(r.v_rel)/|v_rel|^2 | trap: Using the ships' own velocities instead of the relative velocity
  variants: two ships with velocity vectors and an initial separation -> time of closest approach; least separation; condition to collide: relative velocity along the line joining them
  anchor: jee-hostserver001-sdkRni7JNbzv7DlroNM0I (hard, 2019)

### Relative velocity of two moving bodies
- **MAP32 Relative velocity of two bodies** (level 2, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2020, imp 0.262, picture no 0%)
  idea: v_AB = v_A - v_B as vectors including components of the 1-D positions as functions of time | trap: Subtracting speeds not vectors
  variants: x(t) and y(t) particles at t=1
  anchor: jee-hostserver001-UkRHjiSuqelinbY9pF7k9k2k5gya6di (medium, 2020)

### Rain and man: apparent direction of rain and umbrella angle
- **MAP33 Rain and man: apparent direction** (level 2-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2022, imp 0.672, picture no 0%)
  idea: Velocity of rain relative to the man = v_rain - v_man; the umbrella points along this relative velocity, tan(alpha) = horizontal part/vertical part | trap: Holding the umbrella along the true rain direction, or adding the man's velocity instead of subtracting it
  variants: driver sees rain at 60 degrees, then 45 degrees at a higher speed -> beta; umbrella at 45 degrees standing, rain vertical when running -> rain speed relative to her; hard: two speeds and two apparent angles -> true rain velocity
  anchor: jee-hostserver001-yCYxrhsJ1NECSxo9Tnjgy2xukfyym9zb (medium, 2020)

### Relative trajectory of two projectiles or accelerating bodies
- **MAP34 Equal horizontal velocities: relative motion is a straight line** (level 1-2, real E/M/H 1/1/0, n=3, 2019-26: 2, last 2022, imp 0.745, picture no 0%)
  idea: Bodies with the same acceleration g move in straight lines relative to each other; to meet a horizontally moving target (jet, runner, plane) the projectile's horizontal velocity must equal the target's | trap: Expecting a parabola as seen from the plane, or using the full speed instead of u cos(theta)
  variants: bullet fired to hit a jet passing overhead -> angle (u cos(theta) = jet speed); bomb dropped from a plane as seen by the pilot -> straight line down; runner catches a projectile -> angle (u cos(theta) = runner speed); two projectiles thrown together meet in the air
  anchor: jee-hostserver001-1ktbq4cbo (easy, 2021)

### Aeroplane in wind and ship in current: heading and ground velocity
- **MAP35 Wind or current: ground velocity and heading** (level 1-2, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2021, imp 0.328, picture no 0%)
  idea: Ground velocity = own velocity + wind velocity as vectors; to travel along a chosen line, head so the cross-wind parts cancel | trap: Reading 'wind from north' as blowing towards north
  variants: butterfly flying north-east in a wind from north -> displacement; heading needed to fly due north in a cross wind; ground speed of a plane in a wind
  anchor: jee-hostserver001-pluW1uWZzhcGoy2coR1krpltdw4 (easy, 2021)

## Circular motion

### Change in velocity, average velocity and displacement over an arc
- **MAP36 Change of velocity and average acceleration on an arc** (level 1-2, real E/M/H 1/1/0, n=3, 2019-26: 2, last 2023, imp 0.731, picture no 0%)
  idea: Vector change delta v = 2v sin(theta/2); average velocity = chord / time | trap: Using the arithmetic change of speed
  variants: turn of 90 degrees; east to north average acceleration; ratio of instantaneous to average
  anchor: jee-hostserver001-VdYTnxX0JjVZXsi6weoRM (easy, 2019)

### Angular displacement, angular velocity, period and frequency
- **MAP37 Angular displacement, angular speed and period** (level 2, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2021, imp 0.328, picture no 0%)
  idea: theta = s/r, w = v/r = 2 pi/T = 2 pi f; time for n revolutions = n 2 pi r/v | trap: Mixing units (ly, AU, rpm) or using degrees in theta = s/r
  variants: arc length and angle given -> time for n revolutions; rpm to rad/s and linear speed; two particles on one circle meet again after 2 pi/|w1 - w2|
  anchor: jee-hostserver001-1ktdz96vv (medium, 2021)
- **MAP38 Rolling wheel speed of a point** (level 2, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2025, imp 1.0, picture no 0%)
  idea: Speed at top is 2v and at the centre height v; point on rim at angle gives v sqrt(2(1+cos)) | trap: Assuming top speed equals v
  variants: speed at same height as centre
  anchor: jee-hostserver001-m9fnut4s (medium, 2025)

### Centripetal acceleration and force in uniform circular motion
- **MAP39 Uniform circular motion: centripetal acceleration and force** (level 1, real E/M/H 5/0/0, n=5, 2019-26: 5, last 2024, imp 2.254, picture no 0%)
  idea: a = v^2/r = omega^2 r, force = m a; average acceleration over a half rotation differs | trap: Mixing average and instantaneous
  variants: second-hand tip; groove block; vehicle on level road angular speed; merry-go-round centrifugal force; cycling track revolutions
  anchor: pyq-jm-2024-04-05-s2-phy-09 (easy, 2024)
- **MAP40 Centripetal force from spring, field or pressure** (level 2-4, real E/M/H 0/2/1, n=3, 2019-26: 3, last 2025, imp 1.737, picture no 0%)
  idea: Identify the real source (spring tension, central force law, liquid pressure) and write it equal to m omega^2 r | trap: Using the natural length as the radius, or the far-end radius L instead of the centre of mass L/2 for a spread-out mass
  variants: spring on a smooth table: k(l - l0) = m w^2 l; central force proportional to 1/r^n -> T proportional to r^((n+1)/2); hard: liquid in a closed tube rotated about one end -> force on the far end = M w^2 L/2
  anchor: pyq-jm-2022-06-27-s2-phy-04 (medium, 2022)

### Conical pendulum and mass whirled in a horizontal circle
- **MAP41 Conical pendulum** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2021, imp 0.328, picture no 0%)
  idea: Resolve tension: T cos = mg and T sin = m v^2/r (or m omega^2 r) | trap: Using L as the radius
  variants: r = L/sqrt2 -> speed; tension in the string; period 2 pi sqrt(L cos(theta)/g)
  anchor: jee-hostserver001-1ktbncda8 (medium, 2021)

### Motion on a circular track or wire: bead and vertical circle
- **MAP42 Bead on a rotating wire: the wire's slope fixes w** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2020, imp 0.262, picture yes 100%: the parabolic wire y = 4Cx^2 rotating about the y-axis with the bead at P(a, b))
  idea: On the rotating wire the normal reaction balances mg and supplies m w^2 x, so the slope dy/dx = w^2 x/g at the bead; for y = 4Cx^2 this gives w = 2 sqrt(2gC) | trap: Keeping the bead's coordinates (a, b) in the answer when x cancels
  variants: bead on a rotating parabola y = 4Cx^2; bead on a rotating circular ring: cos(theta) = g/(w^2 R)
  anchor: pyq-jm-2020-09-02-s1-q04 (hard, 2020, picture)

### Vehicle on a flat circular road: friction and maximum safe speed
- **MAP43 Vehicle on a flat road** (level 1-2, real E/M/H 2/1/0, n=3, 2019-26: 3, last 2023, imp 1.249, picture depends 33%: only the downforce form: the car on a flat circular track with the downward lift F_L marked)
  idea: On a level road friction alone gives the centripetal force: mu N >= m v^2/r, so v_max = sqrt(mu r g) when N = mg, independent of the mass | trap: Keeping the mass in v_max, or leaving an extra downward force out of the normal reaction
  variants: maximum speed from mu and r; new maximum speed when the radius changes (v proportional to sqrt r); racing car with downforce: mu(mg + F_L) = m v^2/R
  anchor: jee-hostserver001-1ldsp8hcq (easy, 2023)

### Banked road: speed, angle of banking and normal reaction
- **MAP44 Banked road** (level 2-4, real E/M/H 0/1/2, n=3, 2019-26: 3, last 2024, imp 1.295, picture no 0%)
  idea: Resolve N and friction along and across the slope: v_max^2 = rg(tan(theta) + mu)/(1 - mu tan(theta)); with mu = 0, tan(theta) = v^2/rg; at v_max, N = mg/(cos(theta) - mu sin(theta)) | trap: Using the flat-road formula, or putting friction up the slope at the maximum speed
  variants: maximum speed with friction on a banked road; normal reaction at the maximum speed; ideal banking angle with no friction: tan(theta) = v^2/rg; statement on a cyclist turning on an unbanked road
  anchor: jee-hostserver001-lvb2955q (medium, 2024)

### Non-uniform circular motion and angular acceleration
- **MAP45 Uniform angular acceleration** (level 1-2, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2022, imp 0.41, picture no 0%)
  idea: Use theta = omega0 t + alpha t^2/2 for the angle in a given second | trap: Counting angle in nth second wrongly
  variants: angle in the next second from the first second; angular speed after n revolutions; revolutions made before stopping
  anchor: jee-hostserver001-1l5bbzc2e (easy, 2022)
- **MAP46a Tangential equals centripetal acceleration: integrate the speed** (level 3-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2024, imp 1.152, picture no 0%)
  idea: Set dv/dt = v^2/r (or v dv/ds = v^2/r) and integrate: 1/v0 - 1/v = t/r and v = v0 e^(s/r), then find the time for a given arc | trap: Treating the speed as constant, or using t = arc/v0
  variants: time for the first quarter revolution; time for the first revolution; speed after one revolution = v0 e^(2 pi)
  anchor: jee-hostserver001-jaoe38c1lsfmc9fh (hard, 2024)
- **MAP46b Power in non-uniform circular motion: only the tangential force works** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2022, imp 0.41, picture no 0%)
  idea: From the given centripetal acceleration get v(t) (v^2 = a_c r), then a_t = dv/dt and P = m a_t v; the centripetal force does no work | trap: Using the centripetal force in P = F.v
  variants: a_c = k^2 r t^2 -> P = m k^2 r^2 t; work done in time t = change in kinetic energy
  anchor: jee-hostserver001-1l568h81v (hard, 2022)
- **MAP47 Net acceleration in non-uniform circular motion** (level 1-2, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: The tangential part dv/dt and the centripetal part v^2/r are perpendicular, so a = sqrt(a_t^2 + (v^2/r)^2) and its angle with the velocity is tan(phi) = (v^2/r)/a_t | trap: Adding the two parts as numbers, or using only v^2/r
  variants: speed increasing at a constant rate on a circle -> net acceleration at a given speed; v = kt on radius r -> net acceleration at time t; angle between the net acceleration and the velocity

## Ranked by importance

1. MAP14 Ground projectile: T, H, R by formula, scaling and ratios (5.803)
2. MAP18 Same range at the same speed: complementary angles (4.716)
3. MAP20 Projectile velocity at any instant: vx constant, vy = u sin(theta) - gt (4.671)
4. MAP06 Dot product: angle, perpendicularity, projection (4.171)
5. MAP15 Time to the top and symmetry of the vertical motion (3.172)
6. MAP03 Condition on |A+B|, |A-B| or the resultant gives the angle (3.077)
7. MAP11 Velocity and acceleration from position vector (2.849)
8. MAP16 Maximum range and greatest height with the same speed (2.763)
9. MAP02 Resultant of two vectors: magnitude and direction (2.529)
10. MAP24 Horizontal projection from a height (2.48)
11. MAP28 Projectile thrown from a moving frame (2.41)
12. MAP39 Uniform circular motion: centripetal acceleration and force (2.254)
13. MAP22 Equal time of flight or equal height: equal vertical velocity (2.229)
14. MAP17 Range-height relation fixes the angle (2.05)
15. MAP30 River: shortest time and drift (1.762)
16. MAP40 Centripetal force from spring, field or pressure (1.737)
17. MAP05a Resultant of vectors drawn in a figure: add components (1.623)
18. MAP19 Equation of trajectory (1.514)
19. MAP29b River: general heading or reaching a given point (1.328)
20. MAP09 Dot and cross product in one question (1.295)
21. MAP44 Banked road (1.295)
22. MAP43 Vehicle on a flat road (1.249)
23. MAP10 Constant acceleration in a plane (1.187)
24. MAP01b Vector in component form: magnitude, unit vector, add or subtract (1.152)
25. MAP46a Tangential equals centripetal acceleration: integrate the speed (1.152)
26. MAP38 Rolling wheel speed of a point (1.0)
27. MAP29a River: reach the point directly opposite (shortest path) (0.865)
28. MAP07 Cross product properties: anticommutative, zero for parallel vectors (0.745)
29. MAP34 Equal horizontal velocities: relative motion is a straight line (0.745)
30. MAP36 Change of velocity and average acceleration on an arc (0.731)
31. MAP01a Resolution by an angle from a stated axis (0.722)
32. MAP33 Rain and man: apparent direction (0.672)
33. MAP12 Equation of path of motion (0.668)
34. MAP05b Polygon law and symmetry in a regular figure (0.655)
35. MAP26 Ball rolling off a stairway: which step it hits (0.64)
36. MAP27 Elastic bounce turns the velocity horizontal: maximise the fall time (0.64)
37. MAP08 Cross product by determinant: perpendicular unit vector and area (0.512)
38. MAP45 Uniform angular acceleration (0.41)
39. MAP46b Power in non-uniform circular motion: only the tangential force works (0.41)
40. MAP35 Wind or current: ground velocity and heading (0.328)
41. MAP37 Angular displacement, angular speed and period (0.328)
42. MAP41 Conical pendulum (0.328)
43. MAP32 Relative velocity of two bodies (0.262)
44. MAP42 Bead on a rotating wire: the wire's slope fixes w (0.262)
45. MAP21 Radius of curvature of the path: r = v^2/a_normal (0.21)
46. MAP31 Closest approach of two ships (0.21)
47. MAP25 Projectile at an angle from a height (0.006)
48. MAP47 Net acceleration in non-uniform circular motion (0)
49. MAP48 Range of the resultant and forces that can balance (0)
