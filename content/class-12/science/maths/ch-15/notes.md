# Activities · Mirror graphs and logs

Four activities, one trick. If a graph belongs to a [[function]], then its reflection in the line y = x belongs to the **[[inverse|inverse-function]]**. You will see it with sine, see it again with powers and logs, and then find a second secret of logs with nothing but a ruler. Keep a small flat mirror ready.

:::tip You need from earlier
- **[[Inverse trigonometric functions|inverse-trigonometric-function]] and the [[principal value|principal-value]]:** Ch 2.
- **Radians:** π/6 is about 0.52 and π/2 is about 1.57 (Class 11).
- **[[Logarithm]]:** log₂ 8 = 3 because 2³ = 8 (Ch 5).
- **Slope of a line:** Class 11.
:::

## Why a mirror at y = x swaps the numbers

A function sends $a$ to $b$. Its inverse sends $b$ back to $a$. So the point $(a, b)$ on one graph becomes $(b, a)$ on the other. All that is left to show is that swapping the two numbers **is** a [[reflection]] in the line $y=x$.

```ng-derive
id: mir-swap
title: Show that (b, a) is the mirror image of (a, b)
prompt: Take A(a, b) and B(b, a) with a ≠ b. Show that y = x is the perpendicular bisector of AB.
time: 5
check: Slope of AB = (a − b)/(b − a) = −1 | 1
check: Slope of y = x is 1, and (−1)(1) = −1, so AB is perpendicular to it | 1
check: Mid-point of AB is ((a + b)/2, (a + b)/2) | 1
check: Its two coordinates are equal, so it lies on y = x: the line bisects AB at 90° | 1
```

The line $y=x$ is the [[perpendicular bisector|perpendicular-bisector]] of the join. That is what a mirror line does.

:::tip Same scale on both axes
The mirror works only when 1 unit is the **same length** on both axes. With unequal scales the line y = x no longer stands at 45°, and the image will not fall on the inverse graph. If your class copied a drawing with unequal units, say in the file that the match is only rough.
:::

```ng-fill
id: mir-points
title: Swap and check
cols: Point | Its image in y = x
row: (1, 2) | [[(2, 1)]]
row: (4, 16) | [[(16, 4)]]
row: (−1, 0.5) | [[(0.5, −1)]]
row: (3, 3) | [[(3, 3): it is on the mirror]]
```

**In one breath:** Swapping the coordinates is reflecting in y = x, provided that both axes use the same unit.

## sin x turned into sin⁻¹x

**Aim (Activity 5).** To draw the graph of sin⁻¹x from the graph of sin x, using reflection in y = x.

**You need:** cardboard, graph paper, pencil, ruler, nails or pins, two wires or colours, a small mirror. Take 5 cm for 1 unit on **both** axes.

1. Plot sin x from −π/2 to π/2 with the table below and draw a smooth curve.
2. Draw the line y = x and the [[perpendiculars|perpendicular]] from your points to it.
3. Go the same distance beyond the line. Mark the images and join them.
4. Stand the mirror on y = x and look: the reflection of the first curve covers the second.

```ng-fill
id: mir-sin-table
title: Points for both curves
cols: x (rad) | sin x | Image point
row: 0 | 0 | [[(0, 0)]]
row: 0.52 (π/6) | 0.50 | [[(0.50, 0.52)]]
row: 0.79 (π/4) | 0.71 | [[(0.71, 0.79)]]
row: 1.05 (π/3) | 0.87 | [[(0.87, 1.05)]]
row: 1.57 (π/2) | 1.00 | [[(1.00, 1.57)]]
```

