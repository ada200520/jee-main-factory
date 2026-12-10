# Hyperbola (Mathematics): type map, 25 types

Real JEE Main 2019-26: 72 questions, easy/medium/hard 8/32/60 %, pictures 0%. Anchors (22 types): 9/32/59 %. In scope 25 types, 8 asked twice -> 33 questions if every type is asked; pictures: yes 0 types, depends 0.

Reviewer verdict: major fixes. Merged H03 into H02 (same a, b, e, LR relations), H07 into H06, H21 into H20 (Q022 and Q049 were one idea). H01 rebuilt as focus-directrix pair (moved Q002, Q031, Q060, Q012); H14 as the vertical/conjugate −1 form (Q058). Moved Q063 to H09, Q041 to H05, Q004 to H20. Added H23 double ordinate (2026 Q073, Q077), H24 triangle PSS' (Q047, 2026 Q071), H25 xy = c² (2026 Q076), H26 orthogonal means confocal (Q044), H27 director circle and H28 which-conic (no Bhokal question). Duplicates: Q058 = Q067, Q060 = Q065. Unsure: normals, asymptotes, T = S1 and loci are beyond the 2024 syllabus text but kept; H13 test_count 1 (not asked since 2022).

Level = band 1-4 by the level rule; real E/M/H = Bhokal difficulty of the type's real questions (easy 1-2, medium 3, hard 4-5). Picture: yes = draw it; depends = only when the set-up must be seen; no = words. x2 = ask twice in a chapter test.

## Finding the equation of a hyperbola

### Equation from foci, vertices, directrix or eccentricity
- **H01 Focus and its directrix: ae and a/e** x2 (level 1-4, real E/M/H 1/3/1, n=6, 2019-26: 5, last 2025, imp 2.936, picture no 0%)
  idea: Focus (±ae, 0) pairs with directrix x = ±a/e, so a focus-directrix pair (or the distances 2ae between foci and 2a/e between directrices) gives a² = ae·(a/e) and e² = ae ÷ (a/e). | trap: Pairing a focus with the far directrix, writing the directrix as x = ae, or keeping the root e < 1 when e comes from a quadratic.
  variants: L1: directrix of a given hyperbola -> its corresponding focus (Q010); L2-3: focus and corresponding directrix given -> a, e, then a² − b², e or LR (Q002, Q060); L3: x = 1 is a directrix of kx² − y² = 6 -> k, then which point lies on it (Q031); L3: distance between foci (2ae) and between directrices (2a/e) given -> a, e, b; L4 (hard): directrix plus a point on the curve -> an equation in e (Q012)
  anchor: jee-hostserver001-jnsfPBe0KmkT0ZCwSQ3rsa0w2w9jx24zm31 (easy, 2019)

## Standard form, axes and eccentricity

### Eccentricity and latus rectum of a hyperbola
- **H02 a, b, e, LR and focal distance from given data** x2 (level 1-4, real E/M/H 2/2/2, n=7, 2019-26: 6, last 2026, imp 4.251, picture no 0%)
  idea: Use b² = a²(e² − 1), LR = 2b²/a, focal distance 2ae and axes 2a, 2b to turn the given data into a and b, then compute what is asked. | trap: Using the ellipse relation b² = a²(1 − e²); keeping the root e < 1 of a quadratic; e rational needs e² to be the square of a rational.
  variants: L1: conjugate axis and focal distance, or foci and e -> e or LR (Q013, Q045); L2: LR and a relation between conjugate axis and focal distance -> e (Q003); L3: e from a quadratic (keep e > 1) and the focal distance -> LR (2026 Q078); L3: sum of the axes and e -> a, b, then an expression (Q038); L4 (hard): smallest n making e of x²/(1+n) − y²/(3+n) = 1 rational (Q043); L4 (hard): e and LR fed by another chapter's answer (a log domain) -> b² − a² (2026 Q072)
  anchor: pyq-jm-2026-04-05-s2-q13 (medium, 2026)

