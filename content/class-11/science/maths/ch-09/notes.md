# Ch 9 · Straight Lines

A ramp, a taxi fare, a ray of light, the shortest way to a road: each of them is a straight line, and two things fix it. One question opens them all: **how steep, and through which point?**

*Read beside the book:* [NCERT Mathematics Class 11, Chapter 9](https://ncert.nic.in/textbook.php?kemh1=9-14). The italic line under a heading names the place there. In the drawings **gold is what we are looking for**; the coloured lines are given.

:::tip You need from earlier
- **Coordinates**, distance, section and mid-point formulas (Class 10).
- **tan of an angle**, also of an obtuse one, and tan of a difference (Ch 3).
- **Two equations with two unknowns** (Class 10).
- **The sign |x|** for the size of a number (Ch 2).
:::

## Six puzzles to settle

*NCERT 9.1*

<figure class="fig" id="six">
<svg viewBox="0 0 340 172" role="img" aria-label="Six small question cards" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="6" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="16" y="23" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">1</text><text x="58" y="48" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a 100 % road</text><text x="58" y="68" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">a wall?</text><rect x="118" y="6" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="128" y="23" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">2</text><text x="170" y="48" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">slope 1: 45°</text><text x="170" y="68" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">slope 2: 90°?</text><rect x="230" y="6" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="240" y="23" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">3</text><text x="282" y="48" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a straight road</text><text x="282" y="68" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">shortest way?</text><rect x="6" y="90" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="16" y="107" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">4</text><text x="58" y="132" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">house, river, tent</text><text x="58" y="152" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">where to drink?</text><rect x="118" y="90" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="128" y="107" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">5</text><text x="170" y="132" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">°C and °F</text><text x="170" y="152" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">ever equal?</text><rect x="230" y="90" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="240" y="107" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">6</text><text x="282" y="132" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">64 = 65</text><text x="282" y="152" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">who cheats?</text></svg>
<figcaption>Six small questions. Guess first.</figcaption>
</figure>

1. A road sign says “slope 100 %”. Is the road a wall?
2. A line of slope 1 rises at 45°. Does a line of slope 2 rise at 90°?
3. You stand at (7, 7). A straight road runs along ${3x+4y=24}.$ How far is it, without walking?
4. From the house to the river for water, then to the tent: where on the bank do you drink?
5. Is there a temperature at which °C and °F show the same number?
6. Cut a square of 64 small squares into four pieces. Lay them as 5 by 13. That makes 65. Who cheats?

```ng-explain
id: six-guess
prompt: On paper, write 1 to 6 with a guess for each. Leave a line free under every guess.
lines: 3
answer: Keep the page. The last section returns to all six.
```

**In one breath:** Steepness and one point: that is all a line needs.

## Points we can calculate with

*NCERT 9.1, recall*

[[Coordinate geometry|coordinate-geometry]] turns pictures into numbers. Two steps lead from A to B: one across, one up.

<figure class="fig" id="recall">
<svg viewBox="0 0 340 240" role="img" aria-label="Points A (1, 1) and B (7, 5) with the steps 6 across and 4 up and the midpoint M (4, 3)" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M26,232 V8 M58,232 V8 M90,232 V8 M122,232 V8 M154,232 V8 M186,232 V8 M218,232 V8 M250,232 V8 M282,232 V8 M314,232 V8 M26,232 H314 M26,200 H314 M26,168 H314 M26,136 H314 M26,104 H314 M26,72 H314 M26,40 H314 M26,8 H314" stroke-width="0.7" stroke-opacity="0.16"/><path d="M26,200 L318,200" stroke-width="1.4" stroke-opacity="0.7"/><path d="M312.9,203.1 L318,200 L312.9,196.9" stroke-width="1.4" stroke-opacity="0.7"/><path d="M58,232 L58,4" stroke-width="1.4" stroke-opacity="0.7"/><path d="M61.1,9.1 L58,4 L54.9,9.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="316" y="193" font-size="12" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="51" y="14" font-size="12" text-anchor="end" fill="currentColor" stroke="none">y</text><path d="M90,197 L90,203"/><text x="90" y="216" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><path d="M186,197 L186,203"/><text x="186" y="216" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">4</text><path d="M282,197 L282,203"/><text x="282" y="216" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">7</text><path d="M55,168 L61,168"/><text x="52" y="172" font-size="12" text-anchor="end" fill="currentColor" stroke="none">1</text><path d="M55,40 L61,40"/><text x="52" y="44" font-size="12" text-anchor="end" fill="currentColor" stroke="none">5</text><path d="M90,168 L282,168" stroke-width="1.6" stroke-dasharray="4 4"/><path d="M282,168 L282,40" stroke-width="1.6" stroke-dasharray="4 4"/><path d="M90,168 L282,40" class="u" stroke-width="2.6"/><path d="M273,168 L273,159 L282,159" stroke-width="1.4"/><circle cx="90" cy="168" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="81" y="162" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">A</text><circle cx="282" cy="40" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="282" y="30" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">B</text><circle cx="186" cy="104" r="4" fill="#E0B400" stroke="currentColor" stroke-width="1"/><text x="179" y="96" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">M</text><text x="198.8" y="161" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">7 − 1 = 6</text><text x="289" y="108" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">4</text></svg>
<figcaption>6 across, 4 up. Everything else follows from these two numbers.</figcaption>
</figure>

:::formula Distance, mid-point, area
$$AB=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}$$
mid-point: half the sum of both x, half the sum of both y
$$\begin{aligned}\tfrac12\,|&x_1(y_2-y_3)+x_2(y_3-y_1)\\&+x_3(y_1-y_2)|\end{aligned}$$
is the area of a triangle
:::

Here ${AB=\sqrt{36+16}=\sqrt{52}}$ and the [[mid-point|midpoint]] is ${M(4,3)}.$ A point that divides AB in the ratio ${m:n}$ lies at ${\left(\dfrac{mx_2+nx_1}{m+n},\ \dfrac{my_2+ny_1}{m+n}\right)}.$

```ng-explain
id: check-recall
prompt: Find the point on the x-axis that is equally far from (1, 3) and (5, 1).
lines: 3
answer: Call it (x, 0). (x − 1)² + 9 = (x − 5)² + 1 gives 8x = 16, so x = 2. The point is (2, 0), and both distances are √10.
```

**In one breath:** Across and up: two steps hold every distance.

## Steepness is one number

*NCERT 9.2.1*

<figure class="fig" id="slope">
<svg viewBox="0 0 340 240" role="img" aria-label="From P (2, 1) to Q (6, 4): run 4, rise 3" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M26,232 V8 M58,232 V8 M90,232 V8 M122,232 V8 M154,232 V8 M186,232 V8 M218,232 V8 M250,232 V8 M282,232 V8 M314,232 V8 M26,232 H314 M26,200 H314 M26,168 H314 M26,136 H314 M26,104 H314 M26,72 H314 M26,40 H314 M26,8 H314" stroke-width="0.7" stroke-opacity="0.16"/><path d="M26,200 L318,200" stroke-width="1.4" stroke-opacity="0.7"/><path d="M312.9,203.1 L318,200 L312.9,196.9" stroke-width="1.4" stroke-opacity="0.7"/><path d="M58,232 L58,4" stroke-width="1.4" stroke-opacity="0.7"/><path d="M61.1,9.1 L58,4 L54.9,9.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="316" y="193" font-size="12" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="51" y="14" font-size="12" text-anchor="end" fill="currentColor" stroke="none">y</text><path d="M122,197 L122,203"/><text x="122" y="216" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">2</text><path d="M250,197 L250,203"/><text x="250" y="216" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">6</text><path d="M55,168 L61,168"/><text x="52" y="172" font-size="12" text-anchor="end" fill="currentColor" stroke="none">1</text><path d="M55,72 L61,72"/><text x="52" y="76" font-size="12" text-anchor="end" fill="currentColor" stroke="none">4</text><path d="M36.7,232 L314,24" class="u" stroke-width="2.4"/><path d="M122,168 L250,168" stroke-width="2"/><path d="M250,168 L250,72" stroke="#E0B400" stroke-width="3.4"/><path d="M241,168 L241,159 L250,159" stroke-width="1.4"/><circle cx="122" cy="168" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="114" y="161" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">P</text><circle cx="250" cy="72" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="242" y="64" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">Q</text><text x="186" y="186" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">run 4</text><text x="258" y="124" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">rise 3</text></svg>
<figcaption>3 up for 4 across: slope ¾.</figcaption>
</figure>

Divide the climb by the step across. That number is the [[slope]] or [[gradient]], written m.

:::formula Slope through two points
$$m=\frac{y_2-y_1}{x_2-x_1}\qquad(x_1\ne x_2)$$
rise over run, both taken in the same order
:::

It does not matter which two points of the line you take: larger triangles are only larger copies. So m belongs to the **line**, not to the points.

Read it as a step: ${m=\frac34}$ means ${\frac34}$ up for every 1 across.

```ng-mnemonic
id: mn-rise
title: What goes on top?
trick: **Rise** up, **run** below: you must **stand up** before you **run**.
meaning: Slope = change in **y** (rise) over change in **x** (run).
prompt: In the slope formula, which difference stands on top?
```

```ng-numerical
id: num-slope
title: Slope from two points
question: Find the slope of the line through ({{a}}, {{b}}) and ({{a+p}}, {{b+q}}).
var: a | -4 | 3 | 1
var: b | -3 | 5 | 1
var: p | 2 | 8 | 1
var: q | -6 | 6 | 1
answer: q/p
unit:
dp: 2
tol: 1
step: Change in y: {{b+q}} − ({{b}}) = {{q}}
step: Change in x: {{a+p}} − ({{a}}) = {{p}}
step: Slope = {{q}} ÷ {{p}} = **{{q/p:2}}**
```

**In one breath:** Slope is the climb for one step across.

## The angle behind the slope

*NCERT 9.2*

Turn anticlockwise from the positive x-axis until you lie on the line. That angle ${\theta}$ is the [[inclination]].

