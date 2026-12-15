# Ch 12 · Quadrilaterals

Tiled floors, window grills, folding shop gates: four-sided shapes are everywhere, and in Class 8 you proved some of their properties. This chapter asks sharper questions. What **exactly** counts as a quadrilateral? If a shape has some property of a parallelogram, **must** it be one? What happens when you join midpoints? And can **any** four-sided tile, however lopsided, cover a floor with no gaps? One question runs through the chapter: **what do we have to check, and what comes free?**

:::tip You need from earlier
- **Parallel lines and a transversal** (Class 7–8): alternate angles are equal; co-interior angles add to 180°; and conversely, equal alternate angles make the lines parallel.
- **Congruent triangles** (Class 7): the SSS, SAS, ASA, AAS and RHS tests; matching parts are equal.
- **Angle sum** (Class 7–8): a triangle's angles add to 180°, a quadrilateral's to 360°; vertically opposite angles are equal.
- **Converses** (Chapter 9): "if P then Q" and "if Q then P" are different statements; each needs its own proof.
:::

**Where this goes next:** Class 10 Chapter 6, *Triangles* (the Basic Proportionality Theorem grows out of the Midpoint Theorem), and Chapter 7, *Coordinate Geometry* (midpoints and the centroid with coordinates).

## Tiles, grids and a frame that slides

A floor of square tiles is a **[[tiling]]**: copies of one shape cover the plane with **no gaps and no overlaps**. Rectangles tile just as easily. But what about a lopsided four-sided tile? Keep that question in mind; the last teaching section answers it.

A first surprise: build a grid of rectangles from sticks pinned where they cross, hold the bottom stick and push the side. Each set of sticks stays parallel, but the corners are no longer 90°.

<figure class="fig" id="sliding-grid">
<svg viewBox="0 0 340 142" role="img" aria-label="A grid of rectangles made of pinned sticks, and the same grid pushed sideways into parallelograms" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M20,30 L20,110" class="u"/><path d="M56,30 L56,110"/><path d="M92,30 L92,110"/><path d="M128,30 L128,110" class="u"/><path d="M20,30 L128,30" class="u"/><path d="M20,70 L128,70"/><path d="M20,110 L128,110" class="u"/><circle cx="20" cy="30" r="2" fill="currentColor" stroke="none"/><circle cx="20" cy="70" r="2" fill="currentColor" stroke="none"/><circle cx="20" cy="110" r="2" fill="currentColor" stroke="none"/><circle cx="56" cy="30" r="2" fill="currentColor" stroke="none"/><circle cx="56" cy="70" r="2" fill="currentColor" stroke="none"/><circle cx="56" cy="110" r="2" fill="currentColor" stroke="none"/><circle cx="92" cy="30" r="2" fill="currentColor" stroke="none"/><circle cx="92" cy="70" r="2" fill="currentColor" stroke="none"/><circle cx="92" cy="110" r="2" fill="currentColor" stroke="none"/><circle cx="128" cy="30" r="2" fill="currentColor" stroke="none"/><circle cx="128" cy="70" r="2" fill="currentColor" stroke="none"/><circle cx="128" cy="110" r="2" fill="currentColor" stroke="none"/><path d="M225.0,30 L185,110" class="u"/><path d="M261.0,30 L221,110"/><path d="M297.0,30 L257,110"/><path d="M333.0,30 L293,110" class="u"/><path d="M225.0,30 L333.0,30" class="u"/><path d="M205.0,70 L313.0,70"/><path d="M185.0,110 L293.0,110" class="u"/><circle cx="225.0" cy="30" r="2" fill="currentColor" stroke="none"/><circle cx="205.0" cy="70" r="2" fill="currentColor" stroke="none"/><circle cx="185.0" cy="110" r="2" fill="currentColor" stroke="none"/><circle cx="261.0" cy="30" r="2" fill="currentColor" stroke="none"/><circle cx="241.0" cy="70" r="2" fill="currentColor" stroke="none"/><circle cx="221.0" cy="110" r="2" fill="currentColor" stroke="none"/><circle cx="297.0" cy="30" r="2" fill="currentColor" stroke="none"/><circle cx="277.0" cy="70" r="2" fill="currentColor" stroke="none"/><circle cx="257.0" cy="110" r="2" fill="currentColor" stroke="none"/><circle cx="333.0" cy="30" r="2" fill="currentColor" stroke="none"/><circle cx="313.0" cy="70" r="2" fill="currentColor" stroke="none"/><circle cx="293.0" cy="110" r="2" fill="currentColor" stroke="none"/><path d="M158,70 L178,70" stroke="#E0B400" stroke-width="2"/><path d="M172,65 L178,70 L172,75" stroke="#E0B400" stroke-width="2"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="74" y="132" font-size="11">rectangles</text><text x="259" y="132" font-size="11">push the side: parallelograms</text></g></svg>
<figcaption>Push a pinned grid of rectangles: it becomes a grid of identical parallelograms.</figcaption>
</figure>

So copies of **any** parallelogram tile the plane.

<aside class="discovery"><span class="discovery__kicker">Discovery · Bhillamāla, 628 CE</span><b class="discovery__title">Brahmagupta sorts the quadrilaterals</b><p>In his <i>Brāhmasphuṭasiddhānta</i>, Brahmagupta worked with quadrilaterals of several kinds: those with equal sides, those with only two sides parallel, and the ones whose corners lie on a circle, for which he gave an area rule from the four sides. Indian geometers often asked first whether the two diagonals were equal.</p><p class="discovery__why"><b>Why it matters here:</b> classifying four-sided shapes by sides, angles and diagonals is exactly what the parallelogram tests in this chapter do.</p></aside>

```ng-fill
id: tiling-check
title: Tiling or not?
cols: Situation | A tiling?
row: Square tiles meeting edge to edge | [[yes]]
row: Coins laid flat on a table | [[no: gaps between them]]
row: Bricks in a wall, each row shifted by half a brick | [[yes]]
row: Two tiles laid partly on top of each other | [[no: they overlap]]
```

**In one breath:** A tiling covers the plane with copies of a shape, with no gaps and no overlaps. Pushing a pinned grid of rectangles turns it into a grid of parallelograms, so every parallelogram tiles the plane.

## What exactly is a quadrilateral?

Start with a triangle. Three points A, B, C give a triangle only if they are **not [[collinear]]**; otherwise the three segments lie on one line. A quadrilateral needs more care. Look at these six four-sided figures.

