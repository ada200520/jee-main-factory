# Work, Power and Energy (Physics): type map, 40 types

Real JEE Main 2019-26: 115 questions, easy/medium/hard 37/49/14 %, pictures 21%. Anchors (36 types): 36/50/14 %. In scope 40 types, 12 asked twice -> 52 questions if every type is asked; pictures: yes 5 types, depends 9.

Reviewer verdict: major fixes. Splits: WPE10 (kinematics-first / resistance work / force over part of the path), WPE22 (force from U vs energy diagram), WPE27 (force at a point vs critical slack/loop condition). Merges: WPE20 into WPE10a, WPE33 into WPE11. Moves: Q070 to WPE05 (CM of liquid), Q011/Q098 to WPE13, Q131 to WPE25, Q093 to WPE15. Added Q143 race type, stream power (v^3), and three collision types (NTA puts collisions in this unit; Bhokal files their PYQs under rotational-motion RM10-RM13, so a teacher should decide whether both chapter tests ask them). Unsure: Q143 figure orientation; WPE35 year. Q092 statement II is kinematics (mis-tag). WPE25 picture kept 'depends' although 5/8 draw (pendulum/hill ones are in words).

Level = band 1-4 by the level rule; real E/M/H = Bhokal difficulty of the type's real questions (easy 1-2, medium 3, hard 4-5). Picture: yes = draw it; depends = only when the set-up must be seen; no = words. x2 = ask twice in a chapter test.

## Work

### Work done by a constant force
- **WPE01 Dot-product work** (level 1-3, real E/M/H 3/1/0, n=5, 2019-26: 4, last 2026, imp 2.979, picture no 0%)
  idea: W = F.d with vectors: multiply matching components and add | trap: Using |F||d| instead of the dot product; with two forces, forgetting to add them first; with 'distance d along a direction', forgetting to turn the direction into a unit vector times d
  variants: F and d as i,j,k vectors; find an unknown component from W = 0 or a given W; two forces act together and the displacement is given as a distance along a direction (unit vector times distance)
  anchor: jee-hostserver001-m6rp63ri (easy, 2025)
- **WPE02 Work by a constant force at an angle (incline, friction, moving support)** x2 (level 1-4, real E/M/H 1/3/1, n=5, 2019-26: 5, last 2026, imp 3.545, picture depends 40%: block on an incline or rough floor with the force drawn at an angle, or the surface profile)
  idea: Only the component of each force along the displacement does work (W = F d cos a); find unknown forces first from the equilibrium or constant-velocity condition | trap: Forgetting that N = mg - F sin a changes the friction, or not seeing that static friction on a block carried up with a moving incline does positive work
  variants: equal work at two angles: ratio of forces (easy); pull at an angle with friction at uniform velocity: find F, then its work; push up an incline: work by each force (figure); constant velocity over a surface profile: applied force vs distance graph; hard: block at rest on an incline while the whole incline moves up at constant velocity; work by static friction (or normal force) in a time
  anchor: pyq-jm-2025-04-04-s2-phy-16 (medium, 2025)
- **WPE03 Sign of work and zero-work cases** (level 1-3, real E/M/H 1/1/0, n=4, 2019-26: 2, last 2023, imp 0.859, picture no 0%)
  idea: Work = F.d: negative if opposed, zero if perpendicular or no net displacement | trap: Treating lifting/lowering work by one force as the net work
  variants: gravity over a round trip; lowering at constant velocity; statements on sign of work; force perpendicular to velocity
  anchor: jee-hostserver001-1krsu3bwl (easy, 2021)

### Work done by a variable force
- **WPE04 Variable force: work = integral of F dx or signed area under the F-x graph** x2 (level 1-4, real E/M/H 6/3/1, n=11, 2019-26: 10, last 2025, imp 5.654, picture no 10%: F-x graph)
  idea: W = integral of F dx (or area under F-x graph, with sign) | trap: Using the force at the end point times the distance, or counting area below the x-axis as positive work
  variants: polynomial F(x) between two positions; find a constant in F(x) from a given work; vector force F = f(x) i + g(y) j between two points: integrate each component separately; F-x graph: triangle plus rectangle area (force falling linearly as the pusher tires); hard: rank four F-x graphs by total work, areas below the axis negative
  anchor: jee-hostserver001-m6ulvpu4 (medium, 2025)

