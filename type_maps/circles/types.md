# Circles (Mathematics): type map, 31 types

Real JEE Main 2019-26: 114 questions, easy/medium/hard 5/43/52 %, pictures 1%. Anchors (30 types): 3/43/53 %. In scope 31 types, 12 asked twice -> 43 questions if every type is asked; pictures: yes 0 types, depends 1.

Reviewer verdict: major fixes. Split C01 (reading centre/radius vs real-circle condition, 2026 Q119) and C07 (inscribed square vs triangle centres). Merged C05 into C04 (circle through points) and C21 into C18 (normal = radius at contact). Moved Q021, Q065, Q066 to C06 (circle touching two lines), Q055 to C09, Q086 to C22 (angle of intersection), Q090/Q108 to new C31 (tangency condition, NTA text). Added C29 (chord bisected at a point: 2026 Q123, Q104) and C30 (common tangents, JEE Main 2019, no Bhokal question). Unsure: NTA 2024 text names only basics, but 2024-26 papers still ask two circles, family and chord of contact, so all kept in scope. Teacher check: C20 (chord of contact vs pole) and C23 (Q046 ellipse locus) may deserve splits.

Level = band 1-4 by the level rule; real E/M/H = Bhokal difficulty of the type's real questions (easy 1-2, medium 3, hard 4-5). Picture: yes = draw it; depends = only when the set-up must be seen; no = words. x2 = ask twice in a chapter test.

## Equation of a circle

### Centre and radius from the general equation of a circle
- **C01a Centre and radius from the general equation** (level 1-2, real E/M/H 1/0/0, n=2, 2019-26: 1, last 2021, imp 0.346, picture no 0%)
  idea: Centre (-g, -f) and r = sqrt(g^2 + f^2 - c) once x^2 and y^2 have coefficient 1; the other end of a diameter is 2C - P. | trap: Sign slip in the centre; not dividing by the x^2 coefficient first.
  variants: point diametrically opposite to a given point; join the centres of several circles: shape of the figure
  anchor: jee-hostserver001-yqOGL0vZWY5owc1JTs1kmliqxwh (easy, 2021)

### Condition for a second-degree equation to be a real circle
- **C01b When a second-degree equation is a real circle (radius condition)** (level 2-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2026, imp 1.578, picture no 0%)
  idea: ax^2 + 2hxy + by^2 + 2gx + 2fy + c = 0 is a circle only if a = b (not 0) and h = 0, and a real one only if g^2 + f^2 - c > 0 after dividing by a; a radius range becomes an inequality in the parameter. | trap: Using g^2 + f^2 - c before dividing by the x^2 coefficient; missing that the xy coefficient must vanish; r > 0 excludes the point circle.
  variants: equation with parameters represents a circle: xy coefficient 0 and equal x^2, y^2 coefficients give the parameter; radius in a range (0, R]: quadratic inequality in the parameter, count integers; hard: the parameters come from another chapter (vectors) and the circle condition picks the value
  anchor: pyq-jm-2026-01-21-s1-q19 (hard, 2026)

### Equation of a circle from centre, radius or diameter data
- **C02 Circle from its centre and radius data (diameters meet at the centre)** (level 2-4, real E/M/H 0/1/3, n=5, 2019-26: 4, last 2025, imp 2.389, picture no 0%)
  idea: Fix the centre first (two diameters meet at the centre; the centre may be given by another curve or a limit), get r from a point on the circle, the area or a perpendicular radius, then write (x-h)^2+(y-k)^2=r^2. | trap: Taking the diameter as the radius or r^2 wrongly from the area; points P with CP perpendicular to OC are C +/- r*(unit perpendicular), not points on the axes.
  variants: two diameters given: centre = their intersection, radius from the area (easy); centre known and circle through O: points P with CP perpendicular to OC (rotate the radius by 90 degrees); hard: the centre comes from another chapter (focus of a parabola, limit of an intersection point, diameters with an unknown parameter) and the circle condition then finds a parameter
  anchor: jee2025-jee_main_2025_2301_s2_q23 (hard, 2025)
