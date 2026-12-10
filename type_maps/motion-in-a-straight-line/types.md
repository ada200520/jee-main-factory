# Motion in a Straight Line (Physics): type map, 37 types

Real JEE Main 2019-26: 96 questions, easy/medium/hard 41/40/20 %, pictures 12%. Anchors (33 types): 39/39/21 %. In scope 37 types, 10 asked twice -> 47 questions if every type is asked; pictures: yes 3 types, depends 3.

Reviewer verdict: minor fixes. Draft coverage was sound (10/10 held-out). Splits: MAS09 (mid-point rms speed vs two-car race) and MAS22 (easy throw basics vs two roots at one height). Added: MAS31 turning point (2026 Q104 moved there), MAS32 a-t graph area (AIEEE 2004), MAS33 max gap/avoid collision, MAS34 lift (AIEEE 2002), MAS35 reaction-time braking (exception to MAS06). Levels cut where real items are easy/medium (MAS02, MAS14, MAS24); hard forms named in variants. test_count: MAS21 to 2, MAS28 to 1. Kept MAS16/MAS17 and MAS11/MAS12 apart (different steps). Q016 (2-D vectors) and Q105 (3-D field) are plane-motion flavoured tags, kept as variants. Teacher check: MAS33 and MAS35 rest on syllabus only.

Level = band 1-4 by the level rule; real E/M/H = Bhokal difficulty of the type's real questions (easy 1-2, medium 3, hard 4-5). Picture: yes = draw it; depends = only when the set-up must be seen; no = words. x2 = ask twice in a chapter test.

## Speed, velocity and acceleration

### Average speed and average velocity over a journey in several stages
- **MAS01 Distance vs displacement; average speed vs average velocity** (level 1, real E/M/H 1/0/0, n=1, 2019-26: 1, last 2024, imp 0.64, picture depends 100%: a circular ground or track with the start and end points marked (only when the path is curved))
  idea: Displacement is the straight start-to-end vector (the chord), distance is the path length, so average velocity uses displacement and is zero on a round trip while average speed is not. | trap: Giving the arc length as the displacement, or a non-zero average velocity for a trip that returns to the start.
  variants: cyclist on a circular ground: displacement between two marked points (quarter circle: chord R*sqrt2); round trip on a line: average velocity zero, average speed non-zero; half or quarter circle: ratio of distance to displacement
  anchor: pyq-jm-2024-04-04-s2-phy-02 (easy, 2024, picture)
- **MAS02 Average speed over equal distances: harmonic mean** x2 (level 1-2, real E/M/H 4/1/0, n=5, 2019-26: 5, last 2025, imp 2.946, picture no 0%)
  idea: Average speed = total distance / total time; for equal distances it is the harmonic mean 2v1v2/(v1+v2), never the arithmetic mean. | trap: Averaging the speeds arithmetically.
  variants: two equal distances; three equal thirds; unequal fractions (x and 3x/2) with given average, find unknown speed
  anchor: jee2025-jee_main_2025_02apr_s1_q46 (medium, 2025)
- **MAS03 Average speed when stages are fixed by time (time-weighted, mixed stages)** (level 2-4, real E/M/H 1/0/2, n=3, 2019-26: 3, last 2024, imp 1.792, picture no 0%)
  idea: When stages last given times the average speed is the time-weighted mean (equal times give the arithmetic mean; an accelerate-from-rest stage averages v/2); a half-distance plus equal-times trip needs this inside the harmonic combination. | trap: Using one averaging rule for the whole trip, or taking the full v instead of v/2 for the accelerating stage.
  variants: accelerate from rest to v in time t, then steady v for 3t (easy); half the distance at v1, the other half in two equal times at v2 and v3 (hard: arithmetic mean inside, harmonic outside)
  anchor: jee-hostserver001-luyita7s (hard, 2024)
- **MAS04 Bouncing ball: average speed over infinite bounces (geometric series)** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2021, imp 0.328, picture no 0%)
  idea: Each rise is a fixed fraction of the fall, so distances and times form geometric series; average speed = sum of distances / sum of times. | trap: Forgetting the time of every bounce, or the up-and-down both counting as distance.
  variants: ball rebounds to 81/100 of each fall height, average speed over all bounces (hard)
  anchor: jee-hostserver001-gqd82wyBUQe34jbXuu1kmkb1992 (hard, 2021)

