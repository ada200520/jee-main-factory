# System of Particles and Rotational Motion (Physics): type map, 60 types

Real JEE Main 2019-26: 277 questions, easy/medium/hard 37/50/14 %, pictures 28%. Anchors (57 types): 37/49/14 %. In scope 60 types, 6 asked twice -> 66 questions if every type is asked; pictures: yes 18 types, depends 14.

Reviewer verdict: major fixes. 11 coarse types split (41 -> 56 types, +4 added = 60). Overlap: RM06a-RM14 (impulse, momentum, collisions; 70 Qs) belong to Laws of Motion / Work-Energy-Power in the NTA syllabus; later maps must not repeat them. Combos left where they were: Q162, Q197 (RM08), Q062 (RM10) are really RM09b. Q027 (linkage kinematics) stays unplaced. Cross-chapter: Q041 dipole SHM, Q104 ring pendulum, Q026 Bohr. Unsure: integration types RM05, RM26 (syllabus says values only, yet asked 2019-2025); RM39 split is soft; Q243 key; RM45 never seen in Main. Least important (drop first): RM27, RM26, RM13, RM33, RM36b, RM45, RM42, RM31c, RM16c, RM06b, RM04, RM40, RM37a, RM44.

Level = band 1-4 by the level rule; real E/M/H = Bhokal difficulty of the type's real questions (easy 1-2, medium 3, hard 4-5). Picture: yes = draw it; depends = only when the set-up must be seen; no = words. x2 = ask twice in a chapter test.

## Centre of Mass

### Centre of mass of a system of particles
- **RM01a COM position of discrete particles** (level 1-2, real E/M/H 5/1/0, n=6, 2019-26: 6, last 2026, imp 3.181, picture yes 50%: masses at the corners of a triangle or on a line with coordinates)
  idea: x_cm = sum(m x)/sum(m), separately for each coordinate, from a chosen origin. | trap: Simple average instead of mass-weighted; wrong origin or sign; giving a coordinate instead of the distance asked.
  variants: three or four point masses on a figure, find the COM distance from a given point; position vectors of two bodies, magnitude of the COM vector
  anchor: pyq-jm-2026-04-06-s1-q33 (medium, 2026, picture)