```ng-figure
id: four-point-figures
title: Which of these is a quadrilateral?
svg:
<svg viewBox="0 0 340 232" role="img" aria-label="Six four-sided figures: ABCD a true quadrilateral, NOPE with three vertices in a line, SILY with overlapping sides, CUTS that crosses itself, DART with a dent, and BENT not lying flat" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M30,30 L95,22 L100,85 L25,80 Z" stroke-width="2" class="u"/><path d="M130,25 L165,25 L200,25 L165,85 Z" stroke-width="2" class="u"/><circle cx="165" cy="25" r="2.5" fill="currentColor" stroke="none"/><path d="M240,30 L310,30" stroke-width="2" class="u"/><path d="M275,30 L290,85 L240,30" stroke-width="2" class="u"/><circle cx="275" cy="30" r="2.5" fill="currentColor" stroke="none"/><path d="M275,30 L310,30" stroke="#E0B400" stroke-width="3"/><path d="M40,135 L105,190 L105,135 L40,190 Z" stroke-width="2" class="u"/><path d="M175,170 L140,130 L240,160 L150,200 Z" stroke-width="2" class="u"/><path d="M265,140 L315,128 L318,190 L275,180 Z" stroke-width="2" class="u"/><path d="M265,140 L318,190" stroke-dasharray="3 3" stroke-width="1"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="62" y="108" font-size="11">ABCD ✓</text><text x="165" y="108" font-size="11">NOPE</text><text x="165" y="17" font-size="10">O</text><text x="275" y="108" font-size="11">SILY</text><text x="275" y="22" font-size="10">L</text><text x="318" y="34" font-size="10">I</text><text x="72" y="215" font-size="11">CUTS</text><text x="190" y="215" font-size="11">DART</text><text x="290" y="215" font-size="11">BENT</text><text x="290" y="226" font-size="9">(not flat)</text></g></svg>
caption: Only ABCD is a quadrilateral in the sense of this chapter.
part: 62, 26 | ABCD | A true quadrilateral: four sides, no overlaps, no crossings.
part: 182.5, 55 | NOPE | O lies on NP, so this is really a triangle.
part: 292, 30 | SILY | S, I, L are collinear, so two sides overlap.
part: 72.5, 162.5 | CUTS | Two sides cross: self-intersecting.
part: 207, 174.7 | DART | A dent, but still a quadrilateral (non-convex).
part: 316, 159 | BENT | Corners not in one plane: non-planar.
```

- **NOPE:** N, O, P are on one line, so NOPE is really a triangle. Rule 1: **no three vertices collinear**.
- **SILY:** S, I, L are collinear with L between them, so two sides overlap. Rule 1 rules this out too.
- **BENT:** the four corners do not lie flat in one plane (fold a card along a diagonal). Rule 2: the figure must be **[[planar]]**.
- **CUTS:** two sides cross. Such a figure is called **[[self-intersecting]]**; normally we leave it out.
- **DART:** has a dent but is allowed. More on it in the next section.

**Definition.** Four distinct points A, B, C, D in a plane, no three collinear, form **[[quadrilateral]] ABCD** if every point of the segments AB, BC, CD, DA, other than A, B, C, D themselves, lies on **exactly one** of the four segments.

A, B, C, D are the **[[vertices|vertex]]**; AB, BC, CD, DA the **sides**; AC and BD the **[[diagonals|diagonal]]**. Two sides sharing a vertex are **[[adjacent]]** (AB and BC); sides with no vertex in common are **opposite** (AB and CD). In the same way ∠A and ∠B are adjacent angles, ∠A and ∠C opposite.

The order of the letters matters: ABCD can also be called BCDA, CDAB, DABC (start anywhere) or DCBA, CBAD, BADC, ADCB (go backwards), **8 names in all**. ACBD is a different figure: it uses the diagonals as sides.

:::tip Read the letters in order
A side joins letters next to each other in the name (including last to first). In ABCD, AC is a diagonal, never a side.
:::

```ng-fill
id: name-the-parts
title: Quadrilateral PQRS
cols: Ask | Answer
row: Sides adjacent to PQ | [[QR and SP]]
row: Side opposite PQ | [[RS]]
row: Angle opposite ∠Q | [[∠S]]
row: The two diagonals | [[PR and QS]]
row: Is QPSR another name for it? | [[yes (backwards from Q)]]
```

**In one breath:** Four points in one plane, no three in a line, make quadrilateral ABCD when no two sides overlap or cross. Sides join neighbouring letters; AC and BD are the diagonals; one quadrilateral has 8 names.

## Convex, non-convex and self-intersecting

DART fits the definition, but it looks as if someone took a bite out of a triangle. We call it **non-convex**. A **[[convex]]** quadrilateral has no dent: **every internal angle is less than 180°**. At the dent of DART the internal angle is a **[[reflex angle]]**, more than 180°.

```ng-figure
id: convex-test
title: Two tests for convexity
svg:
<svg viewBox="0 0 340 178" role="img" aria-label="A convex quadrilateral ABCD whose diagonals cross inside it, and a non-convex DART with a dent at D whose diagonal AT lies outside" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M40,40 L130,30 L140,120 L30,110 Z" class="u" stroke-width="2"/><path d="M40,40 L140,120" stroke-dasharray="5 4"/><path d="M130,30 L30,110" stroke-dasharray="5 4"/><circle cx="78.8" cy="71.0" r="2.5" fill="currentColor" stroke="none"/><path d="M245,85 L205,30 L315,110 L215,140 Z" class="u" stroke-width="2"/><path d="M245,85 L315,110" stroke-dasharray="5 4"/><path d="M205,30 L215,140" stroke-dasharray="5 4" stroke="#E0B400"/><path d="M239,77 A10,10 0 1 0 254,89" stroke-width="1"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="29.7" y="36.0">A</text><text x="139.2" y="24.8">B</text><text x="150.1" y="132.2">C</text><text x="19.0" y="121.0">D</text><text x="85" y="150" font-size="11">convex</text><text x="205" y="22">A</text><text x="326" y="114">R</text><text x="212" y="155">T</text><text x="229" y="91">D</text><text x="255" y="170" font-size="11">non-convex</text></g></svg>
caption: Convex: the diagonals cross inside. Non-convex: diagonal AT runs outside.
part: 78.8, 71 | Diagonals cross | In a convex quadrilateral the diagonals meet inside it.
part: 252, 85 | Dent at D | The internal angle at D is a reflex angle, over 180°.
part: 208, 63 | Diagonal AT | It runs outside DART: the diagonals do not cross.
part: 107.5, 32.5 | Every angle under 180° | So ABCD is convex.
```

```ng-draw
id: draw-convex-test
title: Draw a convex and a non-convex quadrilateral with their diagonals
svg: ref: notes#convex-test
time: 3
```

A second test is quicker by eye: **the diagonals of a convex quadrilateral cross each other; in a non-convex one they do not.** Both tests always agree.

Why care about strange shapes? Machines are full of **four-bar [[linkages|linkage]]** (four bars pinned at their ends, one fixed: a windscreen wiper, a folding chair), and as they move they pass through convex, non-convex and even self-intersecting positions.

:::tip The angle sum still holds
A non-convex quadrilateral's angles still add to 360°: cut it along the diagonal from the dent into two triangles. (A self-intersecting one adds to less: see *Going further*.)
:::

```ng-fill
id: convex-or-not
title: Convex or not?
cols: Angles of a quadrilateral | Convex?
row: 80°, 100°, 80°, 100° | [[yes]]
row: 30°, 40°, 50°, 240° | [[no: 240° is a reflex angle]]
row: 90°, 90°, 90°, 90° | [[yes]]
row: Three angles 70°, 60°, 20° | [[no: the fourth is 210°]]
```

**In one breath:** A quadrilateral is convex when every angle is under 180°, or equally when its diagonals cross. A dent means one reflex angle; linkages in machines pass through all these shapes.

## Parallelograms: three properties you already know

A **[[parallelogram]]** is a quadrilateral whose **opposite sides are parallel**. Last year you proved three of its properties. We prove them again quickly, because the next three sections run these proofs **backwards**.

:::formula Theorem 1: properties of a parallelogram
In a parallelogram ABCD:<br>(a) opposite sides are equal: AB = DC, AD = BC<br>(b) opposite angles are equal: ∠A = ∠C, ∠B = ∠D<br>(c) the diagonals bisect each other
:::