- **C03 Circle on a segment as diameter: (x-x1)(x-x2)+(y-y1)(y-y2)=0** (level 2-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2022, imp 0.819, picture no 0%)
  idea: The circle on PQ as diameter is (x-x1)(x-x2)+(y-y1)(y-y2)=0; when the abscissae and ordinates of P, Q are roots of quadratics it is x^2-(sum)x+(product)+y^2-(sum)y+(product)=0 by Vieta, without solving. | trap: Mixing which quadratic gives the abscissae and which the ordinates; comparing with a given circle before making the x^2 coefficient 1.
  variants: ends given as points: diametric form directly; abscissae and ordinates are roots of two quadratics: Vieta gives the circle; hard: compare the Vieta circle with a given circle with unknown coefficients and find a combination of them
  anchor: jee-hostserver001-1l5ajotbj (hard, 2022)

### Circle through given points: circumcircle and centre on a line
- **C04 Circle through given points (perpendicular bisector; concyclic points)** x2 (level 2-4, real E/M/H 1/2/2, n=5, 2019-26: 5, last 2025, imp 3.459, picture no 0%)
  idea: Each pair of points on the circle puts the centre on their perpendicular bisector; three points fix x^2+y^2+2gx+2fy+c=0, and a fourth point is concyclic only if it satisfies that circle. | trap: Assuming a given chord is a diameter (Q067 says AB is not); start with the triple that contains the origin so c = 0.
  variants: four points concyclic: circle through the three easy points, plug the fourth for k (and r); two points + centre on a line: intersect the perpendicular bisector with the line; rectangle inscribed: its diagonal is a diameter, centre on a given diameter line; hard: centre on another circle gives two centres, or the points are a parabola's axis intercepts
  anchor: jee-hostserver001-m9gxgb8u (medium, 2025)

### Circles touching the axes or two given lines
- **C06 Circle touching the axes or two given lines (r = distance from centre)** x2 (level 2-4, real E/M/H 0/2/4, n=8, 2019-26: 6, last 2025, imp 3.385, picture no 0%)
  idea: A tangent line is at distance r from the centre: touching an axis at a given point puts the centre on the perpendicular there with r = |other coordinate|; touching two lines puts the centre on their angle bisector (midway between parallel lines, so the diameter equals the gap). | trap: Touching both axes gives centre (+/-r, +/-r) with signs set by the quadrant; through a given point this is a quadratic with TWO circles; for parallel tangents the radius is half the gap.
  variants: touches an axis at a given point and passes through another point; touches both axes, or two perpendicular lines such as x=3, y=2 or x+y=3, x-y=3, and passes through a point: quadratic in r, two circles, sum/product of roots; touches two parallel lines: diameter = distance between them, centre on the mid-parallel; locus of the centre of a circle touching two lines = their angle bisectors; hard: a figure (squares, foot of the perpendicular from a point of the circle to the chord AB joining the contact points) with the circle touching two sides
  anchor: jee2025-jee_main_2025_02apr_s1_q25 (hard, 2025)

### Circle with triangles and squares: incircle, circumcircle, inscribed figures
- **C07a Square inscribed in a circle** (level 2-3, real E/M/H 0/3/0, n=3, 2019-26: 3, last 2024, imp 1.49, picture no 0%)
  idea: A square inscribed in a circle has its diagonal equal to the diameter (side = r*sqrt(2)); its vertices are the centre +/- r along the two diagonal directions. | trap: Taking side = diameter; when the sides are parallel to y = x + c the diagonals are along the axes, so the vertices are (h +/- r, k) and (h, k +/- r).
  variants: sides parallel to the axes: vertex nearest the origin; sides parallel to a slanted line: sum of x^2 + y^2 over the vertices; square inscribed in the incircle of an equilateral triangle (r = a/(2*sqrt(3)))
  anchor: jee-hostserver001-lv0vxc6v (medium, 2024)
- **C07b Circle on a triangle: circumcircle, incircle, right angle in a semicircle** (level 2-4, real E/M/H 0/2/1, n=3, 2019-26: 3, last 2024, imp 1.377, picture no 0%)
  idea: Use the triangle centre the circle is built on: a right angle at a vertex makes the opposite side a diameter (circumcentre = its midpoint); the incentre is (aA + bB + cC)/(a + b + c) with inradius = area/s; an orthocentre fixes the third vertex. | trap: Using the centroid for the incentre or circumcentre; forgetting that an inscribed right angle makes the hypotenuse a diameter.
  variants: right angle at A in an inscribed triangle: BC is a diameter, area from AB; orthocentre given: find the third vertex, then the circle through it; hard: triangle cut off by a tangent and the axes, circle centred at its incentre through the origin
  anchor: jee-hostserver001-lvb294qv (medium, 2024)

