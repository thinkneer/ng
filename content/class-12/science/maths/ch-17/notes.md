# Activities · The best size, and area under an arc

What is the biggest field for one length of fence, or the largest box from one sheet? You will **make** the candidates, measure them, and then let [[calculus]] say why one wins. The last activity adds thin strips until they give you π.

:::tip You need from earlier
- **[[Derivative]] = 0 and the [[second derivative|second-derivative]] test:** Ch 6.
- **[[Rate of change|rate-of-change]]:** Ch 6.
- **Area as a sum of thin strips:** Ch 7 and Ch 8.
- **Area of a [[trapezium]]:** ½ × sum of parallel sides × width (Class 9).
:::

## Same border, biggest area

**Aim (Activity 18).** To verify that among all [[rectangles|rectangle]] of the same [[perimeter]] the square has the largest [[area]].

**You need:** chart paper, scissors, ruler, glue. Choose a perimeter, say 40 cm, so that length + width = 20 cm. Cut five or six rectangles and paste them with one corner in common.

```ng-figure
id: bs-perimeter
title: One corner in common
svg:
<svg viewBox="0 0 280 226" role="img" aria-label="Rectangles of perimeter 40 cm drawn from one corner; their free corners lie on a line" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="40" y="100" width="100" height="100" fill="#E0B400" fill-opacity="0.3" stroke="#E0B400" stroke-width="2.6"/><rect x="40" y="160" width="160" height="40" /><rect x="40" y="140" width="140" height="60" /><rect x="40" y="120" width="120" height="80" /><rect x="40" y="60" width="60" height="140" stroke-width="1" stroke-opacity="0.6"/><path d="M40,4L236,200" stroke-dasharray="4 4" stroke-width="1.1" class="u"/><circle cx="200" cy="160" r="3.2" fill="currentColor" stroke="none"/><circle cx="180" cy="140" r="3.2" fill="currentColor" stroke="none"/><circle cx="160" cy="120" r="3.2" fill="currentColor" stroke="none"/><circle cx="140" cy="100" r="3.2" fill="currentColor" stroke="none"/><circle cx="100" cy="60" r="3.2" fill="currentColor" stroke="none"/><text x="140" y="218" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">length</text><text x="20" y="130" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none" transform="rotate(-90 20 130)">width</text></svg>
caption: All have perimeter 40 cm. Their free corners fall on one straight line, x + y = 20.
part: 90, 156 | The square | 10 cm × 10 cm: area 100 cm².
part: 200, 178 | A long rectangle | 16 cm × 4 cm: only 64 cm².
part: 100, 78 | A tall one | 6 cm × 14 cm: 84 cm², the same as 14 × 6.
```

```ng-draw
id: draw-bs-perimeter
title: Draw the nested rectangles
svg: ref: notes#bs-perimeter
time: 5
```

```ng-fill
id: bs-perimeter-table
title: Observation table
cols: Size (cm) | Area (cm²) | Below 100 by
row: 16 × 4 | 64 | [[36 = 6²]]
row: 14 × 6 | [[84]] | 16 = 4²
row: 12 × 8 | 96 | [[4 = 2²]]
row: 11 × 9 | [[99]] | 1 = 1²
row: 10 × 10 | 100 | 0
```

Look at the last column. The loss is always a **perfect square**. If the sides are $10+d$ and $10-d$, the area is $100-d^2$. So every step away from the square costs you $d^2$, and nothing can win it back. That is a proof without calculus.

```ng-derive
id: bs-square-proof
title: The same result by calculus
prompt: A rectangle has perimeter P. Show that its area is greatest when it is a square.
time: 5
check: Let one side be x; the other is P/2 − x | 1
check: A = x(P/2 − x) = Px/2 − x² | 1
check: dA/dx = P/2 − 2x = 0 gives x = P/4 | 1
check: d²A/dx² = −2 < 0, so A is maximum there | 1
check: The other side is P/2 − P/4 = P/4: both are equal, a square | 1
```

```ng-numerical
id: bs-square-num
title: The best area for a fence
question: You have {{P}} m of fence for a rectangular plot. What is the largest area you can enclose?
var: P | 24 | 96 | 8
answer: (P/4)^2
unit: m²
dp: 0
tol: 0.5
step: Side of the square $={{P}}\div4={{P/4}}$ m
step: Area $={{P/4}}^2=$ **{{(P/4)^2}} m²**
```

**In one breath:** With a fixed border every step d away from the square costs d² of area.

## One side shrinks, one side grows

**Aim (Activity 17).** To find when the area of a rectangle is greatest if its length decreases and its breadth increases at given rates.

Start with 12 cm × 4 cm. The length loses 1 cm every second and the breadth gains 2 cm every second. You cannot film cardboard, so cut one rectangle for each second and paste them in a row, like frames of a film.