### Work in everyday situations
- **WPE05 Work against gravity on an extended body: use the centre of mass of the part that moves (chain, cable, liquid)** (level 3-4, real E/M/H 0/2/1, n=4, 2019-26: 3, last 2022, imp 0.954, picture no 0%)
  idea: PE of an extended mass is m g h_cm, so the work equals the mass of the moving part times g times the rise (or fall) of that part's own centre of mass | trap: Using the whole mass or the whole length for the height change (a hanging 1/n part has its CM only L/2n below the edge)
  variants: pull the hanging part of a chain back onto the table; speed of a chain as it slides off a smooth table; hanging 1/n part: general formula MgL/2n^2; hard: two connected vessels level out; work done by gravity from the fall of the transferred water's centre of mass
  anchor: jee-hostserver001-1ktaftf6r (medium, 2021)
- **WPE06 Efficiency and energy conversion: energy supplied = useful work / efficiency** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 0, last 2016, imp 0.107, picture no 0%)
  idea: Find the useful mechanical work (n m g h, or m g h per second for power), then divide by the efficiency to get the food, fuel or electrical energy used | trap: Multiplying by the efficiency instead of dividing, or counting the lowering stroke as energy regained
  variants: fat burned by lifting a mass many times at 20% efficiency; electric power drawn by a pump of given efficiency that fills a tank at a height in a given time
  anchor: jee-hostserver001-kEGfJEfrcCXU58yX (medium, 2016)

## Kinetic energy and work-energy theorem

### Kinetic energy
- **WPE07 KE, momentum and speed relations** x2 (level 1-2, real E/M/H 7/0/0, n=7, 2019-26: 7, last 2024, imp 3.579, picture no 0%)
  idea: KE = p^2/2m = (1/2)mv^2: KE scales with v^2, equal p gives KE inverse to m, equal KE gives p proportional to root m | trap: Treating KE as proportional to v
  variants: equal momentum different masses; KE x36 then momentum percent rise; equal KE ratio of momenta; speed from KE fraction; percent KE lost by bullet; energy for u to 2u
  anchor: lvb29egr (easy, 2024)
- **WPE08 Order-of-magnitude KE estimate** (level 1, real E/M/H 2/0/0, n=2, 2019-26: 0, last 2008, imp 0.036, picture no 0%)
  idea: Estimate mass and speed from the real situation, KE = (1/2)mv^2 | trap: Using average speed of 10 m/s without a sensible mass
  variants: athlete running 100 m in 10 s
  anchor: VEKmSiNkuXyahSLy (easy, 2008)
- **WPE09 Circular orbit under a given force or potential** (level 3-4, real E/M/H 0/0/3, n=3, 2019-26: 0, last 2018, imp 0.503, picture no 0%)
  idea: Centripetal force equals the attractive force: mv^2/r = |F| so KE (and E = KE+U) follow | trap: Using E = U only, or mixing up r in the force law
  variants: F(r) = -a/r - b r^3, KE of two orbits; U = -k/2r^2, total energy of orbit (hard)
  anchor: XE1KidIvUZJDR05xGBii4 (hard, 2018)

### Work-energy theorem
- **WPE10a Kinematics first, then energy: speed or drop from x(t), a v-t graph or constant acceleration** x2 (level 1-3, real E/M/H 1/4/0, n=5, 2019-26: 5, last 2026, imp 2.996, picture no 0%)
  idea: Get the speeds (or the height fallen) from the given motion first; then work = change in KE, or PE lost = m g times the drop in that interval | trap: Using the whole motion instead of the stated interval (for example the last second), or putting position instead of velocity into KE
  variants: x(t) polynomial: work done between two instants; KE after a time from rest gives the constant force; lift falling with constant acceleration: KE after a given drop; loss of PE in the last second of a free fall; v-t graph: work by the net force in an interval
  anchor: jee-hostserver001-3uxZwzJ2S5Rygx7z1OOL6 (easy, 2019)