### Parametric form of a circle
- **C08 Parametric point on a circle (h + r cos t, k + r sin t): extremes** (level 2-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2020, imp 0.262, picture no 0%)
  idea: Write a point of the circle as (h + r cos t, k + r sin t) (the other end of a diameter is t + pi) so a distance or expression becomes a function of t, then use the max/min of a cos t + b sin t. | trap: Forgetting that the other diameter end is (h - r cos t, k - r sin t) and that perpendicular distances carry an absolute value.
  variants: max/min of ax+by or of a distance for a point on a circle; hard: product of perpendicular distances from both ends of a variable diameter to a line
  anchor: pyq-jm-2020-09-04-s2-q74 (hard, 2020)

## Point, line and circle

### Position of a point with respect to a circle
- **C09 Point inside a circle; circle inside a region (sign of S1)** (level 3-4, real E/M/H 0/0/4, n=4, 2019-26: 4, last 2023, imp 1.659, picture no 0%)
  idea: A point is inside, on or outside S=0 as S1 <, =, > 0; a circle avoids the axes or stays inside a quadrant when r < |h| and r < |k|; combine these inequalities (and region boundaries) to get a parameter range or count lattice points. | trap: Strict vs non-strict inequalities; forgetting the real-circle condition r^2 > 0; lattice points on the boundary.
  variants: circle lies in a quadrant / does not meet the axes and a given point is inside it: range of c or k; point (p, p+1) inside a region bounded by a circle and a line: interval of p; hard: count integer points common to a circle region and an ellipse region
  anchor: jee-hostserver001-1lh23ruwz (hard, 2023)

### Position of a line with respect to a circle
- **C10 Line cuts or misses a circle (distance vs radius)** (level 2-4, real E/M/H 0/1/1, n=3, 2019-26: 2, last 2021, imp 0.618, picture no 0%)
  idea: A line cuts the circle in two points when the centre-to-line distance d < r and misses it when d > r; turn this into a range or a count of the line's parameter. | trap: Dropping the absolute value in d (the inequality is two-sided); end values excluded for two distinct points; a line between two circles also needs the centres on opposite sides.
  variants: 3x-4y=m cuts in two points: range of m; number of integral k for two distinct points; hard: a variable line lies between two circles without cutting either: d >= r for both and centres on opposite sides, sum of integral values
  anchor: pyq-jm-2021-08-31-s1-q86 (hard, 2021)

### Greatest and least distance from a point to a circle
- **C11 Greatest and least distance from a point to a circle** (level 2-4, real E/M/H 0/2/2, n=5, 2019-26: 4, last 2024, imp 1.757, picture no 0%)
  idea: The nearest and farthest points of a circle from a point (or from another circle) lie on the line through the centre: distances |d - r| and d + r. | trap: Using d instead of d +/- r; for a point inside, the least distance is r - d.
  variants: max/min of PQ or PQ^2 for Q on a circle; PA^2 + PB^2 is largest at the point of the circle farthest from the midpoint of AB; largest and smallest circles through a point with centre on a given circle; hard: smallest r so that two given circles lie inside a third (d + r_A <= r)
  anchor: jee-hostserver001-1ks0au11w (hard, 2021)

## Chords, intercepts and circle theorems

### Length of the chord cut off by a line
- **C12 Length of the chord cut by a line: 2*sqrt(r^2 - d^2)** x2 (level 2-4, real E/M/H 0/6/5, n=11, 2019-26: 11, last 2026, imp 7.861, picture no 0%)
  idea: The chord cut by a line is 2*sqrt(r^2 - d^2), d = distance from the centre to the line; used forward (find the length) or backward (a given length fixes r, the centre or a parameter). | trap: Forgetting the factor 2; using d instead of d^2; the backward use often gives two circles.
  variants: direct: chord of a known circle along a line; backward: the chord length fixes r or a parameter (two circles may fit); sum over a family of lines, or two parallel chords at a given distance; hard: the circle itself must first be built (touches a line with centre on an axis, centre from two perpendicular lines, inscribed equilateral triangle gives r), then the chord; the perpendicular bisector of a chord is a diameter: area of the quadrilateral with perpendicular diagonals
  anchor: pyq-jm-2026-04-02-s2-q10 (medium, 2026)