```ng-figure
id: parallelogram-proof
title: The diagonal is a transversal
svg:
<svg viewBox="0 0 290 176" role="img" aria-label="Parallelogram ABCD with diagonal AC drawn as a transversal, diagonal BD dashed, meeting at E; angle x at A and 180 minus x at B" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M80,40 L250,40 L210,150 L40,150 Z" class="u" stroke-width="2"/><path d="M80,40 L210,150" stroke="#E0B400" stroke-width="2"/><path d="M250,40 L40,150" stroke-dasharray="5 4"/><circle cx="145.0" cy="95.0" r="2.5" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="74" y="32">A</text><text x="258" y="32">B</text><text x="220" y="164">C</text><text x="30" y="164">D</text><text x="167.0" y="99.0" font-size="11">E</text><text x="92" y="66" font-size="11">x</text><text x="203" y="55" font-size="10">180°−x</text></g></svg>
caption: AC cuts both pairs of parallel sides; adjacent angles add to 180°.
part: 119.0, 73.0 | Diagonal AC | A transversal for both pairs of parallel sides.
part: 165.0, 40.0 | Side AB | Parallel to DC; AB = DC.
part: 230.0, 95.0 | Side BC | Parallel to AD; ∠A + ∠B = 180°.
part: 145.0, 95.0 | E | The midpoint of both diagonals.
```

**(a)** AC is a **[[transversal]]** for AB ∥ DC and for AD ∥ BC, so it makes two pairs of equal alternate angles. With AC common, △ACD ≅ △CAB (ASA). Hence AB = DC and AD = BC.

**(b)** AB is a transversal for AD ∥ BC, so ∠A + ∠B = 180° (co-interior angles). Likewise ∠B + ∠C = 180°, so ∠A = ∠C; in the same way ∠B = ∠D.

**(c)** Let the diagonals meet at E. Using (a), △AED ≅ △CEB (ASA), so EA = EC and EB = ED: E is the midpoint of both.

```ng-video
id: watch-diagonals-bisect
title: Proof: Diagonals of a parallelogram bisect each other | Quadrilaterals | Geometry | Khan Academy
youtube: https://www.youtube.com/watch?v=TErJ-Yr67BI
channel: Khan Academy
note: Afterwards, draw a parallelogram, mark the four small triangles at the diagonals' crossing and write which two are congruent, and by which rule.
```

```ng-numerical
id: parallelogram-angles
title: All four angles from one
question: In parallelogram ABCD, ∠A = {{x}}°. Find ∠B.
var: x | 40 | 140 | 5
answer: 180 - x
unit: °
dp: 0
tol: 1
step: ∠A and ∠B are adjacent: $\angle A+\angle B=180^\circ$
step: $\angle B=180^\circ-{{x}}^\circ=$ **{{180-x}}°**, and $\angle C={{x}}^\circ$, $\angle D={{180-x}}^\circ$
```

**In one breath:** In a parallelogram, opposite sides and opposite angles are equal and the diagonals bisect each other. All three come from a diagonal acting as a transversal and a pair of congruent triangles.

## Running a proof backwards: equal opposite sides

Is the [[converse]] of (a) true? **If the opposite sides of a quadrilateral are equal, must it be a parallelogram?** Make a frame of four sticks, two of 8 cm and two of 5 cm, with equal sticks opposite. However you squash it (keeping it convex), it stays a parallelogram. A proof:

:::formula Theorem 2: equal opposite sides
If both pairs of opposite sides of a quadrilateral are equal, it is a parallelogram.
:::

**Proof.** Join AC. In △ACD and △CAB: AD = CB, DC = BA (given), AC common. So △ACD ≅ △CAB (**SSS**). Matching angles: ∠DCA = ∠BAC, which are alternate angles for AB and DC with transversal AC, so AB ∥ DC. Likewise ∠DAC = ∠BCA gives AD ∥ BC.

Compare the proof of (a): the **same** triangles, a different test (SSS, not ASA), the opposite conclusion. That is "running a proof backwards".

:::tip Backwards does not always work
"If x = y then x² = y²" is true, but its converse is false: 3² = (−3)². Every backward step needs its own reason.
:::

```ng-video
id: watch-opposite-sides
title: Proof: Opposite sides of parallelogram congruent | Quadrilaterals | Geometry | Khan Academy
youtube: https://www.youtube.com/watch?v=LhrGS4-Dd9I
channel: Khan Academy
note: Afterwards, write the proof the other way round on paper: start from equal opposite sides and end with "so ABCD is a parallelogram".
```

```ng-explain
id: why-backwards
prompt: In two lines, say what is the same and what is different between the proof of "opposite sides of a parallelogram are equal" and the proof of its converse.
lines: 2
answer: Both use the same congruent triangles ACD and CAB made by diagonal AC. The forward proof gets congruence by ASA from parallel lines; the converse gets it by SSS from equal sides and concludes the lines are parallel.
```

**In one breath:** If both pairs of opposite sides are equal, the quadrilateral is a parallelogram: the diagonal gives congruent triangles by SSS, and equal alternate angles give parallel sides. A converse needs its own proof.

## Equal opposite angles, supplementary neighbours

:::formula Theorem 3: equal opposite angles
If both pairs of opposite angles of a quadrilateral are equal, it is a parallelogram.
:::

**Proof.** Let ∠A = ∠C = x and ∠B = ∠D = y. The angles add to 360°, so 2x + 2y = 360° and **x + y = 180°**. Then ∠A + ∠B = 180°: these are co-interior angles for AD and BC with transversal AB, so AD ∥ BC. Likewise ∠B + ∠C = 180° gives AB ∥ DC.

So the real test is about neighbours: **if every pair of adjacent angles is [[supplementary]] (adds to 180°), the quadrilateral is a parallelogram.** And the converse of *that* holds too, which is property (b) again.

```ng-fill
id: angles-test
title: Parallelogram or not? (angles in order)
cols: ∠A, ∠B, ∠C, ∠D | Parallelogram?
row: 110°, 70°, 110°, 70° | [[yes]]
row: 110°, 70°, 70°, 110° | [[no: opposite angles differ]]
row: 90°, 90°, 90°, 90° | [[yes (a rectangle)]]
row: 95°, 85°, 95°, 85° | [[yes]]
```

**In one breath:** Equal opposite angles force each pair of neighbours to add to 180°, and co-interior angles of 180° make the sides parallel. So equal opposite angles make a parallelogram.

## Diagonals that bisect, and one equal parallel pair

The converse of (c): **a quadrilateral whose diagonals bisect each other is a parallelogram.** Cross two sticks at their midpoints and join the ends: you always get a parallelogram.

:::formula Theorem 4: diagonals bisect each other
If the diagonals of a quadrilateral bisect each other, it is a parallelogram.
:::

**Proof.** Let the diagonals meet at E with EA = EC and EB = ED. Also ∠AED = ∠CEB (vertically opposite). So △AED ≅ △CEB (**SAS**), giving ∠DAE = ∠BCE, alternate angles for AD and BC: AD ∥ BC. Likewise △EAB ≅ △ECD gives AB ∥ DC.

