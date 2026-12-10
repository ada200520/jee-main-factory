# Parabola (Mathematics): type map, 26 types

Real JEE Main 2019-26: 99 questions, easy/medium/hard 7/38/55 %, pictures 0%. Anchors (25 types): 4/40/56 %. In scope 26 types, 15 asked twice -> 41 questions if every type is asked; pictures: yes 0 types, depends 0.

Reviewer verdict: major fixes. Merged PX01+PX03 (same vertex/a/LR-from-distances idea), PX04 into PX07 (Q040 = 2026 Q096: right angle at a moving point, centroid), PX27 into PX08 (outside-point tangent + area combo). Rebuilt PX05 as non-standard-form parabola (moved Q080, Q003; placed 2026 Q102, Q104). Split PX20 (vertex right-angle chord PX29). Moved Q085 to PX16 (symmetry about y = x). Added PX28 slope-form normals (JEE Main 2019 common normal). Fixed PX20 formula (y1+y2 = 4a/m). Levels lowered where real questions are medium. No figures. Unsure: 2024 syllabus text lists only standard forms and tangency, but 2024-26 papers still ask normals, focal chords, chords, so all kept; PX23 (angle between curves) kept. Teacher check: PX05 DE variant, PX22 G.P. question.

Level = band 1-4 by the level rule; real E/M/H = Bhokal difficulty of the type's real questions (easy 1-2, medium 3, hard 4-5). Picture: yes = draw it; depends = only when the set-up must be seen; no = words. x2 = ask twice in a chapter test.

## Definition and standard forms

### Vertex, focus, directrix, axis and latus rectum from the equation
- **PX01 Vertex, a and latus rectum from focus, directrix or vertex distances** x2 (level 1-3, real E/M/H 3/2/0, n=6, 2019-26: 5, last 2022, imp 1.637, picture no 0%)
  idea: The vertex is midway between the focus and the directrix, a = vertex-focus distance = half the focus-directrix distance, LR = 4a with ends (a, +-2a), focal distance = distance to the directrix; this holds for any orientation using perpendicular distance to an oblique line. | trap: Taking LR = 2a or a; using the focus's distance from the origin as a when the vertex is shifted; for an oblique directrix or tangent at the vertex using a horizontal distance instead of the perpendicular one.
  variants: L1: vertex from focus and an axis-parallel directrix; equation or a point not on it when vertex and focus are on the x-axis (2008, 2019, 2021); L2: LR from the vertex and an oblique directrix, or from the focus and the tangent at the vertex (2022); L3: latus rectum ends (a, +-2a) used as a common chord of two circles (2020); focal distance SP = x1 + a of a point
  anchor: pyq-jm-2022-07-27-s2-mat-13 (medium, 2022)
- **PX05 Parabola in a non-standard form: complete the square to read vertex, focus, latus rectum (also a family or a curve from a slope condition)** x2 (level 2-4, real E/M/H 0/2/3, n=6, 2019-26: 5, last 2026, imp 4.561, picture no 0%)
  idea: Bring the curve to (y-k)^2 = 4A(x-h) or (x-h)^2 = 4A(y-k) (vertex of y = ax^2+bx+c is (-b/2a, -D/4a)) and read vertex, focus, latus rectum, focal distance in the shifted axes; with a parameter, write the vertex in it and eliminate or optimise. | trap: Taking the focus of y^2 = 4x + 16 as (1, 0) without the shift; wrong sign of A when it opens left or down; for a family through a point, forgetting the relation between p and q before optimising.
  variants: L2: vertex or focus of a given shifted equation, then its distance to a circle or a line (2025, 2026); L3: family y = ax^2+bx+c with a parameter: locus of the vertex (AIEEE 2006) or minimise the vertex's distance from the x-axis (2026); L4 (hard): the curve comes from a tangent-slope condition (solve the differential equation first), then latus rectum, focus or focal distance of the shifted parabola (2022, 2024)
  anchor: jee-hostserver001-m6t9xsz2 (hard, 2025)