<figure class="fig" id="incl">
<svg viewBox="0 0 340 186" role="img" aria-label="Two lines with inclination 50 degrees and 130 degrees, measured from the positive x-axis anticlockwise" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6,126 L160,126" stroke-width="1.4" stroke-opacity="0.7"/><path d="M154.9,129.1 L160,126 L154.9,122.9" stroke-width="1.4" stroke-opacity="0.7"/><path d="M56,151 L56,12" stroke-width="1.4" stroke-opacity="0.7"/><path d="M59.1,17.1 L56,12 L52.9,17.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="158" y="119" font-size="12" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="49" y="22" font-size="12" text-anchor="end" fill="currentColor" stroke="none">y</text><path d="M47.6,151 L156,21.8" class="u" stroke-width="2.4"/><path d="M94.6,126 A26,26 0 0 0 85.3,106.1" stroke="#E0B400" stroke-width="2.4"/><text x="95.5" y="112.25" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">50°</text><path d="M180,126 L334,126" stroke-width="1.4" stroke-opacity="0.7"/><path d="M328.9,129.1 L334,126 L328.9,122.9" stroke-width="1.4" stroke-opacity="0.7"/><path d="M230,151 L230,12" stroke-width="1.4" stroke-opacity="0.7"/><path d="M233.1,17.1 L230,12 L226.9,17.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="332" y="119" font-size="12" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="223" y="22" font-size="12" text-anchor="end" fill="currentColor" stroke="none">y</text><path d="M192.2,16 L305.5,151" class="u" stroke-width="2.4"/><path d="M306.5,126 A22,22 0 0 0 270.4,109.1" stroke="#E0B400" stroke-width="2.4"/><text x="296.541" y="99" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">130°</text><text x="81" y="178" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">tan 50° ≈ 1.19</text><text x="255" y="178" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">tan 130° ≈ −1.19</text></svg>
<figcaption>The angle is always measured from the right side of the x-axis.</figcaption>
</figure>

In the slope triangle, rise over run is ${\tan\theta}.$

:::formula Slope and inclination
$$m=\tan\theta\qquad(\theta\ne90^\circ)$$
${\theta}$ from 0° up to, but not including, 180°
:::

An obtuse angle has a negative tan, so the line falls. This settles two puzzles. 100 % is ${m=1}$ and only 45°. And ${\tan\theta=2}$ gives about 63.4°, not 90°: **the slope doubles, the angle does not**.

```ng-video
id: video-slope
title: Introduction to slope | Algebra I | Khan Academy
youtube: https://www.youtube.com/watch?v=MeU-KzdCBps
channel: Khan Academy
note: Then draw a line of slope 3/2 and one of slope −3/2 through the same point.
```

```ng-fill
id: angle-fill
title: Angle and slope
cols: Inclination | Slope
row: 0° | [[0]]
row: 30° | [[${\frac1{\sqrt3}}$]]
row: 60° | [[${\sqrt3}$]]
row: 90° | [[none]]
row: 135° | [[${-1}$]]
row: [[120°]] | ${-\sqrt3}$
```

:::tip Angle with which axis?
“30° with the positive y-axis, anticlockwise” is an inclination of 120°. “30° with the x-axis” is 30°. Make a sketch first.
:::

**In one breath:** The slope is the tan of the angle with the positive x-axis.

## Four faces of a line

*NCERT 9.2, Example 1*

<figure class="fig" id="faces">
<svg viewBox="0 0 340 124" role="img" aria-label="Four lines: rising, falling, flat and upright" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M10,41.6 L81.2,41.6" stroke-width="1.4" stroke-opacity="0.7"/><path d="M76.1,44.7 L81.2,41.6 L76.1,38.5" stroke-width="1.4" stroke-opacity="0.7"/><path d="M43.6,75.2 L43.6,4" stroke-width="1.4" stroke-opacity="0.7"/><path d="M46.7,9.1 L43.6,4 L40.5,9.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="79.2" y="34.6" font-size="12" text-anchor="end" fill="currentColor" stroke="none"></text><text x="36.6" y="14" font-size="12" text-anchor="end" fill="currentColor" stroke="none"></text><path d="M10,71.8 L77.2,11.4" class="u" stroke-width="2.8"/><text x="44" y="98" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">rises</text><text x="44" y="116" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">m &gt; 0</text><path d="M94,41.6 L165.2,41.6" stroke-width="1.4" stroke-opacity="0.7"/><path d="M160.1,44.7 L165.2,41.6 L160.1,38.5" stroke-width="1.4" stroke-opacity="0.7"/><path d="M127.6,75.2 L127.6,4" stroke-width="1.4" stroke-opacity="0.7"/><path d="M130.7,9.1 L127.6,4 L124.5,9.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="163.2" y="34.6" font-size="12" text-anchor="end" fill="currentColor" stroke="none"></text><text x="120.6" y="14" font-size="12" text-anchor="end" fill="currentColor" stroke="none"></text><path d="M94,11.4 L161.2,71.8" class="u" stroke-width="2.8"/><text x="128" y="98" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">falls</text><text x="128" y="116" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">m &lt; 0</text><path d="M178,41.6 L249.2,41.6" stroke-width="1.4" stroke-opacity="0.7"/><path d="M244.1,44.7 L249.2,41.6 L244.1,38.5" stroke-width="1.4" stroke-opacity="0.7"/><path d="M211.6,75.2 L211.6,4" stroke-width="1.4" stroke-opacity="0.7"/><path d="M214.7,9.1 L211.6,4 L208.5,9.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="247.2" y="34.6" font-size="12" text-anchor="end" fill="currentColor" stroke="none"></text><text x="204.6" y="14" font-size="12" text-anchor="end" fill="currentColor" stroke="none"></text><path d="M178,22.4 L245.2,22.4" class="u" stroke-width="2.8"/><text x="212" y="98" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">flat</text><text x="212" y="116" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">m = 0</text><path d="M262,41.6 L333.2,41.6" stroke-width="1.4" stroke-opacity="0.7"/><path d="M328.1,44.7 L333.2,41.6 L328.1,38.5" stroke-width="1.4" stroke-opacity="0.7"/><path d="M295.6,75.2 L295.6,4" stroke-width="1.4" stroke-opacity="0.7"/><path d="M298.7,9.1 L295.6,4 L292.5,9.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="331.2" y="34.6" font-size="12" text-anchor="end" fill="currentColor" stroke="none"></text><text x="288.6" y="14" font-size="12" text-anchor="end" fill="currentColor" stroke="none"></text><path d="M314.8,75.2 L314.8,8" class="u" stroke-width="2.8"/><text x="296" y="98" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">upright</text><text x="296" y="116" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">no slope</text></svg>
<figcaption>Read from left to right, as you read a line of text.</figcaption>
</figure>

Flat means no climb: ${m=0}.$ Upright means no run: you would divide by 0, so there is **no slope** at all. “Zero slope” and “[[undefined slope|undefined-slope]]” are two different lines.

```ng-explain
id: check-faces
prompt: Without a formula: what kind of line joins (4, −1) and (4, 6)? And (−2, 5) and (3, 5)? And (0, 7) and (2, 1)?
lines: 3
answer: Same x: upright, no slope. Same y: flat, slope 0. Third: y drops by 6 over 2 across, slope −3, falling.
```

**In one breath:** Up is plus, down is minus, flat is 0, upright has none.

## Three points on one line

*NCERT 9.1 · Exercise 9.2, Q 19*

<figure class="fig" id="coll">
<svg viewBox="0 0 340 240" role="img" aria-label="Two slope triangles, 1 over 2 and 2 over 4, on the same line through A, B and C" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M20,232 V8 M52,232 V8 M84,232 V8 M116,232 V8 M148,232 V8 M180,232 V8 M212,232 V8 M244,232 V8 M276,232 V8 M308,232 V8 M20,232 H327.2 M20,200 H327.2 M20,168 H327.2 M20,136 H327.2 M20,104 H327.2 M20,72 H327.2 M20,40 H327.2 M20,8 H327.2" stroke-width="0.7" stroke-opacity="0.16"/><path d="M20,200 L331.2,200" stroke-width="1.4" stroke-opacity="0.7"/><path d="M326.1,203.1 L331.2,200 L326.1,196.9" stroke-width="1.4" stroke-opacity="0.7"/><path d="M52,232 L52,4" stroke-width="1.4" stroke-opacity="0.7"/><path d="M55.1,9.1 L52,4 L48.9,9.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="329.2" y="193" font-size="12" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="45" y="14" font-size="12" text-anchor="end" fill="currentColor" stroke="none">y</text><path d="M84,168 L148,136" class="u" stroke-width="2.6"/><path d="M148,136 L276,72" class="u" stroke-width="2.6"/><path d="M84,168 L148,168" stroke-width="1.5"/><path d="M148,168 L148,136" stroke="#E0B400" stroke-width="3"/><path d="M148,136 L276,136" stroke-width="1.5"/><path d="M276,136 L276,72" stroke="#E0B400" stroke-width="3"/><circle cx="84" cy="168" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="80" y="159" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">A</text><circle cx="148" cy="136" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="144" y="127" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">B</text><circle cx="276" cy="72" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="272" y="63" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">C</text><text x="116" y="184" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">2</text><text x="155" y="157" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">1</text><text x="212" y="152" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">4</text><text x="283" y="109" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">2</text></svg>
<figcaption>½ and 2/4: the same slope, and B belongs to both pieces.</figcaption>
</figure>

If AB and BC have the same slope **and share the point B**, they lie on one line: A, B, C are [[collinear]].

:::skeleton Show that (−1, −2), (2, 4), (5, 10) are collinear (2 marks)
$$\begin{aligned}m_{AB}&=\frac{4+2}{2+1}=2\\m_{BC}&=\frac{10-4}{5-2}=2\quad[1]\end{aligned}$$
Equal slopes and the common point B: **collinear**. [1]
:::

