# Laws of Motion (Physics): type map, 39 types

Real JEE Main 2019-26: 122 questions, easy/medium/hard 40/38/22 %, pictures 26%. Anchors (37 types): 41/38/22 %. In scope 39 types, 12 asked twice -> 51 questions if every type is asked; pictures: yes 8 types, depends 7.

Reviewer verdict: major fixes. Splits: LM04 (F(t) vs F(v)/F(x)), LM07 (balloon upthrust), LM15 (belt), LM19 (curved surface), LM20 (horizontal pseudo force: both hard 2026 items). Moves: Q029/Q034 time-ratio into LM17, Q083 into LM09, Q003 into LM01, Q076 into LM10 (LM11 now static friction self-adjusting). Added rotor (Q125, Q130), banked road with friction and string-cut spring. test_count 3-4 fixed to 2. Recoil/explosion and impulse rebound are in the rotational-motion map (RM08, RM06a); non-uniform circular motion and banking PYQs sit in the motion-in-a-plane pool, which needs its own map. Unsure: rocket/dust sweep (LM05) after rationalisation, kept. LM26/LM27 are circular kinematics Bhokal filed here. Teacher check: LM08 kept apart from LM09 (asked 4 times).

Level = band 1-4 by the level rule; real E/M/H = Bhokal difficulty of the type's real questions (easy 1-2, medium 3, hard 4-5). Picture: yes = draw it; depends = only when the set-up must be seen; no = words. x2 = ask twice in a chapter test.

## Newton's laws, lifts and equilibrium

### Newton's first and third laws: free-body diagram, inertia and action–reaction pairs
- **LM01 Zero net force: a support or a light link carries the whole load (first and third laws)** (level 1-2, real E/M/H 2/0/0, n=3, 2019-26: 2, last 2024, imp 1.056, picture no 0%)
  idea: At rest or at constant velocity the net force is zero, so a support or a light link (spring balance, chain) passes on the whole weight below it, and the total contact force on a body equals its weight | trap: Splitting the load between two balances in series, leaving out the chain's own weight, or giving only the normal reaction as the contact force on a rough slope
  variants: two light spring balances hung in series: both read the full weight; chain of mass m carrying a weight W: the branch pulls with W + mg; block sliding at constant velocity down a rough incline: total contact force = mg; action-reaction pairs act on different bodies and never cancel
  anchor: jee-hostserver001-lvb29599 (easy, 2024)

### Second law with a constant force: acceleration, velocity and displacement
- **LM02 Constant net force: a = F/m, then kinematics (vector force by components)** x2 (level 1-3, real E/M/H 9/1/0, n=10, 2019-26: 10, last 2026, imp 5.332, picture no 0%)
  idea: a = F/m, then use kinematics; with a vector force handle i, j (k) separately and add vectors for the net force | trap: Using the force magnitude where a component is needed; forgetting the force stops (new motion with the old speed)
  variants: level 1: net of two vector forces, acceleration; level 2: vector force from rest, position r = (1/2) a t^2 by components (ratio a/b of coordinates); level 2: bullet stopped in a wall or block by a mean resistance; level 2: body moving in the xy-plane enters a constant force along z: components independent; level 3: force acts for a time, then ceases and the body coasts a given distance
  anchor: jee-hostserver001-1lds9gcsm (medium, 2023)

### Second law with a variable force: F = dp/dt and force depending on velocity or position
- **LM03 Force from a given motion (F = ma, F = dp/dt, F = -kx)** (level 2-3, real E/M/H 1/3/0, n=5, 2019-26: 4, last 2025, imp 2.673, picture no 0%)
  idea: Differentiate the given v(t), x(t), p(t) or v(x) (a = v dv/dx) to get acceleration or force | trap: Using v/x directly, or v dv/dx wrongly
  variants: v(t) vector, force at an instant; v(x) = k sqrt(x): a = v dv/dx; momentum p(t) given as vector; force and angle to p; F = -kx initial acceleration
  anchor: jee-hostserver001-m9ejm6t2 (medium, 2025)