```ng-figure
id: mir-sin
title: One curve, one mirror, two functions
svg:
<svg viewBox="0 0 335 272" role="img" aria-label="Graph of sin x and its mirror image, sin inverse x, in the line y = x" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M14,135L290,135" stroke-width="1.1"/><path d="M284.5,132.6L290.0,135.0L284.5,137.4" stroke-width="1.1"/><path d="M150,258L150,10" stroke-width="1.1"/><path d="M147.6,15.5L150.0,10.0L152.4,15.5" stroke-width="1.1"/><path d="M43.2,203.0L48.5,202.8L53.9,202.2L59.2,201.1L64.5,199.7L69.9,197.8L75.2,195.6L80.6,193.0L85.9,190.0L91.3,186.7L96.6,183.1L101.9,179.2L107.3,175.0L112.6,170.5L118.0,165.9L123.3,161.0L128.6,156.0L134.0,150.9L139.3,145.6L144.7,140.3L150.0,135.0L155.3,129.7L160.7,124.4L166.0,119.1L171.4,114.0L176.7,109.0L182.0,104.1L187.4,99.5L192.7,95.0L198.1,90.8L203.4,86.9L208.7,83.3L214.1,80.0L219.4,77.0L224.8,74.4L230.1,72.2L235.5,70.3L240.8,68.9L246.1,67.8L251.5,67.2L256.8,67.0" class="u" stroke-width="2.4"/><path d="M82.0,241.8L82.2,236.5L82.8,231.1L83.9,225.8L85.3,220.5L87.2,215.1L89.4,209.8L92.0,204.4L95.0,199.1L98.3,193.7L101.9,188.4L105.8,183.1L110.0,177.7L114.5,172.4L119.1,167.0L124.0,161.7L129.0,156.4L134.1,151.0L139.4,145.7L144.7,140.3L150.0,135.0L155.3,129.7L160.6,124.3L165.9,119.0L171.0,113.6L176.0,108.3L180.9,103.0L185.5,97.6L190.0,92.3L194.2,86.9L198.1,81.6L201.7,76.3L205.0,70.9L208.0,65.6L210.6,60.2L212.8,54.9L214.7,49.5L216.1,44.2L217.2,38.9L217.8,33.5L218.0,28.2" stroke-width="2.6"/><path d="M33.04,252L267,18.04" stroke-dasharray="4 4" stroke-width="1.1"/><path d="M256.8,67L218,28.19" stroke="#E0B400" stroke-width="3"/><circle cx="256.8" cy="67" r="3.2" fill="currentColor" stroke="none"/><circle cx="218" cy="28.19" r="3.2" fill="currentColor" stroke="none"/><circle cx="43.19" cy="203" r="3.2" fill="currentColor" stroke="none"/><circle cx="82" cy="241.8" r="3.2" fill="currentColor" stroke="none"/><path d="M218,132L218,138"/><path d="M147,67L153,67"/><text x="218" y="152" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">1</text><text x="140" y="71" text-anchor="end" font-size="12.5" fill="currentColor" stroke="none">1</text><text x="266" y="72" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">sin x</text><text x="208" y="24" text-anchor="end" font-size="12.5" fill="currentColor" stroke="none">sin⁻¹x</text><text x="42" y="262" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">y = x</text><text x="300" y="139" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">X</text><text x="138" y="18" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">Y</text></svg>
caption: Same unit on both axes. The two curves touch the mirror line at the origin.
part: 48, 203 | sin x | Blue: domain −π/2 to π/2, range −1 to 1.
part: 82, 237 | sin⁻¹x | Its image: domain −1 to 1, range −π/2 to π/2.
part: 237, 47 | A point and its image | (π/2, 1) and (1, π/2): the join crosses the mirror at 90°.
```

```ng-draw
id: draw-mir-sin
title: Draw sin x and its image
svg: ref: notes#mir-sin
time: 6
```

Near the origin the curves almost lie on the line, because for small angles sin x ≈ x. Away from it sin x bends **below** the line, so its image bends **above**.

Why stop at π/2? Carry sin x on and it turns down again. The mirror image would then turn back and give two heights for one x. That is no function.

**In one breath:** Cut sine at ±π/2, swap each point, and the [[domain]] and the [[range]] change places.

## The needle and the sliding wire

**Aim (Activity 6).** To explore the principal value of sin⁻¹x using a [[unit circle|unit-circle]].

Draw a circle of [[radius]] 1 unit (10 cm is good). Pin a needle of the same length at the centre so that it can turn. Stretch a wire across, parallel to the x-axis, that you can slide up and down.