```ng-derive
id: derive-diagonals-bisect
title: Prove that bisecting diagonals make a parallelogram
prompt: The diagonals AC and BD of quadrilateral ABCD meet at E, with EA = EC and EB = ED. Prove that ABCD is a parallelogram.
time: 5
check: Figure; EA = EC, EB = ED given; ∠AED = ∠CEB (vertically opposite) | 1
check: △AED ≅ △CEB by SAS | 1
check: ∠DAE = ∠BCE are alternate angles, so AD ∥ BC | 1
check: Same with △EAB and △ECD, so AB ∥ DC; hence a parallelogram | 1
```

One more test saves work: you need only **one** pair of sides.

:::formula Theorem 5: equal and parallel pair
If one pair of opposite sides of a quadrilateral is both equal and parallel, it is a parallelogram.
:::

**Proof.** Let AB ∥ DC and AB = DC, diagonals meeting at E (they do cross, because AB ∥ DC makes the quadrilateral convex). Alternate angles give ∠EAB = ∠ECD and ∠EBA = ∠EDC, so △EAB ≅ △ECD (ASA). Then EA = EC and EB = ED: the diagonals bisect each other, and Theorem 4 finishes it.

```ng-mnemonic
id: five-ways
title: Five ways to prove a parallelogram
trick: **P**lease **S**how **A**ll **D**etails **E**xactly
meaning: **P**arallel: both pairs of opposite sides parallel (the definition).
meaning: **S**ides: both pairs of opposite sides equal.
meaning: **A**ngles: both pairs of opposite angles equal.
meaning: **D**iagonals bisect each other.
meaning: **E**qual and parallel: one pair of opposite sides.
prompt: Name the five ways to prove a quadrilateral is a parallelogram.
```

:::tip One pair is not enough, unless it is both
One pair of equal sides alone, or one pair of parallel sides alone (a trapezium), does **not** make a parallelogram. The same pair must be equal **and** parallel.
:::

```ng-fill
id: which-test
title: Which test proves it?
cols: You know | Test
row: AB = DC and AD = BC | [[opposite sides equal (Th 2)]]
row: AC and BD meet at their midpoints | [[diagonals bisect (Th 4)]]
row: AB ∥ DC and AB = DC | [[equal and parallel pair (Th 5)]]
row: AB ∥ DC and AD = BC | [[none: could be an isosceles trapezium]]
```

**In one breath:** Diagonals that bisect each other make a parallelogram (SAS, then alternate angles), and so does one pair of opposite sides that is both equal and parallel. With the definition, that makes five tests.

## Rectangles, rhombuses and squares

The special parallelograms have tests of their own. A **[[rectangle]]** is a parallelogram with a right angle (then all four are right angles, since neighbours add to 180°). A **[[rhombus]]** is a parallelogram with all sides equal. A square is both.

- **Equal diagonals:** if a parallelogram's diagonals are equal, it is a rectangle. (△ABD ≅ △BAC by SSS gives ∠A = ∠B, and ∠A + ∠B = 180°, so each is 90°.)
- **A diagonal bisects an angle:** if diagonal AC of parallelogram ABCD [[bisects|bisect]] ∠A, then ∠BAC = ∠DAC = ∠BCA (alternate angles), so △ABC is isosceles with AB = BC: a rhombus. AC then bisects ∠C too.
- **Perpendicular bisecting diagonals:** a quadrilateral whose diagonals bisect each other at right angles is a rhombus (four congruent right triangles by SAS).

Converses need care: an isosceles trapezium has equal diagonals but is no rectangle, and a **[[kite]]** has perpendicular diagonals but is no rhombus. Each needs "the diagonals bisect each other" as well.

<figure class="fig" id="bisector-rectangle">
<svg viewBox="0 0 310 170" role="img" aria-label="Parallelogram ABCD whose four angle bisectors meet in pairs at the corners of a rectangle" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M40,150 L230,150 L290,50 L100,50 Z" class="u" stroke-width="2"/><path d="M40,150 L183.9,68.5" stroke-width="1" stroke-dasharray="4 3"/><path d="M230,150 L183.9,68.5" stroke-width="1" stroke-dasharray="4 3"/><path d="M290,50 L146.1,131.5" stroke-width="1" stroke-dasharray="4 3"/><path d="M100,50 L146.1,131.5" stroke-width="1" stroke-dasharray="4 3"/><path d="M183.9,68.5 L201.7,100.0 L146.1,131.5 L128.3,100.0 Z" stroke="#E0B400" stroke-width="2.2"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="30" y="156">A</text><text x="240" y="156">B</text><text x="300" y="48">C</text><text x="90" y="48">D</text></g></svg>
<figcaption>The four angle bisectors of a parallelogram meet at the corners of a rectangle.</figcaption>
</figure>

A neat result: the bisectors of ∠A and ∠B meet at 90°, because half of ∠A plus half of ∠B is half of 180°. So the four bisectors of a parallelogram enclose a **rectangle** (if AB ≠ BC; in a rhombus all four bisectors are the diagonals and pass through one point).

```ng-fill
id: special-parallelograms
title: True or false?
cols: Statement | True?
row: A parallelogram with one right angle is a rectangle | [[true]]
row: A quadrilateral with equal diagonals is a rectangle | [[false: isosceles trapezium]]
row: A rhombus with equal diagonals is a square | [[true]]
row: A quadrilateral with perpendicular diagonals is a rhombus | [[false: a kite]]
```

**In one breath:** A parallelogram with a right angle or equal diagonals is a rectangle; one whose diagonal bisects an angle, or whose diagonals are perpendicular, is a rhombus. Without "parallelogram" these converses fail.

## Parallelograms at work

Pinned bars in a parallelogram keep opposite bars parallel however they move: think of a folding gate or a desk lamp.

<aside class="discovery"><span class="discovery__kicker">Discovery · Birmingham, 1784</span><b class="discovery__title">Watt's parallel motion</b><p>James Watt's double-acting steam engine needed the piston rod to move in a straight line while the beam it pushed swung in an arc. In a 1784 patent he described a linkage of bars, built around a parallelogram, that guided the rod almost straight. He later said it was the invention he was proudest of.</p><p class="discovery__why"><b>Why it matters here:</b> a moving parallelogram keeps its opposite sides parallel, so it can copy a motion from one place to another.</p></aside>

A **[[pantograph]]** uses this to copy drawings. Bars OA and AP are joined at A; B and C are their midpoints, and bars BT and TC make **BACT a parallelogram**. O is pinned to the table. Then T is the midpoint of OP, always on the line OP, so as you move T over a drawing, the pen at P draws it **twice as large**.

<figure class="fig" id="pantograph">
<svg viewBox="0 0 300 182" role="img" aria-label="A pantograph: bars OA and AP with a parallelogram BACT; O is fixed, the tracer T is halfway along OP, so the pen P draws everything twice as large" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M30,150 L120,40 L270,150" stroke-width="2.5" class="u"/><path d="M75.0,95.0 L150.0,150.0 L195.0,95.0" stroke-width="2.5" class="u"/><path d="M30,150 L270,150" stroke-dasharray="4 4" stroke-width="1"/><circle cx="30" cy="150" r="3" fill="currentColor" stroke="none"/><circle cx="120" cy="40" r="3" fill="currentColor" stroke="none"/><circle cx="75.0" cy="95.0" r="3" fill="currentColor" stroke="none"/><circle cx="195.0" cy="95.0" r="3" fill="currentColor" stroke="none"/><circle cx="150.0" cy="150.0" r="3" fill="currentColor" stroke="none"/><circle cx="270" cy="150" r="3" fill="currentColor" stroke="none"/><path d="M20,160 L40,160 L30,150 Z" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="16" y="154">O</text><text x="120" y="32">A</text><text x="63.0" y="95.0">B</text><text x="207.0" y="95.0">C</text><text x="150.0" y="168.0" font-size="11">T (trace)</text><text x="270" y="168" font-size="11">P (pen)</text><text x="30" y="176" font-size="10">fixed</text></g></svg>
<figcaption>BACT stays a parallelogram, so OP = 2 × OT at every moment.</figcaption>
</figure>