### Hyperbolas whose equation contains a trigonometric parameter θ
- **H04 Hyperbola whose a² and b² depend on θ** x2 (level 2-4, real E/M/H 0/1/3, n=4, 2019-26: 4, last 2026, imp 2.362, picture no 0%)
  idea: Read a² and b² as trig expressions so e² = 1 + b²/a² collapses (1 + tan²θ = sec²θ etc.), then use the given e condition or the e-ratio with an ellipse in θ. | trap: Not dividing by the right-side constant first (x² − y² sec²θ = 10 has a² = 10, b² = 10cos²θ), or using the ellipse e formula for the hyperbola.
  variants: L2-3: e > 2 for x²/cos²θ − y²/sin²θ = 1 -> interval of LR (Q009); L4 (hard): e of x² − y² sec²θ (or cosec²θ) = k is a multiple of e of the ellipse x² sec²θ + y² = k' -> θ, then LR or a tan²θ expression (Q016, Q052, 2026 Q074)
  anchor: pyq-jm-2026-01-28-s1-q23 (hard, 2026)

### Hyperbola not centred at the origin: completing squares
- **H05 Shifted centre: complete squares or centre at the midpoint of the foci** (level 3-4, real E/M/H 0/0/3, n=3, 2019-26: 3, last 2025, imp 1.84, picture no 0%)
  idea: Complete the squares (or take the centre as the midpoint of the foci) to get the centre, a, b and the axis lines, then work in shifted coordinates. | trap: Forgetting the shift when writing the foci or the axis lines; sign slips while completing squares.
  variants: L3: foci (4,2), (8,2) and the x², y² coefficients given -> centre, a, b, match coefficients (Q064); L4 (hard): centroid G of P and both foci moves -> P = 3G − 2C substituted, the locus is a shifted hyperbola (Q020); L4 (hard): complete squares to get transverse axis y = k and conjugate axis x = h, then use them as boundaries of a region with a parabola (Q041)
  anchor: jee-hostserver001-m9gxgbcx (hard, 2025)

## Finding the equation of a hyperbola

### Hyperbola through a given point with a given axis length
- **H06 Hyperbola from axis, vertex or focus data and a point on it** (level 1-4, real E/M/H 2/0/1, n=3, 2019-26: 3, last 2026, imp 1.669, picture no 0%)
  idea: Fix a (and b or e) from the vertex, focus or axis data and substitute the given point into x²/a² − y²/b² = 1 to find the missing constant. | trap: Using only one condition; keeping the root e < 1 of a quadratic; substituting the point before both a and b are tied.
  variants: L1: vertices and a focus -> b², which point is not on it (Q008); L1-2: transverse axis and a point -> b, e (Q011); L4 (hard): e from 15(e² + 1) = 34e and a point -> a, b, then LR of a related hyperbola (2026 Q079)
  anchor: jee-hostserver001-7NBZ9LCV3YKefkvN211Fe (easy, 2019)

## Focal property and latus rectum

### Focal distances of a point on the hyperbola
- **H08 Definition: |PS − PS'| = 2a** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2025, imp 1.0, picture no 0%)
  idea: The difference of the distances of any point on the hyperbola from the two foci equals the transverse axis 2a; use it when the foci are given as points (vertical or shifted) and the equation is not known. | trap: Adding the distances (ellipse) instead of subtracting, or taking the focal distance 2ae as 2a.
  variants: L2: foci on a vertical line and a point on the curve -> 2a, then b² = c² − a² and LR (Q057); L3: locus of P with |PA − PB| = k (k < AB) is a hyperbola -> its e or LR
  anchor: jee-hostserver001-m6qvbvyp (medium, 2025)
- **H09 Focal distances e·x ± a (sum, smaller one, product)** x2 (level 3-4, real E/M/H 0/0/5, n=5, 2019-26: 5, last 2025, imp 4.28, picture no 0%)
  idea: For P(x1, y1) on the right branch the focal distances are e·x1 − a and e·x1 + a (e times the distance to each directrix), so their sum is 2e·x1 and their product e²x1² − a². | trap: Using e·x1 + a for both, wrong signs on the left branch, or using x instead of y for a vertical hyperbola (e·y1 ± b).
  variants: L3: product of the focal distances of a given point -> a, b, then LR (Q068); L4 (hard): sum of focal distances 2e·x1 given -> a, b, then LR and product (Q063); L4 (hard): vertical hyperbola, focal distances e·y1 ± b (Q056); L4 (hard): foci or focus-directrix taken from other data first, then the smaller focal distance or the product (Q050, Q061)
  anchor: jee-hostserver001-m9dwmd9t (hard, 2025)
