# Activities · Vectors, space and chance

Three dimensions are hard to see on flat paper. Nails, wooden blocks and two pieces of wire make them easy. Each of the first four activities ends with a number you **measure** and a number you **calculate**, and the pleasure is in watching them agree. The last one needs only a pencil and a grid of 36 squares.

:::tip You need from earlier
- **[[Dot product|dot-product]] and [[cross product|cross-product]]:** Ch 10.
- **Coordinates in space:** Class 11.
- **[[Shortest distance|shortest-distance]] between [[skew lines|skew-lines]]:** Ch 11.
- **[[Conditional probability|conditional-probability]]:** Ch 13.
:::

## Two parallelograms make one

**Aim (Activity 20).** To verify geometrically that $\vec c\times(\vec a+\vec b)=\vec c\times\vec a+\vec c\times\vec b$.

The [[magnitude]] of a cross product is the [[area]] of a [[parallelogram]]. So the claim is about areas, and you can check it with a ruler.

On graph paper draw OA = 8 cm along the x-axis: this is $\vec c$. From O go 3 right and 4 up to B: this is $\vec a$. From B go 4 right and 3 up to C: this is $\vec b$. Then OC is $\vec a+\vec b$. Complete the parallelograms.

```ng-figure
id: sp-distrib
title: Heights that add
svg:
<svg viewBox="0 0 356 220" role="img" aria-label="Two parallelograms on the same base whose heights add up" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M30,196H190L250,116H90Z" class="uf" fill-opacity="0.2" stroke="none"/><path d="M90,116H250L330,56H170Z" fill="#E0B400" fill-opacity="0.32" stroke="none"/><path d="M90,116L250,116"/><path d="M190,196L250,116"/><path d="M250,116L330,56"/><path d="M170,56L330,56"/><path d="M190,196L330,56" stroke-dasharray="4 4" stroke-width="1.1"/><path d="M30,196L190,196" stroke-width="2.6"/><path d="M181.8,192.3L190.0,196.0L181.8,199.7" stroke-width="2.6"/><path d="M30,196L90,116" class="u" stroke-width="2.4"/><path d="M82.1,120.4L90.0,116.0L88.0,124.8" class="u" stroke-width="2.4"/><path d="M90,116L170,56" stroke="#E0B400" stroke-width="3"/><path d="M161.2,58.0L170.0,56.0L165.6,63.9" stroke="#E0B400" stroke-width="3"/><path d="M30,196L170,56" stroke-width="2.6"/><path d="M161.6,59.2L170.0,56.0L166.8,64.4" stroke-width="2.6"/><path d="M170,56L170,196" stroke-dasharray="4 4" stroke-width="1.1"/><path d="M90,116L90,196" stroke-dasharray="4 4" stroke-width="1.1"/><text x="20" y="200" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">O</text><text x="190" y="212" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">A</text><text x="80" y="112" text-anchor="end" font-size="12.5" fill="currentColor" stroke="none">B</text><text x="166" y="48" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">C</text><text x="338" y="50" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">P</text><text x="262" y="124" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">Q</text><text x="90" y="212" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">M</text><text x="170" y="212" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">L</text><text x="180" y="132" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">N</text></svg>
caption: Tinted: c × a. Gold: c × b. The dashed outline OAPC is c × (a + b).
part: 130, 158 | First parallelogram | Base 8, height BM = 4: area 32.
part: 252, 86 | Second parallelogram | Base 8, height NC = 3: area 24.
part: 170, 84 | Full height | CL = CN + NL = 3 + 4 = 7.
```

```ng-draw
id: draw-sp-distrib
title: Draw the three parallelograms
svg: ref: notes#sp-distrib
time: 7
```

All three have the **same base** OA. Only the heights differ, and the heights simply add: 4 + 3 = 7. So the areas add: 32 + 24 = 56.

Areas are only sizes. What about directions? $\vec a$, $\vec b$ and $\vec c$ all lie on the paper, and turning from $\vec c$ towards each of the others is anticlockwise. So all three products point straight out of the page, and equal sizes make equal [[vectors|vector]].

