# Ellipse (Mathematics): type map, 27 types

Real JEE Main 2019-26: 78 questions, easy/medium/hard 8/42/50 %, pictures 0%. Anchors (24 types): 8/42/50 %. In scope 27 types, 13 asked twice -> 40 questions if every type is asked; pictures: yes 0 types, depends 0.

Reviewer verdict: major fixes. Merged EX15 into EX14 (same T = S1 idea; length is the hard form). Split EX16 (PA x PB distance form -> EX24) and EX21 (largest inscribed circle -> EX25). EX02 rebuilt as same-eccentricity ellipses (Q021, Q066, Q078, 2026 Q082); Q005, Q006 moved to EX01. Moved Q073 to EX03, Q052 to EX04, Q023 and 2026 Q081 to EX16, 2026 Q084 to EX18, 2026 Q087 to new EX23 (locus definition). Added EX26 (when an equation is an ellipse, JEE 2019), EX27 position of point/line, EX28 focal chord (syllabus only). EX21 picture now no. Q063 = Q077 duplicate. Unsure: normals, pair of tangents, tangent loci are beyond the 2024 syllabus text but kept.

Level = band 1-4 by the level rule; real E/M/H = Bhokal difficulty of the type's real questions (easy 1-2, medium 3, hard 4-5). Picture: yes = draw it; depends = only when the set-up must be seen; no = words. x2 = ask twice in a chapter test.

## Standard form and definition of the ellipse

### Writing the equation of an ellipse from given conditions
- **EX01 Equation of the ellipse from two given conditions** x2 (level 1-3, real E/M/H 1/4/0, n=8, 2019-26: 5, last 2026, imp 3.73, picture no 0%)
  idea: Turn the two given facts (points on it, a focus, e, an axis length, axis ends read from a described figure) into two equations in a^2 and b^2, solve, then answer the asked quantity. | trap: When the foci are on the y-axis (or a<b is stated) the major axis is vertical: e^2 = 1 - a^2/b^2 and LR = 2a^2/b; students use the x-axis formulas.
  variants: L1: foci on the y-axis and minor axis given -> which point lies on it; L2: two points on it -> linear equations in 1/a^2, 1/b^2 -> e; L2: e and one point -> a^2+b^2; or focus and e -> a, b, then a triangle area with a point on it; L2-3: axis ends read from a description (rectangle around a given ellipse, circle diameters as semi-axes, lines cutting the axes at the vertices); L3: a<b stated (vertical major axis) with e and a point -> latus rectum 2a^2/b
  anchor: jee-hostserver001-iduWy6AjPu6GT3dkEG3rsa0w2w9jxb09lba (easy, 2019)

## Eccentricity, latus rectum and directrices

### Eccentricity from axis lengths and focus data
- **EX02 Two ellipses with the same eccentricity (similar ellipses)** x2 (level 3-4, real E/M/H 0/0/4, n=4, 2019-26: 4, last 2026, imp 3.578, picture no 0%)
  idea: Equal eccentricity fixes the same axis ratio (minor/major = sqrt(1-e^2)) in both ellipses, so one known length of either ellipse gives every length of the other; first see which one has a vertical major axis. | trap: For the ellipse with A<B the major axis is B, so e^2 = 1 - A^2/B^2; students write 1 - B^2/A^2, or mix full and semi axes.
  variants: L3: one ellipse horizontal, the other vertical, same e; a latus-rectum relation -> distance between the foci of the second; L3: second ellipse passes through the first's major-axis ends with foci at its minor-axis ends, same e -> e from a quadratic; L4: chain of similar ellipses (minor axis of one = major axis of the next) -> areas pi*a*b form a GP, sum to infinity; L4: two same-e ellipses (one horizontal, one vertical) meet at four points -> area of the rectangle they form
  anchor: pyq-jm-2026-01-24-s1-q08 (hard, 2026)