```ng-explain
id: why-pantograph-copies
prompt: In two lines, explain why the pen of a pantograph draws a copy twice as large as the shape traced by T.
lines: 2
answer: BACT stays a parallelogram as the bars move, which keeps T at the midpoint of OP with O fixed. So every point the pen reaches is twice as far from O, in the same direction, as the tracer.
```

**In one breath:** Pinned parallelograms keep opposite bars parallel as they move: Watt used one to guide a piston rod, and a pantograph uses one to keep the pen twice as far from the pivot as the tracer.

## The Midpoint Theorem

Cut out a paper triangle, fold to find the midpoint of each side, join the midpoints and cut: you get **four identical triangles**, each a half-size copy of the original.

```ng-steps
id: four-triangles-steps
title: Four triangles from one
svg:
<svg viewBox="0 0 290 192" role="img" aria-label="Triangle ABC cut by joining the midpoints P, Q, R of its sides into four triangles" fill="none" stroke="currentColor" stroke-width="1.5"><g data-step="1"><path d="M130,20 L30,170 L260,170 Z" class="u" stroke-width="2"/></g><g data-step="2"><circle cx="80.0" cy="95.0" r="2.5" fill="currentColor" stroke="none"/><circle cx="195.0" cy="95.0" r="2.5" fill="currentColor" stroke="none"/><circle cx="145.0" cy="170.0" r="2.5" fill="currentColor" stroke="none"/></g><g data-step="3"><path d="M80.0,95.0 L195.0,95.0 L145.0,170.0 Z" stroke="#E0B400" stroke-width="2"/></g><g data-step="4"><path d="M80.0,95.0 L195.0,95.0 L145.0,170.0 Z" fill="#E0B400" fill-opacity="0.25" stroke="none"/></g><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="130" y="14">A</text><text x="20" y="174">B</text><text x="270" y="174">C</text><text x="68.0" y="95.0">P</text><text x="207.0" y="95.0">Q</text><text x="145.0" y="186.0">R</text></g></svg>
step: **Draw any triangle** ABC.
step: **Mark the midpoints** P, Q, R of AB, AC and BC (fold vertex onto vertex).
step: **Join them.** Each joining segment looks parallel to the third side and half as long.
step: **Four congruent triangles:** APQ, PBR, QRC and the middle one RQP, each half the size of ABC.
```

Take one segment at a time. P and Q are the midpoints of AB and AC. **Key idea:** draw the line *l* through C parallel to BA, meeting PQ extended at R.

```ng-figure
id: midpoint-proof
title: The Midpoint Theorem: the extra line l
svg:
<svg viewBox="0 0 330 200" role="img" aria-label="Triangle ABC with P and Q the midpoints of AB and AC; the line l through C parallel to BA meets PQ extended at R" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M90,25 L30,175 L250,175 Z" class="u" stroke-width="2"/><path d="M60.0,100.0 L170.0,100.0" stroke="#E0B400" stroke-width="2.5"/><path d="M170.0,100.0 L280.0,100.0" stroke-dasharray="5 4"/><path d="M242.8,193.0 L313.0,17.5" stroke-dasharray="2 3"/><circle cx="60.0" cy="100.0" r="2.5" fill="currentColor" stroke="none"/><circle cx="170.0" cy="100.0" r="2.5" fill="currentColor" stroke="none"/><circle cx="280.0" cy="100.0" r="2.5" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="90" y="17">A</text><text x="20" y="179">B</text><text x="254" y="191">C</text><text x="48.0" y="102.0">P</text><text x="168.0" y="91.0">Q</text><text x="292.0" y="102.0">R</text><text x="321.0" y="23.5" font-size="12">l</text></g></svg>
caption: l is drawn through C parallel to BA; it makes the parallelogram BCRP.
part: 115.0, 100.0 | PQ | Joins the midpoints: parallel to BC and half of it.
part: 129.0, 175.0 | BC | The third side.
part: 263.5, 141.2 | Line l | Drawn through C parallel to BA: the auxiliary line.
part: 130.0, 62.5 | AQ = QC | Q is the midpoint of AC.
part: 236.0, 100.0 | QR | Equal to PQ, from △APQ ≅ △CRQ.
```

**Proof.** In △APQ and △CRQ: AQ = CQ (Q is the midpoint), ∠AQP = ∠CQR (vertically opposite), ∠APQ = ∠CRQ (alternate angles, AP ∥ RC). So △APQ ≅ △CRQ (AAS), giving PQ = QR and CR = AP = BP. Now BP and CR are equal and parallel, so **BCRP is a parallelogram** (Theorem 5). Hence PQ ∥ BC and PQ = ½PR = ½BC.

:::formula Theorem 6: the Midpoint Theorem
The segment joining the midpoints of two sides of a triangle is parallel to the third side and half its length.
:::

This is the **[[Midpoint Theorem|midpoint-theorem]]**. The line *l* is an **[[auxiliary construction]]**: an extra line that is not in the question but unlocks the proof. It feels like magic at first; you learn such tricks by seeing them used.

```ng-derive
id: derive-midpoint-theorem
title: Prove the Midpoint Theorem
prompt: P and Q are the midpoints of sides AB and AC of △ABC. Prove that PQ ∥ BC and PQ = ½BC.
time: 7
check: Construction: line through C parallel to BA meets PQ extended at R | 1
check: △APQ ≅ △CRQ by AAS (AQ = CQ, vertically opposite angles, alternate angles) | 1
check: PQ = QR and CR = AP = BP | 1
check: BCRP is a parallelogram (CR and BP equal and parallel) | 1
check: Hence PQ ∥ BC and PQ = ½PR = ½BC | 1
```

```ng-draw
id: draw-midpoint-proof
title: Draw the Midpoint Theorem figure with the line l
svg: ref: notes#midpoint-proof
time: 3
```

```ng-mnemonic
id: mid-mid-half
title: The Midpoint Theorem in four words
trick: **Mid to mid: half and parallel.**
meaning: Join the midpoints of two sides: the segment is **parallel** to the third side and **half** its length.
prompt: What two things does the Midpoint Theorem say about the segment joining two midpoints?
```

```ng-numerical
id: midpoint-triangle-perimeter
title: Perimeter of the midpoint triangle
question: A triangle has sides {{a}} cm, {{b}} cm and {{c}} cm. Find the perimeter of the triangle formed by joining the midpoints of its sides.
var: a | 6 | 10 | 1
var: b | 7 | 12 | 1
var: c | 9 | 15 | 1
answer: (a + b + c)/2
unit: cm
dp: 1
tol: 1
step: Each side of the midpoint triangle is half a side of the big one (Midpoint Theorem)
step: Perimeter $=\tfrac12({{a}}+{{b}}+{{c}})=$ **{{(a+b+c)/2:1}} cm**
```