- **LM04a Time-dependent force F(t): integrate for velocity and position** (level 2-3, real E/M/H 0/2/0, n=2, 2019-26: 2, last 2026, imp 1.578, picture no 0%)
  idea: dv = F(t) dt / m: integrate once for velocity (the impulse) and again for position, component by component | trap: Using v = at with an instantaneous a; forgetting the starting values; mixing up the i and j components
  variants: F = F0[1 - ((t - T)/T)^2] from rest: speed when the force stops; vector force F = (4t^3 i - 3t j) from the origin: v and r after 2 s
  anchor: pyq-jm-2026-01-21-s1-q38 (medium, 2026)
- **LM04b Force depending on velocity or position: separate variables and integrate** x2 (level 3-4, real E/M/H 0/0/4, n=5, 2019-26: 4, last 2021, imp 1.169, picture no 0%)
  idea: Write m dv/dt = F(v) or m v dv/dx = F(x), separate the variables and integrate with the right limits | trap: Treating the force as constant; using dv/dt where v dv/dx is needed; wrong sign of drag on the way up
  variants: level 3: damping force proportional to x^2: distance where the particle stops; level 4 (hard): ball thrown up with drag m k v^2: maximum height (log) or time to the top (arctan); level 4 (hard): force k(v_y i + v_x j): which quantity stays constant; level 4 (hard): empirical law F = R v / t^2 from rest: which plot is a straight line
  anchor: jee-hostserver001-SnyVgljqbBEkhYYC5Y1klrnkrah (hard, 2021)

## Impulse and momentum

### Momentum conservation: recoil, explosions and rocket propulsion
- **LM05 Variable mass and continuous jets: thrust, dust sweep, water jet** (level 2-4, real E/M/H 0/2/1, n=3, 2019-26: 3, last 2022, imp 0.999, picture depends 33%: water jet striking a block resting on a smooth plane)
  idea: F = d(mv)/dt = v dm/dt (+ m dv/dt): force from mass gained or lost per second | trap: Using F = ma with constant m
  variants: level 2: water jet striking a block: force = (dm/dt) v, then a = F/m; level 3: rocket rate of burning for a given acceleration: u dm/dt = m(g + a); level 4 (hard): spaceship sweeping dust with dm/dt = b v^2: deceleration = b v^3 / M
  anchor: jee-hostserver001-1ktaf4evo (medium, 2021)

### Impulse and average force: J = FΔt = Δp
- **LM06 Impulse and average force: J = F dt = change in momentum** (level 1-2, real E/M/H 2/0/0, n=2, 2019-26: 2, last 2024, imp 1.28, picture no 0%)
  idea: Average force = change in momentum / time; sign of velocity reversal | trap: Using the speed, not the change of velocity (a rebound doubles it); giving the force on the hand a different size from the force on the ball
  variants: catching a cricket ball in 0.1 s: average force; ball rebounding from a wall: change of momentum 2mv (oblique hit: 2mv cos theta); force-time graph: impulse = area under it
  anchor: jee-hostserver001-lsams161 (easy, 2024)

## Newton's laws, lifts and equilibrium

### Vertical acceleration: apparent weight in a lift and tension in a lifting rope
- **LM07a Apparent weight in a lift: normal reaction, spring balance, rope tension** x2 (level 1-2, real E/M/H 6/0/0, n=7, 2019-26: 6, last 2023, imp 2.402, picture no 17%)
  idea: N (or T) = m(g + a) when the acceleration is upward and m(g - a) when it is downward; the sign comes from the acceleration, not the velocity | trap: Taking the sign from the direction of motion; uniform velocity still means true weight
  variants: person on a spring balance in a lift descending with a; block presses with a quarter of its weight: a = 3g/4 downward; monkey climbing down then up a rope with a breaking tension: which phase breaks it; statements: lift at uniform speed, weight loss situations; block with cylinders on a floor going down with a: normal reaction
  anchor: jee-hostserver001-1ldyei7ng (easy, 2023)
- **LM07b Balloon with a constant upthrust: mass to release for a new acceleration** (level 3-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2025, imp 2.0, picture no 0%)
  idea: The upthrust stays the same when mass is released: U - Mg = Ma and U - (M - m)g = (M - m)a'; solve for m | trap: Changing the upthrust with the mass; using the same sign of a when the balloon turns from descending to ascending
  variants: level 3: balloon rising with a, release mass so it rises with 3a: m = 2Ma/(3a + g); level 4 (hard): balloon descending with a, release mass so it rises with a: m = 2Ma/(g + a)
  anchor: jee-hostserver001-m6rju9w4 (hard, 2025)

