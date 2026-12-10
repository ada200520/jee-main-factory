# Application of Integrals (Mathematics): type map, 28 types

Real JEE Main 2019-26: 137 questions, easy/medium/hard 7/36/58 %, pictures 1%. Anchors (27 types): 4/37/59 %. In scope 28 types, 11 asked twice -> 39 questions if every type is asked; pictures: yes 0 types, depends 1.

Reviewer verdict: major fixes. 19 draft types became 28. Split: y = k/x from exp/log; folded |quadratic| from linear modulus; trig max/min from algebraic; [x] from case-defined functions. Added: two-circle lens and hyperbola-line (both 2026), loop/astroid, sign-inequality region, inverse-function area (syllabus only, no paper confirmed: unsure). Moved three-boundary parabola questions out of AI05/AI06 into AI09; formula-only ellipse-minus-polygon questions into AI02. All pictures set to no (real share 1/142), AI19 depends. Nothing out of syllabus. Teacher check: AI18 is a two-chapter combo kept because it is asked yearly since 2022; AI03b/AI23 could be read as one hyperbola type. Bhokal repeats: Q123=Q137, Q126=Q139, Q130=Q136, Q014=Q114.

Level = band 1-4 by the level rule; real E/M/H = Bhokal difficulty of the type's real questions (easy 1-2, medium 3, hard 4-5). Picture: yes = draw it; depends = only when the set-up must be seen; no = words. x2 = ask twice in a chapter test.

## Area under a single curve

### Area under a curve and the x-axis between given ordinates
- **AI01 Area between one curve and the x-axis between ordinates: split where it crosses the axis** (level 3-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2023, imp 0.84, picture no 0%)
  idea: Find where the curve crosses the x-axis inside the interval, integrate each piece separately and add the pieces as positive areas. | trap: Integrating straight through, so the part below the axis cancels the part above and the answer comes out too small.
  variants: cubic between its local maximum and minimum points, crossing the x-axis in between: total area (hard, numerical); curve on one side of the axis, but the limit q must first be found from a side condition such as rational roots (hard only by the extra step); area between x = g(y) and the y-axis between y = c and y = d: integrate in y
  anchor: jee-hostserver001-ldqwiizg (hard, 2023)
- **AI20 Closed curve that is not a conic (loop y^2 = x^2 f(x), astroid): extent, symmetry, substitution** (level 3-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2022, imp 0.737, picture no 0%)
  idea: Find the x-range where the curve exists and its symmetry, write one symmetric piece as y = ..., and evaluate that integral with a trigonometric substitution. | trap: Integrating over a range where y^2 is negative; forgetting the symmetry factor; treating the astroid like a circle.
  variants: loop 4y^2 = x^2 (4 - x)(x - 2): twice the integral from 2 to 4 (hard); astroid x^(2/3) + y^(2/3) <= 1 cut by x + y >= 0 and y >= 0 (hard, numerical)
  anchor: jee-hostserver001-1l56u5mze (hard, 2022)

### Area of standard figures by integration (circle, ellipse, triangle, parabola segment)
- **AI02 Nested standard figures (circle, ellipse, rhombus or square): areas by formula, no integration** (level 2-4, real E/M/H 0/2/1, n=3, 2019-26: 3, last 2026, imp 1.922, picture no 0%)
  idea: Recognise each boundary as a standard figure, use pi r^2, pi a b and polygon areas, and subtract the inner figure from the outer one. | trap: Starting a long integration; subtracting the wrong way round; not checking that the inner figure really lies inside the outer one.
  variants: inside an ellipse and outside the rhombus |x|/a + |y|/b = 1 inscribed in it (medium); inside an ellipse and outside the square |x| + |y| = 1 (medium); hard: two difference areas given (circle minus ellipse, ellipse minus circle); solve for a and b (numerical)
  anchor: pyq-jm-2026-01-21-s1-q11 (medium, 2026)