- **WPE10b Work by an unknown resistive force from the work-energy theorem** (level 1-2, real E/M/H 2/0/0, n=2, 2019-26: 2, last 2026, imp 1.578, picture no 0%)
  idea: Work by the resistance = change in KE minus work by gravity (for a body falling from rest: (1/2) m v^2 - m g h), so it comes out negative | trap: Dropping the sign, or forgetting gravity's work and equating the resistance work to the final KE
  variants: air drag on a body dropped from h that lands at k sqrt(gh); raindrop falling from 1 km that lands at a small speed
  anchor: pyq-jm-2026-04-06-s1-q28 (easy, 2026)
- **WPE10c A force acting over only part of the path (throw by hand, stopping in sand)** (level 2-4, real E/M/H 1/1/0, n=3, 2019-26: 2, last 2026, imp 1.524, picture no 0%)
  idea: Write W = change in KE for the whole motion: the hand (or sand) force acts only over its short stretch, gravity acts over the whole distance | trap: Using only the short stretch for gravity's work, e.g. F = mgh/d instead of mg(h + d)/d for a ball stopped in sand
  variants: ball falls h and penetrates d into sand: average force mg(h + d)/d; bowling machine pushes the ball over a short stroke: force from the rise height; hard: hand moves 0.2 m while throwing, ball rises 2 m more: hand force
  anchor: pyq-jm-2026-04-02-s2-q36 (easy, 2026)
- **WPE11 Constant resistance: stopping distance is proportional to KE** (level 1-3, real E/M/H 0/3/0, n=5, 2019-26: 3, last 2024, imp 1.376, picture no 0%)
  idea: With a constant resisting force F, F times distance = KE lost, so the distance to stop scales as v^2 (losing half the speed uses 3/4 of the KE) | trap: Assuming the penetration scales with v, so 'half the speed lost in 3 cm' gives 3 cm more instead of 1 cm
  variants: loses half (or one third) of its speed in a given depth: further penetration; bullet through a wall of given mean resistance: exit speed; statements: equal KE and equal braking force give equal stopping distances
  anchor: jaoe38c1lscpdeey (medium, 2024)

### Work-energy theorem with graphs or varying force
- **WPE12 Velocity given as a function of position: W_net = change in KE** x2 (level 1-4, real E/M/H 3/4/0, n=8, 2019-26: 7, last 2026, imp 4.336, picture no 0%)
  idea: When v = f(x) is given, the net work between two positions is (1/2) m (v2^2 - v1^2) from the two end speeds; no force or integral is needed | trap: Integrating a force or using constant-acceleration formulas when only the end speeds matter; for v = a sqrt(s), missing that the acceleration is the constant a^2/2
  variants: v = b x^(5/2) or v = 3x^2 + 4: work between two x values; v = alpha sqrt(x): work as a function of x; hard: v = a sqrt(s), work done in the first t seconds (convert to time with the constant acceleration a^2/2)
  anchor: luyit9wg (easy, 2024)
- **WPE13 Position-dependent retarding force: integrate to get the KE lost** (level 3-4, real E/M/H 0/2/1, n=4, 2019-26: 3, last 2025, imp 1.929, picture no 0%)
  idea: For F = -kx (or retardation a = kx) the work is the integral -(k/2)(x2^2 - x1^2) (times m for a given retardation); final KE = initial KE plus this work | trap: Using the force at the edge times the width, or dropping the lower limit when the rough patch starts at x1, not at 0
  variants: block enters a rough patch from x1 to x2 with F = -kx: final speed; retardation proportional to displacement: KE lost is proportional to x^2; hard: retardation 2x with the answer in an unusual form such as (10/x)^-n
  anchor: pyq-jm-2025-04-03-s2-phy-17 (medium, 2025)