**In one breath:** Joining the midpoints of two sides of a triangle gives a segment parallel to the third side and half as long. Proof: a line through C parallel to BA makes congruent triangles and a parallelogram BCRP.

## The converse: a parallel line through a midpoint

Now start the other way. Through the [[midpoint]] P of AB draw a line **parallel to BC**; it meets AC at Q. Is Q the midpoint of AC? Experiment says yes.

:::formula Theorem 7: converse of the Midpoint Theorem
The line through the midpoint of one side of a triangle, parallel to a second side, bisects the third side (and the part inside the triangle is half the parallel side).
:::

**Proof 1 (backwards).** Again draw the line through C parallel to BA, meeting PQ at R. BCRP has both pairs of sides parallel, so it is a parallelogram and CR = BP = PA. Then △APQ ≅ △CRQ (ASA: PA = CR, alternate angles at P and R and at A and C). So AQ = QC.

**Proof 2 (a short cut).** Let M be the real midpoint of AC. By the Midpoint Theorem, PM ∥ BC. But **through P there is only one line parallel to BC**, so line PM is line PQ, and they meet AC at the same point: M = Q.

Proof 2 is allowed because of the extra fact "only one parallel through a point". In Class 10, dropping the word *midpoint* gives the *Basic Proportionality Theorem*.

**Use:** lay a stick across ruled paper with its ends on two lines and one line between them: by Theorem 7 the middle line halves it.

```ng-fill
id: converse-use
title: In △ABC, P is the midpoint of AB and PQ ∥ BC
cols: Given | Find
row: AC = 9 cm, so AQ = | [[4.5 cm]]
row: BC = 14 cm, so PQ = | [[7 cm]]
row: AQ = 3.2 cm, so AC = | [[6.4 cm]]
```

**In one breath:** A line through a midpoint, parallel to a second side, bisects the third side. Prove it backwards with a parallelogram, or by noting that only one line through P is parallel to BC.

## Medians meet at the centroid

A **[[median of a triangle|median-of-a-triangle]]** joins a vertex to the midpoint of the opposite side. Draw all three in any triangle: they always pass through **one point**. Lines through one point are **[[concurrent]]**. Measure, and that point cuts each median in the ratio **2 : 1**.

```ng-figure
id: centroid
title: Why the medians cut each other 2 : 1
svg:
<svg viewBox="0 0 300 202" role="img" aria-label="Triangle ABC with medians CP, BQ and AR meeting at M; X and Y are the midpoints of BM and CM, and PQ and XY are both parallel to BC" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M120,20 L30,180 L270,180 Z" class="u" stroke-width="2"/><path d="M270,180 L75.0,100.0" stroke-width="1.5"/><path d="M30,180 L195.0,100.0" stroke-width="1.5"/><path d="M120,20 L150.0,180.0" stroke-dasharray="5 4"/><path d="M75.0,100.0 L195.0,100.0" stroke="#E0B400" stroke-width="2"/><path d="M85.0,153.3 L205.0,153.3" stroke="#E0B400" stroke-width="2"/><circle cx="75.0" cy="100.0" r="2.5" fill="currentColor" stroke="none"/><circle cx="195.0" cy="100.0" r="2.5" fill="currentColor" stroke="none"/><circle cx="150.0" cy="180.0" r="2.5" fill="currentColor" stroke="none"/><circle cx="140.0" cy="126.7" r="2.5" fill="currentColor" stroke="none"/><circle cx="85.0" cy="153.3" r="2.5" fill="currentColor" stroke="none"/><circle cx="205.0" cy="153.3" r="2.5" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="120" y="13">A</text><text x="20" y="184">B</text><text x="280" y="184">C</text><text x="63.0" y="100.0">P</text><text x="207.0" y="100.0">Q</text><text x="150.0" y="196.0">R</text><text x="144.0" y="117.7" font-size="11">M</text><text x="81.0" y="169.3" font-size="11">X</text><text x="211.0" y="169.3" font-size="11">Y</text></g></svg>
caption: PQ and XY are both parallel to BC and half its length.
part: 149.4, 100.0 | PQ | Parallel to BC and half of it (Midpoint Theorem in △ABC).
part: 145.0, 153.3 | XY | Also parallel to BC and half of it (in △MBC).
part: 107.5, 113.3 | MP | One part of median CP; equals MY and YC.
part: 237.5, 166.7 | YC | So CM is twice MP.
part: 128.0, 62.7 | Median AR | Passes through the same point M.
```

**Proof.** Let medians CP and BQ meet at M; let X and Y be the midpoints of BM and CM. The Midpoint Theorem in △ABC gives PQ ∥ BC, PQ = ½BC; in △MBC it gives XY ∥ BC, XY = ½BC. So PQ and XY are equal and parallel, and △MPQ ≅ △MYX (ASA). Then MP = MY = YC and MQ = MX = XB, so **CM : MP = 2 : 1** and BM : MQ = 2 : 1. Repeating with medians AR and BQ, their meeting point also divides BQ as 2 : 1; only one point does that, so all three medians pass through M.

:::formula Theorem 8: the Centroid Theorem
The three medians of a triangle meet at one point, the **centroid**, which divides each median in the ratio 2 : 1, the longer part towards the vertex.
:::

The **[[centroid]]** is the balance point: cut a triangle from card and it balances on a pencil tip placed there.

```ng-mnemonic
id: two-to-one
title: Which part is longer?
trick: **The vertex gets the lion's share: 2 parts to 1.**
meaning: From vertex to centroid is $\tfrac23$ of the median; from centroid to the side is $\tfrac13$.
prompt: In what ratio does the centroid divide a median, and which part is longer?
```

```ng-numerical
id: centroid-distance
title: Distance from a vertex to the centroid
question: A median AR of a triangle is {{m}} cm long. How far is the centroid from A?
var: m | 6 | 21 | 1.5
answer: 2*m/3
unit: cm
dp: 1
tol: 1
step: The centroid divides AR as 2 : 1 from the vertex
step: $AM=\tfrac23\times{{m}}=$ **{{2*m/3:1}} cm**
```

**In one breath:** The three medians of a triangle meet at the centroid, which divides each one 2 : 1 from the vertex. The proof uses the Midpoint Theorem twice to get two equal parallel segments.

## Varignon's parallelogram

Join the midpoints of the four sides of **any** quadrilateral, however lopsided. You always seem to get a parallelogram.

```ng-figure
id: varignon
title: The midpoints of any quadrilateral
svg:
<svg viewBox="0 0 300 190" role="img" aria-label="Quadrilateral ABCD with the midpoints P, Q, R, S of its sides joined to make a parallelogram PQRS; diagonal AC dashed" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M60,40 L215,20 L270,165 L35,140 Z" class="u" stroke-width="2"/><path d="M60,40 L270,165" stroke-dasharray="5 4"/><path d="M137.5,30.0 L242.5,92.5 L152.5,152.5 L47.5,90.0 Z" stroke="#E0B400" stroke-width="2.2"/><circle cx="137.5" cy="30.0" r="2.5" fill="currentColor" stroke="none"/><circle cx="242.5" cy="92.5" r="2.5" fill="currentColor" stroke="none"/><circle cx="152.5" cy="152.5" r="2.5" fill="currentColor" stroke="none"/><circle cx="47.5" cy="90.0" r="2.5" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="50" y="36">A</text><text x="223" y="16">B</text><text x="280" y="173">C</text><text x="25" y="148">D</text><text x="135.5" y="22.0">P</text><text x="254.5" y="94.5">Q</text><text x="154.5" y="168.5">R</text><text x="35.5" y="94.0">S</text></g></svg>
caption: PQ and SR are both parallel to diagonal AC and half its length.
part: 190.0, 61.2 | PQ | Parallel to AC, half of AC (in △ABC).
part: 100.0, 121.2 | SR | Also parallel to AC, half of AC (in △ADC).
part: 123.0, 77.5 | Diagonal AC | The common third side of both triangles.
part: 197.5, 122.5 | QR | Parallel to BD, half of BD.
```

