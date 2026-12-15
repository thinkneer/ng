# Ch 5 · I'm Up and Down, and Round and Round

Look at a wheel, a ripple on a pond, the cut end of a plant stem or the full moon: the circle is the shape nature makes most often. It looks simple, yet it hides a surprising number of exact rules. This chapter starts from one sentence, **every point of a circle is the same distance from its centre**, and builds everything else from it: where the centre of a broken plate is, why equal chords sit equally far from the middle, why the angle in a semicircle is always a right angle, and when four points lie on one circle. One question runs through the chapter: **what does "same distance from the centre" force to be true?**

:::tip You need from earlier
- **Congruent triangles** (Class 7): the SSS, SAS, ASA and RHS tests; matching parts of congruent triangles are equal.
- **Isosceles triangles** (Class 7): equal sides face equal angles.
- **Angles** (Class 6–7): angles on a line add to 180°, round a point to 360°; the exterior angle of a triangle equals the sum of the two interior opposite angles.
- **Baudhāyana–Pythagoras theorem** (Class 7–8): in a right triangle, hypotenuse² = sum of the squares of the other two sides.
:::

**Where this goes next:** Class 10 Chapter 10, *Circles* (tangents), and Chapter 11, *Areas Related to Circles*; in this book, Chapter 9 (theorems and converses) and Chapter 12 (quadrilaterals).

## Circles all around us

People have drawn circles for as long as they have drawn anything, from the sun in cave paintings to wheels. A circle appears whenever something spreads out **equally in every direction** from one spot (a ripple from a raindrop) or turns about a fixed point (a wheel on its axle, a door on its hinge seen from above).

<aside class="discovery"><span class="discovery__kicker">Discovery · Miletus, c. 600 BCE</span><b class="discovery__title">The first theorem about circles</b><p>Later Greek writers credit Thales of Miletus with proving that the angle in a semicircle is a right angle, often called the first theorem in geometry. No writing of his own survives, so the story comes to us second-hand, centuries later.</p><p class="discovery__why"><b>Why it matters here:</b> it is one of the results of this chapter, and you will prove it in two lines.</p></aside>

Here is a puzzle to keep in mind: you are given a paper circle cut out with scissors, with no mark on it. **How do you find its centre, without a ruler?** By the end of the symmetry section you will have two ways, and by the end of the chapter a third that works even on a broken piece.

```ng-explain
id: why-circles-in-nature
prompt: In two lines, explain why a ripple made by a raindrop is a circle and not a square.
lines: 2
answer: The wave moves out at the same speed in every direction, so after any time every point of the ripple is the same distance from where the drop fell. Points all at one distance from a centre make a circle.
```

**In one breath:** A circle appears whenever something spreads equally in all directions or turns about a fixed point. Everything in this chapter follows from "every point is the same distance from the centre".

## Centre, radius, chord and diameter

A **[[circle]]** is the set of all points of a plane that are at the same distance from one fixed point of that plane. The fixed point is the **centre**; that distance is the **[[radius]]** (and any segment from the centre to the circle is also called a radius).

A set of points that obey one condition is called a **[[locus]]** (plural *loci*). So a circle is the locus of points at a fixed distance from a fixed point. A point is **on** the circle exactly when its distance from the centre equals the radius; **inside** when it is less; **outside** when it is more.

A segment joining two points of the circle is a **[[chord]]**. A chord through the centre is a **[[diameter]]**, twice the radius long. The angle that a chord BC makes at the centre O, ∠BOC, is the angle the chord **[[subtends|subtend]]** at the centre.

```ng-figure
id: circle-parts
title: The parts of a circle
svg:
<svg viewBox="0 0 300 220" role="img" aria-label="A circle with centre O, a radius OA, a chord BC and a diameter DE" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="140" cy="110" r="85" class="u" stroke-width="2"/><path d="M55.0,110.0 L225.0,110.0"/><path d="M140,110 L169.1,30.1" stroke="#E0B400" stroke-width="2.5"/><path d="M63.0,145.9 L205.1,164.6" stroke-width="2"/><circle cx="140" cy="110" r="2.5" fill="currentColor" stroke="none"/><circle cx="169.1" cy="30.1" r="2.5" fill="currentColor" stroke="none"/><circle cx="63.0" cy="145.9" r="2.5" fill="currentColor" stroke="none"/><circle cx="205.1" cy="164.6" r="2.5" fill="currentColor" stroke="none"/><circle cx="55.0" cy="110.0" r="2.5" fill="currentColor" stroke="none"/><circle cx="225.0" cy="110.0" r="2.5" fill="currentColor" stroke="none"/><path d="M238,44 L209.6,61.2" stroke-dasharray="2 2" stroke-width="1"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="45.0" y="114.0">D</text><text x="235.0" y="114.0">E</text><text x="173.5" y="21.9">A</text><text x="51.2" y="155.4">B</text><text x="215.1" y="177.0">C</text><text x="124" y="130">O</text><text x="200" y="100" font-size="11">diameter</text><text x="198" y="64" font-size="11">radius</text><text x="140" y="190" font-size="11">chord BC</text><text x="256" y="40" font-size="11">circle</text></g></svg>
caption: Centre O; radius OA; chord BC; diameter DE through O.
part: 140, 110 | Centre O | Every point of the circle is the same distance from here.
part: 156, 66.1 | Radius OA | From the centre to the circle; all radii are equal.
part: 151.1, 157.5 | Chord BC | Joins two points of the circle.
part: 93.2, 110 | Diameter DE | A chord through the centre; twice the radius.
```

```ng-draw
id: draw-circle-parts
title: Draw and label the parts of a circle
svg: ref: notes#circle-parts
time: 3
```

```ng-fill
id: inside-on-outside
title: Inside, on or outside? (radius 5 cm)
cols: Distance from the centre | Where is the point?
row: 3 cm | [[inside]]
row: 5 cm | [[on the circle]]
row: 7.5 cm | [[outside]]
row: 0 cm | [[at the centre (inside)]]
```

**In one breath:** A circle is the locus of points at one fixed distance (the radius) from the centre. A chord joins two points of the circle; a diameter is a chord through the centre and is twice the radius.

## Turn it or fold it: the symmetry of a circle

Watch a turning wheel: one moment a point touches the road, a moment later another point does, and you cannot tell them apart. The wheel looks the same after **any** turn about its centre. That is **complete [[rotational symmetry]]**: a circle turned through any angle about its centre fits exactly on itself.

Now cut out a paper circle and fold it so the edges lie exactly on each other. The crease is a **[[line of symmetry|symmetry]]**, and it always runs through the centre: it is a diameter. Every diameter is a line of symmetry, so a circle has infinitely many.

This answers the opening puzzle. Fold the circle in half once, open it, fold it in half another way. Both creases are diameters, and two diameters cross at only one point, **the centre**.