### Equilibrium of a particle: tension in strings, Lami's theorem and triangle of forces
- **LM08 Equilibrium under a horizontal pull on a suspended mass** (level 2-3, real E/M/H 2/2/0, n=4, 2019-26: 4, last 2024, imp 1.521, picture depends 25%: mass hanging from a rope pulled sideways at its midpoint, angle of the upper half marked)
  idea: Vertical: T cos(theta) = mg, horizontal: F = mg tan(theta); angle from the rope geometry (midpoint, length) | trap: Taking the tension as mg; wrong angle from rope length
  variants: horizontal force at the midpoint of a rope of given length; force given, find angle or tension
  anchor: pyq-jm-2022-06-27-s2-phy-21 (medium, 2022)
- **LM09 Concurrent forces in equilibrium: components, Lami's theorem, removing one force** x2 (level 2-3, real E/M/H 2/4/0, n=7, 2019-26: 6, last 2026, imp 4.586, picture yes 50%: force diagram with angles marked, or a body hung by two strings at given angles)
  idea: Net force is zero: resolve along two axes or use Lami's theorem; if one force is removed, the rest add up to a force equal and opposite to it | trap: Pairing an angle with sin instead of cos; taking the resultant of the remaining forces as their arithmetic sum
  variants: body hung by two strings at given angles: T1 and T2; four forces at a point in equilibrium: ratio of two of them; extra force (size and angle) needed to make the net force zero; three forces in equilibrium (two perpendicular), one removed: acceleration = removed force / m; flexible chain hanging between two supports at the same level: equilibrium of each half gives the tension at the lowest point
  anchor: pyq-jm-2022-07-25-s1-phy-22 (medium, 2022, picture)

## Friction on level surfaces

### Friction on a horizontal surface: laws of friction, push or pull and stopping
- **LM10 Friction with kinematics on level ground: stopping, or pulled against kinetic friction** (level 1-3, real E/M/H 3/1/0, n=6, 2019-26: 4, last 2024, imp 2.089, picture no 0%)
  idea: Net force = applied force minus mu_k N (friction alone when coasting, a = mu g); then the kinematics equations give the distance, time or mu | trap: Including the mass in the stopping distance; using mu_s once the body slides; forgetting the applied force when finding mu_k
  variants: level 1: block given a speed on ice, stops in 10 s: mu; level 2: car braking with mu_k: stopping distance; level 3: 30 N pull on a 5 kg block, 50 m in 10 s from rest: mu_k
  anchor: jee-hostserver001-1ldog12tq (medium, 2023)
- **LM11 Static friction adjusts itself; laws of friction** (level 1-2, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2024, imp 0.64, picture no 0%)
  idea: Below the limit, static friction equals the applied force, not mu_s N; limiting and kinetic friction depend on the surfaces and N, not on the area of contact | trap: Writing f = mu_s N when the block has not started to slip; thinking friction grows with contact area
  variants: block on a floor, push below mu_s m g: friction equals the push; statements on area and material dependence of static and kinetic friction; rolling < kinetic < static; graph of friction against applied force: rises along f = F, peaks at mu_s N, drops to mu_k N
  anchor: jee-hostserver001-jaoe38c1lscp0asi (easy, 2024)
- **LM12 Friction with a pushed or pulled force at an angle** (level 3-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2021, imp 0.655, picture depends 50%: force at an angle on a block)
  idea: Normal reaction changes with the angle (N = mg -/+ F sin theta); least force and the angle for motion (tan theta = mu) | trap: Keeping N = mg
  variants: force F at angle theta, find acceleration with mu_k; minimum force to move with mu = 1/sqrt(3): tan(theta) = mu
  anchor: jee-hostserver001-j7I5v9bYH91okIx0rT1kmkccxva (hard, 2021)
- **LM13 Chain partly hanging over a table edge (friction)** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2022, imp 0.41, picture no 0%)
  idea: Weight of hanging part balances limiting friction on the part on the table: mu (L - x) = x | trap: Treating the whole chain's weight
  variants: maximum hanging length with static mu
  anchor: pyq-jm-2022-06-25-s1-phy-21 (medium, 2022)