Set the needle at an angle θ and slide the wire to its tip. The height of the wire is **sin θ**, because the needle is 1 unit long. Now leave the wire there and turn the needle. Its tip meets the wire a second time.

```ng-figure
id: mir-needle
title: One height, two angles
svg:
<svg viewBox="0 0 350 256" role="img" aria-label="Unit circle with a needle at theta and at 180 degrees minus theta, both at the same height" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M36,130L270,130" stroke-width="1.1"/><path d="M264.5,127.6L270.0,130.0L264.5,132.4" stroke-width="1.1"/><path d="M150,246L150,14" stroke-width="1.1"/><path d="M147.6,19.5L150.0,14.0L152.4,19.5" stroke-width="1.1"/><circle cx="150" cy="130" r="90" stroke-width="1.3"/><path d="M150,40A90,90 0 0 1 150,220" class="u" stroke-width="5"/><path d="M40,78.38L254,78.38" stroke="#E0B400" stroke-width="2.6"/><path d="M150,130L223.7,78.38" stroke-width="2.6"/><path d="M150,130L76.28,78.38" stroke-width="2.2" stroke-dasharray="6 4"/><circle cx="223.7" cy="78.38" r="3.2" fill="currentColor" stroke="none"/><circle cx="76.28" cy="78.38" r="3.2" fill="currentColor" stroke="none"/><path d="M180,130A30,30 0 0 0 174.6,112.8"/><text x="190" y="124" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">θ</text><text x="262" y="82" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">same height</text><text x="158" y="34" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">90°</text><text x="158" y="236" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">−90°</text></svg>
caption: The solid and the dashed needle reach the same height. Only one of them is on the thick arc.
part: 224, 78 | Tip at θ | Height sin θ, on the thick arc.
part: 76, 78 | Tip at 180° − θ | The same height, but off the thick arc.
part: 224, 180 | The thick arc | From −90° to 90° each height is met exactly once.
```

```ng-draw
id: draw-mir-needle
title: Draw the needle at both angles
svg: ref: notes#mir-needle
time: 4
```

So "which angle has sine 0.5?" has two answers on the circle, and more if you keep turning. sin⁻¹ has to give **one**. We agree to accept only the tip on the right-hand arc, from −90° to 90°. That agreed interval is the [[principal value branch|principal-branch]].

:::formula Bringing an angle home
$$\sin^{-1}(\sin\theta)=180^\circ-\theta$$
$$\text{for }90^\circ\le\theta\le270^\circ$$

Same height, but now on the right-hand arc.
:::

```ng-numerical
id: mir-principal
title: Which angle does sin⁻¹ return?
question: The needle stands at {{t}}°. A calculator is given its height and asked for sin⁻¹. What angle, in degrees, does it show?
var: t | 100 | 260 | 10
answer: 180-t
unit: °
dp: 0
tol: 0.5
step: {{t}}° is not between −90° and 90°.
step: The same height is reached at $180^\circ-{{t}}^\circ=$ **{{180-t}}°**
```

For $\cos^{-1}$ turn the idea by a quarter: slide a **vertical** wire, and keep the upper half of the circle, 0° to 180°.

**In one breath:** The wire gives the height, the thick arc picks the one angle that is allowed.

## 2ˣ and log₂x in the mirror

**Aim (Activity 7).** To sketch y = aˣ and y = log<sub>a</sub>x and to see that they are mirror images in y = x.

Take a = 2. You do not need a second calculation: **turn the table round**.

```ng-fill
id: mir-exp-table
title: One table, two graphs
cols: x | 2ˣ | Point on y = log₂x
row: −2 | 0.25 | [[(0.25, −2)]]
row: −1 | 0.5 | [[(0.5, −1)]]
row: 0 | 1 | [[(1, 0)]]
row: 1 | 2 | [[(2, 1)]]
row: 2 | 4 | [[(4, 2)]]
```