<figure class="fig" id="fold-centre">
<svg viewBox="0 0 300 170" role="img" aria-label="A paper circle folded in half twice; the two creases are diameters and cross at the centre" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="90" cy="85" r="62" class="u" stroke-width="2"/><path d="M151.1,74.2 L28.9,95.8 M106.0,25.1 L74.0,144.9" stroke-dasharray="5 4"/><circle cx="90" cy="85" r="3" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="106" y="101" font-size="11">centre</text><text x="220" y="60" font-size="11">fold 1: edge on edge</text><text x="220" y="80" font-size="11">fold 2: another way</text><text x="220" y="104" font-size="11">the creases cross</text><text x="220" y="120" font-size="11">at the centre</text></g></svg>
<figcaption>Two folds, two diameters: they cross at the centre.</figcaption>
</figure>

Compare: a square has 4 lines of symmetry and fits on itself after 4 turns (90°, 180°, 270°, 360°); a regular hexagon has 6 of each. More sides, closer to a circle.

The longest chord of a circle is a diameter (you will see why soon). There is **no** shortest chord: pull a chord towards the edge and it shrinks as close to zero as you like.

Last, the locus of points **equidistant from two points** A and B is the **[[perpendicular bisector]]** of AB. Both directions hold: every point of the bisector is the same distance from A and B (congruent triangles by SAS), and every point equidistant from A and B lies on the bisector (congruent triangles by SSS). We use this in the next section.

```ng-fill
id: symmetry-count
title: How many symmetries?
cols: Shape | Lines of symmetry | Turns that fit it on itself (up to 360°)
row: Square | [[4]] | [[4]]
row: Regular hexagon | [[6]] | [[6]]
row: Circle | [[infinitely many]] | [[every angle]]
```

**In one breath:** A circle looks the same after any turn about its centre, and every diameter is a line of symmetry. Two folds give two diameters, which cross at the centre; points equidistant from A and B form the perpendicular bisector of AB.

## How many circles pass through two points?

Mark two points A and B, 6 cm apart. A circle through both has some centre O with OA = OB, so **O lies on the perpendicular bisector of AB**. And every point of that bisector works as a centre. So there are **infinitely many** circles through two points, and all their centres lie on one line.

```ng-figure
id: two-point-circles
title: Circles through two points
svg:
<svg viewBox="0 0 300 240" role="img" aria-label="Three circles through points A and B, with centres M, K and L on the perpendicular bisector of AB" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M150,8 V236" stroke-dasharray="5 4"/><circle cx="150" cy="150" r="25" stroke="#E0B400" stroke-width="2"/><circle cx="150" cy="112" r="45.5" class="u"/><circle cx="150" cy="190" r="47.2" class="u" stroke-dasharray="1 0"/><path d="M125,150 L175,150" stroke-width="2"/><circle cx="125" cy="150" r="2.5" fill="currentColor" stroke="none"/><circle cx="175" cy="150" r="2.5" fill="currentColor" stroke="none"/><circle cx="150" cy="150" r="2.5" fill="currentColor" stroke="none"/><circle cx="150" cy="112" r="2.5" fill="currentColor" stroke="none"/><circle cx="150" cy="190" r="2.5" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="112" y="146">A</text><text x="188" y="146">B</text><text x="138" y="168" font-size="11">M</text><text x="126" y="108" font-size="11">K</text><text x="126" y="194" font-size="11">L</text><text x="225" y="22" font-size="11">perpendicular bisector</text><text x="232" y="36" font-size="11">of AB</text></g></svg>
caption: Every centre (M, K, L, …) lies on the perpendicular bisector of AB.
part: 150, 60 | Perpendicular bisector | Every point on it is equally far from A and B.
part: 150, 112 | Centre K | A circle through A and B, larger than the smallest.
part: 150, 190 | Centre L | The same size as K's circle, on the other side.
part: 171.7, 162.5 | Smallest circle | Centre M, the midpoint; AB is its diameter.
```

The **smallest** of these circles has its centre at the midpoint M of AB, radius $\tfrac12AB$ (here 3 cm), with AB as a diameter. As the centre slides along the bisector away from M, the radius grows: with the centre $x$ cm from M, the Baudhāyana–Pythagoras theorem gives

$$r=\sqrt{3^2+x^2}$$

There is **no largest** circle: far centres give huge, almost flat circles.

```ng-graph
id: radius-along-bisector
title: Radius of the circle through A and B
x: distance of centre from M (cm) | 0 | 10
y: radius (cm) | 0 | 12
curve: radius | sqrt(h^2 + x^2)
slider: h | half of AB (cm) | 1 | 6 | 0.5 | 3
preset: AB = 6 cm | h=3
preset: AB = 10 cm | h=5
note: The curve starts at $r=\tfrac12AB$ when the centre is at M and keeps rising: there is a smallest circle but no largest.
```

**In one breath:** Infinitely many circles pass through two points; their centres all lie on the perpendicular bisector of AB. The smallest has AB as a diameter; there is no largest.

## Three points, one circle: the circumcircle

Now take three points. If they are **[[collinear]]** there is **no** circle through them: the perpendicular bisectors of AB and BC are both perpendicular to the same line, so they are parallel and never meet, and no point is equally far from all three.

If A, B, C are **not** collinear, the bisector of AB and the bisector of AC are not parallel, so they cross at exactly one point O. Being on both, O is equally far from A and B and from A and C: OA = OB = OC.

:::formula Theorem 1: three points fix a circle
There is **one and only one** circle through three non-collinear points. Its centre is where the perpendicular bisectors of the sides meet.
:::

The circle through the corners of a triangle is its **[[circumcircle]]**; its centre is the **[[circumcentre]]**; the triangle is *inscribed* in the circle. The third bisector (of BC) passes through O too, so you need only two.

```ng-figure
id: circumcircle
title: The circumcircle of an acute triangle
svg:
<svg viewBox="0 0 300 230" role="img" aria-label="Acute triangle ABC with the perpendicular bisectors of AB and AC meeting at the circumcentre O, inside the triangle" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="150" cy="118" r="82" class="u" stroke-width="2"/><path d="M135.8,37.2 L82.8,165.0 L221.0,159.0 Z" stroke-width="2"/><path d="M81.6,89.6 L177.7,129.5" stroke-dasharray="5 4"/><path d="M112.0,94.6 L118.4,97.3 L115.8,103.8" stroke-width="1"/><path d="M203.0,80.9 L125.4,135.2" stroke-dasharray="5 4"/><path d="M174.4,92.4 L168.7,96.4 L172.7,102.1" stroke-width="1"/><circle cx="150" cy="118" r="2.5" fill="currentColor" stroke="none"/><path d="M150,118 L135.8,37.2" stroke="#E0B400" stroke-width="2"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="133.5" y="28.4">A</text><text x="72.2" y="176.5">B</text><text x="232.3" y="169.5">C</text><text x="162" y="134">O</text></g></svg>
caption: Two perpendicular bisectors meet at O; the circle with radius OA passes through A, B and C.
part: 89.9, 93 | Bisector of AB | Every point is equally far from A and B.
part: 195.6, 86.1 | Bisector of AC | Every point is equally far from A and C.
part: 142.9, 77.6 | Circumradius OA | OA = OB = OC.
part: 135.8, 198.8 | Circumcircle | Passes through all three corners.
```