### Friction on a vertical wall: blocks pressed against a wall
- **LM14 Friction on a vertical wall** (level 1-2, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2021, imp 0.328, picture no 0%)
  idea: Friction balances weight; N = applied horizontal force: F = mg/mu | trap: Writing friction = mu F when the press is above the minimum (static friction then just equals mg); forgetting that friction acts upward
  variants: minimum horizontal force to hold a block on a wall
  anchor: jee-hostserver001-i3P2ASD0HG6OP48b8X1klriunvk (easy, 2021)

### Stacked blocks and moving surfaces: friction on a belt, plank or truck and the no-slip condition
- **LM15a Stacked blocks: no-slip limit and maximum force** x2 (level 2-3, real E/M/H 2/2/0, n=4, 2019-26: 4, last 2022, imp 1.275, picture yes 100%: two blocks stacked on a table, force F on one block, mu between blocks marked)
  idea: The block not pushed can get at most a = mu_s g from friction; the whole system moves with that a, so F_max = (m + M) mu_s g (plus floor friction if the table is rough) | trap: Using the pushed block's mass for the limiting acceleration; forgetting the floor friction on the lower block
  variants: level 2: force on the lower block, smooth table: maximum force to move together; level 3: force on the lower block, rough table too; level 3: force on the upper block: when do they move together, and the accelerations once it slips
  anchor: pyq-jm-2021-03-17-s1-q30 (easy, 2021, picture)
- **LM15b Body on a moving belt or truck: friction acts until the speeds match** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2022, imp 0.41, picture no 0%)
  idea: Kinetic friction gives the body a = mu g toward the belt's speed; it slips until the speeds are equal, slip distance relative to the belt = v^2/(2 mu g) | trap: Taking the body's ground displacement as the slip on the belt; giving friction the direction of the belt's motion relative to the ground in the wrong frame
  variants: bag dropped gently on a conveyor belt at 2 m/s: slip distance; box on the floor of an accelerating truck: largest acceleration without slipping, or how far it slides back
  anchor: jee-hostserver001-1l6jh0kik (medium, 2022)

## Inclined planes, wedges and pseudo forces

### Block on an incline: acceleration, μ from motion and the force that just moves or holds it
- **LM16 Block on a rough incline: acceleration and mu from the slide** (level 2-4, real E/M/H 0/2/1, n=4, 2019-26: 3, last 2025, imp 2.089, picture depends 33%: two inclined planes meeting at the top point)
  idea: Down the slope a = g(sin theta - mu cos theta), up the slope the retardation is g(sin theta + mu cos theta); find mu, a or the force from the given motion | trap: Wrong sign of friction when going up; using sin for cos
  variants: level 2: mu from a given acceleration down the slope (g/4 at 30 degrees, g/2 at 60 degrees); level 3: external force to take the body up with the same acceleration; level 4 (hard): projected up one incline just to reach the top, then slides down a second incline: total time
  anchor: jee-hostserver001-m9e5j8ub (medium, 2025)
- **LM17 Time ratio over the same length of incline: t is proportional to 1/sqrt(a), giving mu** x2 (level 3-4, real E/M/H 0/2/4, n=7, 2019-26: 6, last 2026, imp 4.475, picture no 0%)
  idea: Same distance from rest, so (t1/t2)^2 = a2/a1; put a = g(sin theta -/+ mu cos theta) and solve for mu | trap: Using the time ratio instead of its square; using the same acceleration for going up and coming down
  variants: level 3: rough and smooth 45 degree inclines, rough takes n times as long (or 50% more, or t against t/2): mu = 1 - 1/n^2; level 3: smooth 30 degree incline takes T, rough takes alpha T; level 4 (hard): body launched up a rough incline, ascent takes half the time of descent: (sin + mu cos)/(sin - mu cos) = 4
  anchor: jee-hostserver001-lv3ve86t (hard, 2024)
