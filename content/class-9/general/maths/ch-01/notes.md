# Ch 1 · Orienting Yourself: The Use of Coordinates

Two numbers are enough to say exactly where anything sits on a flat surface: a chair in a room, a shop in a city, a dot on your phone's screen. This chapter builds that idea from scratch: two [[axes|axis]], an [[origin]], four [[quadrants|quadrant]], and then the one formula that turns two points into the distance between them. It is the start of coordinate geometry, where shapes become numbers and numbers become shapes.

:::tip You need from earlier
- **The number line** (Class 6–7, integers): numbers to the right of 0 are positive, to the left negative.
- **Negative numbers:** subtracting a negative, $4-(-3)=7$.
- **The Baudhāyana–Pythagoras theorem** (Class 8): in a right triangle, $\text{hypotenuse}^2$ = sum of the squares of the other two sides.
- **Square roots** (Class 8): $\sqrt{25}=5$, and $\sqrt{29}$ lies between 5 and 6.
:::

**Where this goes next:** Class 10 Chapter 7, *Coordinate Geometry*, adds the section formula and the midpoint formula on top of everything here.

## Grids before graphs: where coordinates came from

A **system of [[coordinates|coordinate]]** is a framework of lines, like the squares of a [[grid]] on graph paper, that lets us describe a position with numbers. The idea is very old, and much of its story runs through India.

<aside class="discovery"><span class="discovery__kicker">Discovery · Mohenjo-daro, c. 2500 BCE</span><b class="discovery__title">A city laid out on a grid</b><p>The planners of the Harappan (Sindhu-Sarasvatī) cities laid their main streets in straight lines running roughly north–south and east–west, crossing at right angles. Finding a house meant counting blocks along one direction and then along the other.</p><p class="discovery__why"><b>Why it matters here:</b> "So many blocks east, so many blocks north" is exactly what a pair of coordinates says.</p></aside>

Later, astronomers needed to fix places on the round Earth. Indian astronomical texts measured [[longitude]] from a [[meridian]] (a north–south line) passing through Ujjayinī, today's Ujjain. Ptolemy of Alexandria (about 150 CE) listed the [[latitude]] and longitude of thousands of places. Āryabhaṭa (499 CE) replaced the old Greek chords with sines, which made such calculations much easier.

<aside class="discovery"><span class="discovery__kicker">Discovery · India, 628 CE</span><b class="discovery__title">Zero and negatives become numbers</b><p>In his <i>Brāhmasphuṭasiddhānta</i>, Brahmagupta wrote down rules for calculating with zero and with negative numbers, which he described as debts against fortunes: a debt minus zero is a debt, a debt times a debt is a fortune.</p><p class="discovery__why"><b>Why it matters here:</b> the origin of a graph is zero, and the left and lower halves of every axis are negative numbers. Without them, a graph could show only one corner of the plane.</p></aside>

The ideas travelled west through Arabic scholars such as Al-Bīrūnī (about 1000 CE), who used Indian methods to work out the positions of cities across Asia. Then, in France, Pierre de Fermat and René Descartes saw that algebra and geometry could be joined.

<aside class="discovery"><span class="discovery__kicker">Discovery · Leiden, 1637</span><b class="discovery__title">Descartes joins algebra to geometry</b><p>Descartes published <i>La Géométrie</i> as an appendix to his <i>Discourse on the Method</i>. It showed that a point can be named by two distances from two fixed lines, so that a curve becomes an equation and an equation becomes a curve. Fermat had reached the same idea a little earlier but did not publish it.</p><p class="discovery__why"><b>Why it matters here:</b> the plane you will draw in this chapter is called the <b>Cartesian plane</b> after him.</p></aside>

```ng-fill
id: history-check
title: Who added what?
cols: Idea | Where it came from
row: Streets in a grid, counted in blocks | [[Harappan cities]]
row: Rules for zero and negative numbers | [[Brahmagupta, 628 CE]]
row: A point named by two distances from two lines | [[Descartes (and Fermat), 1637]]
```

**In one breath:** Coordinates grew from city grids, star maps and the idea of negative numbers. Descartes turned them into a tool that joins algebra and geometry.

## A map you can feel: a room on a grid

The book opens with a lovely idea: a student who cannot see is moving into a new room, and his sister builds a **touch map** of it. She takes a board ruled in squares, pushes pins in at the corners of the bed, the wardrobe and the door, and joins the pins with thick wool. Running his fingers along the wool, he learns where everything is before he walks in.