### Area under or between exponential, logarithmic and trigonometric curves
- **AI03a Area with an exponential or logarithmic curve** (level 2-4, real E/M/H 0/1/2, n=4, 2019-26: 3, last 2025, imp 1.629, picture no 0%)
  idea: Find the meeting points (often by inspection), then integrate the exp/log boundary: by parts for ln, or switch to dy so the log curve becomes an exponential. | trap: Integrating ln in x when dy is one line; limits from an unchecked meeting point; for |e^x - 1| not splitting at x = 0.
  variants: y = ln(x + e) with the coordinate axes (medium); y = 2^x against a line or V in the first quadrant (medium); two log curves and a vertical line, above y = 1 (hard); y = e^x against y = |e^x - 1| and the y-axis (hard); a^x against a parabola, x^2 <= y <= 2^x
  anchor: jee-hostserver001-I1nmB5bUtKNBoasg383rsa0w2w9jx25emr2 (medium, 2019)
- **AI03b Region with the curve y = k/x (xy = k): the log comes from 1/x** (level 2-4, real E/M/H 0/0/2, n=3, 2019-26: 2, last 2026, imp 1.925, picture no 0%)
  idea: Find where y = k/x meets the other boundaries, split the region at that corner, and integrate k/x to get k ln x on its part. | trap: Using the hyperbola as the boundary over the whole range when a line or parabola is the boundary on part of it; wrong limits in the ln term.
  variants: y = x, y = 1/x, a vertical line x = e and the x-axis (easy); xy <= 8 with 1 <= y <= x^2 (hard); y = 1/x against a parabola meeting at a given point, answer in the form l sqrt5 + m - n ln(1 + sqrt5) (hard)
  anchor: pyq-jm-2026-01-28-s1-q14 (hard, 2026)
- **AI04 Area between sin x and cos x type curves: split where they cross** (level 2-4, real E/M/H 0/1/2, n=5, 2019-26: 3, last 2023, imp 1.363, picture no 0%)
  idea: Find where sin x = cos x inside the interval, decide which curve is on top on each side, and integrate each piece separately. | trap: Not splitting at the crossing, so sin x - cos x changes sign inside the integral; missing a second crossing (5pi/4) on a long interval.
  variants: sin x and cos x between ordinates covering more than one crossing, 0 to 3pi/2 (medium); ratio A1 : A2 of two regions cut by sin x, cos x and the axes (medium); a composite that reduces to cos x, between limits that are roots of a quadratic (medium); hard: with a modulus, |cos x - sin x| <= y <= sin x, or y = sin x + cos x against y = |cos x - sin x|
  anchor: pyq-jm-2021-02-26-s2-mat-A07 (medium, 2021)

## Area between two curves

### Area between a parabola and a straight line
- **AI05 Region enclosed by a parabola and one straight line** x2 (level 1-3, real E/M/H 6/9/0, n=17, 2019-26: 15, last 2025, imp 6.16, picture no 0%)
  idea: Find the two meeting points and integrate upper minus lower; for a sideways parabola (y^2 = 4ax) integrate right minus left in y. | trap: Integrating a sideways parabola in x without splitting at the vertex; limits taken in the wrong variable; forgetting a cut such as x >= 0.
  variants: upright parabola and a line in set form, x^2 <= y <= x + 2 (easy); sideways parabola y^2 = 2x or (y - 1)^2 = 1 - x with a slant line: integrate in y (medium); numerical form with a scaled answer, 8A or 6 alpha (medium); the same lens cut by x >= 0 or by ordinates x = 0 and x = 3 (easy-medium)
  anchor: jee-hostserver001-m9e5j6z6 (medium, 2025)
- **AI17 Area as a function of a parameter: maximise or minimise it** (level 3-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2024, imp 1.28, picture no 0%)
  idea: Write the area wholly in terms of one parameter, then maximise or minimise it by calculus or AM-GM. | trap: Optimising before reducing to one parameter; missing that both signs of the parameter give the optimum; wrong allowed range.
  variants: minimum of S1/S2: chord-parabola area over the triangle area for points P, Q on y = x^2 (hard, numerical); values of k for which the area between two parabolas with k in both is maximum (hard, numerical)
  anchor: jee-hostserver001-lsan0p30 (hard, 2024)