```ng-figure
id: mir-exp
title: Powers and logs face to face
svg:
<svg viewBox="0 0 320 272" role="img" aria-label="Graphs of 2 to the power x and log base 2 of x, mirror images in y = x" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12,170L286,170" stroke-width="1.1"/><path d="M280.5,167.6L286.0,170.0L280.5,172.4" stroke-width="1.1"/><path d="M110,264L110,12" stroke-width="1.1"/><path d="M107.6,17.5L110.0,12.0L112.4,17.5" stroke-width="1.1"/><path d="M14.0,166.0L18.2,165.6L22.4,165.2L26.7,164.7L30.9,164.2L35.1,163.7L39.3,163.1L43.6,162.4L47.8,161.7L52.0,160.9L56.2,160.0L60.5,159.1L64.7,158.0L68.9,156.9L73.1,155.6L77.4,154.2L81.6,152.7L85.8,151.1L90.0,149.2L94.3,147.2L98.5,145.1L102.7,142.7L106.9,140.1L111.2,137.2L115.4,134.0L119.6,130.6L123.8,126.8L128.0,122.7L132.3,118.2L136.5,113.2L140.7,107.8L144.9,101.8L149.2,95.3L153.4,88.1L157.6,80.2L161.8,71.6L166.1,62.2L170.3,51.9L174.5,40.6L178.7,28.2L183.0,14.6" class="u" stroke-width="2.4"/><path d="M114.0,266.0L114.4,261.8L114.8,257.5L115.3,253.3L115.8,249.0L116.3,244.8L116.9,240.6L117.6,236.3L118.3,232.1L119.1,227.8L120.0,223.6L121.0,219.4L122.0,215.1L123.2,210.9L124.5,206.6L125.9,202.4L127.4,198.2L129.1,193.9L130.9,189.7L132.9,185.4L135.1,181.2L137.5,177.0L140.2,172.7L143.1,168.5L146.3,164.2L149.7,160.0L153.6,155.8L157.8,151.5L162.3,147.3L167.4,143.0L172.9,138.8L179.0,134.6L185.6,130.3L192.9,126.1L200.8,121.8L209.6,117.6L219.1,113.4L229.6,109.1L241.1,104.9L253.8,100.6L267.6,96.4" stroke-width="2.6"/><path d="M23.6,256.4L254,26" stroke-dasharray="4 4" stroke-width="1.1"/><path d="M142,106L174,138" stroke="#E0B400" stroke-width="3"/><path d="M174,42L238,106" stroke="#E0B400" stroke-width="3"/><circle cx="142" cy="106" r="3.2" fill="currentColor" stroke="none"/><circle cx="174" cy="138" r="3.2" fill="currentColor" stroke="none"/><circle cx="174" cy="42" r="3.2" fill="currentColor" stroke="none"/><circle cx="238" cy="106" r="3.2" fill="currentColor" stroke="none"/><text x="168" y="26" text-anchor="end" font-size="12.5" fill="currentColor" stroke="none">y = 2ˣ</text><text x="246" y="122" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">y = log₂x</text><text x="262" y="26" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">y = x</text><text x="296" y="174" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">X</text><text x="122" y="16" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">Y</text></svg>
caption: Gold joins (1, 2) to (2, 1) and (2, 4) to (4, 2). Both cross the mirror at right angles.
part: 110, 138 | Cuts the y-axis at 1 | 2⁰ = 1, so the curve always passes here.
part: 142, 170 | Cuts the x-axis at 1 | log₂ 1 = 0: the image of the point (0, 1).
part: 206, 74 | On the mirror | The mid-point of (2, 4) and (4, 2) is (3, 3).
```

```ng-draw
id: draw-mir-exp
title: Draw both curves and the mirror
svg: ref: notes#mir-exp
time: 6
```

The curve of 2ˣ comes closer and closer to the x-axis but never meets it. In the mirror, log₂x does the same with the y-axis. So log x has **no value** at 0 or for negative x.

Does the picture depend on a? Slide and see. Near 1.4 something surprising happens on the mirror line.