- **EX04 Eccentricity from a relation between the axes, the foci or an angle** x2 (level 1-4, real E/M/H 1/3/2, n=8, 2019-26: 6, last 2025, imp 4.094, picture no 0%)
  idea: Write the given fact in a, b and ae (minor axis vs distance between foci, angle at a minor-axis end with tan(half angle) = ae/b, a parameter found elsewhere) and use e^2 = 1 - b^2/a^2. | trap: Taking e = b/a, mixing full lengths 2a, 2b, 2ae with semi lengths, or using the whole angle instead of half of it.
  variants: L1: minor axis and distance between foci (one a fraction of the other) -> e; L2: foci subtend a right angle (or 60 deg) at a minor-axis end -> e; L3: b^2 or n supplied by another chapter (sets, polygon counting, a line touching a circle), then e of the given ellipse; L4: minor axis subtends a given angle at the foci, with latus rectum and shifted centre -> (2a + 2b)^2
  anchor: jee-hostserver001-m9e5j1td (medium, 2025)

## Standard form and definition of the ellipse

### Ellipse as a locus: sum of focal distances and focus-directrix definition
- **EX03 Focal distances of a point: SP + S'P = 2a, SP = a - ex, S'P = a + ex** x2 (level 1-4, real E/M/H 1/1/3, n=5, 2019-26: 5, last 2026, imp 4.512, picture no 0%)
  idea: For P(x, y) on the ellipse the focal distances are a - ex and a + ex, so their sum is 2a and their product a^2 - e^2x^2; a right angle at P (circle on SS' as diameter) gives area of triangle SPS' = b^2. | trap: Using the distance formula with surds instead of a +/- ex, taking the sum as 2b or 2ae, or missing that two ellipses can satisfy a product condition.
  variants: L1: PA + PB where A, B are the foci -> 2a; L2: SP^2 + S'P^2 - SP*S'P given -> (2a)^2 - 3(a^2 - e^2x^2) -> x of P; L3: product of focal distances at a given point (centre of a circle) -> parameter; L4: product given at a fixed point -> two possible ellipses, difference of their e; L4: circle centred at the centre through both foci meets the ellipse at P -> right angle at P -> area b^2 -> distance between foci
  anchor: jee-hostserver001-m6ulvdli (hard, 2025)
- **EX23 Locus that is an ellipse by definition (sum of distances to two fixed points)** (level 2-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2026, imp 1.25, picture no 0%)
  idea: When a moving point's distances to two fixed points add to a constant larger than their separation, its locus is an ellipse with those points as foci and 2a = that constant, so e = separation/(2a). | trap: With circles on AB touching a fixed circle internally, the midpoint M has OM + MA = R, so the locus of B is the doubled copy (foci and 2a doubled), not M's ellipse.
  variants: L2: PS + PS' = constant given directly -> identify the ellipse, its axes or e; L3: centre of a circle touching one circle internally and another externally -> ellipse with the two centres as foci; L4: circles with a variable diameter AB touch a fixed circle internally -> locus of B, its e
  anchor: pyq-jm-2026-04-02-s2-q23 (hard, 2026)

## Eccentricity, latus rectum and directrices

### Latus rectum of an ellipse: length, ends and related conditions
- **EX05 Latus rectum 2b^2/a combined with e or another length** x2 (level 2-4, real E/M/H 0/6/3, n=10, 2019-26: 9, last 2026, imp 5.429, picture no 0%)
  idea: Combine LR = 2b^2/a = 2a(1 - e^2) with one more given fact (e, focus-to-nearest-vertex a - ae, axis difference, a focus) to find a and b. | trap: Using 2a^2/b for a horizontal major axis, or taking the focus-to-nearest-vertex distance as ae instead of a - ae.
  variants: L2: LR with e, focal distance or axis difference -> e, a point on it or LR; L2: a, b supplied by a side calculation (composite functions, circle on AB as diameter) -> LR and e; L3: e is the max or min of a quadratic, LR given -> a^2 + b^2; L3: LR and e given -> e of the hyperbola x^2/a^2 - y^2/b^2 = 1; L4: semi-minor axis = OQ, Q the meet of the common tangents of a circle and a parabola -> l/e^2
  anchor: jee-hostserver001-m9dqgj28 (medium, 2025)

### Directrices of an ellipse and their distance from centre and focus
- **EX06 Directrix x = +/- a/e and focus-to-directrix distance** x2 (level 1-4, real E/M/H 0/1/2, n=5, 2019-26: 3, last 2024, imp 1.255, picture no 0%)
  idea: Each directrix is a/e from the centre, so focus-to-directrix = a/e - ae and the directrices are 2a/e apart; combine with e to get a and b. | trap: When a focus (not the centre) is at the origin, the directrix x = 4 is not a/e: use a/e - ae = 4; also taking the directrix at x = a.
  variants: L1: centre at origin, e and one directrix -> equation; L2: distance between foci and between directrices -> LR; L3: focus at the origin with a directrix (shifted centre) -> semi-major axis; L4: directrix found from another figure (reflected ray, dividing point) -> other directrix or LR; an oblique directrix needs PS = e*PM
  anchor: pyq-jm-2024-01-30-s2-q15 (hard, 2024)

### Ellipse with centre not at the origin: completing the square
- **EX07 Ellipse with centre not at the origin** x2 (level 1-3, real E/M/H 2/2/0, n=4, 2019-26: 4, last 2026, imp 2.987, picture no 0%)
  idea: Shift to the centre (complete the squares, or take the midpoint of the foci) to read a, b and the axis direction, then use the standard formulas for e, LR, axes or the ranges of x and y. | trap: Reading a^2, b^2 before making the right side 1, or missing that foci (2,5), (2,-3) put the major axis on x = 2 (vertical).
  variants: L1: centre, a focus and a vertex on one line -> LR; L2: complete the squares -> ranges of x and y (|x - h| <= a); L2: LR of x^2 + 4y^2 + 2x + 8y - lambda = 0 given -> lambda and the major axis; L3: foci on a vertical line with e -> LR (vertical major axis)
  anchor: pyq-jm-2026-01-28-s2-q08 (easy, 2026)

## Parametric form and auxiliary circle

### Triangles, rectangles and circles built on points of an ellipse
- **EX08 Figures on the vertices and foci: rhombus, its incircle, circle through the foci** (level 1-4, real E/M/H 0/0/1, n=3, 2019-26: 1, last 2023, imp 0.701, picture no 0%)
  idea: Write the axis ends (+/-a, 0), (0, +/-b) and the foci (+/-ae, 0) as points and use plain coordinate geometry: rhombus area 2ab, its incircle radius ab/sqrt(a^2 + b^2), a circle through both foci. | trap: Using 4ab for the rhombus area, or ab/(a + b) for its incircle radius.
  variants: L1: circle through both foci with a given centre; L1: area of the quadrilateral on the four vertices; L4: circle touching the four chords joining the axis ends (r = ab/sqrt(a^2 + b^2)) summed over a family of ellipses
  anchor: jee-hostserver001-1lguvb7is (hard, 2023)
- **EX09 Maximum area of a triangle with a vertex on the ellipse or its enclosing circle** (level 3-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2025, imp 1.41, picture no 0%)
  idea: Take the moving vertex as (a cos t, b sin t) (or on the auxiliary circle x^2 + y^2 = a^2, the least circle enclosing the ellipse), write the area as a function of t and maximise. | trap: Assuming the maximum at a symmetric spot without differentiating, or taking the enclosing circle's radius as b or ae.
  variants: L3: largest rectangle inscribed with sides parallel to the axes = 2ab; L3: triangle with a vertex at a major-axis end and a side parallel to the y-axis, max area given -> e; L4: vertex on the least enclosing circle, base of length 2a through (0, -b) -> maximum area
  anchor: jee-hostserver001-m9gxgb5u (hard, 2025)

## Tangents and normals

### Tangent to an ellipse: point, slope and parametric forms
- **EX10 Tangent with a given slope: c^2 = a^2m^2 + b^2** x2 (level 2-4, real E/M/H 0/2/2, n=4, 2019-26: 4, last 2026, imp 2.905, picture no 0%)
  idea: The line y = mx + c touches the ellipse iff c^2 = a^2m^2 + b^2, with point of contact (-a^2m/c, b^2/c); for a shifted ellipse apply it after moving to the centre. | trap: Missing the second tangent (c = +/- sqrt(a^2m^2 + b^2)), or using the condition without shifting when the centre is not the origin.
  variants: L2: line touching a given (possibly shifted) ellipse -> unknown coefficient; L3: tangent perpendicular or parallel to a given line -> point of contact -> area of triangle SPS' or a focal distance a +/- ex; L4: two parallel tangents y = x + p and the diameter y = x -> area of the quadrilateral of contact and meeting points
  anchor: jee-hostserver001-m9fnusiy (hard, 2025)
- **EX11 Tangent at a given point or in parametric form** (level 2-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2021, imp 0.655, picture no 0%)
  idea: Use the tangent at (x1, y1): xx1/a^2 + yy1/b^2 = 1, or at t: (x cos t)/a + (y sin t)/b = 1, then compare coefficients or find where it meets the axes or other lines. | trap: Matching (x cos t)/a + (y sin t)/b = 1 to the wrong ellipse after scaling (a and b swapped), or placing x1, y1 wrongly in the tangent.
  variants: L2: line with cos t and sin t touches which curve; L2: a given line touches at a given point -> a, b, then LR (JEE Main 2019); L3: tangents at the ends of the latera recta form a rhombus of area 2a^2/e (JEE Main 2015); L3: intercepts of the tangent at t on the axes -> least triangle area or least intercept sum (JEE Main 2021); L4: tangent at P meets the tangents at the major-axis ends at B, C -> circle on BC passes through the foci
  anchor: pyq-jm-2021-08-31-s1-q75 (medium, 2021)

### Director circle, perpendiculars from foci on tangents and pair of tangents
- **EX12 Tangents from an outside point: pair of tangents, chord of contact, director circle** (level 2-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2022, imp 0.819, picture no 0%)
  idea: From (h, k) the two tangent slopes are the roots of (h^2 - a^2)m^2 - 2hkm + (k^2 - b^2) = 0 and the contact points lie on the chord of contact hx/a^2 + ky/b^2 = 1; perpendicular tangents meet on x^2 + y^2 = a^2 + b^2. | trap: Writing the tangent at (h, k) although (h, k) is not on the ellipse; treating the chord of contact as a tangent.
  variants: L2: perpendicular tangents -> director circle x^2 + y^2 = a^2 + b^2; L3: acute angle between the two tangents from a point; L4: tangents at P, Q meet at R -> chord of contact -> P, Q -> SP^2 + SQ^2
  anchor: pyq-jm-2022-07-26-s2-mat-11 (medium, 2022)

### Normal to an ellipse: equation at a point, slope form and conditions
- **EX13 Normal at a point or with a given slope** (level 2-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2020, imp 0.524, picture no 0%)
  idea: The normal at (x1, y1) is a^2x/x1 - b^2y/y1 = a^2 - b^2 (slope a^2y1/(b^2x1)); use it to find where it meets the axes, a given point or a given direction. | trap: Using the tangent's slope -b^2x1/(a^2y1) for the normal, or dropping a^2 - b^2 on the right side.
  variants: L2: normal at a point found from e and a directrix; L3: normal parallel to a given line -> P -> tangent at P through a point (JEE Main 2019); L3: tangent and normal at a point meet the y-axis -> circle on that segment (JEE Main 2023); L4: normal at a latus-rectum end passes through a minor-axis end -> e^4 + e^2 - 1 = 0
  anchor: pyq-jm-2020-09-04-s2-q66 (medium, 2020)

## Position of point, line and chords

### Length of a chord, chord with given midpoint and focal chord
- **EX14 Chord with a given midpoint (T = S1): its equation and its length** x2 (level 1-4, real E/M/H 1/1/4, n=6, 2019-26: 6, last 2025, imp 5.64, picture no 0%)
  idea: The chord bisected at (h, k) is hx/a^2 + ky/b^2 = h^2/a^2 + k^2/b^2; for its length solve it with the ellipse and use |x1 - x2| sqrt(1 + m^2). | trap: Using T = 0 (the chord of contact) instead of T = S1, or slips in the quadratic when finding the length.
  variants: L1: equation of the chord with a given midpoint; L2: chord given as alpha x + beta y = c -> scale T = S1 to match -> alpha + beta; L3-4: length of the chord with a given midpoint (surd answer); L4: midpoint and length given -> unknown constant
  anchor: jee-hostserver001-m6ri5130 (hard, 2025)
- **EX16 Line meets the ellipse: chord end points, length, angle at the centre** x2 (level 2-4, real E/M/H 0/2/1, n=3, 2019-26: 3, last 2026, imp 1.987, picture no 0%)
  idea: Substitute the line in the ellipse, solve for the two meeting points (or use sum and product of roots), then find the chord length, the circle on the chord or the angle it subtends at the centre. | trap: Taking the angle at the centre as acute when the dot product of OA and OB is negative (the answer is obtuse), or halving the chord twice for the circle's radius.
  variants: L2: radius of the circle with the chord as diameter; L2-3: angle subtended at the centre by the chord (find both points or homogenise); L3: chord length or area with the centre from the two roots
  anchor: pyq-jm-2026-01-23-s1-q01 (medium, 2026)
- **EX24 Line through a fixed point: PA x PB from the distance form** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2025, imp 1.0, picture no 0%)
  idea: Write the line through P(x0, y0) as x = x0 + r cos t, y = y0 + r sin t; the quadratic in r has roots PA and -PB, so PA x PB = |S1| / (cos^2 t/a^2 + sin^2 t/b^2), then optimise over t. | trap: Forgetting the roots carry signs (P inside: A and B on opposite sides), or maximising the denominator instead of the product.
  variants: L3: PA x PB for a given direction through an inside point; L4: direction that makes PA x PB largest -> PA^2 + PB^2
  anchor: jee-hostserver001-m9fnuqu6 (hard, 2025)
