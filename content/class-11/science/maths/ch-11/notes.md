# Ch 11 · Introduction to Three Dimensional Geometry

A lamp above a table, a drone, a tooth in a scan: none of them lies on a sheet of paper. One more number is enough to catch them all. One question runs through the chapter: **how far along, how far across, how far up?**

*Read beside the book:* [NCERT Mathematics Class 11, Chapter 11](https://ncert.nic.in/textbook.php?kemh1=11-14). The italic line under a heading names the place there. In most drawings **gold is the third step, up**, or whatever that step leads to.

:::tip You need from earlier
- **Coordinates in the plane**, distance and mid-point (Class 10, Ch 9).
- **Pythagoras** (Class 9).
- **A curve as a rule about distances**, circle and ellipse (Ch 10).
- **Mirror images** in the axes (Class 9).
:::

## Six puzzles to settle

*NCERT 11.1*

<figure class="fig" id="six">
<svg viewBox="0 0 340 172" role="img" aria-label="Six small question cards" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="6" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="16" y="23" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">1</text><text x="58" y="48" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a bulb in a room</text><text x="58" y="68" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">numbers needed?</text><rect x="118" y="6" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="128" y="23" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">2</text><text x="170" y="48" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a 90 cm rod</text><text x="170" y="68" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">box 60, 60, 30</text><rect x="230" y="6" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="240" y="23" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">3</text><text x="282" y="48" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">three walls cross</text><text x="282" y="68" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">how many parts?</text><rect x="6" y="90" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="16" y="107" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">4</text><text x="58" y="132" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">x = 3</text><text x="58" y="152" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">only a point?</text><rect x="118" y="90" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="128" y="107" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">5</text><text x="170" y="132" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">corner to corner</text><text x="170" y="152" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">fly or crawl?</text><rect x="230" y="90" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="240" y="107" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">6</text><text x="282" y="132" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">your phone</text><text x="282" y="152" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">where am I?</text></svg>
<figcaption>Six small questions. Guess first.</figcaption>
</figure>

1. A bulb hangs in a room. How many numbers does a friend need to find the place with a tape?
2. Does a thin rod of 90 cm fit into a closed box of 60 by 60 by 30 cm?
3. Two lines that cross cut a sheet into four parts. Into how many parts do three planes cut space?
4. On the number line ${x=3}$ is a point. What is it in a room?
5. From one corner of a cube to the opposite one: how much longer is the way for an ant than for a fly?
6. Your phone knows its distances from three satellites. Does it know where it is?

```ng-explain
id: six-guess
prompt: On paper, write 1 to 6 with a guess for each. Leave a line free under every guess.
lines: 3
answer: Keep the page. The last section returns to all six.
```

**In one breath:** Six guesses on paper, six answers at the end.

## Two numbers are not enough

*NCERT 11.1*

<figure class="fig" id="room">
<svg viewBox="0 0 340 232" role="img" aria-label="A bulb in the corner of a room with its distances from the two walls and the floor" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M122,170 L59.5,222.5 L234.5,222.5 L297,170 Z" class="uf" fill-opacity="0.1" stroke="none"/><path d="M122,170 L59.5,222.5 L59.5,72.5 L122,20 Z" class="uf" fill-opacity="0.2" stroke="none"/><path d="M122,170 L297,170 L297,20 L122,20 Z" class="uf" fill-opacity="0.05" stroke="none"/><path d="M59.5,222.5 L122,170 L297,170" stroke-width="1.6"/><path d="M122,170 L122,20" stroke-width="1.6"/><path d="M197,41 L197,116" stroke-width="1.2"/><path d="M197,116 L197,191" stroke-width="3.2" stroke="#E0B400"/><path d="M197,116 L97,116" stroke-width="2.4" class="u"/><path d="M197,116 L222,95" stroke-width="2.4"/><circle cx="197" cy="191" r="3" fill="currentColor" stroke="none"/><circle cx="97" cy="116" r="3" fill="currentColor" stroke="none"/><circle cx="222" cy="95" r="3" fill="currentColor" stroke="none"/><circle cx="197" cy="116" r="7" fill="#E0B400" stroke="currentColor" stroke-width="1"/><text x="204" y="141" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">3 m up</text><text x="149" y="109" font-size="13" text-anchor="middle" class="uf" stroke="none" font-weight="700">4 m</text><text x="228" y="91" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">2 m</text><text x="227" y="217" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">floor</text><text x="72" y="99.5" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">side wall</text><text x="252" y="37.5" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">back wall</text></svg>
<figcaption>2 m from the back wall, 4 m from the side wall, 3 m above the floor.</figcaption>
</figure>

In a plane two numbers fix a point. In a room two numbers fix only a place on the floor. The bulb, its shadow straight below and a fly straight above share those two numbers. The **height** tells them apart.

So we measure from three surfaces at right angles: two walls and the floor. That gives three numbers, always in the same order.

```ng-explain
id: check-room
prompt: Sit in your room and choose the corner to your left as the start. Write the three numbers for the switch, the door handle and the lamp. Estimate in metres.
lines: 3
answer: Any order is fine as long as it is the same for all three: for example from wall 1, from wall 2, from the floor.
```

**In one breath:** A flat place needs two numbers, a place in a room needs three.

## Three axes through one point

*NCERT 11.2*

```ng-figure
id: axes
title: Axes and planes
svg:
<svg viewBox="0 0 340 228" role="img" aria-label="Three axes at right angles through O with the xy-, yz- and zx-plane" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M140,150 L86,195.4 L194,195.4 L248,150 Z" class="uf" fill-opacity="0.22" stroke="none"/><path d="M140,150 L248,150 L248,42 L140,42 Z" class="uf" fill-opacity="0.08" stroke="none"/><path d="M140,150 L86,195.4 L86,87.4 L140,42 Z" class="uf" fill-opacity="0.14" stroke="none"/><path d="M161.6,131.9 L64.4,213.5" stroke-width="1.4" stroke-opacity="0.75"/><path d="M66.6,207.9 L64.4,213.5 L70.3,212.3" stroke-width="1.4" stroke-opacity="0.75"/><text x="55.4" y="221.5" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">x</text><path d="M96.8,150 L296.6,150" stroke-width="1.4" stroke-opacity="0.75"/><path d="M291.3,152.9 L296.6,150 L291.3,147.1" stroke-width="1.4" stroke-opacity="0.75"/><text x="300.6" y="142" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">y</text><path d="M140,193.2 L140,17.7" stroke-width="1.4" stroke-opacity="0.75"/><path d="M142.9,23 L140,17.7 L137.1,23" stroke-width="1.4" stroke-opacity="0.75"/><text x="130" y="23.7" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">z</text><circle cx="140" cy="150" r="4" fill="currentColor" stroke="none"/><text x="120" y="142" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">O</text></svg>
caption: The x-axis comes towards you, the y-axis goes right, the z-axis goes up.
part: 175, 175 | xy-plane | The floor. Here z = 0.
part: 210, 80 | yz-plane | The back wall. Here x = 0.
part: 102, 117 | zx-plane | The side wall. Here y = 0.
part: 140, 150 | Origin O | All three are 0.
```

Three lines through the [[origin]] O, each at a right angle to the other two: the x-, y- and z-[[axes|axis]]. They go on beyond O; there the numbers are negative. Two axes at a time span a flat surface. These are the three **[[coordinate planes|coordinate-planes]]**.

Each plane is named after the axes that lie **in** it. The letter that is missing is the coordinate that is 0.

```ng-mnemonic
id: mn-missing
title: Which coordinate is zero?
trick: The **missing letter** is **zero**.
meaning: **xy**-plane: z is missing, so z = 0. **yz**-plane: x = 0. **zx**-plane: y = 0.
prompt: Which coordinate is 0 in the yz-plane, and how do you remember it?
```

```ng-video
id: video-intro
title: Introduction to 3D | Introduction to 3D | Grade 11 | Math | Khan Academy
youtube: https://www.youtube.com/watch?v=56A3h5FK_k4
channel: Khan Academy India - English
note: Then draw the three axes from memory and write the names of the three planes into the drawing.
```

**In one breath:** Three axes, three planes, one common point O.

## Which way is up?

*NCERT 11.2, Fig 11.1*

<figure class="fig" id="screw">
<svg viewBox="0 0 340 176" role="img" aria-label="Turn from the x-axis to the y-axis: the z-axis points the way a right-handed screw moves, up" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M150,120 L98,163.7" stroke-width="1.4" stroke-opacity="0.75"/><path d="M100.2,158.1 L98,163.7 L103.9,162.5" stroke-width="1.4" stroke-opacity="0.75"/><text x="89" y="171.7" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">x</text><path d="M150,120 L280,120" stroke-width="1.4" stroke-opacity="0.75"/><path d="M274.7,122.9 L280,120 L274.7,117.1" stroke-width="1.4" stroke-opacity="0.75"/><text x="284" y="112" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">y</text><path d="M150,120 L150,16" stroke-width="1.4" stroke-opacity="0.75"/><path d="M152.9,21.3 L150,16 L147.1,21.3" stroke-width="1.4" stroke-opacity="0.75"/><text x="140" y="22" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">z</text><path d="M127.2,148 L132.9,147.6 L138.7,147 L144.6,146.2 L150.6,145.3 L156.5,144.2 L162.4,143 L168.2,141.6 L173.9,140.1 L179.5,138.4 L184.8,136.7 L190,134.8 L194.9,132.9 L199.5,130.9 L203.8,128.8 L207.8,126.6 L211.5,124.4 L214.7,122.2" stroke-width="2.4" class="u"/><path d="M203.8,128.8 L214.7,122.2" stroke-width="2.4" class="u"/><path d="M211.7,127.4 L214.7,122.2 L208.7,122.5" stroke-width="2.4" class="u"/><path d="M150,94 L150,42" stroke-width="3.4" stroke="#E0B400"/><path d="M152.9,47.3 L150,42 L147.1,47.3" stroke-width="3.4" stroke="#E0B400"/><text x="162" y="68" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">the screw climbs</text><text x="205.8" y="158" font-size="12.5" text-anchor="start" class="uf" stroke="none" font-weight="700">turn x to y</text></svg>
<figcaption>Turn from x to y as you turn a screw. It climbs along z.</figcaption>
</figure>

Two drawings of axes can be mirror images of each other, like a left and a right shoe. To make everyone mean the same, we agree on one of them. It is called a [[right-handed system|right-handed-system]].

**Test with your hand:** let the fingers of the right hand curl from x to y. The thumb shows z.

```ng-draw
id: draw-axes
title: Draw the axes and the three planes
svg: ref: notes#axes
time: 3
```

```ng-explain
id: check-hand
prompt: In a drawing x points right and y points up on the page. Where does z point?
lines: 2
answer: Out of the page, towards you. Curl the right hand from right to up: the thumb points at your face.
```

**In one breath:** Curl from x to y with the right hand; the thumb is z.

## Along, across, up

*NCERT 11.3, Fig 11.2*

```ng-steps
id: locate
title: Walk to P (2, 3, 6)
svg:
<svg viewBox="0 0 330 262" role="img" aria-label="From O two steps along x to L, three along y to M, six up to P (2, 3, 6)" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><g data-step="1"><path d="M110,190 L50,240.4 L206,240.4 L266,190 Z" class="uf" fill-opacity="0.1" stroke="none"/><path d="M110,190 L45.2,244.4" stroke-width="1.4" stroke-opacity="0.75"/><path d="M47.4,238.8 L45.2,244.4 L51.1,243.2" stroke-width="1.4" stroke-opacity="0.75"/><text x="36.2" y="252.4" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">x</text><path d="M110,190 L302,190" stroke-width="1.4" stroke-opacity="0.75"/><path d="M296.7,192.9 L302,190 L296.7,187.1" stroke-width="1.4" stroke-opacity="0.75"/><text x="306" y="182" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">y</text><path d="M110,190 L110,12.4" stroke-width="1.4" stroke-opacity="0.75"/><path d="M112.9,17.7 L110,12.4 L107.1,17.7" stroke-width="1.4" stroke-opacity="0.75"/><text x="100" y="18.4" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">z</text><circle cx="110" cy="190" r="4" fill="currentColor" stroke="none"/><text x="102" y="186" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">O</text><circle cx="98" cy="200.1" r="1.8" fill="currentColor" stroke="none"/><circle cx="86" cy="210.2" r="1.8" fill="currentColor" stroke="none"/><circle cx="74" cy="220.2" r="1.8" fill="currentColor" stroke="none"/><circle cx="62" cy="230.3" r="1.8" fill="currentColor" stroke="none"/><circle cx="134" cy="190" r="1.8" fill="currentColor" stroke="none"/><circle cx="158" cy="190" r="1.8" fill="currentColor" stroke="none"/><circle cx="182" cy="190" r="1.8" fill="currentColor" stroke="none"/><circle cx="206" cy="190" r="1.8" fill="currentColor" stroke="none"/><circle cx="230" cy="190" r="1.8" fill="currentColor" stroke="none"/><circle cx="254" cy="190" r="1.8" fill="currentColor" stroke="none"/><circle cx="110" cy="166" r="1.8" fill="currentColor" stroke="none"/><circle cx="110" cy="142" r="1.8" fill="currentColor" stroke="none"/><circle cx="110" cy="118" r="1.8" fill="currentColor" stroke="none"/><circle cx="110" cy="94" r="1.8" fill="currentColor" stroke="none"/><circle cx="110" cy="70" r="1.8" fill="currentColor" stroke="none"/><circle cx="110" cy="46" r="1.8" fill="currentColor" stroke="none"/></g><g data-step="2"><path d="M110,190 L86,210.2" stroke-width="3.4" class="u"/><circle cx="86" cy="210.2" r="4" fill="currentColor" stroke="none"/><text x="77" y="211.2" font-size="13" text-anchor="end" class="uf" stroke="none" font-weight="700">2</text><text x="87" y="228.2" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">L</text></g><g data-step="3"><path d="M86,210.2 L158,210.2" stroke-width="3.4"/><circle cx="158" cy="210.2" r="4" fill="currentColor" stroke="none"/><text x="126" y="227.2" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><text x="167" y="222.2" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">M (2, 3, 0)</text></g><g data-step="4"><path d="M158,210.2 L158,66.2" stroke-width="3.6" stroke="#E0B400"/><circle cx="158" cy="66.2" r="4" fill="currentColor" stroke="none"/><text x="167" y="138.2" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">6</text><text x="167" y="68.2" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">P (2, 3, 6)</text></g></svg>
step: Start at O, on the floor.
step: **Along** the x-axis: 2 steps, to L.
step: **Across**, parallel to the y-axis: 3 steps, to M. You are still on the floor.
step: **Up**, parallel to the z-axis: 6 steps, to **P (2, 3, 6)**.
```

Backwards it works too. Drop a perpendicular from P to the floor: its [[foot|foot-of-the-perpendicular]] is M. From M go straight to the x-axis, to L. Then ${OL=x}{,}$ ${LM=y}$ and ${MP=z}.$

Every point has exactly one [[ordered triplet|ordered-triplet]] ${(x,y,z)}{,}$ and every triplet has exactly one point. Order counts: ${(2,3,6)}$ and ${(6,3,2)}$ are two different places.

```ng-draw
id: draw-locate
title: Draw P (2, 3, 6) with its three steps
svg: ref: notes#locate
time: 4
```

```ng-explain
id: check-locate
prompt: Describe the walk from O to (4, −2, 3) and to (−1, 2, −3).
lines: 2
answer: First: 4 forward, 2 to the left, 3 up. Second: 1 back, 2 to the right, 3 down.
```

**In one breath:** x along, y across, z up: three steps to any point.

## The box behind a point

*NCERT 11.3, Fig 11.3, Example 1*

```ng-figure
id: pbox
title: The box of P (2, 3, 6)
svg:
<svg viewBox="0 0 340 270" role="img" aria-label="The box of P (2, 3, 6) with its eight corners" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M120,200 L94,221.8 L172,221.8 L198,200 Z" class="uf" fill-opacity="0.16" stroke="none"/><path d="M120,44 L120,200" stroke-width="1.3" stroke-dasharray="4 4"/><path d="M198,200 L120,200" stroke-width="1.3" stroke-dasharray="4 4"/><path d="M198,44 L120,44" stroke-width="1.3" stroke-dasharray="4 4"/><path d="M198,44 L198,200" stroke-width="1.3" stroke-dasharray="4 4"/><path d="M94,221.8 L120,200" stroke-width="1.3" stroke-dasharray="4 4"/><path d="M94,65.8 L120,44" stroke-width="1.3" stroke-dasharray="4 4"/><path d="M94,65.8 L94,221.8" stroke-width="1.3" stroke-dasharray="4 4"/><path d="M172,221.8 L198,200" stroke-width="1.3" stroke-dasharray="4 4"/><path d="M172,221.8 L94,221.8" stroke-width="1.3" stroke-dasharray="4 4"/><path d="M172,65.8 L198,44" stroke-width="1.3" stroke-dasharray="4 4"/><path d="M172,65.8 L94,65.8" stroke-width="1.3" stroke-dasharray="4 4"/><path d="M172,65.8 L172,221.8" stroke-width="1.3" stroke-dasharray="4 4"/><path d="M120,200 L60.2,250.2" stroke-width="1.4" stroke-opacity="0.75"/><path d="M62.4,244.6 L60.2,250.2 L66.1,249" stroke-width="1.4" stroke-opacity="0.75"/><text x="51.2" y="258.2" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">x</text><path d="M120,200 L291.6,200" stroke-width="1.4" stroke-opacity="0.75"/><path d="M286.3,202.9 L291.6,200 L286.3,197.1" stroke-width="1.4" stroke-opacity="0.75"/><text x="295.6" y="192" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">y</text><path d="M120,200 L120,10.2" stroke-width="1.4" stroke-opacity="0.75"/><path d="M122.9,15.5 L120,10.2 L117.1,15.5" stroke-width="1.4" stroke-opacity="0.75"/><text x="110" y="16.2" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">z</text><path d="M172,221.8 L172,65.8" stroke-width="3.4" stroke="#E0B400"/><circle cx="120" cy="200" r="3.5" fill="currentColor" stroke="none"/><circle cx="94" cy="221.8" r="3.5" fill="currentColor" stroke="none"/><circle cx="198" cy="200" r="3.5" fill="currentColor" stroke="none"/><circle cx="120" cy="44" r="3.5" fill="currentColor" stroke="none"/><circle cx="172" cy="221.8" r="3.5" fill="currentColor" stroke="none"/><circle cx="94" cy="65.8" r="3.5" fill="currentColor" stroke="none"/><circle cx="198" cy="44" r="3.5" fill="currentColor" stroke="none"/><circle cx="172" cy="65.8" r="3.5" fill="currentColor" stroke="none"/><text x="181" y="78.8" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">P</text><text x="86" y="223.8" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">A</text><text x="205" y="193" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">B</text><text x="122" y="37" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">C</text></svg>
caption: O and P are opposite corners. Each corner keeps some of the numbers 2, 3, 6 and puts 0 for the others.
part: 172, 222 | (2, 3, 0) | On the floor, below P.
part: 94, 66 | (2, 0, 6) | On the side wall: y = 0.
part: 198, 44 | (0, 3, 6) | On the back wall: x = 0.
part: 120, 200 | (0, 0, 0) | The corner opposite P.
```

The three steps are edges of a [[box|cuboid]]. With ${P(2,3,6)}$ you can name all eight corners without measuring. On the axes lie ${A(2,0,0)}{,}$ ${B(0,3,0)}$ and ${C(0,0,6)}.$

The box explains what the numbers are: **x, y and z tell how far P is from the yz-, zx- and xy-plane**, with a sign for the side.

```ng-explain
id: check-box
prompt: The box of a point Q has the corner (5, 0, 0) on the x-axis and the corner (0, 4, 7) on the back wall. Name Q and the corner below Q.
lines: 2
answer: Q is (5, 4, 7). The corner below it on the floor is (5, 4, 0).
```

**In one breath:** Each corner of the box is P with some numbers put to 0.

## What the zeros tell

*NCERT 11.3, note · Exercise 11.1, Q 1, 2, 4*

```ng-fill
id: zeros-fill
title: Read the place from the zeros
cols: Point | Where it lies
row: (5, 0, 0) | [[on the x-axis]]
row: (0, 0, −2) | [[on the z-axis, below O]]
row: (4, 1, 0) | [[in the xy-plane]]
row: (0, 4, 1) | [[in the yz-plane]]
row: [[(a, 0, c)]] | any point of the zx-plane
row: [[(0, b, 0)]] | any point of the y-axis
```

**One zero** puts the point in a plane. **Two zeros** put it on an axis. Three zeros: only O.

:::tip Axis or plane
On the **y-axis** the y may be anything and the **other two** are 0. “On the y-axis, so y = 0” is a common slip in this chapter.
:::

**In one breath:** One zero means a plane, two zeros an axis.

## How far from a plane, how far from an axis?

*NCERT 11.3, a step further*

<figure class="fig" id="near">
<svg viewBox="0 0 330 262" role="img" aria-label="P (2, 3, 6) is 6 above the floor and root 13 away from the z-axis" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M110,196 L47.5,248.5 L197.5,248.5 L260,196 Z" class="uf" fill-opacity="0.1" stroke="none"/><path d="M110,196 L47.5,248.5" stroke-width="1.4" stroke-opacity="0.75"/><path d="M49.7,242.9 L47.5,248.5 L53.4,247.3" stroke-width="1.4" stroke-opacity="0.75"/><text x="38.5" y="256.5" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">x</text><path d="M110,196 L295,196" stroke-width="1.4" stroke-opacity="0.75"/><path d="M289.7,198.9 L295,196 L289.7,193.1" stroke-width="1.4" stroke-opacity="0.75"/><text x="299" y="188" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">y</text><path d="M110,196 L110,13.5" stroke-width="1.4" stroke-opacity="0.75"/><path d="M112.9,18.8 L110,13.5 L107.1,18.8" stroke-width="1.4" stroke-opacity="0.75"/><text x="100" y="19.5" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">z</text><path d="M110,196 L85,217 L160,217" stroke-width="1.6" stroke-dasharray="4 4"/><path d="M110,196 L160,217" stroke-width="1.8" stroke-dasharray="2 4"/><path d="M160,217 L160,67" stroke-width="3.4" stroke="#E0B400"/><path d="M110,46 L160,67" stroke-width="3.2" class="u"/><circle cx="160" cy="217" r="4" fill="currentColor" stroke="none"/><circle cx="160" cy="67" r="4" fill="currentColor" stroke="none"/><circle cx="110" cy="46" r="4" fill="currentColor" stroke="none"/><text x="169" y="142" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">6 to the floor</text><text x="169" y="72" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">P</text><text x="147" y="47.5" font-size="12.5" text-anchor="start" class="uf" stroke="none" font-weight="700">√13 to the axis</text><text x="87.5" y="208.5" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">2</text><text x="122.5" y="234" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text></svg>
<figcaption>To the floor: 6, one number. To the z-axis: √13, from the other two numbers.</figcaption>
</figure>

To the **plane** one number is enough: ${P(2,3,6)}$ is 6 above the xy-plane.

To an **axis** you need the other two. The z-axis runs straight up, so the height does not matter. What counts is how far away you stand on the floor: ${\sqrt{2^2+3^2}=\sqrt{13}}.$

:::formula Distance from a plane and from an axis
$$\begin{aligned}\text{xy-plane:}&\ |z|\\\text{z-axis:}&\ \sqrt{x^2+y^2}\end{aligned}$$
the others in the same way: leave out the letter of the axis
:::

```ng-explain
id: check-near
prompt: How far is P (2, 3, 6) from the x-axis and from the y-axis? To which axis is it nearest?
lines: 2
answer: x-axis: √(9 + 36) = √45. y-axis: √(4 + 36) = √40. It is nearest to the z-axis, √13.
```

**In one breath:** A plane needs one number, an axis the other two.

## Eight rooms around one corner

*NCERT 11.2, 11.3, Table 11.1*

<figure class="fig" id="cube">
<svg viewBox="0 0 300 236" role="img" aria-label="A cube cut by three planes into eight small cubes" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M56.3,218.4 L188.3,218.4 L188.3,86.4 L56.3,86.4 Z" class="uf" fill-opacity="0.07" stroke="none"/><path d="M56.3,86.4 L188.3,86.4 L243.7,41.6 L111.7,41.6 Z" class="uf" fill-opacity="0.2" stroke="none"/><path d="M188.3,218.4 L243.7,173.6 L243.7,41.6 L188.3,86.4 Z" class="uf" fill-opacity="0.13" stroke="none"/><path d="M56.3,218.4 L188.3,218.4 L188.3,86.4 L56.3,86.4 Z" stroke-width="2"/><path d="M56.3,86.4 L111.7,41.6 L243.7,41.6 L188.3,86.4" stroke-width="2"/><path d="M243.7,41.6 L243.7,173.6 L188.3,218.4" stroke-width="2"/><path d="M122.3,218.4 L122.3,86.4" stroke-width="1.6" class="u"/><path d="M56.3,152.4 L188.3,152.4" stroke-width="1.6" class="u"/><path d="M122.3,86.4 L177.7,41.6" stroke-width="1.6" class="u"/><path d="M84,64 L216,64" stroke-width="1.6" class="u"/><path d="M216,64 L216,196" stroke-width="1.6" class="u"/><path d="M188.3,152.4 L243.7,107.6" stroke-width="1.6" class="u"/><text x="155.3" y="124.4" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">I</text><text x="89.3" y="124.4" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">IV</text><text x="155.3" y="190.4" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">V</text><text x="89.3" y="190.4" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">VIII</text><text x="196.9" y="57.8" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">II</text><text x="130.9" y="57.8" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">III</text><text x="229.9" y="156.8" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">VI</text></svg>
<figcaption>Three cuts, eight parts. Seven can be seen; VII is hidden at the back.</figcaption>
</figure>

Three planes cut space into ${2\cdot2\cdot2=8}$ parts, because each of the three signs can be plus or minus. They are called [[octants|octant]].

<figure class="fig" id="octants">
<svg viewBox="0 0 340 206" role="img" aria-label="Seen from above: quadrants one to four above the floor are octants I to IV, below the floor V to VIII" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="16" y="44" width="136" height="136" rx="6" fill="#E0B400" fill-opacity="0.16" stroke="none"/><path d="M12,112 L160,112" stroke-width="1.4"/><path d="M154.7,114.9 L160,112 L154.7,109.1" stroke-width="1.4"/><path d="M84,184 L84,36" stroke-width="1.4"/><path d="M86.9,41.3 L84,36 L81.1,41.3" stroke-width="1.4"/><text x="158" y="128" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">x</text><text x="94" y="42" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">y</text><text x="84" y="20" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">above: z &gt; 0</text><text x="119" y="80" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">I</text><text x="119" y="97" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">+ +</text><text x="49" y="80" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">II</text><text x="49" y="97" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">− +</text><text x="49" y="152" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">III</text><text x="49" y="169" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">− −</text><text x="119" y="152" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">IV</text><text x="119" y="169" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">+ −</text><rect x="188" y="44" width="136" height="136" rx="6" class="uf" fill-opacity="0.12" stroke="none"/><path d="M184,112 L332,112" stroke-width="1.4"/><path d="M326.7,114.9 L332,112 L326.7,109.1" stroke-width="1.4"/><path d="M256,184 L256,36" stroke-width="1.4"/><path d="M258.9,41.3 L256,36 L253.1,41.3" stroke-width="1.4"/><text x="330" y="128" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">x</text><text x="266" y="42" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">y</text><text x="256" y="20" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">below: z &lt; 0</text><text x="291" y="80" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">V</text><text x="291" y="97" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">+ +</text><text x="221" y="80" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">VI</text><text x="221" y="97" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">− +</text><text x="221" y="152" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">VII</text><text x="221" y="169" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">− −</text><text x="291" y="152" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">VIII</text><text x="291" y="169" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">+ −</text></svg>
<figcaption>The floor plan, upstairs and downstairs. The signs of x and y are written below each number.</figcaption>
</figure>

Upstairs, I to IV go round like the four [[quadrants|quadrant]] of the plane. Downstairs, the same four rooms are called V to VIII.

```ng-mnemonic
id: mn-plus4
title: Name the octant in two looks
trick: **Quadrant first.** Underground? **Add four.**
meaning: x and y give the **quadrant**, 1 to 4. If z is negative, **add 4**. (−3, 1, −2): quadrant 2, below, so octant VI.
prompt: In which octant does (−3, 1, −2) lie, and what is the quick way?
```

```ng-fill
id: octant-fill
title: Which octant?
cols: Point | Octant
row: (3, 5, 2) | [[I]]
row: (3, −5, 2) | [[IV]]
row: (−3, −5, 2) | [[III]]
row: (3, 5, −2) | [[V]]
row: (−3, −5, −2) | [[VII]]
row: (3, −5, −2) | [[VIII]]
```

:::tip A zero has no octant
(0, 3, 5) lies **between** the rooms, in the wall. Points of the coordinate planes belong to no octant.
:::

**In one breath:** Quadrant from x and y; below the floor add four.

## Mirrors

*NCERT 11.3, a step further*

<figure class="fig" id="mirror">
<svg viewBox="0 0 330 262" role="img" aria-label="Q (2, 3, 4) and its mirror image Q prime (2, 3, minus 4) under the floor" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M110,118 L55,164.2 L209,164.2 L264,118 Z" class="uf" fill-opacity="0.16" stroke="none"/><path d="M110,118 L50.6,167.9" stroke-width="1.4" stroke-opacity="0.75"/><path d="M52.8,162.3 L50.6,167.9 L56.5,166.7" stroke-width="1.4" stroke-opacity="0.75"/><text x="41.6" y="175.9" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">x</text><path d="M110,118 L299.2,118" stroke-width="1.4" stroke-opacity="0.75"/><path d="M293.9,120.9 L299.2,118 L293.9,115.1" stroke-width="1.4" stroke-opacity="0.75"/><text x="303.2" y="110" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">y</text><path d="M110,118 L110,12.4" stroke-width="1.4" stroke-opacity="0.75"/><path d="M112.9,17.7 L110,12.4 L107.1,17.7" stroke-width="1.4" stroke-opacity="0.75"/><text x="100" y="18.4" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">z</text><path d="M110,118 L110,217" stroke-width="1.2" stroke-dasharray="3 4"/><path d="M154,48.5 L154,136.5" stroke-width="3.2" stroke="#E0B400"/><path d="M154,136.5 L154,224.5" stroke-width="3.2" stroke="#E0B400" stroke-dasharray="7 5"/><circle cx="154" cy="48.5" r="4.5" fill="currentColor" stroke="none"/><circle cx="154" cy="224.5" r="4.5" fill="currentColor" stroke="none"/><circle cx="154" cy="136.5" r="3" fill="currentColor" stroke="none"/><text x="163" y="52.5" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">Q (2, 3, 4)</text><text x="163" y="228.5" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">Q′ (2, 3, −4)</text><text x="162" y="150.5" font-size="12" text-anchor="start" fill="currentColor" stroke="none">the floor is the mirror</text></svg>
<figcaption>Same place on the floor, other side of it.</figcaption>
</figure>

The floor as a mirror changes only the height: ${(2,3,4)}$ becomes ${(2,3,-4)}.$

```ng-fill
id: mirror-fill
title: The image of (2, 3, 4)
cols: Mirror | Image
row: xy-plane | [[(2, 3, −4)]]
row: yz-plane | [[(−2, 3, 4)]]
row: zx-plane | [[(2, −3, 4)]]
row: z-axis, half a turn | [[(−2, −3, 4)]]
row: through O | [[(−2, −3, −4)]]
```

A plane turns one sign, an axis turns two, the point O turns all three.

**In one breath:** Plane: one sign. Axis: two signs. Origin: three signs.

## One equation, three worlds

*NCERT 11.3, a step further*

<figure class="fig" id="xthree">
<svg viewBox="0 0 340 168" role="img" aria-label="x = 3: a point on the number line, a line in the plane, a plane in space" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M8,80 L100,80" stroke-width="1.4"/><path d="M94.7,82.9 L100,80 L94.7,77.1" stroke-width="1.4"/><path d="M18,77 L18,83" stroke-width="1.2"/><path d="M35,77 L35,83" stroke-width="1.2"/><path d="M52,77 L52,83" stroke-width="1.2"/><path d="M69,77 L69,83" stroke-width="1.2"/><path d="M86,77 L86,83" stroke-width="1.2"/><circle cx="69" cy="80" r="5.5" fill="#E0B400" stroke="currentColor" stroke-width="1"/><text x="69" y="68" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><path d="M122,124 L216,124" stroke-width="1.4"/><path d="M210.7,126.9 L216,124 L210.7,121.1" stroke-width="1.4"/><path d="M130,132 L130,26" stroke-width="1.4"/><path d="M132.9,31.3 L130,26 L127.1,31.3" stroke-width="1.4"/><path d="M181,132 L181,30" stroke-width="3.4" stroke="#E0B400"/><text x="192" y="140" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><path d="M286,88 L250.2,118" stroke-width="1.4" stroke-opacity="0.75"/><path d="M252.4,112.4 L250.2,118 L256.1,116.8" stroke-width="1.4" stroke-opacity="0.75"/><path d="M286,88 L336.6,88" stroke-width="1.4" stroke-opacity="0.75"/><path d="M331.3,90.9 L336.6,88 L331.3,85.1" stroke-width="1.4" stroke-opacity="0.75"/><path d="M286,88 L286,28.6" stroke-width="1.4" stroke-opacity="0.75"/><path d="M288.9,33.9 L286,28.6 L283.1,33.9" stroke-width="1.4" stroke-opacity="0.75"/><path d="M243.1,130.5 L313.5,130.5 L313.5,55.7 L243.1,55.7 Z" fill="#E0B400" fill-opacity="0.4" stroke="none"/><path d="M243.1,130.5 L313.5,130.5 L313.5,55.7 L243.1,55.7 Z" stroke-width="1.8" stroke="#E0B400"/><text x="54" y="150" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">on a line:</text><text x="54" y="165" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a point</text><text x="169" y="150" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">in the plane:</text><text x="169" y="165" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a line</text><text x="284" y="150" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">in space:</text><text x="284" y="165" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a plane</text></svg>
<figcaption>The same equation on a line, in the plane and in space.</figcaption>
</figure>

What does ${x=3}$ say? Only that the first number is 3. The others are **free**. On the number line nothing is free: a point. In the plane y is free: a line. In space y and z are free: a whole **plane**, parallel to the yz-plane.

Two equations together, ${x=3}$ and ${y=2}{,}$ leave only z free: a line, upright, parallel to the z-axis. Each equation takes away one freedom.

```ng-explain
id: check-free
prompt: What do these describe in space? (a) z = −2 (b) y = 0 and z = 0 (c) x = 1, y = 1, z = 1
lines: 3
answer: (a) a plane, 2 below the floor and parallel to it. (b) the x-axis. (c) one point.
```

**In one breath:** Every equation takes one freedom away.

## Pythagoras, twice

*NCERT 11.4, Fig 11.4*

```ng-steps
id: dist
title: Through the box from P to Q
svg:
<svg viewBox="0 0 336 232" role="img" aria-label="A box with P and Q at opposite corners; first the floor diagonal, then the space diagonal" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><g data-step="1"><path d="M96,182 L60.9,211.5 L222.9,211.5 L258,182 Z" class="uf" fill-opacity="0.14" stroke="none"/><path d="M96,57.8 L96,182" stroke-width="1.3" stroke-dasharray="4 4" stroke-opacity="0.55"/><path d="M258,182 L96,182" stroke-width="1.3" stroke-dasharray="4 4" stroke-opacity="0.55"/><path d="M258,57.8 L96,57.8" stroke-width="1.3" stroke-dasharray="4 4" stroke-opacity="0.55"/><path d="M258,57.8 L258,182" stroke-width="1.3" stroke-dasharray="4 4" stroke-opacity="0.55"/><path d="M60.9,211.5 L96,182" stroke-width="1.3" stroke-dasharray="4 4" stroke-opacity="0.55"/><path d="M60.9,87.3 L96,57.8" stroke-width="1.3" stroke-dasharray="4 4" stroke-opacity="0.55"/><path d="M60.9,87.3 L60.9,211.5" stroke-width="1.3" stroke-dasharray="4 4" stroke-opacity="0.55"/><path d="M222.9,211.5 L258,182" stroke-width="1.3" stroke-dasharray="4 4" stroke-opacity="0.55"/><path d="M222.9,211.5 L60.9,211.5" stroke-width="1.3" stroke-dasharray="4 4" stroke-opacity="0.55"/><path d="M222.9,87.3 L258,57.8" stroke-width="1.3" stroke-dasharray="4 4" stroke-opacity="0.55"/><path d="M222.9,87.3 L60.9,87.3" stroke-width="1.3" stroke-dasharray="4 4" stroke-opacity="0.55"/><path d="M222.9,87.3 L222.9,211.5" stroke-width="1.3" stroke-dasharray="4 4" stroke-opacity="0.55"/><circle cx="96" cy="182" r="4" fill="currentColor" stroke="none"/><circle cx="222.9" cy="87.3" r="4" fill="currentColor" stroke="none"/><text x="88" y="179" font-size="14" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">P</text><text x="230.9" y="91.3" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">Q</text></g><g data-step="2"><path d="M96,182 L60.9,211.5" stroke-width="3"/><path d="M60.9,211.5 L222.9,211.5" stroke-width="3"/><text x="54.5" y="201.7" font-size="14" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">a</text><text x="141.9" y="229.5" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b</text><path d="M65.9,207.3 L74.9,207.3 L69.9,211.5" stroke-width="1.3"/></g><g data-step="3"><path d="M96,182 L222.9,211.5" stroke-width="3.2" class="u"/><text x="177.4" y="191.7" font-size="14" text-anchor="start" class="uf" stroke="none" font-weight="700">d</text><text x="230.9" y="223.5" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">M</text></g><g data-step="4"><path d="M222.9,211.5 L222.9,87.3" stroke-width="3.6" stroke="#E0B400"/><text x="230.9" y="153.4" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">c</text><path d="M213.3,208.9 L213.3,198.9 L222.9,201.5" stroke-width="1.3"/></g><g data-step="5"><path d="M96,182 L222.9,87.3" stroke-width="4" class="u"/><text x="151.4" y="124.6" font-size="14" text-anchor="end" class="uf" stroke="none" font-weight="700">PQ</text></g></svg>
step: P and Q are opposite corners of a box with the edges a, b and c.
step: On the floor there is a right-angled triangle with the sides a and b.
step: Its longest side is the floor diagonal d, and d² = **a² + b²**.
step: The edge c stands upright on the floor. So d and c make a **second right angle**.
step: PQ² = d² + c² = **a² + b² + c²**.
```

The edges are the differences of the coordinates. That is the whole formula.

:::formula Distance of two points
$$\begin{aligned}PQ^2={}&(x_2-x_1)^2\\&+(y_2-y_1)^2\\&+(z_2-z_1)^2\end{aligned}$$
from the origin: ${OP=\sqrt{x^2+y^2+z^2}}$
:::

For our point: ${OP=\sqrt{4+9+36}=\sqrt{49}=7}.$

:::skeleton Distance of A (1, −2, 4) and B (5, 2, −3) (2 marks)
Steps: ${4,\ 4,\ -7}.$ [1]
$$AB=\sqrt{16+16+49}=\sqrt{81}$$
$$\boxed{AB=9\text{ units}}\quad[1]$$
:::

```ng-video
id: video-dist
title: Distance between 2 points in 3D | Introduction to 3D | Grade 11 | Math | Khan Academy
youtube: https://www.youtube.com/watch?v=p4y34xphISA
channel: Khan Academy India - English
note: Then derive the formula on paper with your own box and mark both right angles.
```

```ng-derive
id: derive-dist
title: Derive the distance formula
prompt: Derive the formula for the distance of ${P(x_1,y_1,z_1)}$ and ${Q(x_2,y_2,z_2)}$ with a labelled box.
time: 7
check: Box with P and Q at opposite corners, faces parallel to the coordinate planes | 1
check: Edges ${|x_2-x_1|}$ and ${|y_2-y_1|}$ and ${|z_2-z_1|}$ named | 1
check: First right angle on the floor, d² = a² + b² | 1
check: Second right angle between d and the upright edge, with the reason | 1
check: PQ² put together and the root taken | 1
```

```ng-numerical
id: num-dist
title: Distance in space
question: Find the distance between ({{a}}, {{b}}, {{c}}) and ({{a+p}}, {{b+q}}, {{c+r}}).
var: a | -4 | 4 | 1
var: b | -4 | 4 | 1
var: c | -4 | 4 | 1
var: p | -6 | 6 | 1
var: q | 1 | 6 | 1
var: r | -6 | 6 | 1
let: s = p*p+q*q+r*r
answer: sqrt(s)
unit: units
dp: 2
tol: 1
step: Steps: {{p}}, {{q}} and {{r}}
step: Squares added: {{p*p}} + {{q*q}} + {{r*r}} = {{s}}
step: Distance = √{{s}} = **{{sqrt(s):2}} units**
```

**In one breath:** Three steps, squared, added, root.

## How height changes a distance

*NCERT 11.4*

Stand 5 m from a lamp post and look up at the lamp. How far is it from you? Less than you may think.

```ng-graph
id: height-graph
title: Distance over the height
x: height z | 0 | 12
y: distance | 0 | 14
curve: distance | sqrt(d*d+x*x)
curve: height alone | x
slider: d | floor distance | 0 | 8 | 1 | 5
preset: start | d=5
preset: below it | d=0
preset: far away | d=8
note: For d = 5 the distance at z = 0 is 5, and at z = 12 it is 13. The first metres of height change almost nothing; high up, the distance grows nearly as fast as the height.
```

Whole-number boxes are rare and useful for tests: 1, 2, 2 → 3, then 2, 3, 6 → 7, then 1, 4, 8 → 9 and 2, 6, 9 → 11.

```ng-explain
id: check-height
prompt: A box is 60 by 60 by 30 cm. Work out the floor diagonal and the space diagonal. Does a thin 90 cm rod fit?
lines: 3
answer: Floor: √7200 ≈ 84.9 cm, too short. Space: √(3600 + 3600 + 900) = √8100 = 90 cm. It just fits, from corner to corner. Edges 30 · (2, 2, 1).
```

**In one breath:** The [[space diagonal|space-diagonal]] is longer than every diagonal of a face.

## Three points on one line

*NCERT Example 4 · Exercise 11.2, Q 2*

<figure class="fig" id="coll">
<svg viewBox="0 0 336 226" role="img" aria-label="Two boxes of the same shape, one twice as large, along one line through A, B, C" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M52,120 L52,166" stroke-width="1.2" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M128,166 L52,166" stroke-width="1.2" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M128,120 L52,120" stroke-width="1.2" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M128,120 L128,166" stroke-width="1.2" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M42,174.4 L52,166" stroke-width="1.2" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M42,128.4 L52,120" stroke-width="1.2" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M42,128.4 L42,174.4" stroke-width="1.2" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M118,174.4 L128,166" stroke-width="1.2" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M118,174.4 L42,174.4" stroke-width="1.2" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M118,128.4 L128,120" stroke-width="1.2" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M118,128.4 L42,128.4" stroke-width="1.2" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M118,128.4 L118,174.4" stroke-width="1.2" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M118,36.4 L118,128.4" stroke-width="1.2" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M270,128.4 L118,128.4" stroke-width="1.2" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M270,36.4 L118,36.4" stroke-width="1.2" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M270,36.4 L270,128.4" stroke-width="1.2" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M98,145.2 L118,128.4" stroke-width="1.2" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M98,53.2 L118,36.4" stroke-width="1.2" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M98,53.2 L98,145.2" stroke-width="1.2" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M250,145.2 L270,128.4" stroke-width="1.2" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M250,145.2 L98,145.2" stroke-width="1.2" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M250,53.2 L270,36.4" stroke-width="1.2" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M250,53.2 L98,53.2" stroke-width="1.2" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M250,53.2 L250,145.2" stroke-width="1.2" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M52,166 L250,53.2" stroke-width="3.2" class="u"/><circle cx="52" cy="166" r="4" fill="currentColor" stroke="none"/><text x="45" y="158" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">A</text><circle cx="118" cy="128.4" r="4" fill="currentColor" stroke="none"/><text x="111" y="120.4" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">B</text><circle cx="250" cy="53.2" r="4" fill="currentColor" stroke="none"/><text x="243" y="45.2" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">C</text><text x="174" y="78.8" font-size="14" text-anchor="end" class="uf" stroke="none" font-weight="700">6</text><text x="77" y="139.2" font-size="14" text-anchor="end" class="uf" stroke="none" font-weight="700">3</text><text x="150" y="206" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">steps 1, 2, 2</text><text x="262" y="206" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">steps 2, 4, 4</text></svg>
<figcaption>Steps 1, 2, 2 and then 2, 4, 4: the same direction, twice as far.</figcaption>
</figure>

In space there is no single slope. But distances still work: if the two short ways add up to the long one, there is no detour, and the points are [[collinear]].

:::skeleton Show that A (0, 1, 1), B (1, 3, 3), C (3, 7, 7) are collinear (3 marks)
$$\begin{aligned}AB&=\sqrt{1+4+4}=3\\BC&=\sqrt{4+16+16}=6\quad[1]\\AC&=\sqrt{9+36+36}=9\quad[1]\end{aligned}$$
${AB+BC=AC}{,}$ so A, B, C are **collinear**. [1]
:::

**Faster as a check:** compare the steps. From A to B they are ${(1,2,2)}{,}$ from B to C ${(2,4,4)}{:}$ exactly double. Same direction, common point, one line. Class 12 builds on this idea.

```ng-explain
id: check-coll
prompt: For which k and m do (1, 0, 2), (3, 1, 5) and (7, k, m) lie on one line?
lines: 2
answer: Steps (2, 1, 3). From 3 to 7 it is twice the x-step, so double all: k = 1 + 2 = 3 and m = 5 + 6 = 11.
```

**In one breath:** No detour, or steps in proportion: one line.

## Which triangle is it?

*NCERT Example 5 · Exercise 11.2, Q 3*

Work out the three **squares** first and leave the roots for later. Two equal: [[isosceles|isosceles-triangle]]. All equal: equilateral. Two add up to the third: a right angle, opposite the longest side.

:::skeleton What kind of triangle is A (1, 2, 3), B (3, 5, 9), C (4, −4, 5)? (3 marks)
$$\begin{aligned}AB^2&=4+9+36=49\\AC^2&=9+36+4=49\\BC^2&=1+81+16=98\quad[1\tfrac12]\end{aligned}$$
${AB=AC}{:}$ **isosceles**. ${AB^2+AC^2=BC^2}{:}$ **right angle at A**. [1½]
:::

:::tip Which angle is the right one?
The right angle lies **opposite** the largest square. The letter that is **missing** in BC names it: A.
:::

```ng-explain
id: check-tri
prompt: What kind of triangle do (1, 0, 0), (0, 1, 0), (0, 0, 1) form?
lines: 2
answer: Every pair differs by steps of 1, 1 and 0, so each side is √2: equilateral.
```

```ng-video
id: video-tri
title: Geometric applications of dis. formula in 3D | Introduction to 3D | Grade 11 | Math | Khan Academy
youtube: https://www.youtube.com/watch?v=cbzk6p-0bTA
channel: Khan Academy India - English
note: Then test your own triangle: choose three points, work out the three squares, decide.
```

**In one breath:** Compare the three squares; the largest one tells.

## Exactly in the middle

*NCERT Example 7, note · Example 9*

Halfway means halfway in each of the three steps. So the [[mid-point|midpoint]] is the plane formula with one line more.

:::formula Mid-point
$$\left(\tfrac{x_1+x_2}2,\ \tfrac{y_1+y_2}2,\ \tfrac{z_1+z_2}2\right)$$
the average of each coordinate
:::

**Class work only** in CBSE's list, and gone from the reprint: the point that divides AB in the ratio ${m:n}$ has the coordinates ${\dfrac{mx_2+nx_1}{m+n}}$ and so on for y and z. You will need it in Class 12.

```ng-explain
id: check-mid
prompt: M (2, 3, 1) is the middle of A (1, 2, 3) and B. Find B.
lines: 2
answer: Go the same steps again: from A to M they are 1, 1, −2. So B is (3, 4, −1).
```

**In one breath:** Average x, average y, average z.

## Four corners, one middle

*NCERT Example 7 · Exercise 11.2, Q 3 (iii) · Miscellaneous, Q 1*

In a [[parallelogram]] the two [[diagonals|diagonal]] share their middle. So ${A+C=B+D}$ in every coordinate. That finds a missing corner in one line.

:::skeleton A (1, 2, 0), B (4, 3, 2), C (6, 7, 3): find D of the parallelogram ABCD (2 marks)
Same middle of AC and BD, so ${D=A+C-B}.$ [1]
$$\begin{aligned}x&=1+6-4=3\\y&=2+7-3=6\\z&=0+3-2=1\end{aligned}$$
$$\boxed{D(3,6,1)}\quad[1]$$
:::

Is it a [[rectangle]]? Then the diagonals would be equal. ${AC^2=25+25+9=59}$ and ${BD^2=1+9+1=11}{:}$ no.

<figure class="fig" id="fold">
<svg viewBox="0 0 340 176" role="img" aria-label="A rhombus lying flat, and the same four sides folded along the diagonal" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M18,84 L82,38 L146,84 L82,130 Z" class="uf" fill-opacity="0.13" stroke="none"/><path d="M18,84 L82,38 L146,84 L82,130 Z" stroke-width="2.6" class="u"/><path d="M18,84 L146,84" stroke-width="1.3" stroke-dasharray="4 4"/><path d="M82,38 L82,130" stroke-width="1.3" stroke-dasharray="4 4"/><circle cx="82" cy="84" r="3.5" fill="currentColor" stroke="none"/><path d="M192,92 L258,26 L326,92 Z" class="uf" fill-opacity="0.13" stroke="none"/><path d="M192,92 L276,136 L326,92 Z" fill="#E0B400" fill-opacity="0.3" stroke="none"/><path d="M192,92 L258,26 L326,92 L276,136 Z" stroke-width="2.6" class="u"/><path d="M192,92 L326,92" stroke-width="1.3" stroke-dasharray="4 4"/><text x="82" y="160" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">flat: one middle</text><text x="259" y="160" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">folded: same four sides</text></svg>
<figcaption>Fold a paper rhombus along a diagonal: the sides stay equal, but it is no longer flat.</figcaption>
</figure>

:::tip Four points may not be flat
On paper, equal opposite sides prove a parallelogram. In space the figure could be **folded**. The middle test is safe: if both diagonals have the same middle, the four points lie in one plane.
:::

```ng-explain
id: check-fold
prompt: Take (1, 1, 1), (1, −1, −1), (−1, −1, 1), (−1, 1, −1) in this order. Show that all four sides are equal. Is it a rhombus?
lines: 3
answer: Each side has two steps of 2 and one of 0: √8 every time. But the middles of the diagonals are (0, 0, 1) and (0, 0, −1). They differ, so it is not flat and not a rhombus.
```

**In one breath:** Same middle of the diagonals: a parallelogram.

## The balance point of a triangle

*NCERT Example 9 · Miscellaneous, Q 2, 3*

<figure class="fig" id="cent">
<svg viewBox="0 0 330 262" role="img" aria-label="Triangle with corners on the three axes, its medians and the centroid G (2, 2, 2)" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M140,172 L52.6,245.4" stroke-width="1.4" stroke-opacity="0.75"/><path d="M54.8,239.8 L52.6,245.4 L58.5,244.2" stroke-width="1.4" stroke-opacity="0.75"/><text x="43.6" y="253.4" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">x</text><path d="M140,172 L314.8,172" stroke-width="1.4" stroke-opacity="0.75"/><path d="M309.5,174.9 L314.8,172 L309.5,169.1" stroke-width="1.4" stroke-opacity="0.75"/><text x="318.8" y="164" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">y</text><path d="M140,172 L140,13.3" stroke-width="1.4" stroke-opacity="0.75"/><path d="M142.9,18.6 L140,13.3 L137.1,18.6" stroke-width="1.4" stroke-opacity="0.75"/><text x="130" y="19.3" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">z</text><path d="M71,230 L278,172 L140,34 Z" class="uf" fill-opacity="0.15" stroke="none"/><path d="M71,230 L278,172 L140,34 Z" stroke-width="2.4" class="u"/><path d="M71,230 L209,103" stroke-width="1.3" stroke-dasharray="4 4"/><path d="M278,172 L105.5,132" stroke-width="1.3" stroke-dasharray="4 4"/><path d="M140,34 L174.5,201" stroke-width="1.3" stroke-dasharray="4 4"/><circle cx="163" cy="145.3" r="5.5" fill="#E0B400" stroke="currentColor" stroke-width="1"/><text x="173" y="161.3" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">G</text><circle cx="71" cy="230" r="4" fill="currentColor" stroke="none"/><circle cx="278" cy="172" r="4" fill="currentColor" stroke="none"/><circle cx="140" cy="34" r="4" fill="currentColor" stroke="none"/><text x="63" y="231" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">A</text><text x="280" y="190" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">B</text><text x="148" y="34" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">C</text><circle cx="209" cy="103" r="3" fill="currentColor" stroke="none"/><text x="217" y="99" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">D</text></svg>
<figcaption>The corners lie 6 out on each axis. G is (2, 2, 2).</figcaption>
</figure>

The three [[medians|median-of-a-triangle]] of a triangle meet in the [[centroid]] G. It is the average of the corners.

:::formula Centroid
$$\begin{aligned}x_G&=\tfrac{x_1+x_2+x_3}3\\y_G&=\tfrac{y_1+y_2+y_3}3\\z_G&=\tfrac{z_1+z_2+z_3}3\end{aligned}$$
:::

In the drawing D is the middle of BC, so ${D(0,3,3)}{,}$ and the median is ${AD=\sqrt{36+9+9}=3\sqrt6\approx7.35}.$

**Backwards:** G and two corners are given. Three times G minus the two corners gives the third. With ${G(1,2,2)}{,}$ ${A(2,-1,4)}$ and ${B(0,5,3)}{:}$ ${C=(3-2,\ 6-4,\ 6-7)=(1,2,-1)}.$

```ng-explain
id: check-cent
prompt: The origin is the centroid of (a, 1, 4), (2, b, −3) and (−5, 2, c). Find a, b, c.
lines: 2
answer: Each sum must be 0: a = 3, b = −3, c = −1.
```

**In one breath:** The centroid is the average of the three corners.

## Equally far from two points

*NCERT Example 8 · Exercise 11.2, Q 4*

<figure class="fig" id="bisect">
<svg viewBox="0 0 336 196" role="img" aria-label="The plane through the midpoint of AB at a right angle; every point of it is equally far from A and B" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M40,128 L168,97" stroke-width="2.4"/><path d="M138,40 L188,14 L200,150 L150,180 Z" class="uf" fill-opacity="0.18" stroke="none"/><path d="M138,40 L188,14 L200,150 L150,180 Z" stroke-width="1.8" class="u"/><path d="M168,97 L296,66" stroke-width="2.4"/><path d="M40,128 L168,44" stroke-width="1.8" stroke="#E0B400"/><path d="M168,44 L296,66" stroke-width="1.8" stroke="#E0B400"/><path d="M40,128 L172,148" stroke-width="1.8" stroke="#E0B400" stroke-dasharray="6 4"/><path d="M172,148 L296,66" stroke-width="1.8" stroke="#E0B400" stroke-dasharray="6 4"/><circle cx="40" cy="128" r="4" fill="currentColor" stroke="none"/><circle cx="296" cy="66" r="4" fill="currentColor" stroke="none"/><circle cx="168" cy="97" r="4" fill="currentColor" stroke="none"/><circle cx="168" cy="44" r="4" fill="currentColor" stroke="none"/><circle cx="172" cy="148" r="4" fill="currentColor" stroke="none"/><text x="31" y="132" font-size="14" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">A</text><text x="306" y="70" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">B</text><text x="180" y="112" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">M</text><text x="166" y="35" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">P</text></svg>
<figcaption>The two gold ways from each point are equally long.</figcaption>
</figure>

In the plane, all points [[equidistant]] from A and B form a line. In space they form a **plane**: through the middle of AB, at a right angle to it.

:::skeleton All points equally far from A (1, 2, 3) and B (3, 4, −1) (3 marks)
Let ${P(x,y,z)}$ with ${PA^2=PB^2}.$ [1]
$$\begin{aligned}(x-1)^2&+(y-2)^2+(z-3)^2\\=(x-3)^2&+(y-4)^2+(z+1)^2\end{aligned}$$
The squares cancel: [1]
$$4x+4y-8z=12$$
$$\boxed{x+y-2z=3}\quad[1]$$
:::

**Ten-second test:** the middle ${(2,3,1)}$ must fit: ${2+3-2=3}.$ ✓ And look at the numbers in front: ${1,\ 1,\ -2}$ are half the steps from A to B. They point straight across the plane.

```ng-graph
id: equal-graph
title: Which point of the z-axis is equally far?
x: z on the axis | -2 | 8
y: distance | 0 | 10
curve: to A (2, 3, 6) | sqrt(13+(x-6)^2)
curve: to B (4, 3, 0) | sqrt(25+x^2)
note: The curves cross at z = 2. Check: 13 + 16 = 29 and 25 + 4 = 29.
```

```ng-explain
id: check-equal
prompt: Work out that point without the graph. Start with (0, 0, z).
lines: 3
answer: 4 + 9 + (z − 6)² = 16 + 9 + z². So 49 − 12z = 25 and z = 2. The point is (0, 0, 2).
```

**In one breath:** Equal squares; the x², y² and z² cancel; a plane is left.

## The sphere

*A bridge: a circle with one letter more*

<figure class="fig" id="sphere">
<svg viewBox="0 0 300 210" role="img" aria-label="A sphere with centre C and a radius to a point P" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="150" cy="104" r="88" class="uf" fill-opacity="0.10" stroke="none"/><circle cx="150" cy="104" r="88" class="u" stroke-width="2.6"/><path d="M62,104 A88,26 0 0 0 238,104" class="u" stroke-width="1.6"/><path d="M62,104 A88,26 0 0 1 238,104" class="u" stroke-width="1.3" stroke-dasharray="4 4"/><path d="M150,104 L216.2,46" stroke-width="3.2" stroke="#E0B400"/><circle cx="150" cy="104" r="4" fill="currentColor" stroke="none"/><circle cx="216.2" cy="46" r="4" fill="currentColor" stroke="none"/><text x="140" y="100" font-size="14" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">C</text><text x="225.2" y="42" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">P</text><text x="176" y="62" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">r</text></svg>
<figcaption>All points at the distance r from C.</figcaption>
</figure>

The circle was “always r away from one point”. The same rule in space gives a [[sphere]].

:::formula Equation of a sphere
$$\begin{aligned}(x-h)^2&+(y-k)^2\\&+(z-l)^2=r^2\end{aligned}$$
centre ${(h,k,l)}{,}$ radius r; not a named topic of the syllabus, it is the distance formula, squared
:::

Exam questions about a “set of points” often end in a sphere. Then complete the squares, as in Chapter 10.

```ng-explain
id: check-sphere
prompt: Describe x² + y² + z² − 4x − 6y − 2z − 11 = 0.
lines: 3
answer: (x − 2)² + (y − 3)² + (z − 1)² = 11 + 4 + 9 + 1 = 25: a sphere with centre (2, 3, 1) and radius 5.
```

**In one breath:** One distance from one point: a sphere.

## A fixed sum of squares

*NCERT Example 6 · Miscellaneous, Q 4*

Where is P if ${PA^2+PB^2}$ has a fixed value? Use the same two points, ${A(1,2,3)}$ and ${B(3,4,-1)}{,}$ and the value 62.

$$\begin{aligned}&2x^2+2y^2+2z^2\\&-8x-12y-4z+40=62\end{aligned}$$

Halve and complete the squares: ${(x-2)^2+(y-3)^2+(z-1)^2=25}.$ It is a sphere of radius 5 **round the middle of AB**.

<figure class="fig" id="median">
<svg viewBox="0 0 330 168" role="img" aria-label="Triangle ABP with the median PM to the middle of AB" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M24,136 L300,136" stroke-width="2.2"/><path d="M24,136 L206,24" stroke-width="2.6" class="u"/><path d="M300,136 L206,24" stroke-width="2.6" class="u"/><path d="M206,24 L162,136" stroke-width="3.4" stroke="#E0B400"/><circle cx="24" cy="136" r="4" fill="currentColor" stroke="none"/><circle cx="300" cy="136" r="4" fill="currentColor" stroke="none"/><circle cx="206" cy="24" r="4" fill="currentColor" stroke="none"/><circle cx="162" cy="136" r="4" fill="currentColor" stroke="none"/><text x="20" y="155" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">A</text><text x="304" y="155" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">B</text><text x="216" y="22" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">P</text><text x="162" y="155" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">M</text><text x="177" y="92" font-size="14" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">m</text></svg>
<figcaption>The gold median is all that matters.</figcaption>
</figure>

:::formula Two squares and the median
$$PA^2+PB^2=2\,PM^2+\tfrac12AB^2$$
M is the middle of AB
:::

If the sum is fixed, so is PM. That is why a sphere appears. Test: ${2\cdot25+\frac12\cdot24=62}.$ ✓

```ng-video
id: video-set
title: Equation of set of points | Introduction to 3D | Grade 11 | Math | Khan Academy
youtube: https://www.youtube.com/watch?v=ClEcp4dPIUs
channel: Khan Academy India - English
note: Then find the set of points with PA² + PB² = 30 for A (1, 0, 0) and B (−1, 0, 0).
```

```ng-explain
id: check-sumsq
prompt: For A (1, 0, 0) and B (−1, 0, 0), describe all P with PA² + PB² = 30. For which value is there only one point?
lines: 3
answer: 2(x² + y² + z²) + 2 = 30, so x² + y² + z² = 14: a sphere round O with radius √14. Only one point, O itself, for the value 2.
```

**In one breath:** A fixed sum of squares is a sphere round the middle.

## A fixed sum of distances

*NCERT Exercise 11.2, Q 5*

Without the squares the same words mean something else. ${PA+PB=10}$ with ${A(3,0,0)}$ and ${B(-3,0,0)}$ was an [[ellipse]] in Chapter 10. In space, turn that ellipse round its long axis. It sweeps out the shape of a rugby ball.

Two roots, so leave one alone and square twice. With ${R=PB}$ and ${PA=10-R}{:}$

$$\begin{aligned}PA^2&=100-20R+R^2\\-12x&=100-20R\\R&=5+\tfrac35x\end{aligned}$$

Square ${R}$ and sort:

$$\boxed{16x^2+25y^2+25z^2=400}$$

Put ${z=0}$ and the old ellipse ${\dfrac{x^2}{25}+\dfrac{y^2}{16}=1}$ is back.

```ng-explain
id: check-rugby
prompt: Is (0, 4, 0) on this surface? And (0, 0, 4)? Check with the sum of distances, not with the equation.
lines: 2
answer: Yes, both: each is √(9 + 16) = 5 from A and 5 from B, together 10. y and z play the same part.
```

**In one breath:** Same sum of distances: an ellipse turned round its axis.

## How a phone finds itself

*A use of 11.4*

<figure class="fig" id="gps">
<svg viewBox="0 0 340 186" role="img" aria-label="One distance: a sphere. Two: a circle. Three: two points." font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="56" cy="72" r="42" class="uf" fill-opacity="0.1" stroke="none"/><circle cx="56" cy="72" r="42" class="u" stroke-width="1.8"/><circle cx="56" cy="72" r="3" fill="currentColor" stroke="none"/><ellipse cx="56" cy="72" rx="42" ry="12" stroke-width="1" class="u" stroke-dasharray="3 3"/><circle cx="150" cy="72" r="34" class="uf" fill-opacity="0.1" stroke="none"/><circle cx="150" cy="72" r="34" class="u" stroke-width="1.8"/><circle cx="188" cy="72" r="34" class="uf" fill-opacity="0.1" stroke="none"/><circle cx="188" cy="72" r="34" class="u" stroke-width="1.8"/><ellipse cx="169" cy="72" rx="7" ry="28.2" stroke-width="3" stroke="#E0B400"/><circle cx="150" cy="72" r="3" fill="currentColor" stroke="none"/><circle cx="188" cy="72" r="3" fill="currentColor" stroke="none"/><path d="M232,92 L262,66 L334,66 L304,92 Z" class="uf" fill-opacity="0.2" stroke="none"/><path d="M232,92 L262,66 L334,66 L304,92 Z" stroke-width="1.2" class="u"/><path d="M256,86 L282,22" stroke-width="1.5"/><path d="M256,86 L282,134" stroke-width="1.3" stroke-dasharray="3 3"/><circle cx="256" cy="86" r="3" fill="currentColor" stroke="none"/><path d="M292,88 L282,22" stroke-width="1.5"/><path d="M292,88 L282,134" stroke-width="1.3" stroke-dasharray="3 3"/><circle cx="292" cy="88" r="3" fill="currentColor" stroke="none"/><path d="M286,71 L282,22" stroke-width="1.5"/><path d="M286,71 L282,134" stroke-width="1.3" stroke-dasharray="3 3"/><circle cx="286" cy="71" r="3" fill="currentColor" stroke="none"/><circle cx="282" cy="22" r="5.5" fill="#E0B400" stroke="currentColor" stroke-width="1"/><circle cx="282" cy="134" r="5.5" fill="#E0B400" stroke="currentColor" stroke-width="1"/><text x="56" y="160" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1 distance</text><text x="56" y="178" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a sphere</text><text x="169" y="160" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">2 distances</text><text x="169" y="178" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a circle</text><text x="281" y="160" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3 distances</text><text x="281" y="178" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">two points</text></svg>
<figcaption>The possible places shrink with every distance.</figcaption>
</figure>

A satellite sends its place and the time. The delay of the signal gives one distance, and so **one sphere** of possible places. Two spheres meet in a **circle**. The third cuts it in **two points**. Finding a place from distances is called [[trilateration]].

**Try it with small numbers.** P is 7 away from ${(0,0,0)}{,}$ from ${(4,0,0)}$ and from ${(0,6,0)}.$ Subtract the equations in pairs: ${x=2}$ and ${y=3}.$ Then ${4+9+z^2=49}{,}$ so ${z=6}$ or ${z=-6}.$

On Earth one of the two points is far from the ground. A **fourth** satellite is still needed: the phone's own clock is not exact, and its error is a fourth unknown.

```ng-video
id: video-gps
title: How does your smartphone know your location? - Wilton L. Virgo
youtube: https://www.youtube.com/watch?v=70cDSUI4XKE
channel: TED-Ed
note: Then explain on paper, with three drawings, why one distance is not enough and why two are not enough.
```

```ng-explain
id: check-gps
prompt: Why must the three known points not lie on one line?
lines: 2
answer: Then all three spheres are centred on that line and can meet in a whole circle. The third distance brings nothing new.
```

**In one breath:** Sphere, circle, two points: each distance narrows the place.

## Pictures made of slices

*A use of 11.4*

<figure class="fig" id="scan">
<svg viewBox="0 0 330 224" role="img" aria-label="A stack of slices; one small box of the picture, a voxel, is marked" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M118,146 L58,196.4 L198,196.4 L258,146 Z" class="uf" fill-opacity="0.1" stroke="none"/><path d="M118,146 L58,196.4 L198,196.4 L258,146 Z" stroke-width="1.3" class="u"/><ellipse cx="158" cy="171.2" rx="42" ry="15" stroke-width="1.1" stroke-dasharray="3 3"/><path d="M118,121 L58,171.4 L198,171.4 L258,121 Z" class="uf" fill-opacity="0.1" stroke="none"/><path d="M118,121 L58,171.4 L198,171.4 L258,121 Z" stroke-width="1.3" class="u"/><ellipse cx="158" cy="146.2" rx="42" ry="15" stroke-width="1.1" stroke-dasharray="3 3"/><path d="M118,96 L58,146.4 L198,146.4 L258,96 Z" class="uf" fill-opacity="0.1" stroke="none"/><path d="M118,96 L58,146.4 L198,146.4 L258,96 Z" stroke-width="1.3" class="u"/><ellipse cx="158" cy="121.2" rx="42" ry="15" stroke-width="1.1" stroke-dasharray="3 3"/><path d="M118,71 L58,121.4 L198,121.4 L258,71 Z" class="uf" fill-opacity="0.1" stroke="none"/><path d="M118,71 L58,121.4 L198,121.4 L258,71 Z" stroke-width="1.3" class="u"/><ellipse cx="158" cy="96.2" rx="42" ry="15" stroke-width="1.1" stroke-dasharray="3 3"/><path d="M118,46 L58,96.4 L198,96.4 L258,46 Z" class="uf" fill-opacity="0.1" stroke="none"/><path d="M118,46 L58,96.4 L198,96.4 L258,46 Z" stroke-width="1.3" class="u"/><ellipse cx="158" cy="71.2" rx="42" ry="15" stroke-width="1.1" stroke-dasharray="3 3"/><path d="M118,21 L58,71.4 L198,71.4 L258,21 Z" class="uf" fill-opacity="0.1" stroke="none"/><path d="M118,21 L58,71.4 L198,71.4 L258,21 Z" stroke-width="1.3" class="u"/><ellipse cx="158" cy="46.2" rx="42" ry="15" stroke-width="1.1" stroke-dasharray="3 3"/><rect x="175" y="91.2" width="10" height="10" fill="#E0B400" stroke="currentColor" stroke-width="1"/><path d="M180,96.2 L286,96.2" stroke-width="1.2" stroke-dasharray="2 3"/><text x="290" y="90.2" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">voxel</text><text x="128" y="216" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">row and column</text><path d="M40,150 L40,70" stroke-width="1.6"/><path d="M42.9,75.3 L40,70 L37.1,75.3" stroke-width="1.6"/><text x="40" y="60" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">slice</text></svg>
<figcaption>Row, column and slice: three numbers for each small box.</figcaption>
</figure>

A CT scan is a stack of thin pictures. Each small box in it is a [[voxel]], and its address is row, column, slice. The steps are not equally long, so turn them into millimetres **first**.

Say a voxel measures 0.5 mm by 0.5 mm and the slices are 1 mm apart. Two spots differ by 20 rows, 20 columns and 5 slices: 10, 10 and 5 mm. Their distance is ${\sqrt{100+100+25}=15}$ mm. Someone who looks at a single picture sees only the 14.1 mm in the plane.

```ng-numerical
id: num-scan
title: Two spots in a scan
question: Two spots differ by {{r}} rows, {{c}} columns and {{s}} slices. Rows and columns are 0.5 mm apart, slices {{t}} mm. How far apart are the spots, in mm?
var: r | 10 | 40 | 2
var: c | 10 | 40 | 2
var: s | 2 | 12 | 1
var: t | 1 | 3 | 1
let: a = r*0.5
let: b = c*0.5
let: h = s*t
answer: sqrt(a*a+b*b+h*h)
unit: mm
dp: 1
tol: 1
step: In mm: {{a}}, {{b}} and {{h}}
step: Squares added: {{a*a}} + {{b*b}} + {{h*h}} = {{a*a+b*b+h*h}}
step: Distance = **{{sqrt(a*a+b*b+h*h):1}} mm**
```

**In one breath:** Same unit on all three axes, then the formula.

## The angle in methane

*A use of 11.4*

<figure class="fig" id="methane">
<svg viewBox="0 0 300 232" role="img" aria-label="A cube with four alternate corners joined to the centre" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M117,39.2 L117,160.2" stroke-width="1.2" stroke-dasharray="4 4" stroke-opacity="0.6"/><path d="M238,160.2 L117,160.2" stroke-width="1.2" stroke-dasharray="4 4" stroke-opacity="0.6"/><path d="M249,28.2 L128,28.2" stroke-width="1.2" stroke-dasharray="4 4" stroke-opacity="0.6"/><path d="M249,28.2 L249,149.2" stroke-width="1.2" stroke-dasharray="4 4" stroke-opacity="0.6"/><path d="M59.9,201.3 L117,160.2" stroke-width="1.2" stroke-dasharray="4 4" stroke-opacity="0.6"/><path d="M51,75.8 L108.1,34.7" stroke-width="1.2" stroke-dasharray="4 4" stroke-opacity="0.6"/><path d="M51,75.8 L51,196.8" stroke-width="1.2" stroke-dasharray="4 4" stroke-opacity="0.6"/><path d="M183,207.8 L240.1,166.7" stroke-width="1.2" stroke-dasharray="4 4" stroke-opacity="0.6"/><path d="M183,207.8 L62,207.8" stroke-width="1.2" stroke-dasharray="4 4" stroke-opacity="0.6"/><path d="M191.9,69.3 L249,28.2" stroke-width="1.2" stroke-dasharray="4 4" stroke-opacity="0.6"/><path d="M172,75.8 L51,75.8" stroke-width="1.2" stroke-dasharray="4 4" stroke-opacity="0.6"/><path d="M183,86.8 L183,207.8" stroke-width="1.2" stroke-dasharray="4 4" stroke-opacity="0.6"/><path d="M150,118 L176.5,84" stroke-width="3.4" class="u"/><path d="M150,118 L58.8,200.7" stroke-width="3.4" class="u"/><path d="M150,118 L239.3,156.1" stroke-width="3.4" class="u"/><path d="M150,118 L120.6,38.1" stroke-width="3.4" class="u"/><circle cx="183" cy="75.8" r="10" class="uf" fill-opacity="0.25" stroke="currentColor" stroke-width="1.5"/><text x="183" y="80.3" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">H</text><circle cx="51" cy="207.8" r="10" class="uf" fill-opacity="0.25" stroke="currentColor" stroke-width="1.5"/><text x="51" y="212.3" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">H</text><circle cx="249" cy="160.2" r="10" class="uf" fill-opacity="0.25" stroke="currentColor" stroke-width="1.5"/><text x="249" y="164.7" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">H</text><circle cx="117" cy="28.2" r="10" class="uf" fill-opacity="0.25" stroke="currentColor" stroke-width="1.5"/><text x="117" y="32.7" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">H</text><circle cx="150" cy="118" r="13" fill="#E0B400" stroke="currentColor" stroke-width="1.5"/><text x="150" y="123" font-size="13" text-anchor="middle" fill="#111" stroke="none" font-weight="700">C</text></svg>
<figcaption>Every second corner of a cube: four points, all equally far apart.</figcaption>
</figure>

Four hydrogen atoms want to be as far from each other as possible. Put carbon at O and the hydrogens at ${(1,1,1)}{,}$ ${(1,-1,-1)}{,}$ ${(-1,1,-1)}$ and ${(-1,-1,1)}.$ They form a [[tetrahedron]].

Each H is ${\sqrt3}$ from C. Two H are ${\sqrt{0+4+4}=\sqrt8}$ apart. The cosine rule gives

$$\begin{aligned}8&=3+3-2\cdot3\cos\theta\\\cos\theta&=-\tfrac13\end{aligned}$$

So ${\theta\approx109.5^\circ}{,}$ the bond angle of your chemistry book. It is pure geometry.

```ng-explain
id: check-methane
prompt: The C–H bond in methane is 109 pm. How far apart are two hydrogen atoms?
lines: 2
answer: √3 units are 109 pm, so √8 units are 109 · √8 / √3 ≈ 178 pm.
```

**In one breath:** Four alternate corners of a cube: cos θ = −⅓.

## Flying and crawling

*A use of 11.4*

<figure class="fig" id="unfold">
<svg viewBox="0 0 340 182" role="img" aria-label="A cube: through the air root 3; unfolded, two faces give a straight crawl of root 5" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M56,40 L56,112" stroke-width="1.4" stroke-opacity="0.8"/><path d="M128,112 L56,112" stroke-width="1.4" stroke-opacity="0.8"/><path d="M128,40 L56,40" stroke-width="1.4" stroke-opacity="0.8"/><path d="M128,40 L128,112" stroke-width="1.4" stroke-opacity="0.8"/><path d="M25.8,136.5 L56,112" stroke-width="1.4" stroke-opacity="0.8"/><path d="M25.8,64.5 L56,40" stroke-width="1.4" stroke-opacity="0.8"/><path d="M25.8,64.5 L25.8,136.5" stroke-width="1.4" stroke-opacity="0.8"/><path d="M97.8,136.5 L128,112" stroke-width="1.4" stroke-opacity="0.8"/><path d="M97.8,136.5 L25.8,136.5" stroke-width="1.4" stroke-opacity="0.8"/><path d="M97.8,64.5 L128,40" stroke-width="1.4" stroke-opacity="0.8"/><path d="M97.8,64.5 L25.8,64.5" stroke-width="1.4" stroke-opacity="0.8"/><path d="M97.8,64.5 L97.8,136.5" stroke-width="1.4" stroke-opacity="0.8"/><path d="M25.8,136.5 L128,40" stroke-width="2.8" stroke="#E0B400"/><path d="M25.8,136.5 L97.8,100.5 L128,40" stroke-width="3" class="u"/><circle cx="25.8" cy="136.5" r="4" fill="currentColor" stroke="none"/><circle cx="128" cy="40" r="4" fill="currentColor" stroke="none"/><path d="M184,134 L324,134 L324,64 L184,64 Z" class="uf" fill-opacity="0.1" stroke="none"/><path d="M184,134 L324,134 L324,64 L184,64 Z" stroke-width="1.6"/><path d="M254,134 L254,64" stroke-width="1.4" stroke-dasharray="4 4"/><path d="M184,134 L324,64" stroke-width="3" class="u"/><circle cx="184" cy="134" r="4" fill="currentColor" stroke="none"/><circle cx="324" cy="64" r="4" fill="currentColor" stroke="none"/><text x="219" y="151" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><text x="289" y="151" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><text x="176" y="103" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">1</text><text x="68" y="172" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">gold flies, colour crawls</text><text x="254" y="172" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">two walls laid flat</text></svg>
<figcaption>A crawl is straight when the walls are laid flat.</figcaption>
</figure>

From a corner of a unit cube to the opposite one a fly needs ${\sqrt3\approx1.73}.$ An ant must stay on the walls. Lay two walls flat: they form a rectangle 2 by 1, and the shortest crawl is its diagonal, ${\sqrt5\approx2.24}.$ Along the edges it would be 3.

```ng-explain
id: check-crawl
prompt: A box has the edges 1, 2 and 4. Which pair of edges do you add before the unfolding, so that the crawl between opposite corners is shortest?
lines: 3
answer: (1 + 2)² + 4² = 25, (1 + 4)² + 2² = 29, (2 + 4)² + 1² = 37. Add the two shortest edges: the crawl is 5. The fly needs √21 ≈ 4.58.
```

**In one breath:** Fly: three squares. Crawl: unfold, then two squares.

## Which way in?

*NCERT, the whole chapter*

```ng-fill
id: way-fill
title: The question says … you start with …
cols: The question says | Your first line
row: on the y-axis | [[point (0, y, 0)]]
row: in the zx-plane | [[point (x, 0, z)]]
row: collinear | [[three distances, or steps]]
row: isosceles, right-angled | [[three squares]]
row: fourth corner | [[D = A + C − B]]
row: median | [[middle of a side first]]
row: centroid | [[three sums, divided by 3]]
row: equidistant from A and B | [[PA² = PB²]]
row: a fixed sum of squares | [[expand, complete squares]]
```

```ng-explain
id: check-way
prompt: Find the point of the y-axis that is equally far from (3, 1, 2) and (5, 5, 2).
lines: 3
answer: (0, y, 0): 9 + (y − 1)² + 4 = 25 + (y − 5)² + 4. So 14 − 2y = 54 − 10y and y = 5. The point is (0, 5, 0).
```

**In one breath:** Write the general point first; the condition does the rest.

## Six answers

*Back to the first section*

1. **Three**, always in the same order.
2. **Just.** The space diagonal is exactly 90 cm; the diagonal of the largest face is only 84.9 cm.
3. **Eight**, the octants.
4. **A plane**, parallel to the yz-plane. y and z are free.
5. **${\sqrt5}$ against ${\sqrt3}$**: about 29 % longer.
6. **Almost.** Three spheres leave two points, and the clock needs a fourth satellite.

```ng-explain
id: six-final
prompt: Compare with your guesses. Then draw the box of (2, 3, 6) from memory and write its eight corners.
lines: 2
answer: (0, 0, 0), (2, 0, 0), (0, 3, 0), (0, 0, 6), (2, 3, 0), (2, 0, 6), (0, 3, 6), (2, 3, 6).
```

**In one breath:** Along, across, up: three numbers hold all of space.