**Proof.** Diagonal AC splits ABCD into △ABC and △ADC. The Midpoint Theorem in △ABC gives PQ ∥ AC and PQ = ½AC; in △ADC it gives SR ∥ AC and SR = ½AC. So PQ and SR are **equal and parallel**: PQRS is a parallelogram (Theorem 5).

:::formula Theorem 9: the Midpoint Theorem for quadrilaterals
The midpoints of the four sides of any quadrilateral are the vertices of a parallelogram.
:::

<aside class="discovery"><span class="discovery__kicker">Discovery · Paris, 1731</span><b class="discovery__title">Varignon's parallelogram</b><p>Pierre Varignon, a French mathematician and friend of Leibniz, taught mathematics in Paris. This theorem appears in his teaching book <i>Élémens de mathématique</i>, published in 1731, nine years after his death.</p><p class="discovery__why"><b>Why it matters here:</b> the parallelogram PQRS is named after him, and it is the key to tiling with any quadrilateral.</p></aside>

So PQRS is called the **[[Varignon parallelogram|varignon-parallelogram]]** of ABCD. Its sides are half the diagonals of ABCD, so **its perimeter equals AC + BD**. If AC = BD, its sides are all equal: a rhombus, whose diagonals PR and QS are perpendicular. If AC ⊥ BD, it is a rectangle.

```ng-mnemonic
id: join-the-middles
title: Varignon in one line
trick: **Join the middles, get a parallelogram; its sides are half the diagonals.**
meaning: Midpoints of any quadrilateral make a parallelogram with sides ½AC and ½BD.
prompt: What shape do the midpoints of any quadrilateral make, and how long are its sides?
```

```ng-numerical
id: varignon-perimeter
title: Perimeter of the Varignon parallelogram
question: The diagonals of a quadrilateral are {{d1}} cm and {{d2}} cm. Find the perimeter of the quadrilateral formed by joining the midpoints of its sides.
var: d1 | 6 | 16 | 1
var: d2 | 5 | 14 | 1
answer: d1 + d2
unit: cm
dp: 0
tol: 1
step: Two sides are $\tfrac12\times{{d1}}$ and two are $\tfrac12\times{{d2}}$
step: Perimeter $={{d1}}+{{d2}}=$ **{{d1+d2}} cm**
```

```ng-draw
id: draw-varignon
title: Draw a quadrilateral and its Varignon parallelogram
svg: ref: notes#varignon
time: 3
```

**In one breath:** The midpoints of any quadrilateral form a parallelogram, because two opposite sides are both half of, and parallel to, the same diagonal. Its perimeter is AC + BD.

## Tiling the plane with any quadrilateral

Now the opening question: **can copies of any quadrilateral tile the plane?** Think about one corner of a tiling: the angles meeting there go once round, **360°**. A quadrilateral's four angles also add to 360°. So try putting four copies round a point, each **using a different angle** once.

**Method 1: half-turns.** Turn a copy of the tile half a turn (180°) about the **midpoint of one side**: the two halves of that side swap, so the copy fits exactly. Repeat at every side of every tile.

```ng-figure
id: quad-tiling
title: Any quadrilateral tiles the plane
svg:
<svg viewBox="0 0 300 190" role="img" aria-label="The plane tiled by copies of one irregular quadrilateral; every second copy is turned half a turn, and four corners meet at every vertex" fill="none" stroke="currentColor" stroke-width="1.5"><g><path d="M22.6,1 L39.5,1 L22,3 Z" stroke-width="1.2"/><path d="M1,8.7 L22,3 L30,43 L1,46.3 Z" stroke-width="1.2"/><path d="M22.6,1 L22.0,3.0 L1,8.7 L1.0,1 Z" stroke-width="1.2" class="uf" fill-opacity="0.22"/><path d="M90.2,1 L148.0,1 L152,21 L82,29 Z" stroke-width="1.2"/><path d="M30,43 L82,29 L90,69 L20,77 Z" stroke-width="1.2"/><path d="M90.2,1 L82.0,29.0 L30.0,43.0 L22.0,3.0 L39.5,1 Z" stroke-width="1.2" class="uf" fill-opacity="0.22"/><path d="M1,82.1 L20,77 L28,117 L1,120.1 Z" stroke-width="1.2"/><path d="M20.0,77.0 L1,82.1 L1,46.3 L30.0,43.0 Z" stroke-width="1.2" class="uf" fill-opacity="0.22"/><path d="M205.8,1 L256.5,1 L204,7 Z" stroke-width="1.2"/><path d="M152,21 L204,7 L212,47 L142,55 Z" stroke-width="1.2"/><path d="M205.8,1 L204.0,7.0 L152.0,21.0 L148.0,1 Z" stroke-width="1.2" class="uf" fill-opacity="0.22"/><path d="M90,69 L142,55 L150,95 L80,103 Z" stroke-width="1.2"/><path d="M142.0,55.0 L90.0,69.0 L82.0,29.0 L152.0,21.0 Z" stroke-width="1.2" class="uf" fill-opacity="0.22"/><path d="M28,117 L80,103 L88,143 L18,151 Z" stroke-width="1.2"/><path d="M80.0,103.0 L28.0,117.0 L20.0,77.0 L90.0,69.0 Z" stroke-width="1.2" class="uf" fill-opacity="0.22"/><path d="M1.0,189 L1,155.6 L18,151 L25.6,189 Z" stroke-width="1.2"/><path d="M18.0,151.0 L1,155.6 L1,120.1 L28.0,117.0 Z" stroke-width="1.2" class="uf" fill-opacity="0.22"/><path d="M273.4,1 L299.0,1 L299,29.0 L264,33 Z" stroke-width="1.2"/><path d="M212,47 L264,33 L272,73 L202,81 Z" stroke-width="1.2"/><path d="M273.4,1 L264.0,33.0 L212.0,47.0 L204.0,7.0 L256.5,1 Z" stroke-width="1.2" class="uf" fill-opacity="0.22"/><path d="M150,95 L202,81 L210,121 L140,129 Z" stroke="#E0B400" stroke-width="2.5"/><path d="M202.0,81.0 L150.0,95.0 L142.0,55.0 L212.0,47.0 Z" class="uf" fill-opacity="0.22" stroke="#E0B400" stroke-width="2.5"/><path d="M88,143 L140,129 L148,169 L78,177 Z" stroke-width="1.2"/><path d="M140.0,129.0 L88.0,143.0 L80.0,103.0 L150.0,95.0 Z" stroke-width="1.2" class="uf" fill-opacity="0.22"/><path d="M33.4,189 L78,177 L80.4,189 Z" stroke-width="1.2"/><path d="M78.0,177.0 L33.4,189 L25.6,189 L18.0,151.0 L88.0,143.0 Z" stroke-width="1.2" class="uf" fill-opacity="0.22"/><path d="M272,73 L299,65.7 L299,102.8 L262,107 Z" stroke-width="1.2"/><path d="M299,65.7 L272.0,73.0 L264.0,33.0 L299,29.0 Z" stroke-width="1.2" class="uf" fill-opacity="0.22"/><path d="M210,121 L262,107 L270,147 L200,155 Z" stroke-width="1.2"/><path d="M262.0,107.0 L210.0,121.0 L202.0,81.0 L272.0,73.0 Z" stroke-width="1.2" class="uf" fill-opacity="0.22"/><path d="M142.1,189 L148,169 L200,155 L206.8,189 Z" stroke-width="1.2"/><path d="M200.0,155.0 L148.0,169.0 L140.0,129.0 L210.0,121.0 Z" stroke-width="1.2" class="uf" fill-opacity="0.22"/><path d="M142.1,189 L80.4,189 L78.0,177.0 L148.0,169.0 Z" stroke-width="1.2" class="uf" fill-opacity="0.22"/><path d="M270,147 L299,139.2 L299,176.5 L260,181 Z" stroke-width="1.2"/><path d="M299,139.2 L270.0,147.0 L262.0,107.0 L299,102.8 Z" stroke-width="1.2" class="uf" fill-opacity="0.22"/><path d="M230.3,189 L260,181 L261.6,189 Z" stroke-width="1.2"/><path d="M260.0,181.0 L230.3,189 L206.8,189 L200.0,155.0 L270.0,147.0 Z" stroke-width="1.2" class="uf" fill-opacity="0.22"/><path d="M299.0,189 L261.6,189 L260.0,181.0 L299,176.5 Z" stroke-width="1.2" class="uf" fill-opacity="0.22"/><circle cx="210" cy="121" r="3" fill="currentColor" stroke="none"/></g><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"></g></svg>
caption: Turn a tile half a turn about the midpoint of a side; repeat. Four different corners meet at every vertex.
part: 180, 105 | The first tile | Its four angles add to 360°.
part: 177, 63 | Turned copy | The first tile turned half a turn about the midpoint of a side.
part: 210, 121 | A vertex | Four different corners of the tile meet here: 360°.
```