### Intercepts cut by a circle on the coordinate axes
- **C13 Intercepts on the axes and how many points a circle meets the axes** x2 (level 2-4, real E/M/H 0/3/3, n=6, 2019-26: 6, last 2026, imp 4.565, picture no 0%)
  idea: x-intercept = 2*sqrt(g^2 - c), y-intercept = 2*sqrt(f^2 - c); the circle meets an axis in 2, 1 or 0 points as g^2 - c (or f^2 - c) is >, = or < 0, and meeting the axes in exactly 3 points means it passes through the origin. | trap: Writing sqrt(g^2 - c) for the whole intercept; missing the origin case of 'exactly three points'.
  variants: touches one axis and cuts a given intercept on the other; intercepts given: find g, f, c, then a tangent or distance; number of points where a circle (centre from another chapter) meets the axes; hard: equal intercepts + exactly three meeting points => circle through the origin, then a chord condition
  anchor: pyq-jm-2026-04-02-s1-q24 (hard, 2026)

### Chord properties and basic theorems of a circle
- **C14 Diameter of one circle is a chord of another circle** (level 2-4, real E/M/H 0/2/1, n=4, 2019-26: 3, last 2024, imp 1.485, picture no 0%)
  idea: The line of centres is perpendicular to the common chord, which is a diameter of the first circle, so R^2 = r1^2 + (C1C2)^2. | trap: Adding the radii, or using the diameter 2*r1 in place of r1.
  variants: both centres given directly; hard: the second centre must be found first (intersection of two lines) or surd centres, r^2 asked
  anchor: jee-hostserver001-jaoe38c1lse5ofy4 (medium, 2024)
- **C15 Chord-centre geometry: perpendicular bisects the chord, angle at the centre** (level 2-3, real E/M/H 0/2/0, n=3, 2019-26: 2, last 2022, imp 0.871, picture depends 50%: the circle with centre O, points A and B on a radius and chord PQ perpendicular to OB (Q034); other questions are in words)
  idea: The perpendicular from the centre bisects a chord; a chord subtending angle t at the centre has length 2r sin(t/2) and lies at distance r cos(t/2); use these right triangles for lengths and areas. | trap: Putting parallel chords on the same side (on opposite sides the distances add); using t instead of t/2.
  variants: two parallel chords subtending given angles at the centre: distance between them; figure: chord perpendicular to a radius, area of a triangle; line through the centre at a given angle to a radius: area of the triangle formed
  anchor: jee-hostserver001-OavNaE5a4W4jEIN4sj1klugtqbo (medium, 2021, picture)

### Locus of the midpoints of chords
- **C16 Locus of midpoints of chords (CM perpendicular to the chord)** x2 (level 2-4, real E/M/H 0/2/2, n=5, 2019-26: 4, last 2026, imp 2.926, picture no 0%)
  idea: The midpoint M of a chord satisfies CM perpendicular to the chord: chords subtending a fixed angle at the centre have M on a concentric circle of radius r cos(t/2); chords through a fixed point P have M on the circle with CP as diameter. | trap: For chords from a point P ON the circle the other end is 2M - P; 'two distinct chords' needs discriminant > 0.
  variants: chords subtending a given angle at the centre: concentric circle; chords through a fixed point (the origin): circle on CP as diameter meets a line; hard: chords from a point on the circle bisected by a given line or the y-axis: midpoint (t, mt), other end on the circle => quadratic in t, distinct chords => D > 0
  anchor: jee-hostserver001-1ldwwp6i8 (hard, 2023)

## Tangents and normals