- **LM18 Force that holds or just moves a block on an incline** x2 (level 2-4, real E/M/H 0/3/1, n=4, 2019-26: 4, last 2026, imp 2.079, picture yes 75%: block on incline with applied force)
  idea: Limiting friction acts down the slope when about to move up and up the slope when about to slip down; max and min force | trap: Friction direction in the two extreme cases
  variants: level 2: minimum horizontal force to hold a block on a smooth incline: F = mg tan theta; level 3: small force on a block at rest on a rough incline: static friction just balances, not mu N; level 3: force to push a block down without acceleration when mu > tan theta; level 4 (hard): block stays at rest up to 2 N down and 10 N up the slope: the difference gives mg sin theta, the sum gives friction, hence mu
  anchor: pyq-jm-2022-06-25-s2-phy-23 (medium, 2022, picture)

### Angle of repose and limiting equilibrium on a slope or curved surface
- **LM19a Angle of repose on a straight incline: tan theta = mu_s** (level 1-2, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2024, imp 0.64, picture no 0%)
  idea: A block is just about to slide when mg sin theta = mu_s mg cos theta, so tan theta = mu_s | trap: Using sin theta or cos theta for mu; making mu depend on the mass
  variants: brick begins to slide at 45 degrees: mu_s; largest angle at which a block stays at rest for a given mu
  anchor: jee-hostserver001-lv2erypp (easy, 2024)
- **LM19b Limiting equilibrium on a curved surface: slope dy/dx = mu** (level 3-4, real E/M/H 0/1/2, n=4, 2019-26: 3, last 2024, imp 1.299, picture no 0%)
  idea: On a curve the local slope tan theta = dy/dx (or comes from the radius in a bowl); the block can rest up to where the slope equals mu, then find the height | trap: Putting the height or x in place of the slope; forgetting the slope is a derivative
  variants: level 3: insect in a hemispherical ditch: height where it starts slipping; level 4 (hard): surface y = x^2/4 or y = x^3/6 with mu = 0.5: maximum height without slipping
  anchor: jee-hostserver001-1lsg5qj2q (hard, 2024)

### Pseudo force: effective gravity and a block on an accelerating or free wedge
- **LM20a Vertically accelerating frame: effective gravity g +/- a** (level 2-3, real E/M/H 0/1/0, n=3, 2019-26: 1, last 2022, imp 0.522, picture no 0%)
  idea: In a lift or rocket accelerating vertically, replace g by g + a (up) or g - a (down); at uniform velocity nothing changes | trap: Adding a pseudo force at uniform velocity; thinking the friction angle tan theta = mu changes with g_eff
  variants: ball dropped in a lift descending with a: acceleration seen from the lift and from the ground; rocket accelerating at 2g: minimum mu for an object on an incline inside (still tan theta); incline inside a lift moving at uniform velocity: time to slide when the angle changes
  anchor: jee-hostserver001-1l6kmjisk (medium, 2022)
- **LM20b Horizontally or sloping accelerating frame: pseudo force -m a0 resolved with gravity** x2 (level 3-4, real E/M/H 0/0/3, n=3, 2019-26: 3, last 2026, imp 2.828, picture yes 67%: wedge or cube with its acceleration a0 marked and the block(s) on it)
  idea: In the accelerating frame add -m a0 opposite to the frame's acceleration, then resolve it with mg along and across the surface (or combine to a tilted g_eff) | trap: Putting the pseudo force along the frame's acceleration; forgetting it changes the normal reaction and so the friction
  variants: level 3: wedge accelerated so a block on it does not slide: a0 = g tan theta; level 4 (hard): block sliding down a smooth incline that accelerates at a0: time to reach the bottom; level 4 (hard): bob in a car accelerating up an incline: angle of the string; level 4 (hard): two blocks over a pulley on an accelerating cube, one on a rough side face: mu or a0 for no relative motion
  anchor: pyq-jm-2026-01-28-s2-q36 (hard, 2026, picture)

## Connected bodies, pulleys and springs

### Springs: Hooke's law, spring balances, series and parallel, sudden release
- **LM21 Hooke's law: F = kx, natural length from two loads, cut spring** (level 1-2, real E/M/H 2/0/0, n=2, 2019-26: 2, last 2025, imp 1.21, picture no 0%)
  idea: Extension is proportional to tension; a spring cut into pieces has k inversely proportional to each piece's length | trap: Assuming the cut pieces keep the old k; treating elongations at two tensions as if the natural length were known
  variants: elongations x1 and x2 at tensions 5 N and 7 N: tension for a combined elongation; spring cut into pieces in ratio n : 1: k1/k2 = 1/n
  anchor: jee2025-jee_main_2025_2301_s2_q30 (easy, 2025)