- **H24 Triangle with P and the two foci** (level 2-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2026, imp 1.89, picture no 0%)
  idea: Triangle PSS' has base SS' = 2ae on the transverse axis and height |y_P|, so its area is ae·|y_P|; get P from the area, or a, b from P and LR first. | trap: Using 2a (the vertices) as the base; forgetting that P must also satisfy the equation.
  variants: L2-3: area given -> y of P, then x from the equation, then OP² (Q047); L4 (hard): point and LR given -> a, b from a quadratic, then the square of the area (2026 Q071)
  anchor: jee-hostserver001-1lsg4ewgx (medium, 2024)

### Latus rectum as a chord through a focus
- **H10 Latus rectum subtending an angle at a point** (level 3-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2025, imp 1.64, picture no 0%)
  idea: Take LR end points (ae, ±b²/a) and use the angle at centre or other focus (slope/dot product) to find b² or a² | trap: Taking the angle subtended by the half chord instead of the whole
  variants: L3-4: latus rectum through one focus subtends a right angle at the other focus -> b²/a = 2ae, an equation in e (Q062); L4 (hard): latus rectum subtends π/3 at the centre -> tan 30° = (b²/a)/(ae), solve for b² (Q048)
  anchor: jee-hostserver001-m9e5j7ik (hard, 2025)

## Tangents, normals and asymptotes

### Tangent in point form and slope form
- **H11 Tangency condition c² = a²m² − b² (and the line-meets-hyperbola test)** x2 (level 2-4, real E/M/H 0/3/2, n=5, 2019-26: 5, last 2026, imp 2.761, picture no 0%)
  idea: A line y = mx + c touches x²/a² − y²/b² = 1 iff c² = a²m² − b² (contact point (−a²m/c, −b²/c)); it misses the hyperbola iff c² < a²m² − b². | trap: Using the ellipse form a²m² + b²; forgetting that a line parallel to an asymptote (m = ±b/a) meets the hyperbola once.
  variants: L2: tangent parallel or perpendicular to a given line -> c or point of contact (Q018); L2-3: line with letters (λx − 2y = μ) is a tangent -> relation among the letters (Q034); L3: line does not meet the hyperbola -> range of a coefficient (2026 Q070); L4 (hard): common tangent with a parabola or an ellipse -> second condition (Q026); L4 (hard): foci and e given first, tangent perpendicular to a line, intercepts asked (Q046)
  anchor: pyq-jm-2026-01-22-s1-q20 (medium, 2026)
- **H12 Tangent at a given point (point or parametric form)** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2021, imp 0.328, picture no 0%)
  idea: Write the tangent at (x1, y1) as x·x1/a² − y·y1/b² = 1 (at (a secθ, b tanθ): x secθ/a − y tanθ/b = 1) and read its intercepts or where it meets other lines. | trap: Copying the ellipse + sign; using the farther focus or the wrong latus rectum line.
  variants: L3: tangent at a given point meets the axes -> intercepts or area with the axes; L3: tangent at the parametric point (a secθ, b tanθ); L4 (hard): tangent meets the x-axis and the latus rectum, triangle with the nearer focus (Q025)
  anchor: pyq-jm-2021-03-18-s2-q79 (hard, 2021)