- **EX28 Focal chord: its ends and its two segments** (level 2-3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: For a chord through a focus, 1/SP + 1/SQ = 2a/b^2 (semi-latus rectum is the harmonic mean), its length at angle t to the major axis is 2ab^2/(a^2 sin^2 t + b^2 cos^2 t), and the tangents at its ends meet on the matching directrix. | trap: Using the parabola's focal-chord rule, or taking the full latus rectum 2b^2/a as the harmonic mean.
  variants: L2: one segment of a focal chord given -> the other; L3: focal chord with a given slope -> its length; L3: tangents at the ends of a focal chord meet on the directrix -> point or locus

### Chords through the origin or subtending a given angle: perpendicular chords, circle on a c...
- **EX17 Perpendicular chords through the centre: 1/OP^2 + 1/OQ^2 = 1/a^2 + 1/b^2** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2023, imp 0.512, picture no 0%)
  idea: A point at distance r from the centre in direction t satisfies 1/r^2 = cos^2 t/a^2 + sin^2 t/b^2, so for two perpendicular directions the reciprocals of the squared half-chords add to 1/a^2 + 1/b^2. | trap: Chord PQ = 2r through the centre, so 1/PQ^2 = 1/(4r^2); students drop the factor 4.
  variants: L2: 1/PQ^2 + 1/RS^2 for perpendicular chords through the centre; L3: one chord's end given, the other chord's length from the polar formula
  anchor: jee-hostserver001-1lgrg5nwu (medium, 2023)