```ng-explain
id: check-coll
prompt: For which k do (1, 2), (3, 5) and (7, k) lie on one line?
lines: 2
answer: Slope 3/2 from the first two. From (3, 5) go 4 across, so 6 up: k = 11.
```

**In one breath:** Same slope, one common point: one line.

## Parallel lines

*NCERT 9.2.2*

Parallel lines meet the x-axis at the same angle. So their slopes are equal. And equal slopes mean equal angles, so the lines are [[parallel]].

:::formula Parallel lines
$$m_1=m_2$$
for lines that are not upright; two upright lines are parallel as well
:::

**A [[parallelogram]] without lengths:** compare the slopes of opposite sides. For ${(0,0),\ (5,1),\ (7,4),\ (2,3)}$ they are ${\frac15,\ \frac32,\ \frac15,\ \frac32}.$ Two parallel pairs, done.

```ng-explain
id: check-parallel
prompt: Is the quadrilateral (1, 1), (6, 2), (8, 6), (3, 4) a parallelogram? Use slopes only.
lines: 3
answer: Slopes: 1/5, 2, 2/5, 3/2. Opposite sides differ, so no.
```

**In one breath:** Same slope, same direction.

## A quarter turn

*NCERT 9.2.2, Example 3*

```ng-steps
id: turn
title: Turn the slope triangle by 90°
svg:
<svg viewBox="0 0 340 222" role="img" aria-label="A slope triangle with run 4 and rise 2, turned by 90 degrees, becomes run minus 2 and rise 4" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><g data-step="1"><path d="M17,212 V8 M51,212 V8 M85,212 V8 M119,212 V8 M153,212 V8 M187,212 V8 M221,212 V8 M255,212 V8 M289,212 V8 M323,212 V8 M17,212 H323 M17,178 H323 M17,144 H323 M17,110 H323 M17,76 H323 M17,42 H323 M17,8 H323" stroke-width="0.7" stroke-opacity="0.16"/><path d="M153,178 L289,178 L289,110 Z" class="uf" fill-opacity="0.16" stroke="none"/><path d="M17,178 L327,178" stroke-width="1.4" stroke-opacity="0.7"/><path d="M321.9,181.1 L327,178 L321.9,174.9" stroke-width="1.4" stroke-opacity="0.7"/><path d="M153,212 L153,4" stroke-width="1.4" stroke-opacity="0.7"/><path d="M156.1,9.1 L153,4 L149.9,9.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="325" y="171" font-size="12" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="146" y="14" font-size="12" text-anchor="end" fill="currentColor" stroke="none">y</text><path d="M132.6,188.2 L316.2,96.4" class="u" stroke-width="2.6"/><path d="M153,178 L289,178" stroke-width="1.6"/><path d="M289,178 L289,110" stroke-width="2"/><text x="221" y="195" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">4</text><text x="296" y="148" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">2</text></g><g data-step="2"><path d="M153,178 L153,42 L85,42 Z" fill="#E0B400" fill-opacity="0.28" stroke="none"/><path d="M153,178 L153,42" stroke-width="1.6"/><path d="M153,42 L85,42" stroke-width="2"/><text x="160" y="107.2" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">4</text><text x="119" y="35" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">2</text><path d="M192.8,155 A46,46 0 0 0 135.8,135.3" stroke="#E0B400" stroke-width="2"/></g><g data-step="3"><path d="M168.3,208.6 L71.4,14.8" stroke="#E0B400" stroke-width="3"/><path d="M162.8,173.1 L157.9,163.2 L148.1,168.2" stroke-width="1.4"/></g><g data-step="4"><text x="265.2" y="72.6" font-size="13" text-anchor="middle" class="uf" stroke="none" font-weight="700">slope 2/4 = ½</text><text x="54.4" y="93" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">slope</text><text x="54.4" y="110" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">4/(−2) = −2</text></g></svg>
step: A line with run 4 and rise 2. Its slope is **½**.
step: Turn the triangle by 90° about its corner. Run and rise **change places**, and the new run points to the left.
step: The golden line stands at a right angle to the first.
step: Its slope is 4/(−2) = **−2**: ½ turned upside down, with the other sign.
```

:::formula Perpendicular lines
$$m_1m_2=-1,\qquad m_2=-\frac1{m_1}$$
neither line upright; a flat and an upright line are perpendicular too
:::

The same with angles:

$$\tan(\theta+90^\circ)=-\cot\theta=-\frac1{\tan\theta}$$

```ng-mnemonic
id: mn-flip
title: Slope of the perpendicular
trick: **Flip** it and **switch** it.
meaning: **Flip** the fraction, **switch** the sign: from 2/3 to −3/2.
prompt: A line has the slope 2/3. What is the slope of a perpendicular line, and how do you get it?
```

```ng-video
id: video-perp
title: Proof: perpendicular lines have negative reciprocal slope | High School Math | Khan Academy
youtube: https://www.youtube.com/watch?v=HyThzLRuqXo
channel: Khan Academy
note: Then draw the turned triangle for the slope 3/5 on squared paper.
```

```ng-draw
id: draw-turn
title: Draw the quarter turn
svg: ref: notes#turn
time: 4
```

```ng-explain
id: check-perp
prompt: Show without Pythagoras that (1, 1), (4, 3) and (2, 6) form a right-angled triangle. Where is the right angle?
lines: 3
answer: Slopes: 2/3 from (1, 1) to (4, 3), and 3/(−2) from (4, 3) to (2, 6). The product is −1, so the right angle is at (4, 3).
```

**In one breath:** Flip the fraction, switch the sign: perpendicular.

## The angle between two lines

*NCERT 9.2.3*

<figure class="fig" id="between">
<svg viewBox="0 0 340 236" role="img" aria-label="Two lines with slopes one third and 2 cross at 45 degrees; the angle between them is the difference of the inclinations" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M17,191.6 L327,191.6" stroke-width="1.4" stroke-opacity="0.7"/><path d="M321.9,194.7 L327,191.6 L321.9,188.5" stroke-width="1.4" stroke-opacity="0.7"/><path d="M51,225.6 L51,4" stroke-width="1.4" stroke-opacity="0.7"/><path d="M54.1,9.1 L51,4 L47.9,9.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="325" y="184.6" font-size="12" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="44" y="14" font-size="12" text-anchor="end" fill="currentColor" stroke="none">y</text><path d="M17,146.3 L323,44.3" class="u" stroke-width="2.4"/><path d="M119,225.6 L227.8,8" class="u" stroke-width="2.4"/><path d="M219.3,78.8 A34,34 0 0 0 202.2,59.2" stroke="#E0B400" stroke-width="2.4"/><text x="223" y="63.6" font-size="15" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">θ</text><path d="M156,191.6 A20,20 0 0 0 144.9,173.7" stroke-width="1.5"/><text x="158" y="182.6" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">α₂</text><text x="91.8" y="109.22" font-size="13" text-anchor="middle" class="uf" stroke="none" font-weight="700">m₁ = ⅓</text><text x="196" y="19.6" font-size="13" text-anchor="end" class="uf" stroke="none" font-weight="700">m₂ = 2</text><circle cx="187" cy="89.6" r="4" fill="currentColor" stroke="none" stroke-width="1"/><path d="M187,89.6 L268.6,89.6" stroke-width="1.3" stroke-dasharray="4 4"/><path d="M249,89.6 A62,62 0 0 0 245.8,70" stroke-width="1.5"/><text x="253" y="86.6" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">α₁</text></svg>
<figcaption>θ is the difference of the two inclinations.</figcaption>
</figure>

${\theta=\alpha_2-\alpha_1}{,}$ and Chapter 3 knows the tan of a difference:

:::formula Angle between two lines
$$\tan\theta=\left|\frac{m_2-m_1}{1+m_1m_2}\right|$$
gives the acute angle; the other one is ${180^\circ-\theta}$
:::

In the drawing: ${\dfrac{2-\frac13}{1+\frac23}=1}{,}$ so ${\theta=45^\circ}.$

The bottom tells more. If ${1+m_1m_2=0}{,}$ there is no tan: the angle is 90°. That is the rule ${m_1m_2=-1}$ again.

```ng-derive
id: derive-angle
title: Derive the angle formula
prompt: Two lines that are not upright have the slopes ${m_1}$ and ${m_2}.$ Derive the formula for the acute angle between them.
time: 6
check: ${m_1=\tan\alpha_1}$ and ${m_2=\tan\alpha_2}$ with the inclinations in a sketch | 1
check: ${\theta=\alpha_2-\alpha_1}$ | 1
check: ${\tan\theta=\dfrac{\tan\alpha_2-\tan\alpha_1}{1+\tan\alpha_1\tan\alpha_2}}$ | 1
check: ${m_1}$ and ${m_2}$ put in, with ${1+m_1m_2\ne0}$ | 1
check: Bars for the acute angle, the other angle is ${180^\circ-\theta}$ | 1
```

```ng-video
id: video-angle
title: Angle between two lines | Straight lines | Grade 11 | Math | Khan Academy
youtube: https://www.youtube.com/watch?v=Avi64_tyr0o
channel: Khan Academy India - English
note: Then find the angle between the slopes 3 and −2 on paper (45°).
```

```ng-explain
id: check-angle
prompt: Find the acute angle between lines with slopes √3 and 1/√3.
lines: 2
answer: (√3 − 1/√3)/(1 + 1) = (2/√3)/2 = 1/√3, so 30°. Check: 60° − 30°.
```

**In one breath:** Difference on top, one plus product below.

## Why two answers?

*NCERT Example 2 · Exercise 9.3, Q 11*