```ng-numerical
id: sp-distrib-num
title: Check the areas
question: OA = {{c}} cm. The heights of the two parallelograms on this base are {{p}} cm and {{q}} cm. Find |c × (a + b)|.
var: c | 5 | 10 | 1
var: p | 2 | 5 | 1
var: q | 1 | 4 | 1
answer: c*(p+q)
unit: cm²
dp: 0
tol: 0.5
step: Same base, and the heights add: ${{p}}+{{q}}={{p+q}}$ cm
step: ${{c}}\times{{p+q}}=$ **{{c*(p+q)}} cm²** (that is {{c*p}} + {{c*q}})
```

**In one breath:** One base, two heights that add, so the two areas add up to the third.

## The right angle in a semicircle

**Aim (Activity 21).** To verify by vectors that the angle in a [[semicircle]] is a right angle.

Draw a circle with centre O and [[radius]] 5 cm (or 10 cm). Mark the [[diameter]] AB and a point P on the [[arc]]. Join AP, BP and OP, and paste small arrow heads so that they become vectors. Measure angle APB. Repeat for two more points.

```ng-figure
id: sp-semi
title: Always 90°
svg:
<svg viewBox="0 0 300 162" role="img" aria-label="Semicircle on AB with P on the arc; AP and BP meet at a right angle" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M40,136A110,110 0 0 1 260,136Z"/><path d="M40,136L216,48" class="u" stroke-width="2.4"/><path d="M207.0,48.4L216.0,48.0L210.3,55.0" class="u" stroke-width="2.4"/><path d="M260,136L216,48" class="u" stroke-width="2.4"/><path d="M216.4,57.0L216.0,48.0L223.0,53.7" class="u" stroke-width="2.4"/><path d="M150,136L216,48" stroke-width="2.6"/><path d="M208.1,52.4L216.0,48.0L214.0,56.8" stroke-width="2.6"/><path d="M205.3,53.4L210.6,64.1L221.4,58.7" stroke="#E0B400" stroke-width="2.4"/><circle cx="150" cy="136" r="3.2" fill="currentColor" stroke="none"/><text x="34" y="152" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">A</text><text x="266" y="152" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">B</text><text x="150" y="154" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">O</text><text x="222" y="38" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">P</text><path d="M40,136L62,70" stroke-dasharray="4 4" stroke-width="1.1"/><path d="M260,136L62,70" stroke-dasharray="4 4" stroke-width="1.1"/><circle cx="62" cy="70" r="3.2" fill="currentColor" stroke="none"/><text x="54" y="64" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">Q</text></svg>
caption: P is at (3, 4) if O is the origin and the radius is 5. Q is a second trial.
part: 128, 92 | AP | From A(−5, 0) to P: the vector (8, 4).
part: 240, 96 | BP | From B(5, 0) to P: the vector (−2, 4).
part: 176, 104 | OP | A radius: length 5, like OA and OB.
```

```ng-draw
id: draw-sp-semi
title: Draw the semicircle with its vectors
svg: ref: notes#sp-semi
time: 4
```

```ng-fill
id: sp-semi-table
title: Three points, one answer
cols: Point | AP and BP | AP · BP
row: P (3, 4) | (8, 4) and (−2, 4) | [[−16 + 16 = 0]]
row: Q (−4, 3) | (1, 3) and (−9, 3) | [[−9 + 9 = 0]]
row: top (0, 5) | [[(5, 5) and (−5, 5)]] | −25 + 25 = 0
```

A protractor shows "about 90°". The [[dot product|dot-product]] shows **exactly** 90°, and for every point at once:

```ng-derive
id: sp-semi-proof
title: The proof in vectors
prompt: Let OB = a and OP = p, so OA = −a, with |a| = |p| = r. Show that AP is perpendicular to BP.
time: 5
check: AP = OP − OA = p + a | 1
check: BP = OP − OB = p − a | 1
check: AP · BP = (p + a) · (p − a) = p² − a² | 1
check: This is r² − r² = 0, and neither vector is zero, so the angle is 90° | 1
```

```ng-numerical
id: sp-semi-num
title: Find the third side
question: AB is a diameter of {{d}} cm and AP = {{0.6*d:1}} cm, with P on the circle. Find BP.
var: d | 10 | 30 | 5
answer: 0.8*d
unit: cm
dp: 1
tol: 1
step: The angle at P is 90°, so $AP^2+BP^2=AB^2$
step: $BP=\sqrt{ {{d}}^2-{{0.6*d:1}}^2 }=$ **{{0.8*d:1}} cm**
```

**In one breath:** AP is p + a and BP is p − a; their dot product is r² − r² = 0.

## Points on the tips of nails