```ng-steps
id: construct-circumcircle
title: Construct the circumcircle with ruler and compasses
svg:
<svg viewBox="0 0 300 230" role="img" aria-label="Constructing the circumcircle step by step" fill="none" stroke="currentColor" stroke-width="1.5"><g data-step="1"><path d="M135.8,37.2 L82.8,165.0 L221.0,159.0 Z" stroke-width="2"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="133.5" y="28.4">A</text><text x="72.2" y="176.5">B</text><text x="232.3" y="169.5">C</text></g></g><g data-step="2"><path d="M81.6,89.6 L177.7,129.5" stroke-dasharray="5 4"/><path d="M112.0,94.6 L118.4,97.3 L115.8,103.8" stroke-width="1"/></g><g data-step="3"><path d="M203.0,80.9 L125.4,135.2" stroke-dasharray="5 4"/><path d="M174.4,92.4 L168.7,96.4 L172.7,102.1" stroke-width="1"/></g><g data-step="4"><circle cx="150" cy="118" r="2.5" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="162" y="134">O</text></g></g><g data-step="5"><circle cx="150" cy="118" r="82" class="u" stroke-width="2"/></g></svg>
step: **Draw the triangle** from the given measurements, for example AB = 6 cm, ∠A = 55°, ∠B = 65°.
step: **Bisect AB:** arcs of the same radius (more than half of AB) from A and from B; join their two crossings.
step: **Bisect AC** the same way.
step: **Mark O** where the two bisectors meet.
step: **Draw the circle** with centre O and radius OA. Check that it passes through B and C.
```

```ng-draw
id: draw-circumcircle
title: Draw a triangle's circumcircle
svg: ref: notes#circumcircle
time: 6
```

Where O lands depends on the triangle. For an **acute** triangle O is inside; for an **obtuse** triangle it is outside, beyond the longest side; for a **right** triangle it is exactly the midpoint of the [[hypotenuse]].

<figure class="fig" id="circumcentre-cases">
<svg viewBox="0 0 340 190" role="img" aria-label="Left: an obtuse triangle whose circumcentre lies outside it. Right: a right triangle whose circumcentre is the midpoint of the hypotenuse" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="85" cy="95" r="62" class="u"/><path d="M74.2,33.9 L25.1,79.0 L144.9,79.0 Z" stroke-width="2"/><circle cx="85" cy="95" r="2.5" fill="currentColor" stroke="none"/><path d="M84.3,40.4 A12,12 0 0 1 65.4,42.0"/><circle cx="250" cy="95" r="62" class="u"/><path d="M214.4,44.2 L188.0,95.0 L312.0,95.0 Z" stroke-width="2"/><circle cx="250" cy="95" r="2.5" fill="currentColor" stroke="none"/><path d="M210.7,51.3 L217.8,55.0 L221.5,47.9" stroke-width="1"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="72.5" y="28.1">A</text><text x="15.5" y="80.4">B</text><text x="154.5" y="80.4">C</text><text x="85" y="113">O</text><text x="85" y="180" font-size="11">obtuse: O outside</text><text x="208.7" y="40.0">A</text><text x="178.0" y="99.0">B</text><text x="322.0" y="99.0">C</text><text x="250" y="113">O</text><text x="250" y="180" font-size="11">right: O mid-hypotenuse</text></g></svg>
<figcaption>Obtuse: circumcentre outside. Right-angled: circumcentre at the midpoint of the hypotenuse.</figcaption>
</figure>

```ng-fill
id: where-is-circumcentre
title: Where is the circumcentre?
cols: Triangle | Circumcentre
row: Angles 50°, 60°, 70° | [[inside the triangle]]
row: Angles 30°, 40°, 110° | [[outside, beyond the longest side]]
row: Sides 6, 8, 10 cm | [[midpoint of the 10 cm side; radius 5 cm]]
```

**In one breath:** No circle passes through three collinear points; exactly one passes through three non-collinear points, centred where the perpendicular bisectors meet. The circumcentre is inside an acute triangle, outside an obtuse one and at the hypotenuse's midpoint in a right triangle.

## Equal chords, equal angles at the centre

Tie a tight thread across a bicycle wheel: a chord. Spin the wheel; the thread is still a chord of the same length, making the same angle at the hub. The picture suggests two theorems; congruent triangles prove them.

<aside class="discovery"><span class="discovery__kicker">Discovery · Alexandria, c. 300 BCE</span><b class="discovery__title">A whole book on circles</b><p>Book III of Euclid's <i>Elements</i> is about circles: how to find the centre, chords and the perpendiculars to them, and angles in segments. Many of this chapter's theorems are there, proved from a few starting facts with congruent triangles, much as we do here.</p><p class="discovery__why"><b>Why it matters here:</b> the order of this chapter (centre, chords, distances, angles) is the order geometers have used for over two thousand years.</p></aside>

```ng-figure
id: equal-chords-angles
title: Equal chords, equal angles
svg:
<svg viewBox="0 0 300 224" role="img" aria-label="Equal chords AB and DE of a circle with centre O make equal angles theta at O" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="150" cy="112" r="85" class="u" stroke-width="2"/><path d="M70.1,141.1 L128.0,194.1 M229.9,82.9 L172.0,29.9" stroke="#E0B400" stroke-width="2.5"/><path d="M70.1,141.1 L150,112 L128.0,194.1 M229.9,82.9 L150,112 L172.0,29.9"/><path d="M145.9,127.5 A16,16 0 0 1 135.0,117.5"/><path d="M154.1,96.5 A16,16 0 0 1 165.0,106.5"/><circle cx="150" cy="112" r="2.5" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="57.9" y="149.5">A</text><text x="124.6" y="210.7">B</text><text x="242.1" y="82.5">D</text><text x="175.4" y="21.3">E</text><text x="166" y="117">O</text><text x="140" y="144">θ</text><text x="180" y="90">θ</text></g></svg>
caption: AB = DE, so ∠AOB = ∠DOE (both θ).
part: 96.2, 164.9 | Chord AB | Equal in length to DE.
part: 200.9, 56.4 | Chord DE | Subtends the same angle θ at O.
part: 102.1, 129.5 | Radius OA | All four radii are equal.
```

**Theorem 2.** Equal chords subtend equal angles at the centre. *Given* AB = DE. In △OAB and △ODE: OA = OD and OB = OE (radii), AB = DE (given). So △OAB ≅ △ODE by **SSS**, and ∠AOB = ∠DOE.