```ng-figure
id: bs-growing
title: Four frames of the film
svg:
<svg viewBox="0 0 340 170" role="img" aria-label="Four rectangles at 0, 2, 5 and 8 seconds with areas 48, 80, 98 and 80" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="18.6" y="102.4" width="64.8" height="21.6" class="uf" fill-opacity="0.16"/><text x="51" y="142" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">t = 0 s</text><text x="51" y="160" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">48 cm²</text><rect x="104.0" y="80.8" width="54.0" height="43.2" class="uf" fill-opacity="0.16"/><text x="131" y="142" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">t = 2 s</text><text x="131" y="160" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">80 cm²</text><rect x="192.1" y="48.4" width="37.8" height="75.6" fill="#E0B400" fill-opacity="0.35" stroke="#E0B400" stroke-width="2.6"/><text x="211" y="142" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">t = 5 s</text><text x="211" y="160" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">98 cm²</text><rect x="280.2" y="16.0" width="21.6" height="108.0" class="uf" fill-opacity="0.16"/><text x="291" y="142" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">t = 8 s</text><text x="291" y="160" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">80 cm²</text></svg>
caption: Drawn to scale. The area climbs, reaches its best at 5 s, and falls again.
part: 48, 112 | Start | 12 cm × 4 cm: long and low.
part: 212, 86 | The best frame | 7 cm × 14 cm: 98 cm².
part: 291, 72 | Too late | 4 cm × 20 cm: the short side now costs more than the tall side gains.
```

```ng-draw
id: draw-bs-growing
title: Draw the four frames to scale
svg: ref: notes#bs-growing
time: 5
```

```ng-fill
id: bs-growing-table
title: One row for each second
cols: Time (s) | Size (cm) | Area (cm²)
row: 0 | 12 × 4 | 48
row: 2 | [[10 × 8]] | 80
row: 4 | 8 × 12 | [[96]]
row: 5 | [[7 × 14]] | 98
row: 6 | 6 × 16 | [[96]]
row: 8 | 4 × 20 | 80
```

The table has a pattern: 96 on both sides of 98. The graph of area against time is a [[parabola]] with its top at 5 s.

$$A(t)=(12-t)(4+2t)$$
$$A'(t)=20-4t=0\ \Rightarrow\ t=5$$

At that moment the two changes balance. The length loses $\tfrac17$ of itself each second and the breadth gains $\tfrac{2}{14}$, the same fraction.

```ng-graph
id: bs-growing-graph
title: Area against time
x: time t (s) | 0 | 12
y: area (cm²) | 0 | 260
curve: A = (a − t)(b + 2t) | max(0, (a-x)*(b+2*x))
slider: a | length a (cm) | 10 | 20 | 1 | 12
slider: b | breadth b (cm) | 2 | 10 | 1 | 4
preset: Our rectangle | a=12, b=4
note: The top is at $t=\dfrac{2a-b}{4}$. If b is more than 2a there is no top after the start: the area only falls.
```

```ng-numerical
id: bs-growing-num
title: When is the area greatest?
question: A rectangle starts at {{a}} cm × {{b}} cm. The length falls by 1 cm/s and the breadth grows by 2 cm/s. After how many seconds is the area greatest?
var: a | 12 | 20 | 2
var: b | 4 | 12 | 2
answer: (2*a-b)/4
unit: s
dp: 1
tol: 1
step: $A=({{a}}-t)({{b}}+2t)$
step: $A'={{2*a-b}}-4t=0$
step: $t=$ **{{(2*a-b)/4:1}} s**
```

**In one breath:** Cut one frame a second, find the best, and check that A′ = 0 at that time.

## The open box

**Aim (Activity 16).** To make an open box of the greatest [[volume]] from a rectangular sheet by cutting equal squares from the corners.

Take sheets of 24 cm × 9 cm. From each corner cut a square of side x, a different x for each sheet. Fold up the flaps and tape them.

```ng-figure
id: bs-box
title: Cut, fold, fill
svg:
<svg viewBox="0 0 300 232" role="img" aria-label="A 24 by 9 sheet with four corner squares cut, and the open box folded from it" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="30" y="26" width="192" height="72"/><rect x="30" y="26" width="16" height="16" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="30" y="82" width="16" height="16" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="206" y="26" width="16" height="16" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="206" y="82" width="16" height="16" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><path d="M46,42H206V82H46Z" stroke-dasharray="5 4"/><text x="126" y="18" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">24 cm</text><text x="232" y="66" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">9 cm</text><path d="M50,212H210V196H50ZM210,212L240,188V172L210,196M240,172H80L50,196" class="u" stroke-width="2.2"/><path d="M50,212L80,188H240M80,188V172" stroke-dasharray="4 4" stroke-width="1.1"/><text x="126" y="228" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">20 cm</text><text x="250" y="186" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">2 cm</text><text x="236" y="212" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">5 cm</text><path d="M126,112L126,146" stroke-width="1.2"/><path d="M128.9,139.6L126.0,146.0L123.1,139.6" stroke-width="1.2"/><text x="136" y="134" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">fold</text></svg>
caption: The best cut for this sheet is x = 2 cm. The gold squares are waste.
part: 38, 34 | Corner square | Side x: it becomes the height.
part: 126, 62 | The base | (24 − 2x) by (9 − 2x): both sides lose 2x.
part: 80, 82 | Fold line | Crease along a ruler before you tape.
```

