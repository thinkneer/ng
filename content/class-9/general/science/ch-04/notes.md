# Ch 4 · Describing Motion Around Us

Book: NCERT *Exploration*, Grade 9, Chapter 4 ([ncert.nic.in](https://ncert.nic.in/textbook.php)). Keep the book open for its photographs and activities; every drawing here is our own.

You are on a scooter behind a truck. The truck brakes hard. How far back should you have been? The answer depends on how fast you were going, how quickly you react and how hard your brakes grip, and by the end of this chapter you can work it out on paper in four lines. To get there we describe motion in a new way: not just in words, but with **numbers** (displacement, velocity, acceleration), **graphs** (slopes and areas) and **equations**. One question runs through the chapter: *where is it, how fast is that changing, and how fast is that changing?*

:::tip You need from earlier
- **Linear, circular and oscillatory motion; reference point** (Grade 6 *Curiosity*, Ch 5).
- **Speed = distance ÷ time; uniform and non-uniform motion** (Grade 7 *Curiosity*, Ch 8).
- **Plotting points on a graph** (Grade 8 *Ganita Prakash*, Part II).
- **Area of a rectangle, triangle and trapezium** (Grade 8 *Ganita Prakash*, Part II).
:::

## Motion and rest: where is it?

Before you can say something moves, you must say **where it is**. "The library is 200 m" means nothing; "the library is 200 m east of the school gate" is a [[position|position]]. So a position needs three things: a fixed [[reference point|reference-point]] (the origin O), a **distance** from it, and a **direction**.

An object is **in motion** if its position from the reference point changes with time, and **at rest** if it does not. Notice that rest and motion depend on the reference point you choose. A book on your desk is at rest with respect to the classroom, yet the Earth carries it round the Sun at about 30 km every second. Both statements are true; they use different reference points.

For motion in a straight line, a number line does the job. Put O at the start, call one direction **positive (+)** and the other **negative (−)**. A point 30 m to the right is at +30 m; a point 20 m to the left is at −20 m.

:::tip Instant or interval?
An **instant** is one clock reading ("at t = 4 s"). A [[time interval|time-interval]] is the gap between two readings ("from 4 s to 10 s"). Positions belong to instants; speeds and displacements belong to intervals.
:::

```ng-fill
id: rest-or-motion-check
title: Quick check: at rest or moving?
cols: Object | Reference point | At rest or moving?
row: Passenger in a running bus | the bus seat | [[at rest]]
row: Same passenger | a tree outside | [[moving]]
row: A school building | the Sun | [[moving]]
```

**In one breath:** Position = distance + direction from a chosen reference point. Motion means position changes with time; whether something is at rest depends on the reference point you pick.

## Distance travelled and displacement

An athlete starts at O, runs 80 m along a straight track to A, turns, and runs back 50 m to B. How far did she run? 80 m + 50 m = **130 m**: that is the **total distance travelled**, and it has no direction. But where did she end up? Only 30 m from the start, on the positive side. That net change of position is her [[displacement|displacement]]: **30 m in the + direction**.

<figure class="fig" id="track-line">
<svg viewBox="0 0 360 150" role="img" aria-label="Number line from minus 20 to 100 metres; an athlete runs from O to A at 80 metres and back to B at 30 metres; the displacement arrow goes from O to B" fill="none" stroke="currentColor" stroke-width="1.5">
<path d="M20,95 H330"/>
<path d="M20,90 V100 M45,90 V100 M70,88 V102 M95,90 V100 M120,90 V100 M145,90 V100 M170,90 V100 M195,90 V100 M220,90 V100 M245,90 V100 M270,90 V100 M295,90 V100 M320,90 V100"/>
<text x="10" y="114" font-size="10" fill="currentColor" stroke="none">−20</text>
<text x="66" y="114" font-size="10" fill="currentColor" stroke="none">0</text>
<text x="187" y="114" font-size="10" fill="currentColor" stroke="none">50</text>
<text x="308" y="114" font-size="10" fill="currentColor" stroke="none">100 m</text>
<circle cx="70" cy="95" r="3" fill="currentColor"/>
<circle cx="145" cy="95" r="3" fill="currentColor"/>
<circle cx="270" cy="95" r="3" fill="currentColor"/>
<text x="66" y="82" font-size="12" fill="currentColor" stroke="none">O</text>
<text x="141" y="82" font-size="12" fill="currentColor" stroke="none">B</text>
<text x="266" y="82" font-size="12" fill="currentColor" stroke="none">A</text>
<path d="M70,42 H268 M260,37 L268,42 L260,47" class="u"/>
<text x="130" y="32" font-size="11" fill="currentColor" stroke="none">out: 80 m</text>
<path d="M270,62 H147 M155,57 L147,62 L155,67" class="u"/>
<text x="180" y="56" font-size="11" fill="currentColor" stroke="none">back: 50 m</text>
<path d="M70,128 H143 M135,123 L143,128 L135,133" stroke="#E0B400" stroke-width="2.5"/>
<text x="152" y="132" font-size="11" fill="currentColor" stroke="none">displacement: +30 m</text>
</svg>
<figcaption>Distance travelled = 80 m + 50 m = 130 m. Displacement = from O to B = 30 m in the + direction.</figcaption>
</figure>

So the two are different quantities, both measured in metres:

```ng-compare
id: distance-vs-displacement
title: Distance travelled vs displacement
cols: Distance travelled | Displacement
row: What it measures | whole path length | start-to-end change
row: Needs | a number | number **and** direction
row: Values | never decreases | +, − or zero
```

The magnitude of displacement is never more than the distance; the two are **equal only when the object moves in one direction without turning back**. A quantity that needs only a number is a [[scalar|scalar]] (distance, time, speed); one that needs a number and a direction is a [[vector|vector]] (displacement, velocity, acceleration). The number part of a vector is its [[magnitude|magnitude]].

:::skeleton Worked example: a ball thrown straight up
**Given:** a ball rises 2.0 m from O to its top T, then falls back to O
**To find:** distance and displacement when it is back at O
**Distance:** up 2.0 m + down 2.0 m = 4.0 m · 1 mark
**Displacement:** start and end are both O · 1 mark
**Answer:** $\boxed{\text{distance }4.0\text{ m, displacement }0}$ · 1 mark
:::

```ng-video
id: watch-distance-displacement
title: Distance and displacement introduction | One-dimensional motion | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=vQCkYm3v3aA
channel: Khan Academy
note: On paper, draw a straight road with a start mark. Walk a made-up route of 5 m forward and 2 m back, then write the distance and the displacement with its direction.
```

```ng-fill
id: ball-up-check
title: Quick check: the ball thrown up 2.0 m (origin at O, up is +)
cols: Ball at | Distance so far | Displacement
row: 0.5 m, going up | 0.5 m | [[+0.5 m]]
row: top, 2.0 m | [[2.0 m]] | [[+2.0 m]]
row: 1.0 m, coming down | [[3.0 m]] | [[+1.0 m]]
row: back at O | [[4.0 m]] | [[0]]
```

**In one breath:** Distance is the whole path length and has no direction; displacement is the straight change from start to end, with direction. They are equal only for motion in one direction without turning back.

## Average speed and uniform motion

[[Speed|speed]] tells you how fast, without a direction:

:::formula Average speed
$$\text{average speed}=\dfrac{\text{total distance}}{\text{time interval}}$$

Unit m s⁻¹ (also km h⁻¹). A scalar: a number only.
:::

If an object covers **equal distances in equal intervals of time**, however small you make the intervals, it is in [[uniform motion|uniform-motion]]: its speed is constant. If the distances in equal intervals are unequal, the motion is [[non-uniform|non-uniform-motion]]: speeding up, slowing down, or both.

:::skeleton Worked example: a school bus
**Given:** 12 km in 20 min, a 10 min stop, then 6 km in 15 min
**To find:** average speed for the whole trip
**Total distance and time:** 18 km in 45 min $=0.75$ h · 1 mark
**Formula:** average speed $=\dfrac{18}{0.75}$ · 1 mark
**Answer:** $\boxed{24\ \text{km h}^{-1}}$ (the stop counts in the time) · 1 mark
:::

<aside class="discovery"><span class="discovery__kicker">Discovery · Kusumapura (Patna), 499 CE</span><b class="discovery__title">Speed as distance over time</b><p>Aryabhata's <i>Aryabhatiya</i> used the idea that speed is distance divided by time to work out the motions of the planets. Nine centuries later Narayana Pandita's <i>Ganitakaumudi</i> (1356) set word problems on travellers walking towards each other, measured in yojanas a day.</p><p class="discovery__why"><b>Why it matters here:</b> The formula you use for a bus was already a working tool of Indian astronomers and mathematicians.</p></aside>

Try one in that old style, with our own numbers: two cyclists 36 km apart ride towards each other at 10 km h⁻¹ and 8 km h⁻¹. Together they close 18 km every hour, so they meet after 36 ÷ 18 = **2 hours**.

:::tip Average speed is not the average of the speeds
Go 60 km at 30 km h⁻¹ (2 h) and back at 60 km h⁻¹ (1 h): 120 km in 3 h is **40** km h⁻¹, not 45. Always divide total distance by total time.
:::

```ng-numerical
id: round-trip-speed
title: Quick check: there and back at two speeds
question: Meera cycles {{d}} km to her aunt's house at {{v1}} km h⁻¹ and returns by the same road at {{v2}} km h⁻¹. What is her average speed for the round trip?
var: d | 6 | 18 | 3
var: v1 | 10 | 15 | 5
var: v2 | 20 | 30 | 10
let: t1 = d/v1
let: t2 = d/v2
answer: 2*d/(t1+t2)
unit: km h⁻¹
dp: 1
step: Times: $t_1=\dfrac{ {{d}} }{ {{v1}} }={{t1:2}}$ h, $t_2=\dfrac{ {{d}} }{ {{v2}} }={{t2:2}}$ h
step: Average speed $=\dfrac{2\times{{d}}}{ {{t1+t2:2}} }=$ **{{2*d/(t1+t2):1}} km h⁻¹**
```

**In one breath:** Average speed = total distance ÷ total time, a number without direction. Equal distances in equal times means uniform motion; anything else is non-uniform.

## Average velocity

Speed has no direction, but a pilot, a ship or an ambulance on a one-way road needs one. So we define [[velocity|velocity]]:

:::formula Average velocity
$$v_\text{av}=\dfrac{\text{displacement}}{\text{time interval}}=\dfrac{s}{t}$$

Same unit as speed (m s⁻¹). In a straight line its direction is shown by a + or − sign, the sign of the displacement.
:::

Velocity is the **rate of change of position**: change in position divided by the time it took. ([[Rate of change|rate-of-change]] is any change divided by the time it took; you will meet it again and again.)

A swimmer does one length of a 50 m pool and back in 80 s. Distance 100 m, so average speed = 100 ÷ 80 = **1.25 m s⁻¹**. Displacement 0 (back where she started), so average velocity = **0**. A fast swimmer with zero average velocity is not a contradiction; it is a round trip.

The two have the same magnitude only when the object moves **in one direction** without turning back. Average velocity over a long interval can differ a lot from the velocity at one instant; the velocity at an instant is called the [[instantaneous velocity|instantaneous-velocity]], and in this chapter "velocity" means that. A car's [[speedometer|speedometer]] shows (nearly) its magnitude; the direction the wheels point gives its direction. The [[odometer|odometer]] beside it adds up distance travelled, not displacement.

```ng-numerical
id: north-south-trip
title: Quick check: average velocity of a road trip
question: A family drives {{a}} km north in 2 h, then {{b}} km south in 1 h. What is the magnitude of their average velocity for the whole trip?
var: a | 120 | 200 | 20
var: b | 20 | 100 | 20
answer: (a-b)/3
unit: km h⁻¹
dp: 1
step: Displacement $={{a}}-{{b}}={{a-b}}$ km north; time $=3$ h
step: $v_\text{av}=\dfrac{ {{a-b}} }{3}=$ **{{(a-b)/3:1}} km h⁻¹**, north
```

**In one breath:** Average velocity = displacement ÷ time, with a direction (+ or − in a straight line). It equals average speed in size only when there is no turning back; a round trip has zero average velocity.

## Average acceleration

Sit in a bus that suddenly starts or suddenly brakes and you feel a jolt. You do not feel speed (a smooth plane at 900 km h⁻¹ feels like a room); you feel **change of velocity**. That change, per unit time, is [[acceleration|acceleration]].

:::formula Average acceleration
$$a=\dfrac{v-u}{t}$$

$u$ = initial velocity, $v$ = final velocity, $t$ = time interval. Unit m s⁻². A vector.
:::

In a straight line: if the speed is **increasing**, the acceleration points **along** the velocity (positive when velocity is positive). If the speed is **decreasing**, it points **against** the velocity and comes out **negative**; this is often called [[retardation|retardation]].

<figure class="fig" id="speed-up-slow-down">
<svg viewBox="0 0 330 120" role="img" aria-label="Two cars moving right. Speeding up: velocity and acceleration arrows both point right. Slowing down: velocity points right, acceleration points left" fill="none" stroke="currentColor" stroke-width="1.5">
<text x="20" y="16" font-size="11" fill="currentColor" stroke="none">Speeding up</text>
<rect x="30" y="26" width="60" height="22" rx="5"/>
<circle cx="45" cy="50" r="5"/><circle cx="75" cy="50" r="5"/>
<path d="M30,74 H120 M112,69 L120,74 L112,79" class="u"/>
<text x="126" y="78" font-size="10" fill="currentColor" stroke="none">velocity</text>
<path d="M30,98 H100 M92,93 L100,98 L92,103" stroke="#E0B400" stroke-width="2.5"/>
<text x="106" y="102" font-size="10" fill="currentColor" stroke="none">acceleration</text>
<text x="190" y="16" font-size="11" fill="currentColor" stroke="none">Slowing down</text>
<rect x="200" y="26" width="60" height="22" rx="5"/>
<circle cx="215" cy="50" r="5"/><circle cx="245" cy="50" r="5"/>
<path d="M200,74 H290 M282,69 L290,74 L282,79" class="u"/>
<text x="294" y="78" font-size="10" fill="currentColor" stroke="none">v</text>
<path d="M270,98 H200 M208,93 L200,98 L208,103" stroke="#E0B400" stroke-width="2.5"/>
<text x="276" y="102" font-size="10" fill="currentColor" stroke="none">a</text>
</svg>
<figcaption>Speeding up: acceleration along the velocity. Slowing down: acceleration against it (negative).</figcaption>
</figure>

:::skeleton Worked example: a scooter, then the brakes
**Given:** speeds up from 18 km h⁻¹ to 54 km h⁻¹ in 8 s; later brakes from 54 km h⁻¹ to rest in 3 s
**To find:** acceleration in each interval
**Convert:** $18\ \text{km h}^{-1}=5\ \text{m s}^{-1}$; $54\ \text{km h}^{-1}=15\ \text{m s}^{-1}$ · 1 mark
**Speeding up:** $a=\dfrac{15-5}{8}=1.25\ \text{m s}^{-2}$ · 1 mark
**Braking:** $a=\dfrac{0-15}{3}$ · 1 mark
**Answer:** $\boxed{+1.25\ \text{m s}^{-2}\text{ and }-5\ \text{m s}^{-2}}$ (minus: against the motion) · 1 mark
:::

:::tip km h⁻¹ to m s⁻¹
Multiply by $\tfrac{5}{18}$ (that is, divide by 3.6): 36 → 10, 54 → 15, 72 → 20, 90 → 25, 108 → 30.
:::

A stone dropped from a height gains about 9.8 m s⁻¹ every second: 0, 9.8, 19.6, 29.4 … Equal gains in equal times mean a **constant acceleration**, $g\approx9.8\ \text{m s}^{-2}$, downward. You may pick down as + for a falling stone, or up as + for a thrown ball; once chosen, keep it for the whole problem.

<aside class="side-note"><b>Side note:</b> Your inner ear senses acceleration, not speed. Fluid in three tiny curved canals lags behind when your head speeds up, turns or stops, and bends hair cells that tell the brain. When the eyes and the inner ear disagree (reading in a swaying bus), you can feel motion sickness.</aside>

```ng-numerical
id: zero-to-hundred
title: Quick check: a car's 0 to 100 km h⁻¹ time
question: A car goes from rest to 100 km h⁻¹ in {{t}} s. What is the magnitude of its average acceleration?
var: t | 5 | 15 | 1
answer: (100/3.6)/t
unit: m s⁻²
dp: 2
step: $v=100\ \text{km h}^{-1}=\dfrac{100}{3.6}=27.8\ \text{m s}^{-1}$, $u=0$
step: $a=\dfrac{27.8-0}{ {{t}} }=$ **{{(100/3.6)/t:2}} m s⁻²**
```

**In one breath:** Acceleration = change of velocity ÷ time, in m s⁻². Speeding up: along the velocity; slowing down: against it (negative). A falling object has a constant acceleration g ≈ 9.8 m s⁻².

## Plotting a motion graph

A table of numbers hides the pattern; a graph shows it at a glance. Here is the routine for any motion graph, on graph paper:

```ng-steps
id: plot-a-graph
title: Plot a position-time graph in five steps
step: **Axes:** draw X and Y at right angles; they meet at the origin O.
step: **Which on which:** time (what you choose) on the X-axis, position (what you measure) on the Y-axis, each with its unit.
step: **Scale:** pick one that uses most of the page, e.g. 5 small squares = 1 s and 5 small squares = 20 m.
step: **Plot:** for each pair, go across to the time, up to the position, and mark a dot.
step: **Join:** a ruler line if the dots lie on a line, a smooth curve if they do not. Give the graph a title.
```

A cyclist at constant speed gives positions 0, 5, 10, 15, 20 m at 0, 1, 2, 3, 4 s: the dots lie on a **straight line**. A ball rolling from rest down a slope gives 0, 0.5, 2, 4.5, 8 m at the same times: the gaps grow, and the dots lie on a **curve**.

:::tip A graph is not a route map
A position-time graph does not show the road. A straight rising line can describe a train on a winding track; it says only how far from O the object is at each time.
:::

```ng-fill
id: rolling-ball-table
title: Quick check: complete the rolling ball's table (pattern 1, 4, 9, 16 × 0.5 m)
cols: Time (s) | Position (m) | Gap since last second (m)
row: 1 | 0.5 | 0.5
row: 2 | [[2.0]] | [[1.5]]
row: 3 | [[4.5]] | [[2.5]]
row: 4 | [[8.0]] | [[3.5]]
```

**In one breath:** Put time on the X-axis and the measured quantity on the Y-axis, choose a scale that fills the page, plot, then join with a line or a smooth curve. A graph shows how a quantity changes, not the route.

## Position-time graphs: slope is velocity

The **shape** of a position-time graph tells you the kind of motion:

```ng-figure
id: pt-shapes
title: Position-time graphs and what they mean
svg:
<svg viewBox="0 0 360 200" role="img" aria-label="Position-time graph with four lines: a flat line for rest, a gentle line for slow steady motion, a steep line for fast steady motion, and an upward curve for speeding up" fill="none" stroke="currentColor" stroke-width="1.5">
<path d="M40,180 V16 M40,180 H300"/>
<text x="44" y="14" font-size="11" fill="currentColor" stroke="none">position</text>
<text x="296" y="196" font-size="11" fill="currentColor" stroke="none">time</text>
<path d="M40,140 H280" stroke-dasharray="5 3"/>
<text x="284" y="144" font-size="11" fill="currentColor" stroke="none">at rest</text>
<path d="M40,180 L280,100" class="u"/>
<text x="284" y="104" font-size="11" fill="currentColor" stroke="none">slow</text>
<path d="M40,180 L200,30" class="u" stroke-width="2"/>
<text x="206" y="34" font-size="11" fill="currentColor" stroke="none">fast</text>
<path d="M40,180 Q160,180 280,40" stroke="#E0B400" stroke-width="2.5"/>
<text x="284" y="44" font-size="11" fill="currentColor" stroke="none">speeding up</text>
</svg>
caption: Flat = at rest; straight and sloping = constant velocity (steeper = faster); curving upward = speeding up.
part: 215, 140 | Flat line | Position does not change: the object is at rest.
part: 250, 110 | Gentle straight line | Constant velocity, small: equal small steps in equal times.
part: 120, 105 | Steep straight line | Constant velocity, large: the steeper, the faster.
part: 250, 76 | Upward curve | Velocity growing: bigger steps each second (accelerated motion).
```

```ng-draw
id: draw-pt-shapes
title: Draw the four position-time shapes and name each
svg: ref: notes#pt-shapes
time: 3
```

Now the numbers. Pick two points on a straight position-time line, A at $(t_1, s_1)$ and B at $(t_2, s_2)$. Draw the right-angled triangle under AB. Its height is the change in position, its base the change in time, so

:::formula Slope of a position-time graph
$$v=\dfrac{s_2-s_1}{t_2-t_1}=\text{slope}$$

[[Slope|slope]] = rise ÷ run, the steepness of the line. It gives the velocity.
:::

From A (10 s, 20 m) to B (30 s, 80 m): $v=\dfrac{80-20}{30-10}=\dfrac{60}{20}=3\ \text{m s}^{-1}$. Two objects on the same axes: the one with the **steeper** line has the larger velocity. A curve has a different slope at every point, so its velocity keeps changing.

```ng-graph
id: position-time-live
title: Change u and a, watch the position-time graph bend
x: time (s) | 0 | 10
y: position (m) | 0 | 100
curve: position | u*x + 0.5*a*x^2
slider: u | initial velocity $u$ (m s⁻¹) | 0 | 10 | 1 | 4
slider: a | acceleration $a$ (m s⁻²) | -2 | 2 | 0.5 | 0
preset: steady walk | u=1, a=0
preset: steady cycle | u=5, a=0
preset: rolling ball from rest | u=0, a=1
preset: braking car | u=10, a=-1
note: With $a=0$ the graph is a straight line whose slope is $u$. A positive $a$ bends it upward (steeper and steeper); a negative $a$ bends it down until the object stops and turns back.
```

```ng-fill
id: pt-shape-check
title: Quick check: read the position-time graph
cols: Graph looks like | Motion
row: Line parallel to the time axis | [[at rest]]
row: Straight line sloping up | [[constant velocity]]
row: Curve getting steeper | [[speeding up]]
row: Curve getting flatter | [[slowing down]]
```

**In one breath:** On a position-time graph, flat means rest, a straight sloping line means constant velocity and a curve means changing velocity. The slope (rise ÷ run) is the velocity; steeper means faster.

## Velocity-time graphs: slope is acceleration

Put velocity on the Y-axis instead. Three cars on a straight highway give three shapes:

<figure class="fig" id="vt-shapes">
<svg viewBox="0 0 340 120" role="img" aria-label="Three small velocity-time graphs: a flat line for constant velocity, a line rising from zero for steady speeding up, and a line falling to zero for steady slowing down" fill="none" stroke="currentColor" stroke-width="1.5">
<path d="M15,90 V15 M15,90 H105"/>
<path d="M15,45 H100" class="u" stroke-width="2"/>
<text x="10" y="110" font-size="10" fill="currentColor" stroke="none">constant v, a = 0</text>
<path d="M130,90 V15 M130,90 H220"/>
<path d="M130,90 L215,25" class="u" stroke-width="2"/>
<text x="122" y="110" font-size="10" fill="currentColor" stroke="none">speeding up, a &gt; 0</text>
<path d="M245,90 V15 M245,90 H335"/>
<path d="M245,25 L330,90" class="u" stroke-width="2"/>
<text x="238" y="110" font-size="10" fill="currentColor" stroke="none">slowing down, a &lt; 0</text>
</svg>
<figcaption>Velocity-time graphs for constant velocity, constant positive acceleration and constant negative acceleration.</figcaption>
</figure>

The slope of a velocity-time line is now change in velocity ÷ change in time, which is the definition of acceleration:

:::formula Slope of a velocity-time graph
$$a=\dfrac{v-u}{t_2-t_1}=\text{slope}$$

Flat line: $a=0$. Rising: $a>0$. Falling: $a<0$.
:::

A car's velocity rises steadily from 5 m s⁻¹ at 10 s to 10 m s⁻¹ at 20 s: $a=\dfrac{10-5}{20-10}=0.5\ \text{m s}^{-2}$. A car slowing from 10 m s⁻¹ to 5 m s⁻¹ over the same 10 s has $a=-0.5\ \text{m s}^{-2}$.

:::tip Same shape, different meaning
A straight sloping line on a **position**-time graph means constant velocity; on a **velocity**-time graph it means constant acceleration. Always read the Y-axis label first.
:::

```ng-numerical
id: vt-slope-check
title: Quick check: acceleration from two points
question: On a velocity-time graph the line passes through ({{t1}} s, {{v1}} m s⁻¹) and ({{t1+10}} s, {{v1+d}} m s⁻¹). What is the acceleration?
var: t1 | 0 | 20 | 5
var: v1 | 2 | 10 | 2
var: d | 4 | 20 | 2
answer: d/10
unit: m s⁻²
dp: 2
step: Rise $={{v1+d}}-{{v1}}={{d}}$ m s⁻¹; run $=10$ s
step: $a=\dfrac{ {{d}} }{10}=$ **{{d/10:2}} m s⁻²**
```

**In one breath:** On a velocity-time graph a flat line means zero acceleration and a straight sloping line means constant acceleration. The slope gives the acceleration: positive when rising, negative when falling.

## Area under a velocity-time graph

A car keeps 20 m s⁻¹ for 6 s. On its velocity-time graph that is a flat line, and the region under it is a rectangle of height 20 and width 6. Its area, 20 × 6 = 120, is velocity × time, which is exactly the **displacement**, 120 m. This works for every shape:

:::formula Area under a velocity-time graph
Area between the line and the time axis $=$ displacement in that interval

Split it into rectangles and triangles (or use the trapezium rule). Units: (m s⁻¹) × s = m.
:::

```ng-figure
id: vt-area
title: Displacement as the area under a velocity-time line
svg:
<svg viewBox="0 0 320 220" role="img" aria-label="Velocity-time graph: a straight line rising from u at time zero to v at time t; the area under it is split into a rectangle of height u and a triangle of height v minus u" fill="none" stroke="currentColor" stroke-width="1.5">
<path d="M40,190 V16 M40,190 H290"/>
<text x="44" y="14" font-size="11" fill="currentColor" stroke="none">velocity</text>
<text x="262" y="208" font-size="11" fill="currentColor" stroke="none">time</text>
<rect x="40" y="150" width="200" height="40" class="uf" fill-opacity="0.25" stroke="none"/>
<path d="M40,150 L240,50 L240,150 Z" fill="#E0B400" fill-opacity="0.3" stroke="none"/>
<path d="M40,150 L240,50" class="u" stroke-width="2"/>
<path d="M40,150 H240 M240,50 V190" stroke-dasharray="4 3"/>
<path d="M40,50 H240" stroke-dasharray="2 4"/>
<text x="8" y="154" font-size="12" fill="currentColor" stroke="none">u</text>
<text x="8" y="54" font-size="12" fill="currentColor" stroke="none">v</text>
<text x="236" y="206" font-size="12" fill="currentColor" stroke="none">t</text>
<text x="26" y="206" font-size="11" fill="currentColor" stroke="none">O</text>
<text x="118" y="176" font-size="12" fill="currentColor" stroke="none">ut</text>
<text x="160" y="136" font-size="11" fill="currentColor" stroke="none">½ t (v − u)</text>
<text x="250" y="104" font-size="11" fill="currentColor" stroke="none">v − u</text>
<text x="56" y="96" font-size="11" fill="currentColor" stroke="none">slope = a</text>
</svg>
caption: Area = rectangle $ut$ + triangle $\tfrac12 t(v-u)$ = displacement $s$.
part: 52, 144 | Starting velocity u | Where the line meets the velocity axis at t = 0.
part: 70, 172 | Rectangle | Height u, width t: area ut, what you would cover at steady u.
part: 212, 95 | Triangle | Base t, height v − u: area ½ t (v − u), the extra from speeding up.
part: 240, 50 | Final velocity v | The velocity at time t.
part: 150, 95 | Sloping line | Its slope (v − u)/t is the acceleration a.
```

```ng-draw
id: draw-vt-area
title: Draw the velocity-time graph used in the derivations
svg: ref: notes#vt-area
time: 4
```

:::skeleton Worked example: area under a sloping line
**Given:** velocity rises steadily from 4 m s⁻¹ to 16 m s⁻¹ in 6 s
**To find:** displacement in these 6 s
**Rectangle:** $4\times6=24$ m · 1 mark
**Triangle:** $\tfrac12\times6\times(16-4)=36$ m · 1 mark
**Answer:** $\boxed{s=60\ \text{m}}$ · 1 mark
:::

```ng-mnemonic
id: slope-down-area-back
title: Slopes and areas between the three graphs
trick: **Slope steps down, area steps back**
meaning: Position → (slope) → velocity → (slope) → acceleration.
meaning: Area under velocity-time → back to displacement.
prompt: What does the area under a velocity-time graph give?
```

```ng-video
id: watch-area-under-vt
title: Why distance is area under velocity-time line | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=d-_eqgj5-K8
channel: Khan Academy
note: Pause after the steady-speed part. On paper, sketch a velocity-time line that rises from 2 m/s to 8 m/s in 3 s, split the area into a rectangle and a triangle, and add them.
```

```ng-numerical
id: trapezium-area-check
title: Quick check: area of the trapezium
question: A cyclist's velocity rises steadily from {{u}} m s⁻¹ to {{v}} m s⁻¹ in {{t}} s. Use the area under the velocity-time graph to find the displacement.
var: u | 2 | 6 | 1
var: v | 8 | 14 | 2
var: t | 4 | 12 | 2
answer: (u+v)/2*t
unit: m
dp: 1
step: Trapezium: parallel sides ${{u}}$ and ${{v}}$, width ${{t}}$
step: $s=\tfrac12({{u}}+{{v}})\times{{t}}=$ **{{(u+v)/2*t:1}} m**
```

**In one breath:** The area between a velocity-time line and the time axis is the displacement. Break it into a rectangle (steady part, ut) and a triangle (extra from accelerating, ½ t (v − u)).

## The equations of motion

When the acceleration is **constant**, the two graph rules (slope and area) give three equations that link five quantities: $s$, $u$, $v$, $a$, $t$. These are the [[kinematic|kinematics]] equations.

**First equation (from the slope).** The slope of the velocity-time line is $a=\dfrac{v-u}{t}$, so

$$v=u+at$$

**Second equation (from the area).** In the figure above, $s$ = rectangle + triangle $=ut+\tfrac12t(v-u)$. Put $v-u=at$:

$$s=ut+\tfrac12at^2$$

**Third equation (no time).** From the first, $t=\dfrac{v-u}{a}$. The area is also a [[trapezium|trapezium]], $s=\tfrac12(u+v)t$. Substitute $t$:

$$s=\dfrac{(u+v)(v-u)}{2a}=\dfrac{v^2-u^2}{2a}$$

$$v^2=u^2+2as$$

:::formula Equations of motion (constant a)
$$v=u+at$$
$$s=ut+\tfrac12at^2$$
$$v^2=u^2+2as$$

Only when $a$ is constant. Signs: pick + once; against it, put −.
:::

```ng-derive
id: derive-second-equation
title: Derive s = ut + ½at² from the velocity-time graph
prompt: Draw the velocity-time graph of an object whose velocity rises steadily from $u$ to $v$ in time $t$. Use the area under it to show that $s=ut+\tfrac12at^2$.
time: 6
check: Labelled graph: straight line from $u$ at $t=0$ to $v$ at $t$ | 1
check: Displacement = area under the line, split into rectangle and triangle | 1
check: Rectangle $=ut$; triangle $=\tfrac12t(v-u)$ | 1
check: $v-u=at$ from the slope (first equation) | 1
check: $s=ut+\tfrac12at^2$, boxed | 1
```

```ng-derive
id: derive-third-equation
title: Derive v² = u² + 2as
prompt: Starting from $v=u+at$ and the trapezium area $s=\tfrac12(u+v)t$, derive $v^2=u^2+2as$.
time: 5
check: From $v=u+at$: $t=\dfrac{v-u}{a}$ | 1
check: Substitute into $s=\tfrac12(u+v)t$ | 1
check: $s=\dfrac{(v+u)(v-u)}{2a}=\dfrac{v^2-u^2}{2a}$ | 1
check: Rearranged: $v^2=u^2+2as$, boxed | 1
```

```ng-mnemonic
id: suvat-missing
title: Which equation do I use?
trick: **SUVAT: each equation leaves one letter out**
meaning: $v=u+at$ has **no s**; $s=ut+\tfrac12at^2$ has **no v**; $v^2=u^2+2as$ has **no t**.
meaning: List the three you know and the one you want; pick the equation that skips the fifth.
prompt: Which equation of motion has no time in it?
```

<aside class="discovery"><span class="discovery__kicker">Discovery · Italy, 1638</span><b class="discovery__title">Galileo slows down falling</b><p>Galileo could not time a falling stone with the clocks of his day, so he let bronze balls roll down a long, gentle groove and timed them with a water clock. In equal times the distances covered went 1, 3, 5, 7 …, so the total distance grew as 1, 4, 9, 16: as the square of the time. He published it in <i>Two New Sciences</i>.</p><p class="discovery__why"><b>Why it matters here:</b> $s\propto t^2$ is the equation $s=\tfrac12at^2$ with $u=0$, found by experiment before anyone wrote it with letters.</p></aside>

:::skeleton Worked example: a train leaving a station
**Given:** $u=0$, $a=0.5\ \text{m s}^{-2}$, $t=40$ s
**To find:** final velocity $v$ and distance $s$
**First equation:** $v=0+0.5\times40=20\ \text{m s}^{-1}$ · 1 mark
**Second equation:** $s=0+\tfrac12\times0.5\times40^2$ · 1 mark
**Answer:** $\boxed{v=20\ \text{m s}^{-1},\ s=400\ \text{m}}$ · 1 mark
:::

```ng-numerical
id: second-equation-check
title: Quick check: distance with s = ut + ½at²
question: A scooter moving at {{u}} m s⁻¹ accelerates at {{a}} m s⁻² for {{t}} s. How far does it go in that time?
var: u | 2 | 10 | 2
var: a | 0.5 | 2 | 0.5
var: t | 4 | 10 | 2
answer: u*t + 0.5*a*t^2
unit: m
dp: 1
step: $ut={{u}}\times{{t}}={{u*t}}$ m
step: $\tfrac12at^2=\tfrac12\times{{a}}\times{{t}}^2={{0.5*a*t^2:1}}$ m
step: $s=$ **{{u*t+0.5*a*t^2:1}} m**
```

**In one breath:** For constant acceleration, $v=u+at$ comes from the slope, $s=ut+\tfrac12at^2$ from the area, and $v^2=u^2+2as$ by removing t. Choose the one that leaves out the quantity you neither know nor need.

## Stopping distance and road safety

Back to the scooter behind the truck. When danger appears, the vehicle first travels at full speed while you **react**, then slows while the **brakes** act:

:::formula Stopping distance
$$d=\underbrace{u\,t_r}_{\text{reaction}}+\underbrace{\dfrac{u^2}{2b}}_{\text{braking}}$$

$t_r$ = [[reaction time|reaction-time]]; $b$ = size of the braking deceleration. The braking part comes from $0=u^2-2bs$.
:::

:::skeleton Worked example: 72 km h⁻¹ on a dry road
**Given:** $u=72\ \text{km h}^{-1}=20\ \text{m s}^{-1}$, $t_r=0.8$ s, $b=5\ \text{m s}^{-2}$
**To find:** [[stopping distance|stopping-distance]]
**Reaction distance:** $20\times0.8=16$ m · 1 mark
**Braking distance:** $\dfrac{20^2}{2\times5}=40$ m · 1 mark
**Answer:** $\boxed{d=56\ \text{m}}$ · 1 mark
:::

Because of the $u^2$, **double the speed means four times the braking distance**. A wet road or worn tyres lower $b$; a tired driver, a phone or alcohol raises $t_r$. That is why the safe gap behind another vehicle must grow with your speed.

```ng-graph
id: stopping-distance-live
title: How far to stop? Drag the reaction time and the grip
x: speed (km h⁻¹) | 0 | 120
y: distance (m) | 0 | 200
curve: reaction distance | (x/3.6)*tr
curve: braking distance | (x/3.6)^2/(2*b)
curve: stopping distance | (x/3.6)*tr + (x/3.6)^2/(2*b)
slider: tr | reaction time $t_r$ (s) | 0.5 | 2.5 | 0.1 | 0.8
slider: b | braking (m s⁻²) | 2 | 8 | 0.5 | 5
preset: alert driver, dry road | tr=0.8, b=6
preset: alert driver, wet road | tr=0.8, b=3
preset: driver looking at a phone | tr=2.0, b=6
note: The reaction line is straight (distance ∝ speed); the braking curve bends up (distance ∝ speed²). At 60 km h⁻¹ an alert driver on a dry road needs about 37 m; at 120 km h⁻¹ about 119 m, more than three times as far.
```

<aside class="discovery"><span class="discovery__kicker">Discovery · New Mexico, USA, 1954</span><b class="discovery__title">The fastest man on Earth stops</b><p>Air Force doctor John Paul Stapp rode a rocket sled to over 1000 km h⁻¹ and was stopped in about 1.4 seconds, a deceleration of about 46 times g. He survived, bruised and with burst blood vessels in his eyes, because the stop was straight and he was strapped in firmly.</p><p class="discovery__why"><b>Why it matters here:</b> His tests showed how much deceleration a strapped-in body can take and helped make seat belts standard in cars.</p></aside>

The same equation explains seat belts and airbags. From $b=\dfrac{u^2}{2s}$, stopping a body moving at 15 m s⁻¹ over 0.05 m (head against a dashboard) needs 2250 m s⁻², about 230 g; stopping it over 0.5 m (a belt and an airbag that give way) needs only a tenth of that. **A longer stopping distance means a gentler deceleration on the body.**

```ng-numerical
id: can-bus-stop
title: Quick check: will it stop in time?
question: A bus at {{u}} m s⁻¹ sees a cow on the road. The driver reacts in {{tr}} s and the brakes give 4 m s⁻². What is the total stopping distance?
var: u | 10 | 20 | 2
var: tr | 0.5 | 1.5 | 0.25
answer: u*tr + u^2/8
unit: m
dp: 1
step: Reaction: ${{u}}\times{{tr}}={{u*tr:1}}$ m
step: Braking: $\dfrac{ {{u}}^2 }{2\times4}={{u^2/8:1}}$ m
step: Total $=$ **{{u*tr+u^2/8:1}} m**
```

**In one breath:** Stopping distance = reaction distance (u t_r) + braking distance (u²/2b). Doubling the speed quadruples the braking part, so safe gaps grow fast with speed; a longer stop is also a gentler one for the body.

## Motion in a plane: uniform circular motion

Overtaking cars, a kicked football and a satellite move in a plane (two dimensions). The simplest such motion is going round a circle. If the speed stays the same, it is [[uniform circular motion|uniform-circular-motion]].

Imagine a runner on a square track at constant speed: she changes direction 4 times a lap. On a hexagon, 6 times. Keep adding sides and the turns come closer and closer, until on a circle the direction changes **at every instant**.

```ng-steps
id: polygon-to-circle
title: From a square to a circle
svg:
<svg viewBox="0 0 330 120" role="img" aria-label="A square track, a hexagonal track and a circular track, each with velocity arrows" fill="none" stroke="currentColor" stroke-width="1.5">
<g data-step="1"><rect x="15" y="20" width="80" height="80"/><path class="u" d="M30,20 H70 M63,15 L70,20 L63,25 M95,35 V75 M90,68 L95,75 L100,68"/><text x="22" y="116" font-size="10" fill="currentColor" stroke="none">4 turns a lap</text></g>
<g data-step="2"><path d="M140,60 L157,30 L193,30 L210,60 L193,90 L157,90 Z"/><path class="u" d="M162,30 H188 M181,25 L188,30 L181,35 M198,38 L208,56"/><text x="140" y="116" font-size="10" fill="currentColor" stroke="none">6 turns a lap</text></g>
<g data-step="3"><circle cx="275" cy="60" r="40"/><path class="flow u" d="M275,20 H310"/><path class="u" d="M315,60 V92 M310,85 L315,92 L320,85"/><text x="242" y="116" font-size="10" fill="currentColor" stroke="none">turning all the time</text></g>
</svg>
step: **Square track:** straight runs at constant speed; the direction changes only at the 4 corners.
step: **Hexagon:** 6 shorter sides, 6 smaller turns each lap.
step: **Circle:** infinitely many tiny sides, so the velocity's direction changes continuously, though the speed never does.
```

Try the book's marble activity: roll a marble round the inside of a tape ring, then lift the ring. The marble shoots off in a **straight line**, along the direction it had at that instant. So at every point the velocity points along the [[tangent|tangent]] to the circle.

```ng-figure
id: circle-velocity
title: Velocity in uniform circular motion
svg:
<svg viewBox="0 0 330 220" role="img" aria-label="A circle with velocity arrows drawn along the tangent at four points; at the bottom a dashed line shows a marble flying off in a straight line when the ring is lifted" fill="none" stroke="currentColor" stroke-width="1.5">
<circle cx="130" cy="110" r="70"/>
<circle cx="130" cy="110" r="2.5" fill="currentColor"/>
<path d="M130,110 H200" stroke-dasharray="3 3"/>
<text x="158" y="104" font-size="11" fill="currentColor" stroke="none">R</text>
<path d="M130,40 H190 M182,35 L190,40 L182,45" class="u" stroke-width="2"/>
<path d="M200,110 V168 M195,160 L200,168 L205,160" class="u" stroke-width="2"/>
<path d="M130,180 H72 M80,175 L72,180 L80,185" class="u" stroke-width="2"/>
<path d="M60,110 V52 M55,60 L60,52 L65,60" class="u" stroke-width="2"/>
<path d="M72,180 H14" stroke="#E0B400" stroke-width="2" stroke-dasharray="6 4"/>
<text x="200" y="36" font-size="11" fill="currentColor" stroke="none">v along the tangent</text>
<text x="150" y="212" font-size="11" fill="currentColor" stroke="none">ring lifted: goes straight</text>
</svg>
caption: Same speed everywhere, but the direction of the velocity turns all the time, so the motion is accelerated.
part: 160, 40 | Velocity at the top | Points along the tangent, at right angles to the radius.
part: 130, 110 | Centre | The radius R joins it to the object.
part: 200, 140 | Velocity on the right | Same length (same speed), new direction.
part: 40, 180 | Straight-line escape | If the ring is lifted, the marble keeps its direction at that instant.
```

```ng-draw
id: draw-circle-velocity
title: Draw a circle with velocity arrows at four points
svg: ref: notes#circle-velocity
time: 3
```

Since acceleration is **change of velocity**, and velocity changes when its direction changes, **uniform circular motion is accelerated motion** even though the speed is constant. For one lap of radius R in time T:

:::formula Speed in uniform circular motion
$$v=\dfrac{2\pi R}{T}$$

Distance for one lap = [[circumference|circumference]] $2\pi R$. Displacement after a full lap = 0; after half a lap = $2R$.
:::

The tip of a clock's 10 cm seconds hand goes half way round in 30 s: distance $\pi\times10=31.4$ cm, but displacement = one diameter, 20 cm. Real roads and orbits are never perfect circles, so uniform circular motion is an **idealised model**, the same way Ch 1 used simple models first.

<aside class="side-note"><b>Side note:</b> A lab centrifuge spins tubes of blood in fast circles. The heavier red cells move outward and settle at the bottom, leaving the pale plasma on top in a few minutes. You will meet it again as a way of separating mixtures (Ch 5).</aside>

```ng-explain
id: why-circle-accelerates
prompt: In three lines, explain why a car going round a roundabout at a steady 20 km h⁻¹ is accelerating.
lines: 3
```

```ng-numerical
id: merry-go-round-speed
title: Quick check: speed on a merry-go-round
question: A child on a merry-go-round sits {{R}} m from the centre and goes round once every {{T}} s. What is the child's speed?
var: R | 2 | 5 | 0.5
var: T | 10 | 20 | 2
answer: 2*pi*R/T
unit: m s⁻¹
dp: 2
step: One lap $=2\pi R=2\times3.14\times{{R}}={{2*pi*R:1}}$ m
step: $v=\dfrac{ {{2*pi*R:1}} }{ {{T}} }=$ **{{2*pi*R/T:2}} m s⁻¹**
```

**In one breath:** In uniform circular motion the speed is constant but the velocity, always along the tangent, keeps turning, so the motion is accelerated. One lap is 2πR, so v = 2πR/T.

## In the lab: a ball down a ramp

A practical-record write-up of Galileo's experiment, the best way to see constant acceleration with your own eyes.

- **Aim:** to show that a ball rolling from rest down a gentle slope covers distances that grow as the square of the time.
- **Materials:** a 2 m grooved plank (or a curtain rail), a book to raise one end about 10 cm, a steel ball or marble, chalk, a metre scale, a phone stopwatch (or slow-motion video).
- **Method:** release the ball from rest at the top mark without pushing. Mark where it is at 1 s, 2 s and 3 s (a partner calls the seconds, or read them off a video). Repeat three times and take the mean of each position.
- **Observation table** (sample means, cm):

```ng-fill
id: ramp-lab
title: Observation table
cols: Time t (s) | Distance s (cm) | s ÷ t²
row: 1 | 12 | 12
row: 2 | 48 | [[12]]
row: 3 | 108 | [[12]]
```

- **Result:** $s\div t^2$ stays the same, so $s\propto t^2$ and the acceleration is constant: $a=\dfrac{2s}{t^2}=24\ \text{cm s}^{-2}$. Plot $s$ against $t$ (a curve) and against $t^2$ (a straight line through O).
- **Precautions:** release without a push; keep the slope gentle so the times are long enough to read; start the clock at the instant of release; repeat and average.

<aside class="side-note"><b>Side note:</b> A phone holds a tiny [[accelerometer|accelerometer]], the sensor that turns the screen when you tilt it. With a free app such as phyphox you can read it: even a phone resting on an outstretched palm shows small, never-still accelerations. Doctors use similar sensors to measure tremor in movement disorders.</aside>

```ng-numerical
id: ramp-acceleration
title: Quick check: acceleration from the ramp
question: A ball starting from rest rolls {{s}} cm down a ramp in {{t}} s. Find its acceleration in cm s⁻².
var: s | 20 | 80 | 10
var: t | 1 | 3 | 0.5
answer: 2*s/t^2
unit: cm s⁻²
dp: 1
step: $u=0$, so $s=\tfrac12at^2$ and $a=\dfrac{2s}{t^2}$
step: $a=\dfrac{2\times{{s}}}{ {{t}}^2 }=$ **{{2*s/t^2:1}} cm s⁻²**
```

**In one breath:** A ball rolling from rest down a gentle ramp covers distances in the ratio 1 : 4 : 9, so s ∝ t² and the acceleration is constant; a = 2s/t² gives its value. Record means of repeats and keep the slope gentle.