**Theorem 3 (the [[converse]]).** Chords that subtend equal angles at the centre are equal. *Given* ∠AOB = ∠DOE. Now OA = OD, ∠AOB = ∠DOE, OB = OE, so the triangles are congruent by **SAS**, and AB = DE.

Both proofs rest on one fact worth saying aloud: the triangle made by a chord and the two radii to its ends is **[[isosceles|isosceles-triangle]]**, because two of its sides are radii.

```ng-mnemonic
id: two-radii-isosceles
title: The first move in every circle proof
trick: **Two radii make an isosceles triangle.**
meaning: Join the centre to the ends of a chord: OA = OB, so the angles at A and B are equal.
meaning: Almost every proof in this chapter starts by drawing these radii.
prompt: What is the first thing to draw in a proof about a chord?
```

```ng-fill
id: chord-angle-check
title: Quick check: chords and angles at the centre
cols: Given | So
row: $PQ=RS$, $\angle POQ=72^\circ$ | [[$\angle ROS=72^\circ$]]
row: $\angle AOB=\angle COD$, $AB=5$ cm | [[$CD=5$ cm]]
row: Chord $=$ radius | [[the triangle is equilateral: $60^\circ$ at the centre]]
```

**In one breath:** Equal chords subtend equal angles at the centre (SSS), and equal angles at the centre cut off equal chords (SAS). Two radii to a chord always make an isosceles triangle.

## From the centre to the middle of a chord

Draw a chord AB and join the centre O to its midpoint M. Measure ∠OMA: it is always 90°.

<aside class="discovery"><span class="discovery__kicker">Discovery · Alexandria, c. 150 CE</span><b class="discovery__title">A table of chords for the sky</b><p>Ptolemy's astronomy book, the <i>Almagest</i>, includes a table giving the length of the chord for central angles in steps of half a degree, in a circle of radius 60 units. Astronomers used it to turn angles in the sky into lengths and back.</p><p class="discovery__why"><b>Why it matters here:</b> a chord, its angle at the centre and its distance from the centre are tied together; a 60° chord equals the radius.</p></aside>

**Theorem 4.** The line from the centre to the midpoint of a chord is perpendicular to the chord. In △OMA and △OMB: OA = OB (radii), AM = BM (M is the midpoint), OM is common. So the triangles are congruent (SSS), ∠OMA = ∠OMB; they sit on a straight line, so each is 90°.

**Theorem 5 (converse).** The perpendicular from the centre to a chord **bisects** the chord. Now ∠OMA = ∠OMB = 90°, OA = OB, OM common: congruent by **RHS**, so AM = BM.

A third fact follows: the **perpendicular bisector of any chord passes through the centre** (the centre is equally far from A and B, so it lies on that bisector).

```ng-figure
id: perp-bisects-chord
title: The perpendicular from the centre
svg:
<svg viewBox="0 0 300 196" role="img" aria-label="Circle with centre O and chord AB; the perpendicular OM from O meets AB at its midpoint M; OB is a radius" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="150" cy="90" r="80" class="u" stroke-width="2"/><path d="M84.5,136 L215.5,136" stroke-width="2"/><path d="M150,90 L150,136" stroke="#E0B400" stroke-width="2.5"/><path d="M150,90 L215.5,136"/><path d="M158.0,136.0 L158.0,128.0 L150.0,128.0" stroke-width="1"/><circle cx="150" cy="90" r="2.5" fill="currentColor" stroke="none"/><circle cx="150" cy="136" r="2.5" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="74.5" y="140">A</text><text x="225.5" y="140">B</text><text x="150" y="154">M</text><text x="140" y="84">O</text><text x="128" y="112" font-size="13">d</text><text x="176" y="100" font-size="13">r</text></g></svg>
caption: OM ⊥ AB and AM = MB. Right triangle OMB: r² = d² + (half-chord)².
part: 150, 124.5 | Perpendicular OM | Its length d is the distance of the chord from O.
part: 189.3, 117.6 | Radius OB | The hypotenuse of the right triangle OMB.
part: 107.4, 136 | Half-chord AM | Equal to MB.
```

The right triangle OMB gives the most used formula of the chapter. With radius $r$, distance $d$ from the centre and chord length $c$:

:::formula Chord, radius and distance
$$r^2=d^2+\left(\tfrac{c}{2}\right)^2$$
$$c=2\sqrt{r^2-d^2}$$
Distance $d$ is always the **perpendicular** distance. Halve the chord before squaring.
:::

:::tip Halve the chord first
For a 24 cm chord, the leg of the right triangle is 12 cm, not 24 cm. Squaring the whole chord is the commonest slip in this chapter.
:::

:::skeleton Two parallel chords on opposite sides of the centre (3 marks)
**Given:** radius 10 cm; parallel chords of 12 cm and 16 cm on opposite sides of O.<br>**To find:** the distance between the chords.

**Solution:** 12 cm chord: $d_1=\sqrt{10^2-6^2}=8$ cm. [1]
16 cm chord: $d_2=\sqrt{10^2-8^2}=6$ cm. [1]
Opposite sides, so add: $\boxed{8+6=14\text{ cm}}$. [1] (Same side: subtract, 2 cm.)
:::

```ng-video
id: watch-perpendicular-chord
title: Proof: perpendicular radius bisects chord
youtube: https://www.youtube.com/watch?v=2NgzruZ4_5c
channel: Khan Academy
note: Pause before the congruent triangles appear and try the proof yourself. Then write it on paper with a labelled figure: centre, chord, foot of the perpendicular.
```

```ng-numerical
id: chord-from-distance
title: Chord length from radius and distance
question: A circle has radius {{r}} cm. A chord is {{d}} cm from the centre. Find the length of the chord.
var: r | 5 | 15 | 1
var: d | 1 | 4 | 1
answer: 2*sqrt(r^2 - d^2)
unit: cm
dp: 2
tol: 1
step: Half-chord $=\sqrt{ {{r}}^2-{{d}}^2 }=\sqrt{ {{r^2-d^2}} }$ cm
step: Chord $=2\times$ half-chord $=$ **{{2*sqrt(r^2-d^2):2}} cm**
```

**In one breath:** The line from the centre to a chord's midpoint is perpendicular to it, and the perpendicular from the centre bisects the chord. So $r^2=d^2+(\tfrac c2)^2$: halve the chord before you square.

## Equal chords are equally far from the centre

Fold a paper circle to make a chord, then fold so the chord's ends meet: that crease is the perpendicular from the centre. Turn a tracing of the chord about the centre to get an equal chord: its distance from the centre is the same. Convincing, but examples are not a proof.

