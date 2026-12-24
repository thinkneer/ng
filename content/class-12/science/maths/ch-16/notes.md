# Activities · Limits, slopes and turning points

Calculus begins with one question: what happens **very close** to a point? Five activities answer it with a calculator, a curve and a straight piece of wire. The wire is the hero. Laid along a curve it becomes the [[tangent]], and its tilt is the [[derivative]].

:::tip You need from earlier
- **[[Limit]] and [[continuity]]:** Ch 5.
- **Derivative as the [[slope]] of the tangent, tan of the angle with the x-axis:** Class 11.
- **[[Increasing|increasing-function]], [[decreasing|decreasing-function]], [[local maximum|local-maximum]]:** Ch 6.
- **tan of an [[obtuse angle|obtuse-angle]] is negative:** Class 11.
:::

## A limit found with a calculator

**Aim (Activity 9).** To find the limit of f(x) at x = c, and to check whether f is continuous there.

**You need:** paper, pencil, calculator. Take this [[function]], or one that your teacher gives:

$$f(x)=\frac{x^2-9}{x-3}\ (x\ne3)$$
$$f(3)=4$$

You cannot put x = 3 in the formula: it gives 0/0. So walk towards 3 from both sides.

```ng-fill
id: tp-limit-table
title: Walk towards 3
cols: Step h | f(3 − h) | f(3 + h)
row: 0.1 | 5.9 | [[6.1]]
row: 0.01 | [[5.99]] | 6.01
row: 0.001 | 5.999 | [[6.001]]
row: towards 0 | [[6]] | [[6]]
```

Both sides agree on 6, so the limit is 6. But the value of the function at 3 is 4. **Limit and value are different, so f is not continuous at 3.**

```ng-figure
id: tp-hole
title: A line with a hole
svg:
<svg viewBox="0 0 270 232" role="img" aria-label="The line y = x + 3 with a hole at x = 3 and a separate dot at height 4" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M30,204L254,204" stroke-width="1.1"/><path d="M248.5,201.6L254.0,204.0L248.5,206.4" stroke-width="1.1"/><path d="M44,214L44,12" stroke-width="1.1"/><path d="M41.6,17.5L44.0,12.0L46.4,17.5" stroke-width="1.1"/><path d="M33.2,150L147.7,86.4" class="u" stroke-width="2.4"/><path d="M156.3,81.6L245.6,32" class="u" stroke-width="2.4"/><circle cx="152" cy="84" r="4.5"/><circle cx="152" cy="124" r="4.2" fill="#E0B400" stroke="currentColor" stroke-width="1.2"/><path d="M152,90L152,204" stroke-dasharray="4 4" stroke-width="1.1"/><path d="M44,84L146.6,84" stroke-dasharray="4 4" stroke-width="1.1"/><path d="M44,124L146.6,124" stroke-dasharray="4 4" stroke-width="1.1"/><text x="152" y="222" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">3</text><text x="36" y="88" text-anchor="end" font-size="12.5" fill="currentColor" stroke="none">6</text><text x="36" y="128" text-anchor="end" font-size="12.5" fill="currentColor" stroke="none">4</text><text x="262" y="208" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">x</text></svg>
caption: Everywhere except at 3 the graph is the line y = x + 3. The gold dot is the value that was given at 3.
part: 80, 124 | The line | For x ≠ 3 the formula becomes x + 3.
part: 174, 88 | The hole | Height 6: the limit lives here.
part: 176, 126 | The value | f(3) = 4, away from the line.
```

```ng-draw
id: draw-tp-hole
title: Draw the hole and the dot
svg: ref: notes#tp-hole
time: 4
```

The reason is one line of algebra: $x^2-9=(x-3)(x+3)$, so away from 3 the function is just $x+3$. Move the dot up to 6 and the function becomes continuous. The hole can be filled, so this is a [[removable discontinuity|removable-discontinuity]].

```ng-numerical
id: tp-fill-hole
title: Fill the hole
question: f(x) = (x² − {{c^2}})/(x − {{c}}) for x ≠ {{c}}, and f({{c}}) = k. Which k makes f continuous?
var: c | 2 | 12 | 1
answer: 2*c
dp: 0
tol: 0.1
step: For x ≠ {{c}}, f(x) = x + {{c}}.
step: Limit = {{c}} + {{c}}, so k = **{{2*c}}**
```

```ng-video
id: video-limit-table
title: Finding a limit from a table
youtube: https://www.youtube.com/watch?v=1tn0vd2835k
channel: Khan Academy
note: Then make the table for your own function with a different c.
```

**In one breath:** Come from both sides, see where the values are heading, and only then compare with the value at the point.