- **LM34 String cut in a spring-block system: spring force does not change at that instant** (level 2-3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture depends 0%: blocks hanging from a spring and a string)
  idea: Just after a string is cut its tension vanishes, but a spring keeps its extension and force for that instant; write F = ma for each block with the new forces | trap: Setting the spring force to zero too, or giving every block acceleration g
  variants: two blocks hung by a spring from a string: string above cut, accelerations of both just after; block held by a spring and a string at an angle: string cut, acceleration just after

### Atwood machine: two masses or a uniform chain over a pulley
- **LM22 Atwood machine: two masses or a chain over a pulley** x2 (level 2-3, real E/M/H 3/2/0, n=5, 2019-26: 5, last 2026, imp 3.349, picture depends 20%: two masses over a fixed pulley, the heavier one at a height above the ground)
  idea: a = (m2 - m1)g/(m1 + m2), T = 2 m1 m2 g/(m1 + m2); chain: net pull is the hanging imbalance | trap: Using the heavier weight for the tension
  variants: m2 twice m1: acceleration; given a = g/8 or g/sqrt(2): mass ratio; uniform chain over a pulley released with length l on one side; mass released from a height over a pulley: speed on striking the ground from a and v^2 = 2ah
  anchor: pyq-jm-2024-04-09-s1-phy-08 (easy, 2024)

### Block on a table or incline tied over a pulley to a hanging mass
- **LM23 Block on a table or incline tied over a pulley to a hanging mass** (level 2-3, real E/M/H 1/2/0, n=3, 2019-26: 3, last 2024, imp 1.69, picture yes 100%: blocks on a table or wedge with pulley)
  idea: Write F = ma for each body separately: common a and tension; friction included | trap: Using the hanging weight alone as the net force of the system
  variants: hanging 4 kg and sliding 40 kg block with mu; doubly inclined plane, both blocks on slopes with mu; block and trolley system
  anchor: pyq-jm-2024-02-01-s1-phy-18 (easy, 2024, picture)

### Pulley systems: string constraints, movable pulleys and a man pulling himself up
- **LM24 Pulley systems: string constraints and movable pulleys** x2 (level 3-4, real E/M/H 0/0/4, n=4, 2019-26: 4, last 2024, imp 1.787, picture yes 100%: pulley arrangement with strings)
  idea: String constraint relation between accelerations (movable pulley: a1 + a2 = 2 a_pulley type); then F = ma per body | trap: Taking all accelerations equal
  variants: movable pulley: block moves half (or twice) as fast as the pulley; time for a box to hit the ground; relation among a1, a2, a3, a4 in a given arrangement; three masses with a pulley on a big block: acceleration; man on a platform pulling the rope over a fixed pulley: the rope pulls the system twice
  anchor: pyq-jm-2024-01-30-s1-phy-02 (hard, 2024, picture)

### Bodies in contact or tied together on a surface: common acceleration, tension and contact ...
- **LM25 Bodies in contact or tied together: common acceleration, tension, contact force** (level 2-4, real E/M/H 1/0/1, n=2, 2019-26: 2, last 2024, imp 1.05, picture yes 100%: blocks in a row with a pulling force)
  idea: Common a = F/total mass; tension or contact force = F on all the bodies it pulls behind it | trap: Using the total force on part of the system
  variants: level 2: three blocks pulled by 80 N: tensions T1, T2; level 2: blocks in contact pushed: contact force = F times the mass ahead over the total; level 4 (hard): string of balls slipping over a smooth table edge: tension at a link when some balls hang
  anchor: pyq-jm-2024-01-30-s2-phy-17 (easy, 2024, picture)

## Circular motion and banking

### Uniform circular motion: centripetal acceleration and its direction
- **LM26 Uniform circular motion: centripetal acceleration and direction** (level 1-2, real E/M/H 3/0/0, n=5, 2019-26: 3, last 2023, imp 1.469, picture no 0%)
  idea: a = v^2/r = omega^2 r toward the centre; velocity tangent; vector form of a at a given angle | trap: Calling a tangent component present; mixing rpm and rad/s
  variants: false statement for constant angular speed; acceleration vector at point (R, theta); acceleration from revolutions per minute; direction of velocity at a given position
  anchor: jee-hostserver001-1ldsal8zn (easy, 2023)