## Power

### Average and instantaneous power
- **WPE14 Time-dependent force: find v then work or power** x2 (level 3, real E/M/H 0/5/0, n=7, 2019-26: 5, last 2026, imp 4.182, picture no 0%)
  idea: Integrate F dt for momentum, v = p/m, then P = F.v or KE change | trap: Using P = F x (v at end) with the wrong v
  variants: F=6t, work/KE after time; vector force t i + 3t^2 j, power or work; impulse then KE increase; power at an instant
  anchor: pyq-jm-2026-04-04-s1-q49 (medium, 2026)
- **WPE15 Instantaneous power under uniform acceleration: P = F v(t)** (level 1-3, real E/M/H 0/1/0, n=4, 2019-26: 1, last 2023, imp 0.538, picture no 0%)
  idea: With constant acceleration v = a t and the force is constant (m a, plus m g sin(theta) up an incline), so P = F a t grows linearly with time | trap: Giving the average power, or forgetting the gravity component on an incline
  variants: from rest to v in time T: P(t) = m v^2 t / T^2; block pulled up a smooth incline with a given acceleration: power at time t
  anchor: jee-hostserver001-1lgsxpbkt (medium, 2023)
- **WPE17 Tangential power in non-uniform circular motion** (level 3-4, real E/M/H 0/0/2, n=2, 2019-26: 0, last 2016, imp 0.215, picture no 0%)
  idea: From a_c = n^2 R t^2 get v = nRt, tangential acceleration, then P = F_t v | trap: Using centripetal force for power (it does no work)
  variants: centripetal acceleration given as function of time, tangential force and power
  anchor: iNdJxfqhO7oytfXaS9uIX (hard, 2016)

### Power graphs and time-dependent power
- **WPE16 Constant power: v proportional to root t, s to t^1.5** x2 (level 3-4, real E/M/H 0/5/1, n=6, 2019-26: 6, last 2024, imp 2.147, picture no 17%: s-t graphs)
  idea: P = F v constant so v^2 proportional to t; s proportional to t^(3/2) | trap: Assuming constant acceleration
  variants: s proportional to t^(3/2), v to t^(1/2): choose the proportionality; pick the s-t graph; x(t) formula from P and m: x = (8P/9m)^(1/2) t^(3/2); hard: numerical distance after a given time from P and m (integrate twice from rest)
  anchor: pyq-jm-2024-04-05-s2-phy-13 (medium, 2024)

### Power of machines, engines, pumps and lifts
- **WPE18 Power of machines, lifts, pumps, engines** x2 (level 3-4, real E/M/H 0/3/0, n=4, 2019-26: 3, last 2023, imp 1.394, picture no 0%)
  idea: P = F v with F including gravity, friction and inertial parts; rate of mass lifted | trap: Forgetting friction or the elevator's own mass
  variants: elevator with passengers and friction at constant speed: motor power; motors lifting water from a well in given times: power ratio; hard: car on an incline with friction, power uphill vs downhill at constant speed; maximum speed of a vehicle of power P against a resistance: v_max = P / F_res
  anchor: jee-hostserver001-1lgvtejbv (medium, 2023)
- **WPE19 Variable mass on a conveyor belt** (level 3-4, real E/M/H 0/1/2, n=3, 2019-26: 3, last 2025, imp 2.41, picture no 0%)
  idea: Force = v dm/dt to keep the belt speed; P = F v, work done is twice KE gained | trap: Using P = (1/2) v^2 dm/dt (ignores slip loss)
  variants: sand dropped at constant rate; rate proportional to root v (hard)
  anchor: 1l6jevuii (medium, 2022)
