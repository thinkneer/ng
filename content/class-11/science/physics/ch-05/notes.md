# Ch 5 · Work, Energy and Power

Forces explain motion moment by moment. This chapter keeps an **account** instead. Energy is never made and never lost; it only changes hands. So one question solves every problem here: **who gave energy, who took it, and where is it now?**

:::tip You need from earlier
- **Splitting an arrow into parts** (Chapter 3).
- **v² = u² + 2as** and the area under a graph (Chapter 2).
- **Net force, friction, momentum, a = v²/R** (Chapter 4).
- **F = −kx for a spring** (Chapter 4).
:::

*Read alongside [NCERT Physics Part I, Chapter 5](https://ncert.nic.in/textbook/pdf/keph105.pdf). Gold is always energy that has been handed over. We use g = 10 m s⁻².*

## Six puzzles

<figure class="fig" id="six">
<svg viewBox="0 0 340 230" role="img" aria-label="Six puzzles: a bag held still, two braking cars, three slides, a pendulum, a loop, a small ball on a big ball" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="6" y="6" width="104" height="106" rx="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.05"/><circle cx="19" cy="19" r="9" fill="currentColor" stroke="none"/><text x="19" y="23" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">1</text><path d="M16,90L100,90" stroke-width="1.6"/><path d="M18,96L24,90M30,96L36,90M42,96L48,90M54,96L60,90M66,96L72,90M78,96L84,90M90,96L96,90" stroke-width="0.7"/><circle cx="46" cy="44.5" r="4.5" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M46,49L46,67" stroke-width="2"/><path d="M46,67L41,90" stroke-width="2"/><path d="M46,67L51,90" stroke-width="2"/><path d="M46,52L62,58" stroke-width="2"/><path d="M46,52L58,62" stroke-width="2"/><rect x="60" y="56" width="22" height="20" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><text x="71" y="70" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">20</text><text x="66" y="28" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">one minute:</text><text x="58" y="108" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">work = ?</text><rect x="118" y="6" width="104" height="106" rx="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.05"/><circle cx="131" cy="19" r="9" fill="currentColor" stroke="none"/><text x="131" y="23" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">2</text><path d="M126,58L216,58" stroke-width="1.2"/><path d="M126,54.6L126.5,52.1L131.9,51.7L135.2,49.2L144.9,49.2L147.8,51.7L152.5,52.5L152.9,54.6Z" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.35"/><circle cx="131.5" cy="56.1" r="1.9" fill="currentColor" stroke="none"/><circle cx="147.4" cy="56.1" r="1.9" fill="currentColor" stroke="none"/><path d="M156,52L166,52" stroke-width="2"/><path d="M172,52L163,56.1L163,47.9Z" stroke="none" fill="currentColor"/><text x="190" y="50" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">v</text><path d="M126,92L216,92" stroke-width="1.2"/><path d="M126,88.6L126.5,86.1L131.9,85.7L135.2,83.2L144.9,83.2L147.8,85.7L152.5,86.5L152.9,88.6Z" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.35"/><circle cx="131.5" cy="90.1" r="1.9" fill="currentColor" stroke="none"/><circle cx="147.4" cy="90.1" r="1.9" fill="currentColor" stroke="none"/><path d="M156,86L178,86" stroke-width="2"/><path d="M184,86L175,90.1L175,81.9Z" stroke="none" fill="currentColor"/><text x="202" y="84" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">2v</text><text x="180" y="28" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">to stop: 2 ×?</text><text x="170" y="108" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">or more?</text><rect x="230" y="6" width="104" height="106" rx="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.05"/><circle cx="243" cy="19" r="9" fill="currentColor" stroke="none"/><text x="243" y="23" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">3</text><path d="M240,40L262,88H326" stroke-width="1.6"/><path d="M240,40L300,88" stroke-width="1.6" class="u"/><path d="M240,40C262,44 258,66 276,62S292,84 318,88" stroke-width="1.6" stroke-dasharray="4 3"/><circle cx="240" cy="35" r="4" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.6"/><text x="288" y="28" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">which slide</text><text x="294" y="41" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">is fastest?</text><rect x="6" y="118" width="104" height="106" rx="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.05"/><circle cx="19" cy="131" r="9" fill="currentColor" stroke="none"/><text x="19" y="135" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">4</text><path d="M64,124L30,186" stroke-width="1.4"/><circle cx="27" cy="192" r="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.5"/><path d="M64,124L64,196" stroke-width="1" stroke-dasharray="3 3"/><path d="M32,200Q64,214 100,190" stroke-width="1" stroke-dasharray="3 3"/><circle cx="18" cy="187.1" r="3.1" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M18,190.1L18,202.4" stroke-width="2"/><path d="M18,202.4L14.6,218" stroke-width="2"/><path d="M18,202.4L21.4,218" stroke-width="2"/><text x="84" y="150" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">let go:</text><text x="80" y="164" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">safe?</text><rect x="118" y="118" width="104" height="106" rx="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.05"/><circle cx="131" cy="131" r="9" fill="currentColor" stroke="none"/><text x="131" y="135" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">5</text><path d="M128,158L142,196Q148,210 160,210" stroke-width="1.6"/><circle cx="186" cy="184" r="26" stroke-width="1.6"/><path d="M160,210L216,210" stroke-width="1.6"/><circle cx="132" cy="154" r="4" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.6"/><path d="M138,158L216,158" stroke-width="0.9" stroke-dasharray="3 3"/><text x="178" y="138" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">high enough?</text><rect x="230" y="118" width="104" height="106" rx="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.05"/><circle cx="243" cy="131" r="9" fill="currentColor" stroke="none"/><text x="243" y="135" font-size="11.5" text-anchor="middle" font-weight="bold" fill="var(--surface, #fff)" stroke="none">6</text><circle cx="268" cy="186" r="17" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.25"/><circle cx="268" cy="163" r="6" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.6"/><path d="M240,204L300,204" stroke-width="1.6"/><path d="M284,176L284,190" stroke-width="2"/><path d="M284,196L279.9,187L288.1,187Z" stroke="none" fill="currentColor"/><text x="291" y="134" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">how high will</text><text x="305" y="150" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">the small</text><text x="308" y="163" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">one fly?</text>
</svg>
<figcaption>Six puzzles. Guess first.</figcaption>
</figure>

1. You hold a 20 kg bag still for one minute. How much work do you do on it?
2. A car goes twice as fast. How much farther does it need to stop?
3. Three smooth slides have the same height. On which do you arrive fastest?
4. A heavy ball on a rope is let go from the tip of your nose. Is it safe to stand still?
5. A block slides down from exactly the height of a loop. Does it get round?
6. A small ball lies on a big one, and both fall 1 m. How high can the small one jump?

```ng-explain
id: six-guess
prompt: On paper, write 1 to 6 with a guess for each. Leave a line free under every guess.
lines: 3
answer: Keep the page. The section “The six puzzles, answered” returns to all of them.
```

**In one breath:** Who gave, who took, where is it now?

## Multiplying two arrows

<figure class="fig" id="dot">
<svg viewBox="0 0 340 170" role="img" aria-label="Two arrows A and B from one point with the angle theta; the shadow of B on A is B cos theta" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M50,130L300,130" stroke-width="1"/><path d="M50,130L284,130" stroke-width="2.4"/><path d="M290,130L281,134.1L281,125.9Z" stroke="none" fill="currentColor"/><path d="M50,130L184.9,49.1" stroke-width="2.4" class="u"/><path d="M190,46L184.4,54.1L180.2,47.1Z" stroke="none" class="uf" fill="currentColor"/><path d="M190,46L190,130" stroke-width="1" stroke-dasharray="4 3"/><path d="M182,130V122H190" stroke-width="1"/><path d="M90,130A40,40 0 0 0 84.3,109.4" stroke-width="1.2"/><text x="104" y="120" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">θ</text><text x="196" y="42" font-size="14" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">B</text><text x="296" y="126" font-size="14" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">A</text><path d="M50,144L190,144" stroke-width="1.2"/><path d="M50,140L50,148" stroke-width="1.2"/><path d="M190,140L190,148" stroke-width="1.2"/><text x="120" y="160" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">B cos θ</text>
</svg>
<figcaption>The shadow of B on A, times A: that is A·B.</figcaption>
</figure>

One tool first. Two vectors can be multiplied so that a plain number comes out: the **scalar product** or **[[dot product|dot-product]]**.

:::formula Scalar product
$$\vec A\cdot\vec B=AB\cos\theta$$

One arrow, times the shadow of the other on it.
:::

It does not matter which arrow casts the shadow: $\vec A\cdot\vec B=\vec B\cdot\vec A$. The result is a **[[scalar]]**: it has a sign, but no direction. Arrows at right angles cast no shadow on each other, so their product is zero.

```ng-fill
id: dot-signs
title: Two arrows of 4 and 5 units
cols: Angle between them | Dot product
row: 0° | [[20]]
row: 60° | [[10]]
row: 90° | [[0]]
row: 180° | [[−20]]
```

**In one breath:** A·B = AB cos θ, a number and not an arrow.

## The dot product from components

For unit vectors $\hat i\cdot\hat i=1$ (same direction) and $\hat i\cdot\hat j=0$ (right angles). So all mixed terms drop out:

:::formula Dot product in components
$$\vec A\cdot\vec B=A_xB_x+A_yB_y+A_zB_z$$

$$\vec A\cdot\vec A=A^2$$
:::

This finds the angle between two arrows without a protractor.

:::skeleton Angle between two vectors
$\vec A=2\hat i+\hat j+2\hat k,\quad\vec B=3\hat i+4\hat k$

$\vec A\cdot\vec B=6+0+8=14$

$A=\sqrt{4+1+4}=3,\quad B=\sqrt{9+16}=5$

$$\cos\theta=\frac{14}{3\times5}=0.93$$

$$\boxed{\theta\approx21^\circ}$$

Shadow of $\vec A$ on $\vec B$: 14 ÷ 5 = 2.8 units.
:::

```ng-numerical
id: dot-num
title: Dot product with fresh numbers
question: Find $\vec A\cdot\vec B$ for $\vec A={{a}}\,\hat i+{{b}}\,\hat j$ and $\vec B={{c}}\,\hat i+{{d}}\,\hat j$.
var: a | 1 | 6 | 1
var: b | 1 | 6 | 1
var: c | 1 | 6 | 1
var: d | 1 | 6 | 1
answer: a*c+b*d
dp: 0
tol: 1
step: Matching parts only: ${{a}}\times{{c}}+{{b}}\times{{d}}$
step: $={{a*c}}+{{b*d}}=$ **{{a*c+b*d}}**
```

**In one breath:** Multiply matching parts, then add.

## What work means

```ng-figure
id: pull
title: Pulling a suitcase
svg:
<svg viewBox="0 0 340 196" role="img" aria-label="A person pulls a suitcase with force F at an angle theta; the suitcase moves a distance d along the floor" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,150L320,150" stroke-width="1.6"/><path d="M22,156L28,150M34,156L40,150M46,156L52,150M58,156L64,150M70,156L76,150M82,156L88,150M94,156L100,150M106,156L112,150M118,156L124,150M130,156L136,150M142,156L148,150M154,156L160,150M166,156L172,150M178,156L184,150M190,156L196,150M202,156L208,150M214,156L220,150M226,156L232,150M238,156L244,150M250,156L256,150M262,156L268,150M274,156L280,150M286,156L292,150M298,156L304,150M310,156L316,150" stroke-width="0.7"/><circle cx="232" cy="73.6" r="7.6" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M232,81.1L226,111.4" stroke-width="2"/><path d="M226,111.4L213.6,150" stroke-width="2"/><path d="M226,111.4L230.4,150" stroke-width="2"/><path d="M231,86.2L196,98" stroke-width="2"/><rect x="96" y="112" width="48" height="32" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.25"/><circle cx="106" cy="147" r="3" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="1"/><circle cx="134" cy="147" r="3" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="1"/><circle cx="144" cy="118" r="3" fill="currentColor" stroke="none"/><path d="M144,118L196,98" stroke-width="1.4"/><path d="M144,118L194.4,98.7" stroke-width="2.4" class="u"/><path d="M200,96.5L193.1,103.6L190.1,95.9Z" stroke="none" class="uf" fill="currentColor"/><text x="178" y="88" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">F</text><path d="M144,118L204,118" stroke-width="1" stroke-dasharray="3 3"/><text x="214" y="113" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">θ</text><path d="M150,174L274,174" stroke-width="2.4"/><path d="M280,174L271,178.1L271,169.9Z" stroke="none" fill="currentColor"/><text x="214" y="190" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">d</text><path d="M120,112L120,72" stroke-width="2"/><path d="M120,66L124.1,75L115.9,75Z" stroke="none" fill="currentColor"/><text x="108" y="72" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">N</text><path d="M120,144L120,180" stroke-width="2"/><path d="M120,186L115.9,177L124.1,177Z" stroke="none" fill="currentColor"/><text x="92" y="180" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">mg</text>
</svg>
caption: F pulls up and forwards. The case moves only forwards.
part: 174, 104 | The pull F | Only its forward part, F cos θ, does work.
part: 250, 174 | Displacement d | The way the case has moved while the force acted.
part: 120, 97 | Normal force N | At right angles to d: no work.
part: 120, 166 | Weight mg | Also at right angles to d: no work.
```

In physics **[[work]]** has one exact meaning: a force acts **while** the body moves, and only the part of the force **along** the [[displacement]] counts.

:::formula Work of a constant force
$$W=\vec F\cdot\vec d=Fd\cos\theta$$

Unit: 1 [[joule]] = 1 N m. Dimensions: [ML²T⁻²]
:::

One joule lifts a 100 g apple by one metre.

```ng-numerical
id: pull-num
title: Work of a slanting pull
question: A suitcase is pulled with {{F}} N at 60° to the floor and moves {{d}} m. How much work does the pull do?
var: F | 20 | 80 | 10
var: d | 5 | 30 | 5
answer: F*d/2
unit: J
dp: 0
tol: 1
step: $W=Fd\cos60^\circ={{F}}\times{{d}}\times0.5$
step: $W=$ **{{F*d/2:0}} J**
```

**In one breath:** Work = part of the force along the way × the way.

## When the work is zero

<figure class="fig" id="zero">
<svg viewBox="0 0 340 160" role="img" aria-label="Three cases of zero work: pushing a wall, a block gliding on ice, the Moon on its circle" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M96,30L96,110" stroke-width="1.8"/><path d="M90,38L96,32M90,50L96,44M90,62L96,56M90,74L96,68M90,86L96,80M90,98L96,92" stroke-width="0.7"/><path d="M10,110L96,110" stroke-width="1.6"/><path d="M12,116L18,110M24,116L30,110M36,116L42,110M48,116L54,110M60,116L66,110M72,116L78,110M84,116L90,110" stroke-width="0.7"/><circle cx="72" cy="53.6" r="5.6" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M72,59.2L64.8,81.5" stroke-width="2"/><path d="M64.8,81.5L53.8,110" stroke-width="2"/><path d="M64.8,81.5L66.2,110" stroke-width="2"/><path d="M70.8,62.9L95,66" stroke-width="2"/><path d="M70.8,62.9L95,72" stroke-width="2"/><text x="54" y="140" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">d = 0</text><path d="M114,14L114,136" stroke-width="0.8" stroke-dasharray="2 4"/><path d="M124,110L216,110" stroke-width="1.6"/><rect x="136" y="94" width="26" height="16" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.5"/><path d="M166,102L200,102" stroke-width="2.2"/><path d="M206,102L197,106.1L197,97.9Z" stroke="none" fill="currentColor"/><path d="M149,94L149,72" stroke-width="2" class="u"/><path d="M149,66L153.1,75L144.9,75Z" stroke="none" class="uf" fill="currentColor"/><path d="M149,110L149,128" stroke-width="2" class="u"/><path d="M149,134L144.9,125L153.1,125Z" stroke="none" class="uf" fill="currentColor"/><text x="186" y="92" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">v</text><text x="170" y="154" font-size="10.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">across, not along</text><path d="M226,14L226,136" stroke-width="0.8" stroke-dasharray="2 4"/><circle cx="284" cy="72" r="16" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.2"/><text x="284" y="76" font-size="9.8" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Earth</text><circle cx="284" cy="72" r="44" stroke-width="1"/><circle cx="315.1" cy="40.9" r="6" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.6"/><path d="M311,45L302.2,53.8" stroke-width="2" class="u"/><path d="M298,58L301.5,48.7L307.3,54.5Z" stroke="none" class="uf" fill="currentColor"/><path d="M315,41L294.2,20.2" stroke-width="2"/><path d="M290,16L299.3,19.5L293.5,25.3Z" stroke="none" fill="currentColor"/><text x="306" y="17" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">d</text><text x="286" y="140" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">at right angles</text>
</svg>
<figcaption>Three ways to do no work.</figcaption>
</figure>

Three cases, all favourites in tests:

- **Nothing moves** (d = 0): you push a wall, or hold a bag.
- **No force along the way:** a puck gliding on smooth ice.
- **Force at right angles:** the pull of the Earth on the Moon, if its path is a circle.

Then why does your arm tire? Muscle fibres hold a load only by gripping, letting go and gripping again. That uses energy from food and ends as heat **inside** you. The bag gets none of it.

```ng-fill
id: zero-fill
title: Work on the body?
cols: Force | Work
row: weight of a trolley on a level floor | [[zero: at right angles]]
row: a porter’s push up on a trunk, walking on the level | [[zero: at right angles]]
row: weight of a falling mango | [[positive]]
row: tension in the string of a pendulum | [[zero: at right angles]]
```

**In one breath:** No motion, no force along it, or a right angle: no work.

## Plus and minus

<figure class="fig" id="sign">
<svg viewBox="0 0 340 142" role="img" aria-label="Force along the motion gives plus F d, across it zero, against it minus F d" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="6" y="6" width="104" height="112" rx="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.04"/><path d="M16,78L100,78" stroke-width="1.4"/><rect x="45" y="58" width="26" height="20" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.3"/><path d="M71,68L96,68" stroke-width="2.6" class="u"/><path d="M102,68L93,72.1L93,63.9Z" stroke="none" class="uf" fill="currentColor"/><text x="88" y="58" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">F</text><path d="M42,90L74,90" stroke-width="1.8"/><path d="M80,90L71,94.1L71,85.9Z" stroke="none" fill="currentColor"/><text x="90" y="94" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">d</text><text x="58" y="111" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">W = +Fd</text><text x="58" y="134" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">speeds up</text><rect x="118" y="6" width="104" height="112" rx="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.04"/><path d="M128,78L212,78" stroke-width="1.4"/><rect x="157" y="58" width="26" height="20" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.3"/><path d="M170,58L170,32" stroke-width="2.6" class="u"/><path d="M170,26L174.1,35L165.9,35Z" stroke="none" class="uf" fill="currentColor"/><text x="184" y="36" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">F</text><path d="M154,90L186,90" stroke-width="1.8"/><path d="M192,90L183,94.1L183,85.9Z" stroke="none" fill="currentColor"/><text x="202" y="94" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">d</text><text x="170" y="111" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">W = 0</text><text x="170" y="134" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">only turns</text><rect x="230" y="6" width="104" height="112" rx="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.04"/><path d="M240,78L324,78" stroke-width="1.4"/><rect x="269" y="58" width="26" height="20" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.3"/><path d="M269,68L244,68" stroke-width="2.6" class="u"/><path d="M238,68L247,63.9L247,72.1Z" stroke="none" class="uf" fill="currentColor"/><text x="252" y="58" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">F</text><path d="M266,90L298,90" stroke-width="1.8"/><path d="M304,90L295,94.1L295,85.9Z" stroke="none" fill="currentColor"/><text x="314" y="94" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">d</text><text x="282" y="111" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">W = −Fd</text><text x="282" y="134" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">slows down</text>
</svg>
<figcaption>The same force, three directions, three signs.</figcaption>
</figure>

The sign tells who gives. **Positive** work: the force helps, and the body gains energy. **Negative** work: the force opposes, and the body loses energy.

```ng-mnemonic
id: help-hold
title: The sign of work
trick: **H**elps → plus, **H**inders → minus, **H**its sideways → zero
meaning: Compare the force with the direction of motion: with it, against it, across it.
prompt: A force makes 120° with the displacement. Is its work positive or negative?
```

```ng-fill
id: signs-fill
title: Plus or minus?
cols: Work done | Sign
row: by you on a bucket you lift | [[+]]
row: by gravity on that bucket | [[−]]
row: by friction on a box sliding down | [[−]]
row: by the air on a swinging pendulum | [[−]]
row: by static friction on a box carried along by a truck speeding up | [[+]]
```

**In one breath:** With the motion plus, against it minus.

## Always say by whom, on whom

“Find the work” is half a question. Work is done **by** one force **on** one body over **its** displacement.

A cyclist brakes and skids 8 m. The road pushes the cycle back with 150 N, so the road does −1200 J on the cycle. By the third law the cycle pushes the road forwards with 150 N. But the road does not move: the cycle does **zero** work on the road.

:::tip Forces cancel, works need not
Partner forces are equal and opposite. Their works are not, because the two bodies can move by different amounts.
:::

```ng-explain
id: skid-check
prompt: The cycle lost 1200 J and the road gained none as work. Where are they?
lines: 2
answer: In heat: the tyre and the strip of road under it have become warmer.
```

**In one breath:** One force, one body, its own displacement.

## Energy of motion

What does work buy? Take a constant net force and v² − u² = 2as. Multiply by m/2:

$$\tfrac12mv^2-\tfrac12mu^2=mas=Fs$$

On the right stands work. So on the left must stand what it has changed:

:::formula Kinetic energy
$$K=\tfrac12mv^2$$

A scalar, never negative. Unit: joule
:::

**[[Kinetic energy|kinetic-energy]]** is what a body has because it moves, and what it can hand over while it stops.

<figure class="fig" id="squares">
<svg viewBox="0 0 340 140" role="img" aria-label="Kinetic energy as squares: speed v one tile, 2v four tiles, 3v nine tiles" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="20" y="86" width="24" height="24" rx="2" stroke-width="1.2" stroke="#E0B400" fill="#E0B400" fill-opacity="0.45"/><text x="32" y="132" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">v</text><text x="32" y="78" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">1 K</text><rect x="74" y="86" width="24" height="24" rx="2" stroke-width="1.2" stroke="#E0B400" fill="#E0B400" fill-opacity="0.45"/><rect x="100" y="86" width="24" height="24" rx="2" stroke-width="1.2" stroke="#E0B400" fill="#E0B400" fill-opacity="0.45"/><rect x="74" y="60" width="24" height="24" rx="2" stroke-width="1.2" stroke="#E0B400" fill="#E0B400" fill-opacity="0.45"/><rect x="100" y="60" width="24" height="24" rx="2" stroke-width="1.2" stroke="#E0B400" fill="#E0B400" fill-opacity="0.45"/><text x="99" y="132" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">2v</text><text x="99" y="52" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">4 K</text><rect x="168" y="86" width="24" height="24" rx="2" stroke-width="1.2" stroke="#E0B400" fill="#E0B400" fill-opacity="0.45"/><rect x="194" y="86" width="24" height="24" rx="2" stroke-width="1.2" stroke="#E0B400" fill="#E0B400" fill-opacity="0.45"/><rect x="220" y="86" width="24" height="24" rx="2" stroke-width="1.2" stroke="#E0B400" fill="#E0B400" fill-opacity="0.45"/><rect x="168" y="60" width="24" height="24" rx="2" stroke-width="1.2" stroke="#E0B400" fill="#E0B400" fill-opacity="0.45"/><rect x="194" y="60" width="24" height="24" rx="2" stroke-width="1.2" stroke="#E0B400" fill="#E0B400" fill-opacity="0.45"/><rect x="220" y="60" width="24" height="24" rx="2" stroke-width="1.2" stroke="#E0B400" fill="#E0B400" fill-opacity="0.45"/><rect x="168" y="34" width="24" height="24" rx="2" stroke-width="1.2" stroke="#E0B400" fill="#E0B400" fill-opacity="0.45"/><rect x="194" y="34" width="24" height="24" rx="2" stroke-width="1.2" stroke="#E0B400" fill="#E0B400" fill-opacity="0.45"/><rect x="220" y="34" width="24" height="24" rx="2" stroke-width="1.2" stroke="#E0B400" fill="#E0B400" fill-opacity="0.45"/><text x="206" y="132" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">3v</text><text x="206" y="26" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">9 K</text><path d="M10,114L330,114" stroke-width="1.4"/><text x="296" y="84" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">speed</text><text x="296" y="99" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">counts twice</text>
</svg>
<figcaption>Twice the speed, four times the energy.</figcaption>
</figure>

```ng-numerical
id: ke-num
title: A runner’s kinetic energy
question: A runner of {{m}} kg goes at {{v}} m s⁻¹. What is the kinetic energy?
var: m | 40 | 70 | 5
var: v | 2 | 8 | 1
answer: 0.5*m*v*v
unit: J
dp: 0
tol: 1
step: $K=\tfrac12\times{{m}}\times{{v}}^2$
step: $K=$ **{{0.5*m*v*v:0}} J**
```

**In one breath:** K = ½mv²: speed counts twice.

## The work–energy theorem

<figure class="fig" id="account">
<svg viewBox="0 0 340 174" role="img" aria-label="Energy account of a falling ball: gravity gives 100 joules, the air takes 36, 64 joules of kinetic energy remain" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,150L326,150" stroke-width="1.4"/><text x="38" y="142" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">0 J</text><text x="38" y="166" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">K at start</text><rect x="82" y="40" width="44" height="110" rx="1" stroke-width="1.2" stroke="#E0B400" fill="#E0B400" fill-opacity="0.6"/><text x="104" y="34" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+100 J</text><text x="104" y="166" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">gravity</text><rect x="160" y="40" width="44" height="39.6" rx="1" stroke-width="1.2" stroke="#E0B400" fill="#E0B400" fill-opacity="0.0"/><path d="M160,79.6L204,40M160,66L189,40M175,79.6L204,53" stroke-width="1" stroke="#E0B400"/><text x="182" y="34" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−36 J</text><text x="182" y="166" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">air</text><path d="M126,40L160,40" stroke-width="0.9" stroke-dasharray="3 3"/><path d="M204,79.6L246,79.6" stroke-width="0.9" stroke-dasharray="3 3"/><rect x="246" y="79.6" width="44" height="70.4" rx="1" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.35"/><text x="268" y="73.6" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">64 J</text><text x="268" y="166" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">K at the end</text>
</svg>
<figcaption>A 0.5 kg ball falls 20 m. Gravity pays in, the air takes out.</figcaption>
</figure>

:::formula Work–energy theorem
$$K_f-K_i=W_{\text{net}}$$

The change in kinetic energy of a body equals the work done on it by the **net** force: by **all** forces together.
:::

This **[[work–energy theorem|work-energy-theorem]]** even finds forces nobody can calculate, such as the drag of the air.

:::skeleton Work done by the air
**Given:** m = 0.5 kg, h = 20 m, start from rest, v = 16 m s⁻¹ at the ground

**Gravity:** mgh = 0.5 × 10 × 20 = +100 J

**Change of K:** ½ × 0.5 × 16² = 64 J

**Theorem:** 64 = 100 + W(air)

$$\boxed{W_{\text{air}}=-36\ \text{J}}$$
:::

```ng-video
id: video-theorem
title: Work and the work-energy principle | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=30o4omX5qfo
channel: khanacademymedicine
note: Then derive ½mv² − ½mu² = Fs on paper from v² − u² = 2as, without looking.
```

```ng-numerical
id: theorem-num
title: The drag on a drop of water
question: A drop of {{m}} g falls {{h}} m from rest and lands at 8 m s⁻¹. What work did the air do on it, in millijoules?
var: m | 0.05 | 0.2 | 0.05
var: h | 100 | 500 | 100
answer: m*32-m*10*h
unit: mJ
dp: 1
tol: 1
step: Gravity: ${{m:2}}\times10\times{{h}}={{m*10*h:0}}$ mJ
step: $\Delta K=\tfrac12\times{{m:2}}\times8^2={{m*32:1}}$ mJ
step: $W={{m*32:1}}-{{m*10*h:0}}=$ **{{m*32-m*10*h:1}} mJ**
```

**In one breath:** All works added = change of kinetic energy.

## Twice the speed

<figure class="fig" id="brake">
<svg viewBox="0 0 340 142" role="img" aria-label="Braking distance at 30, 60 and 90 km per hour: 7, 28 and 63 metres" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M6,39L6.8,35.3L14.7,34.7L19.6,31L33.9,31L38.2,34.7L45.1,35.9L45.7,39Z" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.35"/><circle cx="14.1" cy="41.2" r="2.8" fill="currentColor" stroke="none"/><circle cx="37.6" cy="41.2" r="2.8" fill="currentColor" stroke="none"/><path d="M6,44L336,44" stroke-width="1.2"/><text x="28" y="24" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">30 km/h</text><rect x="56" y="35" width="28" height="8" rx="1" stroke-width="1.2" stroke="#E0B400" fill="#E0B400" fill-opacity="0.75"/><text x="89" y="41" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">7 m</text><path d="M6,83L6.8,79.3L14.7,78.7L19.6,75L33.9,75L38.2,78.7L45.1,79.9L45.7,83Z" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.35"/><circle cx="14.1" cy="85.2" r="2.8" fill="currentColor" stroke="none"/><circle cx="37.6" cy="85.2" r="2.8" fill="currentColor" stroke="none"/><path d="M6,88L336,88" stroke-width="1.2"/><text x="28" y="68" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">60 km/h</text><rect x="56" y="79" width="112" height="8" rx="1" stroke-width="1.2" stroke="#E0B400" fill="#E0B400" fill-opacity="0.75"/><text x="173" y="85" font-size="12" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">28 m</text><path d="M6,127L6.8,123.3L14.7,122.7L19.6,119L33.9,119L38.2,122.7L45.1,123.9L45.7,127Z" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.35"/><circle cx="14.1" cy="129.2" r="2.8" fill="currentColor" stroke="none"/><circle cx="37.6" cy="129.2" r="2.8" fill="currentColor" stroke="none"/><path d="M6,132L336,132" stroke-width="1.2"/><text x="28" y="112" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">90 km/h</text><rect x="56" y="123" width="252" height="8" rx="1" stroke-width="1.2" stroke="#E0B400" fill="#E0B400" fill-opacity="0.75"/><text x="313" y="118" font-size="12" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">63 m</text>
</svg>
<figcaption>Braking only, μ = 0.5. The brakes must eat all the kinetic energy.</figcaption>
</figure>

Brakes must take away all of K. With a friction force μmg that is

$$\mu mg\,d=\tfrac12mv^2$$

$$d=\frac{v^2}{2\mu g}$$

Twice the speed, **four** times the distance. The mass drops out.

The same square is at work in a fall: from four times the height you land only twice as fast.

```ng-numerical
id: brake-num
title: How far do the brakes need?
question: A car goes at {{v}} m s⁻¹ and brakes with μ = 0.5. How far does it slide?
var: v | 10 | 30 | 2
answer: v*v/10
unit: m
dp: 1
tol: 1
step: $d=\dfrac{v^2}{2\mu g}=\dfrac{ {{v}}^2 }{10}$
step: $d=$ **{{v*v/10:1}} m**
```

**In one breath:** Braking distance grows with v².

## Kinetic energy or momentum?

<figure class="fig" id="pk">
<svg viewBox="0 0 340 140" role="img" aria-label="Two carts of 1 and 4 kilograms with the same momentum: 32 joules and 8 joules" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M16,60L330,60" stroke-width="1.6"/><path d="M18,66L24,60M30,66L36,60M42,66L48,60M54,66L60,60M66,66L72,60M78,66L84,60M90,66L96,60M102,66L108,60M114,66L120,60M126,66L132,60M138,66L144,60M150,66L156,60M162,66L168,60M174,66L180,60M186,66L192,60M198,66L204,60M210,66L216,60M222,66L228,60M234,66L240,60M246,66L252,60M258,66L264,60M270,66L276,60M282,66L288,60M294,66L300,60M306,66L312,60M318,66L324,60" stroke-width="0.7"/><path d="M16,128L330,128" stroke-width="1.6"/><path d="M18,134L24,128M30,134L36,128M42,134L48,128M54,134L60,128M66,134L72,128M78,134L84,128M90,134L96,128M102,134L108,128M114,134L120,128M126,134L132,128M138,134L144,128M150,134L156,128M162,134L168,128M174,134L180,128M186,134L192,128M198,134L204,128M210,134L216,128M222,134L228,128M234,134L240,128M246,134L252,128M258,134L264,128M270,134L276,128M282,134L288,128M294,134L300,128M306,134L312,128M318,134L324,128" stroke-width="0.7"/><rect x="40" y="36" width="30" height="14" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><circle cx="49" cy="55" r="5" stroke-width="1.2"/><circle cx="61" cy="55" r="5" stroke-width="1.2"/><path d="M12,40L32,40" stroke-width="2.4" class="u"/><path d="M38,40L29,44.1L29,35.9Z" stroke="none" class="uf" fill="currentColor"/><rect x="40" y="94" width="58" height="24" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><circle cx="49" cy="123" r="5" stroke-width="1.2"/><circle cx="89" cy="123" r="5" stroke-width="1.2"/><path d="M12,106L32,106" stroke-width="2.4" class="u"/><path d="M38,106L29,110.1L29,101.9Z" stroke="none" class="uf" fill="currentColor"/><text x="55" y="24" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">1 kg</text><text x="70" y="86" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">4 kg</text><text x="200" y="30" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">p = 8, v = 8</text><rect x="140" y="38" width="176" height="14" rx="1" stroke-width="1.2" stroke="#E0B400" fill="#E0B400" fill-opacity="0.65"/><text x="228" y="49" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">32 J</text><text x="200" y="98" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">p = 8, v = 2</text><rect x="140" y="106" width="44" height="14" rx="1" stroke-width="1.2" stroke="#E0B400" fill="#E0B400" fill-opacity="0.65"/><text x="162" y="117" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">8 J</text>
</svg>
<figcaption>Same push, same time. The light cart runs farther under the push.</figcaption>
</figure>

Both grow with m and v, yet they answer different questions. Force × **time** gives [[momentum]]. Force × **distance** gives kinetic energy.

:::formula Kinetic energy and momentum
$$K=\frac{p^2}{2m}\qquad p=\sqrt{2mK}$$
:::

Equal momentum: the **light** body has more K. Equal K: the **heavy** body has more p. That is why a bullet does harm and the gun’s recoil only a push.

```ng-explain
id: pk-check
prompt: A proton and an alpha particle (four times the mass) have the same kinetic energy. Compare their speeds and momenta.
lines: 2
answer: ½mv² equal, so the proton is √4 = 2 times faster. p = √(2mK), so the alpha particle has 2 times the momentum.
```

**In one breath:** K = p²/2m: same p, the lighter has more K.

## A force that changes

```ng-steps
id: strips
title: From strips to an area
svg:
<svg viewBox="0 0 340 146" role="img" aria-label="Force against position: five strips, twelve strips, and the whole area under the curve" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<g data-step="1"><rect x="14" y="54.5" width="18.4" height="49.5" rx="0" stroke-width="1" stroke="#E0B400" fill="#E0B400" fill-opacity="0.45"/><rect x="32.4" y="37.2" width="18.4" height="66.8" rx="0" stroke-width="1" stroke="#E0B400" fill="#E0B400" fill-opacity="0.45"/><rect x="50.8" y="27.5" width="18.4" height="76.5" rx="0" stroke-width="1" stroke="#E0B400" fill="#E0B400" fill-opacity="0.45"/><rect x="69.2" y="26.9" width="18.4" height="77.1" rx="0" stroke-width="1" stroke="#E0B400" fill="#E0B400" fill-opacity="0.45"/><rect x="87.6" y="35.4" width="18.4" height="68.6" rx="0" stroke-width="1" stroke="#E0B400" fill="#E0B400" fill-opacity="0.45"/><path d="M14,65.2L16.3,62.4L18.6,59.7L20.9,57L23.2,54.5L25.5,52L27.8,49.5L30.1,47.2L32.4,45L34.7,42.9L37,40.9L39.3,39L41.6,37.2L43.9,35.5L46.2,34L48.5,32.5L50.8,31.3L53.1,30.1L55.4,29.1L57.7,28.2L60,27.5L62.3,26.9L64.6,26.5L66.9,26.2L69.2,26L71.5,26L73.8,26.2L76.1,26.5L78.4,26.9L80.7,27.5L83,28.2L85.3,29.1L87.6,30.1L89.9,31.2L92.2,32.5L94.5,33.9L96.8,35.4L99.1,37.1L101.4,38.9L103.7,40.8L106,42.8" stroke-width="2"/><path d="M14,104L110,104" stroke-width="1.4"/><path d="M116,104L107,108.1L107,99.9Z" stroke="none" fill="currentColor"/><path d="M14,104L14,20" stroke-width="1.4"/><path d="M14,14L18.1,23L9.9,23Z" stroke="none" fill="currentColor"/><text x="26" y="22" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">F</text><text x="112" y="120" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">x</text><text x="60" y="138" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">5 strips</text></g><g data-step="2"><rect x="126" y="60.6" width="7.7" height="43.4" rx="0" stroke-width="1" stroke="#E0B400" fill="#E0B400" fill-opacity="0.45"/><rect x="133.7" y="52" width="7.7" height="52" rx="0" stroke-width="1" stroke="#E0B400" fill="#E0B400" fill-opacity="0.45"/><rect x="141.3" y="44.3" width="7.7" height="59.7" rx="0" stroke-width="1" stroke="#E0B400" fill="#E0B400" fill-opacity="0.45"/><rect x="149" y="37.7" width="7.7" height="66.3" rx="0" stroke-width="1" stroke="#E0B400" fill="#E0B400" fill-opacity="0.45"/><rect x="156.7" y="32.5" width="7.7" height="71.5" rx="0" stroke-width="1" stroke="#E0B400" fill="#E0B400" fill-opacity="0.45"/><rect x="164.3" y="28.8" width="7.7" height="75.2" rx="0" stroke-width="1" stroke="#E0B400" fill="#E0B400" fill-opacity="0.45"/><rect x="172" y="26.6" width="7.7" height="77.4" rx="0" stroke-width="1" stroke="#E0B400" fill="#E0B400" fill-opacity="0.45"/><rect x="179.7" y="26" width="7.7" height="78" rx="0" stroke-width="1" stroke="#E0B400" fill="#E0B400" fill-opacity="0.45"/><rect x="187.3" y="27.1" width="7.7" height="76.9" rx="0" stroke-width="1" stroke="#E0B400" fill="#E0B400" fill-opacity="0.45"/><rect x="195" y="29.7" width="7.7" height="74.3" rx="0" stroke-width="1" stroke="#E0B400" fill="#E0B400" fill-opacity="0.45"/><rect x="202.7" y="33.9" width="7.7" height="70.1" rx="0" stroke-width="1" stroke="#E0B400" fill="#E0B400" fill-opacity="0.45"/><rect x="210.3" y="39.5" width="7.7" height="64.5" rx="0" stroke-width="1" stroke="#E0B400" fill="#E0B400" fill-opacity="0.45"/><path d="M126,65.2L128.3,62.4L130.6,59.7L132.9,57L135.2,54.5L137.5,52L139.8,49.5L142.1,47.2L144.4,45L146.7,42.9L149,40.9L151.3,39L153.6,37.2L155.9,35.5L158.2,34L160.5,32.5L162.8,31.3L165.1,30.1L167.4,29.1L169.7,28.2L172,27.5L174.3,26.9L176.6,26.5L178.9,26.2L181.2,26L183.5,26L185.8,26.2L188.1,26.5L190.4,26.9L192.7,27.5L195,28.2L197.3,29.1L199.6,30.1L201.9,31.2L204.2,32.5L206.5,33.9L208.8,35.4L211.1,37.1L213.4,38.9L215.7,40.8L218,42.8" stroke-width="2"/><path d="M126,104L222,104" stroke-width="1.4"/><path d="M228,104L219,108.1L219,99.9Z" stroke="none" fill="currentColor"/><path d="M126,104L126,20" stroke-width="1.4"/><path d="M126,14L130.1,23L121.9,23Z" stroke="none" fill="currentColor"/><text x="172" y="138" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">12 strips</text></g><g data-step="3"><path d="M238,104L238,65.2L240.3,62.4L242.6,59.7L244.9,57L247.2,54.5L249.5,52L251.8,49.5L254.1,47.2L256.4,45L258.7,42.9L261,40.9L263.3,39L265.6,37.2L267.9,35.5L270.2,34L272.5,32.5L274.8,31.3L277.1,30.1L279.4,29.1L281.7,28.2L284,27.5L286.3,26.9L288.6,26.5L290.9,26.2L293.2,26L295.5,26L297.8,26.2L300.1,26.5L302.4,26.9L304.7,27.5L307,28.2L309.3,29.1L311.6,30.1L313.9,31.2L316.2,32.5L318.5,33.9L320.8,35.4L323.1,37.1L325.4,38.9L327.7,40.8L330,42.8L330,104Z" stroke-width="1" stroke="#E0B400" fill="#E0B400" fill-opacity="0.5"/><path d="M238,65.2L240.3,62.4L242.6,59.7L244.9,57L247.2,54.5L249.5,52L251.8,49.5L254.1,47.2L256.4,45L258.7,42.9L261,40.9L263.3,39L265.6,37.2L267.9,35.5L270.2,34L272.5,32.5L274.8,31.3L277.1,30.1L279.4,29.1L281.7,28.2L284,27.5L286.3,26.9L288.6,26.5L290.9,26.2L293.2,26L295.5,26L297.8,26.2L300.1,26.5L302.4,26.9L304.7,27.5L307,28.2L309.3,29.1L311.6,30.1L313.9,31.2L316.2,32.5L318.5,33.9L320.8,35.4L323.1,37.1L325.4,38.9L327.7,40.8L330,42.8" stroke-width="2"/><path d="M238,104L334,104" stroke-width="1.4"/><path d="M340,104L331,108.1L331,99.9Z" stroke="none" fill="currentColor"/><path d="M238,104L238,20" stroke-width="1.4"/><path d="M238,14L242.1,23L233.9,23Z" stroke="none" fill="currentColor"/><text x="284" y="138" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">the area</text></g>
</svg>
step: A changing force is nearly constant over a **short** step Δx. Its work there is a thin strip, F × Δx.
step: More and thinner strips fit the curve better.
step: In the limit they fill it exactly: the work is the **area under the F–x graph**.
```

:::formula Work of a changing force
$$W=\int_{x_i}^{x_f}F(x)\,dx$$

Area under the force–position graph
:::

```ng-numerical
id: area-num
title: A push that grows
question: A force grows evenly from 0 to {{F}} N while a box moves {{d}} m. How much work does it do?
var: F | 20 | 100 | 10
var: d | 2 | 8 | 1
answer: F*d/2
unit: J
dp: 0
tol: 1
step: The area is a triangle: $\tfrac12\times{{F}}\times{{d}}$
step: $W=$ **{{F*d/2:0}} J**
```

**In one breath:** Work is the area under force against position.

## Reading the area

<figure class="fig" id="trunk">
<svg viewBox="0 0 340 152" role="img" aria-label="Push of 80 newtons falling to 40 newtons over 12 metres; friction of minus 40 newtons" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M50,96.0L50,36.0L182,36.0L314,66.0L314,96.0Z" stroke-width="1" stroke="#E0B400" fill="#E0B400" fill-opacity="0.45"/><path d="M50,96.0L50,126.0L314,126.0L314,96.0Z" stroke-width="1" class="uf" fill="currentColor" fill-opacity="0.15"/><path d="M50,96L324,96" stroke-width="1.4"/><path d="M330,96L321,100.1L321,91.9Z" stroke="none" fill="currentColor"/><path d="M50,20L50,140" stroke-width="1.4"/><path d="M50,36.0L182,36.0L314,66.0" stroke-width="2.4"/><path d="M50,126L314,126" stroke-width="2.4"/><text x="44" y="40" font-size="11.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">80</text><text x="44" y="70" font-size="11.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">40</text><text x="44" y="130" font-size="11.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">−40</text><text x="182" y="110" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">6 m</text><text x="332" y="86" font-size="11" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">12 m</text><text x="120" y="70" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">push +840 J</text><text x="190" y="122" font-size="11" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none"></text><text x="200" y="144" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">friction −480 J</text><text x="52" y="14" font-size="11" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">force (N)</text>
</svg>
<figcaption>Above the axis: paid in. Below it: taken out.</figcaption>
</figure>

A boy pushes a crate with 80 N for 6 m. Then he tires, and his push sinks evenly to 40 N at 12 m. Friction is 40 N all the way.

- **Push:** 80 × 6 + ½(80 + 40) × 6 = 480 + 360 = **+840 J**
- **Friction:** −40 × 12 = **−480 J**
- **Net:** +360 J. This is the crate’s kinetic energy at 12 m.

An area **below** the axis counts as negative.

```ng-explain
id: trunk-check
prompt: At which place is the crate fastest, and why?
lines: 2
answer: At 12 m. Until there the push is larger than friction, so the net force still speeds it up. At 12 m they are equal.
```

**In one breath:** Areas above the axis add, areas below subtract.

## The theorem for any force

The theorem was found with a constant force. It holds for every force:

$$\frac{dK}{dt}=\frac{d}{dt}\left(\tfrac12mv^2\right)=mv\frac{dv}{dt}$$

But m dv/dt = F, and v = dx/dt. So

$$\frac{dK}{dt}=F\frac{dx}{dt}\;\Rightarrow\;dK=F\,dx$$

Add up from start to finish: $K_f-K_i=\int F\,dx=W$.

It is Newton’s second law, summed over distance. What is lost on the way: **time** and **direction**. The theorem tells how fast, not when and not where to.

```ng-derive
id: derive-wet
title: Prove the theorem for a changing force
prompt: Prove the work–energy theorem for a variable force in one dimension.
time: 6
check: $K=\tfrac12mv^2$, differentiated: $\dfrac{dK}{dt}=mv\dfrac{dv}{dt}$ | 1
check: Second law, $m\dfrac{dv}{dt}=F$, and $v=\dfrac{dx}{dt}$, so $dK=F\,dx$ | 1
check: Integrated from start to end: $K_f-K_i=\displaystyle\int_{x_i}^{x_f}F\,dx=W$ | 1
```

```ng-explain
id: root-check
prompt: A 0.5 kg body moves with v = 4x (SI units). What net work is done from x = 0 to x = 2 m?
lines: 2
answer: Only the ends matter. v goes from 0 to 8 m s⁻¹, so W = ½ × 0.5 × 64 = 16 J.
```

**In one breath:** dK = F dx, added up along the way.

## Work that is stored

Lift a book of mass m slowly by h. You do +mgh, gravity does −mgh, and K stays zero. Where is your work? Let go, and it comes back as motion. It was **stored** in the position of the book.

:::formula Gravitational potential energy
$$V(h)=mgh$$

In general $\Delta V=-W_{\text{of the force}}$
:::

**[[Potential energy|potential-energy]]** is stored by position or shape: a raised hammer, a drawn bow, a bent ruler. The zero is **your** choice: the floor, the table, the street. Only differences count, so choose once and keep to it.

```ng-numerical
id: mgh-num
title: Up the stairs
question: A girl of {{m}} kg climbs {{n}} steps, each 0.15 m high. By how much does her potential energy grow?
var: m | 35 | 65 | 5
var: n | 20 | 100 | 10
answer: m*10*n*0.15
unit: J
dp: 0
tol: 1
step: $h={{n}}\times0.15={{n*0.15:1}}$ m
step: $mgh={{m}}\times10\times{{n*0.15:1}}=$ **{{m*10*n*0.15:0}} J**
```

**In one breath:** Work done against gravity waits as mgh.

## The way does not matter

<figure class="fig" id="paths">
<svg viewBox="0 0 340 172" role="img" aria-label="Three ways from the ground A to a roof B at height h: a ramp, a lift and a winding way" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,160L326,160" stroke-width="1.6"/><rect x="268" y="60" width="58" height="100" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.12"/><circle cx="286" cy="52" r="4" fill="currentColor" stroke="none"/><text x="300" y="46" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">B</text><circle cx="50" cy="156" r="4" fill="currentColor" stroke="none"/><text x="38" y="150" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><path d="M50,156L286,52" stroke-width="2.2" class="u"/><path d="M50,156H286V52" stroke-width="2.2" stroke-dasharray="6 4"/><path d="M50,156C90,30 150,30 170,90S230,20 286,52" stroke-width="2.2"/><text x="118" y="40" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">wild way</text><text x="150" y="130" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">ramp</text><text x="176" y="151" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">walk, then lift</text><path d="M254,160L254,70" stroke-width="1.6"/><path d="M254,64L258.1,73L249.9,73Z" stroke="none" fill="currentColor"/><path d="M254,64L254,152" stroke-width="1.6"/><path d="M254,158L249.9,149L258.1,149Z" stroke="none" fill="currentColor"/><text x="242" y="92" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">h</text>
</svg>
<figcaption>Three ways up, one bill: mgh.</figcaption>
</figure>

Ramp, lift or wild way: from A to B gravity always does −mgh. Every piece sideways is at right angles to the weight and costs nothing.

Such a force is a **[[conservative force|conservative-force]]**. Three ways to say the same:

- its work depends only on the **end points**;
- its work round a **closed path** is zero;
- it has a potential energy V.

Gravity, the spring force and the electric force between charges are conservative.

```ng-explain
id: comet-check
prompt: The Sun pulls a comet partly forwards or backwards along its long, narrow path. Why is the total work over one full round still zero?
lines: 2
answer: Gravity is conservative. After one round the comet is back at the same point, so what it gained on the way in it paid back on the way out.
```

**In one breath:** End points decide, not the path.

## The force is the slope of V

If V is known, the force follows. From ΔV = −F Δx:

:::formula Force from potential energy
$$F=-\frac{dV}{dx}$$
:::

The minus sign means: the force points towards **lower** potential energy, as a ball on a hill is pushed downhill. For V = mgh it gives −mg: downwards, as it must be. Where V is level, there is no force: [[equilibrium]].

```ng-explain
id: slope-check
prompt: A body has V = 3x² (joules, x in metres). Find the force at x = 2 m and at x = −2 m. What does it always do?
lines: 2
answer: F = −6x: −12 N at 2 m and +12 N at −2 m. It always pushes back to x = 0, like a spring.
```

**In one breath:** Force is the downhill slope of V.

## One sum that stays

<figure class="fig" id="cliff">
<svg viewBox="0 0 340 160" role="img" aria-label="A ball falls from height H: potential energy V turns into kinetic energy K while the sum stays the same" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="100" y="40" width="26" height="80" rx="1" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.35"/><path d="M130,120L156,120" stroke-width="2" stroke="#E0B400"/><text x="113" y="134" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">V</text><text x="143" y="134" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">K</text><text x="128" y="152" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">at the top</text><rect x="180" y="80" width="26" height="40" rx="1" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.35"/><rect x="210" y="80" width="26" height="40" rx="1" stroke-width="1.2" stroke="#E0B400" fill="#E0B400" fill-opacity="0.65"/><text x="193" y="134" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">V</text><text x="223" y="134" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">K</text><text x="208" y="152" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">half way</text><path d="M260,120L286,120" stroke-width="2" class="u"/><rect x="290" y="40" width="26" height="80" rx="1" stroke-width="1.2" stroke="#E0B400" fill="#E0B400" fill-opacity="0.65"/><text x="273" y="134" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">V</text><text x="303" y="134" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">K</text><text x="288" y="152" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">at the ground</text><path d="M94,40L336,40" stroke-width="1" stroke-dasharray="4 3"/><text x="214" y="30" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">K + V: always the same</text><path d="M8,128V34H40V128" stroke-width="1.6" class="uf" fill="currentColor" fill-opacity="0.12"/><circle cx="56" cy="34" r="6" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.6"/><circle cx="56" cy="78" r="6" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.6"/><circle cx="56" cy="120" r="6" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.6"/><path d="M56,44L56,60" stroke-width="1.6"/><path d="M56,66L51.9,57L60.1,57Z" stroke="none" fill="currentColor"/><path d="M56,88L56,103" stroke-width="1.6"/><path d="M56,109L51.9,100L60.1,100Z" stroke="none" fill="currentColor"/><path d="M6,128L76,128" stroke-width="1.6"/><text x="24" y="84" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">H</text>
</svg>
<figcaption>What V loses, K gains.</figcaption>
</figure>

Gravity’s work is ΔK. It is also −ΔV. So ΔK + ΔV = 0:

:::formula Conservation of mechanical energy
$$K_i+V_i=K_f+V_f$$

if only conservative forces do work
:::

K + V is the **[[mechanical energy|mechanical-energy]]** E. For a ball dropped from H, at height h:

$$mgH=\tfrac12mv^2+mgh$$

At the top all is V, at the ground all is K. In between the shares change and the sum does not.

```ng-derive
id: derive-cliff
title: Show that E stays the same in free fall
prompt: A ball of mass m is dropped from a height H. Show that its mechanical energy is the same at the top, at a height h and at the ground.
time: 5
check: Top: K = 0, so E = mgH | 1
check: At height h: $v^2=2g(H-h)$, so $E=mg(H-h)+mgh=mgH$ | 1
check: At the ground: $v^2=2gH$, V = 0, so E = mgH. All three are equal | 1
```

```ng-numerical
id: cliff-num
title: Half way down
question: A ball falls from {{H}} m. How fast is it when it is still {{h}} m above the ground?
var: H | 20 | 80 | 10
var: h | 2 | 15 | 1
answer: sqrt(20*(H-h))
unit: m s⁻¹
dp: 1
tol: 1
step: $\tfrac12mv^2=mg(H-h)$, and the mass drops out
step: $v=\sqrt{2\times10\times{{H-h}}}=$ **{{sqrt(20*(H-h)):1}} m s⁻¹**
```

**In one breath:** What V loses, K gains.

## Three slides

<figure class="fig" id="slides">
<svg viewBox="0 0 340 176" role="img" aria-label="Three smooth slides of the same height: steep, gentle and wavy" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M14,150L330,150" stroke-width="1.6"/><path d="M14,40L62,150" stroke-width="2" class="u"/><path d="M14,40L14,150" stroke-width="1"/><circle cx="19" cy="33" r="6" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.6"/><path d="M112,40L210,150" stroke-width="2" class="u"/><path d="M112,40L112,150" stroke-width="1"/><circle cx="117" cy="33" r="6" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.6"/><path d="M226,40C262,44 246,96 272,92S290,140 320,150" stroke-width="2" class="u"/><path d="M226,40L226,150" stroke-width="1"/><circle cx="231" cy="33" r="6" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.6"/><path d="M10,40L330,40" stroke-width="0.9" stroke-dasharray="3 4"/><text x="30" y="168" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">steep</text><text x="160" y="168" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">gentle</text><text x="276" y="168" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">wavy</text><text x="172" y="22" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">same height h</text><text x="182" y="62" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">v = √(2gh)</text>
</svg>
<figcaption>Different lengths, different times, the same speed at the bottom.</figcaption>
</figure>

The slide pushes at right angles to the motion, so it does no work. Only gravity pays, and it pays mgh on every slide:

$$v=\sqrt{2gh}$$

The steep one is **quicker**, but not **faster** at the bottom.

```ng-explain
id: slides-check
prompt: Two children, 20 kg and 40 kg, slide down smooth slides of 1.8 m height, one steep and one gentle. Compare their speeds and their kinetic energies at the bottom.
lines: 2
answer: Both have √(2 × 10 × 1.8) = 6 m s⁻¹. The heavier child has twice the kinetic energy: 720 J and 360 J.
```

**In one breath:** Same height, same speed at the bottom.

## The ball and the nose

<figure class="fig" id="pend">
<svg viewBox="0 0 340 180" role="img" aria-label="A pendulum swings from the start to the same height on the other side; the tension T is always at right angles to the motion" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M130,18L210,18" stroke-width="1.6"/><path d="M132,24L138,18M144,24L150,18M156,24L162,18M168,24L174,18M180,24L186,18M192,24L198,18" stroke-width="0.7"/><path d="M170,18L86.4,117.6" stroke-width="1.4"/><path d="M170,18L170,148" stroke-width="1" stroke-dasharray="4 3"/><circle cx="86.4" cy="117.6" r="9" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.5"/><path d="M170,18L214.5,140.2" stroke-width="1.4"/><circle cx="214.5" cy="140.2" r="9" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.5"/><path d="M86.4,117.6A130,130 0 0 0 253.6,117.6" stroke-width="1.2" stroke-dasharray="3 4"/><circle cx="253.6" cy="117.6" r="9" stroke-width="1.2"/><path d="M214.5,140.2L198.7,96.9" stroke-width="2.4" class="u"/><path d="M196.7,91.3L203.6,98.4L195.9,101.2Z" stroke="none" class="uf" fill="currentColor"/><path d="M214.5,140.2L214.5,172.2" stroke-width="2.4"/><path d="M214.5,178.2L210.4,169.2L218.6,169.2Z" stroke="none" fill="currentColor"/><path d="M214.5,140.2L178.8,153.2" stroke-width="2.4"/><path d="M173.1,155.2L180.2,148.3L183,156Z" stroke="none" fill="currentColor"/><text x="214" y="100" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">T</text><text x="232.5" y="176.2" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">mg</text><text x="160" y="162" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">v</text><text x="72.4" y="101.6" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">start</text><text x="267.6" y="101.6" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">same height</text>
</svg>
<figcaption>T is always at right angles to the path. It does no work.</figcaption>
</figure>

The tension in the rope is always at right angles to the path: no work. So K + V is kept, and the ball can rise only to the height it came from. Your nose is safe, **if** you let go without a push and stand still.

```ng-video
id: video-nose
title: 1M40.10: Bowling Ball Nose Basher
youtube: https://www.youtube.com/watch?v=RlDERVoURCw
channel: Gerald Zani
note: Then sketch the swing and write K and V at both ends and at the lowest point.
```

```ng-numerical
id: pend-num
title: Speed at the lowest point
question: A pendulum of length {{L}} m is let go from the level position. It loses {{p}} % of its energy to the air on the way down. How fast is it at the lowest point?
var: L | 0.5 | 2 | 0.1
var: p | 5 | 20 | 5
answer: sqrt(20*L*(1-p/100))
unit: m s⁻¹
dp: 2
tol: 1
step: What is left: $\tfrac12v^2={{1-p/100:2}}\times gL$
step: $v=\sqrt{2\times{{1-p/100:2}}\times10\times{{L:1}}}=$ **{{sqrt(20*L*(1-p/100)):2}} m s⁻¹**
```

**In one breath:** The string only guides; gravity gives and takes.

## Round in a vertical circle

```ng-figure
id: circle
title: A bob in a vertical circle
svg:
<svg viewBox="0 0 340 216" role="img" aria-label="A bob on a string of length L in a vertical circle: lowest point A, side B, highest point C" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<circle cx="170" cy="112" r="78" stroke-width="1.6"/><circle cx="170" cy="112" r="2.5" fill="currentColor" stroke="none"/><circle cx="170" cy="190" r="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.6"/><circle cx="248" cy="112" r="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.6"/><circle cx="170" cy="34" r="8" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.6"/><path d="M170,112L170,182" stroke-width="1.2"/><path d="M170,112L240,112" stroke-width="1"/><path d="M170,112L170,42" stroke-width="1" stroke-dasharray="4 3"/><path d="M178,190L240,190" stroke-width="2.4"/><path d="M246,190L237,194.1L237,185.9Z" stroke="none" fill="currentColor"/><path d="M248,104L248,58" stroke-width="2.4"/><path d="M248,52L252.1,61L243.9,61Z" stroke="none" fill="currentColor"/><path d="M162,34L130,34" stroke-width="2.4"/><path d="M124,34L133,29.9L133,38.1Z" stroke="none" fill="currentColor"/><text x="152" y="208" font-size="13.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><text x="266" y="128" font-size="13.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">B</text><text x="188" y="26" font-size="13.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">C</text><text x="262" y="194" font-size="13.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">v₀</text><text x="268" y="66" font-size="13.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">v</text><text x="112" y="38" font-size="13.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">v</text><text x="206" y="126" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">L</text>
</svg>
caption: Fastest at A, slowest at C. How fast must it be at A to get round?
part: 170, 170 | Lowest point A | All energy is kinetic: K = ½mv₀².
part: 232, 134 | Side B | It has climbed L: v² = 3gL at least.
part: 170, 54 | Highest point C | It has climbed 2L: v² = gL at least.
```

**At the top** weight and tension both point to the centre. The slowest bob that still gets round needs no tension: the weight alone turns it.

$$mg=\frac{mv_C^2}{L}\;\Rightarrow\;v_C^2=gL$$

**Energy** from A to C, a climb of 2L:

$$\tfrac12mv_0^2=\tfrac12mv_C^2+2mgL$$

:::formula Least speeds in a vertical circle
$$v_A=\sqrt{5gL}$$

$$v_B=\sqrt{3gL}$$

$$v_C=\sqrt{gL}$$
:::

```ng-mnemonic
id: five-three-one
title: Speeds in a vertical circle
trick: **Five, three, one**, and the circle is done
meaning: v² = 5gL at the bottom, 3gL at the side, 1gL at the top.
prompt: Least v² at the bottom, side and top of a vertical circle?
```

```ng-draw
id: draw-circle
title: Draw the circle with its three points
svg: ref: notes#circle
time: 5
```

```ng-derive
id: derive-circle
title: Derive the least speed at the bottom
prompt: A bob on a light string of length L just completes a vertical circle. Derive its speeds at the lowest point, at the side and at the highest point.
time: 8
check: At the top T = 0: $mg=mv_C^2/L$, so $v_C=\sqrt{gL}$ | 1
check: Tension does no work, so K + V is conserved | 1
check: Bottom to top: $\tfrac12mv_0^2=\tfrac12mgL+2mgL$, so $v_0=\sqrt{5gL}$ | 2
check: Bottom to side: $\tfrac12mv_B^2=\tfrac52mgL-mgL$, so $v_B=\sqrt{3gL}$ | 1
```

```ng-explain
id: circle-check
prompt: The string breaks exactly at C. Which way does the bob go?
lines: 2
answer: It has the velocity √(gL), level. So it flies off like a ball thrown sideways from a height, on a parabola.
```

**In one breath:** The weight alone at the top, energy down to the bottom.

## How hard does the string pull?

At the bottom the tension must carry the bob **and** turn it:

$$T_A-mg=\frac{mv_0^2}{L}$$

With v₀² = 5gL this gives T = **6mg**; at the side 3mg, at the top 0. That is why a string breaks at the **bottom**, and why you feel heavy in the valley of a big wheel.

A bucket of water stays full overhead for the same reason: above √(gL) the water needs more push to the centre than its weight gives.

```ng-video
id: video-bucket
title: Demonstrating Why Water Stays in a Bucket Revolving in a Vertical Circle
youtube: https://www.youtube.com/watch?v=Zulw5bQ18Kk
channel: Flipping Physics
note: Then find the least speed at the top for your own arm, about 0.8 m with the bucket.
```

```ng-numerical
id: tension-num
title: Will the string hold?
question: A stone of {{m}} kg just completes a vertical circle. What is the largest tension in the string?
var: m | 0.1 | 1 | 0.1
answer: 60*m
unit: N
dp: 0
tol: 1
step: Largest at the lowest point: $T=mg+\dfrac{m\times5gL}{L}=6mg$
step: $T=6\times{{m:1}}\times10=$ **{{60*m:0}} N**
```

**In one breath:** Tension 6mg, 3mg, 0 at bottom, side and top.

## The spring pushes back

```ng-figure
id: spring3
title: A block on a spring
svg:
<svg viewBox="0 0 340 186" role="img" aria-label="A block on a spring: relaxed, stretched and compressed; the spring force always points back to x = 0" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M24,18L24,56" stroke-width="1.8"/><path d="M18,26L24,20M18,38L24,32M18,50L24,44" stroke-width="0.7"/><path d="M24,56L300,56" stroke-width="1.4"/><path d="M24,40L30,40L33.2,32L39.5,48L45.8,32L52.2,48L58.5,32L64.8,48L71.2,32L77.5,48L83.8,32L90.2,48L96.5,32L102.8,48L109.2,32L115.5,48L121.8,32L128.2,48L134.5,32L140.8,48L144,40L150,40" stroke-width="1.6"/><rect x="150" y="26" width="34" height="30" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.35"/><text x="310" y="44" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">x = 0</text><path d="M24,76L24,114" stroke-width="1.8"/><path d="M18,84L24,78M18,96L24,90M18,108L24,102" stroke-width="0.7"/><path d="M24,114L300,114" stroke-width="1.4"/><path d="M24,98L30,98L34.9,90L44.8,106L54.7,90L64.6,106L74.5,90L84.4,106L94.3,90L104.2,106L114.1,90L123.9,106L133.8,90L143.7,106L153.6,90L163.5,106L173.4,90L183.3,106L193.2,90L203.1,106L208,98L214,98" stroke-width="1.6"/><rect x="214" y="84" width="34" height="30" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.35"/><path d="M231,78L191,78" stroke-width="2.6" class="u"/><path d="M185,78L194,73.9L194,82.1Z" stroke="none" class="uf" fill="currentColor"/><text x="175" y="82" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Fₛ</text><text x="310" y="102" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">x &gt; 0</text><path d="M24,134L24,172" stroke-width="1.8"/><path d="M18,142L24,136M18,154L24,148M18,166L24,160" stroke-width="0.7"/><path d="M24,172L300,172" stroke-width="1.4"/><path d="M24,156L30,156L31.8,148L35.3,164L38.9,148L42.4,164L46,148L49.6,164L53.1,148L56.7,164L60.2,148L63.8,164L67.3,148L70.9,164L74.4,148L78,164L81.6,148L85.1,164L88.7,148L92.2,164L94,156L100,156" stroke-width="1.6"/><rect x="100" y="142" width="34" height="30" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.35"/><path d="M117,136L157,136" stroke-width="2.6" class="u"/><path d="M163,136L154,140.1L154,131.9Z" stroke="none" class="uf" fill="currentColor"/><text x="173" y="140" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Fₛ</text><text x="310" y="160" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">x &lt; 0</text><path d="M150,14L150,176" stroke-width="1" stroke-dasharray="3 4"/>
</svg>
caption: The spring force always points back to x = 0.
part: 231, 99 | Stretched, x > 0 | The force is negative: it pulls back.
part: 117, 157 | Compressed, x < 0 | The force is positive: it pushes back.
```

An ideal spring follows **[[Hooke’s law|hookes-law]]**, F = −kx. The **[[spring constant|spring-constant]]** k, in N m⁻¹, is its stiffness.

The force changes on the way, so take the area. To stretch it by xₘ:

<figure class="fig" id="sparea">
<svg viewBox="0 0 340 164" role="img" aria-label="Force to stretch a spring against extension: a straight line, the area below it is a triangle, half k x squared" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M50,140L250,140L250,40Z" stroke-width="1.2" stroke="#E0B400" fill="#E0B400" fill-opacity="0.5"/><path d="M50,140L314,140" stroke-width="1.4"/><path d="M320,140L311,144.1L311,135.9Z" stroke="none" fill="currentColor"/><path d="M50,140L50,20" stroke-width="1.4"/><path d="M50,14L54.1,23L45.9,23Z" stroke="none" fill="currentColor"/><path d="M50,140L280,25" stroke-width="2.2"/><text x="312" y="158" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">x</text><text x="36" y="24" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">F</text><path d="M250,140L250,40" stroke-width="1.2"/><text x="250" y="156" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">xₘ</text><text x="262" y="44" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">kxₘ</text><text x="182" y="122" font-size="13.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">½ k xₘ²</text>
</svg>
<figcaption>The force grows evenly, so the average is half: a triangle.</figcaption>
</figure>

:::formula Energy of a spring
$$V=\tfrac12kx^2$$

The same for stretching and squeezing
:::

The spring itself does −½kx² on the hand. Bring it back, and all of it returns: the spring force is conservative. This is **[[elastic potential energy|elastic-potential-energy]]**.

```ng-video
id: video-spring
title: Potential energy stored in a spring | Work and energy | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=eVl5zs6Lqy0
channel: Khan Academy
note: Then draw the F–x line for k = 200 N/m and shade the energy for x = 0.1 m.
```

```ng-numerical
id: spring-num
title: The second half costs more
question: A spring of {{k}} N m⁻¹ is already stretched by 0.1 m. How much work does it take to stretch it to 0.2 m?
var: k | 100 | 600 | 100
answer: 0.5*k*0.03
unit: J
dp: 1
tol: 1
step: $W=\tfrac12k(0.2^2-0.1^2)=\tfrac12\times{{k}}\times0.03$
step: $W=$ **{{0.015*k:1}} J**, three times the first 0.1 m
```

**In one breath:** Force kx, energy ½kx².

## To and fro on a spring

<figure class="fig" id="springE">
<svg viewBox="0 0 340 172" role="img" aria-label="Potential energy is an upward parabola, kinetic energy a downward one, their sum E is a level line" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,150L322,150" stroke-width="1.4"/><path d="M328,150L319,154.1L319,145.9Z" stroke="none" fill="currentColor"/><path d="M170,164L170,26" stroke-width="1.2"/><path d="M170,20L174.1,29L165.9,29Z" stroke="none" fill="currentColor"/><path d="M60,50L65,58.9L70,67.4L75,75.4L80,83.1L85,90.3L90,97.1L95,103.5L100,109.5L105,115.1L110,120.2L115,125L120,129.3L125,133.3L130,136.8L135,139.9L140,142.6L145,144.8L150,146.7L155,148.1L160,149.2L165,149.8L170,150L175,149.8L180,149.2L185,148.1L190,146.7L195,144.8L200,142.6L205,139.9L210,136.8L215,133.3L220,129.3L225,125L230,120.2L235,115.1L240,109.5L245,103.5L250,97.1L255,90.3L260,83.1L265,75.4L270,67.4L275,58.9L280,50" stroke-width="2.4" class="u"/><path d="M60,150L65,141.1L70,132.6L75,124.6L80,116.9L85,109.7L90,102.9L95,96.5L100,90.5L105,84.9L110,79.8L115,75L120,70.7L125,66.7L130,63.2L135,60.1L140,57.4L145,55.2L150,53.3L155,51.9L160,50.8L165,50.2L170,50L175,50.2L180,50.8L185,51.9L190,53.3L195,55.2L200,57.4L205,60.1L210,63.2L215,66.7L220,70.7L225,75L230,79.8L235,84.9L240,90.5L245,96.5L250,102.9L255,109.7L260,116.9L265,124.6L270,132.6L275,141.1L280,150" stroke-width="2.4" stroke="#E0B400"/><path d="M50,50L290,50" stroke-width="1.6" stroke-dasharray="5 4"/><text x="302" y="54" font-size="13.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">E</text><text x="288" y="96" font-size="13.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">V</text><text x="148" y="78" font-size="13.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">K</text><text x="60" y="166" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">−xₘ</text><text x="280" y="166" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">+xₘ</text><text x="324" y="166" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">x</text>
</svg>
<figcaption>At every x the two heights add up to E.</figcaption>
</figure>

Pull the block to xₘ and let go on a smooth table. K and V trade places twice in every swing:

$$\tfrac12kx_m^2=\tfrac12kx^2+\tfrac12mv^2$$

At the ends all is V and the block stands still for an instant. In the middle all is K:

$$v_m=x_m\sqrt{\frac km}$$

```ng-draw
id: draw-spring-energy
title: Draw K, V and E for a spring
svg: ref: notes#springE
time: 5
```

```ng-graph
id: spring-graph
title: Two shares of one sum
x: x (m) | -0.5 | 0.5
y: energy (J) | 0 | 30
curve: V | min(0.5*k*x^2, 0.5*k*a^2)
curve: K | max(0, 0.5*k*a^2-0.5*k*x^2)
curve: E | 0.5*k*a^2
slider: k | k (N/m) | 50 | 300 | 25 | 200
slider: a | pulled out to (m) | 0.1 | 0.4 | 0.05 | 0.4
preset: strong pull | k=200, a=0.4
preset: half the pull | k=200, a=0.2
note: Halve the pull and the energy falls to a quarter. K and V are equal at x = 0.71 of the largest stretch, not half way.
```

```ng-explain
id: tofro-check
prompt: At which fraction of the energy is the block kinetic when it is half way out, x = xₘ/2?
lines: 2
answer: V = ½k(xₘ/2)² is one quarter of E, so K is three quarters.
```

**In one breath:** Ends: all V. Middle: all K. Sum: always E.

## A car meets a spring

<figure class="fig" id="carspring">
<svg viewBox="0 0 340 190" role="img" aria-label="A car runs into a spring and compresses it by x m until it stands still" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M14,70L326,70" stroke-width="1.6"/><path d="M16,76L22,70M28,76L34,70M40,76L46,70M52,76L58,70M64,76L70,70M76,76L82,70M88,76L94,70M100,76L106,70M112,76L118,70M124,76L130,70M136,76L142,70M148,76L154,70M160,76L166,70M172,76L178,70M184,76L190,70M196,76L202,70M208,76L214,70M220,76L226,70M232,76L238,70M244,76L250,70M256,76L262,70M268,76L274,70M280,76L286,70M292,76L298,70M304,76L310,70M316,76L322,70" stroke-width="0.7"/><path d="M20,61.2L21.4,54.6L35.4,53.5L44.2,46.9L69.5,46.9L77.2,53.5L89.3,55.7L90.4,61.2Z" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.35"/><circle cx="34.3" cy="65" r="5" fill="currentColor" stroke="none"/><circle cx="76.1" cy="65" r="5" fill="currentColor" stroke="none"/><path d="M94,54L130,54" stroke-width="2.4"/><path d="M136,54L127,58.1L127,49.9Z" stroke="none" fill="currentColor"/><text x="116" y="42" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">v</text><path d="M196,52L202,52L204.7,43L209.9,61L215.2,43L220.6,61L225.8,43L231.2,61L236.4,43L241.8,61L247.1,43L252.3,61L257.6,43L262.9,61L268.2,43L273.6,61L278.9,43L284.1,61L289.4,43L294.8,61L300.1,43L305.4,61L308,52L314,52" stroke-width="1.6"/><path d="M314,24L314,70" stroke-width="1.8"/><path d="M320,32L314,26M320,44L314,38M320,56L314,50" stroke-width="0.7"/><path d="M196,36L196,68" stroke-width="3"/><path d="M14,150L326,150" stroke-width="1.6"/><path d="M16,156L22,150M28,156L34,150M40,156L46,150M52,156L58,150M64,156L70,150M76,156L82,150M88,156L94,150M100,156L106,150M112,156L118,150M124,156L130,150M136,156L142,150M148,156L154,150M160,156L166,150M172,156L178,150M184,156L190,150M196,156L202,150M208,156L214,150M220,156L226,150M232,156L238,150M244,156L250,150M256,156L262,150M268,156L274,150M280,156L286,150M292,156L298,150M304,156L310,150M316,156L322,150" stroke-width="0.7"/><path d="M170,141.2L171.4,134.6L185.4,133.5L194.2,126.9L219.5,126.9L227.2,133.5L239.3,135.7L240.4,141.2Z" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.35"/><circle cx="184.3" cy="145.1" r="5" fill="currentColor" stroke="none"/><circle cx="226.1" cy="145.1" r="5" fill="currentColor" stroke="none"/><path d="M244,132L250,132L251.4,123L254.3,141L257.2,123L260.1,141L263.1,123L265.9,141L268.9,123L271.8,141L274.6,123L277.6,141L280.4,123L283.4,141L286.2,123L289.1,141L292.1,123L294.9,141L297.9,123L300.8,141L303.6,123L306.6,141L308,132L314,132" stroke-width="1.6"/><path d="M314,104L314,150" stroke-width="1.8"/><path d="M320,112L314,106M320,124L314,118M320,136L314,130" stroke-width="0.7"/><path d="M244,116L244,148" stroke-width="3"/><path d="M196,160L196,172" stroke-width="1.2"/><path d="M244,160L244,172" stroke-width="1.2"/><path d="M196,166L244,166" stroke-width="1.4"/><text x="220" y="184" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">xₘ</text><text x="90" y="128" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">at rest:</text><text x="90" y="144" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">all in the spring</text>
</svg>
<figcaption>At the greatest compression K has become ½kxₘ².</figcaption>
</figure>

:::skeleton Greatest compression
**Given:** m = 800 kg, v = 5 m s⁻¹, k = 2 × 10⁴ N m⁻¹

**(a) Smooth road.** All K goes into the spring:

$$\tfrac12kx_m^2=\tfrac12mv^2=10\,000\ \text{J}$$

$$\boxed{x_m=1.0\ \text{m}}$$

**(b) Rough road, μ = 0.25.** Friction, 2000 N, takes a share:

$$\tfrac12kx_m^2+2000\,x_m=10\,000$$

$$10x_m^2+2x_m-10=0$$

$$\boxed{x_m=0.90\ \text{m}}$$
:::

In (b) mechanical energy is **not** kept, so begin with the theorem: ΔK = all works added.

```ng-numerical
id: carspring-num
title: How far is it squeezed?
question: A trolley of {{m}} kg rolls at {{v}} m s⁻¹ against a spring of 1000 N m⁻¹. How far does it squeeze it (no friction)?
var: m | 2 | 10 | 1
var: v | 1 | 5 | 1
answer: v*sqrt(m/1000)
unit: m
dp: 2
tol: 2
step: $\tfrac12kx^2=\tfrac12mv^2$, so $x=v\sqrt{m/k}$
step: $x={{v}}\times\sqrt{ {{m}}/1000 }=$ **{{v*sqrt(m/1000):2}} m**
```

**In one breath:** Set K at the start equal to where it went.

## Reading an energy landscape

```ng-figure
id: valley
title: A landscape of potential energy
svg:
<svg viewBox="0 0 340 172" role="img" aria-label="A potential energy curve with two hollows and a level line for the total energy E" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,150L322,150" stroke-width="1.4"/><path d="M328,150L319,154.1L319,145.9Z" stroke="none" fill="currentColor"/><path d="M30,160L30,20" stroke-width="1.4"/><path d="M30,14L34.1,23L25.9,23Z" stroke="none" fill="currentColor"/><path d="M40,20C70,60 80,132 120,132S160,72 200,72S240,110 256,110S290,60 306,20" stroke-width="2.4" class="u"/><path d="M30,56L324,56" stroke-width="1.8" stroke-dasharray="5 4"/><text x="318" y="50" font-size="13.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">E</text>
</svg>
caption: The curve is V(x). The dashed line is the total energy E.
part: 62, 56 | Turning point | V = E, so K = 0. The body stops and goes back.
part: 120, 132 | Deepest valley | V least, K largest. A stable resting place.
part: 200, 72 | Hill top | Level, so no force. The least push sends it away.
part: 291, 56 | Other turning point | Beyond it V would exceed E: forbidden.
```

Draw V(x) and a level line E. The gap between them is K. Since K cannot be negative, the body lives only where **V ≤ E**. Where the lines meet it must turn back: a **[[turning point|turning-point]]**.

```ng-explain
id: turn-check
prompt: A body has V = 2x² (SI units) and a total energy of 8 J. Where does it turn back? With what K does it pass x = 1 m?
lines: 2
answer: 2x² = 8 gives x = +2 m and −2 m. At 1 m V = 2 J, so K = 6 J.
```

**In one breath:** E minus V is K; where it is zero, turn round.

## Friction does not pay back

<figure class="fig" id="fric">
<svg viewBox="0 0 340 124" role="img" aria-label="A box pushed there and back on a rough floor: friction takes f d each way" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,70L320,70" stroke-width="1.6"/><path d="M22,76L28,70M34,76L40,70M46,76L52,70M58,76L64,70M70,76L76,70M82,76L88,70M94,76L100,70M106,76L112,70M118,76L124,70M130,76L136,70M142,76L148,70M154,76L160,70M166,76L172,70M178,76L184,70M190,76L196,70M202,76L208,70M214,76L220,70M226,76L232,70M238,76L244,70M250,76L256,70M262,76L268,70M274,76L280,70M286,76L292,70M298,76L304,70M310,76L316,70" stroke-width="0.7"/><rect x="30" y="44" width="34" height="26" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.35"/><path d="M64,54L224,54" stroke-width="1.8"/><path d="M230,54L221,58.1L221,49.9Z" stroke="none" fill="currentColor"/><text x="148" y="46" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">there: −f d</text><rect x="270" y="44" width="34" height="26" rx="2" stroke-width="1.2"/><path d="M268,64L110,64" stroke-width="1.8"/><path d="M104,64L113,59.9L113,68.1Z" stroke="none" fill="currentColor"/><text x="186" y="92" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">and back: −f d again</text><text x="170" y="116" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">total −2 f d, not zero</text>
</svg>
<figcaption>A closed path, but friction does not pay back.</figcaption>
</figure>

[[Friction]] turns round when you turn round. It takes energy on **every** stretch, so its work depends on the path and a round trip is never free. It is a **[[non-conservative force|non-conservative-force]]**, and there is no potential energy for it.

:::formula When friction or drag acts
$$E_f-E_i=W_{\text{nc}}$$

W of the non-conservative forces, usually negative
:::

```ng-numerical
id: slope-num
title: What friction took
question: A child of {{m}} kg slides down 3 m of height and arrives at {{v}} m s⁻¹. How much energy did friction take?
var: m | 20 | 40 | 5
var: v | 2 | 7 | 1
answer: m*30-0.5*m*v*v
unit: J
dp: 0
tol: 1
step: At the top: ${{m}}\times10\times3={{m*30}}$ J
step: At the bottom: $\tfrac12\times{{m}}\times{{v}}^2={{0.5*m*v*v:0}}$ J
step: Taken: **{{m*30-0.5*m*v*v:0}} J**
```

**In one breath:** Friction takes on the way there and on the way back.

## Where did it go?

Nothing is lost. Rub your hands: the work becomes heat. If you count **every** form (motion, height, heat, sound, light, chemical, electrical, nuclear), the total of an isolated system never changes. This is the **[[conservation of energy|conservation-of-energy]]**.

A meal is chemical energy. About a quarter of what a muscle uses becomes work; the rest becomes heat, and that is why running makes you hot.

```ng-fill
id: went-fill
title: Who paid?
cols: What happens | Energy from → to
row: a meteor glows | [[its motion → heat, light]]
row: a cell drives a toy | [[chemical → motion, heat]]
row: a bent bow shoots | [[elastic → motion]]
row: a cyclist brakes | [[motion → heat in the brakes]]
row: a runner starts | [[food → motion, much heat]]
```

**In one breath:** Count all forms, and the sum never changes.

## Power: how fast?

<figure class="fig" id="stairs">
<svg viewBox="0 0 340 174" role="img" aria-label="The same stairs walked in 30 seconds and run in 5 seconds: the same 1500 joules, 50 and 300 watts" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,150V132H38V114H56V96H74V78H92V60H110V150Z" stroke-width="1.4" class="uf" fill="currentColor" fill-opacity="0.12"/><path d="M190,150V132H208V114H226V96H244V78H262V60H280V150Z" stroke-width="1.4" class="uf" fill="currentColor" fill-opacity="0.12"/><circle cx="72" cy="59.6" r="3.6" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M72,63.2L72,77.6" stroke-width="2"/><path d="M72,77.6L68,96" stroke-width="2"/><path d="M72,77.6L76,96" stroke-width="2"/><path d="M72,65.6L80,70" stroke-width="2"/><circle cx="254" cy="59.6" r="3.6" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M254,63.2L250.4,77.6" stroke-width="2"/><path d="M250.4,77.6L244,96" stroke-width="2"/><path d="M250.4,77.6L252,96" stroke-width="2"/><path d="M253.4,65.6L262,72" stroke-width="2"/><path d="M253.4,65.6L236,76" stroke-width="2"/><text x="64" y="166" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">30 s: 50 W</text><text x="238" y="166" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">5 s: 300 W</text><text x="70" y="20" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">walk</text><text x="240" y="20" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">run</text><path d="M166,14L166,160" stroke-width="0.8" stroke-dasharray="2 4"/><text x="136" y="92" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">1500 J</text><text x="308" y="92" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">1500 J</text>
</svg>
<figcaption>Same work, different power.</figcaption>
</figure>

Same stairs, same work, but one of them is out of breath. **[[Power|power]]** is the rate of doing work:

:::formula Power
$$P=\frac{dW}{dt}\qquad P_{\text{av}}=\frac{W}{t}$$

1 [[watt]] = 1 J s⁻¹. Dimensions: [ML²T⁻³]

1 hp = 746 W
:::

A resting body turns over about 80 W. The left side of the heart gives the blood about 1 J at each beat: a little more than one watt, day and night. Nobody can keep up one [[horsepower]] for long.

```ng-numerical
id: power-num
title: Your own power
question: You weigh {{m}} kg and run up 4 m of stairs in {{t}} s. What is your average power against gravity?
var: m | 40 | 70 | 5
var: t | 4 | 10 | 1
answer: m*40/t
unit: W
dp: 0
tol: 1
step: $W=mgh={{m}}\times10\times4={{m*40}}$ J
step: $P=\dfrac{ {{m*40}} }{ {{t}} }=$ **{{m*40/t:0}} W**
```

**In one breath:** Power = work ÷ time.

## Force times velocity

<figure class="fig" id="lift">
<svg viewBox="0 0 340 174" role="img" aria-label="A lift going up at steady speed: the rope pulls with F, weight Mg and friction f act down" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="100" y="8" width="60" height="20" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.3"/><circle cx="130" cy="28" r="10" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.2"/><path d="M130,38L130,70" stroke-width="2"/><rect x="104" y="70" width="52" height="62" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.12"/><circle cx="130" cy="90" r="4" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><path d="M130,93.9L130,109.8" stroke-width="2"/><path d="M130,109.8L125.6,130" stroke-width="2"/><path d="M130,109.8L134.4,130" stroke-width="2"/><path d="M130,70L130,48" stroke-width="2.6" class="u"/><path d="M130,42L134.1,51L125.9,51Z" stroke="none" class="uf" fill="currentColor"/><text x="146" y="52" font-size="13.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">F</text><path d="M94,120L94,88" stroke-width="2.2"/><path d="M94,82L98.1,91L89.9,91Z" stroke="none" fill="currentColor"/><text x="80" y="100" font-size="13.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">v</text><path d="M168,84L168,106" stroke-width="2"/><path d="M168,112L163.9,103L172.1,103Z" stroke="none" fill="currentColor"/><text x="182" y="104" font-size="13.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">f</text><path d="M130,132L130,160" stroke-width="2.4"/><path d="M130,166L125.9,157L134.1,157Z" stroke="none" fill="currentColor"/><text x="148" y="162" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Mg</text><text x="250" y="60" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">steady speed:</text><text x="250" y="78" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">F = Mg + f</text><text x="250" y="104" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">P = F v</text>
</svg>
<figcaption>At a steady speed the motor pays for weight and friction.</figcaption>
</figure>

In a short time the body moves $\vec v\,dt$. So

:::formula Power of a force
$$P=\vec F\cdot\vec v$$
:::

:::skeleton Motor of a lift
**Given:** total mass 1200 kg, friction 2000 N, steady 1.5 m s⁻¹

**Pull:** F = 12 000 + 2000 = 14 000 N

**Power:** P = Fv = 14 000 × 1.5

$$\boxed{P=21\ \text{kW}\approx28\ \text{hp}}$$
:::

With a fixed power, a larger force means a smaller speed: a truck climbs slowly.

```ng-explain
id: fv-check
prompt: A body starts from rest under a constant force. How does the power grow with time? And if instead the power is constant, how does its speed grow?
lines: 3
answer: Constant force: v = at, so P = Fv grows in proportion to t. Constant power: ½mv² = Pt, so v grows as √t.
```

**In one breath:** P = Fv, along the motion.

## The unit on the electricity bill

One **[[kilowatt hour|kilowatt-hour]]** (kWh) is what 1 kW uses in one hour. It is **energy**, not power:

$$1\ \text{kWh}=1000\times3600=3.6\times10^6\ \text{J}$$

A 50 W fan for 20 hours: 1 kWh, one “unit” on the bill.

[[Efficiency|efficiency]] = useful output ÷ input.

```ng-numerical
id: pump-num
title: A pump on the roof
question: A pump lifts {{V}} m³ of water by 20 m in 10 minutes. Its efficiency is {{e}} %. What electric power does it draw, in kW? (1 m³ of water = 1000 kg)
var: V | 3 | 15 | 3
var: e | 40 | 80 | 10
answer: V*1000*200/600/(e/100)/1000
unit: kW
dp: 1
tol: 2
step: Work on the water: ${{V*1000}}\times10\times20={{V*0.2:1}}\times10^6$ J
step: Useful power: ÷ 600 s = {{V*200/600:2}} kW
step: Drawn: $\dfrac{ {{V*200/600:2}} }{ {{e/100:1}} }=$ **{{V*200/600/(e/100):1}} kW**
```

**In one breath:** kWh is energy: power × time.

## Wind, Sun and a biscuit

Three estimates with ½mv², mgh and P:

- **Wind.** In time t a column ρAvt of air passes the blades, so the wind brings P = ½ρAv³. Twice the wind, **eight** times the power.
- **Sun.** On a yearly average about 200 W fall on each square metre. With 20 % efficiency, 1 kW day and night needs 25 m² of panels.
- **Biscuit.** You (60 kg) climb ten floors, 30 m: 18 kJ. Muscles work at about 20 %, so you burn 90 kJ: one small biscuit.

```ng-numerical
id: wind-num
title: What the wind brings
question: The blades of a wind turbine sweep {{A}} m². The wind blows at {{v}} m s⁻¹ (air 1.2 kg m⁻³), and 40 % becomes electricity. How many kilowatts?
var: A | 20 | 100 | 10
var: v | 5 | 15 | 1
answer: 0.4*0.5*1.2*A*v^3/1000
unit: kW
dp: 1
tol: 2
step: Air per second: $1.2\times{{A}}\times{{v}}={{1.2*A*v:0}}$ kg
step: Its kinetic energy: $\tfrac12\times{{1.2*A*v:0}}\times{{v}}^2={{0.6*A*v^3:0}}$ W
step: 40 % of it: **{{0.4*0.6*A*v^3/1000:1}} kW**
```

**In one breath:** Estimate first with ½mv², mgh and power.

## What survives a collision?

```ng-steps
id: coll
title: One collision, slowly
svg:
<svg viewBox="0 0 340 180" role="img" aria-label="Collision of two carts: before, touching with a compressed spring between them, after" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<g data-step="1"><path d="M14,54L326,54" stroke-width="1.4"/><rect x="50" y="24" width="44" height="20" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><circle cx="59" cy="49" r="5" stroke-width="1.2"/><circle cx="85" cy="49" r="5" stroke-width="1.2"/><text x="72" y="38.5" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><rect x="190" y="24" width="44" height="20" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.08"/><circle cx="199" cy="49" r="5" stroke-width="1.2"/><circle cx="225" cy="49" r="5" stroke-width="1.2"/><text x="212" y="38.5" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">B</text><path d="M98,34L134,34" stroke-width="2.4"/><path d="M140,34L131,38.1L131,29.9Z" stroke="none" fill="currentColor"/><text x="262" y="22" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">before</text></g><g data-step="2"><path d="M14,114L326,114" stroke-width="1.4"/><rect x="110" y="84" width="44" height="20" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><circle cx="119" cy="109" r="5" stroke-width="1.2"/><circle cx="145" cy="109" r="5" stroke-width="1.2"/><text x="132" y="98.5" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><path d="M154,94L160,94L160.9,87L162.6,101L164.4,87L166.1,101L167.9,87L169.6,101L171.4,87L173.1,101L174,94L180,94" stroke-width="1.6"/><rect x="180" y="84" width="44" height="20" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.08"/><circle cx="189" cy="109" r="5" stroke-width="1.2"/><circle cx="215" cy="109" r="5" stroke-width="1.2"/><text x="202" y="98.5" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">B</text><text x="290" y="82" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">touching</text><rect x="152" y="72" width="30" height="8" rx="1" stroke-width="1.2" stroke="#E0B400" fill="#E0B400" fill-opacity="0.7"/></g><g data-step="3"><path d="M14,174L326,174" stroke-width="1.4"/><rect x="130" y="144" width="44" height="20" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.4"/><circle cx="139" cy="169" r="5" stroke-width="1.2"/><circle cx="165" cy="169" r="5" stroke-width="1.2"/><text x="152" y="158.5" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">A</text><rect x="220" y="144" width="44" height="20" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.08"/><circle cx="229" cy="169" r="5" stroke-width="1.2"/><circle cx="255" cy="169" r="5" stroke-width="1.2"/><text x="242" y="158.5" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">B</text><path d="M266,154L302,154" stroke-width="2.4"/><path d="M308,154L299,158.1L299,149.9Z" stroke="none" fill="currentColor"/><text x="290" y="142" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">after</text></g>
</svg>
step: **Before.** A has all the kinetic energy.
step: **Touching.** Both are pressed like springs. Part of K is stored in the dents (gold), so K is smaller for a moment, **even** in an elastic collision.
step: **After.** If the dents spring back fully, all K returns: **elastic**. If not, some stays as heat, sound and bent metal: **inelastic**.
```

In a **[[collision]]** the forces are equal and opposite for the same time. So **momentum is always conserved**, at every instant. **Kinetic energy** is conserved only in an **[[elastic collision|elastic-collision]]**, and only when before and after are compared.

```ng-mnemonic
id: must-kind
title: What is kept in a collision?
trick: **M**omentum **m**ust, **k**inetic only if **k**ind
meaning: Momentum is kept in every collision; kinetic energy only in the kind (elastic) ones.
prompt: Which quantity is conserved in every collision, and which only in an elastic one?
```

```ng-fill
id: coll-fill
title: Kept or not?
cols: Collision | p and K
row: elastic | [[p kept, K kept]]
row: inelastic | [[p kept, some K gone]]
row: they stick together | [[p kept, most K gone]]
```

**In one breath:** Momentum always, kinetic energy only if elastic.

## They stick together

<figure class="fig" id="stick">
<svg viewBox="0 0 340 150" role="img" aria-label="A 2 kilogram cart at 6 metres per second sticks to a 1 kilogram cart: together 4 metres per second" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M14,60L326,60" stroke-width="1.4"/><rect x="24" y="30" width="44" height="20" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.35"/><circle cx="33" cy="55" r="5" stroke-width="1.2"/><circle cx="59" cy="55" r="5" stroke-width="1.2"/><text x="46" y="44.5" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">2 kg</text><path d="M70,40L104,40" stroke-width="2.4"/><path d="M110,40L101,44.1L101,35.9Z" stroke="none" fill="currentColor"/><text x="94" y="30" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">6 m/s</text><rect x="150" y="30" width="44" height="20" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.1"/><circle cx="159" cy="55" r="5" stroke-width="1.2"/><circle cx="185" cy="55" r="5" stroke-width="1.2"/><text x="172" y="44.5" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">1 kg</text><path d="M14,120L326,120" stroke-width="1.4"/><rect x="100" y="90" width="44" height="20" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.35"/><circle cx="109" cy="115" r="5" stroke-width="1.2"/><circle cx="135" cy="115" r="5" stroke-width="1.2"/><text x="122" y="104.5" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">2 kg</text><rect x="144" y="90" width="44" height="20" rx="2" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.1"/><circle cx="153" cy="115" r="5" stroke-width="1.2"/><circle cx="179" cy="115" r="5" stroke-width="1.2"/><text x="166" y="104.5" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">1 kg</text><path d="M190,100L212,100" stroke-width="2.4"/><path d="M218,100L209,104.1L209,95.9Z" stroke="none" fill="currentColor"/><text x="208" y="90" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">4 m/s</text><text x="240" y="30" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">p = 12</text><text x="240" y="48" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">K = 36 J</text><text x="240" y="90" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">p = 12</text><text x="240" y="108" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">K = 24 J</text><text x="170" y="142" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">momentum kept, 12 J gone into heat and dents</text>
</svg>
<figcaption>Momentum is kept. A third of the kinetic energy is not.</figcaption>
</figure>

If both move on **together**, the collision is an **[[inelastic collision|inelastic-collision]]** of the extreme kind: **[[completely inelastic|completely-inelastic-collision]]**. One equation is enough. With m₂ at rest:

:::formula Sticking together
$$v=\frac{m_1u}{m_1+m_2}$$

$$\text{lost: }\Delta K=\frac12\,\frac{m_1m_2}{m_1+m_2}\,u^2$$
:::

Share lost = m₂/(m₁ + m₂). Equal lumps lose exactly **half**. A car’s crumple zone uses this on purpose: metal folds, so that the people do not take the energy.

```ng-numerical
id: stick-num
title: Two wagons couple
question: A wagon of {{a}} t rolls at {{u}} m s⁻¹ into a wagon of {{b}} t at rest, and they lock. What is their common speed?
var: a | 10 | 30 | 5
var: b | 10 | 40 | 5
var: u | 1 | 6 | 1
answer: a*u/(a+b)
unit: m s⁻¹
dp: 2
tol: 1
step: Momentum: ${{a}}\times{{u}}=({{a}}+{{b}})\,v$
step: $v=\dfrac{ {{a*u}} }{ {{a+b}} }=$ **{{a*u/(a+b):2}} m s⁻¹**
step: Share of K gone: $\dfrac{ {{b}} }{ {{a+b}} }={{100*b/(a+b):0}}$ %
```

**In one breath:** One speed after, momentum finds it, K shrinks.

## The perfect bounce

Now an elastic **[[head-on collision|head-on-collision]]**: all on one line, m₂ at rest. Two unknowns, two equations:

- momentum: m₁(u − v₁) = m₂v₂
- energy: m₁(u² − v₁²) = m₂v₂²

Divide the second by the first: **u + v₁ = v₂**. So v₂ − v₁ = u: they separate as fast as they approached. Put this into the first:

:::formula Elastic head-on collision
$$v_1=\frac{m_1-m_2}{m_1+m_2}\,u$$

$$v_2=\frac{2m_1}{m_1+m_2}\,u$$
:::

```ng-derive
id: derive-elastic
title: Derive the two velocities
prompt: A body m₁ with velocity u hits a body m₂ at rest, head-on and elastically. Derive both final velocities.
time: 8
check: Momentum: $m_1(u-v_1)=m_2v_2$ | 1
check: Kinetic energy: $m_1(u^2-v_1^2)=m_2v_2^2$ | 1
check: Divided: $v_2=u+v_1$ | 1
check: Put in: $v_1=\dfrac{m_1-m_2}{m_1+m_2}u$ | 1
check: $v_2=\dfrac{2m_1}{m_1+m_2}u$ | 1
```

```ng-numerical
id: elastic-num
title: Two gliders
question: On an air track a glider of {{a}} kg moves at {{u}} m s⁻¹ and hits a glider of {{b}} kg at rest, elastically. How fast does the second one leave?
var: a | 1 | 5 | 1
var: b | 1 | 5 | 1
var: u | 1 | 6 | 1
answer: 2*a*u/(a+b)
unit: m s⁻¹
dp: 2
tol: 1
step: $v_2=\dfrac{2\times{{a}}\times{{u}}}{ {{a}}+{{b}} }=$ **{{2*a*u/(a+b):2}} m s⁻¹**
step: First one: $v_1=v_2-u={{2*a*u/(a+b)-u:2}}$ m s⁻¹
```

**In one breath:** Elastic: speed of parting = speed of meeting.

## Three cases to know

<figure class="fig" id="three">
<svg viewBox="0 0 340 198" role="img" aria-label="Elastic head-on collisions: equal masses, light on heavy, heavy on light, before and after" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M8,52L332,52" stroke-width="1.2"/><circle cx="28" cy="42" r="10" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.5"/><path d="M41,42L62,42" stroke-width="2.2"/><path d="M68,42L59,46.1L59,37.9Z" stroke="none" fill="currentColor"/><circle cx="106" cy="42" r="10" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.1"/><text x="64" y="18" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">equal</text><path d="M150,18L150,52" stroke-width="0.8" stroke-dasharray="2 4"/><circle cx="200" cy="42" r="10" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.5"/><circle cx="246" cy="42" r="10" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.1"/><path d="M259,42L284,42" stroke-width="2.2"/><path d="M290,42L281,46.1L281,37.9Z" stroke="none" fill="currentColor"/><path d="M8,114L332,114" stroke-width="1.2"/><circle cx="28" cy="108" r="6" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.5"/><path d="M37,108L58,108" stroke-width="2.2"/><path d="M64,108L55,112.1L55,103.9Z" stroke="none" fill="currentColor"/><circle cx="106" cy="97" r="17" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.1"/><text x="64" y="76" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">light on heavy</text><path d="M150,80L150,114" stroke-width="0.8" stroke-dasharray="2 4"/><circle cx="200" cy="108" r="6" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.5"/><path d="M191,108L170,108" stroke-width="2.2"/><path d="M164,108L173,103.9L173,112.1Z" stroke="none" fill="currentColor"/><circle cx="246" cy="97" r="17" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.1"/><path d="M8,176L332,176" stroke-width="1.2"/><circle cx="28" cy="159" r="17" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.5"/><path d="M48,159L69,159" stroke-width="2.2"/><path d="M75,159L66,163.1L66,154.9Z" stroke="none" fill="currentColor"/><circle cx="106" cy="170" r="6" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.1"/><text x="64" y="138" font-size="11.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">heavy on light</text><path d="M150,142L150,176" stroke-width="0.8" stroke-dasharray="2 4"/><circle cx="196" cy="159" r="17" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.5"/><path d="M216,159L238,159" stroke-width="2.2"/><path d="M244,159L235,163.1L235,154.9Z" stroke="none" fill="currentColor"/><circle cx="266" cy="170" r="6" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.1"/><path d="M275,170L322,170" stroke-width="2.2"/><path d="M328,170L319,174.1L319,165.9Z" stroke="none" fill="currentColor"/><text x="64" y="190" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">before</text><text x="240" y="190" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">after</text>
</svg>
<figcaption>Three cases to know by heart.</figcaption>
</figure>

- **Equal masses:** they swap. The first stops, the second goes on with u. A carrom coin hit straight does this.
- **Light on heavy:** v₁ ≈ −u. A ball bounces off a wall.
- **Heavy on light:** v₁ ≈ u, v₂ ≈ **2u**. The light one flies off at twice the speed.

```ng-video
id: video-collisions
title: Elastic and Inelastic Collisions - Physics 101 / AP Physics 1 Review with Dianna Cowern
youtube: https://www.youtube.com/watch?v=xSAnySixRjA
channel: Physics Girl
note: Then write for each collision you saw: momentum kept? kinetic energy kept?
```

```ng-explain
id: bobs-check
prompt: Pendulum bob A is let go from 10 cm height and hits an equal bob B at rest, elastically. How high does A rise after the hit, and how high B?
lines: 2
answer: Equal masses swap: A stops and does not rise at all. B takes the whole energy and rises 10 cm.
```

**In one breath:** Equal: swap. Light: back. Heavy: straight on.

## Slowing down neutrons

<figure class="fig" id="neutron">
<svg viewBox="0 0 340 140" role="img" aria-label="Share of its energy a neutron loses in one head-on hit: hydrogen 100, deuterium 89, carbon 28, lead 2 per cent" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M76,14L76,134" stroke-width="1.4"/><rect x="76" y="20" width="210" height="18" rx="1" stroke-width="1.2" stroke="#E0B400" fill="#E0B400" fill-opacity="0.65"/><text x="70" y="33" font-size="11.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">H (1)</text><text x="290" y="33" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">100 %</text><rect x="76" y="49" width="186.9" height="18" rx="1" stroke-width="1.2" stroke="#E0B400" fill="#E0B400" fill-opacity="0.65"/><text x="70" y="62" font-size="11.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">D (2)</text><text x="266.9" y="62" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">89 %</text><rect x="76" y="78" width="58.8" height="18" rx="1" stroke-width="1.2" stroke="#E0B400" fill="#E0B400" fill-opacity="0.65"/><text x="70" y="91" font-size="11.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">C (12)</text><text x="138.8" y="91" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">28 %</text><rect x="76" y="107" width="4.2" height="18" rx="1" stroke-width="1.2" stroke="#E0B400" fill="#E0B400" fill-opacity="0.65"/><text x="70" y="120" font-size="11.5" text-anchor="end" font-weight="bold" fill="currentColor" stroke="none">Pb (208)</text><text x="84.2" y="120" font-size="12.5" text-anchor="start" font-weight="bold" fill="currentColor" stroke="none">2 %</text>
</svg>
<figcaption>Energy handed over in one head-on hit. Equal masses win.</figcaption>
</figure>

The first body hands over the share

$$f=\frac{4m_1m_2}{(m_1+m_2)^2}$$

It is 1 for equal masses and small for unequal ones. In a nuclear reactor fast neutrons must be slowed, so they are sent through **light** nuclei: heavy water or graphite, the **[[moderator]]**. From lead they would bounce for ever.

The same rule makes water and fat, rich in hydrogen, stop neutrons in the body, and paraffin blocks a good shield.

```ng-numerical
id: share-num
title: How much is handed over?
question: A neutron (mass 1 u) hits a nucleus of {{M}} u at rest, head-on and elastically. What percentage of its energy does it lose?
var: M | 1 | 16 | 1
answer: 400*M/(1+M)^2
unit: %
dp: 1
tol: 1
step: $f=\dfrac{4\times1\times{{M}}}{(1+{{M}})^2}$
step: $f=$ **{{400*M/(1+M)^2:1}} %**
```

**In one breath:** Equal masses hand over most.

## Collisions on a table top

```ng-figure
id: plane
title: A glancing hit
svg:
<svg viewBox="0 0 340 196" role="img" aria-label="A glancing collision: ball one goes off at angle theta one above, ball two at angle theta two below the line" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,100L326,100" stroke-width="1" stroke-dasharray="4 4"/><circle cx="40" cy="100" r="11" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.5"/><path d="M54,100L92,100" stroke-width="2.4"/><path d="M98,100L89,104.1L89,95.9Z" stroke="none" fill="currentColor"/><circle cx="130" cy="100" r="11" stroke-width="1.2"/><text x="74" y="90" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">u</text><path d="M130,100L175.7,39.3" stroke-width="2.4" class="u"/><path d="M179.3,34.5L177.2,44.2L170.7,39.2Z" stroke="none" class="uf" fill="currentColor"/><circle cx="189" cy="21.7" r="11" stroke-width="1.2" class="uf" fill="currentColor" fill-opacity="0.5"/><path d="M130,100L211.5,161.4" stroke-width="2.4"/><path d="M216.3,165L206.6,162.9L211.5,156.3Z" stroke="none" fill="currentColor"/><circle cx="229" cy="174.6" r="11" stroke-width="1.2"/><path d="M160,100A30,30 0 0 0 148.1,76" stroke-width="1.2"/><path d="M168,100A38,38 0 0 1 160.3,122.9" stroke-width="1.2"/><text x="174" y="86" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">θ₁</text><text x="186" y="120" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">θ₂</text><text x="166" y="38" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">v₁</text><text x="192" y="174" font-size="13" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">v₂</text><text x="40" y="128" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">m₁</text><text x="124" y="128" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">m₂</text><text x="236" y="24" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">m₁</text><text x="268" y="180" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">m₂</text>
</svg>
caption: The two balls leave on different sides of the line.
part: 40, 100 | Before | Only m₁ has momentum, along the line.
part: 189, 22 | m₁ after | It leaves at θ₁ above the line.
part: 229, 174 | m₂ after | It leaves at θ₂ below the line.
```

Off the centre line the balls leave at two angles. Momentum is kept for **each** axis:

$$m_1u=m_1v_1\cos\theta_1+m_2v_2\cos\theta_2$$

$$0=m_1v_1\sin\theta_1-m_2v_2\sin\theta_2$$

If elastic, the kinetic energies give a third equation. There are four unknowns, so one, say θ₁, must be **measured**.

```ng-draw
id: draw-plane
title: Draw the glancing collision
svg: ref: notes#plane
time: 5
```

```ng-explain
id: plane-check
prompt: Why does the second equation begin with zero?
lines: 2
answer: Before the hit nothing moved sideways, so the sideways momentum was zero. Afterwards the two sideways parts must cancel.
```

**In one breath:** Two axes, two momentum equations.

## Equal balls part at a right angle

<figure class="fig" id="right">
<svg viewBox="0 0 340 156" role="img" aria-label="The arrows u, v1 and v2 form a right-angled triangle" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M40,130L194,130" stroke-width="2.4"/><path d="M200,130L191,134.1L191,125.9Z" stroke="none" fill="currentColor"/><text x="120" y="148" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">u</text><path d="M40,130L94.3,57.9" stroke-width="2.4" class="u"/><path d="M97.9,53.1L95.8,62.8L89.3,57.8Z" stroke="none" class="uf" fill="currentColor"/><path d="M97.9,53.1L195.2,126.4" stroke-width="2.4"/><path d="M200,130L190.3,127.9L195.3,121.3Z" stroke="none" fill="currentColor"/><text x="52" y="84" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">v₁</text><text x="154" y="80" font-size="14" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">v₂</text><path d="M91.9,61.1L99.9,67.1L105.9,59.1" stroke-width="1.2"/><text x="272" y="58" font-size="12.5" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">u² = v₁² + v₂²</text><text x="272" y="80" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">Pythagoras:</text><text x="272" y="98" font-size="12" text-anchor="middle" font-weight="bold" fill="currentColor" stroke="none">a right angle</text>
</svg>
<figcaption>Momentum closes the triangle, energy makes it right-angled.</figcaption>
</figure>

Equal masses, one at rest, elastic, not head-on. Momentum: $\vec u=\vec v_1+\vec v_2$, a triangle of arrows. Energy: u² = v₁² + v₂². That is Pythagoras, so the angle between $\vec v_1$ and $\vec v_2$ is **90°**. Always.

With the dot product:

$$u^2=v_1^2+v_2^2+2\,\vec v_1\cdot\vec v_2$$

so $\vec v_1\cdot\vec v_2=0$.

```ng-numerical
id: right-num
title: Into the pocket
question: A billiard ball hits an equal ball at rest. The second leaves at {{q}}° to the first direction. At what angle, on the other side, does the first leave?
var: q | 20 | 70 | 5
answer: 90-q
unit: °
dp: 0
tol: 1
step: Equal masses, elastic: $\theta_1+\theta_2=90^\circ$
step: $\theta_1=90-{{q}}=$ **{{90-q}}°**
```

**In one breath:** Equal, elastic, glancing: 90° between them.

## The six puzzles, answered

1. **Holding a bag:** zero work on the bag. The energy you spend becomes heat in you.
2. **Twice the speed:** four times the braking distance.
3. **Three slides:** the same speed on all, √(2gh).
4. **The nose:** safe. The ball cannot rise above its start.
5. **The loop:** no. At the top it still needs v² = gR. It must start at 2.5 R, half a radius above the top.
6. **The small ball:** almost **nine** metres, in the ideal case. It leaves at three times the speed, and height goes with v². The *Sheets* show why.

```ng-explain
id: friend
prompt: Explain to a friend why a satellite in thin air loses energy, though nobody can say that energy has disappeared.
lines: 3
answer: Drag does negative work on it, so its mechanical energy falls. The same amount heats the air and the satellite. The total is unchanged; only its place and form are different.
```

**In one breath:** Follow the joules, and the problem solves itself.