### Length of tangent and power of a point
- **C17 Power of a point: tangent length sqrt(S1) and PA*PB = S1** (level 1-4, real E/M/H 0/0/1, n=2, 2019-26: 1, last 2026, imp 1.384, picture no 0%)
  idea: For a point P outside the circle every secant gives PA*PB = S1 = (tangent length)^2; PA + PB = 2*PM (M the chord's midpoint), largest when the secant passes through the centre. | trap: Computing PA and PB separately; finding S1 before making the x^2, y^2 coefficients 1.
  variants: PA*PB for any line through P; length of the tangent from a point: sqrt(S1); hard: P from another curve (vertex of a parabola), maximum of (PR + PS)^2 over all secants
  anchor: pyq-jm-2026-04-05-s2-q11 (hard, 2026)

### Equation of a tangent to a circle
- **C18 Tangent at a known point: radius perpendicular to the tangent** x2 (level 2-4, real E/M/H 0/3/3, n=6, 2019-26: 6, last 2024, imp 2.324, picture no 0%)
  idea: At the point of contact the radius is perpendicular to the tangent, so the centre lies on the normal through that point at distance r (the tangent at (x1, y1) is T = 0). | trap: There are two centres, one on each side of the tangent; the extra condition (below the x-axis, alpha, beta > 0) picks one.
  variants: tangent at a point with the centre on a given line: radius; two equal circles touching at a point with a common tangent: centres = point +/- r*(unit normal); tangent at the origin to the circle through O, A, B: distances of A and B from it; hard: contact point fixed by its distance from the origin, or the normal through the centre meets another line
  anchor: pyq-jm-2021-03-17-s1-q74 (medium, 2021)

### Pair of tangents from an external point
- **C19 Pair of tangents: angle between them and its locus (director circle)** (level 3-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2026, imp 1.578, picture no 0%)
  idea: From P at distance d from the centre the tangents make angle T with sin(T/2) = r/d, and the angle at the centre between the contact radii is pi - T; points seeing the circle under a fixed angle lie on a concentric circle (perpendicular tangents: radius r*sqrt(2)). | trap: Confusing the angle AOB at the centre with the angle between the tangents (they add to pi); using T instead of T/2.
  variants: angle between the tangents given: find P or the tangent length; director circle: locus of the meet of perpendicular tangents; hard: angle AOB at the centre given: locus of the meet of the tangents at A and B
  anchor: pyq-jm-2026-01-21-s1-q10 (hard, 2026)

### Chord of contact and polar of a point
- **C20 Chord of contact and pole of a line** x2 (level 3-4, real E/M/H 0/1/6, n=7, 2019-26: 7, last 2023, imp 2.908, picture no 0%)
  idea: The chord of contact from P(x1,y1) is T = 0; conversely the tangents at the ends of a chord lx+my+n=0 meet at its pole, found by matching T = 0 with the line; CP is perpendicular to AB and CM*CP = r^2. | trap: Using the tangent at P instead of the chord of contact; matching coefficients before scaling both equations.
  variants: chord of contact from P: area of triangle PAB, ratio of areas PAB/CAB; chord of given length: tangents at its ends meet at P, distance of P from the chord; pole of a given line: tangents at the cut points meet there; hard: a tangent of one circle (or a line from an ellipse problem) cuts another circle; tangents at the cut points meet at its pole
  anchor: jee-hostserver001-1ldsuhn1h (hard, 2023)

## Two circles

### Orthogonal circles and angle of intersection
- **C22 Angle of intersection and orthogonal circles** (level 2-4, real E/M/H 0/1/1, n=4, 2019-26: 2, last 2024, imp 0.866, picture no 0%)
  idea: At a common point the two radii and the line of centres form a triangle: cos T = (r1^2 + r2^2 - d^2)/(2 r1 r2); orthogonal means d^2 = r1^2 + r2^2, i.e. 2gg' + 2ff' = c + c'; the common chord is 2 r1 r2 sin T / d. | trap: Sign or factor slip in 2gg' + 2ff' = c + c'; the angle between the radii and the angle between the circles are supplementary, check which is given.
  variants: locus of the centre of a circle through a point and orthogonal to a fixed circle; orthogonal circles of given radii: common chord length; hard: angle between the radii at a common point given: find the distance of centres, then the common chord
  anchor: jee-hostserver001-ezwzoSZQrfXnvICEWi3rsa0w2w9jx5zq07t (medium, 2019)

### Circles touching a given circle
- **C23 Circle touching a given circle** x2 (level 2-4, real E/M/H 0/2/4, n=7, 2019-26: 6, last 2025, imp 3.513, picture no 0%)
  idea: External/internal tangency: d=r1+r2 or |r1-r2|; use it to find radius, centre or locus | trap: Mixing internal (|r1 - r2|) and external (r1 + r2) touching; the contact point divides C1C2 internally in r1:r2 for external touching, externally for internal touching.
  variants: touching externally at a given point: centre of the other circle along the line of centres; contact point divides the line of centres in r1:r2, find a parameter; unknown circle through given points touching a fixed circle: d = r1 +/- r2; locus of the centre of a circle touching one circle internally and another externally: sum of distances constant (ellipse); hard: figure-based (square, circle touching two sides and another circle), then a tangent length
  anchor: jee-hostserver001-luy9clii (hard, 2024)

### Relative position of two circles and number of common tangents
- **C24 Relative position of two circles and common tangents** x2 (level 1-3, real E/M/H 4/3/0, n=7, 2019-26: 7, last 2026, imp 4.385, picture no 0%)
  idea: Compare d with r1+r2 and |r1-r2| to count common tangents and decide intersect/touch | trap: Off-by-one in tangent count
  variants: count common tangents (4, 3, 2, 1, 0) from d vs r1 + r2 and |r1 - r2|; two distinct intersection points: |r1 - r2| < d < r1 + r2 gives the range of r; least distance between points of two circles = d - r1 - r2; statement check about two given circles
  anchor: pyq-jm-2026-01-22-s1-q10 (medium, 2026)

### Common chord and radical axis
- **C25 Common chord (radical axis) S1 - S2 = 0** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2024, imp 0.64, picture no 0%)
  idea: The common chord of two intersecting circles is S1 - S2 = 0 (both written with x^2, y^2 coefficient 1); its length is 2*sqrt(r1^2 - d1^2) using either centre. | trap: Subtracting before making the x^2, y^2 coefficients equal to 1.
  variants: line of the common chord meets an axis: a distance; length of the common chord of two given circles; radical centre of three circles (syllabus, rare)
  anchor: jee-hostserver001-lv9s1zqi (medium, 2024)