## Small step, small rise

**Aim (Activity 10).** To verify that for a continuous function Δy = f(x₀ + Δx) − f(x₀) becomes as small as we like when Δx is small enough.

Draw y = x² on graph paper, large. Mark P where x₀ = 1. Go 1 unit to the right, then up to the curve, and measure the rise Δy. Repeat with half the step, and half again.

```ng-figure
id: tp-steps
title: Steps that shrink
svg:
<svg viewBox="0 0 290 226" role="img" aria-label="Curve with three shrinking right-hand steps from the point P" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M24,200L268,200" stroke-width="1.1"/><path d="M262.5,197.6L268.0,200.0L262.5,202.4" stroke-width="1.1"/><path d="M40,210L40,12" stroke-width="1.1"/><path d="M37.6,17.5L40.0,12.0L42.4,17.5" stroke-width="1.1"/><path d="M40.0,200.0L44.8,199.9L49.5,199.6L54.3,199.0L59.1,198.2L63.9,197.2L68.6,196.0L73.4,194.5L78.2,192.8L82.9,190.9L87.7,188.8L92.5,186.4L97.2,183.8L102.0,181.0L106.8,178.0L111.5,174.7L116.3,171.2L121.1,167.5L125.9,163.6L130.6,159.4L135.4,155.1L140.2,150.4L144.9,145.6L149.7,140.6L154.5,135.3L159.2,129.8L164.0,124.0L168.8,118.1L173.6,111.9L178.3,105.5L183.1,98.9L187.9,92.0L192.6,84.9L197.4,77.6L202.2,70.1L206.9,62.4L211.7,54.4L216.5,46.2L221.3,37.8L226.0,29.1L230.8,20.2" class="u" stroke-width="2.4"/><path d="M130,160L220,160"/><path d="M220,160L220,40" stroke="#E0B400" stroke-width="3"/><circle cx="220" cy="40" r="3.2" fill="currentColor" stroke="none"/><path d="M175,160L175,110" stroke-width="2.6"/><circle cx="175" cy="110" r="3.2" fill="currentColor" stroke="none"/><path d="M152.5,160L152.5,137.5" stroke-width="2.6"/><circle cx="152.5" cy="137.5" r="3.2" fill="currentColor" stroke="none"/><circle cx="130" cy="160" r="3.2" fill="currentColor" stroke="none"/><path d="M130,160L130,200" stroke-dasharray="4 4" stroke-width="1.1"/><text x="120" y="154" text-anchor="end" font-size="12.5" fill="currentColor" stroke="none">P</text><text x="130" y="216" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">x₀ = 1</text><text x="232" y="136" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">Δy</text><text x="196" y="176" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">Δx</text><text x="276" y="204" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">x</text></svg>
caption: Three steps from P. Each time Δx is halved, the rise Δy falls faster than half.
part: 130, 160 | P | The point (1, 1) where you start.
part: 220, 88 | Largest rise | Δx = 1 gives Δy = 3.
part: 175, 128 | Second rise | Δx = 0.5 gives Δy = 1.25.
```

```ng-draw
id: draw-tp-steps
title: Draw the shrinking steps
svg: ref: notes#tp-steps
time: 5
```

```ng-fill
id: tp-steps-table
title: From the graph, then from the formula
cols: Δx | Δy | Δy ÷ Δx
row: 1 | 3 | 3
row: 0.5 | [[1.25]] | 2.5
row: 0.1 | 0.21 | [[2.1]]
row: 0.01 | [[0.0201]] | 2.01
```

The second column goes to 0: that is **continuity**. The third column does something else. It settles near 2: that is the **derivative** of x² at 1. One table shows both ideas, so keep the third column even though the aim does not ask for it.

Now test a function that fails. For the [[greatest integer function|greatest-integer-function]] [x] start at x₀ = 2 and step **left**. However small the step, the value drops from 2 to 1. Δy stays at −1 and never goes to 0. That is a jump.

```ng-numerical
id: tp-delta
title: Predict the rise
question: For y = x² start at x₀ = {{a}} and take Δx = {{d}}. Find Δy.
var: a | 1 | 5 | 1
var: d | 0.1 | 0.5 | 0.1
answer: 2*a*d+d^2
dp: 2
tol: 1
step: $\Delta y=(x_0+\Delta x)^2-x_0^2=2x_0\,\Delta x+(\Delta x)^2$
step: $=2\times{{a}}\times{{d}}+{{d}}^2=$ **{{2*a*d+d^2:2}}**
```

**In one breath:** For a continuous function the rise dies with the step; the ratio of the two, if it settles, is the derivative.

## Rising or falling: read the wire