**Method 2: Varignon's grid.** Draw the Varignon parallelogram of the tile. Tile the plane with that parallelogram (the pushed grid from the first section) and place copies of the tile on it: the gaps between them turn out to be copies of the tile too.

**Not every shape tiles.** A regular pentagon has angles of 108°; three make 324°, four make 432°, never 360°, so regular pentagons cannot tile. A **[[regular polygon|regular-polygon]]** tiles alone only if its angle divides 360°: triangles (60°), squares (90°) and hexagons (120°).

```ng-numerical
id: fourth-angle
title: The fourth corner at a vertex
question: Three angles of a quadrilateral tile are {{p}}°, {{q}}° and {{r}}°. Four copies meet at a point, one corner each. Find the fourth angle.
var: p | 60 | 100 | 5
var: q | 70 | 110 | 5
var: r | 75 | 115 | 5
answer: 360 - p - q - r
unit: °
dp: 0
tol: 1
step: The angles at a point, and the angles of a quadrilateral, add to $360^\circ$
step: $360-{{p}}-{{q}}-{{r}}=$ **{{360-p-q-r}}°**
```

<aside class="discovery"><span class="discovery__kicker">Discovery · 1982 and 2023</span><b class="discovery__title">Patterns that never repeat</b><p>In 1982 Dan Shechtman saw a crystal whose atoms were ordered but never repeated in a regular grid, something chemists thought impossible; these quasicrystals won him the 2011 Nobel Prize in Chemistry. In 2023 four mathematicians (David Smith, Joseph Myers, Craig Kaplan and Chaim Goodman-Strauss) found the "hat", a single tile that covers the plane but only in patterns that never repeat.</p><p class="discovery__why"><b>Why it matters here:</b> our quadrilateral tilings repeat like a grid; the hat shows a tiling can be ordered without ever repeating.</p></aside>

Tilings that never repeat are called **[[aperiodic tiling|aperiodic-tiling]]**s, and the crystals they describe are **[[quasicrystals|quasicrystal]]**.

**In one breath:** Any quadrilateral tiles the plane: turn copies half a turn about the midpoints of the sides, so the four different angles (sum 360°) meet at every corner. Regular pentagons cannot tile, because 108° does not divide 360°.

## Push the frame: diagonals and area

Push the pinned frame of the first section: the sides stay the same, but the diagonals change with the angle at A.

```ng-graph
id: push-the-frame
title: Diagonals of a parallelogram as you push it
x: angle at A (degrees) | 20 | 160
y: diagonal (cm) | 0 | 14
curve: diagonal BD | sqrt(a^2 + b^2 - 2*a*b*cos(x*pi/180))
curve: diagonal AC | sqrt(a^2 + b^2 + 2*a*b*cos(x*pi/180))
slider: a | side AB (cm) | 2 | 7 | 0.5 | 6
slider: b | side AD (cm) | 2 | 7 | 0.5 | 4
preset: Rhombus frame | a=5, b=5
preset: Door frame | a=6, b=3
note: The two diagonals are equal only at 90°: a parallelogram with equal diagonals is a rectangle.
```

The diagonals are equal at exactly 90°, the rectangle test again. So a carpenter checks a door frame by measuring **both diagonals**.

```ng-fill
id: frame-check
title: A carpenter's frame, 6 by 4
cols: Measured diagonals | Corners square?
row: 7.2 m and 7.2 m | [[yes: equal diagonals, a rectangle]]
row: 8.1 m and 6.2 m | [[no: still a parallelogram, pushed]]
row: 7.0 m and 7.4 m | [[no: the diagonals differ]]
```

**In one breath:** Pushing a parallelogram frame keeps the sides but changes the diagonals; they are equal only at 90°. Measuring both diagonals is the carpenter's test for square corners.

## Going further (enrichment, not assessed)

- **Crossed quadrilaterals:** their four angles add to **less** than 360°.
- **Diagonals of an n-gon:** each vertex joins n − 3 others by a diagonal, and each diagonal is counted twice: $\tfrac{n(n-3)}{2}$. A pentagon has 5, a hexagon 9.
- **Angle sum of an n-gon:** cut it into n − 2 triangles from one vertex: $(n-2)\times180^\circ$.
- **Can four sticks make a quadrilateral?** Yes exactly when the longest is shorter than the sum of the other three (2, 5, 11 and 100: no; 2, 5, 11 and 10: yes).
- **[[Trapezium|trapezium]] midline:** with AB ∥ DC and E, F the midpoints of AD and BC, EF ∥ AB and EF = ½(AB + DC).
- **Three congruent triangles** from the six pieces cut by the medians: see Sheets.

```ng-explain
id: why-pentagon-fails
prompt: In two lines, explain why a regular pentagon cannot tile a floor, but any quadrilateral can.
lines: 2
answer: Tiles meeting at a corner must fill 360°, and 108° copies make 324° or 432°, never 360°. A quadrilateral's four different angles add to exactly 360°, so four copies fit round every corner.
```

**In one breath:** Crossed quadrilaterals have angle sums under 360°; an n-gon has n(n − 3)/2 diagonals and an angle sum of (n − 2) × 180°; four lengths make a quadrilateral when the longest is less than the other three together.