- **WPE35 Power carried by a moving stream (wind, water jet, pump that ejects water)** (level 2-3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: Mass passing per second is rho A v, so KE delivered per second is (1/2) rho A v^3 (add (dm/dt) g h if the water is also lifted) | trap: Taking the power proportional to v^2, forgetting that the mass flow itself grows with v
  variants: wind generator: power output proportional to v^3; pump lifts water through h and ejects it at speed v: power needed; hose or jet: doubling the speed multiplies the power by 8

## Potential energy

### Elastic potential energy of a spring
- **WPE21 Spring PE: (1/2)k(x2^2 - x1^2), or F^2/2k for a given load** (level 1-3, real E/M/H 0/1/0, n=4, 2019-26: 1, last 2026, imp 1.267, picture depends 100%: blocks hanging from springs (which spring carries which load))
  idea: Work to stretch from x1 to x2 is (1/2)k(x2^2 - x1^2); when the load (force) is known instead, U = F^2/2k, so with equal force the softer spring stores more | trap: Using (1/2)k(x2 - x1)^2 for a further stretch; for hanging blocks, reading the wrong load on each spring from the figure
  variants: further stretch from 5 cm to 15 cm; blocks hanging on two springs with a given k ratio: ratio of stored energies
  anchor: pyq-jm-2026-01-23-s1-q26 (medium, 2026, picture)

### Potential energy curves and equilibrium
- **WPE22a Force from potential energy: F = -dU/dx, equilibrium and its stability** (level 1-3, real E/M/H 2/1/0, n=3, 2019-26: 3, last 2026, imp 2.152, picture depends 33%: U-x graph with labelled regions)
  idea: Force is minus the slope of U (a component by partial derivative); equilibrium where dU/dx = 0, stable at a minimum of U, unstable at a maximum | trap: Wrong sign of the force, calling a maximum of U stable, or ranking forces by the value of U instead of its steepness
  variants: U(x, y, z): one component of force at a point; molecular U = -A/r^6 + B/r^12: equilibrium separation and U there; rank the regions of a U-x graph by force magnitude (steepness); given F(x), find U(x) and the stable point
  anchor: jaoe38c1lsf1whjx (easy, 2024)
- **WPE22b Energy diagram: KE = E - U, allowed region and turning points** (level 3, real E/M/H 0/1/0, n=2, 2019-26: 1, last 2021, imp 0.339, picture depends 100%: U-x plot with the total-energy line)
  idea: Total energy E is a horizontal line on the U-x plot: the particle can be only where U <= E, turns where U = E, and is fastest where U is least | trap: Allowing the particle where U > E, or taking the maximum speed at a maximum of U
  variants: U(x) = x^4/4 - x^2/2 with E = 2 J: maximum speed; U-x plot with E_mech given: pick the incorrect statement about KE and allowed regions
  anchor: jee-hostserver001-1ks17o79t (medium, 2021, picture)

### Conservative and non-conservative forces
- **WPE23 Conservative versus non-conservative forces** (level 1-2, real E/M/H 4/0/0, n=4, 2019-26: 4, last 2026, imp 3.89, picture depends 25%: two lifting paths)
  idea: Work of a conservative force depends only on end points; non-conservative (friction) cannot define U | trap: Believing path matters for gravity
  variants: two lifting paths: same work against gravity; which force has no potential energy (friction); assertion-reason or two statements on path independence and W = -change in U; work by a given F(x, y) along two paths: equal only if the force is conservative
  anchor: pyq-jm-2026-01-22-s2-q29 (easy, 2026)

## Conservation of energy

### Energy in projectile and falling bodies
- **WPE24 Projectile: KE at the top** (level 1-3, real E/M/H 3/1/0, n=7, 2019-26: 4, last 2026, imp 3.683, picture depends 25%: projectile path with points A, B, C marked)
  idea: Only horizontal velocity at the top: KE = E cos^2(angle); KE loss equals PE gain | trap: Taking KE at top as zero or E/2
  variants: 45 or 60 degree projection: KE at the top; decrease in KE from launch to the top; ratio of KE differences between marked points of the path (figure)
  anchor: jee-hostserver001-m6t9xube (easy, 2025)

### Conservation of mechanical energy
- **WPE25 Energy conservation along a smooth path** x2 (level 1-3, real E/M/H 6/1/0, n=8, 2019-26: 7, last 2025, imp 4.354, picture yes 71%: track, hill or circular arc with the heights of the points marked)
  idea: Loss of PE equals gain of KE, path shape irrelevant; use speed at a point | trap: Using the path length, not the vertical height
  variants: ball down a smooth hill and over a second hill; pendulum speed at an angle; track A-B-C with heights marked (figure); speeds at marked points of a vertical circular path from heights alone; height where KE = 3 PE
  anchor: pyq-jm-2024-01-30-s1-phy-07 (easy, 2024, picture)
- **WPE26 Acceleration of a pendulum bob: tangential at the extreme, centripetal at the bottom** (level 3-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2024, imp 1.28, picture no 0%)
  idea: At extreme a = g sin t; at bottom a = v^2/L = 2g(1-cos t); equate to find angle | trap: Forgetting tangential acceleration at the extreme
  variants: equal magnitude of acceleration at extreme and lowest point
  anchor: jaoe38c1lscoytpx (hard, 2024)
- **WPE34 Race on two frictionless paths: speeds from energy, times from the path** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2026, imp 1.25, picture yes 100%: the two wires or tracks between the same end points)
  idea: Energy conservation gives the same speed at the same height on both paths, but the time depends on how the horizontal velocity component changes along each path; the path that dips gains speed early and arrives first | trap: Concluding equal times because the speeds at the ends are equal
  variants: bead on a semicircular wire vs bead on the straight wire between the same ends: compare times; ball on a straight track vs a dipping track between the same ends
  anchor: pyq-jm-2026-01-23-s2-q36 (hard, 2026, picture)