```ng-graph
id: mir-base-graph
title: Change the base
x: x value | 0.1 | 5
y: height y | -1 | 5
curve: y = aˣ | min(6, a^x)
curve: y = log x, base a | max(-2, ln(x)/ln(a))
curve: mirror y = x | x
slider: a | base a | 1.4 | 3 | 0.05 | 2
preset: a = 2 | a=2
preset: a = 1.4 | a=1.4
note: For a = 2 the curves stay apart. Near a = 1.4 they meet, and they meet on the mirror line. For $a=\sqrt2$ the meeting points are (2, 2) and (4, 4).
```

```ng-explain
id: mir-meet
prompt: The curve y = aˣ meets the line y = x at some point. Why must the log graph pass through the same point?
lines: 2
answer: A point on the line y = x is its own mirror image, so if it lies on one graph it must lie on the reflected graph too.
```

**In one breath:** Turn the table of aˣ round and you have the table of the log, so the graphs are mirror images.

## Two logs, one constant

**Aim (Activity 8).** To find the relation between the [[common logarithm|common-logarithm]] (base 10) and the [[natural logarithm|natural-logarithm]] (base e) of a number.

Draw y = log₁₀x and y′ = logₑx on the same graph paper, with the same axes. (Here y′ is only a second height, not a derivative.) Draw a vertical line at some x. Measure both heights and divide.

```ng-figure
id: mir-logs
title: One vertical cut, two heights
svg:
<svg viewBox="0 0 350 222" role="img" aria-label="Graphs of ln x and log base 10 of x with one vertical cut at x = 5" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M20,160L312,160" stroke-width="1.1"/><path d="M306.5,157.6L312.0,160.0L306.5,162.4" stroke-width="1.1"/><path d="M40,214L40,10" stroke-width="1.1"/><path d="M37.6,15.5L40.0,10.0L42.4,15.5" stroke-width="1.1"/><path d="M50.9,212.1L55.1,192.7L59.2,178.1L63.4,166.4L67.5,156.6L71.7,148.2L75.8,140.8L80.0,134.2L84.1,128.3L88.3,122.9L92.4,117.9L96.6,113.3L100.7,109.1L104.9,105.1L109.0,101.4L113.2,97.9L117.3,94.6L121.5,91.5L125.6,88.5L129.8,85.6L133.9,82.9L138.1,80.3L142.2,77.8L146.4,75.5L150.6,73.2L154.7,70.9L158.9,68.8L163.0,66.8L167.2,64.8L171.3,62.8L175.5,61.0L179.6,59.2L183.8,57.4L187.9,55.7L192.1,54.0L196.2,52.4L200.4,50.8L204.5,49.3L208.7,47.8L212.8,46.4L217.0,44.9L221.1,43.5L225.3,42.2L229.4,40.8L233.6,39.5L237.7,38.3L241.9,37.0L246.0,35.8L250.2,34.6L254.3,33.4L258.5,32.3L262.6,31.2L266.8,30.0L270.9,29.0L275.1,27.9L279.2,26.8L283.4,25.8L287.5,24.8L291.7,23.8L295.8,22.8L300.0,21.8" class="u" stroke-width="2.4"/><path d="M45.2,201.9L49.4,186.4L53.7,176.7L57.9,169.7L62.2,164.1L66.4,159.6L70.7,155.7L74.9,152.3L79.2,149.3L83.4,146.6L87.7,144.2L91.9,142.0L96.2,139.9L100.4,138.0L104.7,136.3L108.9,134.6L113.1,133.0L117.4,131.6L121.6,130.2L125.9,128.9L130.1,127.6L134.4,126.4L138.6,125.3L142.9,124.2L147.1,123.1L151.4,122.1L155.6,121.1L159.9,120.2L164.1,119.3L168.4,118.4L172.6,117.5L176.8,116.7L181.1,115.9L185.3,115.2L189.6,114.4L193.8,113.7L198.1,113.0L202.3,112.3L206.6,111.6L210.8,110.9L215.1,110.3L219.3,109.7L223.6,109.1L227.8,108.5L232.1,107.9L236.3,107.3L240.5,106.8L244.8,106.2L249.0,105.7L253.3,105.2L257.5,104.6L261.8,104.1L266.0,103.6L270.3,103.2L274.5,102.7L278.8,102.2L283.0,101.8L287.3,101.3L291.5,100.9L295.8,100.4L300.0,100.0" stroke-width="2.6"/><path d="M170,160L170,63.43" stroke="#E0B400" stroke-width="3"/><circle cx="170" cy="63.43" r="3.2" fill="currentColor" stroke="none"/><circle cx="170" cy="118.1" r="3.2" fill="currentColor" stroke="none"/><circle cx="66" cy="160" r="3.2" fill="currentColor" stroke="none"/><text x="170" y="176" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">5</text><text x="66" y="176" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">1</text><text x="306" y="24" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">ln x</text><text x="306" y="98" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">log₁₀x</text><text x="326" y="164" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">x</text></svg>
caption: At every x the lower height is the same fraction of the upper one.
part: 66, 160 | The common point | Both are 0 at x = 1, so do not divide here.
part: 170, 118 | log₁₀ 5 | About 0.70.
part: 170, 63 | ln 5 | About 1.61.
```