A map like this needs three things:

1. a **[[scale]]**, such as 1 cm on the board for 1 foot of floor;
2. a **starting corner**, from which everything is counted;
3. **two directions** at right angles: along one wall, and along the other.

Here is a room drawn that way, 14 ft by 11 ft, with the bottom-left corner as the start. Each small square is 1 ft.

```ng-figure
id: room-plan
title: A room on a grid
svg:
<svg viewBox="0 0 350 292" role="img" aria-label="Floor plan of a 14 by 11 foot room on a one-foot grid with a wardrobe, a study table, a bed and a door" fill="none" stroke="currentColor" stroke-width="1.5"><g stroke-width="0.3" opacity="0.6"><path d="M70,30 V250 M90,30 V250 M110,30 V250 M130,30 V250 M150,30 V250 M170,30 V250 M190,30 V250 M210,30 V250 M230,30 V250 M250,30 V250 M270,30 V250 M290,30 V250 M310,30 V250"/><path d="M50,50 H330 M50,70 H330 M50,90 H330 M50,110 H330 M50,130 H330 M50,150 H330 M50,170 H330 M50,190 H330 M50,210 H330 M50,230 H330"/></g><path d="M250,250 H50 V30 H330 V250 H310" stroke-width="2.5"/><rect x="90" y="210" width="80" height="40" class="u"/><rect x="70" y="90" width="60" height="40" class="u"/><rect x="210" y="30" width="120" height="80" class="u"/><path d="M310,250 V190" stroke-width="2"/><path d="M250,250 A60,60 0 0 1 310,190" stroke-dasharray="4 3" stroke-width="1"/><path d="M250,250 H310" stroke="#E0B400" stroke-width="3"/><g fill="currentColor" stroke="none" font-size="11"><text x="130" y="244" text-anchor="middle" font-size="10">Wardrobe</text><text x="100" y="116" text-anchor="middle">Table</text><text x="270" y="74" text-anchor="middle">Bed</text><text x="262" y="272" text-anchor="middle">Door</text><text x="44" y="280" text-anchor="end">O(0, 0)</text><text x="340" y="280" text-anchor="end">A(14, 0)</text><text x="44" y="22" text-anchor="end">C(0, 11)</text><text x="340" y="22" text-anchor="end">B(14, 11)</text><text x="190" y="288" text-anchor="middle">x-axis (bottom wall)</text><text x="16" y="150" text-anchor="middle" transform="rotate(-90 16 150)">y-axis (left wall)</text></g></svg>
caption: Bottom-left corner O is the start; each square is 1 ft. The door runs from (10, 0) to (13, 0).
part: 95, 214 | Wardrobe | Corners (2, 0), (6, 0), (6, 2), (2, 2): 4 ft by 2 ft.
part: 130, 90 | Table foot (4, 8) | 4 ft from the left wall, 8 ft from the bottom wall.
part: 215, 105 | Bed corner (8, 7) | The bed runs from x = 8 to 14 and y = 7 to 11.
part: 310, 215 | Door leaf | Hinged at (13, 0); it swings into the room.
```

Read any corner by asking two questions in order: *how far from the left wall?* then *how far from the bottom wall?* The table foot nearest the bed is 4 ft from the left wall and 8 ft up, so we write it **(4, 8)**.

Why can't this map show the window? Because it is a map of the **floor**. It has only two directions, along and across. A window's height above the floor is a third direction, which a flat floor plan has no room for.

```ng-fill
id: room-check
title: Read the room plan
cols: Question | Answer
row: Width of the door, from (10, 0) to (13, 0) | [[3 ft]]
row: Length of the wardrobe along the wall | [[4 ft]]
row: Fourth foot of the table, if three are (1, 6), (4, 6), (4, 8) | [[(1, 8)]]
```

**In one breath:** A floor plan needs a scale, a starting corner and two directions at right angles. Then every spot on the floor is two numbers: across, then up.

## Axes, origin and the plane

In earlier classes you used **one** number line. Coordinate geometry uses **two**, at right angles:

- the horizontal line is the **x-axis**;
- the vertical line is the **y-axis**;
- they cross at the **origin O**, whose coordinates are $(0,0)$.

Distances from O are marked in equal units on both axes. To the **right** of O and **above** O count as positive; to the **left** and **below** count as negative. The flat surface the axes sit in is called the **[[Cartesian plane|cartesian-plane]]**, the coordinate plane or the xy-plane. It is **[[two-dimensional]]** (2-D): two numbers fix every point in it.