### Area between two parabolas or other power curves
- **AI06 Region enclosed by two parabolas (or two power curves)** x2 (level 1-3, real E/M/H 3/6/0, n=10, 2019-26: 9, last 2026, imp 5.957, picture no 0%)
  idea: Solve the two curves together for the meeting points, then integrate the difference in the variable in which both are single-valued (dy for x = ... forms). | trap: Integrating sideways parabolas in x; missing the symmetry factor 2; wrong curve taken as the outer one.
  variants: two upright parabolas opening opposite ways, y = x^2 - 5x and y = 7x - x^2 (easy); both sideways, x + 2y^2 = 0 and x + 3y^2 = 1: integrate in y (medium); one upright and one sideways, y = (x - 2)^2 and y^2 = 16 - 8x (medium); a parabola with the rational curve x(1 + y^2) = 1: tan^-1 appears (medium)
  anchor: pyq-jm-2026-04-04-s2-q18 (easy, 2026)

### Area between a circle or ellipse and a line or parabola
- **AI07 Circle (or ellipse) and a parabola: circle piece plus parabola piece** x2 (level 3-4, real E/M/H 0/2/10, n=15, 2019-26: 12, last 2026, imp 8.376, picture no 0%)
  idea: Find where the conic and the parabola meet, split the region there, and add the parabola piece (integral) to the circle piece (sector/segment or the sqrt(a^2 - x^2) integral). | trap: Giving the larger part when the smaller is asked, or inside when outside is asked; dropping the pi or sin^-1 term of the circle piece.
  variants: smaller part of a circle cut off by a parabola (medium); inside a shifted circle through the origin and outside the parabola, (x - 2sqrt3)^2 + y^2 = 12 with y^2 = 2sqrt3 x (hard); circle minus an easy enclosed region: a parabola-line lens, or the two arches |y| = 1 - x^2 (hard); ellipse 4x^2 + y^2 <= 8 with y^2 <= 4x (hard); extra cut x >= 1 or a line, answer given in a sin^-1 form (hard)
  anchor: pyq-jm-2026-01-22-s2-q07 (hard, 2026)
- **AI08 Circle or ellipse cut by a line or by a V (y = |x - 1|)** x2 (level 3-4, real E/M/H 0/0/5, n=5, 2019-26: 5, last 2025, imp 3.69, picture no 0%)
  idea: Find where the line(s) meet the conic; for a circle the area is a sector plus or minus triangles (or the sqrt(a^2 - x^2) integral minus the line), for an ellipse integrate (b/a) sqrt(a^2 - x^2). | trap: Giving the smaller part when the larger is asked; treating the two arms of the V as one chord; using circle sector angles directly for an ellipse.
  variants: part of a circle below a slant chord, answer in a sin^-1 form (hard, numerical); between the V y = |x - 1| and a circle; larger portion asked (hard, numerical); first-quadrant part of an ellipse below the line y = x (hard)
  anchor: jee-hostserver001-m6srmtsp (hard, 2025)
- **AI22 Area common to two circles (lens = two circular segments)** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2026, imp 1.25, picture no 0%)
  idea: Find the common chord and the angle it subtends at each centre; the lens is the sum of two segments (sector minus triangle), or integrate between the two arcs. | trap: Adding sectors without subtracting the triangles; wrong central angle (pi/3 instead of 2pi/3).
  variants: equal circles, each through the other's centre: x^2 + y^2 = 4 and x^2 + (y - 2)^2 = 4 (medium); unequal circles: two different central angles (harder)
  anchor: pyq-jm-2026-01-23-s2-q08 (medium, 2026)
- **AI23 Hyperbola x^2/a^2 - y^2/b^2 = 1 cut by a line: integral of sqrt(x^2 - a^2)** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2026, imp 1.25, picture no 0%)
  idea: Find where the line meets the branch; area = the part under the line (triangle) minus the integral of (b/a) sqrt(x^2 - a^2), which brings a log term. | trap: Using the circle formula (sin^-1) for sqrt(x^2 - a^2); wrong sign or argument of the log term; taking both branches.
  variants: chord through the vertex: 16x^2 - 9y^2 = 144 with 8x - 3y = 24, answer combined with a log (hard, numerical); branch cut off by an ordinate x = k
  anchor: pyq-jm-2026-04-02-s2-q24 (hard, 2026)