<figure class="fig" id="equal-chords-distance">
<svg viewBox="0 0 300 220" role="img" aria-label="Equal chords AB and FG with equal perpendiculars OE and OH from the centre" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="150" cy="110" r="85" class="u" stroke-width="2"/><path d="M76.4,67.5 L223.6,67.5 M107.5,183.6 L235.0,110.0" stroke-width="2"/><path d="M150,110 L150.0,67.5 M150,110 L171.2,146.8" stroke="#E0B400" stroke-width="2.5"/><path d="M157.0,67.5 L157.0,74.5 L150.0,74.5" stroke-width="1"/><path d="M177.3,143.3 L173.8,137.2 L167.7,140.7" stroke-width="1"/><circle cx="150" cy="110" r="2.5" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="65.1" y="65.0">A</text><text x="234.9" y="65.0">B</text><text x="101.0" y="198.9">F</text><text x="248.0" y="114.0">G</text><text x="136" y="114">O</text><text x="150" y="61.5" font-size="11">E</text><text x="181.2" y="158.8" font-size="11">H</text></g></svg>
<figcaption>AB = FG, so the perpendiculars OE and OH are equal.</figcaption>
</figure>

**Theorem 6.** Equal chords are equidistant from the centre. With AB = FG and perpendiculars OE, OH, here are three proofs; any one earns the marks.

1. **SSS, then altitudes.** △OAB ≅ △OFG (radii and the equal chords), so their altitudes from O are equal: OE = OH.
2. **RHS.** By Theorem 5, AE = ½AB = ½FG = FH; OA = OF; the angles at E and H are 90°. So △OEA ≅ △OHF and OE = OH.
3. **Pythagoras.** $OE^2=r^2-AE^2$ and $OH^2=r^2-FH^2$, with AE = FH. So OE = OH.

**Theorem 7 (converse).** Chords **[[equidistant]]** from the centre are equal: if OE = OH, then $AE^2=r^2-OE^2=r^2-OH^2=FH^2$, so AE = FH and AB = FG.

```ng-fill
id: equidistant-check
title: Quick check: equal chords, equal distances
cols: In a circle of radius 13 cm | Answer
row: Distance of a 24 cm chord from O | [[5 cm]]
row: Distance of another 24 cm chord | [[5 cm as well]]
row: Length of a chord 5 cm from O | [[24 cm]]
```

**In one breath:** Equal chords are the same distance from the centre, and chords the same distance from the centre are equal. Prove it by SSS, by RHS or by Pythagoras.

## Longer chord, nearer the centre

Draw several chords in one circle, measure each one and its distance from the centre, and put the results in a table. The pattern is clear: **the longer the chord, the closer it is to the centre.**

<figure class="fig" id="unequal-chords">
<svg viewBox="0 0 300 220" role="img" aria-label="A long chord AB close to the centre O and a short chord DE farther away" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="150" cy="110" r="85" class="u" stroke-width="2"/><path d="M67.9,88.0 L232.1,88.0" stroke-width="2.5" stroke="#E0B400"/><path d="M101.2,179.6 L198.8,179.6" stroke-width="2"/><path d="M150,110 L150.0,88.0 M150,110 L150.0,179.6" stroke-dasharray="4 3"/><path d="M157.0,179.6 L157.0,172.6 L150.0,172.6" stroke-width="1"/><circle cx="150" cy="110" r="2.5" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="55.3" y="88.6">A</text><text x="244.7" y="88.6">B</text><text x="93.8" y="194.3">D</text><text x="206.2" y="194.3">E</text><text x="164" y="114">O</text><text x="268" y="64.0" font-size="10">long chord,</text><text x="268" y="76.0" font-size="10">near O</text><text x="150" y="213" font-size="10">short chord, far from O</text></g></svg>
<figcaption>The longer chord AB is nearer to O than the shorter chord DE.</figcaption>
</figure>

**Theorem 8.** If AB > DE, then the distance of AB from the centre is less than that of DE. With perpendiculars OF to AB and OG to DE: $OF^2+AF^2=r^2=OG^2+DG^2$. Since AB > DE, the half-chords satisfy AF > DG, so $AF^2>DG^2$, and therefore $OF^2<OG^2$: OF < OG.

At the extremes: the chord **through** the centre is at distance 0 and is the longest of all, the diameter. Push a chord outwards and it shrinks to a single point when its distance reaches $r$. This living graph shows the whole story for one circle.

```ng-graph
id: chord-vs-distance
title: Chord length as the chord moves away from the centre
x: distance from centre d (cm) | 0 | 10
y: chord length (cm) | 0 | 20
curve: chord | 2*sqrt(max(0, r^2 - x^2))
slider: r | radius $r$ (cm) | 2 | 10 | 0.5 | 5
preset: r = 5 cm | r=5
preset: r = 10 cm | r=10
note: At $d=0$ the chord is the diameter $2r$; it shrinks slowly at first, then fast, and reaches 0 at $d=r$. Doubling the distance does **not** halve the chord.
```

```ng-mnemonic
id: long-chords-hug
title: Which chord is nearer the centre?
trick: **Long chords hug the centre; short chords run to the edge.**
meaning: Longer chord means smaller distance from the centre; the longest chord, the diameter, is at distance 0.
prompt: Of two unequal chords, which one is nearer the centre?
```

```ng-numerical
id: radius-from-chord
title: Find the radius from a chord and its distance
question: A chord of length {{c}} cm is {{d}} cm from the centre of a circle. Find the radius.
var: c | 6 | 30 | 2
var: d | 2 | 8 | 1
answer: sqrt((c/2)^2 + d^2)
unit: cm
dp: 2
tol: 1
step: Half-chord $={{c/2}}$ cm
step: $r=\sqrt{ {{c/2}}^2+{{d}}^2 }=$ **{{sqrt((c/2)^2+d^2):2}} cm**
```

**In one breath:** The longer of two chords is nearer the centre, because $d^2=r^2-(\tfrac c2)^2$ falls as $c$ grows. The diameter is the longest chord (distance 0); at distance $r$ the chord shrinks to a point.

## Arcs: minor and major

Two points A and B on a circle cut it into two pieces, each an **[[arc]]**. Going from A to B one way passes X; the other way passes Y. The shorter piece is the **minor arc** AXB, the longer the **major arc** AYB. (If AB is a diameter, both are semicircles.)

<figure class="fig" id="arcs">
<svg viewBox="0 0 300 214" role="img" aria-label="Points A and B cut the circle into a minor arc through X and a major arc through Y" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M93.4,161.6 A80,80 0 1 1 206.6,161.6" stroke-dasharray="6 4" stroke-width="2"/><path d="M93.4,161.6 A80,80 0 0 0 206.6,161.6" class="u" stroke-width="3"/><path d="M93.4,161.6 L150,105 L206.6,161.6"/><path d="M161.3,116.3 A16,16 0 0 1 138.7,116.3"/><path d="M134.4,120.6 A22,22 0 1 1 165.6,120.6" stroke-dasharray="2 2"/><circle cx="150" cy="105" r="2.5" fill="currentColor" stroke="none"/><circle cx="93.4" cy="161.6" r="2.5" fill="currentColor" stroke="none"/><circle cx="206.6" cy="161.6" r="2.5" fill="currentColor" stroke="none"/><circle cx="150.0" cy="185.0" r="2.5" fill="currentColor" stroke="none"/><circle cx="150.0" cy="25.0" r="2.5" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="84.2" y="174.8">A</text><text x="215.8" y="174.8">B</text><text x="162" y="198">X</text><text x="162" y="24">Y</text><text x="150" y="97">O</text><text x="250" y="204" font-size="11">minor arc AXB</text><text x="250" y="18" font-size="11">major arc AYB</text></g></svg>
<figcaption>Minor arc AXB (solid) and major arc AYB (dashed). The minor arc subtends ∠AOB; the major arc subtends the reflex angle (dotted).</figcaption>
</figure>