### Distance and displacement on a circular path: arc length and chord
- **LM27 Distance and displacement on a circular path: arc and chord** (level 2-3, real E/M/H 0/2/0, n=2, 2019-26: 2, last 2024, imp 1.152, picture no 0%)
  idea: Arc = distance, chord = 2 r sin(theta/2); angle = 2 pi t/T | trap: Equating distance and displacement
  variants: displacement after 3 s of a 4 s period; clock hands: distance travelled by the tips in 30 min
  anchor: jee-hostserver001-lv5gsxza (medium, 2024)

### Friction as the centripetal force: flat curve and rotating disc
- **LM28 Friction as the centripetal force: flat curve and rotating disc** (level 1-2, real E/M/H 3/0/0, n=3, 2019-26: 3, last 2024, imp 1.562, picture no 0%)
  idea: mu m g >= m omega^2 r: maximum speed or omega, and position where it slips | trap: Thinking mass matters; wrong effect of halving omega
  variants: coin on a rotating disc: maximum omega; coin slips at 1 cm: new distance when omega is halved (r is proportional to 1/omega^2); car on a level curve: maximum speed sqrt(mu r g)
  anchor: jee-hostserver001-jaoe38c1lse6hrcw (easy, 2024)

### Horizontal circle: string tension, conical pendulum and banked track
- **LM29 Horizontal circle: string tension, conical pendulum, banking** x2 (level 2-3, real E/M/H 2/5/0, n=7, 2019-26: 7, last 2026, imp 4.964, picture no 14%)
  idea: T sin theta = m v^2/r, T cos theta = mg, so tan theta = v^2/(rg); breaking tension gives maximum speed or period; banked track height | trap: Treating T as mg; wrong radius (L sin theta)
  variants: stone whirled with a breaking tension: maximum speed; conical pendulum with given rotations per second: tension; bob in a car on a curve (54 km/h, 20 m): tan theta = v^2/(rg); train on a curve: height of the outer rail h = d v^2/(r g)
  anchor: pyq-jm-2024-02-01-s1-phy-07 (easy, 2024)

### Vertical circle: tension, normal reaction and minimum speed
- **LM30 Vertical circle: tension, minimum speed, energy at top and bottom** x2 (level 2-4, real E/M/H 1/4/3, n=8, 2019-26: 8, last 2026, imp 5.086, picture depends 25%: vertical circle with the angle of the string marked)
  idea: At the top: T + mg = m v^2/r and v_min = sqrt(gR); KE_bottom from energy conservation; tension changes with position | trap: Using the same tension everywhere; confusing v_min at bottom (sqrt(5gR))
  variants: level 2: uniform-speed whirling: tension largest at the bottom, least at the top; level 2: KE ratio bottom to top with v_top = n sqrt(gR); level 3: string goes slack at a given angle above the horizontal: speed at the bottom; level 4 (hard): maximum to minimum tension in ratio 5 : 1: speed at the top; level 4 (hard): change in velocity vector from the lowest point to the horizontal position; level 4 (hard): bullet passes through a bob, which then just completes the circle
  anchor: jee-hostserver001-jaoe38c1lsfln4re (medium, 2024)
- **LM31 Leaving contact on a sphere: block slides from the top of a hemisphere** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2021, imp 0.328, picture yes 100%: hemisphere with block)
  idea: Contact is lost when N = 0: mg cos(theta) = m v^2/R together with energy conservation, giving cos(theta) = 2/3 from the vertical | trap: Using the minimum speed of the string case
  variants: height at which the block loses contact
  anchor: pyq-jm-2021-07-27-s2-phy-10 (hard, 2021, picture)

### Rotor: normal reaction as centripetal force, friction balancing the weight
- **LM32 Rotor (drum): normal reaction gives the centripetal force, friction holds the weight** (level 2-3, real E/M/H 1/1/0, n=2, 2019-26: 2, last 2026, imp 2.5, picture no 50%)
  idea: On the inner wall of a spinning drum N = m omega^2 R, and the body stays up if mu N >= mg, so omega_min = sqrt(g/(mu R)) | trap: Using friction as the centripetal force (the flat-disc idea); thinking the mass matters
  variants: minimum omega for a body to stay stuck to the wall; minimum omega given: find mu
  anchor: pyq-jm-2026-04-02-s2-q27 (easy, 2026)