```ng-draw
id: draw-bs-box
title: Draw the sheet and the box
svg: ref: notes#bs-box
time: 6
```

```ng-fill
id: bs-box-table
title: Volumes of the boxes
cols: Cut x (cm) | Box (cm) | Volume (cm³)
row: 1 | 22 × 7 × 1 | [[154]]
row: 1.5 | 21 × 6 × 1.5 | [[189]]
row: 2 | [[20 × 5 × 2]] | 200
row: 2.5 | 19 × 4 × 2.5 | [[190]]
row: 3 | [[18 × 3 × 3]] | 162
```

Small cut: a wide, shallow tray. Large cut: a deep but narrow slot. The best lies between, and calculus finds it.

:::skeleton The working for your file
$V=x(24-2x)(9-2x)$<br>
$\phantom{V}=216x-66x^2+4x^3$ (1)

$\dfrac{dV}{dx}=216-132x+12x^2$<br>
$\phantom{\dfrac{dV}{dx}}=12(x-2)(x-9)$ (1)

$x=9$ is impossible: the sheet is only 9 cm wide. So $x=2$. (1)

$\dfrac{d^2V}{dx^2}=-132+24x=-84<0$ at $x=2$ (1)

**Volume = 200 cm³ when x = 2 cm** (1)
:::

```ng-graph
id: bs-box-graph
title: Volume against cut
x: cut x (cm) | 0 | 6
y: volume (cm³) | 0 | 600
curve: V of the box | max(0, x*max(0, a-2*x)*max(0, b-2*x))
slider: a | length (cm) | 12 | 30 | 1 | 24
slider: b | width (cm) | 6 | 12 | 1 | 9
preset: 24 × 9 | a=24, b=9
preset: 20 × 10 | a=20, b=10
note: The hill always stands left of the middle of the allowed cuts. For a 20 × 10 sheet the best cut is about 2.11 cm and the volume about 192.4 cm³.
```

```ng-numerical
id: bs-box-square
title: Start from a square sheet
question: An open box is made from a square sheet of side {{s}} cm. Which cut x gives the greatest volume?
var: s | 12 | 36 | 6
answer: s/6
unit: cm
dp: 0
tol: 0.5
step: $V=x({{s}}-2x)^2$
step: $V'=({{s}}-2x)({{s}}-6x)=0$
step: $x={{s}}\div6=$ **{{s/6}} cm** ($x={{s/2}}$ leaves no base)
```

:::tip Reject the other root aloud
V′ = 0 gives two answers. Say why one is impossible: with x = 9 the width 9 − 2x would be negative. Examiners like this question.
:::

**In one breath:** Height x, both base sides lose 2x, and the best cut comes from V′ = 0 after you throw out the impossible root.

## A quarter circle in ten strips

**Aim (Activity 19).** To find $\displaystyle\int_0^1\sqrt{1-x^2}\,dx$ as a sum of thin strips and to compare it with the exact value.

Draw a quarter circle of [[radius]] 10 cm on graph paper and call 10 cm **1 unit**. Divide the base into ten equal parts and draw the [[ordinates|ordinate]]. Join their tops with straight lines: each strip is now a trapezium. This is the [[trapezium rule|trapezium-rule]].