Points on the axes are the easy ones:

- a point on the x-axis has **no height**, so its y-coordinate is 0: it looks like $(x,0)$, e.g. $(4.5,0)$ or $(-3,0)$;
- a point on the y-axis has **no sideways shift**, so its x-coordinate is 0: it looks like $(0,y)$, e.g. $(0,4)$ or $(0,-4.5)$.

:::tip Which coordinate is zero?
On the **x**-axis it is the **y**-coordinate that is 0. Students often write $(0,5)$ for a point "5 units along the x-axis". Ask: *has it moved up?* No, so $y=0$: the point is $(5,0)$.
:::

We usually drop the equals sign and write P(3, 2) instead of P = (3, 2).

```ng-fill
id: axes-check
title: On which axis?
cols: Point | Where it lies
row: $(0,\,-7)$ | [[on the y-axis, 7 below O]]
row: $(-2.5,\,0)$ | [[on the x-axis, 2.5 left of O]]
row: $(0,\,0)$ | [[the origin, on both axes]]
```

<aside class="side-note admin-link"><b>Watch on YouTube:</b> <a href="https://www.youtube.com/watch?v=pAlq9fFwtus">Introduction to the coordinate plane</a> · Khan Academy. A short walk through axes, origin and plotting points. Afterwards, draw both axes on squared paper and plot five points from memory, one in each quadrant and one on an axis. <i>Opens YouTube in a new tab.</i></aside>

**In one breath:** Two number lines at right angles, crossing at the origin $(0,0)$, make the Cartesian plane. On the x-axis $y=0$; on the y-axis $x=0$.

## Four quadrants and the sign rule

The two axes cut the plane into four parts called **quadrants**. They are numbered I, II, III, IV, starting at the top right and going **anticlockwise**.

```ng-figure
id: quadrants
title: The four quadrants
svg:
<svg viewBox="0 0 320 240" role="img" aria-label="Coordinate plane with axes crossing at the origin, four labelled quadrants and six plotted points" fill="none" stroke="currentColor" stroke-width="1.5"><g stroke-width="0.3" opacity="0.5"><path d="M40,20 V220 M60,20 V220 M80,20 V220 M100,20 V220 M120,20 V220 M140,20 V220 M180,20 V220 M200,20 V220 M220,20 V220 M240,20 V220 M260,20 V220 M280,20 V220"/><path d="M20,40 H300 M20,60 H300 M20,80 H300 M20,100 H300 M20,140 H300 M20,160 H300 M20,180 H300 M20,200 H300"/></g><path d="M16,120 H304 M160,224 V16" stroke-width="1.6"/><path d="M298,116 L304,120 L298,124 M156,22 L160,16 L164,22" stroke-width="1.2"/><g fill="currentColor" stroke="none"><circle cx="220" cy="80" r="3.5"/><circle cx="80" cy="60" r="3.5"/><circle cx="120" cy="180" r="3.5"/><circle cx="260" cy="160" r="3.5"/><circle cx="240" cy="120" r="3.5"/><circle cx="160" cy="200" r="3.5"/><circle cx="160" cy="120" r="3" fill="#E0B400"/></g><g fill="currentColor" stroke="none" font-size="11"><text x="310" y="132" text-anchor="end">x</text><text x="170" y="16">y</text><text x="150" y="134" text-anchor="end">O</text><text x="296" y="34" text-anchor="end" class="uf">I (+, +)</text><text x="24" y="34" class="uf">II (−, +)</text><text x="24" y="232" class="uf">III (−, −)</text><text x="296" y="232" text-anchor="end" class="uf">IV (+, −)</text><text x="240" y="66">P(3, 2)</text><text x="86" y="54">Q(−4, 3)</text><text x="126" y="196">R(−2, −3)</text><text x="266" y="176">S(5, −2)</text><text x="240" y="112" text-anchor="middle">B(4, 0)</text><text x="166" y="210">G(0, −4)</text></g></svg>
caption: Quadrants go anticlockwise from the top right. Each grid step is 1 unit.
part: 280, 100 | Quadrant I | Both coordinates positive, like P(3, 2).
part: 40, 90 | Quadrant II | x negative, y positive, like Q(−4, 3).
part: 60, 160 | Quadrant III | Both negative, like R(−2, −3).
part: 250, 195 | Quadrant IV | x positive, y negative, like S(5, −2).
part: 80, 120 | x-axis | Every point on it has y = 0, like B(4, 0).
part: 160, 60 | y-axis | Every point on it has x = 0, like G(0, −4).
```