### Banked road with friction: maximum and minimum safe speed
- **LM33 Banked road with friction: maximum and minimum safe speed** (level 3-4, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: On a banked curve friction acts down the slope at the maximum speed and up the slope at the minimum speed: v^2 = rg(tan theta +/- mu)/(1 -/+ mu tan theta) | trap: Keeping the friction direction the same for both limits; using tan theta = v^2/(rg) when friction is present
  variants: level 3: maximum safe speed on a banked road with mu; level 4 (hard): range of speeds, or the normal reaction, on a banked road with friction

## Ranked by importance

1. LM02 Constant net force: a = F/m, then kinematics (vector force by components) (5.332)
2. LM30 Vertical circle: tension, minimum speed, energy at top and bottom (5.086)
3. LM29 Horizontal circle: string tension, conical pendulum, banking (4.964)
4. LM09 Concurrent forces in equilibrium: components, Lami's theorem, removing one force (4.586)
5. LM17 Time ratio over the same length of incline: t is proportional to 1/sqrt(a), giving mu (4.475)
6. LM22 Atwood machine: two masses or a chain over a pulley (3.349)
7. LM20b Horizontally or sloping accelerating frame: pseudo force -m a0 resolved with gravity (2.828)
8. LM03 Force from a given motion (F = ma, F = dp/dt, F = -kx) (2.673)
9. LM32 Rotor (drum): normal reaction gives the centripetal force, friction holds the weight (2.5)
10. LM07a Apparent weight in a lift: normal reaction, spring balance, rope tension (2.402)
11. LM10 Friction with kinematics on level ground: stopping, or pulled against kinetic friction (2.089)
12. LM16 Block on a rough incline: acceleration and mu from the slide (2.089)
13. LM18 Force that holds or just moves a block on an incline (2.079)
14. LM07b Balloon with a constant upthrust: mass to release for a new acceleration (2.0)
15. LM24 Pulley systems: string constraints and movable pulleys (1.787)
16. LM23 Block on a table or incline tied over a pulley to a hanging mass (1.69)
17. LM04a Time-dependent force F(t): integrate for velocity and position (1.578)
18. LM28 Friction as the centripetal force: flat curve and rotating disc (1.562)
19. LM08 Equilibrium under a horizontal pull on a suspended mass (1.521)
20. LM26 Uniform circular motion: centripetal acceleration and direction (1.469)
21. LM19b Limiting equilibrium on a curved surface: slope dy/dx = mu (1.299)
22. LM06 Impulse and average force: J = F dt = change in momentum (1.28)
23. LM15a Stacked blocks: no-slip limit and maximum force (1.275)
24. LM21 Hooke's law: F = kx, natural length from two loads, cut spring (1.21)
25. LM04b Force depending on velocity or position: separate variables and integrate (1.169)
26. LM27 Distance and displacement on a circular path: arc and chord (1.152)
27. LM01 Zero net force: a support or a light link carries the whole load (first and third laws) (1.056)
28. LM25 Bodies in contact or tied together: common acceleration, tension, contact force (1.05)
29. LM05 Variable mass and continuous jets: thrust, dust sweep, water jet (0.999)
30. LM12 Friction with a pushed or pulled force at an angle (0.655)
31. LM11 Static friction adjusts itself; laws of friction (0.64)
32. LM19a Angle of repose on a straight incline: tan theta = mu_s (0.64)
33. LM20a Vertically accelerating frame: effective gravity g +/- a (0.522)
34. LM13 Chain partly hanging over a table edge (friction) (0.41)
35. LM15b Body on a moving belt or truck: friction acts until the speeds match (0.41)
36. LM14 Friction on a vertical wall (0.328)
37. LM31 Leaving contact on a sphere: block slides from the top of a hemisphere (0.328)
38. LM33 Banked road with friction: maximum and minimum safe speed (0)
39. LM34 String cut in a spring-block system: spring force does not change at that instant (0)