### Average and instantaneous acceleration: change in velocity and its sign
- **MAS05 Average acceleration when the velocity reverses** (level 2, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2023, imp 0.512, picture no 0%)
  idea: Average acceleration = change in velocity (with sign) / contact time; the direction reverses on rebound. | trap: Subtracting speeds without the sign flip.
  variants: ball falls from h1 and rebounds to h2 with contact time 0.2 s: v = sqrt(2gh) down, then up
  anchor: jee-hostserver001-1ldsqh453 (medium, 2023)

## Motion with uniform acceleration

### Braking and stopping distance
- **MAS06 Braking: stopping distance proportional to u^2 (constant retardation)** x2 (level 1-3, real E/M/H 2/3/0, n=9, 2019-26: 5, last 2024, imp 2.797, picture no 0%)
  idea: Under constant retardation v^2 = u^2 - 2as, so stopping distance scales as u^2; the same retardation continues through a block or along the track. | trap: Taking stopping distance proportional to u (doubling the speed doubles the distance).
  variants: ratio of stopping distances at u and 4u, or at 50 and 100 km/h; bullet slowed to v/3 in 4 cm, find the extra distance to stop; brakes applied at half the distance: speed left at the station; two cars braking towards each other: gap left; bus halts in a given time: s = (u/2)t
  anchor: jee-hostserver001-lv2er9lr (easy, 2024)
- **MAS35 Stopping distance with reaction time: not proportional to u^2** (level 2-3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: During the reaction time the car keeps its speed, so total stopping distance = u t_r + u^2/(2a), which does not scale as u^2. | trap: Scaling the whole stopping distance by the square of the speed.
  variants: total stopping distance from u, t_r and a; stopping distances at two speeds: find the reaction time and the retardation

### Journeys made of acceleration, steady speed and retardation stages
- **MAS07 Multi-stage journey: accelerate, cruise, retard (v-t area)** (level 2-4, real E/M/H 1/2/0, n=5, 2019-26: 3, last 2026, imp 1.924, picture no 0%)
  idea: Break the trip into stages; the speed at the end of one stage starts the next, and the v-t area (triangle or trapezium) gives the total distance. | trap: Using one acceleration for the whole path, or restarting a stage from rest.
  variants: accelerate a1 then retard a2 to rest: t1/t2 = a2/a1; accelerate alpha, retard beta, total time t: distance alpha*beta*t^2/(2(alpha+beta)); free fall for a time or a height, then the parachute decelerates; speed at a height given, find the starting height (2005, 2026); hard: accelerate f through S, cruise, retard f/2, total 15S (symbolic, three stages)
  anchor: jee-hostserver001-1lBrfl6CGumvivDoYF1klukhpye (easy, 2021)

### Equations of motion: finding the unknown among u, v, a, s and t
- **MAS08 Direct equations of motion (incl. v^2-x graph, constant vector acceleration)** (level 1-2, real E/M/H 2/1/0, n=3, 2019-26: 3, last 2023, imp 1.049, picture depends 33%: v^2 versus x straight line graph)
  idea: Pick the equation that holds the three given quantities and the one unknown; with a vector acceleration each component obeys its own equation; the slope of a v^2-x line is 2a. | trap: Picking an equation that needs a missing quantity, mixing x and y components, or reading the v^2-x slope as a instead of 2a.
  variants: time to go from 10 to 60 m/s at 2 m/s^2; v^2 versus x straight-line graph: a = slope/2; position after 2 s from r0, u and a vectors (motion-in-a-plane style)
  anchor: jee-hostserver001-1lh2zn7yx (easy, 2023)
- **MAS09a Speed at the mid-point of a uniformly accelerated stretch** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2021, imp 0.328, picture no 0%)
  idea: For uniform acceleration the speed at mid-distance is sqrt((u^2+v^2)/2), the rms of the end speeds, while the speed at mid-time is (u+v)/2. | trap: Using (u+v)/2 for the mid-point of the distance.
  variants: train passes a signal post with u (engine) and v (last coach): speed of its middle point; A to C at 7 and 17 m/s: speed at the mid-point B
  anchor: jee-hostserver001-ypLfTlJ7kSZWdRZxbp1klrxixol (medium, 2021)