| Quadrant | Sign of x | Sign of y |
|---|---|---|
| I | + | + |
| II | − | + |
| III | − | − |
| IV | + | − |

A point **on** an axis belongs to no quadrant: $(4,0)$ and $(0,-4)$ sit on the borders.

```ng-mnemonic
id: write-a-c
title: The order of the quadrants
trick: **Write a capital C**
meaning: Your pen starts at the top right (I), sweeps over the top to the left (II), down to the bottom left (III) and ends at the bottom right (IV): **anticlockwise**.
prompt: In which direction are the quadrants numbered, and where is Quadrant I?
```

```ng-draw
id: draw-quadrants
title: Draw the four quadrants from memory
svg: ref: notes#quadrants
time: 4
```

```ng-fill
id: quadrant-check
title: Which quadrant?
cols: Point | Quadrant
row: $(-6,\,2)$ | [[II]]
row: $(7,\,-1)$ | [[IV]]
row: $(-3,\,-8)$ | [[III]]
```

**In one breath:** The axes make four quadrants, numbered anticlockwise from the top right. The signs go $(+,+)$, $(-,+)$, $(-,-)$, $(+,-)$; points on an axis are in no quadrant.

## What (x, y) really means

Now we can say exactly what the two numbers are.

- The **x-coordinate** (also called the **[[abscissa]]**) is the **[[perpendicular]] distance of the point from the y-axis**, with a sign: + to the right, − to the left.
- The **y-coordinate** (the **[[ordinate]]**) is the **perpendicular distance of the point from the x-axis**, with a sign: + above, − below.

That sounds back to front, so picture it: to find how far right a point is, you measure from the **y-axis** (the vertical line), along the x direction.

```ng-mnemonic
id: corridor-stairs
title: Which number comes first?
trick: **Along the corridor, then up the stairs**
meaning: First move **along** (x, left or right), then **up or down** (y). $(x,y)$ is always in that order.
prompt: In the pair (x, y), which move do you make first?
```

**Order matters.** $(2,5)$ is 2 right and 5 up; $(5,2)$ is 5 right and 2 up: different points. The pair $(x,y)$ is an **[[ordered pair|ordered-pair]]**. The only time $(x,y)$ and $(y,x)$ are the same point is when $x=y$, such as $(3,3)$ or $(-1,-1)$; all such points lie on the line through the origin at 45°.

:::tip Distance from an axis has no sign
The point $(-6,\,4)$ is **6 units** from the y-axis (not −6) and **4 units** from the x-axis. A distance is never negative; the sign only tells you the side.
:::

```ng-explain
id: order-matters
prompt: In two or three lines, explain why $(2,\,5)$ and $(5,\,2)$ are different points, and say when $(x,\,y)$ equals $(y,\,x)$.
lines: 3
```

**In one breath:** $x$ is the signed distance from the y-axis, $y$ the signed distance from the x-axis. $(x,y)$ is an ordered pair: swapping the numbers moves the point unless $x=y$.

## Planning with coordinates

Coordinates are a planning tool. Before you move furniture, you can test it on paper.

:::skeleton Worked example: the fourth corner of a rectangle (2 marks)
*A rectangular table has three feet at $(9,\,8)$, $(12,\,8)$ and $(12,\,6)$. Find the fourth foot and the size of the table.*

The two feet $(9,8)$ and $(12,8)$ share $y=8$: one long side. $(12,8)$ and $(12,6)$ share $x=12$: one short side.

The fourth foot is below $(9,8)$, at the same height as $(12,6)$:

$$\boxed{(9,\,6)}$$ [1]

Length $=12-9=3$ units; width $=8-6=2$ units. [1]
:::

**Centring something in a room.** To put a 5 ft × 3 ft table exactly in the middle of a 15 ft × 12 ft room (corner at the origin), find the centre first: halfway along is $15\div2=7.5$, halfway up is $12\div2=6$. The table reaches 2.5 ft either side of 7.5 and 1.5 ft either side of 6, so its feet are at $(5,\,4.5)$, $(10,\,4.5)$, $(10,\,7.5)$ and $(5,\,7.5)$.