### Equation of a parabola from focus, directrix, vertex or axis
- **PX02 Equation of a parabola with an oblique directrix or axis (PS = PM)** x2 (level 2-4, real E/M/H 0/1/3, n=4, 2019-26: 4, last 2025, imp 3.41, picture no 0%)
  idea: Write (distance to the focus)^2 = (perpendicular distance to the directrix)^2; if only the vertex and directrix are given, the focus is the reflection of the directrix foot Z in the vertex (S = 2V - Z). | trap: Using the vertex as the focus; forgetting the a^2+b^2 under the line distance when squaring; with axis y = x putting the focus on the wrong side of the vertex.
  variants: L2: focus + oblique directrix given, put a stated abscissa and add the ordinates (2025); L3: axis y = x with vertex and focus at given distances from O, find the directrix then a point on the curve (2025); L4 (hard): vertex + oblique directrix -> focus by reflection -> expand to x^2 + ay^2 + bxy + ... -> sum of coefficients (2022, 2025)
  anchor: jee-hostserver001-m9fnusvh (hard, 2025)

## Locus

### Locus from tangents, normals, variable triangles and families of parabolas
- **PX07 Variable triangle on the parabola (right angle or tangent side): locus of its centroid or circumcentre** x2 (level 3-4, real E/M/H 0/0/4, n=4, 2019-26: 4, last 2026, imp 3.422, picture no 0%)
  idea: Take the moving point as (at^2, 2at), use the right-angle or tangency condition to get the other vertices in t, form the centroid or circumcentre and eliminate t (a parametric curve like x = 2t, y = t^2/3 is first turned into x^2 = 12y). | trap: Not expressing the second vertex through t (it moves too); for a right angle at a fixed point t0 of the parabola use (t1 + t0)(t2 + t0) = -4; wrong a when the curve is given parametrically.
  variants: L3: P on the parabola and A on the axis with angle OPA = 90 deg (or SA perpendicular to BA), locus or ordinate of the centroid (2022, 2026); L4 (hard): right-angled triangle inscribed with the right angle at a fixed point, locus of the centroid and its LR (2026); L4 (hard): triangle cut by x = 0, y = 3 and a variable tangent, locus of the circumcentre (2023)
  anchor: pyq-jm-2026-01-21-s2-q14 (hard, 2026)

### Locus of a midpoint or dividing point of a segment from a moving point on the parabola
- **PX06 Locus of a midpoint or dividing point of a segment from a moving point of the parabola** x2 (level 2-4, real E/M/H 0/3/3, n=8, 2019-26: 6, last 2026, imp 3.775, picture no 0%)
  idea: Let the moving point be (at^2,2at) or (x1,y1) on the curve, write the section/midpoint formula and eliminate the parameter | trap: Mixing up the ratio direction; with a foot of perpendicular (line y=x) the point itself is not on the line
  variants: L2: midpoint of a fixed point and a moving point, or the point dividing OQ / (0,-1)Q in a ratio (AIEEE 2005, 2015, 2020); L3: midpoint of the focus and a moving point, read the new directrix (2021); midpoint of chords through the vertex, then a second section locus (2026); L4 (hard): midpoint of P and its foot on y = x (2021); M midpoint of PN, line through M parallel to the axis meets the curve again (2020); locus conic, then its chord bisected at a point (2026)
  anchor: pyq-jm-2026-01-21-s1-q04 (hard, 2026)

## Tangents and chord of contact

### Equation of a tangent: point, slope and parametric form
- **PX08 Tangent of a given slope or through an outside point (c = a/m, contact (a/m^2, 2a/m))** x2 (level 2-4, real E/M/H 0/2/2, n=4, 2019-26: 4, last 2025, imp 2.377, picture no 0%)
  idea: y = mx + c touches y^2 = 4ax exactly when c = a/m (shift the origin for (y-k)^2 = 4a(x-h)), touching at (a/m^2, 2a/m); get m from a slope, a perpendicular line, an angle with a line, or a point the tangent must pass through. | trap: Using c = a/m without shifting for y^2 = 4(x - 9); an angle with a line gives two slopes; keeping the root in the wrong quadrant.
  variants: L2: tangent perpendicular to a given line, a point not on it or the contact point's distance from a circle's centre (2021, 2024); L3: tangent through an outside point touching in the first quadrant, then the region with the x-axis (2025, area part from Area under curves); L4 (hard): tangents making pi/4 with a line touch at A, B, then a condition with the focus (2022)
  anchor: jee-hostserver001-m9fnuskg (hard, 2025)