- **H27 Tangents from an outside point and perpendicular tangents (director circle)** (level 2-3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: Tangents from (h, k) have slopes given by (k − mh)² = a²m² − b², a quadratic in m; perpendicular tangents (m1m2 = −1) meet on the director circle x² + y² = a² − b². | trap: Writing a² + b² (the ellipse's director circle); forgetting there is no such real circle when b ≥ a.
  variants: L2: locus of the meet of perpendicular tangents; L3: slopes, their sum/product or the angle between the two tangents from a given point

### Normal to a hyperbola
- **H13 Normal at a point** x2 (level 2-4, real E/M/H 0/2/3, n=5, 2019-26: 5, last 2022, imp 1.819, picture no 0%)
  idea: The normal at (x1, y1) is a²x/x1 + b²y/y1 = a² + b² (slope −a²y1/(b²x1)); combine it with the point it passes through or where it meets an axis. | trap: Using the tangent equation, or the ellipse form a² − b² on the right side.
  variants: L2-3: normal at a given point -> which point it passes through, or a² from its given equation (Q035, Q036); L4 (hard): normal meets the x-axis at a given point -> (a², e²) (Q019); L4 (hard): tangent and normal at P meet the conjugate axis -> length QR (Q027); L4 (hard): point found from a parabola tangent first, then the normal to the hyperbola (Q039)
  anchor: pyq-jm-2022-07-26-s1-mat-13 (hard, 2022)

## Conjugate and rectangular hyperbola

### Conjugate hyperbola
- **H14 Vertical (conjugate) hyperbola x²/a² − y²/b² = −1** (level 2-4, real E/M/H 0/0/3, n=3, 2019-26: 3, last 2025, imp 2.41, picture no 0%)
  idea: When the y² term is positive the transverse axis is the y-axis: b is the transverse semi-axis, a² = b²(e² − 1), LR = 2a²/b, foci (0, ±be); a hyperbola and its conjugate satisfy 1/e² + 1/e'² = 1. | trap: Using b² = a²(e² − 1) and LR = 2b²/a for the −1 form; taking 2A instead of 2B as the transverse axis of −x²/A² + y²/B² = 1.
  variants: L2: e, LR or foci of a hyperbola written with −1 (or −x²/A² + y²/B² = 1); L3-4 (hard): a hyperbola and its conjugate, relations among e, e', l, l' (Q028); L4 (hard): two hyperbolas, one vertical, LRs and the product of transverse axes given -> e2 (Q058)
  anchor: jee-hostserver001-m6v42lco (hard, 2025)

## Tangents, normals and asymptotes

### Asymptotes of a hyperbola
- **H15 Asymptotes y = ±(b/a)x** (level 1-3, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: The asymptotes of x²/a² − y²/b² = 1 are x/a ± y/b = 0 (angle between them 2 tan⁻¹(b/a) = 2 sec⁻¹ e); the hyperbola and its asymptote pair differ only in the constant term. | trap: Taking the slope as a/b, or giving the angle as tan⁻¹(b/a) instead of twice it.
  variants: L1-2: asymptotes or the angle between them from a, b or e; L3: hyperbola from its asymptotes and one point on it (same pair, new constant)

## Locus problems leading to a hyperbola

### Locus of the intersection of two lines with a parameter
- **H16 Locus by eliminating a parameter (identify the conic)** (level 2-4, real E/M/H 0/0/2, n=4, 2019-26: 2, last 2023, imp 1.142, picture no 0%)
  idea: Combine the given relations to eliminate the parameter, then read the resulting second-degree equation as a hyperbola (or ellipse) and find its e. | trap: Mislabelling ellipse vs hyperbola from the signs, or missing an excluded point.
  variants: L2-3: two lines with parameter t meet on a conic -> its type and e (Q005, Q007); L4 (hard): same with surd coefficients, numerical e (Q023); L4 (hard): midpoint of a segment AB under an area condition -> xy = constant, a rectangular hyperbola (Q042)
  anchor: jee-hostserver001-1lgutulh7 (hard, 2023)

### Locus of midpoints of chords and of intercepts of a tangent
- **H17 Locus through a tangent (intercept midpoint or foot of perpendicular)** (level 3-4, real E/M/H 0/0/1, n=2, 2019-26: 1, last 2022, imp 0.577, picture no 0%)
  idea: Write the tangent in slope/intercept form and eliminate the parameter to get the locus of the intercept midpoint or the foot from the origin | trap: Forgetting to use the tangent condition c²=a²m²-b²
  variants: L3: midpoint of the axis intercepts of a tangent (Q006); L4 (hard): foot of the perpendicular from the centre to a tangent -> (x² + y²)² = a²x² − b²y² (Q037)
  anchor: pyq-jm-2022-06-26-s2-mat-29 (hard, 2022)
- **H18 Chord with a given midpoint (T = S1) and loci of midpoints** (level 3-4, real E/M/H 0/0/2, n=2, 2019-26: 2, last 2021, imp 0.655, picture no 0%)
  idea: The chord bisected at (h, k) is xh/a² − yk/b² = h²/a² − k²/b² (T = S1); add the extra condition (it touches another conic, passes through a point) to get the chord or the locus. | trap: Using T = 0 (tangent) instead of T = S1; the wrong tangency condition for the other conic.
  variants: L3: chord of the hyperbola bisected at a given point -> its equation or slope; L4 (hard): chords of the hyperbola touching a parabola -> locus of midpoints (Q021); L4 (hard): chords of a circle touching the hyperbola -> locus of midpoints (Q024)
  anchor: jee-hostserver001-1ktd0j2lu (hard, 2021)

## Hyperbola with other conics

### Hyperbola and ellipse sharing the same foci
- **H19 Hyperbola and ellipse with the same foci** x2 (level 2-4, real E/M/H 0/3/3, n=7, 2019-26: 6, last 2026, imp 4.818, picture no 0%)
  idea: Equal foci mean ellipse a² − b² = hyperbola A² + B² (same centre and focal axis); then use the hyperbola's given e or axis. | trap: Using a² − b² for the hyperbola too; not normalising a right side like 1/25; missing that an ellipse with major axis on y needs the −1 form hyperbola.
  variants: L2: foci coincide -> b² or LR (Q001, Q030, 2026 Q069); L3: transverse axis given, which point is not on it (Q015); L4 (hard): shifted ellipse, e of H reciprocal of e of E (Q053); L4 (hard): ellipse with major axis on y and hyperbola in the −1 form (2026 Q075); L4 (hard): both conics unknown, focal distance, a − A and e ratio given (Q066)
  anchor: pyq-jm-2026-01-28-s2-q04 (hard, 2026)
- **H26 Ellipse and hyperbola cutting at right angles are confocal** (level 3-4, real E/M/H 0/0/1, n=1, 2019-26: 1, last 2023, imp 0.512, picture no 0%)
  idea: An ellipse and a hyperbola that intersect orthogonally have the same foci, so a² − b² = A² + B² without finding the intersection point. | trap: Equating slopes at an unknown point and getting lost; reading 'at right angles' as perpendicular axes.
  variants: L4 (hard): e of the ellipse reciprocal of e of 2x² − 2y² = 1 and they cut at right angles -> (LR)² (Q044)
  anchor: jee-hostserver001-1lh2yqxxv (hard, 2023)

### Ellipse and hyperbola linked by eccentricity, latus rectum or common points
- **H20 Ellipse and hyperbola linked by e, LR or each other's foci/vertices** x2 (level 1-4, real E/M/H 1/4/4, n=10, 2019-26: 9, last 2025, imp 4.468, picture no 0%)
  idea: Write e and LR of each conic with its own formula (ellipse e² = 1 − b²/a², hyperbola e² = 1 + b²/a²) and turn the stated link (e1e2 = 1, equal LR, one passes through or has vertices at the other's foci or vertices) into equations. | trap: Using one e formula for both conics; reading the passing-through point as the end of the wrong axis.
  variants: L1-2: (e1, e2) lies on a given curve (Q014); L2-3: e1e2 = 1 with a shared b -> distances, LR or a third ellipse (Q017, Q059); L2-3: LR of H equals LR of E, or e of one hyperbola from an ellipse's a, b (Q029, Q051); L3: one conic passes through or has vertices at the other's foci, e product given (Q022, Q049, Q004); L4 (hard): e reciprocal plus a common tangent y = mx + k (Q040); L4 (hard): vertical hyperbola's vertices on the ellipse, e product 1/2 (Q032)
  anchor: jee-hostserver001-jaoe38c1lscn7o5t (medium, 2024)

### Hyperbola with a parabola or a circle
- **H22 Circle or parabola built on the hyperbola's foci or vertices** (level 3-4, real E/M/H 0/1/2, n=3, 2019-26: 3, last 2024, imp 1.69, picture no 0%)
  idea: Read the hyperbola's foci, vertices and centre and use them as the focus, directrix point, centre or touching point of a circle or parabola (circle at the centre touching it: radius a; circle at a focus touching at the near vertex: radius ae − a). | trap: Picking the wrong focus or vertex; taking the radius of the focus circle as ae instead of ae − a.
  variants: L3: circle centred at a given point through the focus, diameter end, area (Q055); L4 (hard): circles touching the hyperbola centred at the origin and at a focus -> a, e, LR (Q054); L4 (hard): parabola with focus S and directrix through S', LR relation (Q033)
  anchor: jee-hostserver001-lv2er3wn (hard, 2024)

## Standard form, axes and eccentricity

### Elements of the standard hyperbola x²/a² − y²/b² = 1
- **H23 Double ordinate x = h and the triangle with the centre** (level 2-4, real E/M/H 0/1/1, n=2, 2019-26: 2, last 2026, imp 2.5, picture no 0%)
  idea: A chord perpendicular to the transverse axis at x = h has ends (h, ±b√(h²/a² − 1)); the triangle with the centre has area h·b√(h²/a² − 1), and an equilateral OPQ puts the ends at (h, ±h/√3). | trap: Using the half-chord as the base in the area; forgetting |h| > a.
  variants: L2-3: OPQ equilateral with e given -> area (2026 Q073); classic form: equilateral OPQ is possible only if e > 2/√3; L4 (hard): a, e from the distances between foci and between directrices, then x = α with area AOB given -> α² (2026 Q077)
  anchor: pyq-jm-2026-01-23-s2-q14 (medium, 2026)
- **H28 When an equation is a hyperbola (signs of the denominators)** (level 1-2, real E/M/H 0/0/0, n=0, 2019-26: 0, last None, imp 0, picture no 0%)
  idea: x²/A + y²/B = 1 is a hyperbola exactly when A and B have opposite signs (ellipse when both are positive, no real curve when both are negative); the variable over the positive denominator lies on the transverse axis. | trap: Missing the both-negative case, or taking the wrong axis as transverse.
  variants: L1-2: range of r for x²/(r − 2) + y²/(5 − r) = 1 to be a hyperbola; L2: x²/(1 − r) − y²/(1 + r) = 1 with r > 1: which curve

## Conjugate and rectangular hyperbola

### Rectangular hyperbola x² − y² = a² and xy = c²
- **H25 Rectangular hyperbola: xy = c² and x² − y² = a²** (level 2-3, real E/M/H 0/1/0, n=1, 2019-26: 1, last 2026, imp 1.25, picture no 0%)
  idea: A rectangular hyperbola has a = b, e = √2 and perpendicular asymptotes; on xy = c² take points (ct, c/t), so a midpoint or chord condition becomes equations in t1 + t2 and t1·t2. | trap: Using standard-form a, b on xy = c² (its semi-transverse axis is c√2); dropping the sign of t for points on opposite branches.
  variants: L1-2: e = √2, vertices or foci of xy = c² (a = c√2); L3: midpoint of PQ on xy = c² given -> t1 + t2 and t1·t2, then area OPQ (2026 Q076)
  anchor: pyq-jm-2026-04-02-s2-q11 (medium, 2026)

## Ranked by importance

1. H19 Hyperbola and ellipse with the same foci (4.818)
2. H20 Ellipse and hyperbola linked by e, LR or each other's foci/vertices (4.468)
3. H09 Focal distances e·x ± a (sum, smaller one, product) (4.28)
4. H02 a, b, e, LR and focal distance from given data (4.251)
5. H01 Focus and its directrix: ae and a/e (2.936)
6. H11 Tangency condition c² = a²m² − b² (and the line-meets-hyperbola test) (2.761)
7. H23 Double ordinate x = h and the triangle with the centre (2.5)
8. H14 Vertical (conjugate) hyperbola x²/a² − y²/b² = −1 (2.41)
9. H04 Hyperbola whose a² and b² depend on θ (2.362)
10. H24 Triangle with P and the two foci (1.89)
11. H05 Shifted centre: complete squares or centre at the midpoint of the foci (1.84)
12. H13 Normal at a point (1.819)
13. H22 Circle or parabola built on the hyperbola's foci or vertices (1.69)
14. H06 Hyperbola from axis, vertex or focus data and a point on it (1.669)
15. H10 Latus rectum subtending an angle at a point (1.64)
16. H25 Rectangular hyperbola: xy = c² and x² − y² = a² (1.25)
17. H16 Locus by eliminating a parameter (identify the conic) (1.142)
18. H08 Definition: |PS − PS'| = 2a (1.0)
19. H18 Chord with a given midpoint (T = S1) and loci of midpoints (0.655)
20. H17 Locus through a tangent (intercept midpoint or foot of perpendicular) (0.577)
21. H26 Ellipse and hyperbola cutting at right angles are confocal (0.512)
22. H12 Tangent at a given point (point or parametric form) (0.328)
23. H15 Asymptotes y = ±(b/a)x (0)
24. H27 Tangents from an outside point and perpendicular tangents (director circle) (0)
25. H28 When an equation is a hyperbola (signs of the denominators) (0)