<figure class="fig" id="two45">
<svg viewBox="0 0 340 226" role="img" aria-label="A line with slope one third and two lines at 45 degrees to it, with slopes 2 and minus one half" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M17,144 L327,144" stroke-width="1.4" stroke-opacity="0.7"/><path d="M321.9,147.1 L327,144 L321.9,140.9" stroke-width="1.4" stroke-opacity="0.7"/><path d="M153,218.8 L153,4" stroke-width="1.4" stroke-opacity="0.7"/><path d="M156.1,9.1 L153,4 L149.9,9.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="325" y="137" font-size="12" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="146" y="14" font-size="12" text-anchor="end" fill="currentColor" stroke="none">y</text><path d="M17,189.3 L323,87.3" class="u" stroke-width="2.4"/><path d="M115.6,218.8 L221,8" stroke="#E0B400" stroke-width="2.4"/><path d="M17,76 L302.6,218.8" stroke="#E0B400" stroke-width="2.4"/><path d="M190.9,131.4 A40,40 0 0 0 170.9,108.2" stroke-width="1.6"/><path d="M195.9,165.5 A48,48 0 0 0 198.5,128.8" stroke-width="1.6"/><text x="189" y="110" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">45°</text><text x="207" y="161" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">45°</text><text x="319.6" y="79.6" font-size="13" text-anchor="end" class="uf" stroke="none" font-weight="700">slope ⅓</text><text x="219.6" y="23.6" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">slope 2</text><text x="19" y="62" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">slope −½</text></svg>
<figcaption>45° to one side and 45° to the other.</figcaption>
</figure>

“A line makes 45° with a line of slope ${\frac13}$” fits two lines. The bars tell you so: what stands inside is ${+1}$ **or** ${-1}.$

:::skeleton Slope ⅓, angle 45°: find the other slope (3 marks)
$$\left|\frac{m-\frac13}{1+\frac m3}\right|=\tan45^\circ=1\quad[1]$$
With ${+1}{:}$ ${m-\frac13=1+\frac m3}$ gives ${m=2}.$ [1]

With ${-1}{:}$ ${m-\frac13=-1-\frac m3}$ gives ${m=-\frac12}.$ [1]
:::

Test: ${2\cdot\left(-\frac12\right)=-1}.$ Two lines at 45° to the same line are perpendicular to each other.

```ng-explain
id: check-two
prompt: A line makes 45° with a line of slope 2. Find both slopes.
lines: 3
answer: (m − 2)/(1 + 2m) = 1 gives m = −3. With −1: m − 2 = −1 − 2m, so m = 1/3. The product is −1.
```

**In one breath:** An angle to a line opens on both sides: expect two slopes.

## On the line or off it?

*NCERT 9.3*

An [[equation]] of a line is a **test for points**. Put a point in: if it fits, the point is on the line; if not, it is off.

<figure class="fig" id="onoff">
<svg viewBox="0 0 340 256" role="img" aria-label="The line 3x + 4y = 24 with one point on it and one on each side" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M26,248 V8 M56,248 V8 M86,248 V8 M116,248 V8 M146,248 V8 M176,248 V8 M206,248 V8 M236,248 V8 M266,248 V8 M296,248 V8 M326,248 V8 M26,248 H326 M26,218 H326 M26,188 H326 M26,158 H326 M26,128 H326 M26,98 H326 M26,68 H326 M26,38 H326 M26,8 H326" stroke-width="0.7" stroke-opacity="0.16"/><path d="M26,218 L330,218" stroke-width="1.4" stroke-opacity="0.7"/><path d="M324.9,221.1 L330,218 L324.9,214.9" stroke-width="1.4" stroke-opacity="0.7"/><path d="M56,248 L56,4" stroke-width="1.4" stroke-opacity="0.7"/><path d="M59.1,9.1 L56,4 L52.9,9.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="328" y="211" font-size="12" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="49" y="14" font-size="12" text-anchor="end" fill="currentColor" stroke="none">y</text><path d="M176,215 L176,221"/><text x="176" y="234" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">4</text><path d="M296,215 L296,221"/><text x="296" y="234" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">8</text><path d="M53,128 L59,128"/><text x="50" y="132" font-size="12" text-anchor="end" fill="currentColor" stroke="none">3</text><path d="M26,15.5 L326,240.5" class="u" stroke-width="2.4"/><text x="64" y="35" font-size="12" text-anchor="start" fill="currentColor" stroke="none">6</text><circle cx="176" cy="128" r="4" fill="#E0B400" stroke="currentColor" stroke-width="1"/><text x="184" y="119" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">(4, 3): 12 + 12 = 24</text><circle cx="116" cy="158" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="106" y="178" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">(2, 2): 6 + 8 = 14</text><circle cx="236" cy="68" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="232" y="58" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">(6, 5): 38</text></svg>
<figcaption>The test 3x + 4y = 24. Below the line you get less than 24, above it more.</figcaption>
</figure>

So “find the equation” means: find the rule that all points of the line obey, and no other point.

```ng-explain
id: check-onoff
prompt: Which of (0, 6), (−4, 9), (5, 2) lie on 3x + 4y = 24? On which side is the remaining one?
lines: 2
answer: 24 yes, −12 + 36 = 24 yes, 15 + 8 = 23 no. It lies just below the line.
```

**In one breath:** The equation is the entry test for points.

## Flat and upright lines

*NCERT 9.3.1, Example 4*

<figure class="fig" id="flat">
<svg viewBox="0 0 340 240" role="img" aria-label="Through (−2, 3) run the flat line y = 3 and the upright line x = −2" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M26,232 V8 M58,232 V8 M90,232 V8 M122,232 V8 M154,232 V8 M186,232 V8 M218,232 V8 M250,232 V8 M282,232 V8 M314,232 V8 M26,232 H314 M26,200 H314 M26,168 H314 M26,136 H314 M26,104 H314 M26,72 H314 M26,40 H314 M26,8 H314" stroke-width="0.7" stroke-opacity="0.16"/><path d="M26,168 L318,168" stroke-width="1.4" stroke-opacity="0.7"/><path d="M312.9,171.1 L318,168 L312.9,164.9" stroke-width="1.4" stroke-opacity="0.7"/><path d="M154,232 L154,4" stroke-width="1.4" stroke-opacity="0.7"/><path d="M157.1,9.1 L154,4 L150.9,9.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="316" y="161" font-size="12" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="147" y="14" font-size="12" text-anchor="end" fill="currentColor" stroke="none">y</text><path d="M26,72 L314,72" stroke="#E0B400" stroke-width="2.4"/><path d="M90,232 L90,8" stroke="#E0B400" stroke-width="2.4"/><circle cx="90" cy="72" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="83" y="64" font-size="12.5" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">(−2, 3)</text><text x="307.6" y="64" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">y = 3</text><text x="83" y="212.8" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">x = −2</text></svg>
<figcaption>On the flat line y never changes, on the upright line x never changes.</figcaption>
</figure>

:::formula Lines along the axes
flat: ${y=\text{number}}$ · upright: ${x=\text{number}}$

x-axis: ${y=0}$ · y-axis: ${x=0}$
:::

:::tip Which equation has the x-axis?
It is ${y=0}{,}$ not ${x=0}{:}$ every point there has height 0.
:::

```ng-explain
id: check-flat
prompt: Write the equations of the two lines through (5, −4) along the axes. Which one has no slope?
lines: 2
answer: y = −4 (flat, slope 0) and x = 5 (upright, no slope).
```

**In one breath:** Flat fixes y, upright fixes x.

## One point and the slope

*NCERT 9.3.2, Example 5*

<figure class="fig" id="pslope">
<svg viewBox="0 0 340 234" role="img" aria-label="A fixed point, any other point of the line, and the slope triangle between them" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M16,194 L330,194" stroke-width="1.4" stroke-opacity="0.7"/><path d="M324.9,197.1 L330,194 L324.9,190.9" stroke-width="1.4" stroke-opacity="0.7"/><path d="M47,225 L47,4" stroke-width="1.4" stroke-opacity="0.7"/><path d="M50.1,9.1 L47,4 L43.9,9.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="328" y="187" font-size="12" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="40" y="14" font-size="12" text-anchor="end" fill="currentColor" stroke="none">y</text><path d="M16,194 L326,39" stroke="#E0B400" stroke-width="2.4"/><path d="M140,132 L264,132" stroke-width="1.8"/><path d="M264,132 L264,70" stroke-width="1.8"/><path d="M255,132 L255,123 L264,123" stroke-width="1.4"/><circle cx="140" cy="132" r="4" class="uf" stroke="none" stroke-width="1"/><text x="136" y="121" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">(x₀, y₀)</text><circle cx="264" cy="70" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="258" y="59" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">(x, y)</text><text x="202" y="149" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">x − x₀</text><text x="271" y="105" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">y − y₀</text></svg>
<figcaption>The slope triangle between the fixed point and any other point.</figcaption>
</figure>

Whatever point (x, y) of the line you take, the slope from the fixed point is m. Multiply by the run:

:::formula Point-slope form
$$y-y_0=m(x-x_0)$$
through ${(x_0,y_0)}$ with slope m
:::

This [[point-slope form|point-slope-form]] is the mother of all others. If you keep only one, keep this one.

:::skeleton Through (4, 3) with slope −¾ (2 marks)
$$y-3=-\tfrac34(x-4)\quad[1]$$
$$4y-12=-3x+12$$
$$\boxed{3x+4y=24}\quad[1]$$
:::

There is our old friend. We shall meet it in every form.

```ng-explain
id: check-pslope
prompt: Find the line through (−2, 5) with slope 3. Test it with your point.
lines: 2
answer: y − 5 = 3(x + 2), so y = 3x + 11. Test: 3 · (−2) + 11 = 5.
```

**In one breath:** Slope from the fixed point to any point stays m.

## Two points

*NCERT 9.3.3, Example 6 · Exercise 9.2, Q 7*

Two points give a slope, and then you know how to go on.

:::formula Two-point form
$$y-y_1=\frac{y_2-y_1}{x_2-x_1}(x-x_1)$$
:::

Through ${(-4,9)}$ and ${(4,3)}{:}$ slope ${\dfrac{3-9}{4+4}=-\dfrac34}{,}$ so ${y-3=-\dfrac34(x-4)}.$ The same line again.

:::tip Two checks for free
Put **both** points into your final equation. Ten seconds, and no slip survives.
:::