<aside class="side-note"><b>Side note:</b> A door needs room to swing. A door hinged at one end of a 3 ft opening sweeps a quarter circle of radius 3 ft into the room, so nothing should stand within 3 ft of the hinge on that side. Accessible doors for wheelchairs are wider still: about 90 cm (3 ft) of clear opening is the usual guideline.</aside>

```ng-numerical
id: centre-table
title: Put the table in the middle
question: A room is {{L}} ft long (along the x-axis) and {{W}} ft wide, with one corner at the origin. A 5 ft × 3 ft table is placed exactly in the centre, its long side along the x-axis. What is the x-coordinate of its two left feet?
var: L | 12 | 20 | 1
var: W | 10 | 16 | 1
answer: (L-5)/2
unit: ft
dp: 1
tol: 1
step: Centre of the room: $x=\dfrac{ {{L}} }{2}={{L/2:1}}$
step: Left feet are 2.5 ft to the left: $x={{L/2:1}}-2.5=$ **{{(L-5)/2:1}} ft**
```

**In one breath:** Corners of a rectangle share coordinates in pairs: same $y$ along one side, same $x$ along the other. The centre of a rectangle with a corner at O is (half the length, half the width).

## Distance along a line parallel to an axis

When two points have the **same y-coordinate**, the segment joining them is horizontal (parallel to the x-axis). Only $x$ changes, so

$$\text{distance}=|x_2-x_1|.$$

When two points have the **same x-coordinate**, the segment is vertical, and

$$\text{distance}=|y_2-y_1|.$$

The bars mean **[[absolute value|absolute-value]]**: drop the sign, because a distance is never negative.

:::skeleton Worked example: a segment that crosses an axis (1 mark)
*Find the distance between $P(3,\,-4)$ and $Q(3,\,6)$.*

Same $x$, so the segment is vertical:

$$PQ=|6-(-4)|=|10|=\boxed{10\text{ units}}$$
:::

:::tip Count across zero
From $-4$ up to $6$ is $4+6=10$ steps, not $6-4=2$. Keep the bracket: $6-(-4)$.
:::

```ng-numerical
id: vertical-distance
title: Distance across the x-axis
question: Find the distance between $A(2,\,{{a}})$ and $B(2,\,{{b}})$.
var: a | -9 | -1 | 1
var: b | 1 | 9 | 1
answer: b-a
unit: units
dp: 0
tol: 1
step: Same $x$, so $AB=|y_2-y_1|$
step: $AB=|{{b}}-({{a}})|=$ **{{b-a:0}} units**
```

**In one breath:** If two points share a coordinate, the distance is the difference of the other coordinate, without its sign: $|x_2-x_1|$ or $|y_2-y_1|$.

## The distance between any two points

What if the segment is slanted? Walk from one point to the other in two moves: first **across**, then **up or down**. The two moves and the straight path make a right triangle, and the [[hypotenuse]] is the distance we want.

```ng-figure
id: distance-triangle
title: Across, up, and the straight line
svg:
<svg viewBox="0 0 300 236" role="img" aria-label="Points A(1, 2) and B(7, 10) joined by a slanted line, with a horizontal leg of 6 and a vertical leg of 8 meeting at C(7, 2)" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M40,215 H290 M40,225 V6" stroke-width="1"/><path d="M60,175 H180 V15" stroke-dasharray="5 4"/><path d="M168,175 V163 H180" stroke-width="1"/><path d="M60,175 L180,15" class="u" stroke-width="2.2"/><g fill="currentColor" stroke="none"><circle cx="60" cy="175" r="3.5"/><circle cx="180" cy="15" r="3.5"/><circle cx="180" cy="175" r="3"/></g><g fill="currentColor" stroke="none" font-size="11"><text x="40" y="196" text-anchor="middle">A(1, 2)</text><text x="190" y="20">B(7, 10)</text><text x="190" y="190">C(7, 2)</text><text x="128" y="196" text-anchor="middle">across = 6</text><text x="188" y="110">up = 8</text><text x="96" y="74" text-anchor="end" fill="#E0B400">AB = 10</text><text x="286" y="230" text-anchor="end">x</text><text x="48" y="12">y</text></g></svg>
caption: AC is the change in x, CB the change in y; AB is the hypotenuse.
part: 160, 175 | Leg AC | The change in x: 7 − 1 = 6.
part: 180, 60 | Leg CB | The change in y: 10 − 2 = 8.
part: 110, 108 | Distance AB | The hypotenuse: √(6² + 8²) = 10.
```

For $A(1,2)$ and $B(7,10)$: across $=7-1=6$, up $=10-2=8$, so