```ng-draw
id: draw-mir-logs
title: Draw both logs with one cut
svg: ref: notes#mir-logs
time: 5
```

*Sample readings, as a ruler gives them:*

```ng-fill
id: mir-ratio-table
title: Divide the heights
cols: x | log₁₀x and ln x | Ratio
row: 2 | 0.30 and 0.69 | [[0.435]]
row: 3 | 0.48 and 1.10 | [[0.436]]
row: 5 | 0.70 and 1.61 | [[0.435]]
row: 8 | 0.90 and 2.08 | [[0.433]]
```

The heights change, the ratio does not. The small scatter comes from the ruler. Now find the reason.

```ng-derive
id: mir-change-base
title: Where 0.434 comes from
prompt: Let y = log₁₀x. Show that log₁₀x is a constant times ln x, and find the constant to three places.
time: 4
check: y = log₁₀x means x = 10^y | 1
check: Take ln of both sides: ln x = y ln 10 | 1
check: So log₁₀x = ln x / ln 10 | 1
check: 1/ln 10 = 1/2.303 = 0.434 | 1
```

:::formula Change of base
$$\log_{10}x=\frac{\ln x}{\ln 10}\approx0.434\ln x$$

The same step works for any base: this is the [[change of base|change-of-base]] rule.
:::

```ng-numerical
id: mir-log-convert
title: From ln to log₁₀
question: A table gives ln x = {{p:2}}. Without finding x, what is log₁₀x?
var: p | 1.20 | 4.80 | 0.30
answer: p/ln(10)
dp: 3
tol: 1
step: $\log_{10}x=\dfrac{\ln x}{\ln10}=\dfrac{ {{p:2}} }{2.303}$
step: $=$ **{{p/ln(10):3}}**
```

You use this in chemistry without noticing: the 2.303 in rate equations and in the Nernst equation is ln 10.

```ng-mnemonic
id: mir-ulta
title: Function to inverse
trick: **Ulta table, ulta graph**
meaning: Turn the table round (swap the columns) and the graph turns over in y = x.
prompt: How do you get the graph of an inverse from the table of the function?
```

```ng-mnemonic
id: mir-434
title: Which way: multiply or divide?
trick: **log₁₀ is the chhota one**
meaning: For x above 1 the graph of log₁₀ is lower. So log₁₀x is the smaller number: multiply ln x by 0.434, or divide it by 2.303.
prompt: Is log₁₀x equal to 2.303 ln x or ln x ÷ 2.303?
```

```ng-video
id: video-inverse-graph
title: Reading inverse values from a graph
youtube: https://www.youtube.com/watch?v=nEWYKpTCX-U
channel: Khan Academy
note: Then read three values of sin⁻¹x from your own graph of sin x, without the second curve.
```

**In one breath:** ln x and log₁₀x differ only by a [[constant]] factor, 1/ln 10 ≈ 0.434.