**Aim (Activity 22).** To locate points in space, to measure the distance between two of them, and to verify it with the distance formula.

Paste squared paper on a board and draw the x- and y-axes. A nail at (4, 2) that stands 4 cm high has its tip at the point (4, 2, 4). The board is the xy-plane, and the height is z.

```ng-figure
id: sp-nails
title: The tip is the point
svg:
<svg viewBox="0 0 330 226" role="img" aria-label="Three nails of different heights on a squared board; the line between two tips is AB" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M70,176L286,176" stroke-width="1.1"/><path d="M280.5,173.6L286.0,176.0L280.5,178.4" stroke-width="1.1"/><path d="M115,216L205,136" stroke-width="1.1"/><path d="M199.3,137.8L205.0,136.0L202.5,141.5" stroke-width="1.1"/><path d="M160,176L160,56" stroke-width="1.1"/><path d="M157.6,61.5L160.0,56.0L162.4,61.5" stroke-width="1.1"/><path d="M115,184L115,144" stroke-width="2.6"/><circle cx="115" cy="144" r="3.4" fill="currentColor" stroke="none"/><path d="M250,160L250,80" stroke-width="2.6"/><circle cx="250" cy="80" r="3.4" fill="currentColor" stroke="none"/><path d="M205,200L205,180" stroke-width="2.6"/><circle cx="205" cy="180" r="3.4" fill="currentColor" stroke="none"/><path d="M115,184L250,160" stroke-dasharray="4 4" stroke-width="1.1"/><path d="M115,144L250,120" stroke-dasharray="4 4" stroke-width="1.1"/><path d="M115,144L250,80" stroke="#E0B400" stroke-width="3"/><text x="107" y="140" text-anchor="end" font-size="12.5" fill="currentColor" stroke="none">A (−2, −1, 2)</text><text x="250" y="58" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">B (4, 2, 4)</text><text x="215" y="194" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">C (4, −3, 1)</text><text x="300" y="180" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">X</text><text x="216" y="130" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">Y</text><text x="160" y="48" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">Z</text></svg>
caption: Gold is the distance AB. The two dashed lines are the steps of the calculation.
part: 250, 142 | Nail of 4 cm | Its foot is at (4, 2) and its tip is B.
part: 184, 172 | Shadow of AB on the board | From (−2, −1) to (4, 2): length √45.
part: 182, 112 | The line AB | Measure it with a ruler or a thread.
```

```ng-draw
id: draw-sp-nails
title: Draw the nails and the line AB
svg: ref: notes#sp-nails
time: 5
```

The distance formula is Pythagoras used **twice**. On the board, from foot to foot:

$$\sqrt{6^2+3^2}=\sqrt{45}$$

Then up by the difference in height, 4 − 2 = 2:

$$AB=\sqrt{45+2^2}=\sqrt{49}=7\text{ cm}$$

```ng-fill
id: sp-nails-table
title: Measured and calculated
cols: Pair | Differences | Distance (cm)
row: A, B | 6, 3, 2 | [[7.00]]
row: A, C | [[6, −2, −1]] | √41 = 6.40
row: B, C | 0, −5, −3 | [[√34 = 5.83]]
```

Measure with a stretched thread, then lay the thread on a ruler. A reading within 1 or 2 mm is good. Nails lean, and that is the main error: write it down.

```ng-numerical
id: sp-nails-num
title: From tip to tip
question: Two nails stand {{u}} cm apart along x and {{v}} cm apart along y. Their heights differ by {{w}} cm. How far apart are the tips?
var: u | 3 | 9 | 1
var: v | 2 | 8 | 1
var: w | 1 | 5 | 1
answer: sqrt(u^2+v^2+w^2)
unit: cm
dp: 2
tol: 1
step: On the board: $\sqrt{ {{u}}^2+{{v}}^2 }={{sqrt(u^2+v^2):2}}$ cm
step: Then the height: $\sqrt{ {{u^2+v^2}}+{{w^2}} }=$ **{{sqrt(u^2+v^2+w^2):2}} cm**
```

```ng-video
id: video-distance-3d
title: Distance between two points in space
youtube: https://www.youtube.com/watch?v=p4y34xphISA
channel: Khan Academy India - English
note: Then find AC on your own board with the same two right triangles.
```

**In one breath:** Go along the board, then up: two right triangles give the distance in space.

## Two wires that never meet

**Aim (Activity 26).** To measure the shortest distance between two skew lines and to verify it by calculation.