**Aim (Activity 13).** To understand increasing and decreasing functions through the sign of the slope of the tangent.

Fix two bent wires on a board, one falling and one rising. Take a straight wire and lay it so that it just touches the first curve. Measure the angle it makes with the **positive** x-axis. Do this at three points on each curve.

```ng-figure
id: tp-tangents
title: The angle gives the sign
svg:
<svg viewBox="0 0 350 192" role="img" aria-label="A falling curve with an obtuse tangent angle and a rising curve with an acute one" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12,160L168,160"/><path d="M24.0,50.0L27.2,56.3L30.5,62.2L33.8,67.7L37.0,72.9L40.2,77.7L43.5,82.3L46.8,86.6L50.0,90.5L53.2,94.3L56.5,97.8L59.8,101.1L63.0,104.2L66.2,107.0L69.5,109.7L72.8,112.3L76.0,114.7L79.2,116.9L82.5,119.0L85.8,120.9L89.0,122.7L92.2,124.5L95.5,126.1L98.8,127.6L102.0,129.0L105.2,130.3L108.5,131.5L111.8,132.7L115.0,133.8L118.2,134.8L121.5,135.8L124.8,136.7L128.0,137.5L131.2,138.3L134.5,139.0L137.8,139.7L141.0,140.4L144.2,141.0L147.5,141.5L150.8,142.1L154.0,142.6" class="u" stroke-width="2.4"/><path d="M26,70.92L125.1,160" stroke="#E0B400" stroke-width="3"/><circle cx="64" cy="105.1" r="3.2" fill="currentColor" stroke="none"/><path d="M142.1,160A17,17 0 0 0 112.5,148.6"/><text x="149.128" y="155" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">α</text><text x="90" y="182" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">falling</text><path d="M188,160L342,160"/><path d="M194.0,150.0L197.2,149.9L200.5,149.8L203.8,149.4L207.0,149.0L210.2,148.4L213.5,147.8L216.8,147.0L220.0,146.0L223.2,145.0L226.5,143.8L229.8,142.5L233.0,141.1L236.2,139.5L239.5,137.8L242.8,136.0L246.0,134.1L249.2,132.0L252.5,129.9L255.8,127.6L259.0,125.1L262.2,122.6L265.5,119.9L268.8,117.1L272.0,114.2L275.2,111.2L278.5,108.0L281.8,104.7L285.0,101.3L288.2,97.7L291.5,94.1L294.8,90.3L298.0,86.4L301.2,82.3L304.5,78.2L307.8,73.9L311.0,69.5L314.2,64.9L317.5,60.3L320.8,55.5L324.0,50.6" class="u" stroke-width="2.4"/><path d="M229.6,160L322,62.12" stroke="#E0B400" stroke-width="3"/><circle cx="284" cy="102.4" r="3.2" fill="currentColor" stroke="none"/><path d="M251.6,160A22,22 0 0 0 244.7,144.0"/><text x="256.556" y="150" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">β</text><text x="266" y="182" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">rising</text></svg>
caption: Measure from the right-hand side of the x-axis, turning anticlockwise.
part: 64, 105 | Tangent to the falling curve | Leans back: α is about 138°, so tan α < 0.
part: 284, 102 | Tangent to the rising curve | Leans forward: β is about 47°, so tan β > 0.
```

```ng-draw
id: draw-tp-tangents
title: Draw both curves with a tangent
svg: ref: notes#tp-tangents
time: 5
```

*Sample readings:*

```ng-fill
id: tp-angle-table
title: Angle, slope, verdict
cols: Angle | Slope (tan) | The curve here is
row: 138° | [[−0.90]] | falling
row: 120° | −1.73 | [[falling]]
row: 47° | [[1.07]] | rising
row: 0° | 0 | [[flat]]
```

:::tip Falling means obtuse
Students often read the small angle on the left of the wire and write 42° for a falling curve. Measure from the **positive** x-axis: it is 138°.
:::

```ng-numerical
id: tp-slope-angle
title: Slope from the protractor
question: A tangent makes {{t}}° with the positive x-axis. Find f′ at that point, with its sign.
var: t | 100 | 170 | 5
answer: tan(t*pi/180)
dp: 2
tol: 2
step: $f'(x)=\tan{{t}}^\circ$
step: The angle is obtuse, so the slope is negative: **{{tan(t*pi/180):2}}**
```

**In one breath:** Acute tangent angle, positive slope, rising curve; obtuse angle, negative slope, falling curve.

## Hills, valleys and a flat crossing

**Aim (Activity 14).** To understand local maxima, [[local minima|local-minimum]] and [[point of inflection|point-of-inflection]].