```ng-figure
id: bs-strips
title: Ten strips under an arc
svg:
<svg viewBox="0 0 262 226" role="img" aria-label="A quarter circle of radius 1 cut into ten strips with sloping tops" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M145.6,200V59.2L163.2,74.3V200Z" fill="#E0B400" fill-opacity="0.5" stroke="none"/><path d="M24,200L250,200" stroke-width="1.1"/><path d="M244.5,197.6L250.0,200.0L244.5,202.4" stroke-width="1.1"/><path d="M40,210L40,8" stroke-width="1.1"/><path d="M37.6,13.5L40.0,8.0L42.4,13.5" stroke-width="1.1"/><path d="M216.0,200.0L215.9,194.5L215.7,188.9L215.2,183.4L214.6,177.9L213.8,172.5L212.9,167.0L211.8,161.6L210.5,156.2L209.0,150.9L207.4,145.6L205.6,140.4L203.6,135.2L201.5,130.1L199.2,125.1L196.8,120.1L194.2,115.2L191.5,110.4L188.6,105.7L185.6,101.1L182.4,96.5L179.1,92.1L175.6,87.8L172.0,83.6L168.3,79.5L164.5,75.5L160.5,71.7L156.4,68.0L152.2,64.4L147.9,60.9L143.5,57.6L138.9,54.4L134.3,51.4L129.6,48.5L124.8,45.8L119.9,43.2L114.9,40.8L109.9,38.5L104.8,36.4L99.6,34.4L94.4,32.6L89.1,31.0L83.8,29.5L78.4,28.2L73.0,27.1L67.5,26.2L62.1,25.4L56.6,24.8L51.1,24.3L45.5,24.1L40.0,24.0" class="u" stroke-width="2.4"/><path d="M57.6,200L57.6,24.88"/><path d="M75.2,200L75.2,27.56"/><path d="M92.8,200L92.8,32.11"/><path d="M110.4,200L110.4,38.69"/><path d="M128,200L128,47.58"/><path d="M145.6,200L145.6,59.2"/><path d="M163.2,200L163.2,74.31"/><path d="M180.8,200L180.8,94.4"/><path d="M198.4,200L198.4,123.3"/><path d="M40.0,24.0L57.6,24.9L75.2,27.6L92.8,32.1L110.4,38.7L128.0,47.6L145.6,59.2L163.2,74.3L180.8,94.4L198.4,123.3L216.0,200.0" stroke-width="1.2"/><text x="216" y="218" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">1</text><text x="30" y="28" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">1</text><text x="30" y="214" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">O</text></svg>
caption: The gold strip is 0.1 wide with sides 0.800 and 0.714.
part: 154, 150 | One strip | A trapezium of width 0.1.
part: 75, 110 | An ordinate | Its length is √(1 − x²).
part: 222, 156 | The arc | It lies a little above the sloping tops, so the sum is a little small.
```

```ng-draw
id: draw-bs-strips
title: Draw the quarter circle and its strips
svg: ref: notes#bs-strips
time: 6
```

Measured to 1 mm, the ordinates are 1.00, 0.99, 0.98, 0.95, 0.92, 0.87, 0.80, 0.71, 0.60, 0.44 and 0. *(Sample readings.)*

:::formula Trapezium rule
$$A\approx h\left(\tfrac12y_0+y_1+\dots+y_9+\tfrac12y_{10}\right)$$

h = width of a strip. The two end ordinates are halved, because each belongs to one strip only.
:::

$$A\approx0.1\,(0.5+7.26+0)=0.776$$

Exact value: a quarter of a circle of radius 1 is $\dfrac{\pi}{4}=0.785$. The [[error|percentage-error]] is about 1 %. Now turn the activity round: four times your sum is an [[estimate]] of **π**.

```ng-fill
id: bs-pi-table
title: More strips, better π
cols: Strips | Area | 4 × area
row: 4 | 0.749 | [[2.996]]
row: 10 | 0.776 | [[3.105]]
row: 20 | 0.782 | 3.128
row: 100 | 0.785 | [[3.140]]
```

```ng-numerical
id: bs-one-strip
title: One strip by yourself
question: Take the strip of the unit quarter circle between x = {{a:1}} and x = {{a+0.1:1}}. Find its area as a trapezium.
var: a | 0 | 0.8 | 0.1
let: p = sqrt(1-a^2)
let: q = sqrt(1-(a+0.1)^2)
answer: 0.05*(p+q)
unit: sq. units
dp: 4
tol: 1.5
step: Sides: $\sqrt{1-{{a:1}}^2}={{p:3}}$ and $\sqrt{1-{{a+0.1:1}}^2}={{q:3}}$
step: Area $=\tfrac12\times0.1\times({{p:3}}+{{q:3}})=$ **{{0.05*(p+q):4}}**
```

You may meet the phrase "[[integral]] as the limit of a sum" in the viva. It means just this: let the number of strips grow without end, and the sum settles on the integral.

```ng-video
id: video-trapezoid
title: Adding trapezium strips
youtube: https://www.youtube.com/watch?v=1p0NHR5w0Lc
channel: Khan Academy
note: He uses five strips. Do the same on your quarter circle and compare with your ten.
```

```ng-mnemonic
id: bs-aadha
title: Which ordinates are halved?
trick: **Kone waale aadhe**
meaning: The two end ordinates are used by one strip each, so they count half. All the middle ones are shared by two strips and count full.
prompt: In the trapezium rule, which ordinates are multiplied by ½?
```

```ng-mnemonic
id: bs-char-baar
title: The box from a square sheet
trick: **Chhatha hissa kaato**
meaning: From a square sheet of side s cut s/6 from each corner.
prompt: Best corner cut for an open box from a square sheet of side s?
```

**In one breath:** Ten trapezium strips give 0.776 against π/4 = 0.785, and more strips close the gap.