On the squared board fix wire **PQ** flat, from P(1, 3, 0) to Q(9, 3, 0). Glue two blocks, one 1 cm high at (5, 1) and one 4 cm high at (5, 5). Stretch wire **RS** over their tops, from R(5, 1, 1) to S(5, 5, 4). The wires are not [[parallel]] and never touch.

```ng-figure
id: sp-skew
title: The board with two wires
svg:
<svg viewBox="0 0 320 236" role="img" aria-label="A wire lying on a board and a second wire sloping above it" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M20,218L240,218L300,164L80,164Z"/><path d="M140,209L140,185" stroke-width="2.6"/><path d="M180,173L180,77" stroke-width="2.6"/><path d="M72,191L248,191" class="u" stroke-width="2.4"/><path d="M140,185L180,77" class="u" stroke-width="2.4"/><path d="M160,191L148,163.4" stroke="#E0B400" stroke-width="3"/><circle cx="72" cy="191" r="3.2" fill="currentColor" stroke="none"/><circle cx="248" cy="191" r="3.2" fill="currentColor" stroke="none"/><circle cx="140" cy="185" r="3.2" fill="currentColor" stroke="none"/><circle cx="180" cy="77" r="3.2" fill="currentColor" stroke="none"/><text x="76" y="180" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">P</text><text x="248" y="180" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">Q</text><text x="130" y="184" text-anchor="end" font-size="12.5" fill="currentColor" stroke="none">R</text><text x="190" y="74" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">S</text></svg>
caption: PQ lies on the board. RS climbs above it. Gold is the shortest join.
part: 224, 191 | Wire PQ | Flat on the board, height 0.
part: 172, 98 | Wire RS | From height 1 cm to height 4 cm.
part: 124, 148 | Shortest join | At 90° to both wires.
```

```ng-draw
id: draw-sp-skew
title: Draw the two wires
svg: ref: notes#sp-skew
time: 6
```

Slide a set square along PQ until its other edge touches RS **and** makes a right angle with RS too. Measure: you should get about 2 cm.

:::tip Straight up is not the shortest
Where RS passes over PQ it is 2.5 cm above it. Most students measure that. The shortest join leans, because it has to be [[perpendicular]] to **both** wires, and it is only 2 cm.
:::

Bring your eye to the end of PQ and look along it. The wire PQ shrinks to a point, and the space problem becomes a flat one: the distance from a point to a line.

```ng-figure
id: sp-side
title: Look along PQ
svg:
<svg viewBox="0 0 270 226" role="img" aria-label="Looking along the lower wire: it is a point, and the upper wire is a slope of 3 in 4" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M30,192L250,192" stroke-width="1.1"/><path d="M76,192L76,156" stroke-width="2.6"/><path d="M220,192L220,48" stroke-width="2.6"/><path d="M76,156L220,48" class="u" stroke-width="2.4"/><path d="M148,192L148,102" stroke-dasharray="4 4" stroke-width="1.1"/><path d="M148,192L104.8,134.4" stroke="#E0B400" stroke-width="3"/><circle cx="148" cy="192" r="5.5" class="uf" stroke="none"/><circle cx="76" cy="156" r="3.2" fill="currentColor" stroke="none"/><circle cx="220" cy="48" r="3.2" fill="currentColor" stroke="none"/><circle cx="104.8" cy="134.4" r="3.2" fill="currentColor" stroke="none"/><text x="64" y="152" text-anchor="end" font-size="12.5" fill="currentColor" stroke="none">R</text><text x="228" y="46" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">S</text><text x="148" y="212" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">PQ, end on</text><text x="232" y="128" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">4</text><text x="64" y="180" text-anchor="end" font-size="12.5" fill="currentColor" stroke="none">1</text></svg>
caption: RS rises 3 for every 4 across, so the small triangle is 3-4-5 in shape.
part: 126, 163 | Shortest distance | 2 cm, at 90° to RS.
part: 148, 128 | Vertical gap | 2.5 cm, longer.
part: 196, 74 | RS in side view | Its slope is ¾.
```

```ng-draw
id: draw-sp-side
title: Draw the side view
svg: ref: notes#sp-side
time: 4
```

:::skeleton The calculation for your file
**PQ:** $\vec r=\hat i+3\hat j+\lambda\,(8\hat i)$<br>
**RS:** $\vec r=5\hat i+\hat j+\hat k+\mu\,(4\hat j+3\hat k)$ (1)