## Locus problems on the ellipse

### Locus of midpoint or dividing point of a segment from a fixed point to the ellipse
- **EX18 Locus of a point built from a moving point on a curve (midpoint, dividing point, image)** x2 (level 2-4, real E/M/H 0/3/1, n=4, 2019-26: 4, last 2026, imp 2.627, picture no 0%)
  idea: Write the moving point as (a cos t, b sin t) or (h, k) on its curve, express the new point by the section formula or the given map, eliminate the parameter to get a new ellipse, then read its e. | trap: Section ratio taken the wrong way round, or not seeing that the new ellipse has a vertical major axis.
  variants: L2: midpoint of a fixed point and a point on the ellipse -> new ellipse or its e; L2: point (2h + 1, 3k + 2) with (h, k) on a circle -> shifted ellipse with vertical major axis, e; L4: R divides PQ, Q on the auxiliary circle with the same x as P -> locus and its e
  anchor: pyq-jm-2026-01-24-s2-q23 (medium, 2026)

### Locus from tangents and normals: foot of perpendicular and intersection points
- **EX19 Locus built from a variable tangent (foot of a perpendicular, intercept midpoint)** (level 2-4, real E/M/H 0/1/0, n=2, 2019-26: 1, last 2020, imp 0.331, picture no 0%)
  idea: Take the tangent y = mx +/- sqrt(a^2m^2 + b^2) (or at t), find the asked point (foot of the perpendicular from the centre or a focus, midpoint of the part between the axes) and eliminate m or t. | trap: From a focus the feet lie on the auxiliary circle x^2 + y^2 = a^2; from the centre the locus is (x^2 + y^2)^2 = a^2x^2 + b^2y^2, not a circle.
  variants: L2: foot of the perpendicular from a focus -> auxiliary circle; pick the point on it; L2: product of the perpendiculars from both foci to any tangent = b^2; L3: foot from the centre -> (x^2 + y^2)^2 = a^2x^2 + b^2y^2; L3: midpoint of the tangent's intercept between the axes -> a^2/(4x^2) + b^2/(4y^2) = 1 (JEE Main 2019)
  anchor: pyq-jm-2020-09-06-s1-q65 (medium, 2020)