Bend one long wire into hills and valleys. Fix short straight wires wherever the tangent is **horizontal**. There are five such places here, and the slope is 0 at all of them. Yet they are not alike.

```ng-figure
id: tp-wire
title: Five flat places, three kinds
svg:
<svg viewBox="0 0 340 212" role="img" aria-label="A bent wire with two low points, two high points and one flat crossing" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M10,196L332,196" stroke-width="1.1"/><path d="M20,120C34,146 44,160 58,160C85,160 91,62 118,62C146,62 152,140 180,140C205,140 211,92 236,92C263,92 269,34 296,34C310,34 318,46 326,64" class="u" stroke-width="2.6"/><path d="M42,160L74,160" stroke="#E0B400" stroke-width="3"/><path d="M102,62L134,62" stroke="#E0B400" stroke-width="3"/><path d="M164,140L196,140" stroke="#E0B400" stroke-width="3"/><path d="M220,92L252,92" stroke="#E0B400" stroke-width="3"/><path d="M280,34L312,34" stroke="#E0B400" stroke-width="3"/><circle cx="58" cy="160" r="3.2" fill="currentColor" stroke="none"/><circle cx="118" cy="62" r="3.2" fill="currentColor" stroke="none"/><circle cx="180" cy="140" r="3.2" fill="currentColor" stroke="none"/><circle cx="236" cy="92" r="3.2" fill="currentColor" stroke="none"/><circle cx="296" cy="34" r="3.2" fill="currentColor" stroke="none"/><text x="58" y="186" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">A</text><text x="118" y="44" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">C</text><text x="180" y="166" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">B</text><text x="228" y="74" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">P</text><text x="296" y="18" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">D</text></svg>
caption: The gold wires are all level. What the curve does just before and just after tells them apart.
part: 36, 146 | Just left of A | The curve falls: slope negative.
part: 88, 110 | Just right of A | The curve rises: slope positive. So A is a local minimum.
part: 148, 100 | Between C and B | Falling: C is a local maximum, B a local minimum.
part: 262, 64 | Just right of P | Still rising, as it was before P.
```

```ng-draw
id: draw-tp-wire
title: Bend the wire on paper
svg: ref: notes#tp-wire
time: 5
```

Slide a short straight wire along the curve and watch its tilt.

```ng-fill
id: tp-sign-table
title: Before, after, name
cols: Point | Slope before → after | Name
row: A | minus → plus | [[local minimum]]
row: C | [[plus → minus]] | local maximum
row: B | [[minus → plus]] | local minimum
row: P | plus → plus | [[point of inflection]]
row: D | plus → minus | [[local maximum]]
```

At P the wire goes flat for a moment and then keeps climbing. The sign does not change, so P is no hill and no valley. This is the [[first derivative test|first-derivative-test]], done by hand.

:::tip f′ = 0 is a question, not an answer
Zero slope says "stop and look". For $y=x^3$ the slope at 0 is 0, but the curve only pauses there. An inflection need not be flat either: it is any point where the bending changes from one way to the other, as in sin x at the origin.
:::

```ng-explain
id: tp-c-lower
prompt: On another wire a local minimum stands higher than a local maximum. Is that possible? Say why in two lines.
lines: 2
answer: Yes. Local means only "compared with nearby points". A valley high up on one side can be higher than a small hill far away.
```

**In one breath:** Minus to plus is a valley, plus to minus is a hill, and no change of sign is a flat inflection.

## The highest and lowest on an interval

**Aim (Activity 15).** To find the [[absolute maximum|absolute-maximum]] and minimum of a function on a [[closed interval|closed-interval]] from its graph.

Take $f(x)=x^3-3x+1$ on $[-1.5,\,2.5]$. Make a table, plot, and join smoothly.

```ng-fill
id: tp-interval-table
title: Table of values
cols: x | f(x)
row: −1.5 | 2.125
row: −1 | [[3]]
row: 0 | 1
row: 1 | [[−1]]
row: 2 | 3
row: 2.5 | [[9.125]]
```