### Energy in vertical circular motion and loops
- **WPE27a Normal force or tension at a point of a vertical circle (energy + centripetal equation)** (level 3-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2026, imp 1.66, picture yes 100%: bowl, loop or circle with the points marked)
  idea: Energy conservation gives v at the point; then the radial equation (N or T minus the radial part of mg = m v^2 / R) gives the reaction | trap: Assuming constant speed round the circle, or taking the wrong component of gravity at that point
  variants: ball released in a smooth hemispherical bowl: ratio of centripetal force to normal force at an angle; incline ending in a loop: release height for a given force on the track at the top; tension at the bottom and at the top of a string circle
  anchor: pyq-jm-2026-04-06-s1-q32 (medium, 2026, picture)
- **WPE27b Critical condition in a vertical circle: completing the loop, string going slack, leaving a surface** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2025, imp 1.0, picture yes 100%: circle with the slack or leaving point marked)
  idea: At the critical point the tension (or normal force) is zero, so the radial part of gravity alone supplies m v^2 / R: v^2 = gR at the top (so sqrt(5gR) at the bottom), v^2 = gR cos(theta) where a string slackens or a body leaves a sphere | trap: Setting v = 0 at the top for a string (true only for a rod or a tube), or skipping the energy step to the critical point
  variants: minimum speed at the bottom to complete the circle: string vs rod; string becomes slack at a given point: KE ratio at other points; body sliding from the top of a smooth hemisphere leaves where cos(theta) = 2/3; minimum release height for a loop: h = 5R/2
  anchor: jee2025-jee_main_2025_2201_s1_q29 (hard, 2025, picture)

### Spring and block energy problems
- **WPE28 Block and horizontal spring (no gravity)** x2 (level 2-4, real E/M/H 1/3/1, n=6, 2019-26: 5, last 2023, imp 1.801, picture depends 20%: block-spring on surface)
  idea: (1/2)mv^2 + (1/2)kx^2 conserved; maximum speed where force balances (F = kx) | trap: Taking max speed at maximum compression
  variants: block compresses spring, speed at half-compression; shock absorber wagon; constant force pulling block on spring, max speed (hard); energy at x=5 cm gives k
  anchor: jee-hostserver001-1ldnyihho (medium, 2023)