- **MAS09b Two bodies from rest to the same finish: eliminate the times** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2019, imp 0.21, picture no 0%)
  idea: Write s = a t^2/2 and v = a t for both bodies over the same distance, then eliminate s and the times to link the time gap and the speed gap (v = t sqrt(a1 a2)). | trap: Equating times or final speeds instead of the distances.
  variants: hard: car A finishes t earlier and v faster than car B, both from rest with a1 and a2: find v
  anchor: jee-hostserver001-s5pd1xyXZdDWWlbt8dedb (hard, 2019)

### Distance in the nth second and in successive equal time intervals
- **MAS10 Distance in the nth second and equal time intervals** x2 (level 1-4, real E/M/H 2/3/1, n=6, 2019-26: 6, last 2026, imp 4.22, picture no 0%)
  idea: Distance in nth second = u + a(2n-1)/2; from rest, successive equal-time distances are in the ratio 1:3:5. | trap: Using s_n as total distance up to n.
  variants: distances in the nth and (n+2)th second give a; from rest: next t seconds cover 3 times the first (1:3:5); ratio S_(n-1)/S_n from rest = (2n-3)/(2n-1); free fall: distance in the last second as a fraction of the height; two bodies with given initial speeds: 5th-second distances give a (2026); hard: displacement and velocity increase in one interval given, find the distance in a later second
  anchor: pyq-jm-2026-04-08-s2-phy-50 (medium, 2026)

## Kinematics with calculus

### Velocity and acceleration by differentiating position as a function of time
- **MAS11 Differentiate x(t) or r(t) for velocity and acceleration** x2 (level 1-2, real E/M/H 6/0/0, n=7, 2019-26: 6, last 2025, imp 3.161, picture no 0%)
  idea: Velocity is dx/dt and acceleration is d^2x/dt^2; evaluate at the stated time. | trap: Using v = x/t, or treating a cubic x(t) as uniform acceleration.
  variants: v at a given t from a quadratic x(t); speed from x = alpha t^3, y = beta t^3; magnitude of acceleration from r(t) vector; two buses: time when their velocities are equal; statement check: x = c0(t^2-2) + c(t-2)^2 has a = 2(c+c0)
  anchor: jee-hostserver001-m9gxgcjz (easy, 2025)
- **MAS12 Velocity at the instant acceleration is zero** (level 2, real E/M/H 1/2/0, n=3, 2019-26: 3, last 2024, imp 1.49, picture no 0%)
  idea: Set d^2x/dt^2 = 0 to find the time, then put that time in dx/dt. | trap: Putting a = 0 in the velocity expression directly.
  variants: cubic x(t) with numbers; cubic x(t) with symbols a, b, c
  anchor: jee-hostserver001-jaoe38c1lsflwghv (easy, 2024)
- **MAS31 Turning point of x(t): v = 0, reversal, distance vs displacement** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2026, imp 1.25, picture no 0%)
  idea: Where v = dx/dt changes sign the particle turns back, so split the time at v = 0 and add the sizes of the displacements to get distance. | trap: Taking x(t2) - x(t1) as the distance across a turning point, or saying a particle with a >= 0 never turns back.
  variants: statements on x = 4t^3 - 3t: turning point position, time to return to the origin, sign of a (2026); distance travelled in an interval when v(t) changes sign
  anchor: pyq-jm-2026-01-28-s2-q39 (medium, 2026)

### Displacement and velocity by integrating velocity or acceleration
- **MAS13 Integrate v(t) or a(t) with the initial condition** (level 1-2, real E/M/H 2/0/0, n=2, 2019-26: 2, last 2021, imp 0.655, picture no 0%)
  idea: Integrate the given function over time with the initial condition x = 0 at t = 0. | trap: Forgetting the initial value (constant of integration), or multiplying v at the end by t to get displacement.
  variants: velocity polynomial to displacement after 1 s; distance between t = 1 s and 2 s from v = alpha t + beta t^2; a(t) given with u: velocity at t, or maximum speed where a = 0
  anchor: jee-hostserver001-1krwa2r8z (easy, 2021)