$$AB=\sqrt{6^2+8^2}=\sqrt{100}=10\text{ units}.$$

Do the same with letters. For $A(x_1,y_1)$ and $B(x_2,y_2)$, the legs are $x_2-x_1$ and $y_2-y_1$.

:::formula Distance formula
$$AB=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}$$
From the origin to $(x,y)$: $\sqrt{x^2+y^2}$.
:::

It does not matter whether $x_2-x_1$ is positive or negative: squaring removes the sign. It also does not matter which point you call "first".

```ng-mnemonic
id: across-up-pythagoras
title: The distance formula is Pythagoras
trick: **Across, up, Pythagoras**
meaning: Find the change **across** ($x_2-x_1$) and the change **up** ($y_2-y_1$); square, add, take the square root.
prompt: Which theorem gives the distance formula, and what are its two legs?
```

:::skeleton Worked example: sides of a triangle (3 marks)
*Find the lengths of the sides of the triangle with vertices $P(2,\,5)$, $Q(5,\,1)$ and $R(8,\,6)$.*

$$PQ=\sqrt{(5-2)^2+(1-5)^2}$$

$$=\sqrt{9+16}=5$$ [1]

$$QR=\sqrt{(8-5)^2+(6-1)^2}=\sqrt{34}$$ [1]

$$RP=\sqrt{(2-8)^2+(5-6)^2}=\sqrt{37}$$ [1]

Sides: $5$, $\sqrt{34}\approx5.83$ and $\sqrt{37}\approx6.08$ units.
:::

:::tip Brackets around negatives
For $(-3,\,2)$ and $(4,\,-1)$: $x_2-x_1=4-(-3)=7$, not 1. Write the bracket every time a coordinate is negative.
:::

```ng-derive
id: derive-distance
title: Derive the distance formula
prompt: With a labelled figure, derive the distance between $A(x_1,\,y_1)$ and $B(x_2,\,y_2)$.
time: 5
check: Figure: right triangle ACB with C at $(x_2,\,y_1)$, right angle at C | 1
check: $AC=x_2-x_1$ and $CB=y_2-y_1$ | 1
check: By Baudhāyana–Pythagoras, $AB^2=AC^2+CB^2$ | 1
check: $AB=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}$ | 1
```

```ng-numerical
id: distance-fresh
title: Distance formula with fresh numbers
question: Find the distance between $A({{x1}},\,{{y1}})$ and $B({{x1+dx:0}},\,{{y1-dy:0}})$. Give the answer to 2 decimal places.
var: x1 | -6 | 2 | 1
var: y1 | 1 | 6 | 1
var: dx | 2 | 8 | 1
var: dy | 2 | 9 | 1
answer: sqrt(dx^2+dy^2)
unit: units
dp: 2
tol: 1
step: Across: $x_2-x_1={{dx}}$; up or down: $y_2-y_1=-{{dy}}$
step: $AB=\sqrt{ {{dx}}^2+{{dy}}^2 }=\sqrt{ {{dx^2+dy^2:0}} }$
step: $AB\approx$ **{{sqrt(dx^2+dy^2):2}} units**
```

**In one breath:** Any two points make a right triangle with the axes' directions: legs $x_2-x_1$ and $y_2-y_1$. The distance is $\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}$, the Baudhāyana–Pythagoras theorem in coordinates.

## The closest point on a line: a living graph

Stand at a point $A(a,\,b)$ above the x-axis and walk to some point $P(x,\,0)$ on the axis. How does the distance $AP$ change as $P$ slides along? Move the sliders and watch.

```ng-graph
id: closest-point
title: Distance from A to a point P sliding along the x-axis
x: x (position of P) | 0 | 10
y: distance | 0 | 20
curve: AP | sqrt((x-a)^2 + b^2)
curve: AP + PB | sqrt((x-a)^2 + b^2) + sqrt((x-c)^2 + d^2)
slider: a | A's x-coordinate $a$ | 0 | 4 | 0.5 | 1
slider: b | A's height $b$ | 1 | 6 | 0.5 | 3
slider: c | B's x-coordinate $c$ | 6 | 10 | 0.5 | 9
slider: d | B's height $d$ | 1 | 6 | 0.5 | 5
preset: House and tank | a=1, b=3, c=9, d=5
note: $AP$ is smallest when $P$ is straight below $A$ ($x=a$), and that smallest distance is the height $b$. The second curve adds the walk on to $B(c,\,d)$: its lowest point is the best place to touch the axis (see the famous problem on the Sheets page).
```