### Regions bounded by three or more curves or given by inequalities
- **AI09 Region with three or more boundaries: break it where the boundary changes** x2 (level 2-4, real E/M/H 0/6/9, n=20, 2019-26: 15, last 2026, imp 9.69, picture no 0%)
  idea: Sketch every boundary, find all corner points, and split the region at each corner so that each piece has one top and one bottom (or one left and one right) curve. | trap: Using one top-minus-bottom pair across the whole region; missing a corner; keeping a piece that one of the inequalities excludes.
  variants: parabola, slant line and the axes in the first quadrant (medium); two parabolas capped by a horizontal line, x^2 <= y <= 8 - x^2 with y <= 7 (medium); parabola and line cut by a vertical line, or the 'larger region' asked (hard); three parabolas, or two parabolas and a line with y >= 0 (hard, numerical); difference A1 - A2 of two such regions (medium)
  anchor: pyq-jm-2026-01-24-s1-q05 (medium, 2026)
- **AI21 Region picked out by a sign inequality (product/quotient > 0): which strips count** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2024, imp 0.64, picture no 0%)
  idea: Use the sign scheme of the expression in x together with the sign of y to decide which vertical strips of the base region count above and below the axis; by symmetry the two sets of strips are complementary. | trap: Ignoring that the sign of y flips which strips qualify; grinding strip by strip instead of seeing the complementary halves; counting an excluded line.
  variants: inside y^2 <= 4x, x < 4 with xy(x - 1)(x - 2)/((x - 3)(x - 4)) > 0 (hard)
  anchor: jee-hostserver001-jaoe38c1lse5f37p (hard, 2024)

## Tangents, division of area and unknown constants

### Area bounded by a tangent or normal to a curve
- **AI10 Area bounded by a curve, its tangent (or normal) and an axis or line** x2 (level 2-4, real E/M/H 0/3/3, n=7, 2019-26: 6, last 2023, imp 2.203, picture no 0%)
  idea: Write the tangent (or normal) at the given point, find where it meets the axis or the other line, then integrate curve minus tangent; if only tangent, normal and axis bound the region it is a triangle. | trap: Forgetting the axis is the third boundary (the region ends where the tangent meets it); slope sign error; for y = x^3 missing that the tangent cuts the curve again.
  variants: upright parabola, its tangent at a point and the coordinate axes (medium); sideways parabola (y - 2)^2 = x - 1, its tangent and the x-axis: integrate in y (medium to hard); y = x^3 and its tangent, which meets the curve again (medium); triangle formed by the tangent, the normal and the x-axis for an implicit curve: no integration (hard, numerical); curve, tangent and a second line in the first quadrant (hard, numerical)
  anchor: jee-hostserver001-1lgrgc23k (medium, 2023)

### Finding an unknown constant from a given area
- **AI11 Area is given: find the unknown constant** x2 (level 2-4, real E/M/H 0/6/3, n=10, 2019-26: 9, last 2026, imp 6.058, picture no 0%)
  idea: Write the area as a function of the constant (a limit, slope or coefficient), set it equal to the given value or to a second area, and keep only the root the stated condition allows. | trap: Keeping a root outside the allowed range; using fixed limits when the meeting points also depend on the constant.
  variants: unknown end ordinate x = t or alpha (medium); unknown lambda in both curves, y^2 = 4 lambda x and y = lambda x (medium); two areas set equal or in a ratio: lens of two parabolas = k times the lens of one parabola and y = alpha x (hard, numerical); unknown shift inside a modulus, |x + alpha| <= y <= 2 - |x| (hard); unknown in an exponential or a/x^2 boundary (medium)
  anchor: pyq-jm-2026-01-28-s2-q01 (medium, 2026)