## Family of circles, images and loci

### Locus problems that lead to a circle
- **C26 Locus leading to a circle** x2 (level 2-4, real E/M/H 0/4/2, n=7, 2019-26: 6, last 2026, imp 3.28, picture no 0%)
  idea: Take (x,y), apply the given condition (ratio of distances, sum of squares, tangent circle, moving segment), simplify to a circle | trap: Not recognising Apollonius circle
  variants: ratio of distances from two fixed points (Apollonius circle); sum of squares of distances from fixed points; point dividing the segment from a fixed point to a moving point of a circle (midpoint or m:n): a scaled circle; hard: chord of fixed length moving on a circle (dividing point on a concentric circle), or centroid of a triangle whose vertices on the axes lie on a fixed-radius circle through O
  anchor: jee-hostserver001-1lgvq76au (medium, 2023)

### Mirror image of a circle or point in a line
- **C27 Image (reflection) of a circle or point in a line** x2 (level 2-4, real E/M/H 0/3/3, n=7, 2019-26: 6, last 2025, imp 4.159, picture no 0%)
  idea: Reflect the centre; radius is unchanged | trap: Reflecting equation instead of centre
  variants: image of a point on a circle; image of circle in line then compare equations; family line through fixed point: locus of the image; hardest: reflect circle on a diameter of an intersecting circle
  anchor: jee-hostserver001-lv3ve68b (medium, 2024)

### Family of circles through intersections: S + λS' = 0 and S + λL = 0
- **C28 Family of circles: S + kS' = 0, S + kL = 0, point-circle + k*tangent** x2 (level 2-4, real E/M/H 0/1/2, n=3, 2019-26: 3, last 2026, imp 1.84, picture no 0%)
  idea: Every circle through the common points of S = 0 and S' = 0 (or S = 0 and a line L = 0) is S + kS' = 0 (S + kL = 0); a circle touching line L at P is (x-x1)^2 + (y-y1)^2 + kL = 0; one extra condition fixes k. | trap: For two conics k must make the x^2 and y^2 coefficients equal (and xy zero) before reading a circle; k = -1 gives the common chord, not a circle.
  variants: through the common points of two circles, with centre on a line or through a point; circle touching a line at a given point (point-circle + kL) cutting another circle at the ends of its diameter; hard: the common points of two ellipses lie on a circle: choose k so S + kS' is a circle, read centre and radius; smallest circle through the common points of a circle and a line: centre on the line
  anchor: pyq-jm-2026-01-23-s2-q10 (hard, 2026)

## Chords, intercepts and circle theorems

### Chord with a given midpoint: equation T = S1
- **C29 Chord with a given midpoint (T = S1); shortest chord through a point** (level 2-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2026, imp 2.25, picture no 0%)
  idea: The chord bisected at M is T = S1 (perpendicular to CM) with half-length sqrt(r^2 - CM^2); among chords through an inside point M the shortest (farthest from the centre) is the one bisected at M, the longest is the diameter. | trap: Taking the chord along CM (that is the diameter, the longest); not checking that M is inside the circle.
  variants: length of the chord whose midpoint is given: 2*sqrt(r^2 - CM^2); equation of the chord bisected at a given point (T = S1); hard: shortest chord / chord farthest from the centre through a point, of a circle that must first be built (circle on a chord as diameter)
  anchor: jee-hostserver001-m6qhovza (medium, 2025)