```ng-explain
id: check-two-point
prompt: Find the line through (1, −2) and (4, 7).
lines: 2
answer: Slope 9/3 = 3. y + 2 = 3(x − 1), so y = 3x − 5. Tests: 3 − 5 = −2 and 12 − 5 = 7.
```

**In one breath:** Two points: first the slope, then one of the points.

## Slope and starting height

*NCERT 9.3.4, Example 7 · Exercise 9.3, Q 1*

If the fixed point is ${(0,c)}$ on the y-axis, the form becomes shortest. c is the [[y-intercept]].

:::formula Slope-intercept form
$$y=mx+c$$
slope m, y-intercept c

If the x-intercept d is given: ${y=m(x-d)}$
:::

To read a slope, solve for y. ${3x+4y=24}$ becomes ${y=-\frac34x+6}{:}$ slope ${-\frac34}{,}$ start at height 6.

```ng-graph
id: mc-graph
title: Turn it with m, lift it with c
x: x axis | -6 | 6
y: y axis | -8 | 8
curve: your line | m*x+c
curve: y = x | x
slider: m | slope m | -4 | 4 | 0.25 | 1
slider: c | start c | -6 | 6 | 0.5 | 2
preset: parallel | m=1, c=4
preset: perpendicular | m=-1, c=0
preset: flat | m=0, c=3
note: Move m with c fixed: the line turns about one point. Which one? Move c with m fixed: it slides and stays parallel.
```

```ng-explain
id: check-mc
prompt: Find the slope and the y-intercept of 5x − 2y + 8 = 0.
lines: 2
answer: 2y = 5x + 8, so y = (5/2)x + 4: slope 5/2, y-intercept 4.
```

**In one breath:** m turns the line, c lifts it.

## Two intercepts

*NCERT 9.3.5, Example 8 · Exercise 9.2, Q 11, 12, 17, 18*

A line cuts the axes at ${(a,0)}$ and ${(0,b)}.$ Its equation can be read off at once:

:::formula Intercept form
$$\frac xa+\frac yb=1$$
a and b with their signs, neither is 0
:::

Why it works: ${(a,0)}$ gives ${1+0}{,}$ and ${(0,b)}$ gives ${0+1}.$ Both points pass the test.

Divide ${3x+4y=24}$ by 24: ${\dfrac x8+\dfrac y6=1}.$ Intercepts 8 and 6.

:::skeleton Intercepts add up to 9, through (2, 2) (4 marks)
$$\frac2a+\frac2{9-a}=1\quad[1]$$
$$18=a(9-a),\quad a^2-9a+18=0\quad[1]$$
${a=3}$ or ${a=6}$ [1]
$$\boxed{\tfrac x3+\tfrac y6=1,\ \ \tfrac x6+\tfrac y3=1}\quad[1]$$
:::

```ng-video
id: video-intercept
title: Equation of a line in intercept form | Straight lines | Grade 11 | Math | Khan Academy
youtube: https://www.youtube.com/watch?v=gIMAdOgn_ms
channel: Khan Academy India - English
note: Then write 2x − 5y = 20 in intercept form and sketch it in ten seconds.
```

:::tip Lines without this form
Lines through the origin and lines along the axes have no [[intercept form|intercept-form]]: an [[intercept]] is 0 or missing.
:::

```ng-explain
id: check-intercept
prompt: The point (3, 5) is the middle of the piece of a line between the axes. Find the line.
lines: 3
answer: The ends are (6, 0) and (0, 10), because the middle halves both. So x/6 + y/10 = 1, or 5x + 3y = 30.
```

**In one breath:** x over its intercept plus y over its intercept is 1.

## One line, five dresses

*NCERT 9.3.5 · Exercise 9.3, Q 1, 2*

```ng-figure
id: portrait
title: Portrait of 3x + 4y = 24
svg:
<svg viewBox="0 0 340 256" role="img" aria-label="The line 3x + 4y = 24 cuts a right triangle with sides 6, 8 and 10 from the axes; its height from the origin is 4.8" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M56,218 L296,218 L56,38 Z" class="uf" fill-opacity="0.14" stroke="none"/><path d="M26,218 L330,218" stroke-width="1.4" stroke-opacity="0.7"/><path d="M324.9,221.1 L330,218 L324.9,214.9" stroke-width="1.4" stroke-opacity="0.7"/><path d="M56,248 L56,4" stroke-width="1.4" stroke-opacity="0.7"/><path d="M59.1,9.1 L56,4 L52.9,9.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="328" y="211" font-size="12" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="49" y="14" font-size="12" text-anchor="end" fill="currentColor" stroke="none">y</text><path d="M26,15.5 L326,240.5" class="u" stroke-width="2.8"/><path d="M56,218 L142.4,102.8" stroke="#E0B400" stroke-width="3"/><path d="M137,110 L144.2,115.4 L149.6,108.2" stroke-width="1.4"/><text x="47" y="133" font-size="14" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">6</text><text x="176" y="236" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">8</text><text x="107" y="166" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">4.8</text><text x="196" y="133" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">10</text></svg>
caption: One line, and everything you can read from it.
part: 190, 156 | Slope −¾ | 3 down for 4 across; from y = −¾x + 6.
part: 56, 52 | y-intercept 6 | Put x = 0: 4y = 24.
part: 296, 232 | x-intercept 8 | Put y = 0: 3x = 24.
part: 79, 187 | Distance 4.8 | The height of the triangle: area ½ · 8 · 6 = 24 = ½ · 10 · h.
```

Every line can be written as ${Ax+By+C=0}$ with A and B not both 0. From this [[general form|general-form-of-a-line]] you get, for ${B\ne0}{,}$

$$m=-\frac AB,\qquad c=-\frac CB$$

Which dress for which party? Slope wanted: solve for y. Sketch wanted: two intercepts. Distance wanted: general form.

```ng-fill
id: dress-fill
title: The same line in five forms
cols: Form | 3x + 4y = 24
row: general | [[${3x+4y-24=0}$]]
row: slope and start | [[${y=-\frac34x+6}$]]
row: two intercepts | [[${\frac x8+\frac y6=1}$]]
row: point and slope | [[${y-3=-\frac34(x-4)}$]]
row: x-intercept and slope | [[${y=-\frac34(x-8)}$]]
```

```ng-draw
id: draw-portrait
title: Draw the portrait of a line
svg: ref: notes#portrait
time: 4
```

**In one breath:** The form changes, the line does not.

## Laws that are lines

*NCERT Exercise 9.2, Q 15, 16*

If equal steps of one quantity give equal steps of the other, the graph is a line, and **two measurements give the whole law**. Water freezes at 0 °C = 32 °F and boils at 100 °C = 212 °F.

<figure class="fig" id="temp">
<svg viewBox="0 0 340 216" role="img" aria-label="Fahrenheit against Celsius: a straight line through (0, 32) and (100, 212) that meets the line of equal numbers at (−40, −40)" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M53.9,150 L326.7,150" stroke-width="1.4" stroke-opacity="0.7"/><path d="M321.6,153.1 L326.7,150 L321.6,146.9" stroke-width="1.4" stroke-opacity="0.7"/><path d="M150,163.9 L150,17.8" stroke-width="1.4" stroke-opacity="0.7"/><path d="M153.1,22.9 L150,17.8 L146.9,22.9" stroke-width="1.4" stroke-opacity="0.7"/><text x="326.7" y="142" font-size="12.5" text-anchor="end" fill="currentColor" stroke="none">°C</text><text x="142" y="21.24" font-size="12.5" text-anchor="end" fill="currentColor" stroke="none">°F</text><path d="M63.2,189.9 L317.4,18.7" class="u" stroke-width="2.6"/><path d="M63.2,182.5 L243,115.2" stroke-width="1.5" stroke-dasharray="5 4" stroke-opacity="0.7"/><text x="247" y="119.2" font-size="12" text-anchor="start" fill="currentColor" stroke="none">same number</text><circle cx="150" cy="131.4" r="4.5" fill="currentColor" stroke="none"/><text x="142" y="125.44" font-size="12.5" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">(0, 32)</text><circle cx="305" cy="27" r="4.5" fill="currentColor" stroke="none"/><text x="295" y="25.04" font-size="12.5" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">(100, 212)</text><circle cx="88" cy="173.2" r="4.5" fill="#E0B400" stroke="currentColor" stroke-width="1"/><text x="98" y="185.2" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">(−40, −40)</text></svg>
<figcaption>Two known points fix the line. It crosses the dashed one at −40.</figcaption>
</figure>

Slope ${\dfrac{180}{100}=\dfrac95}{,}$ start 32:

$$F=\frac95\,C+32$$

Puzzle 5: put ${F=C}.$ Then ${-\frac45C=32}{,}$ so ${C=-40}.$

Here the slope has a meaning and a unit: 1.8 °F for each °C.

```ng-numerical
id: num-law
title: A law from two measurements
question: A spring is {{L}} cm long with a load of 2 kg and {{L+3*k}} cm with 5 kg. The length is a linear function of the load. How long is it with {{w}} kg?
var: L | 12 | 20 | 1
var: k | 1 | 3 | 0.5
var: w | 7 | 12 | 1
answer: L+k*(w-2)
unit: cm
dp: 1
tol: 1
step: Slope: {{3*k}} cm ÷ 3 kg = {{k}} cm per kg
step: From 2 kg to {{w}} kg are {{w-2}} steps
step: Length = {{L}} + {{k}} × {{w-2}} = **{{L+k*(w-2):1}} cm**
```

:::tip Do not run off the page
A line through measured points is a promise only between and near them. A spring with 500 kg on it no longer follows the law.
:::

**In one breath:** Equal steps, equal changes: two readings give the law.

## Parallel and perpendicular through a point

*NCERT Exercise 9.2, Q 9, 10, 14 · Exercise 9.3, Q 6, 7, 10*

You do not need the slope every time. Look at the letters A and B:

:::formula Quick partners of a line
to ${Ax+By+C=0}{:}$

parallel: ${Ax+By+k=0}$

perpendicular: ${Bx-Ay+k=0}$

the point gives k
:::