The angle an arc subtends at the centre is the angle swept by the radius as it moves along **that** arc from OA to OB. The minor arc subtends the ordinary ∠AOB, less than 180°; the major arc subtends the **[[reflex angle]]** AOB, more than 180°. The two always add to 360°.

```ng-fill
id: arc-angles
title: Quick check: minor or major?
cols: Angle at the centre | Arc | Other arc subtends
row: $80^\circ$ | [[minor]] | [[$280^\circ$]]
row: $230^\circ$ | [[major]] | [[$130^\circ$]]
row: $180^\circ$ | [[semicircle]] | [[$180^\circ$]]
```

**In one breath:** Two points split a circle into a minor and a major arc. The minor arc subtends an angle below 180° at the centre, the major arc the reflex angle; the two add to 360°.

## The angle at the centre is double

Mark an arc AB and three points P, Q, R on the rest of the circle. Measure ∠APB, ∠AQB, ∠ARB: they are equal, and each is half the angle at the centre. This is the chapter's most powerful fact.

:::formula Theorem 9: angle at the centre
$$\angle AOB=2\,\angle ADB$$
The angle an arc subtends at the centre is **double** the angle it subtends at any point D on the rest of the circle.
:::

```ng-figure
id: angle-centre-double
title: The angle at the centre is double
svg:
<svg viewBox="0 0 300 214" role="img" aria-label="Arc AB subtends angle 2 theta at the centre O and theta at D on the circle; DO extended meets the arc at E" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="150" cy="105" r="82" class="u" stroke-width="2"/><path d="M82.8,152.0 L142.9,23.3 L217.2,152.0" stroke-width="2"/><path d="M82.8,152.0 L150,105 L217.2,152.0" stroke="#E0B400" stroke-width="2.2"/><path d="M142.9,23.3 L157.1,186.7" stroke-dasharray="5 4"/><path d="M151.9,38.9 A18,18 0 0 1 135.3,39.6"/><path d="M162.3,113.6 A15,15 0 0 1 137.7,113.6"/><circle cx="150" cy="105" r="2.5" fill="currentColor" stroke="none"/><circle cx="157.1" cy="186.7" r="2.5" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="72.2" y="163.5">A</text><text x="227.8" y="163.5">B</text><text x="141.7" y="14.4">D</text><text x="158.3" y="203.6">E</text><text x="164" y="99">O</text><text x="139.9" y="57.3">θ</text><text x="130" y="133">2θ</text></g></svg>
caption: Join D through O to E. Two isosceles triangles do all the work.
part: 190.3, 133.2 | Radius OB | OA = OB = OD, so △ODA and △ODB are isosceles.
part: 109.8, 94.1 | Chord DA | Its isosceles triangle ODA gives ∠AOE = 2∠ADO.
part: 153.6, 145.8 | DO extended to E | Splits both angles into two parts.
```

**Proof (E on the arc).** OD = OB, so in △ODB the base angles are equal: ∠ODB = ∠OBD. ∠BOE is an exterior angle of △ODB, so ∠BOE = ∠ODB + ∠OBD = 2∠ODB. In the same way ∠AOE = 2∠ODA. Adding, ∠AOB = 2(∠ODA + ∠ODB) = 2∠ADB.

**The other case.** If DO extended meets the circle at E **outside** arc AB, the same two facts hold, ∠AOE = 2∠ADE and ∠BOE = 2∠BDE, but now you **subtract**: ∠AOB = ∠AOE − ∠BOE = 2(∠ADE − ∠BDE) = 2∠ADB.

<figure class="fig" id="angle-centre-case2">
<svg viewBox="0 0 300 214" role="img" aria-label="Second case: DO extended meets the circle at E outside arc AB" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="150" cy="105" r="82" class="u" stroke-width="2"/><path d="M122.0,182.1 L79.0,64.0 L212.8,157.7" stroke-width="2"/><path d="M122.0,182.1 L150,105 L212.8,157.7" stroke="#E0B400" stroke-width="2.2"/><path d="M79.0,64.0 L221.0,146.0" stroke-dasharray="5 4"/><circle cx="150" cy="105" r="2.5" fill="currentColor" stroke="none"/><circle cx="221.0" cy="146.0" r="2.5" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="117.5" y="198.3">A</text><text x="222.8" y="170.1">B</text><text x="67.7" y="61.5">D</text><text x="234.6" y="152.1">E</text><text x="146" y="95">O</text></g></svg>
<figcaption>Second case: E lies outside arc AB, so the angles are subtracted.</figcaption>
</figure>

```ng-derive
id: derive-angle-centre
title: Prove that the angle at the centre is double
prompt: An arc AB subtends ∠AOB at the centre O and ∠ADB at a point D on the rest of the circle. Prove that ∠AOB = 2∠ADB (take the case where DO extended meets arc AB).
time: 7
check: Join DO and extend it to E; mark OA = OB = OD (radii) | 1
check: In △ODA, base angles equal, so the exterior angle ∠AOE = 2∠ODA | 1
check: In the same way ∠BOE = 2∠ODB | 1
check: Add: ∠AOB = 2(∠ODA + ∠ODB) = 2∠ADB | 1
```

```ng-draw
id: draw-angle-centre
title: Draw the figure for Theorem 9
svg: ref: notes#angle-centre-double
time: 4
```

```ng-mnemonic
id: centre-doubles
title: Centre or circle?
trick: **The centre sees double.**
meaning: From the centre an arc looks twice as wide as from any point on the rest of the circle.
prompt: How does the angle at the centre compare with the angle at the circle for the same arc?
```

```ng-video
id: watch-angle-at-centre
title: Inscribed angle theorem proof | High School Geometry | High School Math | Khan Academy
youtube: https://www.youtube.com/watch?v=MyzGVbCHh5M
channel: Khan Academy
note: Here the angle on the circle is called an inscribed angle and the angle at O a central angle. After watching, draw the case where the centre lies inside the angle and write the proof in four lines.
```

```ng-numerical
id: half-the-centre
title: From the centre to the circle
question: An arc subtends {{t}}° at the centre. Find the angle it subtends at a point on the remaining part of the circle.
var: t | 40 | 170 | 10
answer: t/2
unit: °
dp: 0
tol: 1
step: Angle at the circle $=\tfrac12\times$ angle at the centre
step: $=\tfrac12\times{{t}}^\circ=$ **{{t/2:0}}°**
```