### Dividing an area by a line or curve into a given ratio or equal parts
- **AI12 A line divides a region in a given ratio (or bisects it)** (level 2-4, real E/M/H 0/1/4, n=5, 2019-26: 5, last 2026, imp 2.512, picture no 0%)
  idea: Find the total area, write the area on one side of the dividing line (or compute both parts), and impose the ratio. | trap: Using part : whole where part : part is asked; for y = alpha cutting a lens, integrating in x instead of y.
  variants: a fixed vertical line splits a parabola-line lens: find m : n (medium); y = alpha or x = b bisects a lens: the equation that alpha or a satisfies (hard); y = mx bisects the area under a curve between ordinates (hard, numerical); the V y = 2|x| divides the region between y = x^3 and y^2 = x: ratio of the parts (hard, numerical); two parabolas y^2 = 4x and x^2 = 4y dividing a square into three parts (AIEEE 2005 form)
  anchor: pyq-jm-2022-06-24-s1-mat-29 (hard, 2022)

## Modulus, max-min and piecewise functions

### Area with modulus functions in y
- **AI13a Modulus of a linear expression (V-shaped or x|x| boundary): open it at the kink** x2 (level 1-4, real E/M/H 0/7/4, n=13, 2019-26: 11, last 2026, imp 8.547, picture no 0%)
  idea: Open each modulus at its zero, draw the broken line (or the two parabola pieces of x|x|), find where it meets the other boundary on each branch, and add the pieces. | trap: Using one arm of the V for the whole region; missing that the V meets the curve on both arms; for x|x - a| forgetting the part below the x-axis.
  variants: straight pieces only: y = |x - 1| against y = 3 - |x|, or y = |x - 1| + |x - 2| against y = 3 (easy to medium, polygon); y = x|x| or x|x - 3| with the x-axis and ordinates (medium); V against a parabola, x^2 + 4x + 2 <= y <= |x + 2| (medium); V against y = 4 sqrt x, |x - 5| <= y <= 4 sqrt x (hard, numerical); three conditions with two different V's and a parabola (hard)
  anchor: jee-hostserver001-m6ulvj5e (medium, 2025)
- **AI13b Modulus of a quadratic, y = |x^2 - a^2|: the middle arch is folded up** x2 (level 2-4, real E/M/H 0/1/5, n=6, 2019-26: 6, last 2025, imp 3.843, picture no 0%)
  idea: Draw y = |x^2 - a^2| with the middle arch reflected above the axis, solve for the meeting points separately on the folded arch and on the outer arms, and integrate piece by piece. | trap: Solving only x^2 - a^2 = k, so the meeting points on the folded arch are missed; forgetting the factor 2 from symmetry.
  variants: |x^2 - 1| against the line y = 1 (medium); |x^2 - 9| against y = 3: surd limits (hard); x^2 <= y <= |x^2 - 4| with y >= 1 (hard); |x^2 - 2| <= y <= x, a slant line (hard, numerical); |4 - x^2| <= y <= x^2, y <= 4, x >= 0 with the answer as 80 sqrt2 / alpha - beta (hard, numerical)
  anchor: jee-hostserver001-m9dunrsb (hard, 2025)

### Area of regions with modulus in both x and y and symmetry
- **AI14 Region symmetric in x and/or y (|x|, |y| in the conditions): one part times the count** (level 3-4, real E/M/H 0/0/2, n=3, 2019-26: 2, last 2026, imp 1.517, picture no 0%)
  idea: Use the symmetry given by |x| and |y| to reduce to one quadrant or one half, find that part by integration, and multiply. | trap: Multiplying by the wrong number of copies; forgetting that the second condition removes part of every quadrant.
  variants: |x| + |y| <= 1 cut by 2y^2 >= |x| (hard); the four curves y = ln x, ln|x|, |ln x|, |ln|x||: four equal pieces (hard); even region under both pi - |x| and |x sin x| above the x-axis (hard, by parts)
  anchor: pyq-jm-2026-04-04-s1-q18 (hard, 2026)