Take $\vec b_1=\hat i$ and $\vec b_2=4\hat j+3\hat k$.<br>
$\vec b_1\times\vec b_2=-3\hat j+4\hat k$, size 5 (1)

$\vec a_2-\vec a_1=4\hat i-2\hat j+\hat k$ (1)

$d=\dfrac{\lvert(-2)(-3)+(1)(4)\rvert}{5}=\dfrac{10}{5}$ (1)

**Shortest distance = 2 cm** (1)
:::

```ng-numerical
id: sp-skew-num
title: Move the lower wire
question: Keep the directions: PQ along x, and RS rising 3 cm for every 4 cm of y. R is {{q}} cm above the board and PQ lies on the board {{p}} cm beyond R in the y direction. Find the shortest distance.
var: p | 1 | 6 | 1
var: q | 1 | 4 | 1
answer: (3*p+4*q)/5
unit: cm
dp: 1
tol: 1
step: $\vec b_1\times\vec b_2=-3\hat j+4\hat k$, size 5
step: Along y the step from PQ to R is −{{p}}, along z it is {{q}}.
step: $d=\dfrac{3\times{{p}}+4\times{{q}} }{5}=$ **{{(3*p+4*q)/5:1}} cm**
```

**In one breath:** The shortest join is perpendicular to both wires; look along one wire and you can see it.

## Thirty-six squares and a condition

**Aim (Activity 27).** To explain how to find the conditional [[probability]] of A when B has already happened, with a pair of dice.

Draw a 6 × 6 grid of 1 cm squares. Columns are the first die and rows are the second. The grid is the whole [[sample space|sample-space]].

Let **B** = "at least one die shows 4" and **A** = "the sum is 9 or more". Shade B. Put a dot in every square of A.

```ng-figure
id: sp-dice
title: Shade first, then count dots
svg:
<svg viewBox="0 0 250 222" role="img" aria-label="Six by six grid of dice results; the row and column of 4 are shaded and sums of 9 or more are dotted" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="44" y="30" width="28" height="28" stroke-width="1"/><rect x="44" y="58" width="28" height="28" stroke-width="1"/><rect x="44" y="86" width="28" height="28" stroke-width="1"/><rect x="44" y="114" width="28" height="28" stroke-width="1" fill="#E0B400" fill-opacity="0.4"/><rect x="44" y="142" width="28" height="28" stroke-width="1"/><rect x="44" y="170" width="28" height="28" stroke-width="1"/><rect x="72" y="30" width="28" height="28" stroke-width="1"/><rect x="72" y="58" width="28" height="28" stroke-width="1"/><rect x="72" y="86" width="28" height="28" stroke-width="1"/><rect x="72" y="114" width="28" height="28" stroke-width="1" fill="#E0B400" fill-opacity="0.4"/><rect x="72" y="142" width="28" height="28" stroke-width="1"/><rect x="72" y="170" width="28" height="28" stroke-width="1"/><rect x="100" y="30" width="28" height="28" stroke-width="1"/><rect x="100" y="58" width="28" height="28" stroke-width="1"/><rect x="100" y="86" width="28" height="28" stroke-width="1"/><rect x="100" y="114" width="28" height="28" stroke-width="1" fill="#E0B400" fill-opacity="0.4"/><rect x="100" y="142" width="28" height="28" stroke-width="1"/><rect x="100" y="170" width="28" height="28" stroke-width="1"/><circle cx="114" cy="184" r="4.2" class="uf" stroke="none"/><rect x="128" y="30" width="28" height="28" stroke-width="1" fill="#E0B400" fill-opacity="0.4"/><rect x="128" y="58" width="28" height="28" stroke-width="1" fill="#E0B400" fill-opacity="0.4"/><rect x="128" y="86" width="28" height="28" stroke-width="1" fill="#E0B400" fill-opacity="0.4"/><rect x="128" y="114" width="28" height="28" stroke-width="1" fill="#E0B400" fill-opacity="0.4"/><rect x="128" y="142" width="28" height="28" stroke-width="1" fill="#E0B400" fill-opacity="0.4"/><circle cx="142" cy="156" r="4.2" class="uf" stroke="none"/><rect x="128" y="170" width="28" height="28" stroke-width="1" fill="#E0B400" fill-opacity="0.4"/><circle cx="142" cy="184" r="4.2" class="uf" stroke="none"/><rect x="156" y="30" width="28" height="28" stroke-width="1"/><rect x="156" y="58" width="28" height="28" stroke-width="1"/><rect x="156" y="86" width="28" height="28" stroke-width="1"/><rect x="156" y="114" width="28" height="28" stroke-width="1" fill="#E0B400" fill-opacity="0.4"/><circle cx="170" cy="128" r="4.2" class="uf" stroke="none"/><rect x="156" y="142" width="28" height="28" stroke-width="1"/><circle cx="170" cy="156" r="4.2" class="uf" stroke="none"/><rect x="156" y="170" width="28" height="28" stroke-width="1"/><circle cx="170" cy="184" r="4.2" class="uf" stroke="none"/><rect x="184" y="30" width="28" height="28" stroke-width="1"/><rect x="184" y="58" width="28" height="28" stroke-width="1"/><rect x="184" y="86" width="28" height="28" stroke-width="1"/><circle cx="198" cy="100" r="4.2" class="uf" stroke="none"/><rect x="184" y="114" width="28" height="28" stroke-width="1" fill="#E0B400" fill-opacity="0.4"/><circle cx="198" cy="128" r="4.2" class="uf" stroke="none"/><rect x="184" y="142" width="28" height="28" stroke-width="1"/><circle cx="198" cy="156" r="4.2" class="uf" stroke="none"/><rect x="184" y="170" width="28" height="28" stroke-width="1"/><circle cx="198" cy="184" r="4.2" class="uf" stroke="none"/><text x="58" y="22" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">1</text><text x="32" y="48" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">1</text><text x="86" y="22" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">2</text><text x="32" y="76" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">2</text><text x="114" y="22" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">3</text><text x="32" y="104" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">3</text><text x="142" y="22" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">4</text><text x="32" y="132" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">4</text><text x="170" y="22" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">5</text><text x="32" y="160" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">5</text><text x="198" y="22" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">6</text><text x="32" y="188" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">6</text><text x="128" y="216" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">36 equal squares</text></svg>
caption: Gold: at least one 4. Dots: sum 9 or more. Columns give the first die, rows the second.
part: 142, 44 | A gold square | (4, 1): in B but not in A.
part: 170, 128 | Gold with a dot | (5, 4): in both, so in A ∩ B.
part: 198, 184 | A dot outside the gold | (6, 6): once B is known, it no longer counts.
```

