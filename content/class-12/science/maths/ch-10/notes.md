# Ch 10 · Vector Algebra

A map says "walk 6 km". You cannot set out until it also says *which way*. A quantity with a size and a direction is a [[vector]], and this chapter teaches the arithmetic of such quantities. Nearly all of it answers one question: ***how much of this arrow goes along that one, and how much goes across it?*** The *dot* product measures *along*. The *cross* product measures *across*.

*Read beside the book:* [NCERT Mathematics Part II, Chapter 10](https://ncert.nic.in/textbook.php?lemh2=4-7).

:::tip You need from earlier
- **Distance and section formula** with coordinates (Class 10, Coordinate Geometry).
- **Points in space** $(x,y,z)$ (Class 11, Introduction to Three Dimensional Geometry).
- **Expanding a $3\times3$ determinant** along the first row (Class 12 Ch 4).
- **Values of $\sin\theta$ and $\cos\theta$** at 30°, 45°, 60°, 90° and 120° (Classes 10 and 11).
:::

One pair of vectors stays with us to the last page: $\vec a=2\hat i+\hat j+2\hat k$ and $\vec b=3\hat i+4\hat k$.

## A size and a direction

*NCERT 10.1, 10.2 · Examples 1, 2 · Exercise 10.1*

Mass, time, temperature, work and speed are [[scalars|scalar]]: one number, with its unit. [[Displacement|displacement]], velocity, acceleration and force are vectors. We draw a vector as an arrow $\overrightarrow{AB}$. It starts at the **initial point** $A$ and ends at the **terminal point** $B$. Its length, written $|\overrightarrow{AB}|$, is the [[magnitude]] and is never negative.

"$30°$ east of north" means: face *north*, then turn $30°$ towards the *east*.

<figure class="fig" id="ch10-compass">
<svg viewBox="0 0 320 206" role="img" aria-label="A 6 km displacement pointing 30 degrees east of north, with its east part 3 km and north part 5.2 km dashed" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M120,180L120,19.2" stroke-width="1.4"/><path d="M120,12L124,21L116,21Z" fill="currentColor" stroke="none"/><path d="M120,180L282.8,180" stroke-width="1.4"/><path d="M290,180L281,184.1L281,175.9Z" fill="currentColor" stroke="none"/><path d="M60,180L120,180" stroke-width="1.4"/><path d="M195,50.1L195,180" stroke-width="1.4" stroke-dasharray="4 4"/><path d="M195,50.1L120,50.1" stroke-width="1.4" stroke-dasharray="4 4"/><path d="M120,180L195,180" stroke="#E0B400" stroke-width="4"/><path d="M120,180L190.6,57.7" class="u" stroke-width="3"/><path d="M195,50.1L193.8,62.1L185.2,57.1Z" class="uf" stroke="none"/><path d="M120,128A52,52 0 0 1 146,135" stroke-width="1.4"/><text x="136" y="118" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">30°</text><text x="104" y="22" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">N</text><text x="298" y="198" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">E</text><text x="166" y="84" text-anchor="end" font-size="13" fill="currentColor" stroke="none">6 km</text><text x="157" y="198" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">3</text><text x="203" y="54.1" text-anchor="start" font-size="13" fill="currentColor" stroke="none">P</text><text x="110" y="54.1" text-anchor="end" font-size="13" fill="currentColor" stroke="none">5.2</text><text x="108" y="196" text-anchor="end" font-size="13" fill="currentColor" stroke="none">O</text></svg>
<figcaption>6 km, 30° east of north: the journey is 3 km towards the east and 5.2 km towards the north.</figcaption>
</figure>

So one slanted walk hides two plain ones: $6\sin30°=3$ km east and $6\cos30°=3\sqrt3$ km north.

:::tip Which side gets the sine
The angle here is measured from *north*, so north gets $\cos$ and east gets $\sin$. Mark the angle on a sketch before you write either.
:::

```ng-numerical
id: num-compass
title: How far east?
question: A drone flies {{d}} km in the direction {{t}}° east of north. How far east of its start is it?
var: d | 4 | 20 | 2
var: t | 30 | 60 | 15
answer: d*sin(t*pi/180)
unit: km
dp: 2
step: Sketch it. The angle is measured from north, so the east part is opposite the angle.
step: East part $={{d}}\sin{{t}}°=$ **{{d*sin(t*pi/180):2}} km**
```

**In one breath:** A scalar needs a number; a vector needs a number and a direction. An arrow shows both, and it hides one part along each axis.

## The names of arrows

*NCERT 10.3 · Example 3 · Exercise 10.1*

A vector may be moved anywhere without turning it, and it is still the same vector. The book calls these *free vectors*.

```ng-figure
id: ch10-family
title: Six arrows on a grid
svg: <svg viewBox="0 0 340 214" role="img" aria-label="Seven arrows on a dotted grid: a, an equal arrow b, a longer parallel c, an opposite d, and two arrows p and q from one point" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="20" cy="18" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="20" cy="46" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="20" cy="74" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="20" cy="102" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="20" cy="130" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="20" cy="158" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="20" cy="186" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="48" cy="18" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="48" cy="46" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="48" cy="74" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="48" cy="102" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="48" cy="130" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="48" cy="158" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="48" cy="186" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="76" cy="18" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="76" cy="46" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="76" cy="74" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="76" cy="102" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="76" cy="130" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="76" cy="158" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="76" cy="186" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="104" cy="18" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="104" cy="46" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="104" cy="74" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="104" cy="102" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="104" cy="130" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="104" cy="158" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="104" cy="186" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="132" cy="18" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="132" cy="46" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="132" cy="74" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="132" cy="102" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="132" cy="130" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="132" cy="158" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="132" cy="186" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="160" cy="18" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="160" cy="46" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="160" cy="74" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="160" cy="102" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="160" cy="130" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="160" cy="158" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="160" cy="186" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="188" cy="18" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="188" cy="46" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="188" cy="74" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="188" cy="102" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="188" cy="130" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="188" cy="158" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="188" cy="186" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="216" cy="18" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="216" cy="46" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="216" cy="74" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="216" cy="102" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="216" cy="130" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="216" cy="158" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="216" cy="186" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="244" cy="18" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="244" cy="46" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="244" cy="74" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="244" cy="102" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="244" cy="130" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="244" cy="158" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="244" cy="186" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="272" cy="18" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="272" cy="46" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="272" cy="74" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="272" cy="102" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="272" cy="130" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="272" cy="158" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="272" cy="186" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="300" cy="18" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="300" cy="46" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="300" cy="74" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="300" cy="102" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="300" cy="130" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="300" cy="158" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="300" cy="186" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="328" cy="18" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="328" cy="46" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="328" cy="74" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="328" cy="102" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="328" cy="130" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="328" cy="158" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><circle cx="328" cy="186" r="1.2" fill="currentColor" fill-opacity="0.4" stroke="none"/><path d="M20,158L68.1,133.9" class="u" stroke-width="2.4"/><path d="M76,130L68.4,139.3L63.9,130.5Z" class="uf" stroke="none"/><text x="43.8" y="131.4" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">a</text><path d="M20,74L68.1,49.9" class="u" stroke-width="2.4"/><path d="M76,46L68.4,55.3L63.9,46.5Z" class="uf" stroke="none"/><text x="43.8" y="47.4" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">b</text><path d="M104,130L208.1,77.9" class="u" stroke-width="2.4"/><path d="M216,74L208.4,83.3L203.9,74.5Z" class="uf" stroke="none"/><text x="151.6" y="93.6" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">c</text><path d="M188,130L139.9,154.1" stroke-width="2.4"/><path d="M132,158L139.6,148.7L144.1,157.5Z" fill="currentColor" stroke="none"/><text x="165.6" y="158" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">d</text><path d="M244,158L295.1,81.3" stroke-width="2.4"/><path d="M300,74L298,85.9L289.8,80.4Z" fill="currentColor" stroke="none"/><text x="286" y="124.4" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">p</text><path d="M244,158L244,54.8" stroke-width="2.4"/><path d="M244,46L248.9,57L239.1,57Z" fill="currentColor" stroke="none"/><text x="232.8" y="68.4" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">q</text><circle cx="244" cy="158" r="4.5" fill="#E0B400" stroke="none"/></svg>
caption: Compare length first, then direction. The starting place does not count.
part: 30, 188 | a and b: equal | Same length, same direction. Different starting points do not matter.
part: 200, 83 | c: collinear with a | Parallel to a and twice as long, so c = 2a.
part: 188, 131 | d = −a | Same length, opposite direction: the negative of a. It is still collinear with a.
part: 244, 158 | p and q: coinitial | They share an initial point and nothing else.
```

- [[Zero vector|zero-vector]] $\vec0$: starts and ends at the same point; no definite direction.
- [[Unit vector|unit-vector]]: magnitude 1.
- [[Coinitial|coinitial-vectors]] vectors: the same initial point.
- [[Collinear]] vectors: parallel to one line, whatever their lengths, and even if opposite.
- **Equal** vectors: the same magnitude *and* the same direction.

:::tip Collinear is a weak word
Collinear vectors need not be equal, and need not have equal magnitudes. Equal magnitudes do not make vectors collinear either.
:::

```ng-fill
id: fill-true-false
title: True or false?
cols: Statement | Verdict
row: a and −a are collinear | [[true]]
row: Vectors of equal magnitude are equal | [[false: directions may differ]]
row: Equal vectors must be coinitial | [[false]]
row: Collinear, coinitial, equal length: always equal | [[false: they may be opposite]]
```

**In one breath:** Equal means same length and same direction. Collinear means parallel, forwards or backwards. Coinitial means same starting point.

## One arrow after another

*NCERT 10.4 · Exercise 10.2*

Go from $A$ to $B$, then from $B$ to $C$. The net journey is $A$ to $C$. This is the [[triangle law|triangle-law-of-vector-addition]]: put the tail of the second arrow at the head of the first, and join start to finish.

<figure class="fig" id="ch10-triangle">
<svg viewBox="0 0 320 190" role="img" aria-label="Arrow a from A to B, arrow b from B to C, and the gold arrow a plus b straight from A to C" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M30,160L201.2,160" class="u" stroke-width="3"/><path d="M210,160L199,164.9L199,155.1Z" class="uf" stroke="none"/><path d="M210,160L275.7,43.7" class="u" stroke-width="3"/><path d="M280,36L278.9,48L270.3,43.1Z" class="uf" stroke="none"/><path d="M30,160L272.1,39.9" stroke="#E0B400" stroke-width="3.4"/><path d="M280,36L272.3,45.3L267.9,36.5Z" fill="#E0B400" stroke="none"/><text x="120" y="180" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">a</text><text x="260" y="108" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">b</text><text x="140" y="82" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">a + b</text><text x="20" y="176" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">A</text><text x="214" y="180" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">B</text><text x="292" y="32" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">C</text></svg>
<figcaption>Head to tail: the sum runs from the first tail to the last head.</figcaption>
</figure>

$$\overrightarrow{AB}+\overrightarrow{BC}=\overrightarrow{AC}$$

Read the letters: the inner $B$ disappears. Come home as well, and the total is nothing: $\overrightarrow{AB}+\overrightarrow{BC}+\overrightarrow{CA}=\vec0$.

The straight way is never longer than the way round. This is the [[triangle inequality|triangle-inequality]], and it is equality only when both arrows point the same way:

$$|\vec a+\vec b|\le|\vec a|+|\vec b|$$

```ng-video
id: video-triangle-inequality
title: When is the sum as long as the two lengths together?
youtube: https://www.youtube.com/watch?v=0t8W4JFpP2M
channel: Khan Academy
note: Then draw two arrows of 3 cm and 4 cm whose sum has length 1 cm, 5 cm and 7 cm. Three sketches.
```

```ng-fill
id: fill-letters
title: Read the letters
cols: Sum | Single vector
row: $\overrightarrow{PQ}+\overrightarrow{QR}$ | [[$\overrightarrow{PR}$]]
row: $\overrightarrow{AB}-\overrightarrow{CB}$ | [[$\overrightarrow{AC}$, since $-\overrightarrow{CB}=\overrightarrow{BC}$]]
row: $\overrightarrow{PQ}+\overrightarrow{QP}$ | [[$\vec0$]]
```

**In one breath:** Add head to tail; the sum joins the first tail to the last head. Round a closed triangle the sum is zero.

## Two diagonals: the sum and the difference

*NCERT 10.4 · Exercise 10.2 · Miscellaneous Exercise*

Now let both arrows start at one point and complete the [[parallelogram]]. The [[diagonal]] from that point is the sum, or [[resultant]]. This is the **parallelogram law**. The other diagonal is the difference.

```ng-figure
id: ch10-diagonals
title: One parallelogram, two diagonals
svg: <svg viewBox="0 0 330 204" role="img" aria-label="Parallelogram on a and b from one corner O: the gold diagonal from O is a plus b, the other diagonal from the tip of b to the tip of a is a minus b" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M24,176L204,176L284,44L104,44Z" class="uf" fill-opacity="0.16" stroke="none"/><path d="M204,176L284,44" stroke-width="1.4" stroke-dasharray="4 4"/><path d="M104,44L284,44" stroke-width="1.4" stroke-dasharray="4 4"/><path d="M24,176L276.2,48" stroke="#E0B400" stroke-width="3.4"/><path d="M284,44L276.4,53.4L272,44.6Z" fill="#E0B400" stroke="none"/><path d="M104,44L198.7,169" stroke-width="2.4"/><path d="M204,176L193.4,170.2L201.3,164.2Z" fill="currentColor" stroke="none"/><path d="M24,176L195.2,176" class="u" stroke-width="3"/><path d="M204,176L193,180.9L193,171.1Z" class="uf" stroke="none"/><path d="M24,176L99.4,51.5" class="u" stroke-width="3"/><path d="M104,44L102.5,56L94.1,50.8Z" class="uf" stroke="none"/><text x="112" y="196" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">a</text><text x="50" y="106" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">b</text><text x="228" y="60" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">a + b</text><text x="170" y="148" text-anchor="end" font-size="13" font-weight="700" fill="currentColor" stroke="none">a − b</text><text x="12" y="190" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">O</text></svg>
caption: The gold diagonal starts where a and b start. The other one joins their tips.
part: 84, 145 | a + b | Go along a, then along the far side, which equals b. Or b first and then a: the order does not matter.
part: 126, 73 | a − b | Starts at the tip of b, ends at the tip of a. Check: b + (a − b) = a.
part: 252, 94 | The far side | Equal and parallel to b, so it is b, moved.
```

A boat heads straight across a river at 4 m/s while the water carries it along at 3 m/s. The two velocities are the sides of a rectangle, so it really moves at $\sqrt{4^2+3^2}=5$ m/s along the diagonal.

:::tip Which way does a − b point?
Towards $\vec a$, the one written first. It runs from the tip of $\vec b$ to the tip of $\vec a$.
:::

```ng-draw
id: draw-diagonals
title: Draw the parallelogram and both diagonals
svg: ref: notes#ch10-diagonals
time: 3
```

```ng-video
id: video-difference
title: The difference of two vectors on a parallelogram
youtube: https://www.youtube.com/watch?v=4mRDJf6tShs
channel: Khan Academy
note: Then draw a and b of your own, and mark a + b, a − b and b − a on one figure.
```

```ng-numerical
id: num-boat
title: The boat that drifts
question: A boat heads straight across a river at {{v}} m/s. The current is {{c}} m/s and the river is {{w}} m wide. How far downstream does it land?
var: v | 2 | 5 | 1
var: c | 1 | 4 | 1
var: w | 60 | 200 | 20
let: t = w/v
answer: c*t
unit: m
dp: 1
step: Only the part of the velocity *across* takes it over: time $=\dfrac{ {{w}} }{ {{v}} }={{t:2}}$ s.
step: In that time the part *along* the bank carries it ${{c}}\times{{t:2}}=$ **{{c*t:1}} m**
```

**In one breath:** On one parallelogram, the diagonal through the common point is a + b and the other diagonal is a − b.

## Stretch, shrink, turn back

*NCERT 10.5*

Multiply $\vec a$ by a number $\lambda$. The arrow stays on its own line. Its length is multiplied by $|\lambda|$, and a negative $\lambda$ turns it round:

$$|\lambda\vec a|=|\lambda||\vec a|$$

So two non-zero vectors are collinear exactly when one is a multiple of the other, $\vec b=\lambda\vec a$. The usual rules hold:

$$\begin{aligned}k(\vec a+\vec b)&=k\vec a+k\vec b\\(k+m)\vec a&=k\vec a+m\vec a\end{aligned}$$

```ng-fill
id: fill-scalar
title: Given a vector of magnitude 6
cols: New vector | Magnitude | Direction
row: $\tfrac12\vec a$ | [[3]] | [[same]]
row: $-2\vec a$ | [[12]] | [[opposite]]
row: $\tfrac16\vec a$ | [[1]] | [[same: the unit vector]]
```

**In one breath:** λa lies on the line of a. The size of λ stretches, its sign decides forwards or backwards.

## Three steps to any point

*NCERT 10.5.1 · Examples 4, 5 · Exercise 10.2*

Let $\hat i,\hat j,\hat k$ be unit vectors along the three axes. To reach $P(x,y,z)$ from the [[origin]], go $x$ along the first axis, $y$ along the second, $z$ straight up. That is the [[position vector|position-vector]] of $P$:

$$\overrightarrow{OP}=\vec r=x\hat i+y\hat j+z\hat k$$

```ng-figure
id: ch10-box
title: Three steps and one straight way
svg: <svg viewBox="0 0 330 236" role="img" aria-label="From O go x along the first axis, y along the second and z straight up to reach P; the gold arrow r goes straight there" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M120,146L42.3,208.7" stroke-width="1.2"/><path d="M36.7,213.2L41.1,204.4L46.2,210.7Z" fill="currentColor" stroke="none"/><path d="M120,146L299.7,146" stroke-width="1.2"/><path d="M306.9,146L297.9,150.1L297.9,141.9Z" fill="currentColor" stroke="none"/><path d="M120,146L120,18.8" stroke-width="1.2"/><path d="M120,11.6L124,20.6L116,20.6Z" fill="currentColor" stroke="none"/><path d="M120,146L210.7,188" stroke-width="1.4" stroke-dasharray="4 4"/><path d="M120,146L74.8,182.5" class="u" stroke-width="3"/><path d="M67.9,188L73.4,177.2L79.6,184.9Z" class="uf" stroke="none"/><path d="M67.9,188L201.9,188" class="u" stroke-width="3"/><path d="M210.7,188L199.7,192.9L199.7,183.1Z" class="uf" stroke="none"/><path d="M210.7,188L210.7,96" class="u" stroke-width="3"/><path d="M210.7,87.2L215.7,98.2L205.8,98.2Z" class="uf" stroke="none"/><path d="M120,146L203.3,92" stroke="#E0B400" stroke-width="3.4"/><path d="M210.7,87.2L204.2,97.3L198.8,89Z" fill="#E0B400" stroke="none"/><path d="M262.8,146L210.7,188" stroke-width="1" stroke-opacity="0.35"/><path d="M262.8,146L262.8,45.2" stroke-width="1" stroke-opacity="0.35"/><path d="M262.8,45.2L210.7,87.2" stroke-width="1" stroke-opacity="0.35"/><path d="M120,45.2L262.8,45.2" stroke-width="1" stroke-opacity="0.35"/><path d="M120,45.2L67.9,87.2" stroke-width="1" stroke-opacity="0.35"/><path d="M67.9,87.2L210.7,87.2" stroke-width="1" stroke-opacity="0.35"/><path d="M67.9,87.2L67.9,188" stroke-width="1" stroke-opacity="0.35"/><text x="78" y="160" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">xî</text><text x="138" y="206" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">yĵ</text><text x="219.7" y="132" text-anchor="start" font-size="13" fill="currentColor" stroke="none">zk̂</text><text x="214.7" y="78.2" text-anchor="start" font-size="13" fill="currentColor" stroke="none">P(x, y, z)</text><text x="150" y="118" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">r</text><text x="32.7" y="227.2" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">X</text><text x="326" y="150" text-anchor="end" font-size="13" fill="currentColor" stroke="none">Y</text><text x="108" y="18" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">Z</text><text x="110" y="142" text-anchor="end" font-size="13" fill="currentColor" stroke="none">O</text></svg>
caption: The gold arrow is the sum of the three steps, head to tail.
part: 82, 176 | First step x î | x is a scalar component; x î is a vector component.
part: 168, 188 | Second step y ĵ | Together with the first it makes the dashed floor diagonal, of length √(x² + y²).
part: 211, 165 | Third step z k̂ | At a right angle to the floor diagonal, so Pythagoras works a second time.
```

Pythagoras on the floor, then once more up the wall, gives the magnitude:

$$|\vec r|=\sqrt{x^2+y^2+z^2}$$

For our pair, $|\vec a|=\sqrt{4+1+4}=3$ and $|\vec b|=\sqrt{9+0+16}=5$.

With [[components|component]], vector algebra becomes ordinary algebra, axis by axis. Add matching components, subtract them, multiply each by $\lambda$. Two vectors are equal only when all three components match.

$$\begin{aligned}\vec a+\vec b&=5\hat i+\hat j+6\hat k\\ \vec a-\vec b&=-\hat i+\hat j-2\hat k\end{aligned}$$

```ng-numerical
id: num-magnitude
title: Magnitude of a vector
question: Find the magnitude of the vector ${{a}}\hat i+{{b}}\hat j-{{c}}\hat k$.
var: a | 1 | 6 | 1
var: b | 1 | 6 | 1
var: c | 1 | 6 | 1
answer: sqrt(a^2+b^2+c^2)
dp: 3
step: $\lvert\vec a\rvert=\sqrt{a_1^2+a_2^2+a_3^2}=\sqrt{\,{{a^2:0}}+{{b^2:0}}+{{c^2:0}}\,}$
step: $=\sqrt{\,{{a^2+b^2+c^2:0}}\,}=$ **{{sqrt(a^2+b^2+c^2):3}}**
```

**In one breath:** Components are the steps along the axes. Work on each axis separately; the length is the root of the sum of squares.

## End minus start

*NCERT 10.5.2 · Examples 10, 12 · Exercise 10.2*

From $A$ to $B$ you may go by way of $O$: back along $\vec a$, then out along $\vec b$. The journey is the end minus the start.

:::formula The vector joining two points
$\overrightarrow{AB}=\vec b-\vec a$

$=(x_2-x_1)\hat i+(y_2-y_1)\hat j+(z_2-z_1)\hat k$
:::

For example, from $A(1,-2,4)$ to $B(3,1,-2)$:

$$\overrightarrow{AB}=2\hat i+3\hat j-6\hat k$$

Its length is $\sqrt{4+9+36}=7.$

```ng-fill
id: fill-joining
title: End minus start
cols: From → to | Vector | Length
row: (0, 0, 0) → (1, 2, 2) | [[î + 2ĵ + 2k̂]] | [[3]]
row: (4, 1, 0) → (1, 1, 4) | [[−3î + 4k̂]] | [[5]]
row: (1, 1, 4) → (4, 1, 0) | [[3î − 4k̂]] | [[5]]
```

**In one breath:** Subtract the starting point from the end point, axis by axis. Reverse the journey and every sign changes.

## Divide by your own size

*NCERT 10.3, 10.5 · Examples 6–8 · Exercise 10.2*

Divide a vector by its own length and you keep only its direction:

:::formula Unit vector along a vector
$\hat a=\dfrac{\vec a}{|\vec a|}$

A vector of magnitude $k$ in the same direction: $k\,\hat a$
:::

:::skeleton Worked example: a given length, the opposite way (2 marks)
*Find the vector of magnitude 9 in the direction opposite to $4\hat i-4\hat j+2\hat k$.*

$|\vec v|=\sqrt{16+16+4}=6$, so the unit vector the opposite way is $-\dfrac16(4\hat i-4\hat j+2\hat k)$ [1]

Required vector $=-\dfrac96(4\hat i-4\hat j+2\hat k)$ [1]

$$\boxed{-6\hat i+6\hat j-3\hat k}$$
:::

```ng-video
id: video-unit-vector
title: A unit vector in a given direction
youtube: https://www.youtube.com/watch?v=831C62j9K7I
channel: Khan Academy India - English
note: Then find the unit vector along $2\hat i-\hat j+2\hat k$ on paper and check that its magnitude is 1.
```

```ng-mnemonic
id: divide-by-your-own-size
title: Unit vector
trick: **Divide by your own size**
meaning: $\hat a=\dfrac{\vec a}{\lvert\vec a\rvert}$: same direction, magnitude 1.
meaning: A vector of magnitude $m$ along $\vec a$ is $m\,\hat a$. The components of $\hat a$ are the direction cosines.
prompt: How do you get the unit vector along a given vector?
```

```ng-explain
id: explain-unit
prompt: Is $\hat i+\hat j+\hat k$ a unit vector? In two lines, say why or why not, and mend it if needed.
lines: 2
answer: No. Its length is $\sqrt3$, not 1. The unit vector in that direction is $\dfrac{1}{\sqrt3}(\hat i+\hat j+\hat k)$.
```

**In one breath:** Unit vector = vector ÷ its magnitude. Multiply by the length you want, with a minus sign for the opposite way.

## The angles with the axes

*NCERT 10.2, 10.5.1 · Example 9 · Exercises 10.2, 10.4*

Let $\vec r$ make angles $\alpha,\beta,\gamma$ with the three positive axes. Their cosines $l,m,n$ are its [[direction cosines|direction-cosines]]. The part of $\vec r$ along the first axis is $x=|\vec r|\cos\alpha$, so

$$l=\frac{x}{|\vec r|},\quad m=\frac{y}{|\vec r|},\quad n=\frac{z}{|\vec r|}$$

These are the components of the unit vector $\hat r$, and that is why

$$l^2+m^2+n^2=1$$

The components $x,y,z$ themselves are [[direction ratios|direction-ratios]]. For $\overrightarrow{AB}=2\hat i+3\hat j-6\hat k$ above, the ratios are $2,3,-6$ and the cosines $\dfrac27,\dfrac37,-\dfrac67$.

:::tip Three angles are not free
Can a line make $30°$ with both the first and the second axis? $\cos^230°+\cos^230°=\dfrac32$, already more than 1. No such line exists.
:::

```ng-numerical
id: num-third-angle
title: The third cosine
question: A vector makes {{p}}° with the first axis and {{q}}° with the second, and an acute angle with the third. Find its third direction cosine, $n$.
var: p | 50 | 85 | 5
var: q | 50 | 85 | 5
let: s = cos(p*pi/180)^2+cos(q*pi/180)^2
answer: sqrt(1-s)
dp: 3
step: $l^2+m^2=\cos^2{{p}}°+\cos^2{{q}}°={{s:3}}$
step: $n=\sqrt{1-{{s:3}}}=$ **{{sqrt(1-s):3}}**, positive because the angle is acute.
```

**In one breath:** Direction cosines are the components of the unit vector, so their squares add up to 1. Direction ratios are any numbers in the same proportion.

## Three points on one line

*NCERT 10.5 · Example 21 · Exercises 10.2, 10.3 · Miscellaneous Exercise*

$A,B,C$ lie on one line when $\overrightarrow{AB}$ and $\overrightarrow{AC}$ are parallel. They already share $A$. The multiple also tells you *where* $B$ sits.

:::skeleton Worked example: collinear points and the ratio (3 marks)
*Show that $A(1,-1,2)$, $B(3,3,-4)$ and $C(4,5,-7)$ are collinear, and find the ratio in which $B$ divides $AC$.*

$\overrightarrow{AB}=2\hat i+4\hat j-6\hat k$ and $\overrightarrow{BC}=\hat i+2\hat j-3\hat k$ [1]

$\overrightarrow{AB}=2\,\overrightarrow{BC}$, so they are parallel. $B$ is common, so $A,B,C$ are collinear. [1]

$AB:BC=2:1$, so $B$ divides $AC$ internally in the ratio $\boxed{2:1}$ [1]
:::

:::tip Say "common point"
Parallel vectors alone could lie on two different parallel lines. The words *B is common* finish the proof.
:::

```ng-fill
id: fill-collinear
title: Are they parallel?
cols: Pair of vectors | Verdict
row: $\hat i-2\hat j+3\hat k,\ -3\hat i+6\hat j-9\hat k$ | [[yes, λ = −3]]
row: $2\hat i+\hat j,\ 4\hat i+2\hat j+\hat k$ | [[no: 0 cannot become 1]]
row: $\hat i+\hat j+2\hat k,\ 2\hat i+2\hat j+3\hat k$ | [[no: 2, 2 but then 3/2]]
```

**In one breath:** Show one joining vector is a multiple of another, name the common point, and read the ratio from the multiple.

## Dividing a line

*NCERT 10.5.3 · Examples 11, 16 · Exercise 10.2 · Miscellaneous Exercise*

The [[section formula|section-formula]] gives the point that divides $AB$ in the ratio $m:n$. It is a balance: the end you are *nearer to* gets the bigger weight.

<figure class="fig" id="ch10-section">
<svg viewBox="0 0 330 185" role="img" aria-label="Triangle O A B with a point R on AB that divides it in the ratio m to n; OA is vector a, OB is vector b and OR is vector r" fill="none" stroke="currentColor">
<line x1="45" y1="160" x2="95" y2="45" stroke-width="1.5"/><polygon points="95,45 85.6,53.6 94.8,57.6" fill="currentColor" stroke="none"/>
<line x1="45" y1="160" x2="290" y2="75" stroke-width="1.5"/><polygon points="290,75 277.3,74.1 280.6,83.6" fill="currentColor" stroke="none"/>
<line x1="95" y1="45" x2="290" y2="75" class="u" stroke-width="2"/>
<line x1="45" y1="160" x2="225" y2="65" stroke="#E0B400" stroke-width="2.5"/><polygon points="225,65 212.2,66.2 216.9,75" fill="#E0B400" stroke="none"/>
<circle cx="225" cy="65" r="4" fill="#E0B400" stroke="none"/>
<g fill="currentColor" stroke="none" font-size="13"><text x="28" y="174">O</text><text x="86" y="36">A</text><text x="296" y="80">B</text><text x="222" y="52">R</text><text x="150" y="42">m</text><text x="257" y="59">n</text><text x="50" y="98">a</text><text x="190" y="128">b</text><text x="128" y="100">r</text></g>
</svg>
<figcaption>R divides AB in the ratio m : n (here 2 : 1). R is nearer B, so b gets the bigger weight, m.</figcaption>
</figure>

:::formula Section formula
Internal: $\dfrac{m\vec b+n\vec a}{m+n}$

External: $\dfrac{m\vec b-n\vec a}{m-n}$

[[Mid-point|midpoint]]: $\dfrac{\vec a+\vec b}{2}$
:::

```ng-derive
id: derive-section-formula
title: Derive the section formula
prompt: $R$ divides the segment $AB$ internally in the ratio $m:n$. The position vectors of $A$, $B$, $R$ are $\vec a$, $\vec b$, $\vec r$. Derive $\vec r$, then write the external case.
time: 6
check: Figure with $O$, $A$, $B$, $R$, and $n\,\overrightarrow{AR}=m\,\overrightarrow{RB}$ | 1
check: $n(\vec r-\vec a)=m(\vec b-\vec r)$ | 1
check: $\vec r=\dfrac{m\vec b+n\vec a}{m+n}$ | 0.5
check: External: change $n$ to $-n$, so $\vec r=\dfrac{m\vec b-n\vec a}{m-n}$ | 0.5
```

*External* division means $R$ is on the line but outside the segment.

<figure class="fig" id="ch10-external">
<svg viewBox="0 0 330 176" role="img" aria-label="Line P Q R with R beyond Q; PR is m parts and QR is n parts" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M40,40L300,84" class="u" stroke-width="2.2"/><path d="M60,156L41.5,48.7" stroke-width="2.4"/><path d="M40,40L46.7,50L37,51.7Z" fill="currentColor" stroke="none"/><path d="M60,156L163.3,67.7" stroke-width="2.4"/><path d="M170,62L164.9,72.9L158.4,65.4Z" fill="currentColor" stroke="none"/><path d="M60,156L291.6,86.5" stroke="#E0B400" stroke-width="3.2"/><path d="M300,84L290.9,91.9L288,82.4Z" fill="#E0B400" stroke="none"/><circle cx="40" cy="40" r="3.5" fill="currentColor" stroke="none"/><circle cx="170" cy="62" r="3.5" fill="currentColor" stroke="none"/><circle cx="300" cy="84" r="4.5" fill="#E0B400" stroke="none"/><path d="M40,20L300,64" stroke-width="1.2"/><path d="M40,14L40,26" stroke-width="1.2"/><path d="M300,58L300,70" stroke-width="1.2"/><text x="176" y="32" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">m</text><text x="240" y="92" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">n</text><text x="28" y="46" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">P</text><text x="178" y="86" text-anchor="start" font-size="13" fill="currentColor" stroke="none">Q</text><text x="314" y="92" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">R</text><text x="50" y="170" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">O</text></svg>
<figcaption>External division in m : n. PR is m parts, QR is n parts. With 2 : 1, Q is the mid-point of PR.</figcaption>
</figure>

:::skeleton Worked example: both ways (3 marks)
*Find the points dividing the join of $P(\hat i+4\hat j-2\hat k)$ and $Q(7\hat i+\hat j+4\hat k)$ in the ratio $2:1$, (i) internally, (ii) externally.*

(i) $\dfrac{2(7\hat i+\hat j+4\hat k)+(\hat i+4\hat j-2\hat k)}{2+1}$ [1½]

$$\boxed{5\hat i+2\hat j+2\hat k}$$

(ii) $\dfrac{2(7\hat i+\hat j+4\hat k)-(\hat i+4\hat j-2\hat k)}{2-1}$ [1½]

$$\boxed{13\hat i-2\hat j+10\hat k}$$

*Check:* the mid-point of $P$ and the second answer is $7\hat i+\hat j+4\hat k$, which is $Q$.
:::

```ng-video
id: video-section-formula
title: Section formula in 3D, the idea
youtube: https://www.youtube.com/watch?v=OwGezzF9D9g
channel: Khan Academy India - English
note: Afterwards draw O, A, B and R as in the figure above and write the formula beside R without looking.
```

```ng-numerical
id: num-section-formula
title: Divide the segment
question: $A$ and $B$ have position vectors ${{a}}\hat i+2\hat j-\hat k$ and ${{b}}\hat i-\hat j+3\hat k$. $R$ divides $AB$ internally in the ratio ${{m}}:{{n}}$. Find the coefficient of $\hat i$ in $\overrightarrow{OR}$.
var: a | 2 | 4 | 1
var: b | 5 | 9 | 1
var: m | 3 | 5 | 2
var: n | 1 | 2 | 1
answer: (m*b+n*a)/(m+n)
dp: 2
step: $\overrightarrow{OR}=\dfrac{m\vec b+n\vec a}{m+n}$ with $m={{m}}$, $n={{n}}$.
step: Coefficient of $\hat i$: $\dfrac{({{m}})({{b}})+({{n}})({{a}})}{ {{m}}+{{n}} }=\dfrac{ {{m*b+n*a:0}} }{ {{m+n:0}} }=$ **{{(m*b+n*a)/(m+n):2}}**
```

**In one breath:** m goes with the far end b, n with a, divided by m + n. For external division change n to −n.

## How much goes along: the dot product

*NCERT 10.6.1 · Example 13 · Exercise 10.3*

Pull a suitcase with a slanted strap. Only the part of the pull *along the floor* moves it. That part is $|\vec a|\cos\theta$. Multiply it by the other length and you have the [[dot product|dot-product]], a plain number:

:::formula Dot product
$\vec a\cdot\vec b=|\vec a||\vec b|\cos\theta$

$\theta$ = angle between them when they start at one point, $0\le\theta\le\pi$
:::

<figure class="fig" id="ch10-signs">
<svg viewBox="0 0 340 140" role="img" aria-label="Three pictures: at an acute angle the shadow of a falls forward along b, at a right angle there is none, at an obtuse angle it falls backward" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M71,100L26,100" stroke="#E0B400" stroke-width="5"/><path d="M26,100L85.2,100" stroke-width="2"/><path d="M94,100L83,105L83,95Z" fill="currentColor" stroke="none"/><path d="M26,100L65.3,53.1" class="u" stroke-width="2.6"/><path d="M71,46.4L67.7,58L60.1,51.6Z" class="uf" stroke="none"/><path d="M71,46.4L71,100" stroke-width="1.4" stroke-dasharray="4 4"/><text x="58" y="128" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">a·b &gt; 0</text><text x="83" y="56.4" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">a</text><text x="86" y="90" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">b</text><path d="M142,100L201.2,100" stroke-width="2"/><path d="M210,100L199,105L199,95Z" fill="currentColor" stroke="none"/><path d="M142,100L142,38.8" class="u" stroke-width="2.6"/><path d="M142,30L146.9,41L137.1,41Z" class="uf" stroke="none"/><text x="172" y="128" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">a·b = 0</text><text x="154" y="34" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">a</text><text x="202" y="90" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">b</text><path d="M223,100L268,100" stroke="#E0B400" stroke-width="5"/><path d="M268,100L317.2,100" stroke-width="2"/><path d="M326,100L315,105L315,95Z" fill="currentColor" stroke="none"/><path d="M268,100L228.7,53.1" class="u" stroke-width="2.6"/><path d="M223,46.4L233.9,51.6L226.3,58Z" class="uf" stroke="none"/><path d="M223,46.4L223,100" stroke-width="1.4" stroke-dasharray="4 4"/><text x="266" y="128" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">a·b &lt; 0</text><text x="221" y="41.4" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">a</text><text x="320" y="90" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">b</text></svg>
<figcaption>The sign says which way the shadow falls: forwards, nowhere, backwards.</figcaption>
</figure>

Four facts follow, and each has cost students marks:

- $\vec a\cdot\vec b=0$ means [[perpendicular]], for non-zero vectors.
- $\vec a\cdot\vec a=|\vec a|^2$.
- $\hat i\cdot\hat i=1$ but $\hat i\cdot\hat j=0$.
- $\vec a\cdot\vec b=\vec b\cdot\vec a$, and the dot product opens brackets as numbers do.

:::tip You cannot cancel a vector
$\vec a\cdot\vec b=\vec a\cdot\vec c$ does not give $\vec b=\vec c$. It says $\vec a\cdot(\vec b-\vec c)=0$: the two may differ by anything perpendicular to $\vec a$.
:::

```ng-numerical
id: num-dot-angle
title: From lengths and angle to a number
question: Two forces of {{p}} N and {{q}} N act at {{t}}° to each other. Find their dot product.
var: p | 4 | 10 | 2
var: q | 3 | 9 | 2
var: t | 60 | 120 | 30
answer: p*q*cos(t*pi/180)
unit: N²
dp: 1
tol: 1
step: $\vec a\cdot\vec b={{p}}\times{{q}}\times\cos{{t}}°=$ **{{p*q*cos(t*pi/180):1}}**
step: Acute angle: positive. Right angle: zero. Obtuse angle: negative.
```

**In one breath:** The dot product is one length times the part of the other that lies along it: positive, zero or negative as the angle is acute, right or obtuse.

## Multiply matching parts

*NCERT 10.6.1 · Examples 14, 15 · Exercise 10.3*

Write both vectors in components and open the brackets. Of nine products, six contain two *different* unit vectors and vanish. Three survive:

:::formula Dot product in components
$\vec a\cdot\vec b=a_1b_1+a_2b_2+a_3b_3$
:::

Two ways to say one number: put them together and the angle appears.

$$\cos\theta=\frac{\vec a\cdot\vec b}{|\vec a||\vec b|}$$

For our pair, $\vec a\cdot\vec b=6+0+8=14$, so $\cos\theta=\dfrac{14}{15}$ and $\theta\approx21°$. The two arrows nearly agree.

:::skeleton Worked example: a right-angled triangle (3 marks)
*Show that $A(1,2,0)$, $B(3,3,2)$ and $C(2,0,0)$ are the vertices of a right-angled triangle.*

$\overrightarrow{AB}=2\hat i+\hat j+2\hat k$, $\overrightarrow{AC}=\hat i-2\hat j$, $\overrightarrow{BC}=-\hat i-3\hat j-2\hat k$ [1½]

$\overrightarrow{AB}\cdot\overrightarrow{AC}=2-2+0=0$ [1]

So $AB\perp AC$, and the triangle is right-angled at $\boxed{A}$ [½]
:::

:::tip The angle at a corner
For $\angle ABC$ use $\overrightarrow{BA}$ and $\overrightarrow{BC}$, both *leaving* $B$. With $\overrightarrow{AB}$ you get $180°$ minus the answer.
:::

```ng-video
id: video-dot-and-cross
title: Dot and cross product side by side
youtube: https://www.youtube.com/watch?v=tdwFdzVqito
channel: Khan Academy
note: Watch the first half now. Come back for the second half after the section on the cross product.
```

```ng-numerical
id: num-perpendicular-lambda
title: Make two vectors perpendicular
question: Find $\lambda$ if the vectors ${{a}}\hat i+\lambda\hat j+{{c}}\hat k$ and ${{d}}\hat i+{{e}}\hat j+{{f}}\hat k$ are perpendicular.
var: a | 1 | 4 | 1
var: c | 1 | 4 | 1
var: d | 1 | 3 | 1
var: e | 1 | 4 | 1
var: f | 1 | 3 | 1
answer: -(a*d+c*f)/e
dp: 2
step: Perpendicular vectors: $\vec a\cdot\vec b=0$.
step: $({{a}})({{d}})+\lambda({{e}})+({{c}})({{f}})=0\Rightarrow{{e}}\lambda=-{{a*d+c*f:0}}$
step: $\lambda=$ **{{-(a*d+c*f)/e:2}}**
```

**In one breath:** Multiply matching components and add. Divide by both lengths for cos θ. Zero means a right angle.

## The shadow

*NCERT 10.6.2 · Example 16 · Exercise 10.3*

Let light fall straight down on $\vec b$. The shadow of $\vec a$ is its [[projection]] on $\vec b$.

<figure class="fig" id="ch10-projection">
<svg viewBox="0 0 330 170" role="img" aria-label="Vector a drawn at angle theta to vector b; a dashed perpendicular from the tip of a marks its shadow on b, of length a cos theta" fill="none" stroke="currentColor">
<line x1="40" y1="125" x2="295" y2="125" class="u" stroke-width="2"/><polygon points="295,125 283,120 283,130" class="uf" stroke="none"/>
<line x1="40" y1="125" x2="180" y2="35" class="u" stroke-width="2"/><polygon points="180,35 167.2,37.3 172.6,45.7" class="uf" stroke="none"/>
<line x1="180" y1="35" x2="180" y2="125" stroke-dasharray="4 3"/><path d="M170,125 V115 H180"/>
<line x1="40" y1="125" x2="180" y2="125" stroke="#E0B400" stroke-width="5"/>
<path d="M70,125 A30,30 0 0 0 65.2,108.8"/>
<path d="M40,134 V142 H180 V134"/>
<g fill="currentColor" stroke="none" font-size="13"><text x="100" y="68">a</text><text x="282" y="112">b</text><text x="76" y="116">θ</text><text x="110" y="160" text-anchor="middle">projection = |a| cos θ</text></g>
</svg>
<figcaption>Light falls straight down on b: the gold part is the shadow of a, with length |a| cos θ = a·b / |b|.</figcaption>
</figure>

:::formula Projection of one vector on another
Of $\vec a$ on $\vec b$: $\dfrac{\vec a\cdot\vec b}{|\vec b|}=\vec a\cdot\hat b$
:::

For our pair, the shadow of $\vec a$ on $\vec b$ is $\dfrac{14}{5}$, and of $\vec b$ on $\vec a$ is $\dfrac{14}{3}$. Same dot product, different floor. The scalar components are shadows too: $a_1=\vec a\cdot\hat i$ is the projection on the first axis.

<aside class="side-note x-link"><b>Explained on X:</b> <a href="https://x.com/FreyaHolmer/status/1158281339214258176">A visual explanation of the dot product</a> · Freya Holmér (@FreyaHolmer), 2019. A short clip of the dot product as a picture. Sketch the shadow of a on b on paper for an acute, a right and an obtuse angle, and write the sign of a·b beside each. <i>Opens X in a new tab.</i></aside>

:::tip Which magnitude divides
Divide by the length of the vector you project *onto*. "Of $\vec a$ on $\vec b$" is divided by $|\vec b|$.
:::

```ng-draw
id: draw-projection
title: Draw the shadow of a on b
svg: ref: notes#ch10-projection
time: 2
```

```ng-numerical
id: num-projection
title: How long is the shadow?
question: Find the projection of ${{p}}\hat i+{{q}}\hat j+\hat k$ on $2\hat i-\hat j+2\hat k$.
var: p | 2 | 7 | 1
var: q | 1 | 5 | 1
answer: (2*p-q+2)/3
dp: 2
step: Dot product: $2({{p}})-({{q}})+2={{2*p-q+2:0}}$
step: The floor has length $\sqrt{4+1+4}=3$.
step: Projection $=\dfrac{ {{2*p-q+2:0}} }{3}=$ **{{(2*p-q+2)/3:2}}**
```

**In one breath:** Projection = dot product ÷ the length of the floor vector. It is negative when the angle is obtuse.

## Split a vector: along and across

*NCERT Example 30*

Here is the chapter's question in full. Break $\vec a$ into one part along $\vec b$ and one part at a right angle to it.

```ng-figure
id: ch10-split
title: Along b, and across b
svg: <svg viewBox="0 0 320 180" role="img" aria-label="Vector a split into a gold part along b and a part across b at a right angle" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M36,144L287.2,144" stroke-width="2"/><path d="M296,144L285,148.9L285,139.1Z" fill="currentColor" stroke="none"/><path d="M36,144L207.2,144" stroke="#E0B400" stroke-width="4.4"/><path d="M216,144L205,148.9L205,139.1Z" fill="#E0B400" stroke="none"/><path d="M216,144L216,42.8" class="u" stroke-width="3"/><path d="M216,34L220.9,45L211.1,45Z" class="uf" stroke="none"/><path d="M36,144L208.5,38.6" stroke-width="3"/><path d="M216,34L209.2,44L204,35.5Z" fill="currentColor" stroke="none"/><path d="M206,144L206,134" stroke-width="1.4"/><path d="M206,134L216,134" stroke-width="1.4"/><path d="M80,144A44,44 0 0 0 73.6,121.1" stroke-width="1.4"/><text x="112" y="82" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">a</text><text x="126" y="166" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">along b</text><text x="226" y="92" text-anchor="start" font-size="13" fill="currentColor" stroke="none">across b</text><text x="290" y="132" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">b</text><text x="92" y="134" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">θ</text></svg>
caption: The two parts add up to a. The dot product looks at the gold one, the cross product at the other.
part: 172, 144 | Along b | A multiple of b: λb with λ = a·b / |b|². Its length is |a| cos θ.
part: 216, 112 | Across b | Whatever is left: a − λb. Its length is |a| sin θ.
```

:::skeleton Worked example: two perpendicular parts (3 marks)
*Write $\vec\beta=4\hat i+\hat j+3\hat k$ as $\vec\beta_1+\vec\beta_2$, with $\vec\beta_1$ parallel and $\vec\beta_2$ perpendicular to $\vec\alpha=2\hat i+\hat j-\hat k$.*

Let $\vec\beta_1=\lambda\vec\alpha$. Then $\vec\beta_2=\vec\beta-\lambda\vec\alpha$ and $\vec\beta_2\cdot\vec\alpha=0$ [1]

$\lambda=\dfrac{\vec\beta\cdot\vec\alpha}{|\vec\alpha|^2}=\dfrac{8+1-3}{6}=1$, which fixes both parts [2]

$$\boxed{\begin{aligned}\vec\beta_1&=2\hat i+\hat j-\hat k\\\vec\beta_2&=2\hat i+4\hat k\end{aligned}}$$

*Check:* $\vec\beta_1\cdot\vec\beta_2=4-4=0$.
:::

```ng-explain
id: explain-split
prompt: You have found the part of a vector along b. How do you get the part across b without any new formula, and how do you check it?
lines: 2
answer: Subtract: across = whole − along. Check that its dot product with $\vec b$ is 0.
```

**In one breath:** Along = (a·b/|b|²) b. Across = a minus that. Check with one dot product.

## Square it

*NCERT Examples 17–20, 28, 29 · Exercise 10.3 · Miscellaneous Exercise*

When a question gives lengths but no components, square the length and open the bracket:

:::formula Square of a sum
$|\vec a\pm\vec b|^2=|\vec a|^2\pm2\,\vec a\cdot\vec b+|\vec b|^2$
:::

Test it on our pair: $9+28+25=62$, and $5\hat i+\hat j+6\hat k$ does have $25+1+36=62$. Multiply a sum by a difference and the middle terms cancel:

$$(\vec a+\vec b)\cdot(\vec a-\vec b)=|\vec a|^2-|\vec b|^2$$

:::skeleton Worked example: three vectors that close up (3 marks)
*If $\vec a+\vec b+\vec c=\vec0$ and $|\vec a|=5$, $|\vec b|=8$, $|\vec c|=7$, find the angle between $\vec a$ and $\vec b$.*

$\vec a+\vec b=-\vec c$, so $|\vec a+\vec b|^2=|\vec c|^2$ [1]

$25+2(5)(8)\cos\theta+64=49$ [1]

$\cos\theta=-\dfrac12$, so $\theta=\boxed{\dfrac{2\pi}{3}}$ [1]
:::

The three arrows form a triangle with sides 5, 8, 7, whose *inside* angle between 5 and 8 is $60°$. The angle between the *vectors* is $120°$: head to tail, they show you the outside angle.

If all three dot products are asked for at once, square the whole sum:

$$25+64+49+2(\vec a\cdot\vec b+\vec b\cdot\vec c+\vec c\cdot\vec a)=0$$

So the bracket is $-69.$

```ng-derive
id: derive-sum-zero-angle
title: Two equal pulls
prompt: Two cords pull on one point with equal force $T$, at an angle $\theta$ to each other. Show that the resultant is $2T\cos\dfrac\theta2$, and find it for $\theta=60°$ and $120°$.
time: 5
check: $\lvert\vec P+\vec Q\rvert^2=\lvert\vec P\rvert^2+2\,\vec P\cdot\vec Q+\lvert\vec Q\rvert^2$ | 1
check: $=2T^2(1+\cos\theta)$ | 0.5
check: $1+\cos\theta=2\cos^2\dfrac\theta2$, so $R=2T\cos\dfrac\theta2$ | 1
check: $\theta=60°$: $R=\sqrt3\,T$. $\theta=120°$: $R=T$ | 0.5
```

That result sets a leg in traction. One cord passes over pulleys and pulls the foot twice, and the ward changes the pull on the bone by changing the angle, with the weight left alone.

```ng-numerical
id: num-square
title: Length of a sum
question: $|\vec a|={{p}}$, $|\vec b|={{q}}$ and $\vec a\cdot\vec b={{d}}$. Find $|\vec a+\vec b|$.
var: p | 3 | 6 | 1
var: q | 4 | 8 | 1
var: d | -5 | 10 | 3
answer: sqrt(p^2+2*d+q^2)
dp: 2
step: $\lvert\vec a+\vec b\rvert^2={{p^2:0}}+2({{d}})+{{q^2:0}}={{p^2+2*d+q^2:0}}$
step: Take the positive root: **{{sqrt(p^2+2*d+q^2):2}}**
```

**In one breath:** No components? Square. |a + b|² opens like (a + b)², with 2 a·b in the middle.

## How much goes across: the cross product

*NCERT 10.6.3 · Exercise 10.4*

Push a door at its handle. Only the part of your push *across* the door turns it; a push along the door does nothing. The part across is $|\vec b|\sin\theta$, and the turn has an axis at a right angle to both. That is the [[cross product|cross-product]], a vector:

:::formula Cross product
$\vec a\times\vec b=|\vec a||\vec b|\sin\theta\ \hat n$

$\hat n$ = unit vector perpendicular to both, by the right-hand rule
:::

```ng-figure
id: ch10-hand
title: Which way does a × b point?
svg: <svg viewBox="0 0 320 222" role="img" aria-label="A tilted parallelogram on a and b lying flat, with the gold arrow a cross b standing straight up from their common corner" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M120,160L70,204L200,216L250,172Z" class="uf" fill-opacity="0.16" stroke="none"/><path d="M70,204L200,216" stroke-width="1.4" stroke-dasharray="4 4"/><path d="M250,172L200,216" stroke-width="1.4" stroke-dasharray="4 4"/><path d="M120,160L76.6,198.2" class="u" stroke-width="3"/><path d="M70,204L75,193L81.5,200.4Z" class="uf" stroke="none"/><path d="M120,160L241.2,171.2" class="u" stroke-width="3"/><path d="M250,172L238.6,175.9L239.5,166.1Z" class="uf" stroke="none"/><path d="M120,160L120,34.8" stroke="#E0B400" stroke-width="3.6"/><path d="M120,26L125,37L115,37Z" fill="#E0B400" stroke="none"/><path d="M120,148L133,149.2" stroke-width="1.4"/><path d="M133,149.2L133,161.2" stroke-width="1.4"/><path d="M104,174A24,10 0 0 0 144,164"/><path d="M145,162L137.5,163.5L141.5,170Z" fill="currentColor" stroke="none"/><text x="76" y="186" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">a</text><text x="214" y="160" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">b</text><text x="130" y="40" text-anchor="start" font-size="13" font-weight="700" fill="currentColor" stroke="none">a × b</text><text x="126" y="190" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">θ</text><text x="168" y="96" text-anchor="start" font-size="12" fill="currentColor" stroke="none">fingers curl a → b,</text><text x="168" y="112" text-anchor="start" font-size="12" fill="currentColor" stroke="none">thumb points up</text></svg>
caption: a and b lie flat. Of the two directions at a right angle to both, the right hand picks one.
part: 120, 80 | a × b | Curl the fingers of the right hand from a to b through the smaller angle; the thumb gives this direction.
part: 176, 192 | The flat parallelogram | Its area is the length of the gold arrow.
```

Swap the vectors and the thumb turns over: $\vec b\times\vec a=-\,\vec a\times\vec b$. Parallel vectors have nothing across, so $\vec a\times\vec b=\vec0$, and always $\vec a\times\vec a=\vec0$.

<figure class="fig" id="ch10-cycle">
<svg viewBox="0 0 300 190" role="img" aria-label="i, j and k at three points of a circle with arrows running i to j to k and back to i" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M169.3,38.9A66,66 0 0 1 215.5,110" class="u" stroke-width="2.4"/><path d="M214.3,116.8L221.7,107.3L211.9,105Z" class="uf" stroke="none"/><text x="150" y="42" text-anchor="middle" font-size="19" font-weight="700" fill="currentColor" stroke="none">î</text><path d="M195,150.3A66,66 0 0 1 110.3,154.7" class="u" stroke-width="2.4"/><path d="M105,150.3L109.6,161.4L116.4,154.1Z" class="uf" stroke="none"/><text x="207.2" y="141" text-anchor="middle" font-size="19" font-weight="700" fill="currentColor" stroke="none">ĵ</text><path d="M85.7,116.8A66,66 0 0 1 124.2,41.2" class="u" stroke-width="2.4"/><path d="M130.7,38.9L118.7,37.3L121.6,46.9Z" class="uf" stroke="none"/><text x="92.8" y="141" text-anchor="middle" font-size="19" font-weight="700" fill="currentColor" stroke="none">k̂</text><text x="150" y="100" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">with the arrows: +</text><text x="150" y="116" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">against: −</text></svg>
<figcaption>î × ĵ = k̂, ĵ × k̂ = î, k̂ × î = ĵ. Go against the arrows and the sign changes: î × k̂ = −ĵ.</figcaption>
</figure>

```ng-draw
id: draw-hand
title: Draw a, b and a × b
svg: ref: notes#ch10-hand
time: 3
```

```ng-fill
id: fill-cycle
title: With the arrows or against?
cols: Product | Answer
row: $\hat j\times\hat k$ | [[$\hat i$]]
row: $\hat k\times\hat j$ | [[$-\hat i$]]
row: $\hat k\times\hat k$ | [[$\vec0$]]
row: $\hat i\times(\hat i\times\hat j)$ | [[$\hat i\times\hat k=-\hat j$]]
row: $(\hat i\times\hat i)\times\hat j$ | [[$\vec0$: brackets matter]]
```

**In one breath:** Size: one length times the part of the other that goes across. Direction: right-hand thumb. Order matters.

## Work it out with a determinant

*NCERT 10.6.3 · Examples 22, 23 · Exercise 10.4 · Miscellaneous Exercise*

Open the brackets again, use the circle, and the surviving terms are exactly a [[determinant]]:

:::formula Cross product as a determinant
$$\vec a\times\vec b=\begin{vmatrix}\hat i&\hat j&\hat k\\a_1&a_2&a_3\\b_1&b_2&b_3\end{vmatrix}$$
:::

For our pair:

$$\begin{aligned}\vec a\times\vec b&=\begin{vmatrix}\hat i&\hat j&\hat k\\2&1&2\\3&0&4\end{vmatrix}\\&=\hat i(4-0)-\hat j(8-6)+\hat k(0-3)\\&=4\hat i-2\hat j-3\hat k\end{aligned}$$

*Check in ten seconds:* dot it with $\vec a$ and with $\vec b$. $8-2-6=0$ and $12-12=0$. If either is not zero, the determinant is wrong.

:::tip The middle term
The $\hat j$ term carries a minus sign. Write $-\hat j(\dots)$ before you fill the bracket.
:::

A *unit* vector perpendicular to both has two answers, one on each side: $\pm\dfrac{1}{\sqrt{29}}(4\hat i-2\hat j-3\hat k)$.

:::skeleton Worked example: perpendicular to two, with a condition (3 marks)
*Find $\vec d$ perpendicular to both $\vec a=2\hat i+\hat j+2\hat k$ and $\vec b=3\hat i+4\hat k$, with $\vec c\cdot\vec d=18$, where $\vec c=\hat i-\hat j-\hat k$.*

$\vec d$ is parallel to $\vec a\times\vec b$, so $\vec d=\lambda(4\hat i-2\hat j-3\hat k)$ [1½]

$\vec c\cdot\vec d=\lambda(4+2+3)=9\lambda=18$ [1]

So $\lambda=2$ [½]

$$\boxed{\vec d=8\hat i-4\hat j-6\hat k}$$
:::

```ng-steps
id: steps-cross-product
title: Cross product and area
step: Write the determinant with $\hat i,\hat j,\hat k$ in row 1, the components of $\vec a$ in row 2 and of $\vec b$ in row 3.
step: Expand along row 1. Mind the minus sign on the $\hat j$ term.
step: Dot the result with $\vec a$ and with $\vec b$. Both must be 0.
step: For an area, take the magnitude: parallelogram on the sides $\vec a$, $\vec b$. Halve it for the triangle, or if the *diagonals* were given.
```

```ng-numerical
id: num-cross-j
title: The sign that slips
question: For $\vec a={{p}}\hat i+\hat j+{{q}}\hat k$ and $\vec b={{r}}\hat i+2\hat j+\hat k$, find the coefficient of $\hat j$ in $\vec a\times\vec b$.
var: p | 1 | 4 | 1
var: q | 2 | 5 | 1
var: r | 2 | 5 | 1
answer: -(p-q*r)
dp: 0
step: The $\hat j$ term is $-\hat j(a_1b_3-a_3b_1)$.
step: $-[({{p}})(1)-({{q}})({{r}})]=-({{p-q*r:0}})=$ **{{-(p-q*r):0}}**
```

**In one breath:** Unit vectors in row 1, a in row 2, b in row 3. Minus on ĵ. Check with two dot products.

## The length is an area

*NCERT 10.6.3 · Examples 24, 25 · Exercise 10.4*

Take $\vec a$ as the base. The height is the part of $\vec b$ across it, $|\vec b|\sin\theta$. Base times height is $|\vec a\times\vec b|$.

<figure class="fig" id="ch10-parallelogram">
<svg viewBox="0 0 320 170" role="img" aria-label="Parallelogram with adjacent sides vector a and vector b, angle theta between them and height b sine theta">
<polygon points="50,140 210,140 270,50 110,50" fill="#C2571A" opacity="0.18"/>
<line x1="50" y1="140" x2="210" y2="140" stroke="#C2571A" stroke-width="2.5"/><polygon points="210,140 198,134 198,146" fill="#C2571A"/>
<line x1="50" y1="140" x2="110" y2="50" stroke="#C2571A" stroke-width="2.5"/><polygon points="110,50 98.5,56.5 108.5,63.2" fill="#C2571A"/>
<line x1="110" y1="50" x2="270" y2="50" stroke="currentColor" stroke-width="1" stroke-dasharray="4 3"/><line x1="210" y1="140" x2="270" y2="50" stroke="currentColor" stroke-width="1" stroke-dasharray="4 3"/>
<line x1="110" y1="50" x2="110" y2="140" stroke="currentColor" stroke-width="1" stroke-dasharray="2 3"/>
<path d="M72,140 A22,22 0 0 0 62.2,121.7" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="125" y="158" font-size="12" fill="currentColor">a (base |a|)</text><text x="46" y="92" font-size="12" fill="currentColor">b</text><text x="78" y="132" font-size="12" fill="currentColor">θ</text><text x="114" y="100" font-size="11" fill="currentColor">|b| sin θ</text><text x="160" y="30" font-size="12" fill="#C2571A">area = |a × b|</text>
</svg>
<figcaption>The parallelogram on a and b has base |a| and height |b| sin θ, so its area is |a||b| sin θ = |a × b|.</figcaption>
</figure>

<aside class="side-note x-link"><b>Explained on X:</b> <a href="https://x.com/FreyaHolmer/status/1203421083371749376">Cross product, visualized, part 2</a> · Freya Holmér (@FreyaHolmer), 2019. The length of a × b as the area of the parallelogram on a and b, and half of it for the triangle. Draw the parallelogram for θ = 30°, 90° and 150° on paper and say which has the greatest area. <i>Opens X in a new tab.</i></aside>

:::formula Areas from the cross product
Parallelogram, adjacent sides $\vec a,\vec b$: $|\vec a\times\vec b|$

Triangle, two sides $\vec a,\vec b$: $\dfrac12|\vec a\times\vec b|$

Parallelogram, diagonals $\vec d_1,\vec d_2$: $\dfrac12|\vec d_1\times\vec d_2|$
:::

For our pair that is $\sqrt{29}$ square units. Why the half for diagonals? Look at the box they span.

<figure class="fig" id="ch10-half">
<svg viewBox="0 0 330 196" role="img" aria-label="A parallelogram drawn with its two diagonals sits inside a larger parallelogram whose sides equal the diagonals; it fills half of it" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M295,80L195,162L35,116L135,34Z" class="uf" fill-opacity="0.3" stroke="none"/><path d="M325,144L65,180" stroke-width="1.4" stroke-dasharray="5 4"/><path d="M295,80L195,162" class="u" stroke-width="2.6"/><path d="M65,180L5,52" stroke-width="1.4" stroke-dasharray="5 4"/><path d="M195,162L35,116" class="u" stroke-width="2.6"/><path d="M5,52L265,16" stroke-width="1.4" stroke-dasharray="5 4"/><path d="M35,116L135,34" class="u" stroke-width="2.6"/><path d="M265,16L325,144" stroke-width="1.4" stroke-dasharray="5 4"/><path d="M135,34L295,80" class="u" stroke-width="2.6"/><path d="M295,80L35,116" stroke="#E0B400" stroke-width="2.8"/><path d="M195,162L135,34" stroke="#E0B400" stroke-width="2.8"/><text x="222" y="82" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">d₁</text><text x="186" y="134" text-anchor="start" font-size="13" fill="currentColor" stroke="none">d₂</text></svg>
<figcaption>The dashed box has sides d₁ and d₂. The parallelogram whose diagonals they are fills exactly half of it.</figcaption>
</figure>

:::skeleton Worked example: area of a triangle from its corners (3 marks)
*Find the area of the triangle with vertices $A(1,0,2)$, $B(3,1,4)$, $C(4,0,6).$*

$\overrightarrow{AB}=2\hat i+\hat j+2\hat k$ and $\overrightarrow{AC}=3\hat i+4\hat k$ [1]

$\overrightarrow{AB}\times\overrightarrow{AC}=4\hat i-2\hat j-3\hat k$ (worked out above) [1]

Area $=\dfrac12\sqrt{16+4+9}$ [1]

$$\boxed{\frac{\sqrt{29}}{2}\text{ sq. units}}$$
:::

```ng-draw
id: draw-parallelogram
title: Draw the parallelogram on a and b
svg: ref: notes#ch10-parallelogram
time: 2
```

```ng-video
id: video-cross-product
title: The cross product as an area with a direction
youtube: https://www.youtube.com/watch?v=eu6i7WJeinw
channel: 3Blue1Brown
note: It begins in two dimensions, where only the area and its sign matter, then moves to three. Draw the parallelogram with $\vec a\times\vec b$ standing on it at a right angle.
```

```ng-numerical
id: num-triangle-area
title: Area of a triangle from two sides
question: In triangle $ABC$, $\overrightarrow{AB}={{p}}\hat i+{{q}}\hat j$ and $\overrightarrow{AC}={{r}}\hat j+{{s}}\hat k$. Find the area of the triangle.
var: p | 2 | 5 | 1
var: q | 2 | 5 | 1
var: r | 2 | 5 | 1
var: s | 2 | 5 | 1
answer: sqrt((q*s)^2+(p*s)^2+(p*r)^2)/2
unit: sq. units
dp: 2
step: Expand the determinant: $\overrightarrow{AB}\times\overrightarrow{AC}={{q*s:0}}\hat i-{{p*s:0}}\hat j+{{p*r:0}}\hat k$
step: Magnitude $=\sqrt{ {{(q*s)^2+(p*s)^2+(p*r)^2:0}} }={{sqrt((q*s)^2+(p*s)^2+(p*r)^2):3}}$
step: Triangle = **half** the parallelogram: area $=$ **{{sqrt((q*s)^2+(p*s)^2+(p*r)^2)/2:2}} sq. units**
```

**In one breath:** |a × b| is the parallelogram on the two sides. Halve it for a triangle, and halve it when diagonals are given.

## Both products together

*NCERT Exercise 10.4 · Miscellaneous Exercise*

Turn one vector and watch both products. As the part along shrinks, the part across grows.

```ng-graph
id: graph-along-across
title: Along and across as the angle opens
x: angle (degrees) | 0 | 180
y: value of product | -30 | 30
curve: a·b | p*q*cos(x*pi/180)
curve: size of a×b | p*q*sin(x*pi/180)
slider: p | length of a | 1 | 5 | 1 | 3
slider: q | length of b | 1 | 6 | 1 | 5
preset: Our pair | p=3, q=5
preset: Unit vectors | p=1, q=1
note: At 45° the two are equal. At 90° one is zero and the other is greatest. Near 21° read off 14 and about 5.4: our pair.
```

Since $\cos^2\theta+\sin^2\theta=1$, the two always fit together:

:::formula Lagrange's identity
$|\vec a\times\vec b|^2+(\vec a\cdot\vec b)^2=|\vec a|^2|\vec b|^2$
:::

Our pair agrees: $29+14^2$ is 225, and so is $3^2\times5^2.$ Given any three of the four quantities, you can find the fourth.

:::tip From the cross product, two angles
$\sin\theta=\dfrac12$ fits $30°$ and $150°$. So $|\vec a\times\vec b|$ fixes $\vec a\cdot\vec b$ only up to sign, unless you are told the angle is acute.
:::

```ng-compare
id: dot-vs-cross
title: Dot product vs cross product
cols: Dot product: a·b | Cross product: a×b
row: Measures | the part along | the part across
row: Result | a scalar | a vector perpendicular to both
row: Size | $\lvert\vec a\rvert\lvert\vec b\rvert\cos\theta$ | $\lvert\vec a\rvert\lvert\vec b\rvert\sin\theta$
row: In components | $a_1b_1+a_2b_2+a_3b_3$ | a $3\times3$ determinant with $\hat i,\hat j,\hat k$ in row 1
row: Order | $\vec a\cdot\vec b=\vec b\cdot\vec a$ | $\vec a\times\vec b=-\,\vec b\times\vec a$
row: Zero when | $\vec a\perp\vec b$ | $\vec a\parallel\vec b$
row: Used for | angle, projection, right angles | area, a perpendicular vector
```

```ng-mnemonic
id: dot-cos-cross-sin
title: Dot or cross?
trick: **Dot goes with cos, cross goes with sin**
meaning: Dot: $\lvert\vec a\rvert\lvert\vec b\rvert\cos\theta$, a **number**; zero when the vectors are **perpendicular**.
meaning: Cross: magnitude $\lvert\vec a\rvert\lvert\vec b\rvert\sin\theta$, a **vector**; zero when the vectors are **parallel**.
prompt: Which product is zero for perpendicular vectors, and which for parallel vectors?
```

The scalar triple product is not in the 2026–27 syllabus.

```ng-fill
id: fill-which-product
title: Which product answers it?
cols: The question asks for | Use
row: the angle between two lines | [[dot]]
row: the area of a triangle | [[cross, then half]]
row: λ that makes two vectors perpendicular | [[dot = 0]]
row: a vector at right angles to two others | [[cross]]
row: the length of a shadow | [[dot ÷ floor length]]
row: both $\vec a\cdot\vec b=0$ and $\vec a\times\vec b=\vec0$ | [[one of them is $\vec0$]]
```

**In one breath:** Along is the dot product, across is the cross product. Their squares add up to |a|²|b|².