Through ${(7,7)}$ to the line ${3x+4y=24}{:}$

- **parallel:** ${3x+4y=21+28=49}$
- **perpendicular:** ${4x-3y=28-21=7}$

```ng-explain
id: check-partners
prompt: Find the lines through (1, −2), one parallel and one perpendicular to 2x − 5y + 3 = 0.
lines: 3
answer: Parallel: 2x − 5y = 2 + 10 = 12. Perpendicular: 5x + 2y = 5 − 4 = 1.
```

**In one breath:** Parallel keeps A and B; perpendicular swaps them and changes one sign.

## Lines inside a triangle

*NCERT Exercise 9.2, Q 8 · Exercise 9.3, Q 12, 16*

<figure class="fig" id="tri">
<svg viewBox="0 0 340 268" role="img" aria-label="Triangle with the altitude and the median from A and the perpendicular bisector of BC" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M110,38 L50,218 L290,158 Z" class="uf" fill-opacity="0.1" stroke="none"/><path d="M110,38 L50,218" class="u" stroke-width="2.2"/><path d="M50,218 L290,158" class="u" stroke-width="2.2"/><path d="M290,158 L110,38" class="u" stroke-width="2.2"/><path d="M110,38 L170,188" stroke-width="2"/><path d="M110,38 L148.8,193.3" stroke="#E0B400" stroke-width="2.8"/><path d="M157.6,191.1 L155.4,182.4 L146.6,184.6" stroke-width="1.4"/><path d="M185,248 L150.5,110" stroke-width="1.6" stroke-dasharray="5 4"/><circle cx="110" cy="38" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="118" y="32" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">A (2, 6)</text><circle cx="50" cy="218" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="41" y="220" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">B</text><circle cx="290" cy="158" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="288" y="176" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">C (8, 2)</text><circle cx="170" cy="188" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="178" y="204" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">M</text><text x="132" y="155" font-size="12" text-anchor="end" fill="currentColor" stroke="none">altitude</text><text x="138.6" y="92" font-size="12" text-anchor="start" fill="currentColor" stroke="none">median</text><text x="166.5" y="146" font-size="12" text-anchor="start" fill="currentColor" stroke="none">bisector</text></svg>
<figcaption>Three lines to one side: what each of them needs is different.</figcaption>
</figure>

Every task is “slope and point”. Only ask which:

```ng-fill
id: tri-fill
title: Slope and point for the side BC
cols: Line | Slope and point
row: median from A | [[through A and the middle of BC]]
row: altitude from A | [[perpendicular to BC, through A]]
row: bisector of BC | [[perpendicular to BC, through its middle]]
```

With ${A(2,6),\ B(0,0),\ C(8,2)}{:}$ BC has the slope ${\frac14}{,}$ and its middle is ${(4,1)}.$

- **[[Median|median-of-a-triangle]]:** slope ${\frac{1-6}{4-2}=-\frac52}{,}$ so ${5x+2y=22}.$
- **[[Altitude]]:** slope ${-4}{,}$ so ${4x+y=14}.$
- **[[Perpendicular bisector|perpendicular-bisector]]:** slope ${-4}$ through ${(4,1)}{,}$ so ${4x+y=17}.$

```ng-explain
id: check-tri
prompt: A triangle has the corners (0, 4), (2, 0), (6, 2). Find the altitude from (0, 4).
lines: 3
answer: The opposite side has slope 2/4 = 1/2, so the altitude has slope −2 and passes (0, 4): y = −2x + 4. It meets the side in (2, 0), so the right angle is at that corner.
```

**In one breath:** Name the slope, name the point, write the line.

## Where lines meet

*NCERT Miscellaneous Example 11 · Miscellaneous Exercise, Q 5, 8, 9*

The meeting point passes both tests. So solve both equations together.

<figure class="fig" id="meet">
<svg viewBox="0 0 340 240" role="img" aria-label="Two lines meet at (3, 4); the third line goes through the same point" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M26,232 V8 M58,232 V8 M90,232 V8 M122,232 V8 M154,232 V8 M186,232 V8 M218,232 V8 M250,232 V8 M282,232 V8 M314,232 V8 M26,232 H314 M26,200 H314 M26,168 H314 M26,136 H314 M26,104 H314 M26,72 H314 M26,40 H314 M26,8 H314" stroke-width="0.7" stroke-opacity="0.16"/><path d="M26,200 L318,200" stroke-width="1.4" stroke-opacity="0.7"/><path d="M312.9,203.1 L318,200 L312.9,196.9" stroke-width="1.4" stroke-opacity="0.7"/><path d="M58,232 L58,4" stroke-width="1.4" stroke-opacity="0.7"/><path d="M61.1,9.1 L58,4 L54.9,9.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="316" y="193" font-size="12" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="51" y="14" font-size="12" text-anchor="end" fill="currentColor" stroke="none">y</text><path d="M154,197 L154,203"/><text x="154" y="216" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3</text><path d="M55,72 L61,72"/><text x="52" y="76" font-size="12" text-anchor="end" fill="currentColor" stroke="none">4</text><path d="M74,232 L186,8" class="u" stroke-width="2.4"/><path d="M90,8 L314,232" class="u" stroke-width="2.4"/><path d="M26,114.7 L314,18.7" stroke="#E0B400" stroke-width="2.4"/><circle cx="154" cy="72" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="174" y="82" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">(3, 4)</text><text x="120.4" y="167.6" font-size="12.5" text-anchor="start" class="uf" stroke="none" font-weight="700">2x − y = 2</text><text x="244.2" y="153.2" font-size="12.5" text-anchor="start" class="uf" stroke="none" font-weight="700">x + y = 7</text><text x="310.8" y="46.8" font-size="12.5" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">third line</text></svg>
<figcaption>The third line is asked to pass through the meeting point of the first two.</figcaption>
</figure>

Three lines through one point are [[concurrent]].

:::skeleton For which k are three lines concurrent? (3 marks)
${2x-y=2}{,}$ ${x+y=7}{,}$ ${kx-3y+9=0}$

Add the first two: ${3x=9}{,}$ so ${x=3,\ y=4}.$ [1]

The third line must pass through ${(3,4)}{:}$ [1]
$$3k-12+9=0$$
$$\boxed{k=1}\quad[1]$$
:::

```ng-explain
id: check-meet
prompt: Find the line through the origin and the meeting point of x + 2y = 8 and 3x − y = 3.
lines: 3
answer: y = 3x − 3 in the first: 7x = 14, so x = 2, y = 3. The line is y = (3/2)x, or 3x − 2y = 0.
```

**In one breath:** Two lines give the point; the third must accept it.

## How far is the line?

*NCERT 9.4, Example 9 · Exercise 9.3, Q 3, 4*

The [[distance|distance-formula]] of a point from a line is the **shortest** way, and that is the perpendicular.

```ng-figure
id: foot
title: From P to the line and through it
svg:
<svg viewBox="0 0 340 296" role="img" aria-label="Point P (7, 7), its foot F (4, 3) on the line 3x + 4y = 24 and its mirror image (1, −1)" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M40,232 L324,232" stroke-width="1.4" stroke-opacity="0.7"/><path d="M318.9,235.1 L324,232 L318.9,228.9" stroke-width="1.4" stroke-opacity="0.7"/><path d="M68,288 L68,4" stroke-width="1.4" stroke-opacity="0.7"/><path d="M71.1,9.1 L68,4 L64.9,9.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="322" y="225" font-size="12" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="61" y="14" font-size="12" text-anchor="end" fill="currentColor" stroke="none">y</text><path d="M292,229 L292,235"/><text x="292" y="248" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">8</text><text x="76" y="61" font-size="12" text-anchor="start" fill="currentColor" stroke="none">6</text><path d="M40,43 L320,253" class="u" stroke-width="2.6"/><path d="M264,36 L180,148" stroke="#E0B400" stroke-width="3.2"/><path d="M180,148 L96,260" stroke-width="1.8" stroke-dasharray="5 4"/><path d="M186,140 L194,146 L188,154" stroke-width="1.4"/><circle cx="264" cy="36" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="273" y="40" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">P (7, 7)</text><circle cx="180" cy="148" r="4" fill="#E0B400" stroke="currentColor" stroke-width="1"/><text x="200" y="153" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">F (4, 3)</text><circle cx="96" cy="260" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="105" y="266" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">P′ (1, −1)</text><text x="215" y="92" font-size="15" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">5</text><text x="132" y="204" font-size="14" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">5</text></svg>
caption: The golden way is the distance. Just as far behind the line lies the mirror point.
part: 236, 96 | Distance 5 | Straight to the line, at a right angle.
part: 168, 188 | Foot F | The point of the line nearest to P.
part: 80, 268 | Mirror point P′ | F is the middle of P and P′.
```

:::formula Distance of a point from a line
$$d=\frac{|Ax_1+By_1+C|}{\sqrt{A^2+B^2}}$$
line ${Ax+By+C=0}{,}$ point ${(x_1,y_1)}$
:::

Puzzle 3: ${d=\dfrac{|21+28-24|}{\sqrt{9+16}}=\dfrac{25}5=5}.$

On top stands the test of the point. It is 0 on the line and grows as you walk away.

```ng-graph
id: way-graph
title: The way from P (7, 7) to each point of the road
x: x on the road | -2 | 10
y: way | 0 | 12
curve: way | sqrt((x-7)^2+(0.75*x+1)^2)
curve: the distance 5 | 5
note: The lowest place is at x = 4. There the way is 5 and meets the road at a right angle.
```

```ng-mnemonic
id: mn-distance
title: Distance from a line
trick: **Put in, take the size, divide by the root.**
meaning: **Put** the point into Ax + By + C, **take the size**, **divide** by the **root** of A² + B².
prompt: Which three steps give the distance of a point from a line?
```