- **PX09 Tangent at a given point (T = 0, ty = x + at^2) with intercepts, directrix or a circle** (level 2-4, real E/M/H 0/2/1, n=3, 2019-26: 3, last 2023, imp 1.249, picture no 0%)
  idea: Use T=0 / the tangent at (x1,y1) (tangent to y^2=4ax at P(t) is ty=x+at^2) and combine with a line, circle centre or directrix | trap: Using the polar at a point not on the curve; arithmetic with the directrix intersection
  variants: L2: tangent at a point of a shifted curve meets the y-axis, combined with a second line (2023); L3: tangent at P(a, b) passes through a circle's centre, products of the possible a and b (2022); L4 (hard): tangent and normal at P meet the directrix at A, B, fourth vertex of square AQBP (2021)
  anchor: pyq-jm-2023-04-06-s1-q28 (medium, 2023)

### Tangents from an external point and perpendicular tangents
- **PX10 Perpendicular tangents meet on the directrix** (level 1-2, real E/M/H 1/0/0, n=2, 2019-26: 1, last 2021, imp 0.356, picture no 0%)
  idea: Tangents from P are perpendicular exactly when P lies on the directrix (shifted for a shifted parabola) | trap: Writing the director circle of a circle/ellipse; forgetting the shift (x-3)
  variants: L1: locus of the point from which tangents to y^2 = 4x or y^2 = 16(x-3) are at right angles (2010, 2021); L2: given tangent y = x + 2 of y^2 = 8x, point on it from which the other tangent is perpendicular (AIEEE 2007); tangents at the ends of a focal chord meet at right angles on the directrix
  anchor: jee-hostserver001-1ktfzhxju (easy, 2021)
- **PX11 Two tangents from an outside point: slopes as roots (sum, product, ratio) or locus** (level 3-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2024, imp 1.05, picture no 0%)
  idea: The tangent y = mx + a/m through (h, k) gives hm^2 - km + a = 0; use m1 + m2 = k/h and m1 m2 = a/h with the stated relation (ratio, angle, triangle shape) to find the point or its locus. | trap: Dividing by h when the point is on the y-axis; for a shifted or x^2-type parabola, rewriting the tangent condition first; an isosceles right triangle condition is about the angle between the tangents, not equal slopes.
  variants: L3: slope of one tangent is k times the other, point lies on a given curve (2022); locus of P when the tangents make a given angle; L4 (hard): tangents from P(0, 1) to a shifted x^2-type parabola, isosceles right triangle PQR (2024)
  anchor: jee-hostserver001-lvc583gl (hard, 2024)

### Chord of contact, polar of a point and pair of tangents
- **PX12 Chord of contact and the pole: triangle formed by two tangents and their chord** (level 2-4, real E/M/H 0/1/2, n=4, 2019-26: 3, last 2022, imp 1.315, picture no 0%)
  idea: Chord of contact from an external point is T=0; find its endpoints then use focus, areas, midpoints or orthocentre | trap: Using T=S1 instead of T=0; algebra for orthocentre; area signs
  variants: L2: tangents at two given points of a shifted parabola meet at P, area of PAB (2022); L3: tangents from an outside point, area of the triangle with the focus or the origin (2018, 2021); L4 (hard): tangents at P, Q meet at R(0, 1) on y^2 = 2x - 3, orthocentre of PQR (2022)
  anchor: pyq-jm-2022-07-28-s1-mat-11 (hard, 2022)

