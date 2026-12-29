# Ch 6 · Application of Derivatives

Walk along a curve from left to right with a slope meter in your hand. The needle shows one number, $\dfrac{dy}{dx}$. This chapter reads that number in three ways: ***how big is it, which sign has it, where is it zero?*** *How big* tells you how fast something changes. *Which sign* tells you whether it rises or falls. *Where zero* tells you where to look for the highest and the lowest. Unit III carries 35 marks, and about 9 of them came from this chapter in the 2026–27 sample paper.

*Read beside the book:* [NCERT Mathematics Part I, Chapter 6](https://ncert.nic.in/textbook.php?lemh1=6-6). The line in italics under each heading says where the idea sits in the book.

:::tip You need from earlier
- **Differentiation rules**, the chain rule and the second derivative (Class 12 Ch 5).
- **Slope of a line** and what its sign means (Class 11, Straight Lines).
- **Areas and volumes** of the cylinder, cone and sphere (Class 10, Surface Areas and Volumes).
- **Similar triangles** (Class 10, Triangles).
:::

## One number, three readings

*NCERT 6.1*

```ng-figure
id: ch06-three
title: Reading the slope
svg:
<svg viewBox="0 0 330 200" role="img" aria-label="A curve that climbs steeply, levels off at the top and goes down, with a tangent at each place" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M14,186L318,186" stroke-opacity="0.6"/><path d="M20,192L20,14" stroke-opacity="0.6"/><path d="M24,154.3L28,150.3L32,146.2L36,141.7L40,137.1L44,132.3L48,127.3L52,122.3L56,117.2L60,112L64,106.8L68,101.7L72,96.7L76,91.7L80,86.9L84,82.3L88,77.8L92,73.7L96,69.7L100,66.1L104,62.8L108,59.8L112,57.2L116,55L120,53.2L124,51.7L128,50.7L132,50.2L136,50L140,50.3L144,51L148,52.1L152,53.7L156,55.6L160,58L164,60.7L168,63.8L172,67.2L176,70.9L180,74.9L184,79.2L188,83.6L192,88.3L196,93.2L200,98.2L204,103.3L208,108.4L212,113.6L216,118.7L220,123.8L224,128.8L228,133.7L232,138.5L236,143.1L240,147.4L244,151.5L248,155.4L252,158.9L256,162.1L260,165L264,167.5L268,169.6L272,171.3L276,172.6L280,173.5L284,173.9L288,174L292,173.5L296,172.7" class="u" stroke-width="2.4"/><path d="M45.3,131L74.7,93" stroke="#E0B400" stroke-width="3"/><circle cx="60" cy="112" r="3.4" fill="currentColor" stroke="none"/><path d="M101.4,50L169.4,50" stroke="#E0B400" stroke-width="3"/><circle cx="135.4" cy="50" r="3.4" fill="currentColor" stroke="none"/><path d="M196.1,93L225.5,131" stroke="#E0B400" stroke-width="3"/><circle cx="210.8" cy="112" r="3.4" fill="currentColor" stroke="none"/><text x="76" y="120" text-anchor="start" font-size="13" fill="currentColor" stroke="none">steep, up</text><text x="135.4" y="38" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">level</text><text x="228" y="108" text-anchor="start" font-size="13" fill="currentColor" stroke="none">steep, down</text><text x="312" y="178" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">x</text></svg>
caption: Gold: the slope at three places on one curve.
part: 46, 88 | How big? | Steep: y is changing fast here.
part: 218, 58 | Which sign? | Falling, so the derivative is negative.
part: 135, 84 | Where zero? | Level for an instant: the top of the hill.
```

The derivative answers a question about *one instant*. A car's speedometer does the same: it does not know how far you have come, only how fast you are going now.

```ng-fill
id: fill-three-readings
title: Read the needle
cols: At a point, $f'$ is | So the curve is
row: $5$ | [[rising steeply]]
row: $0.1$ | [[rising gently]]
row: $-4$ | [[falling steeply]]
row: $0$ | [[level for an instant]]
```

**In one breath:** Size is speed, sign is direction, zero is a place to stop and look.

## How fast, compared with what?

*NCERT 6.2 · Example 1 and the Note · Exercise 6.1, Q 1, 6, 9, 11, 13, 17*

$\dfrac{dy}{dx}$ is the [[rate of change|rate-of-change]] of $y$ **with respect to** $x$. Always finish that sentence. For a circle, $\dfrac{dA}{dr}=2\pi r$: at $r=4$ cm the area grows by $8\pi$ cm² for each cm of radius.

Why the [[circumference]]? A slightly larger circle is the old one plus a thin ring. Cut the ring and lay it flat: its length is $2\pi r$. A [[sphere]] works the same way, with a thin skin: $\dfrac{dV}{dr}=4\pi r^2$, its surface.

:::skeleton Worked example: where is y six times as fast? (2 marks)
*A particle moves along $9y=2x^3-3$. Find the points where $y$ changes 6 times as fast as $x$.*

$\dfrac{dy}{dx}=\dfrac{6x^2}{9}=\dfrac{2x^2}{3}$, and this must be 6 [1]

$x^2=9$, so $x=\pm3$. The points are $\boxed{\left(3,\tfrac{17}{3}\right),\ \left(-3,-\tfrac{19}{3}\right)}$ [1]
:::

```ng-fill
id: fill-with-respect-to
title: Rate with respect to what?
cols: Quantity | Its rate of change
row: area of a circle, with respect to $r$ | [[$2\pi r$]]
row: volume of a sphere, with respect to $r$ | [[$4\pi r^2$]]
row: volume of a cube, with respect to its edge | [[$3x^2$]]
row: circumference, with respect to $r$ | [[$2\pi$, the same for every circle]]
```

**In one breath:** A rate always compares two quantities. Name both.

## Two rates tied together

*NCERT Examples 2 to 4, 35 · Exercise 6.1, Q 2 to 5, 7, 8, 10, 12 · Miscellaneous, Q 2*

Two quantities that depend on each other cannot change freely. If one moves, it drags the other along, and the [[chain rule|chain-rule]] says how much. These are **[[related rates]]**. The method never changes: relation → differentiate with respect to $t$ → then put in the numbers of the instant.

<figure class="fig" id="ch06-ladder">
<svg viewBox="0 0 300 190" role="img" aria-label="A ladder leaning on a wall. Its foot slides out along the ground and its top slides down the wall" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M50,12L50,168"/><path d="M30,168L285,168"/><path d="M50,20L42,28" stroke-opacity="0.6"/><path d="M50,34L42,42" stroke-opacity="0.6"/><path d="M50,48L42,56" stroke-opacity="0.6"/><path d="M50,62L42,70" stroke-opacity="0.6"/><path d="M50,76L42,84" stroke-opacity="0.6"/><path d="M50,90L42,98" stroke-opacity="0.6"/><path d="M50,104L42,112" stroke-opacity="0.6"/><path d="M50,118L42,126" stroke-opacity="0.6"/><path d="M50,132L42,140" stroke-opacity="0.6"/><path d="M50,146L42,154" stroke-opacity="0.6"/><path d="M50,160L42,168" stroke-opacity="0.6"/><path d="M50,48L170,168" class="u" stroke-width="2.4"/><circle cx="50" cy="48" r="4" fill="currentColor" stroke="none"/><circle cx="170" cy="168" r="4" fill="currentColor" stroke="none"/><path d="M62,52L62,86" stroke="#E0B400" stroke-width="3"/><path d="M58.1,77.9L62,86L65.9,77.9" stroke="#E0B400" stroke-width="3"/><path d="M182,160L222,160" stroke="#E0B400" stroke-width="3"/><path d="M213.9,163.9L222,160L213.9,156.1" stroke="#E0B400" stroke-width="3"/><text x="118" y="98" text-anchor="start" font-size="13" fill="currentColor" stroke="none">ladder L</text><text x="110" y="184" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">x</text><text x="28" y="112" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">y</text><text x="202" y="150" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">dx/dt</text><text x="62" y="42" text-anchor="start" font-size="13" fill="currentColor" stroke="none">dy/dt</text></svg>
<figcaption>The ladder keeps its length, so x and y are tied: x² + y² = L².</figcaption>
</figure>

:::skeleton Worked example: the sliding ladder (3 marks)
*A ladder 13 m long leans on a wall. Its foot is pulled away at 24 cm/s. How fast is the top coming down when the foot is 5 m from the wall?*

Given $\dfrac{dx}{dt}=24$ cm/s; to find $\dfrac{dy}{dt}$ when $x=5$ m [½]

$x^2+y^2=169$; when $x=5$, $y=12$ [½]

Differentiate: $2x\dfrac{dx}{dt}+2y\dfrac{dy}{dt}=0$ [1]

$\dfrac{dy}{dt}=-\dfrac xy\cdot\dfrac{dx}{dt}=-\dfrac{5}{12}\times24=-10$ [½]

The top is coming down at $\boxed{10\text{ cm/s}}$ [½]
:::

:::tip Differentiate first, substitute later
Put $x=5$ in before differentiating and everything is a constant with derivative zero. A photograph has no speed; you need the film.
:::

```ng-mnemonic
id: decreasing-is-negative
title: Signs in rate questions
trick: **Shrinking, melting, leaking, sliding down = minus sign**
meaning: A rate that is decreasing is written negative: water leaking at 5 cm³/s means $\dfrac{dV}{dt}=-5$.
meaning: Substitute the given values only **after** differentiating.
prompt: Water leaks from a tank at 5 cm³/s. What is dV/dt?
```

```ng-video
id: video-falling-ladder
title: Related rates: Falling ladder | Applications of derivatives | AP Calculus AB | Khan Academy
youtube: https://www.youtube.com/watch?v=kBVDSu7v8os
channel: Khan Academy
note: Pause before the differentiation step and write the relation yourself. Then redo the 13 m ladder on paper with the foot 12 m from the wall (answer 57.6 cm/s).
```

```ng-numerical
id: num-area-rate
title: How fast is the area growing?
question: The radius of a circle is increasing at {{s}} cm/s. Find the rate at which its area is increasing when the radius is {{R}} cm.
var: s | 2 | 5 | 1
var: R | 5 | 12 | 1
answer: 2*pi*R*s
unit: cm²/s
dp: 1
step: $A=\pi r^2\Rightarrow\dfrac{dA}{dt}=2\pi r\dfrac{dr}{dt}$
step: $=2\pi\times{{R}}\times{{s}}={{2*R*s:0}}\pi=$ **{{2*pi*R*s:1}} cm²/s**
```

**In one breath:** Relation, differentiate in time, then the numbers. End with the unit and the word increasing or decreasing.

## A cone: lose one letter first

*NCERT Example 31 · Exercise 6.1, Q 14 · Miscellaneous, Q 16*

Water in a conical tank has a radius *and* a depth, and both change. One letter too many. The shape of the tank ties them.

```ng-figure
id: ch06-cone-tank
title: Water in a cone
svg:
<svg viewBox="0 0 320 236" role="img" aria-label="A cone standing on its point, partly filled, with two similar triangles" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M40,40A80,14 0 1 0 200,40A80,14 0 1 0 40,40Z" class="u" stroke-width="2.4"/><path d="M40,40L120,210" class="u" stroke-width="2.4"/><path d="M200,40L120,210" class="u" stroke-width="2.4"/><path d="M75.3,115L120,210L164.7,115Z" class="uf" fill-opacity="0.14" stroke="none"/><path d="M75.3,115A44.7,7 0 1 0 164.7,115A44.7,7 0 1 0 75.3,115Z" class="uf" fill-opacity="0.14" stroke="none"/><path d="M75.3,115A44.7,7 0 1 0 164.7,115A44.7,7 0 1 0 75.3,115Z" class="u" stroke-width="1.6"/><path d="M120,40L120,210" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M120,40L200,40" stroke="#E0B400" stroke-width="3"/><path d="M120,115L164.7,115" stroke="#E0B400" stroke-width="3"/><path d="M222,40L222,210" stroke-opacity="0.6"/><path d="M217,40L227,40" stroke-opacity="0.6"/><path d="M217,210L227,210" stroke-opacity="0.6"/><text x="232" y="130" text-anchor="start" font-size="13" fill="currentColor" stroke="none">full depth H</text><text x="160" y="20" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">R</text><path d="M58,115L58,210" stroke-opacity="0.6"/><path d="M53,115L63,115" stroke-opacity="0.6"/><path d="M53,210L63,210" stroke-opacity="0.6"/><text x="48" y="167" text-anchor="end" font-size="13" fill="currentColor" stroke="none">h</text><text x="180" y="120" text-anchor="start" font-size="13" fill="currentColor" stroke="none">r</text><path d="M174,115L167.7,115" stroke-dasharray="4 4" stroke-opacity="0.7"/></svg>
caption: The water is a small copy of the tank, so r/h = R/H at every moment.
part: 104, 94 | The water surface | Its radius r grows as the level rises.
part: 260, 160 | Tank and water | Two similar triangles: r/h = R/H.
```

:::skeleton Worked example: a filter cone (3 marks)
*A conical filter is 12 cm deep and 4 cm in radius at the top. Water is poured in at 6 cm³/s. How fast is the level rising when the water is 6 cm deep?*

[[Similar triangles]]: $\dfrac rh=\dfrac{4}{12}$, so $r=\dfrac h3$ [1]

$V=\dfrac13\pi r^2h=\dfrac{\pi h^3}{27}$, so $\dfrac{dV}{dt}=\dfrac{\pi h^2}{9}\cdot\dfrac{dh}{dt}$ [1]

$6=\dfrac{36\pi}{9}\cdot\dfrac{dh}{dt}$, so $\dfrac{dh}{dt}=\boxed{\dfrac{3}{2\pi}\approx0.48\text{ cm/s}}$ [1]
:::

Water enters steadily, yet the level rises ever more slowly: the surface it must cover keeps growing. In fact $\dfrac{dh}{dt}$ is always *inflow ÷ area of the surface*.

```ng-video
id: video-water-cone
title: Related rates: water pouring into a cone | AP Calculus AB | Khan Academy
youtube: https://www.youtube.com/watch?v=Xe6YlrCgkIo
channel: Khan Academy
note: Stop when both r and h appear and remove r yourself. Then solve the filter cone above again for a depth of 3 cm (answer 6/π cm/s).
```

```ng-numerical
id: num-cone-level
title: The level in a cone
question: A conical tank has a radius equal to half its depth. Water enters at {{q}} m³ per minute. How fast is the level rising when the water is {{h}} m deep?
var: q | 1 | 6 | 1
var: h | 2 | 8 | 1
answer: 4*q/(pi*h^2)
unit: m/min
dp: 3
step: $r=\dfrac h2$, so $V=\dfrac{\pi h^3}{12}$ and $\dfrac{dV}{dt}=\dfrac{\pi h^2}{4}\cdot\dfrac{dh}{dt}$.
step: $\dfrac{dh}{dt}=\dfrac{4\times{{q}}}{\pi\times{{h^2:0}}}=$ **{{4*q/(pi*h^2):3}} m/min**
```

**In one breath:** Use similar triangles to remove one letter, then differentiate.

## A shadow has two speeds

*NCERT Example 32*

<figure class="fig" id="ch06-shadow">
<svg viewBox="0 0 330 190" role="img" aria-label="A lamp post, a person and the shadow on the ground, making two similar triangles" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M8,165L322,165"/><path d="M30,165L30,25"/><circle cx="30" cy="25" r="6" fill="#E0B400" stroke="none"/><path d="M30,25L320,165" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M233,165L233,123" class="u" stroke-width="2.4"/><circle cx="233" cy="128" r="5" class="uf" stroke="none"/><path d="M233,165L320,165" stroke="#E0B400" stroke-width="3"/><text x="130" y="183" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">distance l</text><text x="276" y="183" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">shadow s</text><text x="40" y="92" text-anchor="start" font-size="13" fill="currentColor" stroke="none">5 m</text><text x="225" y="150" text-anchor="end" font-size="13" fill="currentColor" stroke="none">1.5 m</text></svg>
<figcaption>Small triangle inside large triangle: s/1.5 = (l + s)/5.</figcaption>
</figure>

:::skeleton Worked example: walking away from a lamp (3 marks)
*A girl 1.5 m tall walks at 1.4 m/s away from a lamp 5 m high. How fast does her shadow lengthen?*

Similar triangles: $\dfrac{s}{1.5}=\dfrac{l+s}{5}$ [1]

$5s=1.5l+1.5s$, so $s=\dfrac37\,l$ [1]

$\dfrac{ds}{dt}=\dfrac37\cdot\dfrac{dl}{dt}=\dfrac37\times1.4=\boxed{0.6\text{ m/s}}$ [1]
:::

:::tip Length of the shadow, or its tip?
The *shadow* grows at 0.6 m/s. The *tip* moves at $1.4+0.6=2$ m/s, because it also carries her walk. Read which one is asked.
:::

```ng-numerical
id: num-shadow
title: How fast does the shadow grow?
question: A boy 1.5 m tall walks at {{v}} m/s away from a lamp {{H}} m high. At what rate does his shadow lengthen?
var: v | 1 | 2 | 0.2
var: H | 4 | 9 | 1
answer: 1.5*v/(H-1.5)
unit: m/s
dp: 2
step: $\dfrac{s}{1.5}=\dfrac{l+s}{ {{H}} }$, so ${{H-1.5:1}}\,s=1.5\,l$.
step: $\dfrac{ds}{dt}=\dfrac{1.5}{ {{H-1.5:1}} }\times{{v}}=$ **{{1.5*v/(H-1.5):2}} m/s**
```

**In one breath:** Similar triangles again. The tip's speed is the walker's speed plus the shadow's.

## The cost of one more

*NCERT Examples 5, 6 · Exercise 6.1, Q 15, 16, 18*

In business the rate has its own name. **[[Marginal cost]]** is $\dfrac{dC}{dx}$ and **[[marginal revenue]]** is $\dfrac{dR}{dx}$: roughly, what the *next* unit costs or brings in.

Take $C(x)=0.01x^3-0.3x^2+13x+2000$ rupees. Then $C'(30)=27-18+13=22$. The 31st unit really costs ₹22.61, which is $C(31)$ less $C(30)$. The derivative gives it almost exactly, without a second long calculation. Notice that the fixed ₹2000 has vanished: it is paid whether or not you make one more.

```ng-numerical
id: num-marginal
title: Marginal cost with fresh numbers
question: $C(x)=0.01x^3-0.3x^2+13x+2000$ (in ₹). Find the marginal cost when {{x}} units are made.
var: x | 10 | 60 | 10
answer: 0.03*x^2-0.6*x+13
unit: ₹
dp: 0
step: $C'(x)=0.03x^2-0.6x+13$
step: $C'({{x}})={{0.03*x^2:0}}-{{0.6*x:0}}+13=$ **₹{{0.03*x^2-0.6*x+13:0}}**
```

**In one breath:** Marginal means derivative. Differentiate, then substitute.

## Up, down, or neither

*NCERT 6.3 · Definitions 1, 2 · Figures 6.1, 6.2 · Example 7 · Exercise 6.2, Q 11*

Now the *sign*. A function is **[[increasing|increasing-function]]** on an [[interval]] if a larger $x$ never gives a smaller $y$: $x_1<x_2\Rightarrow f(x_1)\le f(x_2)$. It is **strictly** increasing if the output is always larger, with $<$. For **[[decreasing|decreasing-function]]** the output signs turn round.

<figure class="fig" id="ch06-walks">
<svg viewBox="0 0 330 130" role="img" aria-label="Three graphs: one always climbing, one climbing with a level stretch, one going up and down" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12,104L108,104" stroke-opacity="0.6"/><path d="M12,96L16.6,95.8L21.2,95.3L25.8,94.4L30.4,93.1L35,91.5L39.6,89.5L44.2,87.2L48.8,84.5L53.4,81.4L58,78L62.6,74.2L67.2,70.1L71.8,65.6L76.4,60.7L81,55.5L85.6,50L90.2,44L94.8,37.7L99.4,31.1L104,24.1" class="u" stroke-width="2.4"/><text x="59" y="123" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">strictly up</text><path d="M120,104L216,104" stroke-opacity="0.6"/><path d="M120,96L123.4,95.7L126.8,95L130.2,93.7L133.6,91.9L137,89.6L140.4,86.8L143.8,83.5L147.2,79.7L150.6,75.4L154,70.6L154,70.6L180,70.6L180,70.6L183.2,70.1L186.4,68.6L189.6,66L192.8,62.4L196,57.8L199.2,52.2L202.4,45.5L205.6,37.8L208.8,29.1L212,19.4" class="u" stroke-width="2.4"/><path d="M154,70.6L180,70.6" stroke="#E0B400" stroke-width="3"/><text x="167" y="123" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">up, never down</text><path d="M228,104L324,104" stroke-opacity="0.6"/><path d="M228,85.8L231.1,82.7L234.1,78.4L237.2,73.1L240.3,67.1L243.3,60.5L246.4,53.8L249.5,47.1L252.5,40.9L255.6,35.3L258.7,30.6L261.7,27.1L264.8,24.9L267.9,24L270.9,24.6L274,26.5L277.1,29.8L280.1,34.3L283.2,39.7L286.3,45.8L289.3,52.4L292.4,59.2L295.5,65.8L298.5,72L301.6,77.4L304.7,82L307.7,85.3L310.8,87.3L313.9,88L316.9,87.2L320,85.1" class="u" stroke-width="2.4"/><text x="275" y="123" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">neither</text></svg>
<figcaption>Gold: a level stretch. It is allowed in "increasing", not in "strictly increasing".</figcaption>
</figure>

The word belongs to an *interval*, not to the whole function. $x^2$ falls for $x<0$ and rises for $x>0$, so on $\mathbb R$ it is neither.

```ng-explain
id: explain-neither
prompt: In two lines, explain why $f(x)=x^2-x+1$ is neither increasing nor decreasing on $(-1,1)$. Where does it turn?
lines: 2
answer: f′(x) = 2x − 1 is negative for x < ½ and positive for x > ½. So f falls on (−1, ½) and rises on (½, 1): it does both inside the interval.
```

**In one breath:** Compare outputs as you move right. Always name the interval.

## The sign test

*NCERT Theorem 1 · Example 8 · Exercise 6.2, Q 1, 2, 10, 18 · Miscellaneous, Q 13*

:::formula Test for increasing / decreasing
$f'(x)>0$ on an interval $\Rightarrow$ $f$ is strictly increasing there

$f'(x)<0$ on an interval $\Rightarrow$ $f$ is strictly decreasing there
:::

Why does it work? If the needle never drops below zero, every step to the right adds height. (The book proves it with the [[mean value theorem|mean-value-theorem]], which is not in your syllabus.) If $f'(x)=0$ at a single point only, $f$ is still strictly increasing, as $x^3$ is.

:::skeleton Worked example: increasing on the whole line (2 marks)
*Show that $f(x)=x^3-6x^2+15x+2$ is strictly increasing on $\mathbb R$.*

$f'(x)=3x^2-12x+15=3(x-2)^2+3$ [1]

A square is never negative, so $f'(x)\ge3>0$ for every real $x$. Hence $f$ is strictly increasing on $\mathbb R$ [1]
:::

[[Completing the square|completing-the-square]] turns "I think it is positive" into a proof.

```ng-fill
id: fill-where-increasing
title: Where is it increasing?
cols: $f(x)$ | $f'(x)$ | Increasing for
row: $x^2$ | $2x$ | [[$x\ge0$]]
row: $e^x$ | $e^x$ | [[every real $x$]]
row: $x^3-12x$ | $3x^2-12$ | [[$x\le-2$ or $x\ge2$]]
row: $5-3x$ | $-3$ | [[nowhere: it always decreases]]
```

**In one breath:** Positive derivative, rising curve. To prove the sign, write a square plus something positive.

## The sign line

*NCERT Examples 10, 11 · Exercise 6.2, Q 4 to 6 · Miscellaneous, Q 4*

To find *where* a function rises: differentiate, [[factorise]], mark the zeros of $f'$ on a [[number line|number-line]] and read the sign in each gap. A continuous $f'$ can change sign only by passing through zero, so one test value per gap is enough.

<figure class="fig" id="ch06-sign-line">
<svg viewBox="0 0 330 226" role="img" aria-label="Curve of the function above the number line of the sign of its derivative: rises to minus 3, falls to 2, rises after" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M19.4,85.9L24.3,76.1L29.1,67.3L34,59.3L38.8,52.3L43.7,46.1L48.5,40.8L53.4,36.2L58.2,32.4L63.1,29.2L67.9,26.8L72.8,25L77.6,23.9L82.5,23.3L87.3,23.3L92.2,23.8L97.1,24.8L101.9,26.3L106.8,28.2L111.6,30.4L116.5,33.1L121.3,36L126.2,39.3L131,42.8L135.9,46.6L140.7,50.5L145.6,54.6L150.4,58.8L155.3,63.2L160.1,67.6L165,72L169.9,76.4L174.7,80.8L179.6,85.2L184.4,89.4L189.3,93.5L194.1,97.4L199,101.2L203.8,104.7L208.7,108L213.5,110.9L218.4,113.6L223.2,115.8L228.1,117.7L232.9,119.2L237.8,120.2L242.7,120.7L247.5,120.7L252.4,120.1L257.2,119L262.1,117.2L266.9,114.8L271.8,111.6L276.6,107.8L281.5,103.2L286.3,97.9L291.2,91.7L296,84.7L300.9,76.7L305.7,67.9L310.6,58.1" class="u" stroke-width="2.4"/><path d="M85,23.2L85,180" stroke-dasharray="4 4" stroke-opacity="0.7"/><circle cx="85" cy="23.2" r="4.5" fill="#E0B400" stroke="none"/><path d="M245,120.8L245,180" stroke-dasharray="4 4" stroke-opacity="0.7"/><circle cx="245" cy="120.8" r="4.5" fill="#E0B400" stroke="none"/><path d="M14,172L316,172"/><path d="M85,165L85,179"/><path d="M245,165L245,179"/><text x="85" y="196" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">−3</text><text x="245" y="196" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">2</text><text x="50" y="162" text-anchor="middle" font-size="17" fill="currentColor" stroke="none">+</text><text x="165" y="162" text-anchor="middle" font-size="17" fill="currentColor" stroke="none">−</text><text x="282" y="162" text-anchor="middle" font-size="17" fill="currentColor" stroke="none">+</text><text x="50" y="216" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">rises</text><text x="165" y="216" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">falls</text><text x="282" y="216" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">rises</text><text x="312" y="190" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">x</text></svg>
<figcaption>f(x) = 2x³ + 3x² − 36x + 5 and, below it, the sign of f′(x) = 6(x + 3)(x − 2).</figcaption>
</figure>

:::skeleton Worked example: intervals of increase and decrease (3 marks)
*Find the intervals in which $f(x)=2x^3+3x^2-36x+5$ is increasing or decreasing.*

$f'(x)=6x^2+6x-36=6(x+3)(x-2)$; zero at $x=-3,\ 2$ [1]

Sign of $f'$: $+$ on $(-\infty,-3)$, $-$ on $(-3,2)$, $+$ on $(2,\infty)$ [1]

Increasing on $(-\infty,-3]$ and $[2,\infty)$; decreasing on $[-3,2]$ [1]
:::

:::tip Which bracket?
$f$ is continuous, so the end points may be included. Open intervals are accepted too. But write "and" between the two rising parts: $f(-3)=86$ is higher than $f(2)=-39$, so $f$ does not rise across the pair.
:::

```ng-draw
id: draw-sign-line
title: Draw the curve over its sign line, f′(x) = 6(x + 3)(x − 2)
svg: ref: notes#ch06-sign-line
time: 3
```

```ng-graph
id: graph-cubic-and-slope
title: A curve and its derivative
x: x | -3 | 3
y: f and f′ | -12 | 12
curve: f(x) = x³ − 3ax | x^3 - 3*a*x
curve: f′(x) = 3x² − 3a | 3*x^2 - 3*a
slider: a | $a$ | 0 | 4 | 0.5 | 1
preset: a = 1 | a=1
preset: a = 0 (no turning point) | a=0
note: Where $f'$ is above the axis, $f$ rises; where it is below, $f$ falls. The turning points of $f$ sit exactly where $f'$ crosses zero, at $x=\pm\sqrt a$.
```

```ng-steps
id: steps-increasing-intervals
title: Intervals of increase and decrease
step: Find $f'(x)$ and factorise it completely.
step: Put $f'(x)=0$ to get the critical points; mark them on a number line.
step: Find the sign of $f'(x)$ in each interval (test one value, or use the factors).
step: $f'>0$: strictly increasing. $f'<0$: strictly decreasing. Write the intervals in the conclusion.
```

**In one breath:** Factorise, mark the zeros, read plus or minus in each gap.

## Squares do not change the sign

*NCERT Exercise 6.2, Q 6(e), 8 · Example 33*

The factor $(x-3)$ changes sign as $x$ passes 3. The factor $(x-3)^2$ only touches zero and comes back. So count the power: **odd changes, even does not.**

:::skeleton Worked example: a squared factor (2 marks)
*Find where $f(x)=x^4-4x^3+5$ increases.*

$f'(x)=4x^3-12x^2=4x^2(x-3)$ [1]

$4x^2\ge0$ always, so the sign is that of $(x-3)$. Increasing on $[3,\infty)$, decreasing on $(-\infty,3]$, with no change at $x=0$ [1]
:::

```ng-fill
id: fill-odd-even
title: Read the signs from left to right
cols: $f'(x)$ | Signs across the zeros
row: $(x-1)(x-4)$ | [[$+\ -\ +$]]
row: $(x-1)^2(x-4)$ | [[$-\ -\ +$]]
row: $x(x-1)(x+2)$ | [[$-\ +\ -\ +$]]
row: $-(x+1)(x-3)$ | [[$-\ +\ -$]]
```

**In one breath:** Odd power, the sign flips. Even power, it stays.

## Once round the circle

*NCERT Examples 9, 12, 13, 34 · Exercise 6.2, Q 3, 9, 12, 13, 16, 17 · Miscellaneous, Q 3*

With sines and cosines the method is the same; only solving $f'(x)=0$ needs care. Find **every** solution inside the given interval.

<figure class="fig" id="ch06-trig">
<svg viewBox="0 0 330 186" role="img" aria-label="Graph of sin x minus root 3 cos x from 0 to 2 pi, highest at 5 pi by 6 and lowest at 11 pi by 6" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M14,84L322,84" stroke-opacity="0.6"/><path d="M24,166L24,8" stroke-opacity="0.6"/><path d="M24,139.4L28.1,136.3L32.3,132.8L36.4,128.9L40.5,124.6L44.6,120.1L48.8,115.2L52.9,110L57,104.7L61.2,99.2L65.3,93.5L69.4,87.8L73.5,82.1L77.7,76.4L81.8,70.7L85.9,65.1L90.1,59.7L94.2,54.5L98.3,49.5L102.5,44.8L106.6,40.5L110.7,36.4L114.8,32.8L119,29.6L123.1,26.8L127.2,24.4L131.4,22.6L135.5,21.2L139.6,20.4L143.7,20L147.9,20.2L152,20.9L156.1,22.1L160.3,23.8L164.4,25.9L168.5,28.6L172.6,31.7L176.8,35.2L180.9,39.1L185,43.4L189.2,47.9L193.3,52.8L197.4,58L201.5,63.3L205.7,68.8L209.8,74.5L213.9,80.2L218.1,85.9L222.2,91.6L226.3,97.3L230.4,102.9L234.6,108.3L238.7,113.5L242.8,118.5L247,123.2L251.1,127.5L255.2,131.6L259.4,135.2L263.5,138.4L267.6,141.2L271.7,143.6L275.9,145.4L280,146.8L284.1,147.6L288.3,148L292.4,147.8L296.5,147.1L300.6,145.9L304.8,144.2L308.9,142.1L313,139.4" class="u" stroke-width="2.4"/><path d="M144.4,84L144.4,20" stroke-dasharray="4 4" stroke-opacity="0.7"/><circle cx="144.4" cy="20" r="4.5" fill="#E0B400" stroke="none"/><text x="144.4" y="102" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">5π/6</text><path d="M288.9,84L288.9,148" stroke-dasharray="4 4" stroke-opacity="0.7"/><circle cx="288.9" cy="148" r="4.5" fill="#E0B400" stroke="none"/><text x="288.9" y="76" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">11π/6</text><text x="156.4" y="16" text-anchor="start" font-size="13" fill="currentColor" stroke="none">2</text><text x="278.9" y="160" text-anchor="end" font-size="13" fill="currentColor" stroke="none">−2</text><text x="317" y="102" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">2π</text><text x="34" y="16" text-anchor="start" font-size="13" fill="currentColor" stroke="none">y</text></svg>
<figcaption>y = sin x − √3 cos x on [0, 2π]. It turns at the two gold points.</figcaption>
</figure>

:::skeleton Worked example: a trigonometric function (3 marks)
*Find the intervals in $[0,2\pi]$ where $f(x)=\sin x-\sqrt3\cos x$ is increasing or decreasing.*

$f'(x)=\cos x+\sqrt3\sin x=0\Rightarrow\tan x=-\dfrac{1}{\sqrt3}$ [1]

In $[0,2\pi]$: $x=\dfrac{5\pi}{6},\ \dfrac{11\pi}{6}$ [½]

$f'(0)=1>0$, $f'(\pi)=-1<0$, $f'(2\pi)=1>0$ [½]

Increasing on $\left[0,\tfrac{5\pi}{6}\right]$ and $\left[\tfrac{11\pi}{6},2\pi\right]$; decreasing on $\left[\tfrac{5\pi}{6},\tfrac{11\pi}{6}\right]$ [1]
:::

:::tip Stretch the interval too
For $\sin3x$ with $0\le x\le\frac\pi2$, the angle $3x$ runs from 0 to $\frac{3\pi}{2}$. Find all solutions for $3x$, then divide by 3.
:::

```ng-fill
id: fill-trig-direction
title: Which way does it go?
cols: Function, on | $f'(x)$ | It is
row: $\cos2x$, on $\left(0,\frac\pi2\right)$ | $-2\sin2x$ | [[decreasing]]
row: $\tan x$, on $\left(0,\frac\pi2\right)$ | $\sec^2x$ | [[increasing]]
row: $\log\sin x$, on $\left(0,\frac\pi2\right)$ | $\cot x$ | [[increasing]]
row: $\log\sin x$, on $\left(\frac\pi2,\pi\right)$ | $\cot x$ | [[decreasing]]
```

**In one breath:** Solve for every angle in the interval, then test one easy angle in each gap.

## Look at the worst point

*NCERT Exercise 6.2, Q 14, 15*

"For which $a$ is $f$ increasing on $[2,5]$?" The slope must be $\ge0$ *everywhere* there. So find the place where the slope is smallest. If it is fine there, it is fine everywhere.

:::skeleton Worked example: find a (2 marks)
*For what values of $a$ is $f(x)=x^2-ax+5$ increasing on $[2,5]$?*

$f'(x)=2x-a$. It must be $\ge0$ for every $x$ in $[2,5]$ [1]

$2x-a$ is smallest at $x=2$, where it is $4-a$. So $4-a\ge0$ and $\boxed{a\le4}$ [1]
:::

```ng-numerical
id: num-worst-point
title: The largest a allowed
question: Find the greatest value of $a$ for which $f(x)=x^3-ax$ is increasing on $[{{p}},\infty)$.
var: p | 1 | 6 | 1
answer: 3*p^2
dp: 0
tol: 0.01
step: $f'(x)=3x^2-a\ge0$ for every $x\ge{{p}}$.
step: $3x^2$ is smallest at $x={{p}}$, where it is ${{3*p^2:0}}$.
step: So $a\le$ **{{3*p^2:0}}**
```

**In one breath:** For a condition on a whole interval, test the point where it is hardest to meet.

## Highest and lowest without calculus

*NCERT 6.4 · Definition 3 · Examples 14 to 16 · Exercise 6.3, Q 1, 2, 4*

Some questions need no derivative. A square is at least 0, a modulus is at least 0, a sine lies between $-1$ and 1. So $(3x+2)^2-5$ has least value $-5$, at $x=-\frac23$, and no greatest value.

A function may have neither. On the *open* interval $(0,1)$, $f(x)=x$ comes as close to 1 as you like and never arrives. A continuous function on a **[[closed interval]]** always has both a greatest and a least value.

```ng-fill
id: fill-no-calculus
title: Greatest and least by looking
cols: $f(x)$ | Least | Greatest
row: $7-\lvert x-4\rvert$ | [[none]] | [[7, at $x=4$]]
row: $4+\sin3x$ | [[3]] | [[5]]
row: $x+2$ on $(0,1)$ | [[none]] | [[none]]
row: $e^x$ | [[none: never reaches 0]] | [[none]]
```

**In one breath:** First ask whether a square, a modulus or a sine already tells you the answer.

## Hills, valleys, steps and corners

*NCERT Definition 4 · Theorems 2, 3 · Figures 6.11 to 6.14 · Examples 17 to 19*

Now the *zeros*. A **[[local maximum]]** is a hilltop, higher than its neighbours. A **[[local minimum]]** is the bottom of a valley. They can occur only at a **[[critical point]]**: $f'(c)=0$, or $f$ is not differentiable at $c$.

```ng-figure
id: ch06-hills
title: Four places to stop
svg:
<svg viewBox="0 0 330 206" role="img" aria-label="A hilly graph with a round hilltop, a round valley, a level step and a sharp corner" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M8,190L322,190" stroke-opacity="0.6"/><path d="M14,150L16.9,146L19.8,141.2L22.7,135.5L25.6,129.2L28.4,122.5L31.3,115.3L34.2,108L37.1,100.6L40,93.2L42.9,86L45.8,79.2L48.7,72.8L51.6,67L54.4,62L57.3,57.8L60.2,54.7L63.1,52.7L66,52L69.6,52.8L73.1,55.1L76.7,58.7L80.2,63.4L83.8,69L87.3,75.3L90.9,82.2L94.4,89.5L98,97L101.6,104.5L105.1,111.8L108.7,118.7L112.2,125L115.8,130.6L119.3,135.3L122.9,138.9L126.4,141.2L130,142L133.3,141.6L136.7,140.3L140,138.3L143.3,135.7L146.7,132.6L150,129L153.3,125.2L156.7,121.1L160,117L163.3,112.9L166.7,108.8L170,105L173.3,101.4L176.7,98.3L180,95.7L183.3,93.7L186.7,92.4L190,92L192.9,91.7L195.8,90.9L198.7,89.5L201.6,87.7L204.4,85.4L207.3,82.7L210.2,79.7L213.1,76.4L216,72.8L218.9,68.9L221.8,64.8L224.7,60.6L227.6,56.2L230.4,51.8L233.3,47.3L236.2,42.8L239.1,38.4L242,34L246.1,40.5L250.2,46.9L254.3,53.1L258.4,59.2L262.6,65.2L266.7,71L270.8,76.6L274.9,82.1L279,87.5L283.1,92.7L287.2,97.7L291.3,102.5L295.4,107.2L299.6,111.7L303.7,116.1L307.8,120.2L311.9,124.2L316,128" class="u" stroke-width="2.4"/><path d="M46,52L86,52" stroke="#E0B400" stroke-width="3"/><path d="M110,142L150,142" stroke="#E0B400" stroke-width="3"/><path d="M170,92L210,92" stroke="#E0B400" stroke-width="3"/><circle cx="242" cy="34" r="4.5" fill="#E0B400" stroke="none"/></svg>
caption: Gold: level tangents, and one sharp corner.
part: 66, 82 | Hilltop | f′ goes from + to −: local maximum.
part: 130, 170 | Valley | f′ goes from − to +: local minimum.
part: 200, 122 | Step | f′ = 0 but + on both sides: neither. A point of inflection.
part: 242, 66 | Corner | No derivative, yet + to −: a local maximum too.
```

The **[[first derivative test]]** walks through the point and reads the sign before and after.

:::formula First derivative test
$f'$ from $+$ to $-$ at $c$: local maximum

$f'$ from $-$ to $+$ at $c$: local minimum

$f'$ keeps its sign: neither, a [[point of inflection]]
:::

It works even where there is no derivative at the point itself. For $3+|x|$ the slope is $-1$ before 0 and $+1$ after, so 0 is a local minimum.

:::tip Zero slope is only a suspect
$f'(c)=0$ does not prove anything. For $x^3$, $f'(0)=0$, and the curve just pauses and goes on climbing.
:::

```ng-video
id: video-critical-points
title: Critical points introduction | AP Calculus AB | Khan Academy
youtube: https://www.youtube.com/watch?v=lDY9JcFaRd4
channel: Khan Academy
note: Watch for the critical point where the slope does not exist. Then sketch your own curve with one hill, one valley, one step and one corner, and write f′ = 0 or "no f′" at each.
```

```ng-fill
id: fill-suspects
title: Judge the suspect
cols: Sign before, after | Verdict
row: $+$ then $-$ | [[local maximum]]
row: $-$ then $+$ | [[local minimum]]
row: $+$ then $+$ | [[neither: a step on the way up]]
row: $-$ then $-$ | [[neither: a step on the way down]]
```

**In one breath:** Stop at every critical point and compare the sign before with the sign after.

## Let the bend decide

*NCERT Theorem 4 · Examples 20, 21 · Exercise 6.3, Q 3 · Miscellaneous, Q 1, 10*

There is a quicker test. At a level point, a curve that bends like a cup has a minimum there; one that bends like a cap has a maximum. The [[second derivative]] knows the bend.

:::formula Second derivative test
$f'(c)=0$ and $f''(c)<0$: local maximum at $c$

$f'(c)=0$ and $f''(c)>0$: local minimum at $c$

$f''(c)=0$: the test fails; use the first derivative test
:::

:::skeleton Worked example: local maximum and minimum values (3 marks)
*Find the local maximum and local minimum values of $f(x)=x^3-9x^2+24x+2$.*

$f'(x)=3x^2-18x+24=3(x-2)(x-4)$; zero at $x=2,\ 4$ [1]

$f''(x)=6x-18$. $f''(2)=-6<0$: local maximum. $f''(4)=6>0$: local minimum [1]

Local maximum value $f(2)=\boxed{22}$; local minimum value $f(4)=\boxed{18}$ [1]
:::

:::tip When the second derivative is zero
At 0, all three of $x^4$, $-x^4$ and $x^3$ have $f'=f''=0$. One is a minimum, one a maximum, one neither. So $f''(c)=0$ means "cannot decide". Go back to the sign of $f'$.
:::

```ng-mnemonic
id: smile-and-frown
title: Second derivative test
trick: $f''>0$ is a **smile** ∪ (minimum); $f''<0$ is a **frown** ∩ (maximum)
meaning: At a point where $f'(c)=0$: $f''(c)<0$ gives a local maximum, $f''(c)>0$ a local minimum.
meaning: If $f''(c)=0$ the test fails: go back to the sign change of $f'$.
prompt: f′(c) = 0 and f″(c) < 0. Maximum or minimum?
```

```ng-video
id: video-second-derivative-test
title: Second derivative test | Using derivatives to analyze functions | AP Calculus AB | Khan Academy
youtube: https://www.youtube.com/watch?v=-cW5hCsc9Yc
channel: Khan Academy
note: Watch how concave down at a critical point means a maximum. Then test $f(x)=x^3-3x$ at $x=\pm1$ on paper and write the local maximum and minimum values.
```

```ng-numerical
id: num-local-max-value
title: Local maximum value with fresh numbers
question: $f(x)=x^3-{{3*a^2:0}}x+{{c}}$. Find the local maximum value of $f$.
var: a | 1 | 4 | 1
var: c | 1 | 10 | 1
answer: 2*a^3+c
dp: 0
step: $f'(x)=3x^2-{{3*a^2:0}}=3(x-{{a}})(x+{{a}})=0\Rightarrow x=\pm{{a}}$
step: $f''(x)=6x$; $f''(-{{a}})=-{{6*a:0}}<0$, so the maximum is at $x=-{{a}}$.
step: $f(-{{a}})=-{{a^3:0}}+{{3*a^3:0}}+{{c}}=$ **{{2*a^3+c:0}}**
```

**In one breath:** Level and bending down is a maximum, level and bending up a minimum. Give the value, not only the place.

## Check the ends too

*NCERT 6.4.1 · Theorems 5, 6 · Working Rule · Examples 27, 28 · Exercise 6.3, Q 5, 7 to 12 · Miscellaneous, Q 11*

The highest place on a walk may be a hilltop, or the spot where you happened to stop. So for the **[[absolute maximum|absolute-maximum]]** and minimum on $[a,b]$, compare $f$ at the critical points *and* at both ends. No test is needed; the list of values is the proof.

<figure class="fig" id="ch06-ends">
<svg viewBox="0 0 330 196" role="img" aria-label="Graph of 2x cubed minus 21 x squared plus 60 x plus 10 from 1 to 8: highest at the right end, lowest at 5" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M14,166L322,166" stroke-opacity="0.6"/><path d="M36,172L36,8" stroke-opacity="0.6"/><path d="M70,118.2L74,116L77.9,114.2L81.9,112.7L85.9,111.5L89.8,110.6L93.8,109.9L97.8,109.4L101.7,109.2L105.7,109.2L109.7,109.4L113.6,109.7L117.6,110.2L121.6,110.9L125.5,111.7L129.5,112.6L133.5,113.6L137.4,114.7L141.4,115.9L145.4,117.1L149.3,118.4L153.3,119.7L157.3,121L161.2,122.2L165.2,123.5L169.2,124.7L173.1,125.9L177.1,127L181.1,128L185,128.9L189,129.7L193,130.3L196.9,130.8L200.9,131.1L204.9,131.3L208.8,131.2L212.8,131L216.8,130.5L220.7,129.8L224.7,128.8L228.7,127.5L232.6,126L236.6,124.1L240.6,121.9L244.5,119.4L248.5,116.6L252.5,113.3L256.4,109.7L260.4,105.7L264.4,101.3L268.3,96.4L272.3,91.1L276.3,85.3L280.2,79.1L284.2,72.3L288.2,65.1L292.1,57.3L296.1,49L300.1,40.1L304,30.6L308,20.6" class="u" stroke-width="2.4"/><path d="M70,166L70,118.2" stroke-dasharray="4 4" stroke-opacity="0.7"/><circle cx="70" cy="118.2" r="3.6" fill="currentColor" stroke="none"/><text x="70" y="183" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">1</text><path d="M104,166L104,109.2" stroke-dasharray="4 4" stroke-opacity="0.7"/><circle cx="104" cy="109.2" r="3.6" fill="currentColor" stroke="none"/><text x="104" y="183" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">2</text><path d="M206,166L206,131.3" stroke-dasharray="4 4" stroke-opacity="0.7"/><circle cx="206" cy="131.3" r="4.5" fill="#E0B400" stroke="none"/><text x="206" y="183" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">5</text><path d="M308,166L308,20.6" stroke-dasharray="4 4" stroke-opacity="0.7"/><circle cx="308" cy="20.6" r="4.5" fill="#E0B400" stroke="none"/><text x="308" y="183" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">8</text><text x="64" y="108.2" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">51</text><text x="106" y="99.2" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">62</text><text x="206" y="119.3" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">35</text><text x="298" y="26.6" text-anchor="end" font-size="13" fill="currentColor" stroke="none">170</text></svg>
<figcaption>f(x) = 2x³ − 21x² + 60x + 10 on [1, 8]. The hilltop at 2 is only a local maximum.</figcaption>
</figure>

:::skeleton Worked example: absolute extremes (3 marks)
*Find the absolute maximum and minimum of $f(x)=2x^3-21x^2+60x+10$ on $[1,8]$.*

$f'(x)=6x^2-42x+60=6(x-2)(x-5)$; critical points $2,\ 5$, both in $[1,8]$ [1]

$f(1)=51$, $f(2)=62$, $f(5)=35$, $f(8)=170$ [1]

Absolute maximum $\boxed{170}$ at $x=8$; absolute minimum $\boxed{35}$ at $x=5$ [1]
:::

:::tip End points count
Leaving out $f(a)$ and $f(b)$ is the most common way to lose this question. The other way is to keep a critical point that lies outside $[a,b]$.
:::

```ng-compare
id: local-vs-absolute
title: Local vs absolute extreme values
cols: Local | Absolute (closed interval)
row: Where to look | critical points only | critical points **and** the end points $a$, $b$
row: Test | sign change of $f'$, or sign of $f''$ | no test: just compare the values of $f$
row: How many | can be several | one greatest value, one least value
```

```ng-video
id: video-absolute-extrema
title: Finding absolute extrema on a closed interval | AP Calculus AB | Khan Academy
youtube: https://www.youtube.com/watch?v=JXVGPEOQCb8
channel: Khan Academy
note: Before the end, list every candidate yourself. Then do the worked example above again on [1, 6] (the maximum moves to 62).
```

```ng-numerical
id: num-absolute-max
title: Absolute maximum: check the end point
question: $f(x)=2x^3-3x^2-12x+{{c}}$ on $[-2,{{b}}]$. Find the absolute maximum value.
var: b | 3 | 4 | 0.5
var: c | 1 | 10 | 1
let: fb = 2*b^3-3*b^2-12*b+c
answer: max(c+7, fb)
dp: 2
step: $f'(x)=6(x+1)(x-2)=0\Rightarrow x=-1,\ 2$
step: $f(-2)={{c-4:0}}$, $f(-1)={{c+7:0}}$, $f(2)={{c-20:0}}$, $f({{b}})={{fb:2}}$
step: Largest of these: **{{max(c+7, fb):2}}**
```

**In one breath:** List the critical points inside and both ends, work out f at each, pick the largest and the smallest.

## Five lines for every word problem

*NCERT Example 22 · Exercise 6.3, Q 13 to 16*

[[Optimisation]] problems are the 5-markers. The calculus is short; the marks are in setting it up.

```ng-steps
id: steps-optimisation
title: Any optimisation word problem
step: Draw the figure and name the variables.
step: Write the quantity to be maximised or minimised.
step: Use the given condition to remove one variable, so the quantity depends on one variable only.
step: Differentiate and put the derivative equal to zero.
step: Confirm with the second derivative (sign only), then answer what was asked, with units.
```

*Two positive numbers add up to 12. Make $xy^2$ as large as possible.* Here $x=12-y$, so $P=12y^2-y^3$ and $P'=3y(8-y)$. So $y=8$, $x=4$, and $P''(8)=24-48<0$. The number that is squared gets twice the share.

:::tip The test is a mark
A correct answer without the second-derivative (or sign-change) test loses a full mark. One line is enough, but it must be there.
:::

```ng-numerical
id: num-two-numbers
title: Share it out
question: Two positive numbers $x$ and $y$ have sum {{S}}. Find $y$ so that $xy^2$ is greatest.
var: S | 12 | 60 | 3
answer: 2*S/3
dp: 0
tol: 0.01
step: $P=({{S}}-y)y^2={{S}}y^2-y^3$
step: $P'={{2*S:0}}y-3y^2=0$, so $y=\dfrac{ {{2*S:0}} }{3}=$ **{{2*S/3:0}}** (and $P''=-{{2*S:0}}<0$ there)
```

**In one breath:** Figure, one variable, derivative zero, test, answer in words.

## The open box

*NCERT Example 36 · Exercise 6.3, Q 17, 18 · Miscellaneous, Q 6*

Cut a square from each corner and fold. Cut too little and the box is a flat tray; too much and it is a thin chimney. Somewhere between lies the best.

<figure class="fig" id="ch06-open-box">
<svg viewBox="0 0 330 200" role="img" aria-label="Square sheet of side 30 centimetres with a small square of side x cut from each corner" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="70" y="12" width="162" height="162"/><rect x="70" y="12" width="27" height="27" fill="#E0B400" fill-opacity="0.45"/><rect x="70" y="147" width="27" height="27" fill="#E0B400" fill-opacity="0.45"/><rect x="205" y="12" width="27" height="27" fill="#E0B400" fill-opacity="0.45"/><rect x="205" y="147" width="27" height="27" fill="#E0B400" fill-opacity="0.45"/><rect x="97" y="39" width="108" height="108" class="u" stroke-width="2.2" stroke-dasharray="5 4"/><text x="83" y="30" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">x</text><text x="151" y="90" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">base</text><text x="151" y="108" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">30 − 2x</text><text x="151" y="192" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">30 cm</text><text x="240" y="98" text-anchor="start" font-size="13" fill="currentColor" stroke="none">30 cm</text></svg>
<figcaption>Fold along the dashed lines: base (30 − 2x) by (30 − 2x), height x.</figcaption>
</figure>

:::skeleton Worked example: the open box (5 marks)
*A square sheet of side 30 cm is made into an open box. What square should be cut from each corner for the largest volume?*

Let the side cut be $x$ cm, $0<x<15$ (figure) [1]

$V=x(30-2x)^2$ [1]

$\dfrac{dV}{dx}=(30-2x)^2-4x(30-2x)=(30-2x)(30-6x)$ [1]

Zero at $x=5$ ($x=15$ leaves no base) [½]

$\dfrac{d^2V}{dx^2}=24x-240=-120<0$, so maximum at $x=5$ [1]

Cut $\boxed{5\text{ cm}}$; volume $=5\times20^2=\boxed{2000\text{ cm}^3}$ [½]
:::

```ng-draw
id: draw-open-box
title: Draw the sheet with corners cut
svg: ref: notes#ch06-open-box
time: 2
```

```ng-graph
id: graph-box
title: The volume as you cut
x: cut x (cm) | 0 | 12
y: volume (cm³) | 0 | 1100
curve: V = x(a − 2x)² | x*max(0,a-2*x)^2
slider: a | side of sheet $a$ (cm) | 12 | 24 | 1 | 24
preset: 24 cm sheet | a=24
preset: 18 cm sheet | a=18
note: The top of the curve is always at one sixth of the side. Near the top it is almost flat: cut half a centimetre wrong and you lose very little.
```

```ng-video
id: video-box-volume
title: Optimization: box volume (Part 1) | Applications of derivatives | AP Calculus AB | Khan Academy
youtube: https://www.youtube.com/watch?v=MC0tq6fNRwU
channel: Khan Academy
note: Watch how one cut length $x$ controls the whole box. Then, on paper, redo it for a $24$ cm square sheet with all five marked steps and check you get $1024\text{ cm}^3$.
```

```ng-numerical
id: num-open-box
title: Open box of largest volume
question: A square sheet of side {{a}} cm is made into an open box by cutting equal squares from the corners. Find the maximum volume of the box.
var: a | 12 | 36 | 6
answer: 2*a^3/27
unit: cm³
dp: 0
step: Cut squares of side $x$: $V=x({{a}}-2x)^2$.
step: $\dfrac{dV}{dx}=({{a}}-2x)({{a}}-6x)=0\Rightarrow x=\dfrac{\,{{a}}\,}{6}={{a/6:0}}$ cm (the other root gives no box); $\dfrac{d^2V}{dx^2}<0$ there.
step: $V_{\max}={{a/6:0}}\times({{2*a/3:0}})^2=$ **{{2*a^3/27:0}} cm³**
```

**In one breath:** One cut decides everything. For a square sheet the best cut is one sixth of the side.

## One solid inside another

*NCERT Example 26 · Exercise 6.3, Q 19, 23 · Miscellaneous, Q 5, 12, 14, 15*

The outer solid is fixed and ties the inner one's radius to its height. Find the right triangle that holds the tie: for a [[sphere]], centre to rim.

```ng-figure
id: ch06-cylinder-sphere
title: A cylinder inside a sphere
svg:
<svg viewBox="0 0 320 210" role="img" aria-label="A cylinder inside a sphere, with a right triangle from the centre to the rim" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="140" cy="104" r="88" stroke-opacity="0.6"/><path d="M68.1,53.2L68.1,154.8" class="u" stroke-width="2.4"/><path d="M211.9,53.2L211.9,154.8" class="u" stroke-width="2.4"/><path d="M68.1,53.2A71.9,11 0 1 0 211.9,53.2A71.9,11 0 1 0 68.1,53.2Z" class="u" stroke-width="2.4"/><path d="M68.1,154.8A71.9,11 0 0 0 211.9,154.8" class="u" stroke-width="2.4"/><path d="M68.1,154.8A71.9,11 0 0 1 211.9,154.8" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M140,104L140,154.8L211.9,154.8Z" fill="#E0B400" fill-opacity="0.45" stroke="none"/><path d="M140,104L211.9,154.8" stroke="#E0B400" stroke-width="3"/><path d="M140,104L140,154.8"/><path d="M140,154.8L211.9,154.8"/><circle cx="140" cy="104" r="3.4" fill="currentColor" stroke="none"/><text x="132" y="136" text-anchor="end" font-size="13" fill="currentColor" stroke="none">h/2</text><text x="176" y="180.8" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">r</text><text x="186" y="126" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">R</text><text x="131" y="101" text-anchor="end" font-size="13" fill="currentColor" stroke="none">O</text></svg>
caption: The gold triangle is the whole problem: r² + (h/2)² = R².
part: 178, 86 | Radius of the sphere | From the centre O to the rim. It never changes.
part: 96, 150 | Half the height | The centre is half-way up the cylinder.
```

:::skeleton Worked example: cylinder inside a sphere (5 marks)
*Show that the cylinder of greatest volume inside a sphere of radius $R$ has height $\dfrac{2R}{\sqrt3}$, and find that volume.*

From the figure, $r^2=R^2-\dfrac{h^2}{4}$ [1]

$V=\pi r^2h=\pi\left(R^2h-\dfrac{h^3}{4}\right)$ [1]

$\dfrac{dV}{dh}=\pi\left(R^2-\dfrac{3h^2}{4}\right)=0\Rightarrow h=\dfrac{2R}{\sqrt3}$ [1½]

$\dfrac{d^2V}{dh^2}=-\dfrac{3\pi h}{2}<0$: maximum [1]

$V_{\max}=\pi\cdot\dfrac{2R^2}{3}\cdot\dfrac{2R}{\sqrt3}=\boxed{\dfrac{4\pi R^3}{3\sqrt3}}$ [½]
:::

<aside class="side-note"><b>Side note:</b> make this cylinder 10 % too tall and it loses only about 1.5 % of its volume. That is what a zero derivative feels like: near the top, a small mistake hardly matters. Kepler studied such shapes in his 1615 book on wine barrels.</aside>

```ng-derive
id: derive-cone-in-sphere
title: The largest cone in a sphere
prompt: Show that the cone of greatest volume inside a sphere of radius $R$ has height $\dfrac{4R}{3}$ and fills $\dfrac{8}{27}$ of the sphere.
time: 9
check: Figure; base at distance $x$ below the centre, so $h=R+x$ and $r^2=R^2-x^2$ | 1
check: $V=\dfrac\pi3(R^2-x^2)(R+x)$ | 1
check: $\dfrac{dV}{dx}=\dfrac\pi3(R+x)(R-3x)=0$, so $x=\dfrac R3$ | 1
check: $\dfrac{d^2V}{dx^2}=-\dfrac\pi3(2R+6x)<0$: maximum | 1
check: $h=\dfrac{4R}{3}$ and $V=\dfrac{32\pi R^3}{81}=\dfrac{8}{27}\cdot\dfrac43\pi R^3$ | 1
```

**In one breath:** Find the right triangle or the similar triangles that tie the two solids, remove one letter, differentiate.

## Same volume, less metal

*NCERT Exercise 6.3, Q 20 to 22, 24 to 26 · Miscellaneous, Q 7, 8*

```ng-figure
id: ch06-cans
title: Three cans, one volume
svg:
<svg viewBox="0 0 330 206" role="img" aria-label="Three cans that hold the same amount: a thin tall one, one as tall as it is wide, and a flat one" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M30.6,21.6A9.4,2.5 0 1 0 49.4,21.6A9.4,2.5 0 1 0 30.6,21.6Z" class="u" stroke-width="2.4"/><path d="M30.6,21.6L30.6,172" class="u" stroke-width="2.4"/><path d="M49.4,21.6L49.4,172" class="u" stroke-width="2.4"/><path d="M30.6,172A9.4,2.5 0 0 0 49.4,172" class="u" stroke-width="2.4"/><text x="40" y="199" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">136π</text><path d="M109.2,134.4L146.8,134.4L146.8,172L109.2,172Z" fill="#E0B400" fill-opacity="0.45" stroke="none"/><path d="M109.2,134.4A18.8,3.8 0 1 0 146.8,134.4A18.8,3.8 0 1 0 109.2,134.4Z" class="u" stroke-width="2.4"/><path d="M109.2,134.4L109.2,172" class="u" stroke-width="2.4"/><path d="M146.8,134.4L146.8,172" class="u" stroke-width="2.4"/><path d="M109.2,172A18.8,3.8 0 0 0 146.8,172" class="u" stroke-width="2.4"/><text x="128" y="199" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">96π</text><path d="M210.4,162.6A37.6,7.5 0 1 0 285.6,162.6A37.6,7.5 0 1 0 210.4,162.6Z" class="u" stroke-width="2.4"/><path d="M210.4,162.6L210.4,172" class="u" stroke-width="2.4"/><path d="M285.6,162.6L285.6,172" class="u" stroke-width="2.4"/><path d="M210.4,172A37.6,7.5 0 0 0 285.6,172" class="u" stroke-width="2.4"/><text x="248" y="199" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">160π</text></svg>
caption: Each holds 128π cm³. The number below is the metal needed, in cm².
part: 62, 92 | Tall and thin | Nearly all the metal is in the side.
part: 164, 128 | As tall as wide | Least metal: h = 2r.
part: 268, 122 | Flat | Nearly all the metal is in the two lids.
```

:::skeleton Worked example: the least metal (5 marks)
*A closed cylindrical can must hold $128\pi$ cm³. Find the radius and height that need the least metal.*

$\pi r^2h=128\pi$, so $h=\dfrac{128}{r^2}$ [1]

$S=2\pi r^2+2\pi rh=2\pi r^2+\dfrac{256\pi}{r}$ [1]

$\dfrac{dS}{dr}=4\pi r-\dfrac{256\pi}{r^2}=0\Rightarrow r^3=64,\ r=4$ [1½]

$\dfrac{d^2S}{dr^2}=4\pi+\dfrac{512\pi}{r^3}>0$: minimum [1]

$\boxed{r=4\text{ cm},\ h=8\text{ cm}}$: height equals diameter [½]
:::

A window of fixed [[perimeter]], a wire bent into two shapes, a cone of given slant height: all are this story. One amount is fixed; it removes one letter.

:::tip Square it if there is a root
If the area or volume contains a square root, maximise its **square** instead and say so: a positive quantity and its square peak at the same place.
:::

```ng-numerical
id: num-can
title: Design a can
question: A closed cylindrical can must hold {{V}} cm³. Find the radius that uses the least metal.
var: V | 100 | 1000 | 50
answer: (V/(2*pi))^(1/3)
unit: cm
dp: 2
step: $S=2\pi r^2+\dfrac{ {{2*V:0}} }{r}$, so $\dfrac{dS}{dr}=4\pi r-\dfrac{ {{2*V:0}} }{r^2}=0$.
step: $r^3=\dfrac{ {{V}} }{2\pi}={{V/(2*pi):2}}$, so $r=$ **{{(V/(2*pi))^(1/3):2}} cm**
```

**In one breath:** Use the fixed amount to remove one letter. For a closed can the answer is height = diameter.

## The nearest point

*NCERT Examples 23 to 25, 29 · Exercise 6.3, Q 27 · Miscellaneous, Q 9*

Distance has a square root in it, so minimise $D^2$: the nearest point is the same.

<figure class="fig" id="ch06-nearest">
<svg viewBox="0 0 330 200" role="img" aria-label="A parabola and a circle round the point (8, 2) that just touches it at (4, 4)" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M8,160L322,160" stroke-opacity="0.6"/><path d="M70,192L70,10" stroke-opacity="0.6"/><path d="M10.6,119.9L14,124.4L17.5,128.6L20.9,132.6L24.3,136.3L27.8,139.7L31.2,142.9L34.6,145.8L38.1,148.4L41.5,150.8L44.9,152.9L48.4,154.7L51.8,156.2L55.2,157.5L58.6,158.5L62.1,159.3L65.5,159.8L68.9,160L72.4,159.9L75.8,159.6L79.2,159L82.7,158.2L86.1,157.1L89.5,155.7L93,154L96.4,152.1L99.8,149.9L103.3,147.4L106.7,144.7L110.1,141.7L113.6,138.4L117,134.9L120.4,131.1L123.9,127L127.3,122.7L130.7,118.1L134.2,113.2L137.6,108.1L141,102.7L144.4,97L147.9,91.1L151.3,84.9L154.7,78.4L158.2,71.6L161.6,64.6L165,57.4L168.5,49.8L171.9,42L175.3,33.9L178.8,25.6L182.2,16.9" class="u" stroke-width="2.4"/><path d="M188.2,195.6L184.1,192.5L180.2,189.1L176.4,185.6L172.9,181.8L169.5,177.9L166.4,173.8L163.5,169.6L160.8,165.2L158.3,160.7L156.1,156L154.1,151.3L152.4,146.4L151,141.5L149.8,136.5L148.8,131.4L148.2,126.3L147.7,121.1L147.6,116L147.7,110.9L148.2,105.7L148.8,100.6L149.8,95.5L151,90.5L152.4,85.6L154.1,80.7L156.1,76L158.3,71.3L160.8,66.8L163.5,62.4L166.4,58.2L169.5,54.1L172.9,50.2L176.4,46.4L180.2,42.9L184.1,39.5L188.2,36.4L192.4,33.5L196.8,30.8L201.3,28.3L206,26.1L210.7,24.1L215.6,22.4L220.5,21L225.5,19.8L230.6,18.8L235.7,18.2L240.9,17.7L246,17.6L251.1,17.7L256.3,18.2L261.4,18.8L266.5,19.8L271.5,21L276.4,22.4L281.3,24.1L286,26.1L290.7,28.3L295.2,30.8L299.6,33.5L303.8,36.4" stroke-opacity="0.6"/><path d="M246,116L158,72" stroke="#E0B400" stroke-width="3"/><circle cx="246" cy="116" r="4" fill="currentColor" stroke="none"/><circle cx="158" cy="72" r="4.5" fill="#E0B400" stroke="none"/><text x="254" y="134" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">(8, 2)</text><text x="146" y="76" text-anchor="end" font-size="13" fill="currentColor" stroke="none">(4, 4)</text><text x="216" y="88" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">2√5</text></svg>
<figcaption>Blow up a circle round (8, 2). It first touches the curve at the nearest point.</figcaption>
</figure>

:::skeleton Worked example: nearest point on a parabola (3 marks)
*Find the point on $x^2=4y$ nearest to $(8,2)$, and the distance.*

$D^2=(x-8)^2+\left(\dfrac{x^2}{4}-2\right)^2=Z$ [1]

$\dfrac{dZ}{dx}=2(x-8)+x\left(\dfrac{x^2}{4}-2\right)=\dfrac{x^3}{4}-16=0$, so $x=4$, $y=4$ [1]

$\dfrac{d^2Z}{dx^2}=\dfrac{3x^2}{4}=12>0$: least. Point $\boxed{(4,4)}$, distance $\sqrt{16+4}=\boxed{2\sqrt5}$ [1]
:::

```ng-numerical
id: num-nearest
title: How near does the curve come?
question: Find the shortest distance from the point $({{c}},0)$ to the curve $y^2=4x$.
var: c | 3 | 12 | 1
answer: 2*sqrt(c-1)
dp: 2
step: $Z=(x-{{c}})^2+4x$, so $Z'=2(x-{{c}})+4=0$ and $x={{c-2:0}}$; $Z''=2>0$.
step: $Z=4+{{4*(c-2):0}}={{4*(c-1):0}}$, so the distance is $\sqrt{ {{4*(c-1):0}} }=$ **{{2*sqrt(c-1):2}}**
```

**In one breath:** Write the squared distance in one variable and find its least value. The root comes last.

## Price, profit and the case study

*NCERT Example 37 · Exercise 6.3, Q 6*

Raise the price and each buyer pays more, but fewer buy. This tug of war is a favourite case study: 1 + 1 + 2 marks.

:::skeleton Worked example: the best ticket price (4 marks)
*400 people buy a ₹50 ticket. Each ₹1 rise loses 5 buyers. What price brings in the most?*

Rise $x$: price $50+x$, buyers $400-5x$ [1]

$R(x)=(50+x)(400-5x)=20000+150x-5x^2$ [1]

$R'(x)=150-10x=0$, so $x=15$; $R''=-10<0$: maximum [1]

Price $\boxed{₹65}$, 325 buyers, $\boxed{₹21{,}125}$ in place of ₹20,000 [1]
:::

:::tip Answer the question asked
Is it the rise, the price, the number of buyers or the money? Here $x=15$ is none of the last three.
:::

```ng-numerical
id: num-ticket
title: Another ticket
question: {{n}} people buy a ticket at ₹{{p}}. Each ₹1 rise loses 5 buyers. By how many rupees should the price rise for the greatest revenue?
var: n | 300 | 500 | 50
var: p | 20 | 40 | 10
answer: (n/5-p)/2
unit: ₹
dp: 0
tol: 0.01
step: $R=({{p}}+x)({{n}}-5x)$, so $R'={{n-5*p:0}}-10x$.
step: $x=\dfrac{ {{n-5*p:0}} }{10}=$ **₹{{(n/5-p)/2:0}}**, and $R''=-10<0$.
```

**In one breath:** Price up, buyers down: multiply, differentiate, and answer in the words of the question.

## Drawings to have ready

*For rate and maxima questions, the figure is the first mark.*

```ng-draw
id: draw-cone-tank
title: Draw water in a conical tank
svg: ref: notes#ch06-cone-tank
time: 3
```

```ng-draw
id: draw-cylinder-sphere
title: Draw a cylinder inside a sphere, with the triangle
svg: ref: notes#ch06-cylinder-sphere
time: 3
```

```ng-draw
id: draw-shadow
title: Draw the lamp and the shadow
svg: ref: notes#ch06-shadow
time: 2
```

```ng-explain
id: explain-three-readings
prompt: Take one curve of your own. In three lines, say what the size, the sign and the zeros of its derivative tell you.
lines: 3
```

Not in boards 2026–27: tangents and normals, approximations.

**In one breath:** Draw first and name every length. The equation is then already on the page.