```ng-figure
id: tp-interval
title: The winner stands at the edge
svg:
<svg viewBox="0 0 290 246" role="img" aria-label="Graph of x cubed minus 3x plus 1 between minus 1.5 and 2.5" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M8,190L280,190" stroke-width="1.1"/><path d="M274.5,187.6L280.0,190.0L274.5,192.4" stroke-width="1.1"/><path d="M110,226L110,20" stroke-width="1.1"/><path d="M107.6,25.5L110.0,20.0L112.4,25.5" stroke-width="1.1"/><path d="M27.5,156.0L31.2,152.3L34.8,149.2L38.5,146.8L42.2,144.8L45.8,143.4L49.5,142.5L53.2,142.1L56.8,142.1L60.5,142.5L64.2,143.3L67.8,144.4L71.5,145.9L75.2,147.7L78.8,149.7L82.5,152.0L86.2,154.5L89.8,157.2L93.5,160.0L97.2,163.0L100.8,166.1L104.5,169.2L108.2,172.4L111.8,175.6L115.5,178.8L119.2,181.9L122.8,185.0L126.5,188.0L130.2,190.8L133.8,193.5L137.5,196.0L141.2,198.3L144.8,200.3L148.5,202.1L152.2,203.6L155.8,204.7L159.5,205.5L163.2,205.9L166.8,205.9L170.5,205.5L174.2,204.6L177.8,203.2L181.5,201.2L185.2,198.8L188.8,195.7L192.5,192.0L196.2,187.7L199.8,182.7L203.5,177.0L207.2,170.6L210.8,163.4L214.5,155.5L218.2,146.7L221.8,137.1L225.5,126.6L229.2,115.3L232.8,103.0L236.5,89.7L240.2,75.5L243.8,60.3L247.5,44.0" class="u" stroke-width="2.4"/><path d="M27.5,190L27.5,156" stroke-dasharray="4 4" stroke-width="1.1"/><circle cx="27.5" cy="156" r="3.2" fill="currentColor" stroke="none"/><path d="M55,190L55,142" stroke-dasharray="4 4" stroke-width="1.1"/><circle cx="55" cy="142" r="3.2" fill="currentColor" stroke="none"/><path d="M165,190L165,206" stroke-dasharray="4 4" stroke-width="1.1"/><circle cx="165" cy="206" r="3.2" fill="currentColor" stroke="none"/><path d="M247.5,190L247.5,44" stroke-dasharray="4 4" stroke-width="1.1"/><circle cx="247.5" cy="44" r="3.2" fill="currentColor" stroke="none"/><text x="25.5" y="207" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">−1.5</text><text x="63" y="207" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">−1</text><text x="165" y="184" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">1</text><text x="247.5" y="207" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">2.5</text><text x="100" y="30" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">y</text></svg>
caption: On this interval the top of the hill at x = −1 is not the highest point.
part: 28, 156 | Left end | f(−1.5) = 2.125.
part: 60, 128 | Local maximum | f(−1) = 3: a hill, but a small one.
part: 165, 206 | Absolute minimum | f(1) = −1.
part: 248, 44 | Absolute maximum | f(2.5) = 9.125, at the end point.
```

```ng-draw
id: draw-tp-interval
title: Plot the curve on its interval
svg: ref: notes#tp-interval
time: 6
```

Read the answers from the graph first. Then let calculus confirm them: $f'(x)=3x^2-3=0$ gives $x=\pm1$. Compare **four** numbers: the values at −1.5, −1, 1 and 2.5.

:::formula Absolute maximum and minimum
$$\text{Compare }f(a),\ f(b)\text{ and }f(c)$$

for every [[critical point|critical-point]] c inside [a, b]. Largest = absolute maximum, smallest = absolute minimum.
:::

Many files use $f(x)=(4x^2-9)(x^2-1)$ on $[-2,2]$. The same steps give an absolute maximum 21 at $x=\pm2$ and an absolute minimum −1.5625 at $x\approx\pm1.27$.

```ng-numerical
id: tp-end-point
title: Move the right-hand end
question: Keep f(x) = x³ − 3x + 1 but end the interval at x = {{b:1}}, so it is [−1.5, {{b:1}}]. What is the absolute maximum now?
var: b | 1.2 | 3.0 | 0.2
let: e = b^3-3*b+1
answer: max(3, e)
dp: 2
tol: 1
step: Values: f(−1.5) = 2.125, f(−1) = 3, f(1) = −1, f({{b:1}}) = {{e:2}}.
step: The largest of these is **{{max(3,e):2}}**.
```

```ng-mnemonic
id: tp-pahad
title: Hill or valley?
trick: **Chadho phir utro: pahad. Utro phir chadho: ghaati.**
meaning: Climb then go down (+ to −) = hill = local maximum.
meaning: Go down then climb (− to +) = valley = local minimum.
prompt: Slope changes from minus to plus. Maximum or minimum?
```

```ng-mnemonic
id: tp-kinare
title: Do not forget the edges
trick: **Kinare bhi dekho**
meaning: On a closed interval look at the two end points as well as the flat points.
prompt: Which points do people forget when they look for an absolute maximum?
```

**In one breath:** List the flat points and the two ends, compare their heights, and the edge may win.