**In one breath:** An arc subtends at the centre twice the angle it subtends anywhere on the rest of the circle. Prove it with two isosceles triangles and exterior angles; add the parts in one case, subtract them in the other.

## Angles in the same segment and in a semicircle

Theorem 9 says every point D on the rest of the circle sees arc AB at **half** the same central angle. So all those angles are equal: **angles in the same [[segment|segment-of-a-circle]] are equal**. A chord cuts a circle into two segments; points in one segment all see the chord at one angle.

<figure class="fig" id="same-segment">
<svg viewBox="0 0 300 222" role="img" aria-label="Points D, E and F on the same arc see chord AB at equal angles" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="150" cy="110" r="85" class="u" stroke-width="2"/><path d="M80.4,158.8 L219.6,158.8" stroke-width="2"/><path d="M80.4,158.8 L192.5,36.4 L219.6,158.8" stroke="#E0B400" stroke-width="1.6"/><path d="M196.0,52.0 A16,16 0 0 1 181.7,48.2"/><path d="M80.4,158.8 L135.2,26.3 L219.6,158.8" stroke="#E0B400" stroke-width="1.6"/><path d="M143.8,39.8 A16,16 0 0 1 129.1,41.1"/><path d="M80.4,158.8 L80.4,61.2 L219.6,158.8" stroke="#E0B400" stroke-width="1.6"/><path d="M93.5,70.4 A16,16 0 0 1 80.4,77.2"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="69.7" y="170.2">A</text><text x="230.3" y="170.2">B</text><text x="199.0" y="29.1">F</text><text x="133.0" y="17.5">E</text><text x="69.7" y="57.8">D</text><text x="150" y="212" font-size="11">∠ADB = ∠AEB = ∠AFB</text></g></svg>
<figcaption>D, E and F are in the same segment, so they see AB at the same angle.</figcaption>
</figure>

This is special to circles. A point **inside** the circle sees AB at a larger angle, a point **outside** at a smaller one; only points **on** the arc see it at exactly that angle.

Now let AB be a diameter. The arc not containing D subtends a straight angle, 180°, at the centre. Half of 180° is 90°. This is a **[[corollary]]** (a result that follows at once from a theorem):

:::formula Angle in a semicircle
The angle in a **[[semicircle]]** is a right angle: if AB is a diameter and D is on the circle, then $\angle ADB=90^\circ$.
:::

<figure class="fig" id="semicircle-angle">
<svg viewBox="0 0 300 200" role="img" aria-label="Angle ADB in a semicircle is a right angle" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M65.0,100.0 A85,85 0 0 1 235.0,100.0" class="u" stroke-width="2"/><path d="M65.0,100.0 A85,85 0 0 0 235.0,100.0" stroke-dasharray="4 4" stroke-width="1"/><path d="M65.0,100.0 L235.0,100.0" stroke-width="2"/><path d="M65.0,100.0 L110.1,24.9 L235.0,100.0" stroke="#E0B400" stroke-width="2.2"/><path d="M105.5,32.6 L113.2,37.3 L117.8,29.5" stroke-width="1"/><circle cx="150" cy="100" r="2.5" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="53.0" y="104.0">A</text><text x="247.0" y="104.0">B</text><text x="104.0" y="17.5">D</text><text x="150" y="118">O</text><text x="150" y="140" font-size="10">diameter AB: 180° at O</text></g></svg>
<figcaption>Diameter AB subtends 180° at O, so 90° at D.</figcaption>
</figure>

So the hypotenuse of a right triangle is a diameter of its circumcircle.

```ng-video
id: watch-semicircle
title: Proof: Right triangles inscribed in circles | High School Math | Khan Academy
youtube: https://www.youtube.com/watch?v=b0U1NxbRU4w
channel: Khan Academy
note: Watch why a triangle drawn on a diameter always has a right angle. Then draw three such triangles on paper and measure each angle at the circle.
```

```ng-fill
id: same-segment-check
title: Quick check: angles from one arc
cols: Given | Find
row: ∠ACB = 38°, D in the same segment | [[∠ADB = 38°]]
row: AB a diameter, ∠CAB = 35° | [[∠ACB = 90°, so ∠CBA = 55°]]
row: ∠AOB = 150°, C on the major arc | [[∠ACB = 75°]]
```

**In one breath:** Angles in the same segment are equal, since each is half the same angle at the centre. A diameter subtends 180° at the centre, so the angle in a semicircle is 90°.

## When do four points lie on one circle?

Three non-collinear points always lie on one circle. Four points usually do not; when they do they are **[[concyclic]]**. Theorem 10 gives a test.

**Theorem 10.** If segment AB subtends equal angles at two points C and D on the **same side** of AB, then A, B, C, D are concyclic.

**Why.** Draw the circle through A, B, C (Theorem 1). Suppose D is not on it. If D is **outside**, AD cuts the circle at E; E is in the same segment as C, so ∠AEB = ∠ACB = ∠ADB. But ∠AEB is an exterior angle of △BED, so it is **bigger** than ∠ADB: a contradiction. If D is **inside**, extend AD to meet the circle at E; now ∠ADB is the exterior angle of △BDE and is bigger than ∠AEB = ∠ACB = ∠ADB: a contradiction again. So D is on the circle. This way of proving, assume the opposite and reach something impossible, is a **[[proof by contradiction]]**.

<figure class="fig" id="concyclic-proof">
<svg viewBox="0 0 340 205" role="img" aria-label="Left: D outside the circle through A, B, C; AD meets the circle at E. Right: D inside; AD extended meets the circle at E" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="85" cy="105" r="62" class="u" stroke-width="2"/><path d="M28.8,131.2 L141.2,131.2 M28.8,131.2 L63.8,46.7 L141.2,131.2"/><path d="M28.8,131.2 L134.3,25.7" stroke-dasharray="1 0"/><path d="M141.2,131.2 L134.3,25.7" stroke="#E0B400" stroke-width="2"/><path d="M141.2,131.2 L111.2,48.8" stroke-dasharray="4 3"/><circle cx="134.3" cy="25.7" r="2.5" fill="currentColor" stroke="none"/><circle cx="111.2" cy="48.8" r="2.5" fill="currentColor" stroke="none"/><circle cx="255" cy="105" r="62" class="u" stroke-width="2"/><path d="M198.8,131.2 L311.2,131.2 M198.8,131.2 L233.8,46.7 L311.2,131.2"/><path d="M198.8,131.2 L281.2,48.8" stroke-dasharray="1 0"/><path d="M311.2,131.2 L258.1,71.9" stroke="#E0B400" stroke-width="2"/><path d="M311.2,131.2 L281.2,48.8" stroke-dasharray="4 3"/><circle cx="258.1" cy="71.9" r="2.5" fill="currentColor" stroke="none"/><circle cx="281.2" cy="48.8" r="2.5" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="19.7" y="139.4">A</text><text x="150.3" y="139.4">B</text><text x="60.4" y="41.3">C</text><text x="99.2" y="50.8">E</text><text x="145.3" y="29.7">D</text><text x="189.7" y="139.4">A</text><text x="320.3" y="139.4">B</text><text x="230.4" y="41.3">C</text><text x="285.0" y="44.7">E</text><text x="248.10000000000002" y="83.9">D</text><text x="85" y="196" font-size="11">D outside</text><text x="255" y="196" font-size="11">D inside</text></g></svg>
<figcaption>If D were outside or inside, an exterior angle would have to equal an interior opposite angle: impossible.</figcaption>
</figure>