### Implicit x-t relations and acceleration as function of position: a = v dv/dx
- **MAS14 Rate depends on the variable itself: separate variables and integrate** (level 2-3, real E/M/H 0/1/0, n=3, 2019-26: 1, last 2019, imp 0.256, picture no 0%)
  idea: When dv/dt depends on v, or v depends on x, separate the variables and integrate with limits to get the time, x(t) or v(t); v = k sqrt(x) means uniform acceleration k^2/2. | trap: Treating it as constant acceleration with the initial value, or integrating f(v) directly with respect to t.
  variants: dv/dt = -2.5 sqrt(v): time to stop; v = alpha sqrt(x): x proportional to t^2, or v at time tau; retardation proportional to v: exponential decay, distance before stopping v0/k; a given as a function of x: integrate v dv = a dx
  anchor: jee-hostserver001-xilgUXOlQLZMwr8DE13rsa0w2w9jx6le17d (medium, 2019)
- **MAS15 Acceleration from v as a function of x** x2 (level 1-4, real E/M/H 2/2/2, n=6, 2019-26: 6, last 2026, imp 4.205, picture depends 33%: a straight-line velocity-displacement graph; options are acceleration-displacement graphs)
  idea: a = v dv/dx: differentiate v with respect to x and multiply by v; a velocity-displacement graph's slope times v gives a. | trap: Differentiating v with respect to t as if v were a function of t.
  variants: v = sqrt(5000 + 24x): a = 12; velocity increases 5 m/s per metre: a = v dv/dx at v = 20; v = 4 sqrt(x): uniform a = 8; hard: straight-line v-x graph, choose the a-x graph (2021, 2026); hard: 3-D velocity field v = -x i + 2y j - z k, a component-wise (2026)
  anchor: jee-hostserver001-lsanbcwk (medium, 2024)
- **MAS16 Time given as a function of position: invert, then a = v dv/dx** (level 2-4, real E/M/H 1/0/2, n=4, 2019-26: 3, last 2024, imp 1.387, picture no 0%)
  idea: From t(x) get v = 1/(dt/dx) then a = v dv/dx; acceleration comes out as a power of v. | trap: Differentiating t(x) as if it were x(t), or losing the minus sign of the retardation.
  variants: t = sqrt(x) + 4: dx/dt at t = 4; hard: t = alpha x^2 + beta x, acceleration -2 alpha v^3 (retardation as a power of v)
  anchor: jee-hostserver001-jaoe38c1lse66y4y (hard, 2024)
- **MAS17 Squared relation x^2 = f(t): implicit differentiation, a as a power of x** (level 3-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2024, imp 0.902, picture no 0%)
  idea: Differentiate x^2 = quadratic in t twice, then rewrite acceleration as a power of x. | trap: Differentiating once and stopping, or not using the given relation to simplify (x^2 - t^2 = 1).
  variants: x^2 = 1 + t^2: a = x^-3; hard: x^2 = at^2 + 2bt + c with symbols, find n in a proportional to x^-n
  anchor: jee-hostserver001-mmq3v8rGIK3qZlQNSb7k9k2k5inzg9b (hard, 2020)

## Motion graphs

### Velocity-time graphs: slope, area, distance and displacement
- **MAS18 v-t graph: slope, area, distance and displacement** x2 (level 1-3, real E/M/H 5/1/0, n=6, 2019-26: 6, last 2026, imp 3.496, picture yes 83%: a velocity-time or speed-time graph in straight segments)
  idea: Slope is acceleration, area is displacement; distance counts area below the axis as positive. | trap: Adding signed areas for distance.
  variants: position at t from the area (start at origin); total distance with a part below the axis; total distance and average velocity over a closed v-t cycle (zero) (2026); true/false statements on areas under v-t and a-t graphs
  anchor: pyq-jm-2026-04-05-s2-q29 (easy, 2026, picture)

### Acceleration-time graphs and recognising graphs of possible motion
- **MAS19 Reading and converting motion graphs (x-t, v-t, a-t, v-h)** (level 1-3, real E/M/H 2/1/0, n=3, 2019-26: 3, last 2021, imp 0.918, picture yes 100%: options are small x-t, v-t, a-t or v-h graphs)
  idea: The slope of x-t is v and the slope of v-t is a, while the bending of x-t gives the sign of a; convert one graph into another by slope and sign, not by copying the shape. | trap: Reading the shape instead of the slope.
  variants: v-t of shape AMB: the matching a-t graph; x, v, a graphs for constant acceleration; velocity versus height for a ball that rebounds to h/2; x-t graph: where v or a is negative; relative position x1 - x2 of an accelerating body and a uniform body (parabola, AIEEE 2008)
  anchor: pyq-jm-2021-02-24-s1-q08 (easy, 2021, picture)