The first curve dips to its lowest point exactly at $x=a$: the shortest way from a point to a line is the **perpendicular**. That is why "distance from the x-axis" means the straight-down distance $|y|$.

```ng-fill
id: closest-check
title: Read the living graph
cols: For A(1, 3) | Answer
row: Point of the x-axis closest to A | [[(1, 0)]]
row: That smallest distance | [[3 units]]
row: Distance from A to (5, 0) | [[5 units]]
```

**In one breath:** As $P$ slides along a line, $AP$ is smallest when $AP$ is perpendicular to the line. So the distance of $(x,y)$ from the x-axis is $|y|$.

## Negative coordinates and reflections

Take triangle $PQR$ with $P(2,1)$, $Q(5,1)$, $R(5,5)$ and **reflect** it in the y-axis, as if the y-axis were a mirror. Each point jumps to the same distance on the other side, at the same height: its **[[mirror image|mirror-image]]**.

<figure class="fig">
<svg viewBox="0 0 300 150" role="img" aria-label="Triangle PQR in the first quadrant and its reflection P'Q'R' in the second quadrant, mirrored in the y-axis" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M20,130 H284 M150,144 V8" stroke-width="1"/><path d="M170,110 L230,110 L230,30 Z" class="u" stroke-width="2"/><path d="M130,110 L70,110 L70,30 Z" stroke-dasharray="5 3" stroke-width="2"/><g fill="currentColor" stroke="none" font-size="11"><text x="172" y="124">P(2, 1)</text><text x="234" y="124">Q(5, 1)</text><text x="236" y="34">R(5, 5)</text><text x="128" y="124" text-anchor="end">P′(−2, 1)</text><text x="66" y="124" text-anchor="end">Q′(−5, 1)</text><text x="64" y="34" text-anchor="end">R′(−5, 5)</text><text x="156" y="14">y (mirror)</text><text x="288" y="144" text-anchor="end">x</text></g></svg>
<figcaption>Reflection in the y-axis: $(x, y)$ becomes $(-x, y)$. The sides keep their lengths.</figcaption>
</figure>

Check a side. $QR=\sqrt{0^2+4^2}=4$ and $Q'R'=\sqrt{0^2+4^2}=4$. The slanted side: $PR=\sqrt{3^2+4^2}=5$, and $P'R'=\sqrt{(-5-(-2))^2+(5-1)^2}=\sqrt{9+16}=5$. Squaring removes the minus signs, so **a [[reflection]] keeps every length**; only the position and the "handedness" (which way the triangle faces) change.

| Reflect $(x,y)$ in | Image |
|---|---|
| the y-axis | $(-x,\,y)$ |
| the x-axis | $(x,\,-y)$ |

:::tip Which coordinate changes sign?
Reflecting in the **y**-axis changes the sign of **x** (the point moves left or right). Reflecting in the **x**-axis changes **y**.
:::

```ng-fill
id: reflection-check
title: Find the image
cols: Point and mirror | Image
row: $(4,\,-3)$ in the y-axis | [[$(-4,\,-3)$]]
row: $(4,\,-3)$ in the x-axis | [[$(4,\,3)$]]
row: $(-2,\,6)$ in the x-axis | [[$(-2,\,-6)$]]
```

**In one breath:** A reflection in the y-axis turns $(x,y)$ into $(-x,y)$; in the x-axis, into $(x,-y)$. Lengths stay the same because the distance formula squares the changes.

## Circles and squares from coordinates

The distance formula answers real questions about shapes.

**Is a point on a circle?** A circle with centre $O(0,0)$ and radius $r$ contains every point whose distance from O is exactly $r$. So test the distance: $(6,\,8)$ is $\sqrt{36+64}=10$ from O, so it lies **on** the circle of radius 10; $(5,\,9)$ is $\sqrt{106}\approx10.3$ away, so it is **outside**.

**Do two circles overlap?** Two circles meet if the distance between their centres is **at most** the sum of their radii; if it is more, there is a gap between them.

:::skeleton Worked example: icons on a screen (3 marks)
*A screen is 640 pixels wide and 480 high, with the origin at its bottom-left corner. Icon 1 is a circle of radius 100 centred at $(90,\,120)$; icon 2 has radius 120 and centre $(300,\,200)$. (i) Does icon 1 go off the screen? (ii) Do the icons overlap?*