## Ellipse together with other curves

### Ellipse combined with a circle, parabola or hyperbola
- **EX20 Common tangent of the ellipse and a circle, parabola or hyperbola** x2 (level 2-4, real E/M/H 0/1/3, n=4, 2019-26: 4, last 2023, imp 1.659, picture no 0%)
  idea: Write y = mx + c, put each curve's tangency condition (ellipse c^2 = a^2m^2 + b^2, circle c^2 = r^2(1 + m^2), parabola c = a/m, hyperbola c^2 = a^2m^2 - b^2) and equate to find m and c. | trap: Using the ellipse condition for the hyperbola (sign of b^2), or keeping a tangent that breaks a stated quadrant condition.
  variants: L2: ellipse and a concentric circle -> m^2 or the inclination to an axis; L3: ellipse and a parabola (JEE Main 2019, 2021); L3: ellipse and a circle of awkward radius -> m^2; L4: ellipse and a hyperbola with a quadrant condition -> intercepts of the chosen tangent
  anchor: pyq-jm-2023-04-10-s2-q13 (hard, 2023)
- **EX21 Ellipse and a circle: common points and what is built on them** x2 (level 2-4, real E/M/H 0/2/2, n=4, 2019-26: 4, last 2023, imp 1.495, picture no 0%)
  idea: Solve the circle (or a line) with the ellipse to get the common points, then use them: a curve they lie on, the chord PQ, a triangle area, or the angle between the two curves' tangents there. | trap: Keeping a root outside |x| <= a, or using the circle's tangent slope for the ellipse.
  variants: L2: common points lie on a given line pair -> parameter; L2: circle on the major axis as diameter met by a line -> triangle area; L3: circle centred at a focus cuts the ellipse at P, Q -> PQ^2; L4: acute angle between the tangents to the ellipse and the circle at a common point
  anchor: jee-hostserver001-1lgxh2jrz (medium, 2023)
