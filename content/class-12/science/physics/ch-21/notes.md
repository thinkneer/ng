# Practical · Prism: the angle of minimum deviation

A [[prism]] bends a ray twice, both times towards its base. How much it bends the ray in all depends on how you send the ray in, and there is one angle at which the bending is **least**. This page covers Experiment 5 of Section B in the 2026–27 list: find that least value from a graph. It needs only pins, paper and a protractor.

:::tip You need from earlier
- **Prism relations:** $r_1+r_2=A$ and $i+e=A+\delta$ (Ch 9).
- **[[Snell's law|snells-law]]:** $\sin i=n\sin r$ from air into glass (Ch 9).
- **Prism formula** for $n$ at minimum deviation (Ch 9).
- **Ray tracing with pins** through a glass slab (Class 10 Science).
:::

## Two bends, one deviation

**Aim.** To determine the [[angle of minimum deviation|minimum-deviation]] for a given prism by plotting a graph between the angle of incidence and the angle of deviation.

**Apparatus.** Drawing board, white paper, glass prism, four or more sharp pins, drawing pins or tape, scale, protractor, sharp pencil, graph paper.

```ng-figure
id: prism-pins
title: Pins P, Q, R and S around the prism
svg:
<svg viewBox="0 0 360 176" role="img" aria-label="Glass prism on paper with pins P and Q on the incident ray and R and S on the emergent ray; angle of deviation between them" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path stroke-width="2.2" d="M178,34L105,160.4L251,160.4Z"/><path class="u" d="M21.2,141L141.5,97.2"/><path class="uf" stroke="none" d="M93,114.9L84.1,121.9L81.6,115.2Z"/><path class="u" d="M141.5,97.2L214.3,96.9"/><path class="uf" stroke="none" d="M187.5,97L176.8,100.6L176.7,93.5Z"/><path class="u" d="M214.3,96.9L335.4,138.4"/><path class="uf" stroke="none" d="M286.6,121.7L275.2,121.6L277.5,114.8Z"/><path stroke-dasharray="5 4" d="M141.5,97.2L265.5,52.1"/><path stroke-dasharray="5 4" d="M214.3,96.9L177.3,84.2"/><path stroke-dasharray="5 4" stroke-opacity="0.55" d="M101.7,74.2L170.9,114.2"/><path stroke-dasharray="5 4" stroke-opacity="0.55" d="M254.1,73.9L184.9,113.9"/><path stroke="#E0B400" stroke-width="2.4" d="M209.2,72.6L209.7,73.9L210.1,75.3L210.5,76.7L210.8,78.1L211,79.6L211.1,81L211.3,82.4L211.3,83.9L211.3,85.3L211.2,86.8L211.1,88.2L210.9,89.6L210.6,91L210.3,92.5L209.9,93.8L209.5,95.2"/><text x="225.3" y="87.7" text-anchor="middle" fill="currentColor" stroke="none">δ</text><text x="107.6" y="98.3" text-anchor="middle" fill="currentColor" stroke="none">i</text><text x="248.1" y="97.6" text-anchor="middle" fill="currentColor" stroke="none">e</text><circle cx="43.8" cy="132.8" r="4" fill="#E0B400" stroke="none"/><text x="43.8" y="152.8" text-anchor="middle" fill="currentColor" stroke="none">P</text><circle cx="92.6" cy="115" r="4" fill="#E0B400" stroke="none"/><text x="92.6" y="135" text-anchor="middle" fill="currentColor" stroke="none">Q</text><circle cx="263.5" cy="113.8" r="4" fill="#E0B400" stroke="none"/><text x="263.5" y="133.8" text-anchor="middle" fill="currentColor" stroke="none">R</text><circle cx="312.7" cy="130.6" r="4" fill="#E0B400" stroke="none"/><text x="312.7" y="150.6" text-anchor="middle" fill="currentColor" stroke="none">S</text><text x="178" y="26" text-anchor="middle" fill="currentColor" stroke="none">A</text><text x="95" y="166.4" text-anchor="middle" fill="currentColor" stroke="none">B</text><text x="261" y="166.4" text-anchor="middle" fill="currentColor" stroke="none">C</text></svg>
caption: P and Q mark the ray going in, R and S the ray coming out. δ is the angle between the two lines where they cross.
part: 120, 126 | Incident ray PQ | Drawn first, at a chosen angle i to the normal.
part: 226, 126 | Emergent ray RS | Found by lining up R and S with the images of P and Q.
part: 178, 118 | Ray inside | Parallel to the base at minimum deviation.
part: 238, 60 | Angle δ | Between the incident ray produced forward and the emergent ray produced back.
```

```ng-draw
id: draw-prism-pins
title: Draw the ray diagram with its pins
svg: ref: notes#prism-pins
time: 5
```

The [[angle of deviation|angle-of-deviation]] $\delta$ is the angle through which the prism has turned the ray. Produce the incident ray forward and the emergent ray backward: they meet, and $\delta$ is the angle between them.

:::formula Angles of a prism
$$i+e=A+\delta$$

$i$ = incidence, $e$ = emergence, $A$ = angle of the prism. Use it to **check** every drawing.
:::

```ng-derive
id: derive-prism-angles
title: Show that i + e = A + δ
prompt: A ray enters one face of a prism at angle $i$, is refracted at $r_1$, meets the second face at $r_2$ and leaves at angle $e$. Show that $i+e=A+\delta$.
time: 5
check: The two normals and the two faces make a quadrilateral, so $r_1+r_2=A$ | 1
check: Deviation at the first face is $i-r_1$, at the second $e-r_2$, both towards the base | 1
check: $\delta=(i-r_1)+(e-r_2)$ | 1
check: So $\delta=i+e-A$, that is $i+e=A+\delta$ | 1
```

```ng-numerical
id: pr-check-row
title: Does the drawing agree?
question: In one drawing with a 60° prism, i = {{i}}° and e = {{e}}°. What deviation should the protractor show?
var: i | 40 | 55 | 1
var: e | 45 | 60 | 1
answer: i+e-60
unit: °
dp: 0
tol: 0.5
step: $\delta=i+e-A={{i}}^\circ+{{e}}^\circ-60^\circ=$ **{{i+e-60}}°**
```

**In one breath:** The prism turns the ray towards its base by δ, the angle between the incident ray produced forward and the emergent ray produced back, and i + e = A + δ.

## Procedure: let the pins line up

```ng-steps
id: pr-procedure
title: The prism experiment, step by step
step: Fix the paper. Draw a line XY and mark points O on it, about 8 to 10 cm apart, one for each reading.
step: At the first O draw the **normal** and a ray at $i=35^\circ$ to the normal.
step: Place the prism with one face along XY, O near the middle of the face. Draw its outline.
step: Fix pins **P and Q** upright on the ray, about 8 to 10 cm apart.
step: Look **through the other face**, eye at the level of the paper. Move until the images of P and Q stand **one behind the other**.
step: Fix **R and S** so that all four seem to be in **one line**.
step: Take out the pins and circle the holes. Join RS, produce both rays, and measure **δ** (and e).
step: Repeat at 40°, 45°, 50°, 55° and 60°, on a fresh outline each time.
```

Look at the **feet** of the pins, not their heads. A pin that leans a little has its head in the wrong place, but its foot is exactly where the ray passes.

```ng-explain
id: pr-why-35
prompt: The examiner asks: "Why did you not start at i = 10°?" Answer in three lines.
lines: 3
answer: At a small angle of incidence the ray meets the second face at a large angle, more than the critical angle of glass. It is then totally reflected inside and does not come out of that face. For a 60° glass prism this happens below about 30°, so we start at 35°.
```

**In one breath:** Draw i, stand P and Q on the ray, look through the other face, line R and S up with their images, join, measure δ; one fresh outline for each angle.

## Readings and graph

The numbers are **sample readings**, made up to show the working. The protractor reads to 1°, and half a degree is estimated.

**Sample readings** ($A=60^\circ$)

| i (degrees) | δ (degrees) |
|---|---|
| 35 | 44.0 |
| 40 | 40.5 |
| 45 | 39.5 |
| 50 | 39.0 |
| 55 | 39.5 |
| 60 | 40.5 |

```ng-figure
id: i-delta-graph
title: Graph of δ against i (sample readings)
svg:
<svg viewBox="0 0 350 280" role="img" aria-label="Graph of angle of deviation against angle of incidence: a U-shaped curve with its lowest point at 38.9 degrees" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M52,20L52,238L332,238"/><path fill="currentColor" stroke="none" d="M338,238L327.2,241.6L327.2,234.4Z"/><path fill="currentColor" stroke="none" d="M52,14L55.6,24.8L48.4,24.8Z"/><path d="M93,238L93,243"/><text x="93" y="257" text-anchor="middle" fill="currentColor" stroke="none">35</text><path d="M134,238L134,243"/><text x="134" y="257" text-anchor="middle" fill="currentColor" stroke="none">40</text><path d="M175,238L175,243"/><text x="175" y="257" text-anchor="middle" fill="currentColor" stroke="none">45</text><path d="M216,238L216,243"/><text x="216" y="257" text-anchor="middle" fill="currentColor" stroke="none">50</text><path d="M257,238L257,243"/><text x="257" y="257" text-anchor="middle" fill="currentColor" stroke="none">55</text><path d="M298,238L298,243"/><text x="298" y="257" text-anchor="middle" fill="currentColor" stroke="none">60</text><path d="M47,196L52,196"/><text x="42" y="200" text-anchor="end" fill="currentColor" stroke="none">38</text><path d="M47,154L52,154"/><text x="42" y="158" text-anchor="end" fill="currentColor" stroke="none">40</text><path d="M47,112L52,112"/><text x="42" y="116" text-anchor="end" fill="currentColor" stroke="none">42</text><path d="M47,70L52,70"/><text x="42" y="74" text-anchor="end" fill="currentColor" stroke="none">44</text><path class="u" stroke-width="2.2" d="M80.7,40.5L86.8,58.7L93,74.4L99.2,88.2L105.3,100.2L111.4,110.9L117.6,120.4L123.8,128.8L129.9,136.3L136.1,142.9L142.2,148.8L148.3,153.9L154.5,158.5L160.6,162.4L166.8,165.8L172.9,168.7L179.1,171L185.2,173L191.4,174.5L197.5,175.5L203.7,176.2L209.8,176.5L216,176.4L222.1,176L228.3,175.2L234.4,174.1L240.6,172.6L246.7,170.9L252.9,168.8L259,166.4L265.2,163.8L271.4,160.8L277.5,157.5L283.6,153.9L289.8,150.1L295.9,146L302.1,141.6L308.2,136.9L314.4,131.9L320.5,126.7"/><circle cx="93" cy="70" r="3.2" fill="currentColor" stroke="none"/><circle cx="134" cy="143.5" r="3.2" fill="currentColor" stroke="none"/><circle cx="175" cy="164.5" r="3.2" fill="currentColor" stroke="none"/><circle cx="216" cy="175" r="3.2" fill="currentColor" stroke="none"/><circle cx="257" cy="164.5" r="3.2" fill="currentColor" stroke="none"/><circle cx="298" cy="143.5" r="3.2" fill="currentColor" stroke="none"/><path stroke="#E0B400" stroke-width="2" stroke-dasharray="5 4" d="M52,176.5L281.6,176.5"/><text x="183.2" y="204.4" text-anchor="middle" fill="currentColor" stroke="none">δₘ: tangent at the lowest point</text><text x="190" y="275" text-anchor="middle" fill="currentColor" stroke="none">angle of incidence i (degrees)</text><text x="60" y="18" text-anchor="start" fill="currentColor" stroke="none">δ (degrees)</text></svg>
caption: A smooth curve, not a V. The tangent parallel to the i-axis at the lowest point gives δₘ, about 39°.
part: 132, 130 | Falling side | Steep: δ drops quickly as i grows from 35°.
part: 216, 146 | Lowest point | Flat: here i = e, and the ray inside is parallel to the base.
part: 296, 100 | Rising side | Less steep than the falling side.
```

```ng-draw
id: draw-i-delta
title: Plot the i–δ curve
svg: ref: notes#i-delta-graph
time: 7
```

Draw a **smooth free-hand curve** through the points. At its lowest point draw the [[tangent]] parallel to the $i$-axis and read $\delta_m$ where it cuts the $\delta$-axis. The bottom is flat, so take two or three extra readings between 45° and 55°.

:::tip The curve is not symmetric
The left side falls faster than the right side rises. Do not draw a perfect U, and never join the points with a scale.
:::

```ng-fill
id: pr-same-deviation
title: Two angles, one deviation (A = 60°)
cols: Reading | What it tells you
row: i = 40°, δ = 40.5° | [[e = 60.5°]]
row: i = 60°, δ = 40.5° | [[e = 40.5°: i and e have changed places]]
row: i = e | [[only once, at the lowest point]]
row: ray sent back along RS | [[same path, same δ]]
```

**In one breath:** δ falls, reaches a flat lowest value and rises again; the tangent at the lowest point, parallel to the i-axis, gives δₘ, where i = e.

## Result, and the refractive index as a bonus

**Result.** The angle of minimum deviation of the given prism is 39° *(sample readings)*. State it with the error of your protractor, for example 39° ± 1°.

At the lowest point the path is symmetric: $r_1=r_2=A/2$ and $i=(A+\delta_m)/2$. Snell's law then gives

:::formula Refractive index from the prism
$$n=\frac{\sin\frac{A+\delta_m}{2}}{\sin\frac A2}$$
:::

:::skeleton Worked calculation (sample readings)
**Given:** $A=60^\circ$, $\delta_m=39^\circ$

$$\begin{aligned}n&=\frac{\sin 49.5^\circ}{\sin 30^\circ}\\&=\frac{0.760}{0.500}\\&=\boxed{1.52}\end{aligned}$$
:::

```ng-graph
id: pr-index-graph
title: More deviation, larger n
x: δₘ (degrees) | 20 | 60
y: refractive index | 1.2 | 2
curve: n | sin((A+x)/2*pi/180)/sin(A/2*pi/180)
slider: A | $A$ (degrees) | 45 | 65 | 5 | 60
preset: 60° prism | A=60
preset: 45° prism | A=45
note: For the same δₘ, a narrower prism must be made of a denser glass. Find 39° on the 60° curve and read n.
```

```ng-numerical
id: pr-index
title: Refractive index from your δₘ
question: A 60° prism gives an angle of minimum deviation of {{d}}°. Find the refractive index of its glass.
var: d | 36 | 48 | 1
answer: sin((60+d)/2*pi/180)/sin(30*pi/180)
dp: 3
tol: 0.5
step: $n=\dfrac{\sin\frac{60^\circ+{{d}}^\circ}{2} }{\sin30^\circ}=\dfrac{\sin{{(60+d)/2}}^\circ}{0.5}$
step: $n=$ **{{sin((60+d)/2*pi/180)/sin(30*pi/180):3}}**
```

```ng-video
id: video-minimum-deviation
title: Minimum deviation in prism | Class 12 (India) | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=H23aQBhWVdg
channel: Khan Academy India - English
note: Stop when the curve appears. Sketch it from memory and mark where i = e.
```

<aside class="side-note"><b>Side note:</b> When the two eyes do not point the same way, an eye clinic uses prisms to measure the squint. A prism is held before one eye, and its strength is raised until the two eyes agree. The bend of the prism is then the size of the squint.</aside>

```ng-explain
id: pr-why-minimum
prompt: Why is the position of minimum deviation the best one for measuring the refractive index of a prism? Three lines.
lines: 3
answer: The graph is flat there, so a small slip in i hardly changes δ. The ray passes symmetrically, with r₁ = r₂ = A/2 and i = e, so the refractive index needs only A and δₘ and no angle inside the glass.
```

**In one breath:** At minimum deviation the path is symmetric, so n = sin((A + δₘ)/2)/sin(A/2); 60° and 39° give 1.52.

## Precautions and errors

1. Pins **upright** and thin; line up their **feet**.
2. P and Q, and R and S, at least 8 cm apart: a longer line fixes a direction better.
3. The **same angle A** of the prism for every reading.
4. Do not move the prism during one set.
5. Start at 35°; take extra readings near the lowest point.
6. Draw arrows on every ray.

**Sources of error.** The pins may be thick or leaning; the prism may slip off its outline; the protractor reads only to 1°; white light spreads into colours, so the images have coloured edges.

```ng-numerical
id: pr-pin-gap
title: Why pins far apart?
question: A pin is placed {{s:1}} mm to one side of the true ray. The other pin is {{L}} cm away. By what angle, in degrees, is the drawn ray wrong?
var: s | 0.5 | 1.5 | 0.5
var: L | 2 | 10 | 2
answer: s/(L*10)*180/pi
unit: °
dp: 2
tol: 3
step: Small angle: $\theta\approx\dfrac{ {{s:1}} }{ {{L*10}} }$ rad
step: $\theta=\dfrac{ {{s:1}} }{ {{L*10}} }\times57.3^\circ=$ **{{s/(L*10)*180/pi:2}}°**
```

```ng-mnemonic
id: pr-feet
title: What do you line up?
trick: **Feet, not heads**
meaning: A leaning pin has its head out of place, but its foot marks the ray.
prompt: Which part of the pins do you bring into one line in the prism experiment, and why?
```

```ng-mnemonic
id: pr-ie-ad
title: The check for every drawing
trick: **I E = A D** (**I**ncidence + **E**mergence = **A**ngle + **D**eviation)
meaning: $i+e=A+\delta$. If a row fails by more than 2°, draw it again.
prompt: Which relation checks a drawing in the prism experiment?
```

**In one breath:** Upright thin pins far apart, feet in line, same angle A, prism not moved, extra readings near the flat bottom, and i + e = A + δ as the check.