- **MAS32 a-t graph: area gives the change in velocity** (level 1-3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture yes 0%: an acceleration-time graph in straight segments)
  idea: The area under an acceleration-time graph is the change in velocity, so the speed is greatest where a crosses zero. | trap: Reading the value of a as the speed, or taking the a-t area as displacement.
  variants: from rest, a falls linearly from 10 to 0 in 11 s: maximum speed 55 m/s; a-t graph with a negative part: velocity at a later time

## Motion under gravity

### Free fall from rest: time, speed and distance fallen
- **MAS20 Free fall from rest: t, v and h relations** x2 (level 1-3, real E/M/H 2/4/0, n=7, 2019-26: 6, last 2026, imp 3.536, picture no 0%)
  idea: From rest, distance varies as t^2 and v as t; use h = gt^2/2, v^2 = 2gh. | trap: Taking distance proportional to time.
  variants: position at T/3; two points 80 m apart passed in 2 s; times for the two halves of the fall; height where |v| equals |g| numerically (2022, 2026); falls into a lake then sinks at constant v; mango dropped over a moving parade: fall time decides who catches it
  anchor: pyq-jm-2026-04-05-s1-q47 (easy, 2026)
- **MAS21 Drops at equal time gaps and the juggler** x2 (level 2-4, real E/M/H 0/3/1, n=4, 2019-26: 4, last 2026, imp 2.315, picture no 0%)
  idea: Drops released at equal time gaps: positions come from times t, 2t, 3t after release; juggler throws when the earlier ball peaks, so time of rise = 1/n. | trap: Using equal distances instead of equal time gaps.
  variants: first drop lands as the third (or sixth) starts: position of a middle drop (2021, 2026); juggler throws n balls per second: max height g/(2n^2); hard: spacing between the drop at its 4th second and the next is 34.3 m, find the drip rate
  anchor: pyq-jm-2026-01-28-s1-q32 (medium, 2026)

### Vertical projection up or down: height, time of flight and speed on landing
- **MAS22a Vertical throw basics: v = u - gt, the top point, same speed back** (level 1-2, real E/M/H 2/0/0, n=3, 2019-26: 2, last 2023, imp 0.926, picture no 0%)
  idea: Going up, v = u - gt with g always downward; at the top v = 0 but a = g, and the body passes its launch level again with the same speed. | trap: Saying acceleration (or force) is zero at the top, or giving the downward-thrown ball a bigger landing speed.
  variants: what becomes zero at the maximum height; ratio of velocities after 3 s and 5 s; thrown up and thrown down with the same speed from a building: landing speeds equal; max height u^2/2g and time of flight 2u/g
  anchor: jee-hostserver001-1lgrikj40 (easy, 2023)
- **MAS22b Two instants at the same height: roots of the quadratic** (level 3-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2022, imp 0.737, picture no 0%)
  idea: h = ut - gt^2/2 is a quadratic in t, so a height below the top is passed twice; the two roots satisfy t1 + t2 = 2u/g and t1 t2 = 2h/g. | trap: Finding only the upward time, or using the time to the top for both.
  variants: hard: ratio of the times at h/3 going up and coming down = (sqrt3 - sqrt2)/(sqrt3 + sqrt2); times t1 and t2 at the same height: find u or h
  anchor: jee-hostserver001-1l6p3zz09 (hard, 2022)
- **MAS23 Throw from a tower: landing below the launch point** (level 3-4, real E/M/H 0/2/1, n=4, 2019-26: 3, last 2024, imp 1.528, picture no 0%)
  idea: Treat the ground as displacement -H with u and -g, solve the quadratic; times for up, down and drop relate by t = sqrt(t1 t2). | trap: Dropping the sign of displacement.
  variants: time to hit the ground is n times the time to the top: relation of H, u, n (hard); up 6 s and down 1.5 s with the same speed: drop time 3 s (hard); thrown up from a tower, hits ground at 6 s: highest point above ground; t1 up, t2 down: drop time sqrt(t1 t2)
  anchor: jee-hostserver001-lvb2956u (medium, 2024)