- **EX25 Least distance from a point to the ellipse: largest circle inside it** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2023, imp 0.512, picture no 0%)
  idea: The largest circle with centre C inside the ellipse has radius = least distance from C to the ellipse: minimise (a cos t - h)^2 + b^2 sin^2 t (or use the normal through C) and check the critical cos t lies in [-1, 1]. | trap: Taking the radius as a - h (distance to the vertex) when the nearest point is off the axis.
  variants: L3: largest circle centred at (h, 0) inside the ellipse -> r^2 (JEE Main 2023, two shifts); L4: then a point on that circle -> asked coordinate
  anchor: jee-hostserver001-1ldyc1pa5 (hard, 2023)
- **EX22 Ellipse linked to a parabola or hyperbola through shared data** (level 3-4, real E/M/H 0/0/3, n=3, 2019-26: 3, last 2026, imp 2.3, picture no 0%)
  idea: Carry the shared item across (the parabola's focus or latus rectum lying on the ellipse, equal foci, a ratio of eccentricities) to get one equation in a, b, e of the ellipse. | trap: Using e^2 = 1 - b^2/a^2 for the hyperbola (it is 1 + b^2/a^2), or mixing the parabola's a with the ellipse's a.
  variants: L3: parabola's focus (from its vertex and directrix) lies on the ellipse -> LR or a^2; L3: common latus rectum of y^2 = 4kx and the ellipse -> e^2 + 2e - 1 = 0; L3: ellipse and hyperbola share vertices/axes, product of e's given (JEE Main 2023); L4: e of ellipse = b x e of a hyperbola, the parameter from another chapter (least distance of e^x and ln x)
  anchor: pyq-jm-2026-04-04-s1-q22 (hard, 2026)

## Standard form and definition of the ellipse

### Conditions for an equation to be an ellipse
- **EX26 When an equation is an ellipse, and which axis is major** (level 2-3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: x^2/p + y^2/q = 1 is an ellipse only when p > 0, q > 0 and p != q; the larger denominator decides the major axis, which fixes the formula for e. | trap: For y^2/(1+r) - x^2/(1-r) = 1 with r > 1 the minus turns into plus: it is an ellipse with major axis along y, not a hyperbola.
  variants: L2: range of k for x^2/(k - 2) + y^2/(5 - k) = 1 to be an ellipse (major axis along x); L3: one parameter equation that is an ellipse for one range and a hyperbola for another -> e in each range

## Position of point, line and chords

### Position of a point or a line with respect to the ellipse
- **EX27 Position of a point or a line relative to the ellipse** (level 1-2, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: A point is inside, on or outside as S1 = x1^2/a^2 + y1^2/b^2 - 1 is <, = or > 0; a line y = mx + c cuts, touches or misses as c^2 <, = or > a^2m^2 + b^2. | trap: Reversing the inequality for 'inside', or forgetting both signs of c when the line must meet the ellipse.
  variants: L1: is a given point inside the ellipse; L2: range of a parameter for a point (alpha, f(alpha)) to lie inside; L2: range of c for which y = mx + c meets the ellipse in two points

## Ranked by importance

1. EX14 Chord with a given midpoint (T = S1): its equation and its length (5.64)
2. EX05 Latus rectum 2b^2/a combined with e or another length (5.429)
3. EX03 Focal distances of a point: SP + S'P = 2a, SP = a - ex, S'P = a + ex (4.512)
4. EX04 Eccentricity from a relation between the axes, the foci or an angle (4.094)
5. EX01 Equation of the ellipse from two given conditions (3.73)
6. EX02 Two ellipses with the same eccentricity (similar ellipses) (3.578)
7. EX07 Ellipse with centre not at the origin (2.987)
8. EX10 Tangent with a given slope: c^2 = a^2m^2 + b^2 (2.905)
9. EX18 Locus of a point built from a moving point on a curve (midpoint, dividing point, image) (2.627)
10. EX22 Ellipse linked to a parabola or hyperbola through shared data (2.3)
11. EX16 Line meets the ellipse: chord end points, length, angle at the centre (1.987)
12. EX20 Common tangent of the ellipse and a circle, parabola or hyperbola (1.659)
13. EX21 Ellipse and a circle: common points and what is built on them (1.495)
14. EX09 Maximum area of a triangle with a vertex on the ellipse or its enclosing circle (1.41)
15. EX06 Directrix x = +/- a/e and focus-to-directrix distance (1.255)
16. EX23 Locus that is an ellipse by definition (sum of distances to two fixed points) (1.25)
17. EX24 Line through a fixed point: PA x PB from the distance form (1.0)
18. EX12 Tangents from an outside point: pair of tangents, chord of contact, director circle (0.819)
19. EX08 Figures on the vertices and foci: rhombus, its incircle, circle through the foci (0.701)
20. EX11 Tangent at a given point or in parametric form (0.655)
21. EX13 Normal at a point or with a given slope (0.524)
22. EX17 Perpendicular chords through the centre: 1/OP^2 + 1/OQ^2 = 1/a^2 + 1/b^2 (0.512)
23. EX25 Least distance from a point to the ellipse: largest circle inside it (0.512)
24. EX19 Locus built from a variable tangent (foot of a perpendicular, intercept midpoint) (0.331)
25. EX26 When an equation is an ellipse, and which axis is major (0)
26. EX27 Position of a point or a line relative to the ellipse (0)
27. EX28 Focal chord: its ends and its two segments (0)