### Area and integral with max, min, greatest integer and piecewise functions
- **AI15a Boundary given as min{f, g} or max{f, g} (algebraic): switch at the crossing** x2 (level 2-4, real E/M/H 0/3/5, n=8, 2019-26: 8, last 2025, imp 4.857, picture no 0%)
  idea: Find where f = g, decide which one is the min (or max) on each side, and integrate each piece against the other boundary. | trap: Taking max where min is asked; using the crossing of f and g as the end points when the region ends where min{f, g} meets the lower curve.
  variants: parabola below the min of two lines, x^2 <= y <= min{x + 2, 4 - 3x} (medium); 0 <= y <= min{2x, 6x - x^2} (medium, numerical); min of a line and a semicircle: ratio of two areas (hard); max{0, ln x} <= y <= 2^x between ordinates (hard); max{|x|, x|x - 2|} with the x-axis and ordinates (hard, numerical); f defined by a min on one interval and a max on the next (hard, numerical)
  anchor: jee-hostserver001-jaoe38c1lscojzx5 (medium, 2024)
- **AI15b Area under max{sin x, cos x} or min{sin x, cos x} and the x-axis** (level 3-4, real E/M/H 0/0/3, n=3, 2019-26: 3, last 2026, imp 2.402, picture no 0%)
  idea: Mark where sin x = cos x to know which one is the max (or min) on each interval, then mark where that chosen curve crosses the x-axis, and add all pieces as positive areas. | trap: Not splitting where the max/min curve itself goes below the x-axis, so negative parts cancel; using the wrong one of sin and cos on an interval.
  variants: max{sin x, cos x} over -pi to pi with the x-axis (hard); min{sin x, cos x} over -pi to pi, A^2 asked (hard, numerical); max{sin x, cos x} from 0 to 3pi/2, A + A^2 asked (hard, numerical)
  anchor: pyq-jm-2026-01-23-s1-q21 (hard, 2026)
- **AI16a Greatest integer [x] in the boundary: break at the integers** (level 3-4, real E/M/H 0/0/3, n=3, 2019-26: 3, last 2023, imp 1.286, picture no 0%)
  idea: Replace [x] by its constant value on each unit interval, compare with the other curve there, and integrate interval by interval. | trap: Treating [x] as x; in max or min{x^2 + c, 1 + [x]} not checking inside each unit interval where the two swap.
  variants: (x - 1)[x] <= y <= 2 sqrt x on 0 <= x <= 2 (hard); integral of max{x^2, 1 + [x]} from 0 to 2 (hard); area under min{x^2 + 3/4, 1 + [x]} cut by x + y = 2 and the axes (hard, numerical)
  anchor: jee-hostserver001-1ldsvuk9z (hard, 2023)
- **AI16b Function given by cases or as a composite: write it out, then the area** (level 3-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2023, imp 0.774, picture no 0%)
  idea: First write the function explicitly on each interval (cases, f o g, (x + |x|)/2), sketch it, then find the area against the other curve piece by piece. | trap: Composing in the wrong order or with the wrong branch; missing a meeting point on one of the branches.
  variants: tent function (x, then 1 - x) against the parabola (x - 1/2)^2 (hard); f o g with f = (x + |x|)/2 and g given by cases, bounded by y = 0 and a slant line (hard, numerical)
  anchor: jee-hostserver001-1ldptrjv7 (hard, 2023)

## Area and functions

### Area involving an unknown function, its inverse or its properties
- **AI18 Curve not given directly: find the function first, then the area** x2 (level 3-4, real E/M/H 0/0/5, n=5, 2019-26: 5, last 2026, imp 4.172, picture no 0%)
  idea: Get the explicit curve from the condition (functional or integral equation, differentiability, locus, points it passes through, decoded definition) and only then set up the area. | trap: Setting up the area with an undetermined form; one wrong constant from the condition changes every limit.
  variants: integral equation f(x) = 1 - 2x + integral of e^(x-t) f(t) dt: solve for f, then area with the axes (hard); piecewise f made differentiable: find a and b, then area against a horizontal line (hard, numerical); locus of a centre turns out to be a parabola; area between it and a line (hard); parabola through three given points, then its region with a circle (hard, numerical); function decoded from mappings (phi(x) = 2^x), then area against x^2 (hard); solution curve of a differential equation, then area with the axes
  anchor: pyq-jm-2026-04-06-s1-q20 (hard, 2026)