- **WPE29 Spring with gravity, incline or vertical hoop** x2 (level 3-4, real E/M/H 0/3/1, n=4, 2019-26: 4, last 2025, imp 2.377, picture yes 100%: spring/incline/hoop set-up)
  idea: Include gravitational PE and elastic PE in the same energy equation; use projectile after release | trap: Leaving out one PE term or using wrong spring length
  variants: spring gun then projectile range; ball dropped on a platform on a vertical spring; block released on an incline onto a spring; block released from the natural length of a vertical spring: maximum extension 2mg/k, twice the equilibrium stretch; hard: bead on a vertical hoop with a spring from the bottom
  anchor: pyq-jm-2024-04-08-s2-phy-01 (medium, 2024, picture)

### Energy with friction and dissipation
- **WPE30 Energy lost to friction on incline or in swinging** (level 3-4, real E/M/H 0/2/1, n=4, 2019-26: 3, last 2024, imp 1.174, picture depends 33%: incline AB figure)
  idea: Work by friction = loss of mechanical energy; mu from stop conditions; percent dissipated | trap: Applying conservation without the friction work
  variants: upper half smooth, lower half rough: body stops at the bottom; incline with a rough part (figure); pendulum loses 10 percent to air: speed at the bottom; hard: goes up an incline and comes back with half the speed: mu from the two trips
  anchor: pyq-jm-2024-01-29-s2-q32 (medium, 2024)

## Collisions

### Collisions with walls and bouncing
- **WPE31 Rebound of a ball: coefficient, energy loss, total distance** x2 (level 2-4, real E/M/H 2/1/0, n=4, 2019-26: 3, last 2024, imp 1.926, picture no 0%)
  idea: Speed after bounce = e times speed before; height ratio = e^2; total distance is a geometric series | trap: Treating loss of height as loss of speed
  variants: rebounds to h/2, percent energy loss; ratio of velocities from heights; loses 50 percent of KE each bounce, total distance (hard)
  anchor: jee-hostserver001-lv0vxlra (easy, 2024)

### Inelastic and perfectly inelastic collisions
- **WPE32 Momentum conservation first, then KE or energy loss** (level 3-4, real E/M/H 0/2/1, n=3, 2019-26: 3, last 2023, imp 1.249, picture no 0%)
  idea: Conserve momentum in the short event; apply energy only before/after, not across it | trap: Conserving KE through an inelastic event
  variants: bullet into a hanging sand bag: KE lost; block splits into two: fractional change of KE (an explosion adds KE); hard: bullet embeds in a block on a rough floor that then slides a distance: mu; spring between two blocks: at maximum compression they share one velocity, the KE lost is the spring PE
  anchor: pyq-jm-2022-07-25-s2-phy-17 (medium, 2022)