```ng-numerical
id: num-distance
title: Distance from a line
question: How far is the point ({{p}}, {{q}}) from the line 3x + 4y + {{c}} = 0?
var: p | 1 | 9 | 1
var: q | 0 | 8 | 1
var: c | 1 | 12 | 1
answer: abs(3*p+4*q+c)/5
unit: units
dp: 1
tol: 1
step: Put in: 3 × {{p}} + 4 × {{q}} + {{c}} = {{3*p+4*q+c}}
step: Root of 9 + 16 is 5
step: {{3*p+4*q+c}} ÷ 5 = **{{abs(3*p+4*q+c)/5:1}}**
```

:::tip Everything to one side first
${3x+4y=24}$ has ${C=-24}{,}$ not 24.
:::

**In one breath:** Put the point in, take the size, divide by √(A² + B²).

## Why the formula is true

*NCERT 9.4, by a shorter road*

<figure class="fig" id="gap">
<svg viewBox="0 0 340 272" role="img" aria-label="From P straight down to the line the gap is 6 and a quarter; the perpendicular d makes the angle theta with it" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M40,232 L324,232" stroke-width="1.4" stroke-opacity="0.7"/><path d="M318.9,235.1 L324,232 L318.9,228.9" stroke-width="1.4" stroke-opacity="0.7"/><path d="M68,260 L68,4" stroke-width="1.4" stroke-opacity="0.7"/><path d="M71.1,9.1 L68,4 L64.9,9.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="322" y="225" font-size="12" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="61" y="14" font-size="12" text-anchor="end" fill="currentColor" stroke="none">y</text><path d="M264,229 L264,235"/><text x="264" y="248" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">7</text><path d="M40,43 L320,253" class="u" stroke-width="2.6"/><path d="M264,36 L264,211" stroke-width="2" stroke-dasharray="5 4"/><path d="M264,36 L180,148" stroke="#E0B400" stroke-width="3.2"/><path d="M186,140 L194,146 L188,154" stroke-width="1.4"/><circle cx="264" cy="36" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="273" y="40" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">P</text><circle cx="180" cy="148" r="4" fill="#E0B400" stroke="currentColor" stroke-width="1"/><text x="176" y="167" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">F</text><circle cx="264" cy="211" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="273" y="206" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">V</text><text x="271" y="120" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">gap 6¼</text><text x="215" y="92" font-size="15" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">d</text><path d="M264,66 A30,30 0 0 1 246,60" stroke-width="1.6"/><text x="254" y="82" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">θ</text></svg>
<figcaption>First straight down, then with the angle θ.</figcaption>
</figure>

Going **straight down** from P is easy. At ${x_1}$ the line has the height ${-\dfrac{Ax_1+C}B}{,}$ so the gap is

$$PV=\left|y_1+\frac{Ax_1+C}B\right|=\frac{|Ax_1+By_1+C|}{|B|}$$

The perpendicular is shorter: ${d=PV\cos\theta}.$ Here ${\theta}$ is the steepness of the line, ${\tan\theta=\dfrac{|A|}{|B|}}{,}$ so ${\cos\theta=\dfrac{|B|}{\sqrt{A^2+B^2}}}.$ In the product, ${|B|}$ cancels:

$$d=\frac{|Ax_1+By_1+C|}{\sqrt{A^2+B^2}}$$

With our numbers: gap ${\frac{25}4}{,}$ times ${\cos\theta=\frac45}{,}$ is 5.

The book takes the area of a triangle instead: see **Sheets**.

```ng-video
id: video-distance
title: Distance between a point and a line | Analytic geometry | Geometry | Khan Academy
youtube: https://www.youtube.com/watch?v=iATjsfAX8yc
channel: Khan Academy
note: It finds the foot first, the long way. Do the same for P (7, 7) and compare with 5.
```

```ng-explain
id: check-origin
prompt: Put the origin into the formula. What is the distance of the origin from Ax + By + C = 0, and from x/8 + y/6 = 1?
lines: 3
answer: |C|/√(A² + B²). The second line is 3x + 4y − 24 = 0, so 24/5 = 4.8, the height in the portrait.
```

**In one breath:** Straight down is easy; cos θ turns it into the shortest way.

## Foot and mirror point

*NCERT Miscellaneous Example 13 · Exercise 9.3, Q 13*

The [[foot|foot-of-the-perpendicular]] is where two lines meet: the given one and the perpendicular through P.

:::skeleton Find the mirror point of P (4 marks)
${P(7,7)}{,}$ line ${3x+4y=24}$

Perpendicular through P: ${4x-3y=7}$ [1]

Meeting point of both lines: ${F(4,3)}$ [1]