```ng-draw
id: draw-sp-dice
title: Shade and dot your own grid
svg: ref: notes#sp-dice
time: 5
```

"B has happened" means: **cut away everything that is not gold.** Eleven squares are left. Four of them have dots. So $P(A\mid B)=\dfrac{4}{11}$.

```ng-fill
id: sp-dice-table
title: Count for the file
cols: Quantity | Value
row: n(A) | [[10]]
row: n(B) | [[11]]
row: n(A ∩ B) | [[4]]
row: P(A), nothing known | 10/36 = 0.28
row: P(A given B) | [[4/11 = 0.36]]
```

Knowing B raised the chance of A from 0.28 to 0.36: a 4 is a fairly large number, so a large sum becomes likelier. The formula gives the same answer, $\dfrac{4/36}{11/36}$, because the 36 cancels.

:::tip Eleven, not twelve
One row and one column have 6 + 6 squares, but (4, 4) is in both. Count it once.
:::

```ng-numerical
id: sp-dice-num
title: Double, if one is known
question: Two fair spinners are numbered 1 to {{n}}. At least one of them shows 1. What is the probability that both show 1?
var: n | 4 | 10 | 1
answer: 1/(2*n-1)
dp: 3
tol: 2
step: Squares with at least one 1: ${{n}}+{{n}}-1={{2*n-1}}$
step: Only one of them is (1, 1): $1\div{{2*n-1}}=$ **{{1/(2*n-1):3}}**
```

```ng-mnemonic
id: sp-kaato
title: What does "given B" do?
trick: **Given B? Baaki sab band.**
meaning: Close everything outside B. The squares of B are the new sample space.
prompt: What is the new sample space in P(A | B)?
```

```ng-mnemonic
id: sp-dono
title: The shortest join of two skew lines
trick: **Dono se nabbe**
meaning: It makes 90° with both lines, not with the table.
prompt: What angle does the shortest join make with each skew line?
```

**In one breath:** Shade B, throw the rest away, and count the dots that are left.
