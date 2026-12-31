# Ch 3 · Motion in a Plane

On a line, a plus or a minus told the direction. In a plane, motion needs arrows, and one question: **how much this way, and how much that way?** Every arrow is two numbers, every curved path two straight motions sharing one clock.

:::tip You need from earlier
- **sin, cos, tan of an angle** (Class 10 Maths), and the theorem of Pythagoras.
- **Displacement and velocity on a line** (Chapter 2), with signs.
- **v = v₀ + at and its partners** (Chapter 2).
- **Differentiation of tⁿ** (Chapter 2).
:::

*Read alongside [NCERT Physics Part I, Chapter 3](https://ncert.nic.in/textbook/pdf/keph103.pdf). Gold is always the arrow we are looking for.*

## Six puzzles

<figure class="fig" id="six">
<svg viewBox="0 0 340 230" role="img" aria-label="Six puzzles: two walks at a right angle, a runner in the rain, a dropped and a thrown ball, a river to cross, two throws at 30 and 60 degrees, and a car on a bend" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="6" y="6" width="104" height="106" rx="8" class="uf" fill="currentColor" fill-opacity="0.05" stroke-width="1.2"/><circle cx="19" cy="19" r="9" fill="currentColor" stroke="none"/><text x="19" y="23" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">1</text><rect x="118" y="6" width="104" height="106" rx="8" class="uf" fill="currentColor" fill-opacity="0.05" stroke-width="1.2"/><circle cx="131" cy="19" r="9" fill="currentColor" stroke="none"/><text x="131" y="23" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">2</text><rect x="230" y="6" width="104" height="106" rx="8" class="uf" fill="currentColor" fill-opacity="0.05" stroke-width="1.2"/><circle cx="243" cy="19" r="9" fill="currentColor" stroke="none"/><text x="243" y="23" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">3</text><rect x="6" y="118" width="104" height="106" rx="8" class="uf" fill="currentColor" fill-opacity="0.05" stroke-width="1.2"/><circle cx="19" cy="131" r="9" fill="currentColor" stroke="none"/><text x="19" y="135" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">4</text><rect x="118" y="118" width="104" height="106" rx="8" class="uf" fill="currentColor" fill-opacity="0.05" stroke-width="1.2"/><circle cx="131" cy="131" r="9" fill="currentColor" stroke="none"/><text x="131" y="135" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">5</text><rect x="230" y="118" width="104" height="106" rx="8" class="uf" fill="currentColor" fill-opacity="0.05" stroke-width="1.2"/><circle cx="243" cy="131" r="9" fill="currentColor" stroke="none"/><text x="243" y="135" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">6</text><path d="M28,88L82.6,88" stroke-width="2.2"/><path d="M88,88L79,92L79,84Z" stroke="none" fill="currentColor"/><path d="M88,88L88,48.4" stroke-width="2.2"/><path d="M88,43L92,52L84,52Z" stroke="none" fill="currentColor"/><text x="58" y="102" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">4 km</text><text x="97" y="70" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">3</text><text x="66" y="30" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">3 and 4?</text><path d="M128,34L128,45.7" stroke-width="1.2" class="u"/><path d="M128,50L124.8,42.8L131.2,42.8Z" stroke="none" class="uf" fill="currentColor"/><path d="M146,34L146,45.7" stroke-width="1.2" class="u"/><path d="M146,50L142.8,42.8L149.2,42.8Z" stroke="none" class="uf" fill="currentColor"/><path d="M164,34L164,45.7" stroke-width="1.2" class="u"/><path d="M164,50L160.8,42.8L167.2,42.8Z" stroke="none" class="uf" fill="currentColor"/><path d="M182,34L182,45.7" stroke-width="1.2" class="u"/><path d="M182,50L178.8,42.8L185.2,42.8Z" stroke="none" class="uf" fill="currentColor"/><path d="M200,34L200,45.7" stroke-width="1.2" class="u"/><path d="M200,50L196.8,42.8L203.2,42.8Z" stroke="none" class="uf" fill="currentColor"/><path d="M214,34L214,45.7" stroke-width="1.2" class="u"/><path d="M214,50L210.8,42.8L217.2,42.8Z" stroke="none" class="uf" fill="currentColor"/><circle cx="168" cy="72" r="6" class="uf" fill="currentColor" fill-opacity="0.4" stroke-width="1.2"/><path d="M168,78L168,94" stroke-width="2"/><path d="M168,94L160,104" stroke-width="2"/><path d="M168,94L177,103" stroke-width="2"/><path d="M168,83L180,79" stroke-width="2"/><path d="M180,79L180,58M164,62Q180,46 196,62Z" stroke-width="1.6"/><text x="200" y="92" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">which</text><text x="200" y="105" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">way?</text><path d="M240,46L276,46" stroke-width="2"/><circle cx="279" cy="40" r="5" class="uf" fill="currentColor" fill-opacity="0.5" stroke-width="1.2"/><path d="M282,42Q308,48 314,88" stroke-width="1.1" stroke-dasharray="3 3"/><path d="M279,50L279,88" stroke-width="1.1" stroke-dasharray="3 3"/><path d="M240,94L326,94" stroke-width="1.2"/><text x="290" y="26" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">which first?</text><rect x="14" y="140" width="88" height="56" rx="0" class="uf" fill="currentColor" fill-opacity="0.16" stroke-width="0"/><path d="M14,140L102,140" stroke-width="1.6"/><path d="M14,196L102,196" stroke-width="1.6"/><path d="M24,168L54.6,168" stroke-width="1.6" class="u"/><path d="M60,168L51,172.1L51,163.9Z" stroke="none" class="uf" fill="currentColor"/><circle cx="80" cy="186" r="5" class="uf" fill="currentColor" fill-opacity="0.6" stroke-width="1.2"/><path d="M72,192Q76,196 80,192T88,192" stroke-width="1.4"/><text x="58" y="215" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">quickest way?</text><text x="66" y="134" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">river</text><path d="M124,200L216,200" stroke-width="1.2"/><path d="M128,200L131.2,198.4L134.5,197L137.8,195.7L141,194.5L144.2,193.5L147.5,192.6L150.8,191.8L154,191.2L157.2,190.7L160.5,190.4L163.8,190.2L167,190.1L170.2,190.2L173.5,190.4L176.8,190.7L180,191.2L183.2,191.8L186.5,192.6L189.8,193.5L193,194.5L196.2,195.7L199.5,197L202.8,198.4L206,200" stroke-width="1.8"/><path d="M128,200L131.2,195.3L134.5,190.9L137.8,187L141,183.5L144.2,180.4L147.5,177.7L150.8,175.4L154,173.6L157.2,172.1L160.5,171.1L163.8,170.5L167,170.3L170.2,170.5L173.5,171.1L176.8,172.1L180,173.6L183.2,175.4L186.5,177.7L189.8,180.4L193,183.5L196.2,187L199.5,190.9L202.8,195.3L206,200" stroke-width="1.8" class="u"/><text x="196" y="168" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">60°</text><text x="170" y="212" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">30°</text><text x="180" y="136" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">which farther?</text><path d="M242,210L242,190Q242,150 282,150L330,150" stroke-width="1.2"/><path d="M268,210L268,196Q268,176 288,176L330,176" stroke-width="1.2"/><g transform="rotate(-45 258 167)"><rect x="247" y="161" width="22" height="12" rx="3" class="uf" fill="currentColor" fill-opacity="0.5"/></g><text x="302" y="196" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">40 km/h</text><text x="302" y="212" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">a = 0?</text>
</svg>
<figcaption>Six puzzles. In each, two directions are at work at the same time.</figcaption>
</figure>

1. You walk 4 km, then 3 km. How far from the start are you?
2. Rain falls straight down. You run. Which way should the umbrella lean?
3. One ball is dropped, another thrown sideways at the same moment. Which lands first?
4. Which way must you aim to cross a flowing river in the **least time**?
5. Two balls start at the same speed, at 30° and at 60°. Which goes farther?
6. A car takes a bend at a steady 40 km/h. Is it accelerating?

```ng-explain
id: six-guess
prompt: On paper, write 1 to 6 with a guess for each. Leave a line free under every guess.
lines: 3
answer: Keep the page. The section “The six puzzles, answered” returns to all of them.
```

**In one breath:** Two directions at once: that is all that is new here.

## A number or an arrow?

<figure class="fig" id="what">
<svg viewBox="0 0 340 170" role="img" aria-label="A vector drawn as an arrow to scale, with tail, head and length; two equal arrows and one of the same length in another direction" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M24,120L129.5,49" stroke-width="2.6" class="u"/><path d="M134,46L128.8,54.4L124.3,47.7Z" stroke="none" class="uf" fill="currentColor"/><text x="18" y="138" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">tail</text><text x="140" y="44" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">head</text><text x="66" y="76" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><text x="26" y="160" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">length = size</text><path d="M174,16L174,160" stroke-width="0.8" stroke-dasharray="2 4"/><path d="M192,72L235.5,43" stroke-width="2.2" class="u"/><path d="M240,40L234.8,48.4L230.3,41.6Z" stroke="none" class="uf" fill="currentColor"/><path d="M252,84L295.5,55" stroke-width="2.2" class="u"/><path d="M300,52L294.8,60.4L290.3,53.6Z" stroke="none" class="uf" fill="currentColor"/><path d="M200,140L234.4,101" stroke-width="2.2"/><path d="M238,97L235.1,106.4L229,101.1Z" stroke="none" fill="currentColor"/><text x="212" y="46" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><text x="290" y="76" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">B</text><text x="230" y="130" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">C</text><text x="316" y="120" font-size="12.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">A = B</text><text x="326" y="150" font-size="11.5" text-anchor="end" fill="currentColor" stroke="none">C is not equal</text>
</svg>
<figcaption>Left: an arrow drawn to scale. Right: A and B are equal, C is not.</figcaption>
</figure>

A **[[scalar]]** is complete with a number and a unit: mass, time, temperature, distance, speed, energy. A **[[vector]]** needs a [[magnitude]] **and** a direction, and it **adds by the triangle law**: displacement, velocity, acceleration, force.

The last condition matters: electric current has a direction, yet two currents that meet add as numbers. It is a scalar.

In print a vector is a bold letter, **A**. On paper write $\vec A$. Its size is $|\vec A|$ or plain A.

```ng-fill
id: sort-sv
title: Scalar or vector?
cols: Quantity | Which?
row: Acceleration | [[vector]]
row: Work | [[scalar]]
row: Impulse | [[vector]]
row: Density | [[scalar]]
row: Path length | [[scalar]]
row: Relative velocity | [[vector]]
```

**In one breath:** A vector has size and direction, and adds head to tail.

## Equal arrows

Two vectors are **equal** if they have the same size and the same direction. Where they start does not matter: you may slide an arrow anywhere.

:::tip Same length is not enough
Two cars at 60 km/h, one going north and one east, have equal speeds but **unequal velocities**.
:::

```ng-explain
id: equal-check
prompt: Can two vectors of different sizes add up to zero? Can three?
lines: 2
answer: Two cannot: they would have to be equal and opposite. Three can, if they form a closed triangle.
```

**In one breath:** Slide an arrow freely, never turn it.

## Where is it, in a plane?

```ng-figure
id: disp
title: Position and displacement
svg:
<svg viewBox="0 0 340 206" role="img" aria-label="Origin O, position vectors r and r prime to P and P prime, and the displacement from P to P prime beside a curved path" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M36,180L322,180" stroke-width="1.2"/><path d="M36,180L36,16" stroke-width="1.2"/><text x="326" y="184" font-size="12" text-anchor="start" font-style="italic" fill="currentColor" stroke="none">x</text><text x="36" y="12" font-size="12" text-anchor="middle" font-style="italic" fill="currentColor" stroke="none">y</text><text x="26" y="192" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">O</text><path d="M110,62C150,8 190,120 220,40S300,60 282,108" stroke-width="1.4" stroke-dasharray="4 4"/><path d="M36,180L105.1,69.6" stroke-width="2.2"/><path d="M108,65L106.7,74.8L99.8,70.5Z" stroke="none" fill="currentColor"/><path d="M36,180L272.8,111.5" stroke-width="2.2"/><path d="M278,110L270.5,116.4L268.2,108.6Z" stroke="none" fill="currentColor"/><path d="M110,62L271.8,104.6" stroke-width="3" stroke="#E0B400"/><path d="M277,106L267.3,107.6L269.3,99.8Z" stroke="none" fill="#E0B400"/><circle cx="110" cy="62" r="3.6" fill="currentColor" stroke="none"/><circle cx="282" cy="108" r="3.6" fill="currentColor" stroke="none"/><text x="102" y="54" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">P</text><text x="296" y="114" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">P′</text><text x="60" y="118" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">r</text><text x="170" y="160" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">r′</text><text x="176" y="98" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Δr</text>
</svg>
caption: The dashed line is the path. Δr knows only its two ends.
part: 90, 94 | Position r | From the origin O to the body at time t.
part: 215, 129 | Position r′ | From the same origin, a little later.
part: 232, 96 | Displacement Δr | From the first place straight to the second.
```

The **[[position vector|position-vector]]** $\vec r$ runs from the origin to the body. The **[[displacement]]** runs from the old place to the new one:

$$\Delta\vec r=\vec r^{\,\prime}-\vec r$$

Many paths join P and P′, but they all share one displacement. So its size is **never more than the path length**, and equal to it only on a straight way without turning back.

```ng-numerical
id: half-lap
title: Half way round
question: A skater goes from one end of a diameter to the other along the edge of a round rink of radius {{r}} m. How much longer is the path than the displacement?
var: r | 20 | 100 | 10
answer: pi*r-2*r
unit: m
dp: 1
tol: 1
step: Path: $\pi r={{pi*r:1}}$ m
step: Displacement: $2r={{2*r}}$ m, straight across
step: Difference: **{{pi*r-2*r:1}} m**
```

**In one breath:** Displacement is the straight arrow from the first place to the last.

## Stretch it, flip it

<figure class="fig" id="scale">
<svg viewBox="0 0 340 150" role="img" aria-label="Vector A, twice A in the same direction, and minus A and minus one and a half A in the opposite direction" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M30,100L67,44.5" stroke-width="2.2" class="u"/><path d="M70,40L68.4,49.7L61.6,45.2Z" stroke="none" class="uf" fill="currentColor"/><text x="36" y="64" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><path d="M92,130L169,14.5" stroke-width="2.2" class="u"/><path d="M172,10L170.4,19.7L163.6,15.2Z" stroke="none" class="uf" fill="currentColor"/><text x="118" y="62" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">2A</text><path d="M220,40L183,95.5" stroke-width="2.2"/><path d="M180,100L181.6,90.3L188.4,94.8Z" stroke="none" fill="currentColor"/><text x="182" y="60" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−A</text><path d="M300,25L243,110.5" stroke-width="2.2"/><path d="M240,115L241.6,105.3L248.4,109.8Z" stroke="none" fill="currentColor"/><text x="284" y="88" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">−1.5 A</text>
</svg>
<figcaption>Multiplying by 2, by −1 and by −1.5.</figcaption>
</figure>

Multiply a vector by a number λ:

- λ positive: the length becomes λ times, the direction stays.
- λ negative: the length becomes |λ| times and the arrow **flips**.

With a unit, λ makes a new quantity: velocity × time = displacement.

```ng-explain
id: scale-check
prompt: A car has the velocity 20 m s⁻¹ to the east. Describe in words −3 s times this vector.
lines: 2
answer: 60 m to the west. The unit is now metres, so it is a displacement.
```

**In one breath:** A number changes the length; a minus turns the arrow round.

## Head to tail

<figure class="fig" id="triangle">
<svg viewBox="0 0 340 176" role="img" aria-label="Head to tail: A then B, and B then A, both give the same resultant R" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,140L104.7,121.2" stroke-width="2.2" class="u"/><path d="M110,120L102.1,125.9L100.3,118Z" stroke="none" class="uf" fill="currentColor"/><path d="M110,120L138.1,45.1" stroke-width="2.2"/><path d="M140,40L140.6,49.8L133,47Z" stroke="none" fill="currentColor"/><path d="M20,140L135.9,43.5" stroke-width="3" stroke="#E0B400"/><path d="M140,40L135.7,48.9L130.5,42.7Z" stroke="none" fill="#E0B400"/><circle cx="20" cy="140" r="3" fill="currentColor" stroke="none"/><path d="M186,140L214.1,65.1" stroke-width="2.2" class="u"/><path d="M216,60L216.6,69.8L209,67Z" stroke="none" class="uf" fill="currentColor"/><path d="M216,60L300.7,41.2" stroke-width="2.2"/><path d="M306,40L298.1,45.9L296.3,38Z" stroke="none" fill="currentColor"/><path d="M186,140L301.9,43.5" stroke-width="3" stroke="#E0B400"/><path d="M306,40L301.7,48.9L296.5,42.7Z" stroke="none" fill="#E0B400"/><circle cx="186" cy="140" r="3" fill="currentColor" stroke="none"/><text x="76" y="150" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><text x="136" y="86" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">B</text><text x="66" y="84" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">R</text><text x="192" y="96" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">B</text><text x="256" y="36" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><text x="254" y="104" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">R</text><text x="76" y="170" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">A then B</text><text x="246" y="170" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">B then A</text>
</svg>
<figcaption>Either order leads from the same start to the same end.</figcaption>
</figure>

To add, put the tail of the second arrow on the head of the first. The sum, or **[[resultant]]**, goes from the first tail to the last head. This is the **[[triangle law|triangle-law]]**.

4 km east, then 3 km north, and you are √(4² + 3²) = 5 km from the start. The order does not matter:

$$\vec A+\vec B=\vec B+\vec A$$

Neither does the grouping: $(\vec A+\vec B)+\vec C=\vec A+(\vec B+\vec C)$.

```ng-video
id: video-add
title: Vector addition & magnitude | Grade 11 | Physics | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=eGEXXPZiiBc
channel: Khan Academy India - English
note: Then draw 4 cm east and 3 cm north with a ruler, join start to end, and measure. You should find 5 cm.
```

```ng-explain
id: meaning-check
prompt: Which of these make sense? (a) 5 kg + 2 s (b) 3 m s⁻¹ + a velocity vector (c) 2 kg × an acceleration vector (d) velocity + force
lines: 2
answer: Only (c). You may add only quantities of the same kind, scalar to scalar or vector to vector. You may multiply unlike ones.
```

**In one breath:** Tail on head, then draw from the very start to the very end.

## The parallelogram

<figure class="fig" id="para">
<svg viewBox="0 0 340 180" role="img" aria-label="Parallelogram: A and B from one point, the diagonal is the resultant" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M60,140L194.6,140" stroke-width="2.2" class="u"/><path d="M200,140L191,144.1L191,135.9Z" stroke="none" class="uf" fill="currentColor"/><path d="M60,140L109.5,44.8" stroke-width="2.2"/><path d="M112,40L111.4,49.9L104.3,46.1Z" stroke="none" fill="currentColor"/><path d="M200,140L252,40" stroke-width="1.2" stroke-dasharray="4 3"/><path d="M112,40L252,40" stroke-width="1.2" stroke-dasharray="4 3"/><path d="M60,140L245.2,43.5" stroke-width="3" stroke="#E0B400"/><path d="M250,41L243.9,48.8L240.1,41.6Z" stroke="none" fill="#E0B400"/><circle cx="60" cy="140" r="3" fill="currentColor" stroke="none"/><text x="134" y="158" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><text x="74" y="84" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">B</text><text x="176" y="96" font-size="14" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">R</text><text x="48" y="146" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">O</text><path d="M84,140A24,24 0 0 0 71.1,118.7" stroke-width="1.2"/><text x="100" y="130" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">θ</text>
</svg>
<figcaption>Both arrows leave from O. The diagonal from O is the sum.</figcaption>
</figure>

When two arrows start at the **same point**, as two forces on a hook do, finish the [[parallelogram]]. The diagonal from the common point is the resultant: the **[[parallelogram law|parallelogram-law]]**. The far side is just B moved along, so this *is* the triangle law.

:::tip Do not mix the two pictures
Triangle: **tail to head**. Parallelogram: **tail to tail**. Joining the wrong ends gives A − B.
:::

```ng-explain
id: para-check
prompt: Draw two arrows of 4 cm, 60° apart, from one point. Complete the figure and measure the diagonal and its angle.
lines: 2
answer: About 6.9 cm, at 30° to each. Equal arrows are bisected by their resultant.
```

**In one breath:** Tails together: the diagonal between them is the sum.

## When nothing is left

<figure class="fig" id="null">
<svg viewBox="0 0 340 150" role="img" aria-label="Five arrows head to tail that close on themselves: their sum is the zero vector" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M110,120L204.6,123.8" stroke-width="2.2" class="u"/><path d="M210,124L200.8,127.7L201.2,119.6Z" stroke="none" class="uf" fill="currentColor"/><path d="M210,124L246.9,70.4" stroke-width="2.2" class="u"/><path d="M250,66L248.2,75.7L241.6,71.1Z" stroke="none" class="uf" fill="currentColor"/><path d="M250,66L180.6,22.9" stroke-width="2.2" class="u"/><path d="M176,20L185.8,21.3L181.5,28.2Z" stroke="none" class="uf" fill="currentColor"/><path d="M176,20L101,51.9" stroke-width="2.2" class="u"/><path d="M96,54L102.7,46.8L105.9,54.2Z" stroke="none" class="uf" fill="currentColor"/><path d="M96,54L108.9,114.7" stroke-width="2.2"/><path d="M110,120L104.2,112L112.1,110.4Z" stroke="none" fill="currentColor"/><circle cx="110" cy="120" r="4" fill="currentColor" stroke="none"/><text x="92" y="136" font-size="12" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">start = end</text><text x="172" y="82" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">sum = 0</text>
</svg>
<figcaption>A closed walk. All five arrows add up to zero.</figcaption>
</figure>

Walk around and come home: the displacement is the **null vector** or **[[zero vector|zero-vector]]**, size 0, no direction of its own.

$$\vec A+(-\vec A)=\vec 0$$

```ng-numerical
id: closed-park
title: Out, round and back
question: A cyclist rides from the centre of a round park of radius {{r}} km to its edge, a quarter of the way round, and back to the centre, in {{t}} min. What is the average speed in km/h?
var: r | 0.5 | 2 | 0.5
var: t | 10 | 30 | 5
answer: (2*r+pi*r/2)/(t/60)
unit: km/h
dp: 1
tol: 1
step: Path: $r+\dfrac{\pi r}{2}+r={{2*r+pi*r/2:2}}$ km
step: Average speed: **{{(2*r+pi*r/2)/(t/60):1}} km/h**
step: Net displacement: zero, so the average **velocity** is zero.
```

**In one breath:** Arrows that close make the zero vector.

## Taking away

<figure class="fig" id="minus">
<svg viewBox="0 0 340 186" role="img" aria-label="A minus B in two ways: add minus B to A, or draw from the head of B to the head of A" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M24,120L128.6,120" stroke-width="2.2" class="u"/><path d="M134,120L125,124L125,116Z" stroke="none" class="uf" fill="currentColor"/><path d="M134,120L105.9,45.1" stroke-width="2.2"/><path d="M104,40L111,47L103.4,49.8Z" stroke="none" fill="currentColor"/><path d="M24,120L98.2,46.8" stroke-width="3" stroke="#E0B400"/><path d="M102,43L98.4,52.2L92.7,46.4Z" stroke="none" fill="#E0B400"/><text x="80" y="138" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><text x="130" y="76" font-size="14" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">−B</text><text x="34" y="72" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A − B</text><path d="M196,120L300.6,120" stroke-width="2.2" class="u"/><path d="M306,120L297,124L297,116Z" stroke="none" class="uf" fill="currentColor"/><path d="M196,120L224.1,45.1" stroke-width="2.2"/><path d="M226,40L226.6,49.8L219,47Z" stroke="none" fill="currentColor"/><path d="M226,40L300.2,113.2" stroke-width="3" stroke="#E0B400"/><path d="M304,117L294.7,113.6L300.4,107.8Z" stroke="none" fill="#E0B400"/><text x="250" y="138" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><text x="198" y="76" font-size="14" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">B</text><text x="278" y="76" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">A − B</text><text x="80" y="172" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">add the flipped B</text><text x="250" y="172" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">from head of B to head of A</text><path d="M166,24L166,152" stroke-width="0.8" stroke-dasharray="2 4"/>
</svg>
<figcaption>Two ways to the same A − B.</figcaption>
</figure>

To subtract, flip and add:

$$\vec A-\vec B=\vec A+(-\vec B)$$

Or draw both from one point: A − B runs **from the head of B to the head of A**. You will need this for every *change*: Δr and Δv are always “new minus old”.

```ng-explain
id: turn-dv
prompt: A car goes east at 10 m s⁻¹, turns, and goes north at 10 m s⁻¹. Draw both velocities from one point. How big is Δv, and which way does it point?
lines: 3
answer: From the head of “east” to the head of “north”: 14.1 m s⁻¹, towards the north-west. The speed did not change, but the velocity did.
```

**In one breath:** New minus old: from the head of the old to the head of the new.

## How big can a sum be?

<figure class="fig" id="limits">
<svg viewBox="0 0 340 170" role="img" aria-label="Arrows of 4 and 3 units: in line they give 7, at a right angle 5, opposite 1" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,30L102.6,30" stroke-width="2.2" class="u"/><path d="M108,30L99,34L99,25.9Z" stroke="none" class="uf" fill="currentColor"/><path d="M108,30L168.6,30" stroke-width="2.2"/><path d="M174,30L165,34L165,25.9Z" stroke="none" fill="currentColor"/><path d="M20,48L168.6,48" stroke-width="3" stroke="#E0B400"/><path d="M174,48L165,52L165,44Z" stroke="none" fill="#E0B400"/><text x="192" y="46" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">0°: 7</text><path d="M20,142L102.6,142" stroke-width="2.2" class="u"/><path d="M108,142L99,146.1L99,137.9Z" stroke="none" class="uf" fill="currentColor"/><path d="M108,142L108,81.4" stroke-width="2.2"/><path d="M108,76L112,85L104,85Z" stroke="none" fill="currentColor"/><path d="M20,142L102.7,80.2" stroke-width="3" stroke="#E0B400"/><path d="M107,77L102.2,85.6L97.4,79.1Z" stroke="none" fill="#E0B400"/><text x="118" y="116" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">90°: 5</text><text x="64" y="158" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">4</text><text x="118" y="136" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">3</text><path d="M200,110L282.6,110" stroke-width="2.2" class="u"/><path d="M288,110L279,114L279,106Z" stroke="none" class="uf" fill="currentColor"/><path d="M288,122L227.4,122" stroke-width="2.2"/><path d="M222,122L231,118L231,126Z" stroke="none" fill="currentColor"/><path d="M200,142L216.6,142" stroke-width="3" stroke="#E0B400"/><path d="M222,142L213,146.1L213,137.9Z" stroke="none" fill="#E0B400"/><text x="232" y="146" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">180°: 1</text>
</svg>
<figcaption>The same two arrows, 4 and 3, at three angles.</figcaption>
</figure>

The sum of 4 and 3 is anything from 1 to 7. The angle decides:

:::formula Limits of a resultant
$$|A-B|\le|\vec A+\vec B|\le A+B$$

Largest at 0°, smallest at 180°. The difference obeys the same limits.
:::

```ng-graph
id: sum-graph
title: The same arrows, any angle
x: angle θ (degrees) | 0 | 180
y: size of the sum | 0 | 14
curve: resultant | sqrt(A^2+B^2+2*A*B*cos(x*pi/180))
slider: A | size of A | 1 | 7 | 0.5 | 4
slider: B | size of B | 1 | 7 | 0.5 | 3
preset: 4 and 3 | A=4, B=3
preset: two equal | A=5, B=5
note: For two equal arrows look at 120°: the sum is as long as each of them. At 180° nothing is left.
```

```ng-explain
id: limits-check
prompt: Can forces of 3 N, 4 N and 8 N keep a body in balance?
lines: 2
answer: No. 3 and 4 together give at most 7 N, never enough to cancel 8 N.
```

**In one breath:** A sum lies between the difference and the total of the sizes.

## The law of cosines

```ng-figure
id: cosine
title: Two arrows at any angle
svg:
<svg viewBox="0 0 340 200" role="img" aria-label="Parallelogram OPSQ with the perpendicular SN to the line OP extended" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M160,160L240,160L240,50Z" stroke-width="0.8" fill="#E0B400" fill-opacity="0.22"/><path d="M30,160L154.6,160" stroke-width="2.2" class="u"/><path d="M160,160L151,164.1L151,155.9Z" stroke="none" class="uf" fill="currentColor"/><path d="M30,160L106.8,54.4" stroke-width="2.2"/><path d="M110,50L108,59.7L101.4,54.9Z" stroke="none" fill="currentColor"/><path d="M30,160L234.2,54" stroke-width="3" stroke="#E0B400"/><path d="M239,51.5L232.9,59.2L229.1,52.1Z" stroke="none" fill="#E0B400"/><path d="M160,160L240,50" stroke-width="1.4" stroke-dasharray="4 3"/><path d="M110,50L240,50" stroke-width="1.4" stroke-dasharray="4 3"/><path d="M160,160L262,160" stroke-width="1.1" stroke-dasharray="3 3"/><path d="M240,50L240,160" stroke-width="1.4"/><path d="M231,160L231,151L240,151" stroke-width="1"/><path d="M54,160A24,24 0 0 0 44.1,140.6" stroke-width="1.2"/><path d="M182,160A22,22 0 0 0 172.9,142.2" stroke-width="1.2"/><text x="64" y="152" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">θ</text><text x="192" y="152" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">θ</text><text x="20" y="166" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">O</text><text x="158" y="178" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">P</text><text x="246" y="46" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">S</text><text x="104" y="42" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Q</text><text x="244" y="178" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">N</text><text x="90" y="178" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><text x="54" y="100" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">B</text><text x="136" y="96" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">R</text><text x="248" y="110" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">B sin θ</text><text x="202" y="192" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">B cos θ</text>
</svg>
caption: Drop a perpendicular from S. OS is the long side of the triangle ONS.
part: 218, 128 | Triangle PNS | Its long side is B, so PN = B cos θ and SN = B sin θ.
part: 190, 76 | OS = R | By Pythagoras: ON² + SN².
part: 122, 160 | OP = A | ON is A + B cos θ.
```

$$R^2=(A+B\cos\theta)^2+(B\sin\theta)^2$$

:::formula Resultant of two vectors
$$R=\sqrt{A^2+B^2+2AB\cos\theta}$$

$$\tan\alpha=\frac{B\sin\theta}{A+B\cos\theta}$$

θ = angle between A and B, drawn tail to tail; α = angle between R and A.
:::

This is the **[[law of cosines|law-of-cosines]]**.

```ng-derive
id: derive-cosine
title: Size and direction of A + B
prompt: Two vectors A and B make an angle θ. Derive the size of their resultant and the angle α it makes with A.
time: 7
check: Parallelogram drawn, SN perpendicular to OP extended | 1
check: $ON=A+B\cos\theta$ and $SN=B\sin\theta$ | 1
check: $R^2=ON^2+SN^2$, so $R=\sqrt{A^2+B^2+2AB\cos\theta}$ | 1
check: $\tan\alpha=\dfrac{SN}{ON}=\dfrac{B\sin\theta}{A+B\cos\theta}$ | 1
```

```ng-numerical
id: cosine-num
title: Any angle
question: Two velocities of {{a}} m s⁻¹ and {{b}} m s⁻¹ make an angle of 60°. What is the size of their resultant?
var: a | 3 | 12 | 1
var: b | 3 | 12 | 1
answer: sqrt(a*a+b*b+a*b)
unit: m s⁻¹
dp: 2
tol: 1
step: $\cos60^\circ=\tfrac12$, so $2AB\cos\theta={{a*b}}$
step: $R=\sqrt{ {{a*a}}+{{b*b}}+{{a*b}} }=$ **{{sqrt(a*a+b*b+a*b):2}} m s⁻¹**
```

**In one breath:** R² = A² + B² + 2AB cos θ, with θ between the tails.

## Two equal pulls

<figure class="fig" id="equalpulls">
<svg viewBox="0 0 340 170" role="img" aria-label="Two equal pulls at a small, a right and a wide angle: the resultant bisects the angle and shrinks" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M62,130L81.4,76.8" stroke-width="2.2" class="u"/><path d="M83.2,71.7L83.9,81.6L76.3,78.8Z" stroke="none" class="uf" fill="currentColor"/><path d="M62,130L42.6,76.8" stroke-width="2.2" class="u"/><path d="M40.8,71.7L47.7,78.8L40.1,81.6Z" stroke="none" class="uf" fill="currentColor"/><path d="M62,130L62,28.2" stroke-width="3" stroke="#E0B400"/><path d="M62,22.8L66,31.8L58,31.8Z" stroke="none" fill="#E0B400"/><circle cx="62" cy="130" r="3" fill="currentColor" stroke="none"/><text x="62" y="154" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">40°: 1.88 T</text><path d="M168,130L208,90" stroke-width="2.2" class="u"/><path d="M211.8,86.2L208.3,95.4L202.6,89.7Z" stroke="none" class="uf" fill="currentColor"/><path d="M168,130L128,90" stroke-width="2.2" class="u"/><path d="M124.2,86.2L133.4,89.7L127.7,95.4Z" stroke="none" class="uf" fill="currentColor"/><path d="M168,130L168,54.7" stroke-width="3" stroke="#E0B400"/><path d="M168,49.3L172.1,58.3L163.9,58.3Z" stroke="none" fill="#E0B400"/><circle cx="168" cy="130" r="3" fill="currentColor" stroke="none"/><text x="168" y="154" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">90°: 1.41 T</text><path d="M278,130L327,101.7" stroke-width="2.2" class="u"/><path d="M331.7,99L325.9,107L321.9,100Z" stroke="none" class="uf" fill="currentColor"/><path d="M278,130L229,101.7" stroke-width="2.2" class="u"/><path d="M224.3,99L234.1,100L230.1,107Z" stroke="none" class="uf" fill="currentColor"/><path d="M278,130L278,78.4" stroke-width="3" stroke="#E0B400"/><path d="M278,73L282.1,82L273.9,82Z" stroke="none" fill="#E0B400"/><circle cx="278" cy="130" r="3" fill="currentColor" stroke="none"/><text x="278" y="154" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">120°: 1 T</text>
</svg>
<figcaption>The same pull T twice, at 40°, 90° and 120°.</figcaption>
</figure>

Put A = B = T into the formula, and use $1+\cos\theta=2\cos^2\tfrac\theta2$:

:::formula Two equal vectors
$$R=2T\cos\frac{\theta}{2}$$

It lies half way between the two.
:::

At 120° the resultant is just T. A broken leg is held this way: one cord over pulleys pulls twice with the same T, and the total changes only with the **angle**.

```ng-numerical
id: sling
title: One cord, two pulls
question: A cord with a tension of {{T}} N pulls a splint twice, the two parts making an angle of {{q}}°. What is the total pull?
var: T | 30 | 60 | 5
var: q | 40 | 120 | 20
answer: 2*T*cos(q/2*pi/180)
unit: N
dp: 1
tol: 1
step: $R=2T\cos\dfrac\theta2=2\times{{T}}\times\cos{{q/2}}^\circ$
step: $=$ **{{2*T*cos(q/2*pi/180):1}} N**, half way between the two parts
```

**In one breath:** Equal arrows: twice one of them, times the cosine of half the angle.

## One step along each axis

<figure class="fig" id="unit">
<svg viewBox="0 0 340 190" role="img" aria-label="Unit vectors i and j, and the vector 4 i plus 3 j drawn on a grid" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M96,160L96,16" stroke-width="0.4" stroke-dasharray="1 4"/><path d="M132,160L132,16" stroke-width="0.4" stroke-dasharray="1 4"/><path d="M168,160L168,16" stroke-width="0.4" stroke-dasharray="1 4"/><path d="M204,160L204,16" stroke-width="0.4" stroke-dasharray="1 4"/><path d="M240,160L240,16" stroke-width="0.4" stroke-dasharray="1 4"/><path d="M276,160L276,16" stroke-width="0.4" stroke-dasharray="1 4"/><path d="M60,124L290.4,124" stroke-width="0.4" stroke-dasharray="1 4"/><path d="M60,88L290.4,88" stroke-width="0.4" stroke-dasharray="1 4"/><path d="M60,52L290.4,52" stroke-width="0.4" stroke-dasharray="1 4"/><path d="M60,16L290.4,16" stroke-width="0.4" stroke-dasharray="1 4"/><path d="M60,160L297.6,160" stroke-width="1.1"/><path d="M60,160L60,12.4" stroke-width="1.1"/><path d="M60,160L198.6,160" stroke-width="1.8" class="u"/><path d="M204,160L195,164.1L195,155.9Z" stroke="none" class="uf" fill="currentColor"/><path d="M204,160L204,57.4" stroke-width="1.8" class="u"/><path d="M204,52L208.1,61L199.9,61Z" stroke="none" class="uf" fill="currentColor"/><path d="M60,160L198.7,56.2" stroke-width="3" stroke="#E0B400"/><path d="M203,53L198.2,61.6L193.4,55.1Z" stroke="none" fill="#E0B400"/><path d="M60,160L90.6,160" stroke-width="3"/><path d="M96,160L87,164.1L87,155.9Z" stroke="none" fill="currentColor"/><path d="M60,160L60,129.4" stroke-width="3"/><path d="M60,124L64,133L56,133Z" stroke="none" fill="currentColor"/><text x="77" y="177" font-size="14" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">i</text><text x="47" y="146" font-size="14" text-anchor="middle" font-weight="bold" font-style="italic" fill="currentColor" stroke="none">j</text><text x="153.6" y="177" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">4 i</text><text x="212" y="109.6" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">3 j</text><text x="121.2" y="93.4" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><text x="305.6" y="164" font-size="12" text-anchor="start" font-style="italic" fill="currentColor" stroke="none">x</text><text x="70" y="16" font-size="12" text-anchor="start" font-style="italic" fill="currentColor" stroke="none">y</text>
</svg>
<figcaption>Four steps of i, then three steps of j.</figcaption>
</figure>

A **[[unit vector|unit-vector]]** has size 1 and **no unit**; it only points. Along the axes they are $\hat i$, $\hat j$ and $\hat k$. Every vector in the plane is so many steps of each:

$$\vec A=4\hat i+3\hat j$$

The unit vector along any A is A divided by its own length:

$$\hat n=\frac{\vec A}{|\vec A|}=0.8\,\hat i+0.6\,\hat j$$

:::tip i + j is not a unit vector
Its length is √2, and it points at 45°. $\hat i-\hat j$ has the same length, at −45°.
:::

```ng-explain
id: unit-check
prompt: Find the unit vector along 5i − 12j, and check its length.
lines: 2
answer: Length 13, so (5i − 12j)/13. Check: (25 + 144)/169 = 1.
```

**In one breath:** A unit vector carries only a direction; numbers in front carry the size.

## Splitting an arrow

```ng-figure
id: comp
title: The two components of A
svg:
<svg viewBox="0 0 340 196" role="img" aria-label="Vector A at angle theta with its two components along x and y" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M44,164L320,164" stroke-width="1.1"/><path d="M44,164L44,14" stroke-width="1.1"/><path d="M44,164L250,164L250,44Z" stroke-width="0.1" class="uf" fill="currentColor" fill-opacity="0.08" stroke="none"/><path d="M44,164L244.6,164" stroke-width="2.6" class="u"/><path d="M250,164L241,168.1L241,159.9Z" stroke="none" class="uf" fill="currentColor"/><path d="M44,164L44,49.4" stroke-width="2.6" class="u"/><path d="M44,44L48,53L40,53Z" stroke="none" class="uf" fill="currentColor"/><path d="M250,164L250,44" stroke-width="1.1" stroke-dasharray="3 3"/><path d="M44,44L250,44" stroke-width="1.1" stroke-dasharray="3 3"/><path d="M44,164L244.3,47.7" stroke-width="3" stroke="#E0B400"/><path d="M249,45L243.2,53L239.2,46Z" stroke="none" fill="#E0B400"/><path d="M78,164A34,34 0 0 0 73.4,146.9" stroke-width="1.2"/><text x="90" y="157" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">θ</text><text x="150" y="84" font-size="15" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><text x="150" y="182" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A cos θ</text><text x="258" y="108" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">A sin θ</text><text x="326" y="168" font-size="12" text-anchor="start" font-style="italic" fill="currentColor" stroke="none">x</text><text x="44" y="11" font-size="12" text-anchor="middle" font-style="italic" fill="currentColor" stroke="none">y</text><path d="M241,164L241,155L250,155" stroke-width="1"/>
</svg>
caption: θ is measured from the x-axis.
part: 212, 164 | Along x | The side **next to** θ: A cos θ.
part: 44, 104 | Along y | The side **opposite** θ: A sin θ.
part: 208, 69 | The arrow itself | Both parts together are A, never more.
```

The most useful act in the chapter is **[[resolution|vector-resolution]]**: replace one slanting arrow by two along the axes, its **[[components|component]]**.

:::formula Rectangular components
$$A_x=A\cos\theta\qquad A_y=A\sin\theta$$

θ from the x-axis. A component is a number with a sign.
:::

A pull of 100 N on a trolley handle at 60° pulls forwards with only 50 N.

```ng-video
id: video-comp
title: Vector components from magnitude & direction | Grade 11 | Physics | NCERT | Khan Academy(IN accent)
youtube: https://www.youtube.com/watch?v=qLXml9hI0tU
channel: Khan Academy India - English
note: Then split 10 m s⁻¹ at 37° on paper: 8 across and 6 up.
```

```ng-mnemonic
id: cos-close
title: Cos or sin?
trick: **Cos** is **clos**e to the angle, **sin** stands **in** front of it
meaning: The component that touches the angle takes cos; the one facing it takes sin.
prompt: An angle is measured from the vertical. Does the vertical component take cos or sin?
```

```ng-numerical
id: comp-num
title: Forwards and up
question: A ball is kicked at {{v}} m s⁻¹, {{q}}° above the ground. What is the vertical component of its velocity?
var: v | 10 | 30 | 2
var: q | 20 | 70 | 5
answer: v*sin(q*pi/180)
unit: m s⁻¹
dp: 1
tol: 1.5
step: Opposite the angle: $v_y=v\sin\theta$
step: $={{v}}\times{{sin(q*pi/180):3}}=$ **{{v*sin(q*pi/180):1}} m s⁻¹**
step: Along the ground: {{v*cos(q*pi/180):1}} m s⁻¹
```

**In one breath:** Next to the angle, cos; opposite the angle, sin.

## Back to the arrow

<figure class="fig" id="quad">
<svg viewBox="0 0 340 190" role="img" aria-label="Signs of the components in the four quadrants" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M40,95L300,95" stroke-width="1.1"/><path d="M170,10L170,180" stroke-width="1.1"/><path d="M170,95L216.4,62.5" stroke-width="2.2" class="u"/><path d="M220.8,59.4L215.7,67.9L211.1,61.3Z" stroke="none" class="uf" fill="currentColor"/><text x="256" y="42" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">(+, +)</text><path d="M170,95L123.6,62.5" stroke-width="2.2" class="u"/><path d="M119.2,59.4L128.9,61.3L124.3,67.9Z" stroke="none" class="uf" fill="currentColor"/><text x="84" y="42" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">(−, +)</text><path d="M170,95L123.6,127.5" stroke-width="2.2" class="u"/><path d="M119.2,130.6L124.3,122.1L128.9,128.7Z" stroke="none" class="uf" fill="currentColor"/><text x="84" y="156" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">(−, −)</text><path d="M170,95L216.4,127.5" stroke-width="2.2" class="u"/><path d="M220.8,130.6L211.1,128.7L215.7,122.1Z" stroke="none" class="uf" fill="currentColor"/><text x="256" y="156" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">(+, −)</text><text x="306" y="99" font-size="12" text-anchor="start" font-style="italic" fill="currentColor" stroke="none">x</text><text x="178" y="14" font-size="12" text-anchor="start" font-style="italic" fill="currentColor" stroke="none">y</text><text x="306" y="64" font-size="11.5" text-anchor="end" fill="currentColor" stroke="none">0°–90°</text><text x="34" y="64" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">90°–180°</text><text x="34" y="176" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">180°–270°</text><text x="306" y="176" font-size="11.5" text-anchor="end" fill="currentColor" stroke="none">270°–360°</text>
</svg>
<figcaption>The signs of the components name the quarter.</figcaption>
</figure>

:::formula From components to the vector
$$A=\sqrt{A_x^2+A_y^2}\qquad\tan\theta=\frac{A_y}{A_x}$$
:::

:::tip The calculator does not see the quarter
For −3 and +3, tan⁻¹(−1) gives −45°. The arrow points left and up, so the angle is **135°**. Sketch the two signs first.
:::

```ng-fill
id: quarter-fill
title: Which direction?
cols: Components | Angle from +x
row: (4, 4) | [[45°]]
row: (−4, 4) | [[135°]]
row: (−4, −4) | [[225°]]
row: (0, −4) | [[270°, straight down]]
```

**In one breath:** Pythagoras gives the size, tan the angle, the signs the quarter.

## Tilt the axes

<figure class="fig" id="slope">
<svg viewBox="0 0 340 196" role="img" aria-label="On a slope the downward arrow g splits into g sin alpha along the slope and g cos alpha into it" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M30,170L263.8,170L263.8,35Z" stroke-width="1.4" class="uf" fill="currentColor" fill-opacity="0.08"/><g transform="rotate(-30 161.6 77.9)"><rect x="142.6" y="64.9" width="38" height="26" rx="2" class="uf" fill="currentColor" fill-opacity="0.3"/></g><path d="M161.6,77.9L161.6,152.5" stroke-width="3" stroke="#E0B400"/><path d="M161.6,157.9L157.5,148.9L165.6,148.9Z" stroke="none" fill="#E0B400"/><path d="M161.6,77.9L131.6,95.2" stroke-width="2.2"/><path d="M126.9,97.9L132.7,89.9L136.7,96.9Z" stroke="none" fill="currentColor"/><path d="M161.6,77.9L193.5,133.2" stroke-width="2.2"/><path d="M196.2,137.9L188.2,132.1L195.2,128.1Z" stroke="none" fill="currentColor"/><path d="M126.9,97.9L161.6,157.9" stroke-width="1" stroke-dasharray="3 3"/><path d="M196.2,137.9L161.6,157.9" stroke-width="1" stroke-dasharray="3 3"/><text x="149.6" y="159.9" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">g</text><text x="124.9" y="83.9" font-size="12.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">g sin α</text><text x="203.2" y="133.9" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">g cos α</text><path d="M64,170A34,34 0 0 0 59.4,153" stroke-width="1.2"/><text x="76" y="163" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">α</text>
</svg>
<figcaption>The same downward g, split along a slope.</figcaption>
</figure>

Axes are your choice. On a slope choose one **along** it and one **into** it. The slope angle α appears again between g and the line into the slope:

$$g_{\text{along}}=g\sin\alpha\qquad g_{\text{into}}=g\cos\alpha$$

A block on a smooth 30° ramp gains 4.9 m s⁻¹ every second, half of g.

Any two directions that are not parallel will do: $\vec A=\lambda\vec a+\mu\vec b$.

```ng-explain
id: tilt-check
prompt: Find the component of A = 2i + 3j along the direction of i + j. (Hint: A lies at 56.3°, i + j at 45°.)
lines: 3
answer: |A| = √13 = 3.61. Component = 3.61 × cos 11.3° = 3.54, which is 5/√2.
```

**In one breath:** Turn the axes until the motion runs along one of them.

## Adding without drawing

<figure class="fig" id="addcomp">
<svg viewBox="0 0 340 196" role="img" aria-label="Two vectors head to tail: their x parts add along the ground, their y parts add up the wall" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M40,150L320,150" stroke-width="1.1"/><path d="M40,150L40,14" stroke-width="1.1"/><path d="M40,150L154.9,111.7" stroke-width="2.2" class="u"/><path d="M160,110L152.7,116.7L150.2,109Z" stroke="none" class="uf" fill="currentColor"/><path d="M160,110L226.2,43.8" stroke-width="2.2"/><path d="M230,40L226.5,49.2L220.8,43.5Z" stroke="none" fill="currentColor"/><path d="M40,150L225.3,42.7" stroke-width="3" stroke="#E0B400"/><path d="M230,40L224.2,48L220.2,41Z" stroke="none" fill="#E0B400"/><path d="M160,150L160,110" stroke-width="0.9" stroke-dasharray="3 3"/><path d="M230,150L230,40" stroke-width="0.9" stroke-dasharray="3 3"/><path d="M40,110L160,110" stroke-width="0.9" stroke-dasharray="3 3"/><path d="M40,40L230,40" stroke-width="0.9" stroke-dasharray="3 3"/><path d="M40,164L154.6,164" stroke-width="1.6" class="u"/><path d="M160,164L151,168.1L151,159.9Z" stroke="none" class="uf" fill="currentColor"/><path d="M160,164L224.6,164" stroke-width="1.6"/><path d="M230,164L221,168.1L221,159.9Z" stroke="none" fill="currentColor"/><text x="100" y="180" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Aₓ</text><text x="196" y="180" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Bₓ</text><path d="M28,150L28,115.4" stroke-width="1.6" class="u"/><path d="M28,110L32,119L23.9,119Z" stroke="none" class="uf" fill="currentColor"/><path d="M28,110L28,45.4" stroke-width="1.6"/><path d="M28,40L32,49L23.9,49Z" stroke="none" fill="currentColor"/><text x="14" y="134" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><text x="20" y="138" font-size="9" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">y</text><text x="12" y="80" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">B</text><text x="18" y="84" font-size="9" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">y</text><text x="134" y="132" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><text x="206" y="90" font-size="14" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">B</text><text x="118" y="86" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">R</text><text x="248" y="98" font-size="12" text-anchor="start" fill="currentColor" stroke="none">one x, one y</text>
</svg>
<figcaption>x parts add with x parts, y parts with y parts.</figcaption>
</figure>

:::formula Adding by components
$$R_x=A_x+B_x\qquad R_y=A_y+B_y$$

For A − B, subtract them.
:::

:::skeleton A boat in a slanting current
**Given:** boat 20 km/h due north; current 10 km/h, 30° north of east

**Split** (x east, y north):

boat: 0, 20

current: 10 cos 30° = 8.66, 10 sin 30° = 5

**Add:** $R_x=8.66$, $R_y=25$

**Back:** $R=\sqrt{75+625}$

$$\boxed{R=26.5\ \text{km/h}}$$

**Direction:** $\tan\alpha=\dfrac{8.66}{25}$, so 19° east of north
:::

```ng-numerical
id: add-num
title: Two legs of a walk
question: From camp you walk {{a}} km east, then {{b}} km at 30° north of east. How far from camp are you?
var: a | 2 | 6 | 1
var: b | 2 | 8 | 2
let: X = a+b*cos(pi/6)
let: Y = b/2
answer: sqrt(X*X+Y*Y)
unit: km
dp: 2
tol: 1
step: East: ${{a}}+{{b}}\cos30^\circ={{X:2}}$ km
step: North: ${{b}}\sin30^\circ={{Y:2}}$ km
step: $R=\sqrt{ {{X:2}}^2+{{Y:2}}^2 }=$ **{{sqrt(X*X+Y*Y):2}} km**
```

**In one breath:** Split everything, add the columns, join once at the end.

## A third direction

<figure class="fig" id="three">
<svg viewBox="0 0 340 196" role="img" aria-label="A vector inside a box with edges along x, y and z" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M64,168L194,168" stroke-width="1" stroke-dasharray="3 3"/><path d="M250,120L194,168" stroke-width="1" stroke-dasharray="3 3"/><path d="M64,168L64,76" stroke-width="1" stroke-dasharray="3 3"/><path d="M120,28L64,76" stroke-width="1" stroke-dasharray="3 3"/><path d="M120,28L250,28" stroke-width="1" stroke-dasharray="3 3"/><path d="M250,120L250,28" stroke-width="1" stroke-dasharray="3 3"/><path d="M194,168L194,76" stroke-width="1" stroke-dasharray="3 3"/><path d="M64,76L194,76" stroke-width="1" stroke-dasharray="3 3"/><path d="M250,28L194,76" stroke-width="1" stroke-dasharray="3 3"/><path d="M120,120L68.1,164.5" stroke-width="2.2" class="u"/><path d="M64,168L68.2,159.1L73.5,165.2Z" stroke="none" class="uf" fill="currentColor"/><path d="M120,120L244.6,120" stroke-width="2.2" class="u"/><path d="M250,120L241,124L241,116Z" stroke="none" class="uf" fill="currentColor"/><path d="M120,120L120,33.4" stroke-width="2.2" class="u"/><path d="M120,28L124,37L116,37Z" stroke="none" class="uf" fill="currentColor"/><path d="M120,120L188.4,79.3" stroke-width="3" stroke="#E0B400"/><path d="M193,76.5L187.3,84.6L183.2,77.6Z" stroke="none" fill="#E0B400"/><text x="52" y="186" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Aₓ</text><text x="262" y="125" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">A</text><text x="271" y="129" font-size="9.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">y</text><text x="110" y="24" font-size="13" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">A</text><text x="111" y="29" font-size="9.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">z</text><text x="158" y="90" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text>
</svg>
<figcaption>In space there are three shadows, one on each axis.</figcaption>
</figure>

Space needs one more number:

$$\vec A=A_x\hat i+A_y\hat j+A_z\hat k$$

$$A=\sqrt{A_x^2+A_y^2+A_z^2}$$

Each component is A times the cosine of its angle with that axis. A point in a brain scan is given like this: so far right, forward and up.

```ng-explain
id: three-check
prompt: How long is 2i + 3j + 6k? Can a room 2 m × 3 m × 6 m hold a rod 7.2 m long?
lines: 2
answer: √(4 + 9 + 36) = 7. The longest straight line in the room is 7 m, so no.
```

**In one breath:** Three numbers, three squares under the root.

## Multiplying to a number

<figure class="fig" id="dot">
<svg viewBox="0 0 340 160" role="img" aria-label="The shadow of A on the line of B is A cos theta" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M40,120L294.6,120" stroke-width="2.2"/><path d="M300,120L291,124L291,116Z" stroke="none" fill="currentColor"/><path d="M40,120L185.3,36.7" stroke-width="2.6" class="u"/><path d="M190,34L184.2,42L180.2,35Z" stroke="none" class="uf" fill="currentColor"/><path d="M190,34L190,120" stroke-width="1.1" stroke-dasharray="3 3"/><path d="M40,128L190,128" stroke-width="4" stroke="#E0B400"/><path d="M181,120L181,111L190,111" stroke-width="1"/><path d="M72,120A32,32 0 0 0 67.8,104.1" stroke-width="1.2"/><text x="84" y="113" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">θ</text><text x="106" y="68" font-size="15" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><text x="306" y="116" font-size="14" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">B</text><text x="115" y="148" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">shadow A cos θ</text>
</svg>
<figcaption>How much of A lies along B?</figcaption>
</figure>

:::formula Scalar (dot) product
$$\vec A\cdot\vec B=AB\cos\theta$$

$$=A_xB_x+A_yB_y+A_zB_z$$
:::

The **[[scalar product|dot-product]]** asks how far two arrows **agree**. Parallel: AB. At right angles: 0. Opposite: −AB. So $\hat i\cdot\hat i=1$ and $\hat i\cdot\hat j=0$. Work, in Chapter 5, is its first use.

<aside class="side-note"><b>Side note:</b> The syllabus lists the products of vectors with this chapter. The book prints them where they are needed: the scalar product in Chapter 5, the vector product in Chapter 6.</aside>

```ng-numerical
id: dot-num
title: A dot product
question: A = {{a}}i + {{b}}j and B = {{c}}i + 4j. What is A · B?
var: a | 1 | 6 | 1
var: b | 1 | 6 | 1
var: c | -5 | 5 | 2
answer: a*c+4*b
dp: 0
tol: 0.5
step: x parts: ${{a}}\times({{c}})={{a*c}}$
step: y parts: ${{b}}\times4={{4*b}}$
step: Sum: **{{a*c+4*b}}**, a plain number
```

**In one breath:** The dot product is one size times the shadow of the other.

## Multiplying to an arrow

<figure class="fig" id="cross">
<svg viewBox="0 0 340 190" role="img" aria-label="A cross B points out of the plane of A and B; its size is the area of the parallelogram" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M110,140L230,140L282,96L162,96Z" stroke-width="0.8" fill="#E0B400" fill-opacity="0.25"/><path d="M110,140L224.6,140" stroke-width="2.6" class="u"/><path d="M230,140L221,144.1L221,135.9Z" stroke="none" class="uf" fill="currentColor"/><path d="M110,140L157.8,100.4" stroke-width="2.2"/><path d="M162,97L157.6,105.9L152.5,99.6Z" stroke="none" fill="currentColor"/><path d="M110,140L110,33.4" stroke-width="3" stroke="#E0B400"/><path d="M110,28L114,37L106,37Z" stroke="none" fill="#E0B400"/><path d="M230,140L282,96" stroke-width="1" stroke-dasharray="3 3"/><path d="M162,96L282,96" stroke-width="1" stroke-dasharray="3 3"/><text x="172" y="158" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><text x="148" y="90" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">B</text><text x="122" y="36" font-size="14" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">A × B</text><text x="206" y="122" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">area</text><path d="M136,140A26,20 0 0 0 128,126" stroke-width="1.4"/><text x="148" y="132" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">θ</text><text x="170" y="182" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">turn A towards B: thumb gives A × B</text>
</svg>
<figcaption>The product stands upright on both arrows.</figcaption>
</figure>

:::formula Vector (cross) product
$$|\vec A\times\vec B|=AB\sin\theta$$

Direction: right hand, fingers from A to B, thumb gives A × B. Its size is the area of the parallelogram.
:::

The **[[vector product|cross-product]]** asks how far two arrows **disagree**. Turning the other way round flips the thumb: $\vec B\times\vec A=-\vec A\times\vec B$. In a circle of letters i → j → k → i:

$$\hat i\times\hat j=\hat k,\quad\hat j\times\hat k=\hat i,\quad\hat k\times\hat i=\hat j$$

```ng-compare
id: dot-cross
title: Two products
cols: Dot | Cross
row: Gives | a number | a vector
row: Uses | cos θ | sin θ
row: Parallel arrows | largest | zero
row: At 90° | zero | largest
row: Order | does not matter | changes the sign
```

**In one breath:** The cross product stands at right angles to both and measures the area between.

## Rain and wind

<figure class="fig" id="umbrella">
<svg viewBox="0 0 340 206" role="img" aria-label="Rain falling at 8 and wind at 6 metres per second add to 10 along a slanting line" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M60,30L60,152.6" stroke-width="2.6" class="u"/><path d="M60,158L56,149L64,149Z" stroke="none" class="uf" fill="currentColor"/><path d="M60,158L150.6,158" stroke-width="2.2"/><path d="M156,158L147,162.1L147,153.9Z" stroke="none" fill="currentColor"/><path d="M60,30L151.7,151.7" stroke-width="3" stroke="#E0B400"/><path d="M155,156L146.3,151.3L152.8,146.4Z" stroke="none" fill="#E0B400"/><text x="48" y="98" font-size="12.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">rain</text><text x="34" y="114" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">8</text><text x="108" y="176" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">wind 6</text><text x="122" y="96" font-size="14" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">10</text><path d="M60,64A34,34 0 0 0 80.5,57.2" stroke-width="1.2"/><text x="78" y="78" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">37°</text><path d="M196,26L219.8,57.7" stroke-width="1.6" stroke="#E0B400"/><path d="M223,62L214.4,57.2L220.8,52.4Z" stroke="none" fill="#E0B400"/><path d="M224,26L247.8,57.7" stroke-width="1.6" stroke="#E0B400"/><path d="M251,62L242.4,57.2L248.8,52.4Z" stroke="none" fill="#E0B400"/><path d="M252,26L275.8,57.7" stroke-width="1.6" stroke="#E0B400"/><path d="M279,62L270.4,57.2L276.8,52.4Z" stroke="none" fill="#E0B400"/><circle cx="268" cy="130" r="8" class="uf" fill="currentColor" fill-opacity="0.4" stroke-width="1.2"/><path d="M268,138L268,168" stroke-width="2.2"/><path d="M268,168L258,190" stroke-width="2.2"/><path d="M268,168L278,190" stroke-width="2.2"/><path d="M268,146L229.5,94.9" stroke-width="1.8"/><path d="M202.3,115.3Q203,59.7 256.6,74.4Z" stroke-width="1.8" class="uf" fill="currentColor" fill-opacity="0.3"/><path d="M196,191L326,191" stroke-width="1.2"/>
</svg>
<figcaption>The gold arrow is how the drops really move. The umbrella points against it.</figcaption>
</figure>

Two velocities of one body add like arrows. Drops fall at 8 m s⁻¹; a wind of 6 m s⁻¹ carries them along.

$$v=\sqrt{8^2+6^2}=10\ \text{m s}^{-1}$$

$$\tan\theta=\frac68,\quad\theta=37^\circ\ \text{from the vertical}$$

Hold the umbrella **towards the wind**, tilted 37° from the vertical.

<aside class="side-note"><b>Side note:</b> Book problems let rain fall at 30 m s⁻¹ or more. Air drag never allows that: large drops reach about 9 m s⁻¹, drizzle about 2 m s⁻¹.</aside>

```ng-numerical
id: rain-num
title: How fast do they arrive?
question: Drops fall at {{r}} m s⁻¹ and the wind blows at {{w}} m s⁻¹. How fast do the drops really move?
var: r | 5 | 9 | 1
var: w | 2 | 8 | 1
answer: sqrt(r*r+w*w)
unit: m s⁻¹
dp: 1
tol: 1
step: The two are at right angles: $v=\sqrt{ {{r}}^2+{{w}}^2 }$
step: $=$ **{{sqrt(r*r+w*w):1}} m s⁻¹**
step: Tilt from the vertical: $\tan\theta=\dfrac{ {{w}} }{ {{r}} }={{w/r:2}}$
```

**In one breath:** Two velocities at once: add the arrows, then face the sum.

## Crossing a river

<figure class="fig" id="river">
<svg viewBox="0 0 340 214" role="img" aria-label="Two ways to cross a river: head straight across and drift, or head upstream and land opposite" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="8" y="40" width="156" height="120" rx="0" class="uf" fill="currentColor" fill-opacity="0.1" stroke-width="0"/><path d="M8,40L164,40" stroke-width="1.6"/><path d="M8,160L164,160" stroke-width="1.6"/><rect x="176" y="40" width="156" height="120" rx="0" class="uf" fill="currentColor" fill-opacity="0.1" stroke-width="0"/><path d="M176,40L332,40" stroke-width="1.6"/><path d="M176,160L332,160" stroke-width="1.6"/><path d="M30,160L30,47.4" stroke-width="2.2" class="u"/><path d="M30,42L34,51L25.9,51Z" stroke="none" class="uf" fill="currentColor"/><path d="M30,42L92.6,42" stroke-width="2.2"/><path d="M98,42L89,46L89,38Z" stroke="none" fill="currentColor"/><path d="M30,160L94.3,48.7" stroke-width="3" stroke="#E0B400"/><path d="M97,44L96,53.8L89,49.8Z" stroke="none" fill="#E0B400"/><text x="22" y="106" font-size="13" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">5</text><text x="64" y="32" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">3</text><text x="74" y="112" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">√34</text><path d="M262,160L199.2,76.3" stroke-width="2.2" class="u"/><path d="M196,72L204.6,76.8L198.2,81.6Z" stroke="none" class="uf" fill="currentColor"/><path d="M196,72L256.6,72" stroke-width="2.2"/><path d="M262,72L253,76L253,68Z" stroke="none" fill="currentColor"/><path d="M262,160L262,80.4" stroke-width="3" stroke="#E0B400"/><path d="M262,75L266.1,84L257.9,84Z" stroke="none" fill="#E0B400"/><text x="218" y="126" font-size="13" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">5</text><text x="230" y="64" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">3</text><text x="270" y="120" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">4</text><path d="M262,72L262,40" stroke-width="1" stroke-dasharray="3 3"/><text x="86" y="180" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">aim straight across</text><text x="86" y="196" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">quickest, drifts</text><text x="254" y="180" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">aim upstream</text><text x="254" y="196" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">lands opposite, slower</text><path d="M120,140L146.6,140" stroke-width="1.4"/><path d="M152,140L143,144.1L143,135.9Z" stroke="none" fill="currentColor"/><text x="134" y="132" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">flow</text><path d="M288,140L314.6,140" stroke-width="1.4"/><path d="M320,140L311,144.1L311,135.9Z" stroke="none" fill="currentColor"/><text x="304" y="132" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">flow</text>
</svg>
<figcaption>Swimmer 5, river 3 (any unit). Left: least time. Right: straight across.</figcaption>
</figure>

The current carries you sideways, but it cannot help or hinder you **across**.

- **Least time:** aim straight across. t = width ÷ 5. You drift.
- **Least path:** aim upstream so that the drift is cancelled: sin θ = 3/5. Only 4 is left for crossing, so it takes longer. If the river is faster than you, this is impossible.

```ng-numerical
id: river-num
title: How far does it carry you?
question: A river {{d}} m wide flows at {{u}} m s⁻¹. You aim straight across and swim at {{v}} m s⁻¹. How far downstream do you land?
var: d | 40 | 120 | 10
var: u | 0.5 | 2 | 0.5
var: v | 1 | 2 | 0.25
answer: u*d/v
unit: m
dp: 1
tol: 1
step: Across: $t=\dfrac{ {{d}} }{ {{v}} }={{d/v:1}}$ s
step: Along: ${{u}}\times{{d/v:1}}=$ **{{u*d/v:1}} m**
```

**In one breath:** For the least time, waste nothing on fighting the current.

## Rain on a runner

<figure class="fig" id="runner">
<svg viewBox="0 0 340 190" role="img" aria-label="Rain falls straight at 8, the runner moves at 4: seen by the runner the rain slants against the face" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M60,34L60,140.6" stroke-width="2.6" class="u"/><path d="M60,146L56,137L64,137Z" stroke="none" class="uf" fill="currentColor"/><path d="M60,146L12.4,146" stroke-width="2.2"/><path d="M7,146L16,141.9L16,150.1Z" stroke="none" fill="currentColor"/><path d="M60,34L7.4,138.2" stroke-width="3" stroke="#E0B400"/><path d="M5,143L5.4,133.1L12.7,136.8Z" stroke="none" fill="#E0B400"/><text x="68" y="96" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">rain 8</text><text x="66" y="164" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">minus runner 4</text><text x="28" y="80" font-size="12" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">seen</text><circle cx="226" cy="86" r="8" class="uf" fill="currentColor" fill-opacity="0.4" stroke-width="1.2"/><path d="M226,94L222,124" stroke-width="2.2"/><path d="M222,124L208,146" stroke-width="2.2"/><path d="M222,124L238,136L236,150" stroke-width="2.2"/><path d="M225,104L242,108" stroke-width="2"/><path d="M180,152L326,152" stroke-width="1.2"/><path d="M196,170L244.6,170" stroke-width="2.2" class="u"/><path d="M250,170L241,174.1L241,165.9Z" stroke="none" class="uf" fill="currentColor"/><text x="224" y="187" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">runs 4</text><path d="M242,108L269.8,52.6" stroke-width="1.8"/><path d="M241.1,38.2Q289.5,13.2 298.4,66.9Z" stroke-width="1.8" class="uf" fill="currentColor" fill-opacity="0.3"/><path d="M318,30L306.4,53.2" stroke-width="1.6" stroke="#E0B400"/><path d="M304,58L304.4,48.1L311.6,51.8Z" stroke="none" fill="#E0B400"/><path d="M334,66L322.4,89.2" stroke-width="1.6" stroke="#E0B400"/><path d="M320,94L320.4,84.1L327.6,87.8Z" stroke="none" fill="#E0B400"/><path d="M326,100L314.4,123.2" stroke-width="1.6" stroke="#E0B400"/><path d="M312,128L312.4,118.1L319.6,121.8Z" stroke="none" fill="#E0B400"/>
</svg>
<figcaption>For the runner, subtract the runner’s velocity.</figcaption>
</figure>

The rain falls straight, but not *for you*. A moving observer sees everything minus the observer’s own velocity:

:::formula Relative velocity in a plane
$$\vec v_{AB}=\vec v_A-\vec v_B$$
:::

Rain 8 down, runner 4 forwards: tan θ = 4/8. Tilt the umbrella **27° forwards**.

:::tip Add or subtract?
Wind and rain act on the **same** drop: **add**. Rain and runner are **two bodies**, one watching the other: **subtract**.
:::

```ng-explain
id: rel-check
prompt: Two ships leave a port at 12 km/h, one north, one east. How fast does the second see the first move, and which way?
lines: 2
answer: v₁ − v₂ = 12 north minus 12 east = 12 north + 12 west: 17 km/h towards the north-west.
```

**In one breath:** What an observer sees is the velocity minus the observer’s own.

## Velocity points along the path

```ng-steps
id: tangent
title: From displacement to velocity
svg:
<svg viewBox="0 0 340 206" role="img" aria-label="Displacements from P get shorter and turn into the tangent at P" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<g data-step="1"><path d="M40,180L46.5,171.9L53,164L59.5,156.4L66,149L72.5,141.8L79,134.9L85.5,128.2L92,121.8L98.5,115.6L105,109.7L111.5,103.9L118,98.4L124.5,93.2L131,88.1L137.5,83.3L144,78.8L150.5,74.4L157,70.3L163.5,66.3L170,62.6L176.5,59.2L183,55.9L189.5,52.8L196,50L202.5,47.3L209,44.9L215.5,42.7L222,40.6L228.5,38.8L235,37.1L241.5,35.6L248,34.3L254.5,33.2L261,32.3L267.5,31.5L274,30.9L280.5,30.5L287,30.2L293.5,30L300,30" stroke-width="1.8" stroke-dasharray="4 4"/><circle cx="71.2" cy="143.2" r="4" fill="currentColor" stroke="none"/><text x="85.2" y="159.2" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">P</text></g><g data-step="1"><path d="M71.2,143.2L258.9,34.7" stroke-width="2" class="u"/><path d="M263.6,32L257.8,40L253.8,33Z" stroke="none" class="uf" fill="currentColor"/><circle cx="263.6" cy="32" r="3.4" fill="currentColor" stroke="none"/><text x="275.6" y="48" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">P₁</text></g><g data-step="2"><path d="M71.2,143.2L196.8,51" stroke-width="2" class="u"/><path d="M201.2,47.8L196.3,56.4L191.5,49.9Z" stroke="none" class="uf" fill="currentColor"/><circle cx="201.2" cy="47.8" r="3.4" fill="currentColor" stroke="none"/><text x="213.2" y="63.8" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">P₂</text></g><g data-step="3"><path d="M71.2,143.2L129.6,89.8" stroke-width="2" class="u"/><path d="M133.6,86.2L129.7,95.3L124.2,89.3Z" stroke="none" class="uf" fill="currentColor"/><circle cx="133.6" cy="86.2" r="3.4" fill="currentColor" stroke="none"/><text x="145.6" y="102.2" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">P₃</text></g><g data-step="4"><path d="M71.2,143.2L169,36.7" stroke-width="3.2" stroke="#E0B400"/><path d="M172.7,32.8L169.6,42.1L163.6,36.6Z" stroke="none" fill="#E0B400"/><text x="166.7" y="24.8" font-size="15" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">v</text></g>
</svg>
step: A long interval: the displacement PP₁ cuts across the bend.
step: A shorter one, PP₂. It hugs the path more closely.
step: Shorter still, PP₃.
step: **In the limit** it lies along the tangent at P. That is the direction of the velocity.
```

As on a line, average velocity is Δr/Δt and velocity is its limit:

:::formula Velocity in a plane
$$\vec v=\frac{d\vec r}{dt}=v_x\hat i+v_y\hat j$$

$$v_x=\frac{dx}{dt}\qquad v_y=\frac{dy}{dt}$$
:::

The velocity is always along the **[[tangent]]** to the path. Sparks from a grinding wheel show it.

```ng-explain
id: tangent-check
prompt: A stone whirls in a circle on a string, seen from above, anticlockwise. The string snaps when the stone is at the eastmost point. Which way does it fly?
lines: 2
answer: North: along the tangent there. Not outwards, not on along the circle.
```

**In one breath:** Velocity is the tangent to the path.

## One derivative for each direction

:::skeleton From position to velocity and acceleration
**Given:** $\vec r=3t\,\hat i+2t^2\,\hat j$ (m, s)

**Once:** $\vec v=3\hat i+4t\,\hat j$

**Twice:** $\vec a=4\hat j$ m s⁻², constant

**At t = 1 s:** $\vec v=3\hat i+4\hat j$

$|\vec v|=\sqrt{9+16}=5$ m s⁻¹

$\tan\theta=\dfrac43$

$$\boxed{5\ \text{m s}^{-1}\text{ at }53^\circ\text{ to }x}$$
:::

To see the path, remove t: t = x/3, so y = 2x²/9, a [[parabola]].

```ng-numerical
id: diff-num
title: Speed from position
question: A body moves with x = {{a}}t and y = {{b}}t² (m, s). What is its speed at t = 2 s?
var: a | 2 | 12 | 1
var: b | 1 | 4 | 0.5
answer: sqrt(a*a+16*b*b)
unit: m s⁻¹
dp: 1
tol: 1
step: $v_x={{a}}$ m s⁻¹
step: $v_y=2\times{{b}}\times2={{4*b}}$ m s⁻¹
step: $v=\sqrt{ {{a}}^2+{{4*b}}^2 }=$ **{{sqrt(a*a+16*b*b):1}} m s⁻¹**
```

**In one breath:** Differentiate x and y apart, and join the results by Pythagoras.

## Acceleration may point anywhere

<figure class="fig" id="aparts">
<svg viewBox="0 0 340 176" role="img" aria-label="Acceleration along the velocity changes the speed, across it changes the direction, oblique does both" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M14,60L70.6,60" stroke-width="2.6" class="u"/><path d="M76,60L67,64L67,56Z" stroke="none" class="uf" fill="currentColor"/><text x="44" y="50" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">v</text><path d="M14,74L48.6,74" stroke-width="3" stroke="#E0B400"/><path d="M54,74L45,78L45,70Z" stroke="none" fill="#E0B400"/><text x="66" y="80" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">a</text><text x="54" y="134" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">along</text><text x="54" y="152" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">faster</text><path d="M128,60L184.6,60" stroke-width="2.6" class="u"/><path d="M190,60L181,64L181,56Z" stroke="none" class="uf" fill="currentColor"/><text x="158" y="50" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">v</text><path d="M128,60L128,96.6" stroke-width="3" stroke="#E0B400"/><path d="M128,102L124,93L132.1,93Z" stroke="none" fill="#E0B400"/><text x="140" y="104" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">a</text><text x="168" y="134" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">across</text><text x="168" y="152" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">turns only</text><path d="M242,60L298.6,60" stroke-width="2.6" class="u"/><path d="M304,60L295,64L295,56Z" stroke="none" class="uf" fill="currentColor"/><text x="272" y="50" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">v</text><path d="M242,60L267.9,85.9" stroke-width="3" stroke="#E0B400"/><path d="M271.7,89.7L262.5,86.2L268.2,80.5Z" stroke="none" fill="#E0B400"/><text x="283.7" y="91.7" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">a</text><text x="282" y="134" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">slanting</text><text x="282" y="152" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">both</text>
</svg>
<figcaption>Same v, three directions of a.</figcaption>
</figure>

On a line, a lay along v or against it. In a plane it can make **any** angle with v:

- the part of a **along** v changes the **speed**,
- the part **across** v changes the **direction**.

A dropped stone: only along. A steady circle: only across. A thrown ball: a changing mixture.

```ng-fill
id: a-fill
title: What happens to the velocity?
cols: a and v | Result
row: same direction | [[faster, straight on]]
row: opposite | [[slower, straight on]]
row: always at 90° | [[same speed, turning]]
row: at 120° | [[slower and turning]]
```

**In one breath:** Along v changes how fast, across v changes which way.

## Two lines, one clock

If a is constant, both directions follow the equations of Chapter 2, **independently**:

:::formula Constant acceleration in a plane
$$\vec v=\vec v_0+\vec a\,t$$

$$\vec r=\vec r_0+\vec v_0t+\tfrac12\vec a\,t^2$$

In parts: $x=x_0+v_{0x}t+\tfrac12a_xt^2$, and the same with y.
:::

They share only the **time**. So find t from the direction you know more about, and use it in the other.

:::skeleton Find t in one line, use it in the other
**Given:** start at O with $\vec v_0=4\hat i$; $\vec a=2\hat i+3\hat j$ (SI)

**To find:** y when x = 21 m

**x:** $21=4t+t^2$

$(t+7)(t-3)=0$, so t = 3 s

**y:** $\tfrac12\times3\times3^2$

$$\boxed{y=13.5\ \text{m}}$$
:::

```ng-explain
id: clock-check
prompt: For the same body, what is its speed at t = 3 s?
lines: 2
answer: vₓ = 4 + 2 × 3 = 10, $v_y$ = 3 × 3 = 9. Speed √181 = 13.5 m s⁻¹.
```

**In one breath:** Solve two easy lines and let the time join them.

## Dropped and thrown

<figure class="fig" id="clock">
<svg viewBox="0 0 340 220" role="img" aria-label="A dropped ball and one thrown sideways photographed at equal times: always at the same height" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M40,26L300,26" stroke-width="0.5" stroke-dasharray="1 4"/><circle cx="60" cy="26" r="6.5" class="uf" fill="currentColor" fill-opacity="0.45" stroke-width="1.2"/><circle cx="100" cy="26" r="6.5" fill="#E0B400" fill-opacity="0.8" stroke-width="1.2"/><path d="M40,37L300,37" stroke-width="0.5" stroke-dasharray="1 4"/><circle cx="60" cy="37" r="6.5" class="uf" fill="currentColor" fill-opacity="0.45" stroke-width="1.2"/><circle cx="146" cy="37" r="6.5" fill="#E0B400" fill-opacity="0.8" stroke-width="1.2"/><path d="M40,70L300,70" stroke-width="0.5" stroke-dasharray="1 4"/><circle cx="60" cy="70" r="6.5" class="uf" fill="currentColor" fill-opacity="0.45" stroke-width="1.2"/><circle cx="192" cy="70" r="6.5" fill="#E0B400" fill-opacity="0.8" stroke-width="1.2"/><path d="M40,125L300,125" stroke-width="0.5" stroke-dasharray="1 4"/><circle cx="60" cy="125" r="6.5" class="uf" fill="currentColor" fill-opacity="0.45" stroke-width="1.2"/><circle cx="238" cy="125" r="6.5" fill="#E0B400" fill-opacity="0.8" stroke-width="1.2"/><path d="M40,202L300,202" stroke-width="0.5" stroke-dasharray="1 4"/><circle cx="60" cy="202" r="6.5" class="uf" fill="currentColor" fill-opacity="0.45" stroke-width="1.2"/><circle cx="284" cy="202" r="6.5" fill="#E0B400" fill-opacity="0.8" stroke-width="1.2"/><path d="M100,26L106.1,26.2L112.3,26.8L118.4,27.8L124.5,29.1L130.7,30.9L136.8,33L142.9,35.6L149.1,38.5L155.2,41.8L161.3,45.6L167.5,49.7L173.6,54.2L179.7,59L185.9,64.3L192,70L198.1,76.1L204.3,82.5L210.4,89.4L216.5,96.6L222.7,104.2L228.8,112.2L234.9,120.6L241.1,129.4L247.2,138.6L253.3,148.2L259.5,158.2L265.6,168.6L271.7,179.3L277.9,190.5L284,202" stroke-width="1" stroke-dasharray="3 3"/><text x="80" y="35.5" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">1</text><text x="80" y="57.5" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">3</text><text x="80" y="101.5" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">5</text><text x="80" y="167.5" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">7</text><path d="M30,209L320,209" stroke-width="1.4"/><text x="60" y="14" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">dropped</text><text x="128" y="14" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">thrown</text><path d="M146,205L146,213" stroke-width="1"/><path d="M192,205L192,213" stroke-width="1"/><path d="M238,205L238,213" stroke-width="1"/><path d="M284,205L284,213" stroke-width="1"/><text x="228" y="56" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">equal steps across,</text><text x="228" y="71" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">1, 3, 5, 7 down</text>
</svg>
<figcaption>Pictures at equal times. The thrown ball is never higher or lower than the dropped one.</figcaption>
</figure>

A body thrown and left to gravity alone is a **[[projectile]]**. Gravity pulls down only. So the sideways motion is steady, and the downward motion is **free fall, as if there were no sideways motion**:

$$x=v_0t\qquad y=\tfrac12gt^2$$

Both balls land together.

:::skeleton Off a cliff
**Given:** thrown level at 12 m s⁻¹ from 45 m; g = 10 m s⁻²

**Down:** $45=5t^2$, so t = 3 s

**Across:** 12 × 3 = 36 m

**At the ground:** $v_x=12$, $v_y=30$

$$\boxed{v=\sqrt{144+900}=32.3\ \text{m s}^{-1}}$$
:::

```ng-numerical
id: table-num
title: Off the table
question: A marble rolls off a table {{h}} m high at {{v}} m s⁻¹. How far from the foot of the table does it land? (g = 9.8 m s⁻²)
var: h | 0.7 | 1.2 | 0.1
var: v | 0.5 | 3 | 0.5
answer: v*sqrt(2*h/9.8)
unit: m
dp: 2
tol: 2
step: Down: $t=\sqrt{\dfrac{2h}{g}}={{sqrt(2*h/9.8):3}}$ s
step: Across: ${{v}}\times{{sqrt(2*h/9.8):3}}=$ **{{v*sqrt(2*h/9.8):2}} m**
```

**In one breath:** Sideways motion neither helps nor delays the fall.

## Thrown at an angle

```ng-figure
id: flight
title: Five moments of one flight
svg:
<svg viewBox="0 0 340 250" role="img" aria-label="A projectile at five moments: the horizontal velocity stays, the vertical one shrinks, vanishes and grows downwards" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M16,166L328,166" stroke-width="1.2"/><path d="M34,166L40.5,155.1L47,144.7L53.5,134.9L60,125.7L66.5,117L73,108.9L79.5,101.3L86,94.3L92.5,87.9L99,82L105.5,76.7L112,71.9L118.5,67.7L125,64.1L131.5,61L138,58.5L144.5,56.5L151,55.1L157.5,54.3L164,54L170.5,54.3L177,55.1L183.5,56.5L190,58.5L196.5,61L203,64.1L209.5,67.7L216,71.9L222.5,76.7L229,82L235.5,87.9L242,94.3L248.5,101.3L255,108.9L261.5,117L268,125.7L274.5,134.9L281,144.7L287.5,155.1L294,166" stroke-width="1.4" stroke-dasharray="4 4"/><path d="M34,166L62.6,166" stroke-width="1.8" class="u"/><path d="M68,166L59,170.1L59,161.9Z" stroke="none" class="uf" fill="currentColor"/><path d="M34,166L34,112.8" stroke-width="1.8"/><path d="M34,107.4L38,116.4L29.9,116.4Z" stroke="none" fill="currentColor"/><path d="M34,166L65.3,112.1" stroke-width="2.6" stroke="#E0B400"/><path d="M68,107.4L67,117.2L60,113.2Z" stroke="none" fill="#E0B400"/><circle cx="34" cy="166" r="3.6" fill="currentColor" stroke="none"/><path d="M99,82L127.6,82" stroke-width="1.8" class="u"/><path d="M133,82L124,86L124,78Z" stroke="none" class="uf" fill="currentColor"/><path d="M99,82L99,58.1" stroke-width="1.8"/><path d="M99,52.7L103,61.7L95,61.7Z" stroke="none" fill="currentColor"/><path d="M99,82L128.9,56.2" stroke-width="2.6" stroke="#E0B400"/><path d="M133,52.7L128.8,61.7L123.5,55.5Z" stroke="none" fill="#E0B400"/><circle cx="99" cy="82" r="3.6" fill="currentColor" stroke="none"/><path d="M164,54L192.6,54" stroke-width="1.8" class="u"/><path d="M198,54L189,58L189,50Z" stroke="none" class="uf" fill="currentColor"/><circle cx="164" cy="54" r="3.6" fill="currentColor" stroke="none"/><path d="M229,82L257.6,82" stroke-width="1.8" class="u"/><path d="M263,82L254,86L254,78Z" stroke="none" class="uf" fill="currentColor"/><path d="M229,82L229,105.9" stroke-width="1.8"/><path d="M229,111.3L224.9,102.3L233.1,102.3Z" stroke="none" fill="currentColor"/><path d="M229,82L258.9,107.8" stroke-width="2.6" stroke="#E0B400"/><path d="M263,111.3L253.5,108.5L258.8,102.3Z" stroke="none" fill="#E0B400"/><circle cx="229" cy="82" r="3.6" fill="currentColor" stroke="none"/><path d="M294,166L322.6,166" stroke-width="1.8" class="u"/><path d="M328,166L319,170.1L319,161.9Z" stroke="none" class="uf" fill="currentColor"/><path d="M294,166L294,219.2" stroke-width="1.8"/><path d="M294,224.6L289.9,215.6L298.1,215.6Z" stroke="none" fill="currentColor"/><path d="M294,166L325.3,219.9" stroke-width="2.6" stroke="#E0B400"/><path d="M328,224.6L320,218.8L327,214.8Z" stroke="none" fill="#E0B400"/><circle cx="294" cy="166" r="3.6" fill="currentColor" stroke="none"/><text x="170" y="212" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">range R</text><path d="M140,208L43.4,208" stroke-width="1.2"/><path d="M38,208L47,203.9L47,212.1Z" stroke="none" fill="currentColor"/><path d="M200,208L278.6,208" stroke-width="1.2"/><path d="M284,208L275,212.1L275,203.9Z" stroke="none" fill="currentColor"/><path d="M164,166L164,62" stroke-width="1" stroke-dasharray="2 4"/><text x="172" y="120" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">hₘ</text><text x="206" y="42" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">only vₓ</text>
</svg>
caption: Coloured: horizontal part, always the same. Black: vertical part. Gold: the velocity.
part: 34, 166 | The start | vₓ = v₀ cos θ, $v_y$ = v₀ sin θ.
part: 164, 54 | The top | The vertical part is zero. The horizontal part is still there.
part: 294, 166 | Landing | The same speed as at the start, the same angle, now downwards.
```

First split the start velocity: $v_0\cos\theta$ across, $v_0\sin\theta$ up. Then:

| | across | up |
|---|---|---|
| **acceleration** | 0 | −g |
| **velocity** | $v_0\cos\theta$ | $v_0\sin\theta-gt$ |
| **place** | $v_0\cos\theta\;t$ | $v_0\sin\theta\;t-\tfrac12gt^2$ |

:::tip At the top the ball is not at rest
There v = v₀ cos θ, its **smallest** speed, not zero. And a = g all the way, at the top too.
:::

```ng-video
id: video-angle
title: Projectile at an angle | Grade 11 | Physics | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=b4JDq-9oopU
channel: Khan Academy India - English
note: Then draw the flight with five velocity arrows, each split into its two parts.
```

```ng-explain
id: top-check
prompt: A ball is thrown at 20 m s⁻¹, 60° above the ground. What are its speed and its acceleration at the highest point?
lines: 2
answer: 20 cos 60° = 10 m s⁻¹, level. The acceleration is 9.8 m s⁻² downwards; there it is at right angles to the velocity.
```

**In one breath:** Across: steady. Up and down: a ball thrown straight up.

## Aim, and fall

<figure class="fig" id="drop">
<svg viewBox="0 0 340 206" role="img" aria-label="The path is the straight line of aim with a free fall subtracted at every moment" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M16,186L328,186" stroke-width="1.2"/><path d="M34,186L234.3,5.6" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M34,186L40.8,180.1L47.5,174.4L54.3,169.1L61,164L67.8,159.2L74.5,154.8L81.3,150.6L88.1,146.7L94.8,143.1L101.6,139.8L108.3,136.8L115.1,134.1L121.8,131.7L128.6,129.6L135.4,127.7L142.1,126.2L148.9,125L155.6,124L162.4,123.4L169.2,123L175.9,122.9L182.7,123.1L189.4,123.7L196.2,124.5L202.9,125.6L209.7,127L216.5,128.7L223.2,130.6L230,132.9L236.7,135.5" stroke-width="2.2" class="u"/><circle cx="34" cy="186" r="2.6" fill="currentColor" stroke="none"/><circle cx="34" cy="186" r="4" fill="currentColor" stroke="none"/><path d="M80.1,144.5L80.1,146.6" stroke-width="1.8" stroke="#E0B400"/><path d="M80.1,147.3L79.5,146.1L80.6,146.1Z" stroke="none" fill="#E0B400"/><circle cx="80.1" cy="144.5" r="2.6" fill="currentColor" stroke="none"/><circle cx="80.1" cy="151.3" r="4" fill="currentColor" stroke="none"/><path d="M126.1,103L126.1,119.9" stroke-width="2.6" stroke="#E0B400"/><path d="M126.1,125.3L122.1,116.3L130.2,116.3Z" stroke="none" fill="#E0B400"/><circle cx="126.1" cy="103" r="2.6" fill="currentColor" stroke="none"/><circle cx="126.1" cy="130.3" r="4" fill="currentColor" stroke="none"/><path d="M172.2,61.5L172.2,112.5" stroke-width="2.6" stroke="#E0B400"/><path d="M172.2,117.9L168.2,108.9L176.3,108.9Z" stroke="none" fill="#E0B400"/><circle cx="172.2" cy="61.5" r="2.6" fill="currentColor" stroke="none"/><circle cx="172.2" cy="122.9" r="4" fill="currentColor" stroke="none"/><path d="M218.3,20.1L218.3,118.8" stroke-width="2.6" stroke="#E0B400"/><path d="M218.3,124.2L214.2,115.2L222.3,115.2Z" stroke="none" fill="#E0B400"/><circle cx="218.3" cy="20.1" r="2.6" fill="currentColor" stroke="none"/><circle cx="218.3" cy="129.2" r="4" fill="currentColor" stroke="none"/><text x="116" y="66" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">line of aim</text><text x="226.3" y="74.6" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">½gt²</text><text x="146.2" y="152.9" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">path</text>
</svg>
<figcaption>Without gravity it would follow the dashed line. Gravity takes away ½gt².</figcaption>
</figure>

With no gravity the ball would run along the line of aim for ever. Gravity makes it fall below that line by ½gt², **as far as a dropped stone falls** in that time.

Aim straight at a fruit that lets go as you throw: both fall by the same ½gt², and they meet.

```ng-video
id: video-monkey
title: Monkey and the hunter classroom demonstration
youtube: https://www.youtube.com/watch?v=z8S0_SHqoeY
channel: National STEM Centre
note: Then write two lines: how far has each fallen below the line of aim at the moment they meet?
```

```ng-explain
id: drop-check
prompt: A ball is thrown at 25 m s⁻¹ along a line of aim. How far below this line is it after 1 s and after 2 s? (g = 10 m s⁻²)
lines: 2
answer: 5 m and 20 m. The speed and the angle do not matter.
```

**In one breath:** A projectile is a straight line with a free fall taken away.

## The path is a parabola

Remove the clock. From $x=v_0\cos\theta\;t$ take t and put it into y:

:::formula Equation of the path
$$y=x\tan\theta-\frac{g\,x^2}{2v_0^2\cos^2\theta}$$

This is y = ax − bx², with a and b constant: a **parabola**.
:::

The path of a flying body is its **[[trajectory]]**. The first term is the line of aim, the second is the fall.

```ng-derive
id: derive-path
title: Show that the path is a parabola
prompt: A projectile leaves the origin with speed $v_0$ at an angle θ to the horizontal. Derive the equation of its path.
time: 6
check: $x=(v_0\cos\theta)\,t$, no acceleration across | 1
check: $y=(v_0\sin\theta)\,t-\tfrac12gt^2$ | 1
check: $t=\dfrac{x}{v_0\cos\theta}$ put into y | 1
check: $y=x\tan\theta-\dfrac{gx^2}{2v_0^2\cos^2\theta}$, of the form $ax-bx^2$: a parabola | 1
```

```ng-numerical
id: path-num
title: Over the bar?
question: A ball is kicked at 20 m s⁻¹, 45° above the ground. How high is it when it has gone {{x}} m along the ground? (g = 10 m s⁻²)
var: x | 5 | 35 | 5
answer: x-x*x/40
unit: m
dp: 1
tol: 1.5
step: $\tan45^\circ=1$ and $2v_0^2\cos^2 45^\circ=400$
step: $y={{x}}-\dfrac{10\times{{x}}^2}{400}=$ **{{x-x*x/40:1}} m**
```

**In one breath:** Remove t, and y = ax − bx² remains.

## How long, how high

The vertical part is a ball thrown straight up at $v_0\sin\theta$:

:::formula Time and height of a projectile
$$t_m=\frac{v_0\sin\theta}{g}\qquad T_f=\frac{2v_0\sin\theta}{g}$$

$$h_m=\frac{v_0^2\sin^2\theta}{2g}$$

$t_m$ = time to the top, $T_f$ = **[[time of flight|time-of-flight]]**, back at the same level.
:::

```ng-numerical
id: height-num
title: Time in the air
question: A ball is hit at {{v}} m s⁻¹, {{q}}° above the ground. How long is it in the air? (g = 9.8 m s⁻²)
var: v | 10 | 35 | 5
var: q | 20 | 70 | 10
answer: 2*v*sin(q*pi/180)/9.8
unit: s
dp: 2
tol: 2
step: Upward part: ${{v}}\sin{{q}}^\circ={{v*sin(q*pi/180):2}}$ m s⁻¹
step: $T_f=\dfrac{ 2\times{{v*sin(q*pi/180):2}} }{9.8}=$ **{{2*v*sin(q*pi/180)/9.8:2}} s**
step: Height: {{(v*sin(q*pi/180))^2/19.6:1}} m
```

**In one breath:** Only the upward part decides how long and how high.

## How far?

Range = steady speed across × time of flight. With $2\sin\theta\cos\theta=\sin2\theta$:

:::formula Horizontal range
$$R=\frac{v_0^2\sin2\theta}{g}$$

Greatest at θ = 45°: $R_m=\dfrac{v_0^2}{g}$. Only for landing at the **same level**.
:::

Too low, and there is no time; too high, and there is no speed across. The **[[range|horizontal-range]]** grows as v₀²: twice as fast, four times as far.

```ng-derive
id: derive-range
title: Time of flight, height and range
prompt: For a projectile thrown at $v_0$ and angle θ, derive the time of flight, the greatest height and the horizontal range. For what angle is the range greatest?
time: 9
check: Labelled path with $v_0\cos\theta$ and $v_0\sin\theta$ | 1
check: y = 0 again: $T_f=\dfrac{2v_0\sin\theta}{g}$ | 1
check: $v_y=0$ at the top: $h_m=\dfrac{v_0^2\sin^2\theta}{2g}$ | 1
check: $R=v_0\cos\theta\;T_f=\dfrac{v_0^2\sin2\theta}{g}$ | 1
check: $\sin2\theta=1$, so θ = 45° and $R_m=\dfrac{v_0^2}{g}$ | 1
```

```ng-explain
id: up-check
prompt: You can throw a ball at most 80 m along the ground. How high can you throw it straight up?
lines: 2
answer: v₀²/g = 80 m. Straight up: h = v₀²/2g = 40 m, half as much.
```

**In one breath:** Range is v₀² sin 2θ over g, greatest at 45°.

## Two angles, one landing place

<figure class="fig" id="ranges">
<svg viewBox="0 0 340 196" role="img" aria-label="Paths for 15, 30, 45, 60 and 75 degrees at the same speed: 30 and 60 land together, 45 goes farthest" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M30,166L33.5,165.1L37,164.2L40.5,163.4L44,162.6L47.5,161.9L51,161.2L54.5,160.6L58,160L61.5,159.5L65,159L68.5,158.5L72,158.1L75.5,157.8L79,157.5L82.5,157.2L86,157L89.5,156.8L93,156.7L96.5,156.6L100,156.6L103.5,156.6L107,156.7L110.5,156.8L114,157L117.5,157.2L121,157.5L124.5,157.8L128,158.1L131.5,158.5L135,159L138.5,159.5L142,160L145.5,160.6L149,161.2L152.5,161.9L156,162.6L159.5,163.4L163,164.2L166.5,165.1L170,166" stroke-width="1.4"/><path d="M30,166L33.5,153.3L37,141.2L40.5,129.8L44,119L47.5,108.9L51,99.4L54.5,90.6L58,82.4L61.5,74.9L65,68L68.5,61.8L72,56.3L75.5,51.4L79,47.1L82.5,43.5L86,40.6L89.5,38.3L93,36.7L96.5,35.7L100,35.4L103.5,35.7L107,36.7L110.5,38.3L114,40.6L117.5,43.5L121,47.1L124.5,51.4L128,56.3L131.5,61.8L135,68L138.5,74.9L142,82.4L145.5,90.6L149,99.4L152.5,108.9L156,119L159.5,129.8L163,141.2L166.5,153.3L170,166" stroke-width="1.4"/><path d="M30,166L36.1,162.6L42.1,159.3L48.2,156.3L54.2,153.4L60.3,150.7L66.4,148.2L72.4,145.8L78.5,143.6L84.6,141.6L90.6,139.8L96.7,138.1L102.7,136.6L108.8,135.3L114.9,134.2L120.9,133.2L127,132.4L133.1,131.8L139.1,131.3L145.2,131.1L151.2,131L157.3,131.1L163.4,131.3L169.4,131.8L175.5,132.4L181.6,133.2L187.6,134.2L193.7,135.3L199.7,136.6L205.8,138.1L211.9,139.8L217.9,141.6L224,143.6L230.1,145.8L236.1,148.2L242.2,150.7L248.2,153.4L254.3,156.3L260.4,159.3L266.4,162.6L272.5,166" stroke-width="2" class="u"/><path d="M30,166L36.1,155.8L42.1,146.1L48.2,136.9L54.2,128.2L60.3,120.1L66.4,112.5L72.4,105.4L78.5,98.8L84.6,92.8L90.6,87.3L96.7,82.3L102.7,77.8L108.8,73.9L114.9,70.5L120.9,67.6L127,65.2L133.1,63.4L139.1,62.1L145.2,61.3L151.2,61L157.3,61.3L163.4,62.1L169.4,63.4L175.5,65.2L181.6,67.6L187.6,70.5L193.7,73.9L199.7,77.8L205.8,82.3L211.9,87.3L217.9,92.8L224,98.8L230.1,105.4L236.1,112.4L242.2,120.1L248.2,128.2L254.3,136.9L260.4,146.1L266.4,155.8L272.5,166" stroke-width="2" class="u"/><path d="M30,166L37,159.2L44,152.7L51,146.6L58,140.8L65,135.4L72,130.3L79,125.6L86,121.2L93,117.2L100,113.5L107,110.2L114,107.2L121,104.6L128,102.3L135,100.4L142,98.8L149,97.6L156,96.7L163,96.2L170,96L177,96.2L184,96.7L191,97.6L198,98.8L205,100.4L212,102.3L219,104.6L226,107.2L233,110.2L240,113.5L247,117.2L254,121.2L261,125.6L268,130.3L275,135.4L282,140.8L289,146.6L296,152.7L303,159.2L310,166" stroke-width="3" stroke="#E0B400"/><path d="M16,166L328,166" stroke-width="1.2"/><text x="170" y="86" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">45°</text><text x="178" y="54" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">60°</text><text x="110" y="26" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">75°</text><text x="196" y="122" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">30°</text><text x="170" y="184" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">15°, 75°</text><text x="262" y="184" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">30°, 60°</text><text x="314" y="184" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">45°</text>
</svg>
<figcaption>Same speed, five angles. 15° and 75° land together, and so do 30° and 60°.</figcaption>
</figure>

Take 45° + α and 45° − α. Twice these, 90° + 2α and 90° − 2α, have the same sine, cos 2α. So the ranges are **equal**.

The low throw arrives sooner. The heights together make $\dfrac{v_0^2}{2g}$.

```ng-graph
id: path-graph
title: Aim it yourself
x: x (m) | 0 | 100
y: y (m) | 0 | 50
curve: your angle | max(0, x*tan(q*pi/180)-9.8*x^2/(2*v^2*cos(q*pi/180)^2))
curve: its partner | max(0, x*tan((90-q)*pi/180)-9.8*x^2/(2*v^2*cos((90-q)*pi/180)^2))
slider: v | speed (m s⁻¹) | 10 | 31 | 1 | 28
slider: q | angle (degrees) | 10 | 80 | 1 | 30
preset: 30 and 60 | v=28, q=30
preset: 45 alone | v=28, q=45
preset: slow | v=14, q=30
note: The two curves always come down at the same spot. At 45° they are one curve, and it reaches farthest.
```

```ng-numerical
id: range-num
title: How far does it go?
question: A ball is thrown at {{v}} m s⁻¹, {{q}}° above the ground. What is its range? (g = 9.8 m s⁻²)
var: v | 10 | 30 | 2
var: q | 15 | 75 | 5
answer: v*v*sin(2*q*pi/180)/9.8
unit: m
dp: 1
tol: 2
step: $2\theta={{2*q}}^\circ$, sine {{sin(2*q*pi/180):3}}
step: $R=\dfrac{ {{v}}^2\times{{sin(2*q*pi/180):3}} }{9.8}=$ **{{v*v*sin(2*q*pi/180)/9.8:1}} m**
step: Thrown at {{90-q}}° it lands at the same place.
```

**In one breath:** Angles that add up to 90° have the same range.

## Real throws

<figure class="fig" id="air">
<svg viewBox="0 0 340 170" role="img" aria-label="The ideal parabola and the shorter, lopsided path in real air" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M16,146L328,146" stroke-width="1.2"/><path d="M26,146L33.1,135.3L40.3,125.1L47.5,115.5L54.6,106.4L61.8,97.9L68.9,89.9L76,82.5L83.2,75.6L90.3,69.3L97.5,63.5L104.7,58.3L111.8,53.6L119,49.5L126.1,45.9L133.2,42.9L140.4,40.4L147.6,38.5L154.7,37.1L161.8,36.3L169,36L176.2,36.3L183.3,37.1L190.4,38.5L197.6,40.4L204.8,42.9L211.9,45.9L219.1,49.5L226.2,53.6L233.3,58.3L240.5,63.5L247.7,69.3L254.8,75.6L261.9,82.5L269.1,89.9L276.2,97.9L283.4,106.4L290.6,115.5L297.7,125.1L304.9,135.3L312,146" stroke-width="1.8" stroke-dasharray="5 4"/><path d="M26,146L28.3,142.5L30.6,139.1L32.9,135.7L35.1,132.5L37.3,129.3L39.6,126.2L41.8,123.2L43.9,120.2L46.1,117.3L48.3,114.6L50.4,111.9L52.5,109.2L54.7,106.7L56.8,104.2L58.9,101.8L60.9,99.4L63,97.1L65,94.9L67.1,92.8L69.1,90.7L71.1,88.7L73.1,86.8L75.1,85L77.1,83.2L79.1,81.4L81.1,79.8L83,78.2L85,76.7L86.9,75.2L88.8,73.8L90.8,72.5L92.7,71.2L94.6,70L96.5,68.8L98.4,67.8L100.3,66.7L102.1,65.8L104,64.9L105.9,64L107.7,63.3L109.6,62.5L111.4,61.9L113.2,61.3L115,60.7L116.9,60.3L118.7,59.8L120.5,59.5L122.3,59.2L124.1,58.9L125.9,58.8L127.6,58.6L129.4,58.6L131.2,58.5L132.9,58.6L134.7,58.7L136.5,58.9L138.2,59.1L139.9,59.4L141.7,59.7L143.4,60.1L145.1,60.5L146.8,61L148.5,61.6L150.3,62.2L151.9,62.9L153.6,63.6L155.3,64.4L157,65.2L158.7,66.1L160.4,67L162,68L163.7,69.1L165.3,70.2L167,71.3L168.6,72.5L170.2,73.8L171.9,75.1L173.5,76.5L175.1,77.9L176.7,79.4L178.3,80.9L179.9,82.4L181.5,84.1L183,85.7L184.6,87.5L186.2,89.2L187.7,91.1L189.3,92.9L190.8,94.9L192.4,96.8L193.9,98.8L195.4,100.9L196.9,103L198.4,105.2L199.9,107.4L201.4,109.6L202.9,111.9L204.4,114.3L205.9,116.7L207.3,119.1L208.8,121.6L210.2,124.1L211.6,126.7L213.1,129.3L214.5,131.9L215.9,134.6L217.3,137.4L218.7,140.1L220.1,143L221.5,145.8L221.6,146" stroke-width="2.6" class="u"/><text x="276" y="52" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">without air</text><text x="140" y="92" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">in air</text><text x="286" y="164" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none"></text>
</svg>
<figcaption>In air the ball falls short, and comes down steeper than it went up.</figcaption>
</figure>

**Air.** Drag takes speed away all the time. The range shrinks, and the best angle is below 45°.

**Height.** From above the ground a flatter throw is better: about 42° for a shot put released 2 m up.

```ng-graph
id: height-graph
title: The best angle from a raised hand
x: angle (degrees) | 0 | 90
y: range (m) | 0 | 30
curve: range | v*cos(x*pi/180)/9.8*(v*sin(x*pi/180)+sqrt((v*sin(x*pi/180))^2+19.6*h))
slider: v | speed (m s⁻¹) | 5 | 15 | 0.5 | 14
slider: h | height of release (m) | 0 | 5 | 0.5 | 2
preset: from the ground | v=14, h=0
preset: shot put | v=14, h=2
preset: slow, from high | v=6, h=5
note: Move the height up and watch the top of the curve slide to the left of 45°.
```

```ng-explain
id: hall-check
prompt: A hall is 5 m high. A ball leaves the floor at 20 m s⁻¹ (g = 10). What is the steepest angle allowed, and the range then?
lines: 3
answer: h = 20 sin²θ = 5, so sin θ = 1/2, θ = 30°. R = 40 sin 60° = 34.6 m.
```

**In one breath:** 45° is for no air and level ground only.

## Going round at a steady speed

<figure class="fig" id="circle">
<svg viewBox="0 0 340 216" role="img" aria-label="Uniform circular motion: velocity along the tangent, acceleration towards the centre at every point" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<circle cx="170" cy="108" r="66" stroke-width="1.2"/><circle cx="170" cy="108" r="3" fill="currentColor" stroke="none"/><path d="M232,85.4L218.8,49.2" stroke-width="2.2" class="u"/><path d="M217,44.1L223.9,51.2L216.2,53.9Z" stroke="none" class="uf" fill="currentColor"/><path d="M232,85.4L205.1,95.2" stroke-width="3" stroke="#E0B400"/><path d="M200.1,97.1L207.1,90.2L209.9,97.8Z" stroke="none" fill="#E0B400"/><circle cx="232" cy="85.4" r="4" fill="currentColor" stroke="none"/><path d="M147.4,46L111.2,59.2" stroke-width="2.2" class="u"/><path d="M106.1,61L113.2,54.1L115.9,61.8Z" stroke="none" class="uf" fill="currentColor"/><path d="M147.4,46L157.2,72.9" stroke-width="3" stroke="#E0B400"/><path d="M159.1,77.9L152.2,70.9L159.8,68.1Z" stroke="none" fill="#E0B400"/><circle cx="147.4" cy="46" r="4" fill="currentColor" stroke="none"/><path d="M108,130.6L121.2,166.8" stroke-width="2.2" class="u"/><path d="M123,171.9L116.1,164.8L123.8,162.1Z" stroke="none" class="uf" fill="currentColor"/><path d="M108,130.6L134.9,120.8" stroke-width="3" stroke="#E0B400"/><path d="M139.9,118.9L132.9,125.8L130.1,118.2Z" stroke="none" fill="#E0B400"/><circle cx="108" cy="130.6" r="4" fill="currentColor" stroke="none"/><path d="M192.6,170L228.8,156.8" stroke-width="2.2" class="u"/><path d="M233.9,155L226.8,161.9L224.1,154.2Z" stroke="none" class="uf" fill="currentColor"/><path d="M192.6,170L182.8,143.1" stroke-width="3" stroke="#E0B400"/><path d="M180.9,138.1L187.8,145.1L180.2,147.9Z" stroke="none" fill="#E0B400"/><circle cx="192.6" cy="170" r="4" fill="currentColor" stroke="none"/><text x="236" y="34" font-size="15" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">v</text><text x="208" y="88" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">a</text><text x="162" y="124" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">C</text>
</svg>
<figcaption>Coloured: velocity along the tangent. Gold: acceleration to the centre.</figcaption>
</figure>

In **[[uniform circular motion|uniform-circular-motion]]** the speed is constant, but the direction changes. So there is an acceleration.

It cannot have any part along v, or the speed would change. So it is **always at right angles to v**, and since the path bends inwards, it points to the centre: **[[centripetal acceleration|centripetal-acceleration]]**, “centre-seeking”.

:::tip Constant size, changing vector
The direction of a turns with the body. So a is **not** a constant vector, and v = v₀ + at and its partners must not be used.
:::

```ng-explain
id: ucm-check
prompt: Which of these stay the same in uniform circular motion: speed, velocity, size of a, a itself?
lines: 2
answer: Speed and the size of a. The two vectors keep turning. Over one full turn the average acceleration is zero.
```

**In one breath:** Steady speed, turning velocity, acceleration to the centre.

## How large is it?

<figure class="fig" id="simtri">
<svg viewBox="0 0 340 196" role="img" aria-label="Two similar triangles: radii with the displacement, velocities with the change of velocity" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M135.7,142.2A112,112 0 0 0 54.9,42.3" stroke-width="1.2"/><path d="M24,150L125.4,117.1" stroke-width="2.2"/><path d="M130.5,115.4L123.2,122L120.7,114.3Z" stroke="none" fill="currentColor"/><path d="M24,150L80.5,59.6" stroke-width="2.2"/><path d="M83.4,55L82,64.8L75.1,60.5Z" stroke="none" fill="currentColor"/><path d="M130.5,115.4L86.7,59.3" stroke-width="2.4" class="u"/><path d="M83.4,55L92.1,59.6L85.7,64.6Z" stroke="none" class="uf" fill="currentColor"/><circle cx="24" cy="150" r="3" fill="currentColor" stroke="none"/><path d="M48.7,142A26,26 0 0 0 37.8,128" stroke-width="1.2"/><text x="60" y="128" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Δθ</text><text x="76" y="150" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">R</text><text x="42" y="90" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">R</text><text x="126" y="84" font-size="14" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">Δr</text><text x="16" y="168" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">C</text><text x="138.5" y="129.4" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">P</text><text x="81.4" y="45" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">P′</text><path d="M300,160L269.5,66.2" stroke-width="2.2" class="u"/><path d="M267.9,61.1L274.5,68.4L266.8,70.9Z" stroke="none" class="uf" fill="currentColor"/><path d="M300,160L216.4,107.7" stroke-width="2.2" class="u"/><path d="M211.8,104.9L221.6,106.2L217.3,113.1Z" stroke="none" class="uf" fill="currentColor"/><path d="M267.9,61.1L216.1,101.6" stroke-width="3" stroke="#E0B400"/><path d="M211.8,104.9L216.4,96.2L221.4,102.5Z" stroke="none" fill="#E0B400"/><path d="M292,135.3A26,26 0 0 0 278,146.2" stroke-width="1.2"/><text x="276" y="128" font-size="12" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">Δθ</text><text x="292" y="100" font-size="14" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">v</text><text x="250" y="140" font-size="14" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">v′</text><text x="232" y="74" font-size="14" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">Δv</text><text x="80" y="190" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">positions</text><text x="270" y="190" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">velocities</text>
</svg>
<figcaption>Both triangles have two equal sides and the angle Δθ between them.</figcaption>
</figure>

The velocity is always at 90° to the radius, so when the radius turns by Δθ, the velocity turns by Δθ too. The two triangles are **similar**:

$$\frac{\Delta v}{v}=\frac{\Delta r}{R}$$

Divide by Δt and let it shrink:

:::formula Centripetal acceleration
$$a_c=\frac{v^2}{R}$$

Always towards the centre.
:::

```ng-video
id: video-centripetal
title: Visual understanding of centripetal acceleration formula | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=NH1_sO8QY3o
channel: Khan Academy
note: Then draw the two triangles from memory and write the ratio of their sides.
```

```ng-derive
id: derive-centripetal
title: Derive the centripetal acceleration
prompt: A body moves at constant speed v in a circle of radius R. Show that its acceleration is $v^2/R$ and points to the centre.
time: 8
check: Positions r, r′ and velocities v, v′ drawn, with Δr and Δv | 1
check: v ⟂ r and v′ ⟂ r′, so both triangles have the angle Δθ and are similar | 1
check: $\dfrac{\Delta v}{v}=\dfrac{\Delta r}{R}$ | 1
check: $a=\lim\dfrac{\Delta v}{\Delta t}=\dfrac{v}{R}\lim\dfrac{\Delta r}{\Delta t}=\dfrac{v^2}{R}$ | 1
check: As Δt → 0, Δv is perpendicular to v, towards the centre | 1
```

```ng-numerical
id: bend-num
title: Round the bend
question: A car takes a bend of radius {{R}} m at a steady {{k}} km/h. What is its acceleration?
var: R | 40 | 120 | 10
var: k | 36 | 72 | 9
let: v = k/3.6
answer: v*v/R
unit: m s⁻²
dp: 2
tol: 2
step: $v={{v:1}}$ m s⁻¹
step: $a_c=\dfrac{ {{v:1}}^2 }{ {{R}} }=$ **{{v*v/R:2}} m s⁻²**, towards the centre of the bend
```

**In one breath:** Similar triangles give Δv/v = Δr/R, so a = v²/R.

## Counting in turns

<figure class="fig" id="omega">
<svg viewBox="0 0 340 170" role="img" aria-label="Two points on one turning arm: same angle, longer path for the outer one" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M60,140L200,140A140,140 0 0 0 150,32.8Z" stroke-width="0.8" class="uf" fill="currentColor" fill-opacity="0.08"/><path d="M60,140L200,140" stroke-width="1.8"/><path d="M60,140L150,32.8" stroke-width="1.8"/><path d="M120,140A60,60 0 0 0 98.6,94" stroke-width="2.4" class="u"/><path d="M200,140A140,140 0 0 0 150,32.8" stroke-width="2.4" stroke="#E0B400"/><circle cx="60" cy="140" r="3.4" fill="currentColor" stroke="none"/><path d="M88,140A28,28 0 0 0 78,118.6" stroke-width="1.2"/><text x="100" y="128" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Δθ</text><text x="130" y="104" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">R Δθ</text><text x="200" y="70" font-size="13" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">2R Δθ</text><text x="90" y="157" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">R</text><text x="200" y="157" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">2R</text><text x="262" y="112" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">same ω</text><text x="262" y="130" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">double v</text>
</svg>
<figcaption>In the same time the outer point covers twice the arc.</figcaption>
</figure>

All points of a wheel turn through the same angle. The **[[angular speed|angular-speed]]** ω is that angle, in [[radians|radian]], per second:

:::formula Angular speed
$$\omega=\frac{\Delta\theta}{\Delta t}=\frac{2\pi}{T}=2\pi\nu$$

$$v=R\omega\qquad a_c=\omega^2R$$

T = [[time period|time-period]], ν = 1/T = [[frequency]] in Hz.
:::

v²/R falls with R, ω²R grows. Both are right: one compares points of equal **speed**, the other points of equal **ω**.

A blood **[[centrifuge]]** turns 50 times a second. At R = 10 cm, a = (2π × 50)² × 0.10 = 9900 m s⁻², a thousand times g. Blood cells settle in minutes, not hours.

```ng-mnemonic
id: vrow
title: From angle to arc
trick: **V**ery **R**ound **O**range: **v** = **R** **ω**
meaning: Multiply by R to go from the angle to the arc: s = Rθ, v = Rω. The acceleration takes one more ω: a = vω = ω²R.
prompt: Two points of one wheel, one twice as far out. Compare their ω, v and centripetal acceleration.
```

```ng-numerical
id: whirl-num
title: A stone on a string
question: A stone on a string of {{r}} cm makes {{n}} turns in 20 s. What is its centripetal acceleration?
var: r | 40 | 100 | 10
var: n | 10 | 30 | 2
let: w = 2*pi*n/20
answer: w*w*r/100
unit: m s⁻²
dp: 1
tol: 2
step: $\omega=\dfrac{2\pi\times{{n}} }{20}={{w:2}}$ rad s⁻¹
step: $a_c=\omega^2R={{w:2}}^2\times{{r/100}}=$ **{{w*w*r/100:1}} m s⁻²**
```

**In one breath:** One ω for the whole wheel; v = Rω, a = ω²R.

## A walk with equal turns

<figure class="fig" id="hexagon">
<svg viewBox="0 0 340 190" role="img" aria-label="A walk that turns left by 60 degrees after every side and closes into a hexagon" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M132,161.8L202.6,161.8" stroke-width="2.2" class="u"/><path d="M208,161.8L199,165.9L199,157.8Z" stroke="none" class="uf" fill="currentColor"/><path d="M208,161.8L243.3,100.7" stroke-width="2.2" class="u"/><path d="M246,96L245,105.8L238,101.8Z" stroke="none" class="uf" fill="currentColor"/><path d="M246,96L210.7,34.9" stroke-width="2.2" class="u"/><path d="M208,30.2L216,36L209,40Z" stroke="none" class="uf" fill="currentColor"/><path d="M208,30.2L137.4,30.2" stroke-width="2.2" class="u"/><path d="M132,30.2L141,26.1L141,34.2Z" stroke="none" class="uf" fill="currentColor"/><path d="M132,30.2L96.7,91.3" stroke-width="2.2" class="u"/><path d="M94,96L95,86.2L102,90.2Z" stroke="none" class="uf" fill="currentColor"/><path d="M94,96L129.3,157.1" stroke-width="2.2" class="u"/><path d="M132,161.8L124,156L131,152Z" stroke="none" class="uf" fill="currentColor"/><path d="M132,161.8L239.3,99.7" stroke-width="3" stroke="#E0B400"/><path d="M244,97L238.2,105L234.2,98Z" stroke="none" fill="#E0B400"/><path d="M132,161.8L205.3,37.8" stroke-width="3" stroke="#E0B400"/><path d="M208,33.2L206.9,43L199.9,38.9Z" stroke="none" fill="#E0B400"/><circle cx="132" cy="161.8" r="4" fill="currentColor" stroke="none"/><text x="122" y="175.8" font-size="12" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">start</text><text x="215" y="177.9" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">1</text><text x="260" y="100" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">2</text><text x="215" y="22.1" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">3</text><text x="125" y="22.1" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">4</text><text x="80" y="100" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">5</text>
</svg>
<figcaption>Every side is s, every turn is 60°.</figcaption>
</figure>

A driver goes s metres, turns 60° left, and repeats. After six sides the driver is home.

| sides | path | displacement |
|---|---|---|
| 2 | 2s | $\sqrt3\,s$ |
| 3 | 3s | $2s$ |
| 6 | 6s | 0 |

```ng-numerical
id: hex-num
title: After eight sides
question: A car drives {{s}} m, turns 60° left, and repeats. How far from the start is it after 8 sides?
var: s | 100 | 500 | 50
answer: s*sqrt(3)
unit: m
dp: 0
tol: 1
step: After 6 sides it is back at the start.
step: The other two sides make 60° with each other: $R=2s\cos30^\circ$
step: $=$ **{{s*sqrt(3):0}} m**, after a path of {{8*s}} m
```

**In one breath:** Add the sides as arrows; a full round is worth nothing.

## The six puzzles, answered

1. **4 and 3.** Between 1 and 7 km, and 5 km if you turn by 90°.
2. **Running in rain.** Lean the umbrella forwards.
3. **Dropped or thrown.** Both together.
4. **The river.** Straight across. The drift costs no time.
5. **30° or 60°.** The same distance, since 30 + 60 = 90.
6. **The bend.** Yes: v²/R, towards the inside of the bend.

```ng-explain
id: six-again
prompt: Correct your page of guesses. Beside each write the two directions that had to be kept apart.
lines: 4
answer: 1 east and north · 2 down and forwards · 3 down and sideways · 4 across and downstream · 5 up and across · 6 along v and across v
```

**In one breath:** Name the two directions first; the rest is Chapter 2.

## Drawings to have ready

```ng-draw
id: draw-flight
title: Draw the flight with five velocity arrows
svg: ref: notes#flight
time: 5
```

```ng-draw
id: draw-cosine
title: Draw the parallelogram for the law of cosines
svg: ref: notes#cosine
time: 4
```

```ng-draw
id: draw-simtri
title: Draw the two similar triangles of circular motion
svg: ref: notes#simtri
time: 5
```

```ng-draw
id: draw-comp
title: Draw a vector and its components
svg: ref: notes#comp
time: 2
```

```ng-explain
id: last-check
prompt: Without looking: write the time of flight, the greatest height, the range, and the two forms of the centripetal acceleration.
lines: 5
answer: 2v₀ sin θ/g · v₀² sin²θ/2g · v₀² sin 2θ/g · v²/R and ω²R
```

**In one breath:** One arrow split in two, one parabola, one circle.