F is the middle of P and ${P'(h,k)}{:}$ [1]
$$\frac{7+h}2=4,\quad\frac{7+k}2=3$$
$$\boxed{P'(1,-1)}\quad[1]$$
:::

Test: ${3-4-24=-25}.$ The same size as for P, the other sign: the other side of the line.

```ng-explain
id: check-foot
prompt: Find the foot of the perpendicular from (5, 0) to x − 2y = 0, then the mirror point.
lines: 3
answer: Perpendicular: 2x + y = 10. With x = 2y: 5y = 10, so the foot is (4, 2). Mirror point: (8 − 5, 4 − 0) = (3, 4).
```

**In one breath:** Perpendicular, meeting point, and the same way again.

## The gap between parallel lines

*NCERT 9.4.1, Example 10 · Exercise 9.3, Q 5*

<figure class="fig" id="gapline">
<svg viewBox="0 0 340 256" role="img" aria-label="Two parallel lines and the gap d between them" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M26,218 L330,218" stroke-width="1.4" stroke-opacity="0.7"/><path d="M324.9,221.1 L330,218 L324.9,214.9" stroke-width="1.4" stroke-opacity="0.7"/><path d="M56,248 L56,4" stroke-width="1.4" stroke-opacity="0.7"/><path d="M59.1,9.1 L56,4 L52.9,9.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="328" y="211" font-size="12" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="49" y="14" font-size="12" text-anchor="end" fill="currentColor" stroke="none">y</text><path d="M176,215 L176,221"/><text x="176" y="234" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">4</text><path d="M296,215 L296,221"/><text x="296" y="234" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">8</text><text x="64" y="35" font-size="12" text-anchor="start" fill="currentColor" stroke="none">6</text><text x="64" y="125" font-size="12" text-anchor="start" fill="currentColor" stroke="none">3</text><path d="M26,15.5 L326,240.5" class="u" stroke-width="2.6"/><path d="M26,105.5 L216,248" class="u" stroke-width="2.6"/><path d="M99.2,160.4 L142.4,102.8" stroke="#E0B400" stroke-width="3.2"/><path d="M106.4,165.8 L111.8,158.6 L104.6,153.2" stroke-width="1.4"/><path d="M149.6,108.2 L144.2,115.4 L137,110" stroke-width="1.4"/><text x="113.8" y="131.6" font-size="15" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">d</text><text x="224" y="152" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">3x + 4y = 24</text><text x="64" y="209" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">3x + 4y = 12</text></svg>
<figcaption>Everywhere the same gap, so one perpendicular is enough.</figcaption>
</figure>

Take any point of one line and measure to the other. What is left is the difference of the two constants:

:::formula Distance between parallel lines
$$d=\frac{|C_1-C_2|}{\sqrt{A^2+B^2}}$$
A and B must be **the same** in both equations
:::

In the drawing: ${\dfrac{|24-12|}5=2.4}.$

:::tip Make the front numbers equal
For ${3x+4y=24}$ and ${6x+8y=10}$ first halve the second: ${3x+4y=5}.$ Then ${d=\frac{19}5}.$
:::

```ng-explain
id: check-gap
prompt: How far apart are 5x − 12y + 7 = 0 and 10x − 24y − 12 = 0?
lines: 2
answer: Halve the second: 5x − 12y − 6 = 0. Then |7 + 6|/13 = 1.
```

**In one breath:** Same A and B, then the difference over the root.

## Far along a direction

*NCERT Miscellaneous Example 12 · Miscellaneous Exercise, Q 14, 15*

<figure class="fig" id="along">
<svg viewBox="0 0 340 274" role="img" aria-label="From P (7, 1) in the direction of 135 degrees to Q (2, 6) on the line; the shortest way is the dashed perpendicular" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M26,236 L330,236" stroke-width="1.4" stroke-opacity="0.7"/><path d="M324.9,239.1 L330,236 L324.9,232.9" stroke-width="1.4" stroke-opacity="0.7"/><path d="M56,266 L56,4" stroke-width="1.4" stroke-opacity="0.7"/><path d="M59.1,9.1 L56,4 L52.9,9.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="328" y="229" font-size="12" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="49" y="14" font-size="12" text-anchor="end" fill="currentColor" stroke="none">y</text><path d="M266,233 L266,239"/><text x="266" y="252" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">7</text><path d="M53,56 L59,56"/><text x="50" y="60" font-size="12" text-anchor="end" fill="currentColor" stroke="none">6</text><path d="M26,236 L140,8" class="u" stroke-width="2.6"/><path d="M266,206 L116,56" stroke="#E0B400" stroke-width="3.2"/><circle cx="266" cy="206" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="266" y="194" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">P (7, 1)</text><circle cx="116" cy="56" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="126" y="52" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">Q (2, 6)</text><path d="M266,206 L86,116" stroke-width="1.6" stroke-dasharray="5 4"/><path d="M94,120 L98.1,112 L90,108" stroke-width="1.4"/><text x="206" y="130" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">5√2</text><text x="159" y="169" font-size="12" text-anchor="end" fill="currentColor" stroke="none">shortest</text></svg>
<figcaption>Not the shortest way, but the way you were told to go.</figcaption>
</figure>

“Measured along the line at 135°” is **not** the perpendicular. Walk in that direction until you meet the line, then measure.

From ${P(7,1)}$ with ${\tan135^\circ=-1}{:}$ ${x+y=8}.$ It meets ${2x-y+2=0}$ in ${Q(2,6)}.$

$$PQ=\sqrt{25+25}=5\sqrt2\approx7.07$$

The perpendicular would be only ${\dfrac{15}{\sqrt5}\approx6.71}.$

```ng-explain
id: check-along
prompt: How far is the line x + y = 9 from (1, 2), measured along a line of slope 2?
lines: 3
answer: Walk along y = 2x. It meets x + y = 9 in (3, 6). The way is √(4 + 16) = 2√5.
```

**In one breath:** A given direction: meeting point first, then distance.

## The shortest way by the river

*NCERT Miscellaneous Exercise, Q 21*

Puzzle 4. The house is at ${(1,2)}{,}$ the tent at ${(7,4)}{,}$ the river is the x-axis.

<figure class="fig" id="river">
<svg viewBox="0 0 340 288" role="img" aria-label="House at (1, 2), tent at (7, 4), river along the x-axis; the mirror point (1, −2) shows the shortest way through W (3, 0)" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="17" y="178" width="306" height="9" class="uf" fill-opacity="0.28" stroke="none"/><path d="M17,178 L323,178" class="u" stroke-width="2"/><path d="M71.4,110 L139.4,178" stroke="#E0B400" stroke-width="3.2"/><path d="M139.4,178 L275.4,42" stroke="#E0B400" stroke-width="3.2"/><path d="M71.4,246 L139.4,178" stroke-width="1.7" stroke-dasharray="5 4"/><path d="M71.4,110 L71.4,246" stroke-width="1.2" stroke-dasharray="3 4" stroke-opacity="0.6"/><path d="M71.4,110 L207.4,178" stroke-width="1.3" stroke-dasharray="2 4" stroke-opacity="0.7"/><path d="M207.4,178 L275.4,42" stroke-width="1.3" stroke-dasharray="2 4" stroke-opacity="0.7"/><circle cx="71.4" cy="110" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="67.4" y="99" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">house (1, 2)</text><circle cx="275.4" cy="42" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="275.4" y="31" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">tent (7, 4)</text><circle cx="71.4" cy="246" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="80.4" y="251" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">mirror point (1, −2)</text><circle cx="139.4" cy="178" r="4" fill="#E0B400" stroke="currentColor" stroke-width="1"/><text x="147.4" y="202" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">W (3, 0)</text><text x="319.6" y="202" font-size="12.5" text-anchor="end" fill="currentColor" stroke="none">river</text></svg>
<figcaption>Every way from the house is as long as the way from its mirror point.</figcaption>
</figure>

Mirror the house in the river: ${(1,-2)}.$ The way house, bank, tent is exactly as long as mirror point, bank, tent. And between two points nothing beats the **straight** line.

It has the slope ${\dfrac{4+2}{7-1}=1}{,}$ so ${y=x-3}.$ It meets the bank at ${x=3}.$ Drink at ${(3,0)}.$ The whole way is ${\sqrt{72}\approx8.49}.$

Light does the same at a mirror: it comes and goes at equal angles. The slopes here are ${-1}$ and ${+1}.$

```ng-explain
id: check-river
prompt: A ray of light starts at (0, 3), is reflected by the x-axis and passes (8, 1). Where does it hit the axis?
lines: 3
answer: Mirror point (0, −3). Slope to (8, 1) is 4/8 = 1/2, so y = x/2 − 3. For y = 0: x = 6, the point (6, 0).
```

**In one breath:** Fold the corner away with a mirror, then go straight.

## Paths that are lines

*NCERT Miscellaneous Example 16 · Miscellaneous Exercise, Q 19, 20*

A point moves and always keeps the **same distance** from two lines. What path does it draw?

<figure class="fig" id="equi">
<svg viewBox="0 0 340 238" role="img" aria-label="Two lines through the origin and the two golden lines of all points with equal distances from them" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M34.8,231.2 L320.4,17" class="u" stroke-width="2.4"/><path d="M18,152 L320.4,152" class="u" stroke-width="2.4"/><path d="M18,192.8 L320.4,92" stroke="#E0B400" stroke-width="2.6"/><path d="M92.4,8 L166.8,231.2" stroke="#E0B400" stroke-width="2.6"/><path d="M270,108.8 L270,152" stroke-width="1.6" stroke-dasharray="4 3"/><path d="M270,108.8 L244.1,74.2" stroke-width="1.6" stroke-dasharray="4 3"/><path d="M262,152 L262,144 L270,144" stroke-width="1.4"/><path d="M237.7,79 L242.5,85.4 L248.9,80.6" stroke-width="1.4"/><circle cx="270" cy="108.8" r="4" fill="currentColor" stroke="none" stroke-width="1"/><text x="279" y="122.8" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">P</text><text x="268" y="30.8" font-size="12.5" text-anchor="end" class="uf" stroke="none" font-weight="700">3x − 4y = 0</text><text x="23.6" y="145" font-size="12.5" text-anchor="start" class="uf" stroke="none" font-weight="700">y = 0</text></svg>
<figcaption>Two paths, because two lines have two pairs of angles.</figcaption>
</figure>

:::skeleton Equally far from two lines (3 marks)
The lines: ${y=0}$ and ${3x-4y=0}$

For ${P(x,y)}{:}$ ${\dfrac{|3x-4y|}5=|y|}$ [1]

${3x-4y=5y}$ or ${3x-4y=-5y}$ [1]
$$\boxed{x-3y=0\ \text{ or }\ 3x+y=0}\quad[1]$$
:::

These are the two bisectors of the angles. Their slopes ${\frac13}$ and ${-3}$ give ${-1}{:}$ they are perpendicular.

Between **parallel** lines there is one such path, halfway: for ${3x+4y=24}$ and ${3x+4y=12}$ it is ${3x+4y=18}.$

```ng-explain
id: check-paths
prompt: Which points are equally far from the two axes? Write the path as equations.
lines: 2
answer: |x| = |y|, so y = x or y = −x. Two perpendicular lines.
```

**In one breath:** Write the condition for (x, y); if it is of first degree, the path is a line.

## The line seen from the origin

*Not in the reprint; CBSE lists it as class work only*

<figure class="fig" id="normal">
<svg viewBox="0 0 340 274" role="img" aria-label="The perpendicular of length p from the origin makes the angle omega with the x-axis and meets the line" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M26,232 L318,232" stroke-width="1.4" stroke-opacity="0.7"/><path d="M312.9,235.1 L318,232 L312.9,228.9" stroke-width="1.4" stroke-opacity="0.7"/><path d="M58,264 L58,4" stroke-width="1.4" stroke-opacity="0.7"/><path d="M61.1,9.1 L58,4 L54.9,9.1" stroke-width="1.4" stroke-opacity="0.7"/><text x="316" y="225" font-size="12" text-anchor="end" fill="currentColor" stroke="none">x</text><text x="51" y="14" font-size="12" text-anchor="end" fill="currentColor" stroke="none"></text><text x="67" y="17.6" font-size="12" text-anchor="start" fill="currentColor" stroke="none">y</text><path d="M37.1,8 L251.9,264" class="u" stroke-width="2.6"/><path d="M58,232 L156.1,149.7" stroke="#E0B400" stroke-width="3.2"/><path d="M149.2,155.5 L154.9,162.4 L161.8,156.6" stroke-width="1.4"/><path d="M92,232 A34,34 0 0 0 84,210.1" stroke-width="1.6"/><text x="96" y="222" font-size="15" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">ω</text><text x="103.2" y="182.4" font-size="15" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">p</text><circle cx="156.1" cy="149.7" r="4" fill="currentColor" stroke="none" stroke-width="1"/></svg>
<figcaption>One length and one angle fix the line, even an upright one.</figcaption>
</figure>

Give the length p of the perpendicular from the origin and its angle ${\omega}{:}$

$$x\cos\omega+y\sin\omega=p$$

Divide ${3x+4y=24}$ by 5: ${\frac35x+\frac45y=4.8}.$ So ${p=4.8}{,}$ and ${\cos\omega=\frac35}$ gives about 53°.

This **normal form** is the distance formula in disguise: dividing by ${\sqrt{A^2+B^2}}$ makes the test show real distances. It returns for planes in space in Class 12.

```ng-explain
id: check-normal
prompt: A line is 5 units from the origin, and its perpendicular makes 30° with the positive x-axis. Write the line.
lines: 2
answer: x cos 30° + y sin 30° = 5, so √3x + y = 10.
```

**In one breath:** Divide by the root, and the constant becomes the distance.

## Which way in?

*NCERT, the whole chapter*

```ng-fill
id: way-fill
title: The question says … you start with …
cols: The question says | Your first line
row: a point and a slope | [[${y-y_0=m(x-x_0)}$]]
row: two points | [[slope first]]
row: both intercepts | [[${\frac xa+\frac yb=1}$]]
row: parallel to Ax + By + C = 0 | [[${Ax+By+k=0}$]]
row: perpendicular to it | [[${Bx-Ay+k=0}$]]
row: 45° with a line | [[tan formula, two answers]]
row: nearest, shortest, how far | [[${Ax+By+C=0}{,}$ put in]]
row: image, mirror, ray | [[perpendicular, middle point]]
row: three lines, one point | [[solve two, test the third]]
```

```ng-explain
id: check-way
prompt: The perpendicular from the origin meets a line at (2, −6). Which slope and which point do you have? Write the line.
lines: 2
answer: The perpendicular has slope −3, so the line has slope 1/3 and passes (2, −6): x − 3y = 20.
```

**In one breath:** Find out how steep and through which point; the rest is writing.

## Six answers

*Back to the first section*

1. **No.** 100 % is slope 1, only 45°.
2. **No.** Slope 2 rises at about 63.4°. No number gives 90°.
3. **5 units**, straight to the point (4, 3).
4. **At (3, 0)**, on the straight line from the mirror point.
5. **Yes**, at −40.
6. **The diagonal.** The pieces have slopes ${\frac38}$ and ${\frac25}.$ They only look like one line; a thin gap of area 1 hides between them (**Sheets**).

```ng-explain
id: six-final
prompt: Compare with your guesses. Which answer would you explain to a friend, and with which drawing?
lines: 2
answer: Good choices are puzzle 4 with the mirror point or puzzle 6 with the two slopes. Draw it without looking.
```

**In one breath:** How steep, and through which point?