- **MAS24 Vertical throw with constant air resistance: rise and fall differ** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2022, imp 0.41, picture no 0%)
  idea: With a constant retarding force the acceleration differs for rise and fall, so rise and fall times differ. | trap: Taking g for both directions.
  variants: ratio of time of ascent to descent with 10 N drag
  anchor: pyq-jm-2022-06-24-s2-phy-12 (medium, 2022)

### Two bodies moving vertically: meeting time and height
- **MAS25 Two bodies in vertical motion: meeting** x2 (level 3-4, real E/M/H 0/2/2, n=4, 2019-26: 4, last 2022, imp 1.475, picture no 0%)
  idea: Write both positions with a common clock (allow for the delayed start) and set them equal; under gravity the relative acceleration is zero, so the gap changes at a constant relative velocity. | trap: Measuring the second body's time from the wrong zero.
  variants: two balls thrown up 2 s or 3 s apart with the same speed: when and where they meet (hard); one released, one thrown down later from the same tower: land together; hard: stone dropped; when it passes 5 m below the top another is dropped from 25 m below: both land together, find height; relative position of two stones thrown up from a cliff: linear while both fly, then a parabola (JEE Main 2015, graph options)
  anchor: jee-hostserver001-1l546s71c (medium, 2022)

### Object released from a moving carrier (balloon, helicopter, moving walkway)
- **MAS26 Object released from a moving carrier keeps its velocity** (level 2-4, real E/M/H 0/2/1, n=3, 2019-26: 3, last 2026, imp 1.84, picture no 0%)
  idea: A released object keeps the carrier's velocity at release and then has acceleration -g. | trap: Starting the fall from rest.
  variants: balloon rising at 10 m/s drops a stone at 75 m: balloon height when the stone lands (2021, 2026); hard: helicopter rising from rest with acceleration g drops a packet at height h (release speed sqrt(2gh) upward)
  anchor: pyq-jm-2026-04-08-s2-phy-29 (medium, 2026)
- **MAS34 Motion inside an accelerating lift: relative acceleration g + a** (level 2-3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: Relative to a lift accelerating up at a, a dropped or thrown object has acceleration g + a (g - a if the lift accelerates down), while the ground observer still sees g; use the lift's height as the relative displacement. | trap: Using g for the time to hit the lift floor, or saying the ground observer also sees g - a.
  variants: lift moving down with acceleration a, ball dropped: acceleration seen inside and from the ground; bolt falls from the ceiling of a lift accelerating up: time to hit the floor sqrt(2h/(g + a))

## Relative motion in one dimension

### Relative velocity on a straight line and trains crossing
- **MAS27 Relative velocity on a line and combined rates (escalator, walker)** x2 (level 1-3, real E/M/H 1/3/0, n=4, 2019-26: 4, last 2026, imp 2.48, picture no 0%)
  idea: Relative velocity = vB - vA with signs; rates add the same way (escalator and walker); same direction subtracts, opposite adds. | trap: Dropping the sign for opposite directions.
  variants: velocity of B with respect to A and of ground with respect to B; person walking inside a train, speed seen from the other train; escalator: walk time t1, ride time t2, walk on the moving escalator t1 t2/(t1+t2); stone thrown from a following car must hit the car ahead at a given relative speed (2026)
  anchor: jee-hostserver001-lsamvrk0 (easy, 2024)
- **MAS28 Trains crossing: time or length** (level 1-4, real E/M/H 2/0/1, n=3, 2019-26: 3, last 2023, imp 1.234, picture no 0%)
  idea: Crossing needs relative speed and the sum of both lengths (or train plus tunnel). | trap: Using only one length.
  variants: time ratio to cross: same versus opposite direction; passenger sees the other train for 8 s: its length; hard: trains of length l and 4l through a tunnel L from opposite ends, time difference given
  anchor: jee-hostserver001-1lgp0lhqz (easy, 2023)

### Chase and overtaking with uniform acceleration
- **MAS29 Catch-up: equal positions with a head start** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 0, last 2017, imp 0.134, picture no 0%)
  idea: One body catches the other when their positions (including the initial gap) are equal; with a common start, use relative acceleration and relative initial velocity. | trap: Equating speeds instead of positions, or forgetting the head start.
  variants: car 200 m behind a bus, both accelerate from rest; car from rest overtakes a truck moving at constant speed: time, and the relative speed when they meet
  anchor: jee-hostserver001-zrxJySXVzbi7z7PxEaecR (medium, 2017)