### Motion of the centre of mass under external forces
- **RM01b Motion of the COM: v_cm, a_cm and the COM staying put under internal forces** (level 2, real E/M/H 2/2/0, n=5, 2019-26: 4, last 2026, imp 3.554, picture depends 25%: two blocks on a string over a pulley, or particles on a line)
  idea: v_cm = sum(m v)/M and a_cm = F_ext/M = sum(m a)/M (vectors); with no external force the COM does not move, so sum(m dx) = 0 (shifted blocks, exploding projectile's COM keeps the parabola). | trap: Adding speeds without direction (opposite velocities); moving both bodies by the same distance; in an Atwood machine forgetting that the two accelerations are opposite.
  variants: blocks tied over a pulley: a_cm from net external force; internal motion with no external force: COM stays put, find the shift; two particles with given velocities or accelerations, v_cm
  anchor: pyq-jm-2026-04-06-s2-phy-32 (medium, 2026)

### Centre of mass of composite bodies and bodies with a cavity
- **RM02 COM of a composite lamina (pieces added)** (level 2-3, real E/M/H 0/2/1, n=4, 2019-26: 3, last 2024, imp 1.121, picture yes 100%: plate or rod frame divided into labelled rectangles with dimensions)
  idea: Split into simple pieces (mass proportional to area), take the mass-weighted centres; a force line that gives pure translation, or the support of a hanging body, passes through the COM. | trap: Using lengths instead of areas as masses; forgetting that a hanging body's COM lies directly below the support.
  variants: L-shaped or T-shaped plate built from rectangles: find x, y of COM; plate suspended by a string: angle from COM position; hard form: ratio of coordinates of a composite plate
  anchor: pyq-jm-2024-04-08-s1-phy-21 (medium, 2024, picture)
- **RM03 COM of a body with a cavity or cut-out (negative mass)** (level 2-3, real E/M/H 0/4/1, n=6, 2019-26: 5, last 2025, imp 2.076, picture yes 80%: disc or sphere with the hole marked and its radius and position)
  idea: Treat the removed part as a negative mass: x_cm = (M x_full - m x_hole)/(M - m); the COM shifts away from the hole. | trap: Adding the hole's mass instead of subtracting; using the full mass for the remaining part; wrong direction of shift.
  variants: circular disc with a circular hole: COM shift; sphere with spherical cavity: COM or gravity shift; plate with a square or other cut-out; hard form: cavity touching the edge or two cut-outs
  anchor: pyq-jm-2021-02-24-s2-q03 (medium, 2021, picture)

### Centre of mass of continuous bodies by integration
- **RM04 COM of standard uniform shapes (recall)** (level 1-2, real E/M/H 2/0/0, n=3, 2019-26: 2, last 2021, imp 0.676, picture no 0%)
  idea: Recall the standard COM positions: semicircular wire 2R/pi, semicircular plate 4R/3pi, solid hemisphere 3R/8, solid cone h/4 from the base (3h/4 from the vertex). | trap: Mixing wire (2R/pi), lamina (4R/3pi) and solid (3R/8) values; measuring from the wrong end of the cone.
  variants: COM of semicircular wire or ring; COM of solid or hollow hemisphere, cone; distance from the flat face or centre
  anchor: jee-hostserver001-1krsxosyr (easy, 2021)
- **RM05 COM by integration for non-uniform density** (level 3, real E/M/H 0/3/0, n=3, 2019-26: 3, last 2025, imp 1.672, picture depends 33%: plate with sides a and b and the density variation direction)
  idea: x_cm = integral(x dm)/integral(dm) with dm = lambda(x) dx or sigma(x) dA; the density law fixes both numerator and total mass. | trap: Weighting uniformly; forgetting to divide by the total mass integral; wrong limits.
  variants: rod with linear density varying as x or x^2: integrate for COM; plate whose density varies along a side
  anchor: jee-hostserver001-1l6ntkra9 (medium, 2022)

## Linear Momentum and Impulse

### Impulse and the impulse-momentum theorem
- **RM06a Impulse of a single impact = change of momentum (rebound, oblique hit, F-t area)** (level 1-2, real E/M/H 7/1/0, n=9, 2019-26: 8, last 2024, imp 3.339, picture no 12%: force-time graph or ball striking a wall at an angle)
  idea: J = F_avg dt = dp as a vector (area under F-t; integrate if F depends on t): a rebound at the same speed gives 2mv, an oblique hit changes only the normal component, speeds before/after come from the heights. | trap: mv instead of 2mv for a rebound; subtracting speeds instead of adding on reversal; using the full speed for an oblique hit.
  variants: ball dropped, rebounds: impulse = change of momentum; many balls hitting a wall: average force; oblique hit: only the normal component reverses; area under the F-t graph
  anchor: jee-hostserver001-1lsgx468k (medium, 2024)
- **RM06b Force of a steady stream: F = (number per second) x (change of momentum of each)** (level 2, real E/M/H 2/0/0, n=3, 2019-26: 2, last 2023, imp 0.729, picture no 0%)
  idea: Bullets or molecules hitting or leaving at rate n per second give an average force F = n dp (pressure = F/area); mv each if fired or absorbed, 2mv each if reflected. | trap: mv per molecule for an elastic reflection; forgetting to divide by area for pressure; grams left unconverted.
  variants: machine gun bullets per second: average force; gas molecules per second on a wall; jet of water on a plate
  anchor: jee-hostserver001-1lguxz2s9 (easy, 2023)

### Momentum and kinetic energy relations
- **RM07 Momentum-kinetic energy relation K = p^2/2m** (level 1-2, real E/M/H 8/0/0, n=8, 2019-26: 8, last 2024, imp 3.697, picture no 0%)
  idea: K = p^2/2m: equal momentum gives K inversely proportional to m; equal K gives p proportional to sqrt(m); percentage changes of p and K are linked by squaring. | trap: Treating K as proportional to p; adding percentages (+20% momentum is +44% energy).
  variants: equal kinetic energies: momentum ratio; equal momenta: KE ratio; changed KE by a percentage: momentum change
  anchor: pyq-jm-2024-01-27-s1-phy-39 (easy, 2024)
- **RM42 Kinetic energy of a system = KE of the COM + KE relative to the COM** (level 2, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2026, imp 1.25, picture no 0%)
  idea: K_total = 1/2 M v_cm^2 + sum 1/2 m v'^2 (for two bodies 1/2 mu v_rel^2); the same split gives rolling KE = translational + rotational about the centre. | trap: Thinking the total KE is only 1/2 M v_cm^2; saying both forms cannot be true together.
  variants: KE of a system = K_cm + K relative to COM, statement
  anchor: pyq-jm-2026-01-22-s2-q36 (easy, 2026)

### Conservation of linear momentum: explosions and recoil
- **RM08 Conservation of momentum: recoil, explosion, separation (no sticking)** (level 2, real E/M/H 3/4/1, n=9, 2019-26: 8, last 2024, imp 3.508, picture no 0%)
  idea: With no external force total momentum is conserved: parts of a body at rest get equal and opposite momenta; use speeds measured from the ground, not relative. | trap: Using a relative speed as the ground speed (man pushes son); assuming equal kinetic energies.
  variants: gun and shell recoil velocity; stationary body breaking into two parts: speeds or KE ratio; man on boat or cart; hard form: recoil with the second mass in motion or KE gained in the explosion
  anchor: pyq-jm-2024-04-08-s1-phy-18 (medium, 2024)

## Collisions

### Perfectly inelastic collisions and loss of kinetic energy
- **RM09a Perfectly inelastic collision: common velocity and KE lost** x2 (level 2-3, real E/M/H 3/3/0, n=7, 2019-26: 6, last 2026, imp 3.391, picture depends 33%: two bodies before and after the collision, or a trolley with mass dropped)
  idea: Bodies stick: v = total momentum/total mass (signs for opposite motion); KE lost = 1/2 [m1 m2/(m1+m2)] (relative speed)^2, which may be asked as heat, temperature rise or excitation energy; chains of sticking collisions repeat the step. | trap: Conserving KE; adding momenta of opposite bodies as scalars; taking the loss as a fraction of the wrong initial KE.
  variants: two bodies stick: common velocity; KE lost in perfectly inelastic collision; fraction of KE lost; sand or mass dropped on a moving trolley
  anchor: pyq-jm-2026-01-23-s1-q33 (medium, 2026)

### Collision followed by projectile or pendulum motion
- **RM09b Collision followed by a swing, projectile or free fall (ballistic pendulum)** (level 3, real E/M/H 0/3/3, n=6, 2019-26: 6, last 2024, imp 1.964, picture no 17%)
  idea: Two stages with two laws: momentum only across the impact, mechanical energy (or projectile/free-fall kinematics) only after it; first find the velocities just before the impact if the bodies were already moving. | trap: Conserving energy straight from the bullet to the final height; using speeds at t = 0 instead of at the moment of collision.
  variants: bullet embeds in a block hanging as a pendulum: find height or speed; particle at max height of projectile hits and sticks: new range; collision then free fall or loop; hard form: three-step chain (collision, energy conservation, circular motion condition)
  anchor: jee-hostserver001-5rx54d66X0ne3oXiZz7k9k2k5l9guhg (hard, 2020)

### Elastic collisions in one dimension
- **RM10 Elastic collision in one dimension** x2 (level 2, real E/M/H 3/6/2, n=11, 2019-26: 11, last 2026, imp 5.111, picture depends 27%: bob on a pivoted rod hitting a block, or two balls on a line)
  idea: Momentum and KE both conserved, so the relative speed reverses: v1' = (m1-m2)/(m1+m2) u1; equal masses swap velocities; a light body hitting a heavy one rebounds. | trap: Sign of the rebound velocity; wrong energy-transfer fraction 4 m1 m2/(m1+m2)^2.
  variants: equal masses: velocities exchange; heavy body hitting a light body: speeds; statements about elastic collision (assertion-reason); bob on a rod colliding with a block; hard form: pendulum or rod collision then energy, two-step chain
  anchor: jee-hostserver001-1krumn9t7 (medium, 2021)

### Coefficient of restitution
- **RM11 Coefficient of restitution: partly elastic impact and rebound heights** (level 2, real E/M/H 1/0/0, n=2, 2019-26: 1, last 2023, imp 0.68, picture no 0%)
  idea: Speed of separation = e x speed of approach along the line of impact (with momentum conservation for two bodies); a dropped ball rebounds to e^2 h, then e^4 h; KE gained in the impact means e > 1. | trap: e instead of e^2 for heights; assuming e <= 1 always; using e without momentum conservation.
  variants: ball dropped from a height with coefficient e: rebound height; collinear collision with e: velocities after
  anchor: jee-hostserver001-ldo7mp7p (easy, 2023)

### Collisions in two dimensions
- **RM12 2D momentum conservation by components (merging, splitting, glancing)** x2 (level 3, real E/M/H 1/7/0, n=9, 2019-26: 8, last 2026, imp 3.397, picture no 12%: vectors of the fragments or colliding bodies at right angles)
  idea: Momentum is a vector: resolve and conserve it along each axis (no KE conservation unless stated); KE loss is initial minus final. | trap: Adding speeds as scalars; assuming the collision is elastic (e.g. equal angles of 30 degrees mean it is not).
  variants: body at rest explodes into 3 fragments: velocity of the third by components; two bodies merge after perpendicular collision: speed and direction; glancing collision: angle between velocities
  anchor: jee-hostserver001-1l546u8pk (medium, 2022)
- **RM13 2D elastic collision with target at rest** (level 3-4, real E/M/H 0/2/2, n=5, 2019-26: 4, last 2021, imp 1.282, picture depends 25%: collision with the incoming and deflected paths at angles)
  idea: Both vector momentum and KE are conserved; equal masses leave at 90 degrees; solve the two component equations with the energy equation. | trap: Using momentum alone; assuming 90 degrees for unequal masses.
  variants: elastic collision with target at rest: angle between the final velocities is 90 degrees; given deflection angle: find mass ratio or speeds; hard form: both momentum components and KE conservation together with vector data
  anchor: jee-hostserver001-1kth2w92x (hard, 2021)

## Linear Momentum and Impulse

### Momentum and energy together in spring and wedge systems
- **RM14 Common velocity at maximum compression or maximum height (spring, wedge)** (level 3, real E/M/H 0/3/1, n=4, 2019-26: 4, last 2025, imp 1.947, picture yes 75%: blocks joined by a spring on a smooth floor, or a block on a movable wedge)
  idea: When the compression or climb is maximum the bodies share one velocity (momentum conservation); the kinetic energy lost is stored as spring or gravitational PE. | trap: Conserving KE through the impact phase; forgetting the second body also moves; using speed of the wrong body.
  variants: springs between blocks: max compression at common velocity; block on a wedge: max height at common velocity; hard form: unequal masses with energy balance for the spring energy
  anchor: pyq-jm-2025-04-03-s2-phy-07 (medium, 2025, picture)

## Rotational Kinematics and Torque

### Rotational kinematics and linear-angular relations
- **RM15a Rotational kinematics: equations for constant alpha, calculus for variable alpha** (level 1-2, real E/M/H 4/1/0, n=5, 2019-26: 5, last 2026, imp 3.565, picture no 0%)
  idea: theta = w0 t + 1/2 alpha t^2, w = w0 + alpha t, w^2 = w0^2 + 2 alpha theta (rpm to rad/s, revolutions = theta/2pi); if theta(t) or alpha(t) is given, differentiate or integrate. | trap: rpm left unconverted; radians given as revolutions; constant-alpha equations used when alpha depends on t; forgetting w0 and theta0 on integrating.
  variants: constant alpha: omega and angle from the equations; theta(t) or alpha(t) polynomial: differentiate or integrate; number of turns before stopping
  anchor: pyq-jm-2026-04-02-s1-q31 (easy, 2026)
- **RM15b Linear-angular link v = omega r (belt-connected wheels, particles on circles)** (level 2, real E/M/H 0/2/0, n=2, 2019-26: 2, last 2021, imp 0.537, picture yes 100%: two wheels connected by a belt with radii marked)
  idea: v = omega r tangentially: wheels joined by a belt share the rim speed (omega inversely as r), particles with the same omega have v proportional to r, and velocity directions come from the position on the circle. | trap: Equal omega for belt-connected wheels; subtracting speeds instead of velocity vectors.
  variants: two wheels joined by a belt: omega ratio; particles on concentric circles with equal omega: speed ratio
  anchor: pyq-jm-2021-07-27-s2-phy-07 (medium, 2021, picture)

## Rolling Motion

### Pure rolling condition and velocity of points
- **RM15c Velocity of a point on a rolling wheel (pure rolling v = omega R)** (level 2, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2021, imp 0.328, picture no 0%)
  idea: Rolling = translation + rotation: v_point = v_cm + omega x r, so the contact point is at rest, the top moves at 2v and a rim point level with the centre at sqrt(2) v. | trap: Giving every rim point speed v; adding the two parts as scalars; forgetting that the contact point is momentarily at rest.
  variants: speed of a rim point at the top, bottom or at an angle on a rolling wheel
  anchor: jee-hostserver001-1krsy2kia (easy, 2021)

## Rotational Kinematics and Torque

### Torque as the vector product r × F
- **RM16a Torque about the origin: r x F (vectors or r F sin theta)** (level 1-2, real E/M/H 5/2/0, n=7, 2019-26: 7, last 2025, imp 3.448, picture no 14%: slab or lamina with two forces at marked points)
  idea: tau = r x F by the determinant, or magnitude r F sin(theta); if a trajectory is given first get F = m a. | trap: F x r instead of r x F (sign); dot product; cos instead of sin; using velocity instead of acceleration for F.
  variants: r and F given as vectors: cross product; force of given components at a position: magnitude of torque; two forces on a slab: net torque
  anchor: jee-hostserver001-m6rp5u2s (easy, 2025)
- **RM16b Torque about a point other than the origin** (level 2, real E/M/H 0/4/0, n=4, 2019-26: 4, last 2023, imp 1.43, picture depends 25%: coordinate axes with the force acting at a marked point)
  idea: r is the vector from the reference point to the point where the force acts: tau = (r_force - r_point) x F; a force acting at the origin still has torque about another point. | trap: Using the position vector from the origin; subtracting in the wrong order; saying the torque is zero because the force acts at the origin.
  variants: force at origin, torque about another point; force at a point on given planes, torque about a different point
  anchor: pyq-jm-2023-04-10-s2-q53 (medium, 2023)
- **RM16c Torque: definition and direction statements** (level 1-2, real E/M/H 0/1/0, n=2, 2019-26: 1, last 2025, imp 1.006, picture no 0%)
  idea: tau = r x F = dL/dt is perpendicular to both r and F (r.tau = 0, F.tau = 0); recognise valid and invalid expressions (r x dp/dt is right, r x L is not). | trap: Taking tau along r or F; treating d(r x p)/dt and r x dp/dt as different (v x p = 0).
  variants: which expressions give torque; statements on the direction of torque relative to r and F
  anchor: pyq-jm-2025-04-04-s1-phy-12 (medium, 2025)

## Rotational Equilibrium

### Equilibrium of rods and beams: torque and force balance
- **RM17 Rotational equilibrium: balance of moments (metre scale, rod on strings, ladder, cylinder over a step)** (level 2, real E/M/H 3/3/0, n=7, 2019-26: 6, last 2025, imp 3.708, picture yes 50%: rod on a pivot with masses at marked distances, or a lamina with forces)
  idea: Sum of forces = 0 and sum of torques = 0 about a point that removes the unknown force; a uniform rod's weight acts at its middle; a support reaction falling to zero gives the threshold force. | trap: Forgetting the rod's own weight when the support is off-centre; lever arm taken along the rod instead of perpendicular to the force.
  variants: uniform rod balanced on an edge with a mass attached: find the position or the mass; lamina pivoted with forces: net torque; ladder or cylinder over a step: balance of moments
  anchor: jee-hostserver001-wXxeYhCfgk1xEq5wzGjgy2xukev0ufcj (easy, 2020, picture)

## Moment of Inertia

### Moment of inertia of standard bodies
- **RM18 Standard moment of inertia values and comparisons** (level 1, real E/M/H 4/0/1, n=7, 2019-26: 5, last 2025, imp 2.287, picture no 0%)
  idea: Use the table: ring MR^2, disc MR^2/2, solid sphere 2MR^2/5, shell 2MR^2/3, rod ML^2/12 (centre) and ML^2/3 (end), diameters of ring/disc MR^2/2 and MR^2/4 (perpendicular-axis theorem), hollow cylinder M(R1^2+R2^2)/2. | trap: Mixing coefficients of ring/disc/sphere/shell; confusing axis along the diameter with the axis through the centre.
  variants: ratios of I of disc about diameter or axis; compare I of four bodies of the same mass; ring, disc, sphere, shell values; hard form: choose which body has the larger I from given I values
  anchor: jee-hostserver001-1l59pv08s (easy, 2022)
- **RM19 Mass and size scaling of moment of inertia** (level 2, real E/M/H 0/9/0, n=11, 2019-26: 9, last 2026, imp 6.85, picture no 0%)
  idea: Express M through density, thickness and size (M proportional to rho t R^2 for a disc; mass conserved on reshaping) and use I = k M R^2 for comparisons and ratios. | trap: Keeping M fixed when the radius changes at fixed thickness (I then scales as R^4); wrong volume ratios for carved parts.
  variants: same material discs with different R and thickness: I ratio; sphere with a cube cut out: I of the cube; mass doubled and radius changed: new I; hard form: chain through density, volume and radius scaling
  anchor: pyq-jm-2026-01-22-s1-q46 (medium, 2026)
- **RM20 Wire or rod bent into a ring or semicircle** (level 2, real E/M/H 2/2/0, n=4, 2019-26: 4, last 2025, imp 2.249, picture no 0%)
  idea: A wire of length L bent into a ring has R = L/2pi (semicircle R = L/pi) with the same mass; a semicircular wire about the perpendicular axis through its centre has I = M R^2, about a diameter of the full ring M R^2/2. | trap: Using M R^2/2 for the semicircle about the perpendicular axis; forgetting to get R from the length.
  variants: rod bent into a ring: I about the axis through centre; semicircular ring about its centre; fraction of ring cut off
  anchor: jee-hostserver001-1lh02pimk (easy, 2023)

### Radius of gyration
- **RM21 Radius of gyration** (level 2, real E/M/H 6/1/0, n=7, 2019-26: 7, last 2026, imp 3.913, picture no 14%)
  idea: k = sqrt(I/M): bodies with equal k have equal I/M; k about a shifted axis comes from the parallel axis theorem; for a disc k differs about the in-plane and perpendicular axes. | trap: Treating k as the geometric radius; k^2 = 2/5 R^2 for a solid sphere versus 2/3 R^2 for a shell.
  variants: radius of gyration of sphere about a shifted axis; ratio of radii of gyration of two bodies; K from I and mass
  anchor: pyq-jm-2026-01-28-s1-q47 (easy, 2026)

### Parallel axis theorem
- **RM22 Parallel axis theorem for a single body** (level 2, real E/M/H 4/5/0, n=10, 2019-26: 9, last 2025, imp 3.943, picture depends 33%: ring or disc with the axis marked at the edge)
  idea: I = I_cm + M d^2 about a parallel axis (tangent, edge or corner); for plates the perpendicular axis theorem I_z = I_x + I_y gives I_cm first. | trap: Shifting between two non-centre axes; wrong distance d; using the sphere/disc value for the wrong axis (in-plane versus normal).
  variants: ring or disc about a tangent: I = I_cm + M d^2; ratio of I of two bodies about shifted axes; sphere or rod about an axis through an end or tangent
  anchor: jee-hostserver001-m9e5j2f6 (easy, 2025)

### Moment of inertia of systems of particles and joined bodies
- **RM23 Moment of inertia of a system of point masses** (level 2, real E/M/H 2/4/0, n=6, 2019-26: 6, last 2026, imp 3.382, picture yes 50%: masses fixed on rods at marked distances from the axis)
  idea: I = sum m r^2 with r the perpendicular distance of each mass from the axis (also for in-plane axes); a mass on the axis contributes nothing. | trap: Using distance from the origin or the centre instead of the perpendicular distance to the axis.
  variants: two masses on a light rod about an axis through an end or the centre; three balls in a line: I about an axis; masses at square or triangle corners
  anchor: pyq-jm-2026-01-23-s1-q34 (easy, 2026)
- **RM24 Moment of inertia of joined extended bodies about a common axis** x2 (level 3, real E/M/H 0/11/5, n=17, 2019-26: 16, last 2026, imp 10.722, picture yes 50%: frame of rods or a loop with the axis marked)
  idea: I is additive: add each piece's own I_cm plus m d^2 (parallel axis theorem) about the common axis, including the connecting rod. | trap: Treating spheres or discs as point masses; forgetting the rod; wrong centre-to-axis distance.
  variants: two rods joined as an L or T: I about a given axis; square or triangular frame of rods or cylinders; ring plus rods or a disc with a rod: I about the pivot; hard form: frame with parallel axis shifts for several pieces and different axes
  anchor: pyq-jm-2026-01-21-s1-q46 (medium, 2026, picture)

### Moment of inertia of bodies with a cut-out
- **RM25 Moment of inertia of a body with a hole or cut-out** (level 3, real E/M/H 0/2/1, n=4, 2019-26: 3, last 2025, imp 1.64, picture yes 100%: disc or lamina with the cut-out marked)
  idea: I(remaining) = I(full) - I(removed part) about the same axis (removed part shifted with the parallel axis theorem; mass proportional to area). | trap: Using the removed part's I about its own centre; wrong mass fraction removed.
  variants: disc with a circular hole: I about the disc axis; triangular or square lamina with a piece removed: I about the centroid; hard form: hole off-centre needs the parallel axis theorem
  anchor: pyq-jm-2025-01-22-s1-phy-15 (medium, 2025, picture)

### Moment of inertia by integration for non-uniform bodies
- **RM26 Moment of inertia by integration for non-uniform density** (level 3, real E/M/H 0/3/1, n=4, 2019-26: 4, last 2020, imp 0.891, picture depends 25%: rod or disc with the density variation shown)
  idea: dI = r^2 dm with dm = sigma(r) dA or lambda(x) dx; first get M from the density law, then I (parallel axis theorem if the axis is shifted). | trap: Using the uniform formula; forgetting to normalise with M = integral of sigma dA.
  variants: rod with lambda(x): I about an end; disc with rho(r): I about the axis; hard form: density function in the integral with the mass found first
  anchor: jee-hostserver001-VNPKX8Peju0Jhnpzopjgy2xukg0bmoa7 (medium, 2020)
- **RM27 Minimum moment of inertia at fixed mass (optimisation)** (level 3, real E/M/H 0/0/1, n=2, 2019-26: 1, last 2020, imp 0.396, picture no 0%)
  idea: Mass (volume) fixed ties R and L; write I in one variable and set the derivative to zero to get the L/R that minimises I. | trap: Differentiating with R and L independent; dropping the fixed-volume constraint.
  variants: cylinder: choose the length that minimises I at fixed mass and volume; condition for minimum I about the central axis
  anchor: pyq-jm-2020-09-03-s1-phy-12 (hard, 2020)

## Rotational Kinematics and Torque

### Torque and angular acceleration: τ = Iα
- **RM28a Constant torque on a wheel: tau = I alpha with rotational kinematics** (level 2, real E/M/H 4/4/0, n=8, 2019-26: 8, last 2026, imp 5.267, picture depends 38%: wheel with string pulled by a force, radius marked)
  idea: alpha = tau/I (tau = F R for a tangential pull) with the right I for the body and axis, then w = w0 + alpha t and theta to get time, revolutions or the torque needed to stop or speed up. | trap: Wrong I (ring/hollow versus disc, diameter versus axis); rpm left unconverted; rotations versus radians.
  variants: constant torque on a sphere or disc: alpha and time to reach omega; string wound on a wheel and pulled by a force; angle turned in a given time
  anchor: jee-hostserver001-luz2uzm2 (easy, 2024)
- **RM28b Time-varying torque: integrate alpha(t) (reversal of rotation)** (level 3, real E/M/H 0/0/1, n=2, 2019-26: 1, last 2022, imp 0.445, picture no 0%)
  idea: tau(t) = F(t) R gives alpha(t); integrate once for w(t) and again for theta; the sense of rotation reverses when w = 0, not when the force is zero. | trap: Using constant-alpha equations; taking the reversal time from F = 0; forgetting to divide by 2 pi for rotations.
  variants: force F(t) on a pulley: alpha(t), find when rotation reverses; hard form: integrate twice to find the time omega becomes zero
  anchor: jee-hostserver001-1l6jk2emh (hard, 2022)
- **RM28c Pivoted or suspended body just released: alpha = net torque about the pivot / I about the pivot** (level 3, real E/M/H 0/1/2, n=3, 2019-26: 3, last 2026, imp 1.669, picture yes 67%: rod held by strings or pivot with masses and the position of the cut or release)
  idea: At the instant of release take the torques of the weights (or other forces) about the pivot and divide by the total I about that pivot; the hinge or string force then comes from M a_cm; a restoring torque proportional to the angle gives angular SHM. | trap: I about the COM instead of the pivot; opposing torques added; tension taken as mg/2 after one string is cut.
  variants: rod suspended by two strings, one cut: alpha and tension; massless rod with masses at the ends, released from horizontal: initial alpha; hard form: alpha about the pivot with the tension found from the COM acceleration
  anchor: pyq-jm-2026-01-21-s1-q34 (hard, 2026, picture)
- **RM29 Blocks on a string over or round a massive pulley (wound wheel, Atwood machine with a heavy pulley)** x2 (level 3, real E/M/H 0/5/2, n=8, 2019-26: 7, last 2026, imp 5.047, picture yes 57%: two blocks over a pulley of marked mass and radius)
  idea: The pulley has inertia, so the tensions differ from mg and from each other: use a = alpha R with (T1 - T2) R = I alpha and Newton's law for each block, or energy m g h = 1/2 m v^2 + 1/2 I w^2 (all blocks plus pulley). | trap: Taking tension = mg or equal tensions on both sides; leaving out the pulley's rotational KE; wrong I for a rim-with-spokes pulley.
  variants: Atwood machine with a disc pulley: acceleration; wheel with a string and block: tension; two blocks on a pulley with a rim and rods; hard form: pulley of large mass with two unequal blocks, tension on each side
  anchor: pyq-jm-2022-06-28-s2-phy-29 (medium, 2022, picture)

### Work, power and energy in rotation
- **RM30a Work and power of a torque: W = tau theta = change in 1/2 I w^2, P = tau w** (level 2, real E/M/H 1/3/0, n=4, 2019-26: 4, last 2025, imp 2.419, picture depends 25%)
  idea: Work by a torque = tau x angle (force x length of cord unwound) = gain in rotational KE; power = tau w; from K(theta) or theta(t) get tau and alpha by differentiating. | trap: Power as tau alpha; the cord length taken as the angle; forgetting to evaluate w at the instant asked.
  variants: work done by a torque = change in rotational KE; power = torque x omega; constant torque for given turns
  anchor: jee-hostserver001-ANiozDvSSiYK3aYNBxrC5 (easy, 2019)
- **RM30b Pivoted rod or disc swinging or falling: energy with I about the pivot** (level 2-3, real E/M/H 0/3/1, n=5, 2019-26: 4, last 2026, imp 2.22, picture yes 50%: rod or disc on a pivot with its release position)
  idea: Loss of gravitational PE of the centre of mass (and of any attached mass) = 1/2 I_pivot w^2; the drop is that of the COM, not of the tip. | trap: I about the COM for a pivoted body; height of the tip used; an off-centre pivot (L/3) handled without the parallel axis theorem.
  variants: rod pivoted at a point, released from horizontal: omega at the bottom; disc pivoted at the edge: speed at the lowest point; pivot not at the end: I from the parallel axis
  anchor: pyq-jm-2019-01-09-s2-phy-02 (medium, 2019, picture)

## Angular Momentum

### Angular momentum of a particle
- **RM31a Angular momentum from given vectors: L = m (r x v)** (level 2, real E/M/H 1/4/2, n=7, 2019-26: 7, last 2026, imp 5.447, picture no 0%)
  idea: Differentiate r(t) for v if needed, then L = m (r x v) by the determinant about the origin; L is an axial vector (does not flip when r goes to -r). | trap: Dot product; v x r order; forgetting the mass; reading a t-dependent answer at the wrong time.
  variants: r(t) given: L = m r x v; L of a particle from vectors; change of sign of r: statements; hard form: r and v given as functions with time derivatives and then torque
  anchor: pyq-jm-2026-04-02-s1-q29 (medium, 2026)
- **RM31b Angular momentum as m v x perpendicular distance (straight line, projectile, relative to another body)** (level 2-3, real E/M/H 1/4/2, n=7, 2019-26: 7, last 2026, imp 5.38, picture depends 29%: projectile path with the point of reference marked or two cars on tracks)
  idea: L = m v d, with d the perpendicular distance from the reference point to the line of the velocity: line y = x + c, projectile at the top (m u cos(theta) H), a body seen from another moving body (relative velocity x separation), sum over a system. | trap: Using the distance to the particle instead of the perpendicular distance; the full u instead of u cos(theta) at the top; ground speed instead of relative speed.
  variants: cars on parallel tracks: L about a point is mv d; projectile: L about origin at max height or at landing; hard form: L about a point which changes with time
  anchor: jee-hostserver001-1lsgd0f2p (medium, 2024)
- **RM31c Relation between L, kinetic energy and omega: K = L^2/2I = L w/2** (level 2, real E/M/H 0/1/0, n=1, 2019-26: 0, last 2003, imp 0.006, picture no 0%)
  idea: For circular or fixed-axis motion L = I w and K = 1/2 I w^2, so L = 2K/w and K = L^2/2I; equal L means the smaller I has the larger K. | trap: Treating K as proportional to L; scaling only one of the two quantities when both change.
  variants: particle in circular motion, omega doubled, K halved: L ratio
  anchor: jee-hostserver001-KZnaV6RylgRhrevz (medium, 2003)
- **RM33 tau = dL/dt: when L changes direction (circular and conical motion)** (level 3, real E/M/H 1/1/1, n=4, 2019-26: 3, last 2021, imp 0.986, picture yes 67%: mass on a rod at an angle rotating about a vertical axis)
  idea: tau = dL/dt about the chosen point: L is constant about the circle's centre, but about another point on the axis its direction rotates, so a torque acts. | trap: Assuming L is constant whenever the speed is constant; evaluating about the wrong point.
  variants: L of a particle in a circle: changing direction, torque from tau = dL/dt; mass on a rotating rod at an angle: tau; hard form: conical motion with torque of gravity
  anchor: pyq-jm-2021-03-17-s1-q06 (medium, 2021, picture)

### Central forces and constant angular momentum
- **RM32 Central force and zero torque: L constant, areal velocity** (level 1-2, real E/M/H 2/1/0, n=4, 2019-26: 3, last 2025, imp 1.736, picture no 0%)
  idea: A central force has zero torque about its centre, so L is constant; areal velocity = L/2m; rotation persists when no torque acts. | trap: Thinking constant L needs a constant force; confusing L = const with L = 0.
  variants: central force: L constant; assertion-reason on areal velocity; statements on L and P
  anchor: jee-hostserver001-1lgvr89zh (easy, 2023)

### Conservation of angular momentum with changing moment of inertia
- **RM34 Conservation of angular momentum when moment of inertia changes** (level 2-3, real E/M/H 3/1/1, n=7, 2019-26: 5, last 2022, imp 1.461, picture no 0%)
  idea: With no external torque I w is constant: when masses move radially, are added or the I changes, w changes and KE is not conserved. | trap: Conserving KE; forgetting the added masses' m r^2 in the final I; a person's internal work changes KE.
  variants: ring or disc: mass drops or moves in, find the new omega; rod with beads moving along: change of omega; hard form: bead sliding out along a rotating rod, omega at the end
  anchor: jee-hostserver001-OcTjHmAdk2nhPme9embPM (medium, 2019)
- **RM35 Two bodies coupled on a common axis: common w and KE lost** (level 2, real E/M/H 5/2/0, n=7, 2019-26: 7, last 2024, imp 3.034, picture no 0%)
  idea: w_f = (I1 w1 + I2 w2)/(I1 + I2) by conservation of L; KE lost = 1/2 I1 I2 (w1-w2)^2/(I1+I2). | trap: Conserving KE; wrong sign when the discs rotate in opposite senses.
  variants: two discs coupled on a common axis: final omega; KE lost during coupling
  anchor: jee-hostserver001-1lsg70wif (easy, 2024)

### Particle striking a rigid body
- **RM36a Particle strikes a pivoted rod: conserve L about the pivot** (level 3, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2020, imp 0.524, picture yes 50%: rod pivoted with the striking mass at a marked distance)
  idea: The pivot gives an impulsive force, so only angular momentum about the pivot is conserved: m v d (perpendicular component) = (I_rod + m d^2) w; energy is used only for the swing afterwards. | trap: Conserving linear momentum; using the full velocity instead of its component perpendicular to the rod; leaving the stuck mass out of I.
  variants: block hits a pivoted rod and sticks: omega; mass hits rod on a pivot at the centre; hard form: rod pivoted at the end and collision off-centre
  anchor: jee-hostserver001-9nLXMWfGmnJhXCL0uDjgy2xukf23ezdn (hard, 2020, picture)
- **RM36b Impact or impulse on a free rod on a smooth surface: v_cm from p, w from L about the COM** (level 3-4, real E/M/H 0/1/2, n=3, 2019-26: 3, last 2026, imp 2.218, picture depends 33%: rod on a table with the points of impact)
  idea: No pivot: linear momentum gives v_cm, and angular momentum about the (new) centre of mass gives w = J d / I_cm; then time to turn = angle/w. | trap: I about the end as if pivoted; ignoring the shift of the COM when masses stick; forgetting that the COM also translates.
  variants: impulse on a free bar on a smooth table: v_cm and omega; two small masses hit and stick to a rod; hard form: impulse at a distance from the COM
  anchor: jee-hostserver001-1krpqef5y (hard, 2021)

### Angular momentum of a rigid body and τ = dL/dt
- **RM37a Angular momentum of a rolling body about a point on the ground: I_cm w + M v R** (level 3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2022, imp 0.41, picture yes 100%: rolling body with the reference point on the ground)
  idea: L about a ground point = spin part I_cm w + orbital part M v_cm x height of the centre, added with the right sense. | trap: Giving only I w; using I about the contact point and also adding M v R (double count).
  variants: rolling spherical shell: L about a point on the ground
  anchor: pyq-jm-2022-06-29-s1-phy-04 (medium, 2022, picture)

## Rolling Motion

### Friction and the start of pure rolling
- **RM37b Slipping to pure rolling: final speed and the time taken** (level 3-4, real E/M/H 0/0/1, n=2, 2019-26: 1, last 2026, imp 1.305, picture no 0%)
  idea: Kinetic friction mu M g acts until v = w R: either conserve L about the ground contact point (I w0 + M v0 R = same form at the end) for the final speed, or use a = -mu g with alpha = mu M g R / I and solve v = w R for the time. | trap: Conserving L about the centre or conserving KE; forgetting that friction speeds the spin up while it slows the centre (or the reverse).
  variants: cylinder or hoop slipping then rolling: final speed; time to start pure rolling; hard form: hoop with spin placed on a rough floor, time or speed at the start of pure rolling
  anchor: pyq-jm-2026-04-08-s2-phy-32 (hard, 2026)

### Kinetic energy of rolling bodies
- **RM38 Kinetic energy of a rolling body: translational versus rotational share** (level 2, real E/M/H 9/1/0, n=10, 2019-26: 10, last 2025, imp 5.327, picture no 0%)
  idea: K = 1/2 M v^2 (1 + k^2/R^2): the split depends only on shape (solid sphere 5:2, ring 1:1, solid cylinder 2:1). | trap: Using only 1/2 M v^2; using the wrong k^2/R^2.
  variants: fraction of KE that is rotational for sphere, disc, ring; ratio of linear to rotational KE; given angular momentum or ratio, find the rolling body
  anchor: jee-hostserver001-m6v426tx (easy, 2025)

### Rolling down an incline
- **RM39a Rolling down or up a rough incline: acceleration, time and order of arrival** x2 (level 2-3, real E/M/H 5/3/0, n=9, 2019-26: 8, last 2025, imp 4.605, picture no 12%: incline with the angle marked)
  idea: a = g sin(theta)/(1 + k^2/R^2), independent of mass and radius; time varies as sqrt(1 + k^2/R^2), so the smaller k^2/R^2 arrives first (sphere, disc, ring) and rolling takes longer than sliding. | trap: a = g sin(theta); letting mass or radius decide the order; inverting the ratio of times.
  variants: body rolling down a rough incline: a = g sin / (1 + k^2/R^2); order of reaching the bottom; time to reach the bottom with and without sliding
  anchor: jee-hostserver001-m6ulvpn1 (easy, 2025)
- **RM39b Rolling on an incline by energy: speed at the bottom and height climbed** (level 2-3, real E/M/H 1/6/0, n=7, 2019-26: 7, last 2026, imp 4.837, picture depends 29%: incline or curved path with heights)
  idea: M g h = 1/2 M v^2 (1 + k^2/R^2): v^2 = 2 g h/(1 + k^2/R^2) going down and h = v^2 (1 + k^2/R^2)/2g going up; the height reached identifies the body. | trap: Leaving out the rotational KE (h = v^2/2g); the body with larger k^2/R^2 climbs higher, not lower; ring versus disc factors mixed.
  variants: speed at the bottom by energy; height reached up a rough incline; curved path: v at a height
  anchor: jee-hostserver001-lv0vy02i (easy, 2024)
- **RM40 Smooth incline exception: no friction, no torque, spin unchanged** (level 2, real E/M/H 0/1/0, n=2, 2019-26: 1, last 2024, imp 0.645, picture yes 100%: incline with bodies released)
  idea: Without friction nothing changes the spin: every shape slides with a = g sin(theta), and a rolling body moving onto a smooth incline converts only its translational KE (h = v^2/2g). | trap: Applying the rolling factor (1 + k^2/R^2); converting the rotational KE into height.
  variants: frictionless incline: spin unchanged, only translation; bodies released on a smooth incline: order of arrival
  anchor: pyq-jm-2024-02-01-s2-phy-05 (medium, 2024, picture)

### Rolling under an external force: pulled wheel, spool and yo-yo
- **RM41 Rolling under an applied force or string (spool, yo-yo, pulled wheel)** (level 3, real E/M/H 0/3/2, n=5, 2019-26: 5, last 2026, imp 3.197, picture yes 80%: wheel or sphere on a surface with the force at a marked point)
  idea: Write F and friction equations (or torque about the contact point) with a = alpha R; a yo-yo/cylinder on a string uses the contact point or energy with 1/2 M v^2 (1 + k^2/R^2). | trap: Wrong direction or size of friction; taking torque about the centre without friction.
  variants: spool or yo-yo pulled by a string; sphere pulled by a force at the top: a and friction; hard form: force at a height with the direction of friction to be found
  anchor: pyq-jm-2025-04-03-s1-phy-19 (medium, 2025, picture)

## ?

### ?
- **RM43 Perpendicular axis theorem for a lamina: I_z = I_x + I_y** (level 2, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture depends 0%)
  idea: For a flat body only, with x and y in its plane and all three axes through one point: gives disc/ring about a diameter, a square plate about its diagonal or an in-plane central axis (all M a^2/12). | trap: Applying it to a solid (sphere, cylinder); axes not meeting at one point; taking the diagonal value different from the central in-plane value.
  variants: lamina: I_z = I_x + I_y, find I about another in-plane axis
- **RM44 Friction needed for rolling on an incline (minimum mu, size and direction)** (level 3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: For rolling without slipping f = M g sin(theta)/(1 + R^2/k^2), static and up the incline whether the body goes up or down; this needs mu >= tan(theta)/(1 + R^2/k^2). | trap: f = mu M g cos(theta); reversing the friction when the body rolls upward; saying friction does work in pure rolling.
  variants: minimum mu for rolling on an incline
- **RM45 Toppling versus sliding of a block (where the normal reaction acts)** (level 3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture yes 0%: block with a force applied at a height)
  idea: A block pushed at height h slides when F = mu M g and topples about the far edge when F h = M g (half the base); whichever needs the smaller force happens first (on an incline: tan(theta) = mu versus base/height). | trap: Keeping the normal reaction at the centre; taking torques about the centre instead of the tipping edge.
  variants: block on a rough floor pushed by a force: topple or slide first

## Ranked by importance

1. RM24 Moment of inertia of joined extended bodies about a common axis (10.722)
2. RM19 Mass and size scaling of moment of inertia (6.85)
3. RM31a Angular momentum from given vectors: L = m (r x v) (5.447)
4. RM31b Angular momentum as m v x perpendicular distance (straight line, projectile, relative to another body) (5.38)
5. RM38 Kinetic energy of a rolling body: translational versus rotational share (5.327)
6. RM28a Constant torque on a wheel: tau = I alpha with rotational kinematics (5.267)
7. RM10 Elastic collision in one dimension (5.111)
8. RM29 Blocks on a string over or round a massive pulley (wound wheel, Atwood machine with a heavy pulley) (5.047)
9. RM39b Rolling on an incline by energy: speed at the bottom and height climbed (4.837)
10. RM39a Rolling down or up a rough incline: acceleration, time and order of arrival (4.605)
11. RM22 Parallel axis theorem for a single body (3.943)
12. RM21 Radius of gyration (3.913)
13. RM17 Rotational equilibrium: balance of moments (metre scale, rod on strings, ladder, cylinder over a step) (3.708)
14. RM07 Momentum-kinetic energy relation K = p^2/2m (3.697)
15. RM15a Rotational kinematics: equations for constant alpha, calculus for variable alpha (3.565)
16. RM01b Motion of the COM: v_cm, a_cm and the COM staying put under internal forces (3.554)
17. RM08 Conservation of momentum: recoil, explosion, separation (no sticking) (3.508)
18. RM16a Torque about the origin: r x F (vectors or r F sin theta) (3.448)
19. RM12 2D momentum conservation by components (merging, splitting, glancing) (3.397)
20. RM09a Perfectly inelastic collision: common velocity and KE lost (3.391)
21. RM23 Moment of inertia of a system of point masses (3.382)
22. RM06a Impulse of a single impact = change of momentum (rebound, oblique hit, F-t area) (3.339)
23. RM41 Rolling under an applied force or string (spool, yo-yo, pulled wheel) (3.197)
24. RM01a COM position of discrete particles (3.181)
25. RM35 Two bodies coupled on a common axis: common w and KE lost (3.034)
26. RM30a Work and power of a torque: W = tau theta = change in 1/2 I w^2, P = tau w (2.419)
27. RM18 Standard moment of inertia values and comparisons (2.287)
28. RM20 Wire or rod bent into a ring or semicircle (2.249)
29. RM30b Pivoted rod or disc swinging or falling: energy with I about the pivot (2.22)
30. RM36b Impact or impulse on a free rod on a smooth surface: v_cm from p, w from L about the COM (2.218)
31. RM03 COM of a body with a cavity or cut-out (negative mass) (2.076)
32. RM09b Collision followed by a swing, projectile or free fall (ballistic pendulum) (1.964)
33. RM14 Common velocity at maximum compression or maximum height (spring, wedge) (1.947)
34. RM32 Central force and zero torque: L constant, areal velocity (1.736)
35. RM05 COM by integration for non-uniform density (1.672)
36. RM28c Pivoted or suspended body just released: alpha = net torque about the pivot / I about the pivot (1.669)
37. RM25 Moment of inertia of a body with a hole or cut-out (1.64)
38. RM34 Conservation of angular momentum when moment of inertia changes (1.461)
39. RM16b Torque about a point other than the origin (1.43)
40. RM37b Slipping to pure rolling: final speed and the time taken (1.305)
41. RM13 2D elastic collision with target at rest (1.282)
42. RM42 Kinetic energy of a system = KE of the COM + KE relative to the COM (1.25)
43. RM02 COM of a composite lamina (pieces added) (1.121)
44. RM16c Torque: definition and direction statements (1.006)
45. RM33 tau = dL/dt: when L changes direction (circular and conical motion) (0.986)
46. RM26 Moment of inertia by integration for non-uniform density (0.891)
47. RM06b Force of a steady stream: F = (number per second) x (change of momentum of each) (0.729)
48. RM11 Coefficient of restitution: partly elastic impact and rebound heights (0.68)
49. RM04 COM of standard uniform shapes (recall) (0.676)
50. RM40 Smooth incline exception: no friction, no torque, spin unchanged (0.645)
51. RM15b Linear-angular link v = omega r (belt-connected wheels, particles on circles) (0.537)
52. RM36a Particle strikes a pivoted rod: conserve L about the pivot (0.524)
53. RM28b Time-varying torque: integrate alpha(t) (reversal of rotation) (0.445)
54. RM37a Angular momentum of a rolling body about a point on the ground: I_cm w + M v R (0.41)
55. RM27 Minimum moment of inertia at fixed mass (optimisation) (0.396)
56. RM15c Velocity of a point on a rolling wheel (pure rolling v = omega R) (0.328)
57. RM31c Relation between L, kinetic energy and omega: K = L^2/2I = L w/2 (0.006)
58. RM43 Perpendicular axis theorem for a lamina: I_z = I_x + I_y (0)
59. RM44 Friction needed for rolling on an incline (minimum mu, size and direction) (0)
60. RM45 Toppling versus sliding of a block (where the normal reaction acts) (0)