```ng-explain
id: why-d-on-circle
prompt: In three lines, explain why D cannot be outside the circle through A, B and C if ∠ADB = ∠ACB.
lines: 3
answer: If D were outside, AD would cut the circle at E, and ∠AEB = ∠ACB (same segment) = ∠ADB. But ∠AEB is an exterior angle of triangle BED, so it is greater than ∠ADB. Both cannot be true, so D is not outside.
```

**In one breath:** If a segment subtends equal angles at two points on the same side of it, all four points are concyclic. The proof assumes D is off the circle and reaches an impossible exterior angle.

## Cyclic quadrilaterals

A quadrilateral whose four corners lie on one circle is a **[[cyclic quadrilateral]]**.

```ng-figure
id: cyclic-quad
title: A cyclic quadrilateral
svg:
<svg viewBox="0 0 300 226" role="img" aria-label="Cyclic quadrilateral ABCD on a circle with centre O; side CD is extended beyond D to E" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="140" cy="108" r="82" class="u" stroke-width="2"/><path d="M82.0,50.0 L198.0,50.0 L214.3,142.7 L87.3,170.8 Z" stroke-width="2"/><path d="M87.3,170.8 L34.0,182.6" stroke-dasharray="5 4"/><path d="M98.0,50.0 A16,16 0 0 1 82.7,66.0"/><path d="M198.7,146.2 A16,16 0 0 1 211.5,126.9"/><path d="M73.6,173.8 A14,14 0 0 1 86.7,156.8" stroke="#E0B400" stroke-width="2.5"/><circle cx="140" cy="108" r="2.5" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="72.8" y="44.8">A</text><text x="207.2" y="44.8">B</text><text x="226.1" y="152.1">C</text><text x="78.9" y="184.8">D</text><text x="30.0" y="196.6">E</text><text x="152" y="124">O</text></g></svg>
caption: ∠A + ∠C = 180° and ∠B + ∠D = 180°; the exterior angle at D equals ∠B.
part: 92.9, 60.9 | Angle A | Half the reflex angle BOD.
part: 200, 136.2 | Angle C | Half the ordinary angle BOD; with A, half of 360°.
part: 75.6, 149 | Exterior angle at D | Equals ∠B, the interior opposite angle.
```

**Theorem 11.** Opposite angles of a cyclic quadrilateral add up to 180°. **Proof.** ∠BAD stands on arc BCD, so it is half the angle that arc makes at O, the reflex angle BOD. ∠BCD stands on arc BAD, so it is half the ordinary angle BOD. The two central angles fill the full turn: ∠BAD + ∠BCD = ½ × 360° = 180°. The same holds for ∠B + ∠D.

:::formula Opposite angles of a cyclic quadrilateral
$$\angle A+\angle C=180^\circ$$
$$\angle B+\angle D=180^\circ$$
:::

**Theorem 12 (converse).** If a pair of opposite angles of a quadrilateral add to 180°, it is cyclic. (Proof by contradiction, as in Theorem 10: if C were off the circle through A, B, D, an exterior angle would equal an interior opposite one.)

Two quick uses:

- **Exterior angle.** Extend CD to E. ∠ADE = 180° − ∠ADC = ∠ABC. The exterior angle of a cyclic quadrilateral equals the **interior opposite angle**.
- **Can it be drawn?** Angles 75°, 120°, 105°, 60° in order: 75 + 105 = 180 and 120 + 60 = 180, so yes. Angles 80°, 95°, 90°, 95°: 80 + 90 = 170, so no.

:::tip Opposite, not next to each other
The 180° rule is for **opposite** angles (A with C, B with D). Neighbouring angles of a cyclic quadrilateral need not add to 180°; that is a parallelogram fact.
:::

```ng-mnemonic
id: opposites-180
title: Cyclic quadrilateral angles
trick: **Across the circle, a straight line's worth.**
meaning: Opposite angles of a cyclic quadrilateral add to 180°, the angle on a straight line.
meaning: So the exterior angle equals the interior opposite angle.
prompt: What do opposite angles of a cyclic quadrilateral add up to?
```

```ng-video
id: watch-cyclic-quad
title: Inscribed quadrilaterals proof | Mathematics II | High School Math | Khan Academy
youtube: https://www.youtube.com/watch?v=LGnL17ESs3Q
channel: Khan Academy
note: After watching, draw a cyclic quadrilateral, join two vertices to the centre and write why the opposite angles add to 180°.
```

```ng-numerical
id: cyclic-x
title: Opposite angles with an unknown
question: PQRS is a cyclic quadrilateral with ∠P = (2x + {{a}})° and ∠R = (3x − {{b}})°. Find x.
var: a | 10 | 30 | 5
var: b | 5 | 20 | 5
answer: (180 - a + b)/5
unit:
dp: 0
tol: 1
step: $\angle P+\angle R=180^\circ$: $5x+{{a}}-{{b}}=180$
step: $x=$ **{{(180-a+b)/5:0}}**
```

**In one breath:** Opposite angles of a cyclic quadrilateral add to 180°, and a quadrilateral whose opposite angles add to 180° is cyclic. So an exterior angle equals the interior opposite angle.

## Going further (enrichment, not assessed)

The book's starred questions stretch these ideas; they are not for the exam, but try them on paper:

- **Hexagon in a circle:** a regular hexagon in a circle of radius $r$ has sides $r$ (six equilateral triangles) and each side is $\tfrac{\sqrt3}{2}r$ from the centre.
- **Only rectangles:** a parallelogram has equal opposite angles; in a circle they must also add to 180°, so each is 90°. The only cyclic parallelograms are rectangles, and their diagonals (diameters) cross at the centre.
- **Midpoints of equal chords** lie on a smaller circle with the same centre.

```ng-explain
id: explain-semicircle
prompt: In three lines, explain to a friend why every angle in a semicircle is 90°.
lines: 3
```

**In one breath:** Starred ideas (the hexagon, cyclic parallelograms, the shortest chord through a point) all come from the same few facts: radii are equal, the perpendicular from the centre bisects a chord, and the centre sees double.