### Elastic collisions in one dimension
- **WPE36 Elastic head-on collision: final velocities and KE transferred** (level 1-3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: Momentum and KE are both conserved: v1 = (m1 - m2) u1 / (m1 + m2), v2 = 2 m1 u1 / (m1 + m2); equal masses swap velocities; fraction of KE given to a target at rest = 4 m1 m2 / (m1 + m2)^2 | trap: Assuming the striker always stops, or using the fraction formula when the target is already moving
  variants: equal masses exchange velocities; fraction of KE a neutron gives to a deuteron or carbon nucleus; striker rebounds with 1/3 of its speed: mass ratio

### Coefficient of restitution
- **WPE37 Head-on collision with coefficient of restitution e between two bodies** (level 2-3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: e = speed of separation / speed of approach along the line of impact; solve it together with momentum conservation for both final velocities; KE lost = (1/2) [m1 m2 / (m1 + m2)] (1 - e^2) u_rel^2 | trap: Applying e to the speeds of one body instead of the relative velocities, or losing the sign of a rebounding velocity
  variants: velocities after a head-on collision with given e; fraction of KE lost for a given e; find e from the given final velocities

### Collisions in two dimensions
- **WPE38 Collision in two dimensions: momentum by components** (level 2-4, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture depends 0%: directions of the bodies before and after)
  idea: Conserve momentum separately along x and y (KE only if elastic); an elastic glancing collision of equal masses with one at rest sends them off at 90 degrees | trap: Adding speeds as scalars, or assuming 90 degrees when the masses differ or the collision is inelastic
  variants: two bodies moving at right angles stick: common velocity and direction; equal masses, elastic, one at rest: angle between the paths; body breaks into pieces at angles: speed of the last piece; hard: given the deflection angles, fraction of KE lost

## Ranked by importance

1. WPE04 Variable force: work = integral of F dx or signed area under the F-x graph (5.654)
2. WPE25 Energy conservation along a smooth path (4.354)
3. WPE12 Velocity given as a function of position: W_net = change in KE (4.336)
4. WPE14 Time-dependent force: find v then work or power (4.182)
5. WPE23 Conservative versus non-conservative forces (3.89)
6. WPE24 Projectile: KE at the top (3.683)
7. WPE07 KE, momentum and speed relations (3.579)
8. WPE02 Work by a constant force at an angle (incline, friction, moving support) (3.545)
9. WPE10a Kinematics first, then energy: speed or drop from x(t), a v-t graph or constant acceleration (2.996)
10. WPE01 Dot-product work (2.979)
11. WPE19 Variable mass on a conveyor belt (2.41)
12. WPE29 Spring with gravity, incline or vertical hoop (2.377)
13. WPE22a Force from potential energy: F = -dU/dx, equilibrium and its stability (2.152)
14. WPE16 Constant power: v proportional to root t, s to t^1.5 (2.147)
15. WPE13 Position-dependent retarding force: integrate to get the KE lost (1.929)
16. WPE31 Rebound of a ball: coefficient, energy loss, total distance (1.926)
17. WPE28 Block and horizontal spring (no gravity) (1.801)
18. WPE27a Normal force or tension at a point of a vertical circle (energy + centripetal equation) (1.66)
19. WPE10b Work by an unknown resistive force from the work-energy theorem (1.578)
20. WPE10c A force acting over only part of the path (throw by hand, stopping in sand) (1.524)
21. WPE18 Power of machines, lifts, pumps, engines (1.394)
22. WPE11 Constant resistance: stopping distance is proportional to KE (1.376)
23. WPE26 Acceleration of a pendulum bob: tangential at the extreme, centripetal at the bottom (1.28)
24. WPE21 Spring PE: (1/2)k(x2^2 - x1^2), or F^2/2k for a given load (1.267)
25. WPE34 Race on two frictionless paths: speeds from energy, times from the path (1.25)
26. WPE32 Momentum conservation first, then KE or energy loss (1.249)
27. WPE30 Energy lost to friction on incline or in swinging (1.174)
28. WPE27b Critical condition in a vertical circle: completing the loop, string going slack, leaving a surface (1.0)
29. WPE05 Work against gravity on an extended body: use the centre of mass of the part that moves (chain, cable, liquid) (0.954)
30. WPE03 Sign of work and zero-work cases (0.859)
31. WPE15 Instantaneous power under uniform acceleration: P = F v(t) (0.538)
32. WPE09 Circular orbit under a given force or potential (0.503)
33. WPE22b Energy diagram: KE = E - U, allowed region and turning points (0.339)
34. WPE17 Tangential power in non-uniform circular motion (0.215)
35. WPE06 Efficiency and energy conversion: energy supplied = useful work / efficiency (0.107)
36. WPE08 Order-of-magnitude KE estimate (0.036)
37. WPE35 Power carried by a moving stream (wind, water jet, pump that ejects water) (0)
38. WPE36 Elastic head-on collision: final velocities and KE transferred (0)
39. WPE37 Head-on collision with coefficient of restitution e between two bodies (0)
40. WPE38 Collision in two dimensions: momentum by components (0)