## Two circles

### Common tangents: length and point of intersection
- **C30 Common tangents of two circles: length, meeting point, tangent at contact** (level 2-3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: Direct common tangent length = sqrt(d^2 - (r1 - r2)^2), transverse = sqrt(d^2 - (r1 + r2)^2); direct tangents meet at the point dividing C1C2 externally in r1:r2, transverse ones internally; for touching circles the common tangent at the contact point is S1 - S2 = 0. | trap: Swapping the two length formulas (direct uses r1 - r2); internal vs external division for the meeting point.
  variants: circles touching: common tangent S1 - S2 = 0 passes through which point; length of a direct or transverse common tangent; point where the common tangents meet, then the tangent's equation (distance = r)

## Tangents and normals

### Condition of tangency and tangent of a given slope
- **C31 Tangency condition and tangent of a given slope (point of contact)** (level 2-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2025, imp 1.64, picture no 0%)
  idea: A line touches the circle exactly when the centre-to-line distance equals r (y = mx + c touches x^2 + y^2 = a^2 iff c^2 = a^2(1 + m^2)); the point of contact is the foot of the perpendicular from the centre. | trap: Giving only one of the two tangents y = mx +/- a*sqrt(1 + m^2); taking a wrong point of the line as the contact point instead of the foot of the perpendicular.
  variants: tangents of a given slope, or parallel/perpendicular to a given line; a line through two points meets the circle at only one point: find the contact point; hard: one line touches a circle and an ellipse: contact points, then a length or area
  anchor: jee-hostserver001-m9ghxm2m (hard, 2025)

## Ranked by importance

1. C12 Length of the chord cut by a line: 2*sqrt(r^2 - d^2) (7.861)
2. C13 Intercepts on the axes and how many points a circle meets the axes (4.565)
3. C24 Relative position of two circles and common tangents (4.385)
4. C27 Image (reflection) of a circle or point in a line (4.159)
5. C23 Circle touching a given circle (3.513)
6. C04 Circle through given points (perpendicular bisector; concyclic points) (3.459)
7. C06 Circle touching the axes or two given lines (r = distance from centre) (3.385)
8. C26 Locus leading to a circle (3.28)
9. C16 Locus of midpoints of chords (CM perpendicular to the chord) (2.926)
10. C20 Chord of contact and pole of a line (2.908)
11. C02 Circle from its centre and radius data (diameters meet at the centre) (2.389)
12. C18 Tangent at a known point: radius perpendicular to the tangent (2.324)
13. C29 Chord with a given midpoint (T = S1); shortest chord through a point (2.25)
14. C28 Family of circles: S + kS' = 0, S + kL = 0, point-circle + k*tangent (1.84)
15. C11 Greatest and least distance from a point to a circle (1.757)
16. C09 Point inside a circle; circle inside a region (sign of S1) (1.659)
17. C31 Tangency condition and tangent of a given slope (point of contact) (1.64)
18. C01b When a second-degree equation is a real circle (radius condition) (1.578)
19. C19 Pair of tangents: angle between them and its locus (director circle) (1.578)
20. C07a Square inscribed in a circle (1.49)
21. C14 Diameter of one circle is a chord of another circle (1.485)
22. C17 Power of a point: tangent length sqrt(S1) and PA*PB = S1 (1.384)
23. C07b Circle on a triangle: circumcircle, incircle, right angle in a semicircle (1.377)
24. C15 Chord-centre geometry: perpendicular bisects the chord, angle at the centre (0.871)
25. C22 Angle of intersection and orthogonal circles (0.866)
26. C03 Circle on a segment as diameter: (x-x1)(x-x2)+(y-y1)(y-y2)=0 (0.819)
27. C25 Common chord (radical axis) S1 - S2 = 0 (0.64)
28. C10 Line cuts or misses a circle (distance vs radius) (0.618)
29. C01a Centre and radius from the general equation (0.346)
30. C08 Parametric point on a circle (h + r cos t, k + r sin t): extremes (0.262)
31. C30 Common tangents of two circles: length, meeting point, tangent at contact (0)