- **AI24 Area with an inverse function: mirror in the line y = x** (level 3-4, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: The area between y = f(x) and y = f^-1(x) is twice the area between f and the line y = x; an area under f^-1 is found by integrating f in y (rectangle minus the area under f). | trap: Trying to write f^-1 explicitly; forgetting the factor 2; wrong rectangle corners.
  variants: area between an increasing f and its inverse, which meet on y = x; area under g = f^-1 between x = f(a) and x = f(b), using b f(b) - a f(a) - integral of f

### Curve found from an area condition (area function and its derivative)
- **AI19 Area function given: differentiate it to get the curve** (level 2-4, real E/M/H 0/0/1, n=2, 2019-26: 1, last 2022, imp 0.419, picture depends 100%: only for the A1/A2 form: a first-quadrant curve from the origin to a point P(x, y), with A1 the region between the curve and the x-axis and A2 the region between the curve and the y-axis (as in JEE Main 2022); the area-formula form has no figure)
  idea: Differentiate the given area A(beta) with respect to the moving limit to get f, or turn a relation between two areas (A1 = 2 A2) into a differential equation for the curve. | trap: Substituting into the area formula instead of differentiating it; taking A2 as the area under the curve when it is the area between the curve and the y-axis (xy minus the integral).
  variants: area from pi/4 to beta given as a formula in beta; find f(pi/2) (medium); figure with A1 = 2 A2 at every point of the curve: differential equation, then a tangent/normal question (hard)
  anchor: pyq-jm-2022-07-27-s2-mat-10 (hard, 2022, picture)

## Ranked by importance

1. AI09 Region with three or more boundaries: break it where the boundary changes (9.69)
2. AI13a Modulus of a linear expression (V-shaped or x|x| boundary): open it at the kink (8.547)
3. AI07 Circle (or ellipse) and a parabola: circle piece plus parabola piece (8.376)
4. AI05 Region enclosed by a parabola and one straight line (6.16)
5. AI11 Area is given: find the unknown constant (6.058)
6. AI06 Region enclosed by two parabolas (or two power curves) (5.957)
7. AI15a Boundary given as min{f, g} or max{f, g} (algebraic): switch at the crossing (4.857)
8. AI18 Curve not given directly: find the function first, then the area (4.172)
9. AI13b Modulus of a quadratic, y = |x^2 - a^2|: the middle arch is folded up (3.843)
10. AI08 Circle or ellipse cut by a line or by a V (y = |x - 1|) (3.69)
11. AI12 A line divides a region in a given ratio (or bisects it) (2.512)
12. AI15b Area under max{sin x, cos x} or min{sin x, cos x} and the x-axis (2.402)
13. AI10 Area bounded by a curve, its tangent (or normal) and an axis or line (2.203)
14. AI03b Region with the curve y = k/x (xy = k): the log comes from 1/x (1.925)
15. AI02 Nested standard figures (circle, ellipse, rhombus or square): areas by formula, no integration (1.922)
16. AI03a Area with an exponential or logarithmic curve (1.629)
17. AI14 Region symmetric in x and/or y (|x|, |y| in the conditions): one part times the count (1.517)
18. AI04 Area between sin x and cos x type curves: split where they cross (1.363)
19. AI16a Greatest integer [x] in the boundary: break at the integers (1.286)
20. AI17 Area as a function of a parameter: maximise or minimise it (1.28)
21. AI22 Area common to two circles (lens = two circular segments) (1.25)
22. AI23 Hyperbola x^2/a^2 - y^2/b^2 = 1 cut by a line: integral of sqrt(x^2 - a^2) (1.25)
23. AI01 Area between one curve and the x-axis between ordinates: split where it crosses the axis (0.84)
24. AI16b Function given by cases or as a composite: write it out, then the area (0.774)
25. AI20 Closed curve that is not a conic (loop y^2 = x^2 f(x), astroid): extent, symmetry, substitution (0.737)
26. AI21 Region picked out by a sign inequality (product/quotient > 0): which strips count (0.64)
27. AI19 Area function given: differentiate it to get the curve (0.419)
28. AI24 Area with an inverse function: mirror in the line y = x (0)