### Common tangents and circles or conics touching a parabola
- **PX13 Common tangent to parabola and another curve** x2 (level 2-4, real E/M/H 0/3/3, n=6, 2019-26: 6, last 2022, imp 2.212, picture no 0%)
  idea: Write the tangent as y=mx+a/m (or at the contact point) and impose the tangency condition for the circle/ellipse (distance = radius, c^2=a^2m^2+b^2) | trap: Choosing the wrong quadrant; not rejecting the extra root of m; parabola-parabola case needs equating tangent forms
  variants: L2: tangent at a given point is also tangent to a circle or ellipse, find the constant (2021); L3: common tangent of two parabolas y = x^2 and y = -(x-2)^2 (2022); tangents from a point also touch a circle (2022); L4 (hard): common tangents of a circle and a parabola, contact points in the first quadrant or 8|m1 m2| (2021, 2022)
  anchor: pyq-jm-2022-06-25-s1-mat-16 (hard, 2022)
- **PX14 Circle touching the parabola at a given point (centre on the normal)** x2 (level 3-4, real E/M/H 0/1/4, n=5, 2019-26: 5, last 2025, imp 2.491, picture no 0%)
  idea: The centre lies on the normal at the point of contact; add a second condition (passes through a point / touches an axis / given radius) to fix it | trap: Using tangent line direction instead of normal; assuming the circle is unique when two exist
  variants: L3: circle through a given point and touching y = x^2 at (2, 4): centre or A + C (2020, 2022); L4 (hard): circle touching the parabola at a point and an axis, sum of diameters or radius (2022, 2025); circle through vertex and focus touching a second parabola (2022)
  anchor: jee-hostserver001-m9dmw7e0 (hard, 2025)

## Normals

### Equation of a normal: point, slope and parametric form
- **PX15 Normal at a given point and where it meets the curve or the directrix** (level 2-4, real E/M/H 0/2/1, n=3, 2019-26: 3, last 2022, imp 1.065, picture no 0%)
  idea: Normal at (x1,y1) has slope -y1/(2a); normal at t meets curve again at t2=-t-2/t | trap: Using tangent slope; sign of the second parameter
  variants: L2: normal at t meets the parabola again at t2 = -t - 2/t (AIEEE 2003); L3: tangent and normal at P with the x-axis and the curve, area of PQR (2021); normal through an outside point, then tangent meets the directrix (2022); L4 (hard): parabola from vertex and directrix y = 1/2, normal at a point meets the curve again (2021)
  anchor: pyq-jm-2022-06-26-s1-mat-13 (medium, 2022)