(i) Its centre is only 90 [[pixels|pixel]] from the left edge but its radius is 100, so <u>10 pixels are cut off</u> on the left. [1]

(ii) Distance between centres:

$$\sqrt{(300-90)^2+(200-120)^2}$$

$$=\sqrt{50\,500}\approx224.7$$ [1]

Sum of radii $=100+120=220<224.7$, so the icons **do not overlap**. [1]
:::

<aside class="side-note"><b>Side note:</b> Many screens actually put the origin at the <b>top</b>-left corner, with y counted downwards, because the picture is drawn line by line from the top. Games and apps flip the axis when they need the usual maths picture.</aside>

**Is it a square?** Plot $A(3,1)$, $B(-1,3)$, $C(-3,-1)$, $D(1,-3)$. Each side is $\sqrt{4^2+2^2}=\sqrt{20}$ (for example $AB$: across $-4$, up $2$). Both diagonals are $\sqrt{40}$ ($AC$: across $-6$, up $-2$). Four equal sides **and** equal diagonals make a square, of area $(\sqrt{20})^2=20$ square units.

```ng-numerical
id: on-the-circle
title: Inside, on or outside?
question: A circle has centre $O(0,\,0)$ and radius 10. How far from O is the point $({{p}},\,-{{q}})$? (Compare with 10 to decide.)
var: p | 3 | 9 | 1
var: q | 2 | 8 | 1
answer: sqrt(p^2+q^2)
unit: units
dp: 2
tol: 1
step: $d=\sqrt{ {{p}}^2+{{q}}^2 }=\sqrt{ {{p^2+q^2:0}} }\approx$ **{{sqrt(p^2+q^2):2}} units**
step: Less than 10: inside; exactly 10: on; more than 10: outside.
```

**In one breath:** Compare a distance with a radius: equal means on the circle, less means inside. Two circles overlap if the centres are no farther apart than the sum of the radii; a square needs equal sides and equal diagonals.

## Street grids: why the order and the signs matter

A city has two main roads crossing at its centre, one north–south and one east–west, with other streets parallel to them every 200 m. Call a crossing (2, 5) if it is on the 2nd north–south street and the 5th east–west street, counting outwards from the main roads.

How many crossings can be called (2, 5)? Counting outwards works in **every** direction: 2nd street east or west, 5th street north or south. That gives **four** crossings, one in each quadrant. The plain counting labels lose the sides; **signed coordinates fix it**: $(2,5)$, $(-2,5)$, $(-2,-5)$ and $(2,-5)$ are four different points. And (5, 2) is a different crossing altogether, because order matters.

This is also why negative numbers are needed. With only positive numbers, a coordinate system could describe just one quadrant, like a room measured from its corner. To place points all round a centre, you need both signs.

```ng-fill
id: street-check
title: Street crossings
cols: Question | Answer
row: Crossings that plain counting calls (2, 5) | [[4, one in each quadrant]]
row: The one 2nd street west, 5th street south | [[$(-2,\,-5)$]]
row: Distance from the centre to (3, 4), streets 200 m apart | [[5 × 200 = 1000 m]]
```

**In one breath:** Labels counted from the centre repeat in all four quadrants; signed coordinates make every point unique. Negative numbers let one system cover the whole plane.

## Going further (enrichment, not assessed)

The book's starred questions, which its own note says are not for exams, hint at two ideas you will meet properly in Class 10.

- **Three points in a line ([[collinear]]):** if the two shorter distances add up exactly to the longest, the points lie on one straight line. For $(0,0)$, $(3,4)$, $(6,8)$: $5+5=10$, so they are collinear.
- **[[Midpoint|midpoint]]:** the point halfway between two points is the **average** of their coordinates. Halfway between $(2,\,8)$ and $(6,\,-2)$ is $\left(\dfrac{2+6}{2},\dfrac{8+(-2)}{2}\right)=(4,\,3)$. Check: both ends are $\sqrt{4+25}=\sqrt{29}$ from it.

```ng-fill
id: further-check
title: Try the two ideas
cols: Question | Answer
row: Midpoint of $(-4,\,6)$ and $(2,\,0)$ | [[$(-1,\,3)$]]
row: Are $(0,0)$, $(1,1)$, $(2,3)$ collinear? | [[No: √2 + √5 ≠ √13]]
```

**In one breath:** Two shorter distances adding up to the longest means the points are in a line; the midpoint is the average of the coordinates. Both return in Class 10.