- **MAS30 Crossings when acceleration varies with time: count the roots of relative position** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2025, imp 1.0, picture no 0%)
  idea: With one acceleration linear in t and the other constant, the relative position is a cubic in t with a root at t = 0, so the cars can cross at most three times. | trap: Assuming a single crossing.
  variants: a_P increases linearly, a_Q constant, max number of crossings
  anchor: jee2025-jee_main_2025_2901_s2_q47 (hard, 2025)
- **MAS33 Maximum gap or avoiding a collision: relative velocity zero** (level 2-3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: The gap between two bodies is extreme (largest separation or closest approach) when their relative velocity becomes zero; to avoid a collision the relative stopping distance u_rel^2/(2 a_rel) must not exceed the gap. | trap: Making both bodies stop, or equating positions instead of velocities.
  variants: car starts from rest as a truck passes at constant speed: largest gap before overtaking; fast car behind a slow truck: minimum retardation to avoid hitting it

## Ranked by importance

1. MAS10 Distance in the nth second and equal time intervals (4.22)
2. MAS15 Acceleration from v as a function of x (4.205)
3. MAS20 Free fall from rest: t, v and h relations (3.536)
4. MAS18 v-t graph: slope, area, distance and displacement (3.496)
5. MAS11 Differentiate x(t) or r(t) for velocity and acceleration (3.161)
6. MAS02 Average speed over equal distances: harmonic mean (2.946)
7. MAS06 Braking: stopping distance proportional to u^2 (constant retardation) (2.797)
8. MAS27 Relative velocity on a line and combined rates (escalator, walker) (2.48)
9. MAS21 Drops at equal time gaps and the juggler (2.315)
10. MAS07 Multi-stage journey: accelerate, cruise, retard (v-t area) (1.924)
11. MAS26 Object released from a moving carrier keeps its velocity (1.84)
12. MAS03 Average speed when stages are fixed by time (time-weighted, mixed stages) (1.792)
13. MAS23 Throw from a tower: landing below the launch point (1.528)
14. MAS12 Velocity at the instant acceleration is zero (1.49)
15. MAS25 Two bodies in vertical motion: meeting (1.475)
16. MAS16 Time given as a function of position: invert, then a = v dv/dx (1.387)
17. MAS31 Turning point of x(t): v = 0, reversal, distance vs displacement (1.25)
18. MAS28 Trains crossing: time or length (1.234)
19. MAS08 Direct equations of motion (incl. v^2-x graph, constant vector acceleration) (1.049)
20. MAS30 Crossings when acceleration varies with time: count the roots of relative position (1.0)
21. MAS22a Vertical throw basics: v = u - gt, the top point, same speed back (0.926)
22. MAS19 Reading and converting motion graphs (x-t, v-t, a-t, v-h) (0.918)
23. MAS17 Squared relation x^2 = f(t): implicit differentiation, a as a power of x (0.902)
24. MAS22b Two instants at the same height: roots of the quadratic (0.737)
25. MAS13 Integrate v(t) or a(t) with the initial condition (0.655)
26. MAS01 Distance vs displacement; average speed vs average velocity (0.64)
27. MAS05 Average acceleration when the velocity reverses (0.512)
28. MAS24 Vertical throw with constant air resistance: rise and fall differ (0.41)
29. MAS04 Bouncing ball: average speed over infinite bounces (geometric series) (0.328)
30. MAS09a Speed at the mid-point of a uniformly accelerated stretch (0.328)
31. MAS14 Rate depends on the variable itself: separate variables and integrate (0.256)
32. MAS09b Two bodies from rest to the same finish: eliminate the times (0.21)
33. MAS29 Catch-up: equal positions with a head start (0.134)
34. MAS32 a-t graph: area gives the change in velocity (0)
35. MAS33 Maximum gap or avoiding a collision: relative velocity zero (0)
36. MAS34 Motion inside an accelerating lift: relative acceleration g + a (0)
37. MAS35 Stopping distance with reaction time: not proportional to u^2 (0)