- **PX28 Normals in slope form: normals from a point, co-normal feet, common normal** (level 3-4, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: The normal of slope m to y^2 = 4ax is y = mx - 2am - am^3; through (h, k) it gives a cubic in m (slopes add to 0, so the feet's ordinates add to 0 and their centroid is on the axis); a common normal of two coaxial parabolas comes from equating the two slope forms. | trap: Using the tangent form a/m; forgetting the shift in y^2 = 4b(x - c); three real normals from (h, 0) need h > 2a; the axis (m = 0) is always one normal.
  variants: L3: common normal (other than the axis) of y^2 = 4b(x - c) and y^2 = 8ax, a valid (a, b, c) (JEE Main 2019); L3: number of normals from a point on the axis (h > 2a); L4 (hard): three normals from a point, centroid of the feet or area of the feet's triangle

### Shortest distance from a point, line or circle to a parabola
- **PX16 Shortest distance between a parabola and a line (tangent parallel to the line)** (level 2-4, real E/M/H 0/2/1, n=3, 2019-26: 3, last 2025, imp 1.655, picture no 0%)
  idea: The nearest point of the curve to a line is where the tangent is parallel to the line; two curves that are mirror images in y = x are nearest across that line, so double the curve-to-line distance. | trap: Measuring from the vertex or an intersection point; for y = x^2 + 2 and x = y^2 + 2 missing the symmetry about y = x.
  variants: L2: shortest distance from x - y = 1 to x^2 = 2y, or the point of y = x^2 + 4 nearest to y = 4x - 1 (2021; AIEEE 2011 similar); L4 (hard): smallest circle touching y = x^2 + 2 and x = y^2 + 2, using symmetry about y = x (2025)
  anchor: jee-hostserver001-CA3h2nvK6MgPA2sGlp1klt7a0gw (medium, 2021)
- **PX17 Shortest distance from a point or a circle to a parabola (normal through the point)** x2 (level 2-4, real E/M/H 0/2/2, n=4, 2019-26: 4, last 2025, imp 2.377, picture no 0%)
  idea: The nearest point has its normal through the given point; for a circle, use the centre and subtract the radius | trap: Minimising a quartic wrongly; forgetting nearest point may be vertex when point is on the axis close to the vertex; subtracting radius
  variants: L2: point of y^2 = 6x nearest to (3, 3/2), or d^2 from a circle's centre (2021, 2024); L3: point of y^2 = 8x nearest to a circle's centre, circle with centre at that point (JEE Main 2016); L4 (hard): shortest distance from (a, 0) is 4, then a circle through it and the focus (2025); circle-to-parabola minimum, abscissa interval (2022)
  anchor: jee2025-jee_main_2025_2301_s2_q05 (hard, 2025)

## Position of a point and chords

### Focal chord: length, parameters and focal distances
- **PX18 Focal chord via parameters: t1 t2 = -1 and ends** x2 (level 2-4, real E/M/H 2/3/3, n=8, 2019-26: 8, last 2026, imp 7.222, picture no 0%)
  idea: A focal chord has parameters t and -1/t; length a(t+1/t)^2 = x1+x2+2a and 1/SP+1/SQ=1/a | trap: Using the ratio division of the focus wrongly; mixing x- and y- parameters
  variants: L2: one end of a focal chord given, length or the ratio in which the focus divides it (2019, 2025); L3: feet of perpendiculars from the ends on the directrix, trapezium area; circle on PS as diameter touches the tangent at the vertex (2025); point dividing a focal chord (2026); L4 (hard): focal chord of given length with PM:MQ = 3:1 (2023); SP.SQ given, circle on PQ as diameter (2025); directrix foot, slope of AB and a focal chord BC, area (2026)
  anchor: pyq-jm-2026-01-21-s2-q13 (medium, 2026)
- **PX19 Focal chord as a line through the focus with unknown slope** x2 (level 2-4, real E/M/H 0/3/3, n=6, 2019-26: 6, last 2024, imp 2.939, picture no 0%)
  idea: Write y=m(x-a) (focus form), intersect with the parabola and impose a second condition (tangent to a circle/hyperbola, subtends an angle, x-intercept, length 15, distance from origin) | trap: Slope sign errors; mixing the chord length formula 4a/sin^2(theta)
  variants: L2: length l = 4a cosec^2(theta) and distance from the vertex a sin(theta): l d^2, 10p^2 (2024); L3: x-intercept of a focal chord of a shifted parabola, its length (2023); L4 (hard): focal chord tangent to a circle or a hyperbola (2021, 2022); focal chord subtends 90 deg at (3, 0) and is a focal chord of an ellipse (2022)
  anchor: jee-hostserver001-lv0vxdso (medium, 2024)

### Chord joining two points and chords through the vertex
- **PX20 Chord through two parametric points: slope 2/(t1 + t2), sum of ordinates, length** (level 2-4, real E/M/H 0/0/3, n=3, 2019-26: 3, last 2026, imp 2.218, picture no 0%)
  idea: The chord joining P(t1), Q(t2) of y^2 = 4ax is 2x - (t1 + t2)y + 2a t1 t2 = 0 with slope 2/(t1 + t2), so a chord of slope m has y1 + y2 = 4a/m; fix the parameters from the given slope, ratio or length. | trap: Writing y1 + y2 = 2a/m; not seeing that |z - 3| = Re z is the parabola y^2 = 6x - 9; using the focal-chord relation t1 t2 = -1 for a chord not through the focus.
  variants: L2: length of the chord cut by a given line (JEE Main 2019); L3: chord of slope 1 of a parabola given as a complex-number locus, sum of ordinates (2021); L4 (hard): ordinates in ratio 1:2 with a given chord length, angle at the focus (2026); three points with feet of perpendiculars on a line parallel to the axis (2024)
  anchor: pyq-jm-2026-04-06-s1-q12 (hard, 2026)
- **PX29 Chord subtending an angle at the vertex (right angle: t1 t2 = -4, chord through (4a, 0))** (level 2-3, real E/M/H 0/2/0, n=2, 2019-26: 2, last 2026, imp 2.25, picture no 0%)
  idea: The angle at the vertex comes from the slopes of OP and OQ (2/t1 and 2/t2); for a right angle t1 t2 = -4, so x1 x2 = 16a^2, y1 y2 = -16a^2 and the chord passes through (4a, 0). | trap: Using the focus instead of the vertex; sign of y1 y2 (it is -16a^2); giving the obtuse angle.
  variants: L2: a line cuts the parabola at A, B, angle AOB at the vertex (2025); L2: right angle at the vertex, x1 x2 - y1 y2 or the fixed point of the chord (2026)
  anchor: pyq-jm-2026-01-22-s1-q05 (medium, 2026)

### Chord with a given midpoint and chord length
- **PX21 Chord with a given midpoint (T = S1)** x2 (level 2-4, real E/M/H 1/0/4, n=5, 2019-26: 5, last 2026, imp 3.682, picture no 0%)
  idea: Chord with midpoint (h,k) is T=S1; slope 2a/k; for a circle bisected by a parabola intersect T=S1 of the circle with the parabola | trap: Taking midpoint as a point on the curve; mixing which conic's T=S1 to use
  variants: L2: chord of y^2 = 12x bisected at (4, 1), a point on it (2024); L3: chord of x^2 = 8y bisected at (1, 5/4) meets another parabola (2024); L4 (hard): centroid of the focus and the chord ends given -> chord midpoint -> T = S1 -> (PQ)^2 (2023, 2026); three chords of a circle bisected by a parabola (2024)
  anchor: pyq-jm-2026-01-28-s2-q11 (hard, 2026)

## Parabola with other curves

### Intersection of a parabola with another parabola, circle or hyperbola
- **PX22 Points of intersection of a parabola with another curve, then a line or circle through them** x2 (level 3-4, real E/M/H 0/0/4, n=5, 2019-26: 4, last 2025, imp 3.159, picture no 0%)
  idea: Solve simultaneously (substitution) and use the resulting points: lines through them, common focus, circle intersection and a tangent line | trap: Missing the origin/other roots; setting two parabolas with the same focus requires finding both equations from the definition
  variants: L3: line through the intersection points of y^2 = 4ax and x^2 = 4ay (AIEEE 2004); L4 (hard): two parabolas with the same focus and perpendicular directrices, (AB)^2 (2025); circle and parabola meet at P, line through P touches two circles (2024); two parabolas meet on y = 1 with a G.P. condition (2023)
  anchor: jee-hostserver001-m6qh1xtj (hard, 2025)
- **PX23 Angle between a parabola and another curve at their intersection** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2019, imp 0.21, picture no 0%)
  idea: At the intersection point take both tangent slopes (dy/dx) and use tan(theta) = |(m1 - m2)/(1 + m1 m2)|. | trap: Using the slope of the line joining the intersection points; giving the obtuse angle.
  variants: y=10-x^2 and y=2+x^2
  anchor: jee-hostserver001-F5sELRdLShJaMlbMoRhND (medium, 2019)

### Mirror image of a parabola in a line
- **PX24 Mirror image of a parabola in a line** x2 (level 2-4, real E/M/H 0/3/2, n=5, 2019-26: 5, last 2026, imp 3.987, picture no 0%)
  idea: Reflect the vertex and focus (or swap x and y for line y=x, or use the reflection formula for x+y+4=0) and rebuild the parabola | trap: Reflection formula mistakes; keeping the old direction of opening
  variants: L2: image in y = x (swap x, y), tangent at a point (2021); image of x^2 = 4y in x - y = 1 written as (y + a)^2 = b(x - c) (2026); L3: reflect vertex and focus in x + 2y = 6, the new directrix (2022); L4 (hard): image of y^2 = 4x in x + y + 4 = 0 meets y + 5 = 0, distance AB and an area (2025)
  anchor: pyq-jm-2026-01-24-s2-q20 (medium, 2026)

### Area and shapes inscribed in a parabola: triangles, trapezium, rectangle, maximum area
- **PX25 Maximum-area triangle inscribed on an arc of a parabola** (level 3-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2019, imp 0.419, picture no 0%)
  idea: The third vertex of the maximum area triangle is where the tangent is parallel to the chord (tangent slope = chord slope); then area formula | trap: Maximising with calculus for full expression; picking the wrong arc
  variants: A(4,-4), B(9,6) on y^2=4x, arc AOB
  anchor: jee-hostserver001-AspiOe4ZyUJUoiRTgB09N (hard, 2019)
- **PX26 Symmetric figures inscribed in a parabola (triangle, rectangle, trapezium)** x2 (level 2-4, real E/M/H 0/3/2, n=5, 2019-26: 5, last 2026, imp 2.932, picture no 0%)
  idea: Use symmetry about the axis to write vertices as (x,+-y) and set area/side conditions; optimise by calculus for the rectangle | trap: Forgetting symmetry gives a factor of 2; maximising area without domain
  variants: L2: triangle with one vertex at the vertex and two on the y-axis, area given (2019); L3: equilateral triangle with a vertex at the vertex: area (2020) or the circle on AB as diameter (2026); maximum rectangle under y = 12 - x^2 (2019); L4 (hard): trapezium with sides parallel to the y-axis, a diagonal given (2025)
  anchor: jee-hostserver001-b93Qm4pBuW9a6iMQF5jgy2xukez5j28t (medium, 2020)

## Ranked by importance

1. PX18 Focal chord via parameters: t1 t2 = -1 and ends (7.222)
2. PX05 Parabola in a non-standard form: complete the square to read vertex, focus, latus rectum (also a family or a curve from a slope condition) (4.561)
3. PX24 Mirror image of a parabola in a line (3.987)
4. PX06 Locus of a midpoint or dividing point of a segment from a moving point of the parabola (3.775)
5. PX21 Chord with a given midpoint (T = S1) (3.682)
6. PX07 Variable triangle on the parabola (right angle or tangent side): locus of its centroid or circumcentre (3.422)
7. PX02 Equation of a parabola with an oblique directrix or axis (PS = PM) (3.41)
8. PX22 Points of intersection of a parabola with another curve, then a line or circle through them (3.159)
9. PX19 Focal chord as a line through the focus with unknown slope (2.939)
10. PX26 Symmetric figures inscribed in a parabola (triangle, rectangle, trapezium) (2.932)
11. PX14 Circle touching the parabola at a given point (centre on the normal) (2.491)
12. PX08 Tangent of a given slope or through an outside point (c = a/m, contact (a/m^2, 2a/m)) (2.377)
13. PX17 Shortest distance from a point or a circle to a parabola (normal through the point) (2.377)
14. PX29 Chord subtending an angle at the vertex (right angle: t1 t2 = -4, chord through (4a, 0)) (2.25)
15. PX20 Chord through two parametric points: slope 2/(t1 + t2), sum of ordinates, length (2.218)
16. PX13 Common tangent to parabola and another curve (2.212)
17. PX16 Shortest distance between a parabola and a line (tangent parallel to the line) (1.655)
18. PX01 Vertex, a and latus rectum from focus, directrix or vertex distances (1.637)
19. PX12 Chord of contact and the pole: triangle formed by two tangents and their chord (1.315)
20. PX09 Tangent at a given point (T = 0, ty = x + at^2) with intercepts, directrix or a circle (1.249)
21. PX15 Normal at a given point and where it meets the curve or the directrix (1.065)
22. PX11 Two tangents from an outside point: slopes as roots (sum, product, ratio) or locus (1.05)
23. PX25 Maximum-area triangle inscribed on an arc of a parabola (0.419)
24. PX10 Perpendicular tangents meet on the directrix (0.356)
25. PX23 Angle between a parabola and another curve at their intersection (0.21)
26. PX28 Normals in slope form: normals from a point, co-normal feet, common normal (0)
