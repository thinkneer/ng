# Ch 12 · Limits and Derivatives

A speedometer shows a speed at one moment. But in one moment nothing moves. How can the needle be right? This chapter answers with a single question, asked again and again: **where is it heading?**

*Read beside the book:* [NCERT Mathematics Class 11, Chapter 12](https://ncert.nic.in/textbook.php?kemh1=12-14). The italic line under a heading names the place there. In the drawings **gold shows where something is heading**: a limit, a tangent, a slope.

:::tip You need from earlier
- **Factorising** and multiplying by the conjugate (Class 9, Class 10).
- **Slope of a line** (Ch 9).
- **Radians**, sine and cosine, sin A − sin B (Ch 3).
- **The first two terms of** ${(x+h)^n}$ (Ch 7).
:::

## Six puzzles to settle

*NCERT 12.1*

<figure class="fig" id="six">
<svg viewBox="0 0 340 172" role="img" aria-label="Six small question cards" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="6" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="16" y="23" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">1</text><text x="58" y="48" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">speedometer</text><text x="58" y="68" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">speed of no time?</text><rect x="118" y="6" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="128" y="23" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">2</text><text x="170" y="48" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">(x² − 1)/(x − 1)</text><text x="170" y="68" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">x = 1: error</text><rect x="230" y="6" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="240" y="23" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">3</text><text x="282" y="48" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">sin 0.01</text><text x="282" y="68" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">0.0099998</text><rect x="6" y="90" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="16" y="107" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">4</text><text x="58" y="132" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">more corners</text><text x="58" y="152" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">what area?</text><rect x="118" y="90" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="128" y="107" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">5</text><text x="170" y="132" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">₹30, then ₹50</text><text x="170" y="152" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">at 2 hours?</text><rect x="230" y="90" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="240" y="107" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">6</text><text x="282" y="132" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">10 m, plus 1 cm</text><text x="282" y="152" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">area gained?</text></svg>
<figcaption>Six small questions. Guess first.</figcaption>
</figure>

1. In one instant a car covers 0 metres in 0 seconds. What does the speedometer show?
2. At ${x=1}$ a calculator refuses ${\frac{x^2-1}{x-1}}.$ At 1.001 it answers. What number is it close to?
3. In radians, sin 0.01 is 0.0099998. Why are the angle and its sine almost twins?
4. A polygon in a circle of radius 1 gets more and more corners. What does its area become?
5. Parking costs ₹30 up to 2 hours and ₹50 after that. Which fee are you heading for at 2 hours?
6. A square field has sides of 10 m. Each side grows by 1 cm. How much area is gained, in your head?

```ng-explain
id: six-guess
prompt: On paper, write 1 to 6 with a guess for each. Leave a line free under every guess.
lines: 3
answer: Keep the page. The last section returns to all six.
```

**In one breath:** Six guesses on paper, six answers at the end.

## How fast right now?

*NCERT 12.2, Tables 12.1 to 12.3*

A trolley rolls down a ramp. After t seconds it has gone ${s=t^2}$ metres. How fast is it at ${t=1}$?

An [[average velocity|average-velocity]] needs two moments. So take a second moment close to the first and let it come closer.

```ng-fill
id: speed-fill
title: Average speed between 1 s and a second moment
cols: Second moment | Distance ÷ time | Speed (m/s)
row: 2 s | 3 ÷ 1 | [[3]]
row: 1.1 s | 0.21 ÷ 0.1 | [[2.1]]
row: 1.01 s | 0.0201 ÷ 0.01 | [[2.01]]
row: 0.99 s | 0.0199 ÷ 0.01 | [[1.99]]
row: 0.9 s | 0.19 ÷ 0.1 | [[1.9]]
```

From above the numbers come down to 2, from below they climb to 2. The [[instantaneous velocity|instantaneous-velocity]] is **2 m/s**. Nobody divided by zero.

**With a letter it takes one line:** between 1 and ${1+h}$ the trolley goes ${(1+h)^2-1=2h+h^2}.$ Divide by h:

$$\text{average speed}=2+h$$

As h shrinks, only 2 is left.

```ng-numerical
id: num-speed
title: Speed at one moment
question: A trolley goes s = {{k}}t² metres in t seconds. What is its speed at t = {{a}} s?
var: k | 1 | 5 | 1
var: a | 1 | 6 | 1
answer: 2*k*a
unit: m/s
step: From {{a}} to {{a}} + h it goes {{k}}(2 · {{a}} · h + h²) metres.
step: Divided by h: {{2*k*a}} + {{k}}h
step: h shrinks to 0: **{{2*k*a}} m/s**
```

**In one breath:** Average over a shrinking time; the number it heads for is the speed now.

## A chord becomes a tangent

*NCERT 12.2, Fig 12.1*

```ng-steps
id: slide
title: Q slides to P
svg:
<svg viewBox="0 0 340 262" role="img" aria-label="The curve s = t squared with chords from P turning into the tangent" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><g data-step="1"><path d="M40,236 L316,236" stroke-width="1.3" stroke-opacity=".7"/><path d="M311,232.5 L317,236 L311,239.5" stroke-width="1.3" stroke-opacity=".7"/><path d="M40,236 L40,16" stroke-width="1.3" stroke-opacity=".7"/><path d="M36.5,21 L40,15 L43.5,21" stroke-width="1.3" stroke-opacity=".7"/><text x="316" y="229" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">t</text><text x="48" y="21" font-size="12" text-anchor="start" fill="currentColor" stroke="none">s</text><path d="M40,236 L44.2,235.9 L48.3,235.8 L52.5,235.5 L56.7,235.1 L60.8,234.5 L65,233.9 L69.2,233.1 L73.3,232.2 L77.5,231.3 L81.7,230.1 L85.8,228.9 L90,227.6 L94.2,226.1 L98.3,224.5 L102.5,222.8 L106.7,221 L110.8,219.1 L115,217 L119.2,214.8 L123.3,212.5 L127.5,210.1 L131.7,207.6 L135.8,205 L140,202.2 L144.2,199.4 L148.4,196.4 L152.5,193.3 L156.7,190 L160.9,186.7 L165,183.2 L169.2,179.7 L173.4,176 L177.5,172.2 L181.7,168.2 L185.9,164.2 L190,160 L194.2,155.7 L198.4,151.3 L202.5,146.8 L206.7,142.2 L210.9,137.4 L215,132.6 L219.2,127.6 L223.4,122.5 L227.5,117.3 L231.7,111.9 L235.9,106.5 L240,100.9 L244.2,95.2 L248.4,89.4 L252.5,83.5 L256.7,77.5 L260.9,71.3 L265,65 L269.2,58.6 L273.4,52.1 L277.5,45.5 L281.7,38.8 L285.9,31.9 L290,24.9" class="u" stroke-width="2.4"/><path d="M157.4,236 L157.4,231.8" stroke-width="1.5"/><text x="157.4" y="251" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><path d="M274.8,236 L274.8,231.8" stroke-width="1.5"/><text x="274.8" y="251" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">2</text><path d="M40,189.5 L44.7,189.5" stroke-width="1.5"/><text x="30" y="193.5" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><path d="M40,49.9 L44.7,49.9" stroke-width="1.5"/><text x="30" y="53.9" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">4</text><circle cx="157.4" cy="189.5" r="4.5" fill="currentColor" stroke="none"/><text x="166.4" y="204.5" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">P</text></g><g data-step="2"><path d="M112.8,242.5 L292.4,29" stroke-width="1.4" stroke-dasharray="5 4"/><circle cx="274.8" cy="49.9" r="4" fill="currentColor" stroke="none"/><text x="266.8" y="45.9" font-size="12" text-anchor="end" fill="currentColor" stroke="none">Q: slope 3</text></g><g data-step="3"><path d="M112.8,233.7 L300.6,47.6" stroke-width="1.4" stroke-dasharray="5 4"/><circle cx="216.1" cy="131.3" r="4" fill="currentColor" stroke="none"/><text x="224.1" y="146.3" font-size="12" text-anchor="start" fill="currentColor" stroke="none">slope 2.5</text></g><g data-step="4"><path d="M112.8,228.4 L300.6,64.6" stroke-width="1.4" stroke-dasharray="5 4"/><circle cx="180.9" cy="169" r="4" fill="currentColor" stroke="none"/><text x="188.9" y="184" font-size="12" text-anchor="start" fill="currentColor" stroke="none">slope 2.2</text></g><g data-step="5"><path d="M98.7,236 L304.1,73.2" stroke="#E0B400" stroke-width="3"/><text x="318.1" y="119.2" font-size="12" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">slope 2</text></g></svg>
step: The curve s = t² and the point P at t = 1.
step: Q at t = 2. The line through P and Q has the slope 3: the average speed.
step: Q comes closer, at t = 1.5. Slope 2.5.
step: Closer still, t = 1.2. Slope 2.2.
step: Q arrives. The line that remains is the **tangent**, with slope 2.
```

The line through two points of a curve is a [[secant|secant-line]]. Its slope is an [[average rate of change|average-rate-of-change]]. The line it turns into is the [[tangent|tangent-line]]. Its slope is the rate **at** the point.

```ng-graph
id: slide-graph
title: Move Q yourself
x: time t | 0 | 3
y: distance s | -1 | 9
curve: s = t² | x*x
curve: line PQ | 1+(2+h)*(x-1)
curve: tangent | 2*x-1
slider: h | h, from P to Q | 0.01 | 2 | 0.01 | 1.5
preset: far | h=2
preset: near | h=0.4
preset: almost there | h=0.01
note: The slope of PQ is 2 + h. At h = 0.01 your eye cannot tell the line PQ from the tangent.
```

```ng-video
id: video-secant
title: Secant lines & average rate of change | Grade 11 | Math | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=sa-9YabPRFM
channel: Khan Academy India - English
note: Then draw y = x² from 0 to 3 on squared paper, with the secants from (1, 1) to (3, 9) and to (2, 4). Write both slopes.
```

**In one breath:** Secant slope is the average, tangent slope is the moment.

## Where is it heading?

*NCERT 12.3, Fig 12.2*

Divide first and think later: ${f(x)=\dfrac{x^2-1}{x-1}}$ is ${x+1}$ everywhere except at 1. There it has **no value** at all.

```ng-figure
id: hole
title: A line with a hole
svg:
<svg viewBox="0 0 340 214" role="img" aria-label="The line y = x + 1 with a hole at the point 1, 2" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M40,190 L308,190" stroke-width="1.3" stroke-opacity=".7"/><path d="M303,186.5 L309,190 L303,193.5" stroke-width="1.3" stroke-opacity=".7"/><path d="M105.5,190 L105.5,18" stroke-width="1.3" stroke-opacity=".7"/><path d="M102,23 L105.5,17 L109,23" stroke-width="1.3" stroke-opacity=".7"/><text x="308" y="183" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">x</text><text x="113.5" y="23" font-size="12" text-anchor="start" fill="currentColor" stroke="none">y</text><path d="M40,190 L167.4,109.3" class="u" stroke-width="2.4"/><path d="M174.6,104.7 L302,24" class="u" stroke-width="2.4"/><path d="M171,190 L171,112" stroke="#E0B400" stroke-width="1.8" stroke-dasharray="4 4"/><path d="M105.5,107 L166.4,107" stroke="#E0B400" stroke-width="1.8" stroke-dasharray="4 4"/><circle cx="171" cy="107" r="5" class="u" stroke-width="2.2"/><text x="40" y="207" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">−1</text><text x="171" y="207" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="236.5" y="207" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">2</text><text x="302" y="207" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3</text><text x="95.5" y="111" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">2</text><text x="95.5" y="69.5" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3</text></svg>
caption: The value at 1 is missing. The place it is heading for is not.
part: 236, 66 | The graph | It is the line y = x + 1, with one point taken out.
part: 171, 82 | The hole | Nothing is here: f(1) does not exist.
part: 124, 107 | The height 2 | From both sides the graph heads for 2. This is the limit.
```

:::formula Limit
$$\lim_{x\to a}f(x)=l$$
“the limit of f(x), as x tends to a, is l”: f(x) comes as close to l as you like, if x is close enough to a but **not equal** to a
:::

The [[limit]] is a question about the **neighbours** of a. The point a itself is never asked.

```ng-fill
id: near-fill
title: The neighbours of 1
cols: x | (x² − 1) ÷ (x − 1)
row: 0.9 | [[1.9]]
row: 0.999 | [[1.999]]
row: 1 | [[no value]]
row: 1.001 | [[2.001]]
row: 1.1 | [[2.1]]
```

Look back at the trolley. These are the same numbers. An instantaneous speed **is** a limit.

**In one breath:** The limit is what the neighbours agree on.

## From the left, from the right

*NCERT 12.3, Fig 12.3 · Illustrations 1 to 9*

<figure class="fig" id="fee">
<svg viewBox="0 0 340 182" role="img" aria-label="Parking fee: 30 rupees up to 2 hours, then 50 rupees" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M46,148 L308,148" stroke-width="1.3" stroke-opacity=".7"/><path d="M303,144.5 L309,148 L303,151.5" stroke-width="1.3" stroke-opacity=".7"/><path d="M46,148 L46,16" stroke-width="1.3" stroke-opacity=".7"/><path d="M42.5,21 L46,15 L49.5,21" stroke-width="1.3" stroke-opacity=".7"/><text x="308" y="141" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">hours</text><text x="54" y="21" font-size="12" text-anchor="start" fill="currentColor" stroke="none">fee ₹</text><path d="M47.3,94 L174,94" class="u" stroke-width="3"/><path d="M179.8,58 L302,58" class="u" stroke-width="3"/><circle cx="174" cy="94" r="5" class="uf" stroke="none"/><circle cx="174" cy="58" r="5" class="u" stroke-width="2.2"/><text x="110" y="165" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="174" y="165" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">2</text><text x="238" y="165" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3</text><text x="302" y="165" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">4</text><text x="32" y="98" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">30</text><text x="32" y="62" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">50</text><text x="110" y="114" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">from the left: 30</text><text x="238" y="46" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">from the right: 50</text></svg>
<figcaption>Filled dot: this value counts. Open ring: the curve only approaches it.</figcaption>
</figure>

On the number line you can come near 2 in two ways. Through smaller numbers, ${x\to2^-}{,}$ the fee is always 30: the [[left-hand limit]]. Through larger ones, ${x\to2^+}{,}$ it is 50: the [[right-hand limit]].

:::formula When does a limit exist?
$$\lim_{x\to a^-}f(x)=\lim_{x\to a^+}f(x)$$
both are numbers, and they are the same number
:::

The fee has two different one-sided limits. So at 2 hours it has **no limit**, although it has a value, 30.

```ng-mnemonic
id: mn-friends
title: When does a limit exist?
trick: **Two friends, one meeting point.**
meaning: One comes from the **left**, one from the **right**. Only if they reach the **same height** there is a limit. Whether somebody is **at home** there, f(a), does not matter.
prompt: Which two numbers must agree for a limit to exist, and which number does not matter?
```

```ng-video
id: video-piece
title: Limit of piecewise defined functions | Limits and derivatives | Grade 11 | Math | Khan Academy
youtube: https://www.youtube.com/watch?v=WiJ5rGi8kwU
channel: Khan Academy India - English
note: Then sketch a graph that has a jump at 3 and a hole at 5, and write all the limits beside it.
```

```ng-explain
id: check-sides
prompt: Find both one-sided limits at 0 of |x|/x. What is the limit?
lines: 2
answer: Right of 0 the fraction is 1, left of 0 it is −1. They differ, so there is no limit at 0.
```

**In one breath:** Left and right must meet at one height.

## Limit, jump, no end

*NCERT 12.3, Illustrations 8 to 10 · Figs 12.6, 12.7*

```ng-figure
id: cases
title: What can happen at a?
svg:
<svg viewBox="0 0 340 188" role="img" aria-label="Three graphs near a point a: limit without the value, jump, runaway" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12,138 L100,138" stroke-width="1.3" stroke-opacity=".7"/><path d="M56,138 L56,133.8" stroke-width="1.5"/><text x="56" y="154" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">a</text><path d="M12,109.4 L12.6,108.5 L13.3,107.7 L13.9,106.8 L14.6,106 L15.2,105.1 L15.9,104.3 L16.5,103.5 L17.2,102.7 L17.8,101.9 L18.5,101.1 L19.1,100.4 L19.7,99.6 L20.4,98.8 L21,98.1 L21.7,97.4 L22.3,96.7 L23,95.9 L23.6,95.2 L24.3,94.6 L24.9,93.9 L25.6,93.2 L26.2,92.5 L26.8,91.9 L27.5,91.2 L28.1,90.6 L28.8,90 L29.4,89.4 L30.1,88.8 L30.7,88.2 L31.4,87.6 L32,87 L32.7,86.5 L33.3,85.9 L33.9,85.4 L34.6,84.9 L35.2,84.3 L35.9,83.8 L36.5,83.3 L37.2,82.9 L37.8,82.4 L38.5,81.9 L39.1,81.4 L39.7,81 L40.4,80.6 L41,80.1 L41.7,79.7 L42.3,79.3 L43,78.9 L43.6,78.5 L44.3,78.1 L44.9,77.8 L45.6,77.4 L46.2,77.1 L46.8,76.7 L47.5,76.4 L48.1,76.1 L48.8,75.8 L49.4,75.5 L50.1,75.2 L50.7,74.9" class="u" stroke-width="2.4"/><path d="M61.3,71.8 L61.9,71.7 L62.6,71.6 L63.2,71.5 L63.9,71.4 L64.5,71.4 L65.2,71.3 L65.8,71.3 L66.4,71.2 L67.1,71.2 L67.7,71.2 L68.4,71.2 L69,71.2 L69.7,71.2 L70.3,71.2 L71,71.3 L71.6,71.3 L72.3,71.4 L72.9,71.5 L73.5,71.5 L74.2,71.6 L74.8,71.7 L75.5,71.8 L76.1,71.9 L76.8,72.1 L77.4,72.2 L78.1,72.4 L78.7,72.5 L79.3,72.7 L80,72.9 L80.6,73.1 L81.3,73.3 L81.9,73.5 L82.6,73.7 L83.2,73.9 L83.9,74.2 L84.5,74.4 L85.2,74.7 L85.8,74.9 L86.4,75.2 L87.1,75.5 L87.7,75.8 L88.4,76.1 L89,76.4 L89.7,76.8 L90.3,77.1 L91,77.4 L91.6,77.8 L92.3,78.2 L92.9,78.6 L93.5,78.9 L94.2,79.3 L94.8,79.8 L95.5,80.2 L96.1,80.6 L96.8,81 L97.4,81.5 L98.1,82 L98.7,82.4 L99.4,82.9 L100,83.4" class="u" stroke-width="2.4"/><circle cx="56" cy="73" r="5" class="u" stroke-width="2.2"/><circle cx="56" cy="112" r="5" fill="#E0B400" stroke="none"/><text x="56" y="176" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a limit</text><path d="M124,138 L212,138" stroke-width="1.3" stroke-opacity=".7"/><path d="M168,138 L168,133.8" stroke-width="1.5"/><text x="168" y="154" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">a</text><path d="M124,117.2 L124.7,117.1 L125.5,116.9 L126.2,116.8 L126.9,116.7 L127.7,116.5 L128.4,116.4 L129.1,116.3 L129.9,116.2 L130.6,116 L131.3,115.9 L132.1,115.8 L132.8,115.6 L133.5,115.5 L134.3,115.4 L135,115.2 L135.7,115.1 L136.5,115 L137.2,114.9 L137.9,114.7 L138.7,114.6 L139.4,114.5 L140.1,114.3 L140.9,114.2 L141.6,114.1 L142.3,113.9 L143.1,113.8 L143.8,113.7 L144.5,113.6 L145.3,113.4 L146,113.3 L146.7,113.2 L147.5,113 L148.2,112.9 L148.9,112.8 L149.7,112.7 L150.4,112.5 L151.1,112.4 L151.9,112.3 L152.6,112.1 L153.3,112 L154.1,111.9 L154.8,111.7 L155.5,111.6 L156.3,111.5 L157,111.3 L157.7,111.2 L158.5,111.1 L159.2,111 L159.9,110.8 L160.7,110.7 L161.4,110.6 L162.1,110.4 L162.9,110.3 L163.6,110.2 L164.3,110 L165.1,109.9 L165.8,109.8 L166.5,109.7 L167.3,109.5 L168,109.4" class="u" stroke-width="2.4"/><path d="M173.3,61.2 L173.9,61.4 L174.6,61.6 L175.2,61.7 L175.9,61.9 L176.5,62 L177.2,62.2 L177.8,62.3 L178.4,62.5 L179.1,62.6 L179.7,62.8 L180.4,62.9 L181,63.1 L181.7,63.2 L182.3,63.4 L183,63.5 L183.6,63.7 L184.3,63.8 L184.9,64 L185.5,64.1 L186.2,64.3 L186.8,64.5 L187.5,64.6 L188.1,64.8 L188.8,64.9 L189.4,65.1 L190.1,65.2 L190.7,65.4 L191.3,65.5 L192,65.7 L192.6,65.8 L193.3,66 L193.9,66.1 L194.6,66.3 L195.2,66.4 L195.9,66.6 L196.5,66.7 L197.2,66.9 L197.8,67 L198.4,67.2 L199.1,67.3 L199.7,67.5 L200.4,67.7 L201,67.8 L201.7,68 L202.3,68.1 L203,68.3 L203.6,68.4 L204.3,68.6 L204.9,68.7 L205.5,68.9 L206.2,69 L206.8,69.2 L207.5,69.3 L208.1,69.5 L208.8,69.6 L209.4,69.8 L210.1,69.9 L210.7,70.1 L211.4,70.2 L212,70.4" class="u" stroke-width="2.4"/><circle cx="168" cy="109.4" r="5" class="uf" stroke="none"/><circle cx="168" cy="60" r="5" class="u" stroke-width="2.2"/><text x="168" y="176" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a jump</text><path d="M236,138 L324,138" stroke-width="1.3" stroke-opacity=".7"/><path d="M280,138 L280,133.8" stroke-width="1.5"/><text x="280" y="154" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">a</text><path d="M236,130.7 L236.6,130.7 L237.2,130.6 L237.9,130.5 L238.5,130.5 L239.1,130.4 L239.7,130.3 L240.4,130.2 L241,130.2 L241.6,130.1 L242.2,130 L242.9,129.9 L243.5,129.8 L244.1,129.7 L244.7,129.6 L245.3,129.4 L246,129.3 L246.6,129.2 L247.2,129.1 L247.8,128.9 L248.5,128.8 L249.1,128.6 L249.7,128.4 L250.3,128.2 L251,128 L251.6,127.8 L252.2,127.6 L252.8,127.3 L253.5,127.1 L254.1,126.8 L254.7,126.5 L255.3,126.2 L255.9,125.8 L256.6,125.5 L257.2,125.1 L257.8,124.6 L258.4,124.1 L259.1,123.6 L259.7,123 L260.3,122.4 L260.9,121.7 L261.6,121 L262.2,120.1 L262.8,119.2 L263.4,118.1 L264.1,117 L264.7,115.7 L265.3,114.2 L265.9,112.5 L266.5,110.6 L267.2,108.3 L267.8,105.8 L268.4,102.8 L269,99.3 L269.7,95.1 L270.3,90.1 L270.9,84.1 L271.5,76.7 L272.2,67.4 L272.8,55.6 L273.4,40.4" class="u" stroke-width="2.4"/><path d="M286.6,40.4 L287.2,55.6 L287.8,67.4 L288.5,76.7 L289.1,84.1 L289.7,90.1 L290.3,95.1 L291,99.3 L291.6,102.8 L292.2,105.8 L292.8,108.3 L293.5,110.6 L294.1,112.5 L294.7,114.2 L295.3,115.7 L295.9,117 L296.6,118.1 L297.2,119.2 L297.8,120.1 L298.4,121 L299.1,121.7 L299.7,122.4 L300.3,123 L300.9,123.6 L301.6,124.1 L302.2,124.6 L302.8,125.1 L303.4,125.5 L304.1,125.8 L304.7,126.2 L305.3,126.5 L305.9,126.8 L306.5,127.1 L307.2,127.3 L307.8,127.6 L308.4,127.8 L309,128 L309.7,128.2 L310.3,128.4 L310.9,128.6 L311.5,128.8 L312.2,128.9 L312.8,129.1 L313.4,129.2 L314,129.3 L314.6,129.4 L315.3,129.6 L315.9,129.7 L316.5,129.8 L317.1,129.9 L317.8,130 L318.4,130.1 L319,130.2 L319.6,130.2 L320.3,130.3 L320.9,130.4 L321.5,130.5 L322.1,130.5 L322.8,130.6 L323.4,130.7 L324,130.7" class="u" stroke-width="2.4"/><path d="M280,138 L280,34" stroke-width="1.1" stroke-dasharray="3 4" stroke-opacity=".6"/><text x="280" y="176" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">no end</text></svg>
caption: Cover the point a with a finger. Can you still tell where the curve is going?
part: 56, 48 | The limit exists | Both sides head for the ring.
part: 82, 112 | The value f(a) | It may be somewhere else. The limit does not care.
part: 194, 86 | A jump | Two one-sided limits, no limit.
part: 306, 62 | No end | The curve passes every height. ∞ is not a number, so there is no limit.
```

- **Value and limit agree:** the usual case, for example ${x+10}$ at 5.
- **They differ:** ${f(x)=x+2}$ for ${x\ne1}$ but ${f(1)=0}.$ The limit is 3.
- **Value, but no limit:** the parking fee.
- **Limit, but no value:** the hole.

```ng-explain
id: check-cases
prompt: Let f(x) = x² for x < 2, f(2) = 7 and f(x) = 6 − x for x > 2. Find the limit at 2 and the value at 2.
lines: 2
answer: Left: 4. Right: 6 − 2 = 4. The limit is 4, the value is 7.
```

**In one breath:** Value and limit are two different questions.

## Find the missing number

*NCERT Exercise 12.1, Q 23 to 32*

With a rule in pieces, take **each side with its own rule**. Set the two limits equal if the limit has to exist.

:::skeleton Find k so that the limit at 2 exists (3 marks)
${f(x)=kx+1}$ for ${x<2}$ and ${f(x)=x^2+3}$ for ${x\ge2}$

Left: ${\lim\limits_{x\to2^-}(kx+1)=2k+1}$ [1]

Right: ${\lim\limits_{x\to2^+}(x^2+3)=7}$ [1]

The limit exists if ${2k+1=7}{:}$
$$\boxed{k=3}\quad[1]$$
:::

For ${|x-a|}{,}$ write two rules first. For ${[x]}$ at a whole number the two sides always differ by 1: no limit there.

```ng-explain
id: check-step
prompt: Does [x] have a limit at 3? And at 2.5?
lines: 2
answer: At 3: from the left 2, from the right 3, so no. At 2.5 both sides give 2, so the limit is 2.
```

**In one breath:** Two rules, two limits, one equation.

## Limits add and multiply

*NCERT 12.3.1, Theorem 1*

If two things head for 3 and 5, their sum heads for 8 and their product for 15. No surprise. This needs only one thing: **both limits exist**.

:::formula Algebra of limits
$$\begin{aligned}\lim(f\pm g)&=\lim f\pm\lim g\\\lim(f\cdot g)&=\lim f\cdot\lim g\\\lim\frac fg&=\frac{\lim f}{\lim g}\end{aligned}$$
all for the same ${x\to a}{;}$ the last one only if ${\lim g\ne0}$
:::

A constant factor may step outside: ${\lim 5f=5\lim f}.$

```ng-explain
id: check-algebra
prompt: f heads for 4 and g for −2 as x → 1. Find the limits of f + 3g, of f·g and of f/g.
lines: 2
answer: 4 − 6 = −2, then −8, then −2.
```

**In one breath:** Work out the parts, then put them together; never divide by a limit 0.

## First of all, put it in

*NCERT 12.3.2 · Examples 1, 2 (i)*

A [[polynomial]] is built from x and numbers by adding and multiplying. So its limit is simply its value.

:::formula Polynomials and fractions of them
$$\lim_{x\to a}p(x)=p(a)$$
$$\lim_{x\to a}\frac{p(x)}{q(x)}=\frac{p(a)}{q(a)}$$
the second one if ${q(a)\ne0}$
:::

So every limit question starts with the same move: **put a in**. ${\lim\limits_{x\to1}\dfrac{x^2+3}{x+1}=\dfrac42=2}$ and you are done.

```ng-fill
id: put-fill
title: Put it in. What do you see?
cols: You get | So
row: a number | [[that is the limit]]
row: 0 above, number below | [[the limit is 0]]
row: number above, 0 below | [[no limit]]
row: 0 above, 0 below | [[not finished: rewrite it]]
```

**In one breath:** Put a in; only zero over zero needs work.

## Zero over zero is a question

*NCERT 12.3.2 · Example 2 · Exercise 12.1, Q 6 to 12*

${\frac00}$ is not an answer and not “undefined, finished”. It is called an [[indeterminate form|indeterminate-form]]: it can hide any number. If a polynomial is 0 at a, it contains the factor ${(x-a)}.$ [[Factorise]], cancel it, put a in again.

:::skeleton Find the limit of (x² − x − 6) ÷ (x² − 9) at 3 (2 marks)
Putting 3 in gives ${\frac00}.$ Factorise: [1]
$$\begin{aligned}&\lim_{x\to3}\frac{(x-3)(x+2)}{(x-3)(x+3)}\\&=\lim_{x\to3}\frac{x+2}{x+3}=\boxed{\frac56}\end{aligned}$$
[1]
:::

Cancelling is allowed because ${x\ne3}$ all the way. The limit never stands **on** 3.

**Who wins the race to zero?** Three fractions, all ${\frac00}$ at 1:

```ng-fill
id: race-fill
title: The same form, three results
cols: At x → 1 | After cancelling | Limit
row: (x − 1)² ÷ (x − 1) | [[x − 1]] | [[0]]
row: (x² − 1) ÷ (x − 1) | [[x + 1]] | [[2]]
row: (x − 1) ÷ (x − 1)² | [[1 ÷ (x − 1)]] | [[none]]
```

:::tip Keep writing lim
Write “lim” in every line until you put the number in. Lines without it are wrong equations, and examiners take a mark.
:::

**In one breath:** Find the guilty factor, cancel it, put in.

## Roots and stacked fractions

*NCERT Examples 2 (v), 3 (ii) · Exercise 12.1, Q 12*

Sometimes the guilty factor is hidden. With a **root**, multiply above and below by the [[conjugate]].

$$\begin{aligned}\frac{\sqrt{x+4}-2}{x}&=\frac{(x+4)-4}{x\,(\sqrt{x+4}+2)}\\&=\frac1{\sqrt{x+4}+2}\end{aligned}$$

As ${x\to0}$ this heads for ${\frac14}.$

With **fractions inside a fraction**, make one fraction first.

$$\frac{\frac1x-\frac13}{x-3}=\frac{3-x}{3x\,(x-3)}=-\frac1{3x}$$

As ${x\to3}$ this heads for ${-\frac19}.$

```ng-explain
id: check-root
prompt: Find the limit of (√x − 3) ÷ (x − 9) as x → 9.
lines: 2
answer: x − 9 = (√x − 3)(√x + 3). So it is 1 ÷ (√x + 3), and the limit is 1/6.
```

**In one breath:** Root: conjugate. Stacked fractions: one bar first.

## One limit for all powers

*NCERT Theorem 2 · Example 3 (i) · Exercise 12.1, Q 5, 6, 10*

Divide ${x^3-a^3}$ by ${x-a}{:}$ you get ${x^2+xa+a^2}.$ Three terms. Now let x go to a.

<figure class="fig" id="three">
<svg viewBox="0 0 340 150" role="img" aria-label="Three rectangles, x by x, x by a and a by a, all heading for the square a by a" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M20,100 L94,100 L94,26 L20,26 Z" class="uf" fill-opacity="0.16" stroke="none"/><path d="M20,100 L94,100 L94,26 L20,26 Z" class="u" stroke-width="2"/><path d="M20,100 L78,100 L78,42 L20,42 Z" stroke="#E0B400" stroke-width="2.4" stroke-dasharray="5 4"/><text x="49" y="76" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">x · x</text><text x="111" y="76" font-size="16" text-anchor="middle" fill="currentColor" stroke="none">+</text><path d="M128,100 L202,100 L202,42 L128,42 Z" class="uf" fill-opacity="0.16" stroke="none"/><path d="M128,100 L202,100 L202,42 L128,42 Z" class="u" stroke-width="2"/><path d="M128,100 L186,100 L186,42 L128,42 Z" stroke="#E0B400" stroke-width="2.4" stroke-dasharray="5 4"/><text x="157" y="76" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">x · a</text><text x="219" y="76" font-size="16" text-anchor="middle" fill="currentColor" stroke="none">+</text><path d="M236,100 L294,100 L294,42 L236,42 Z" class="uf" fill-opacity="0.16" stroke="none"/><path d="M236,100 L294,100 L294,42 L236,42 Z" class="u" stroke-width="2"/><path d="M236,100 L294,100 L294,42 L236,42 Z" stroke="#E0B400" stroke-width="2.4" stroke-dasharray="5 4"/><text x="265" y="76" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a · a</text><text x="170" y="130" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">x → a: each one becomes the gold square, a²</text></svg>
<figcaption>Three rectangles, one destination: together 3a².</figcaption>
</figure>

With n there are n terms, and each one becomes ${a^{n-1}}.$

:::formula Limit of a power quotient
$$\lim_{x\to a}\frac{x^n-a^n}{x-a}=n\,a^{n-1}$$
proved for n = 1, 2, 3, …; for ${a>0}$ it holds for every rational n
:::

:::skeleton Find the limit of (x⁶ − 1) ÷ (x⁴ − 1) at 1 (2 marks)
Divide above and below by ${x-1}{:}$ [1]
$$\lim_{x\to1}\frac{\;\frac{x^6-1}{x-1}\;}{\frac{x^4-1}{x-1}}=\frac{6\cdot1^5}{4\cdot1^3}$$
$$\boxed{\frac32}\quad[1]$$
:::

**A new letter helps.** In ${\dfrac{(x+2)^5-32}{x}}$ put ${y=x+2}.$ Then ${x\to0}$ becomes ${y\to2}{,}$ and the limit is ${5\cdot2^4=80}.$

```ng-video
id: video-power
title: Limit of x^n - a^n / (x - a) | Limits and derivatives | Grade 11 | Math | Khan Academy
youtube: https://www.youtube.com/watch?v=3jLIJNth6n0
channel: Khan Academy India - English
note: Then write the proof for n = 4 on paper, with all four terms.
```

```ng-numerical
id: num-power
title: Power quotient
question: Find the limit of (xⁿ − aⁿ) ÷ (x − a) as x → a, for n = {{n}} and a = {{a}}.
var: n | 2 | 5 | 1
var: a | 2 | 5 | 1
answer: n*a^(n-1)
step: {{n}} terms, and each heads for {{a}} to the power {{n-1}}
step: {{n}} · {{a^(n-1)}} = **{{n*a^(n-1)}}**
```

**In one breath:** n terms, each heading for the same power.

## Caught between two

*NCERT 12.4, Theorems 3, 4 · Figs 12.8, 12.9*

${x^2\sin\frac1x}$ swings faster and faster near 0. You cannot follow it. But sine stays between −1 and 1, so the curve stays between ${-x^2}$ and ${x^2}.$ Both close at 0. It has no choice.

<figure class="fig" id="squeeze">
<svg viewBox="0 0 340 214" role="img" aria-label="The curve x squared times sine of 1 over x between two parabolas" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M20,108 L320,108" stroke-width="1.2" stroke-opacity=".6"/><path d="M170,200 L170,16" stroke-width="1.2" stroke-opacity=".6"/><path d="M20,17.8 L27.5,26.6 L35,35 L42.5,42.9 L50,50.3 L57.5,57.3 L65,63.8 L72.5,69.9 L80,75.5 L87.5,80.7 L95,85.5 L102.5,89.7 L110,93.6 L117.5,97 L125,99.9 L132.5,102.4 L140,104.4 L147.5,106 L155,107.1 L162.5,107.8 L170,108 L177.5,107.8 L185,107.1 L192.5,106 L200,104.4 L207.5,102.4 L215,99.9 L222.5,97 L230,93.6 L237.5,89.7 L245,85.5 L252.5,80.7 L260,75.5 L267.5,69.9 L275,63.8 L282.5,57.3 L290,50.3 L297.5,42.9 L305,35 L312.5,26.6 L320,17.8" stroke-width="1.8"/><path d="M20,198.2 L27.5,189.4 L35,181 L42.5,173.1 L50,165.7 L57.5,158.7 L65,152.2 L72.5,146.1 L80,140.5 L87.5,135.3 L95,130.5 L102.5,126.3 L110,122.4 L117.5,119 L125,116.1 L132.5,113.6 L140,111.6 L147.5,110 L155,108.9 L162.5,108.2 L170,108 L177.5,108.2 L185,108.9 L192.5,110 L200,111.6 L207.5,113.6 L215,116.1 L222.5,119 L230,122.4 L237.5,126.3 L245,130.5 L252.5,135.3 L260,140.5 L267.5,146.1 L275,152.2 L282.5,158.7 L290,165.7 L297.5,173.1 L305,181 L312.5,189.4 L320,198.2" stroke-width="1.8"/><path d="M20,170.2 L27.3,156.6 L34,144.6 L40,133.9 L45.6,124.6 L50.7,116.4 L55.4,109.4 L59.7,103.3 L63.7,98.2 L67.5,93.9 L70.9,90.4 L74.2,87.7 L77.2,85.6 L80.1,84.1 L82.8,83.1 L85.3,82.7 L87.7,82.7 L90,83.1 L92.1,83.9 L94.1,84.9 L96,86.2 L97.9,87.7 L99.6,89.4 L101.3,91.2 L102.9,93.2 L104.4,95.1 L105.8,97.1 L107.2,99.1 L108.5,101.1 L109.8,103 L111,104.8 L112.2,106.6 L113.3,108.2 L114.4,109.7 L115.4,111.1 L116.4,112.3 L117.4,113.4 L118.3,114.3 L119.2,115 L120.1,115.6 L120.9,116.1 L121.7,116.4 L122.5,116.5 L123.3,116.6 L124,116.4 L124.7,116.2 L125.4,115.9 L126.1,115.4 L126.7,114.9 L127.4,114.3 L128,113.6 L128.6,112.9 L129.2,112.2 L129.7,111.4 L130.3,110.7 L130.8,109.9 L131.3,109.1 L131.8,108.4 L132.3,107.7 L132.8,107 L133.3,106.4 L133.7,105.8 L134.2,105.3 L134.6,104.9 L135,104.5 L135.5,104.2 L135.9,104 L136.3,103.8 L136.6,103.7 L137,103.7 L137.4,103.7 L137.7,103.8 L138.1,104 L138.4,104.2 L138.8,104.5 L139.1,104.8 L139.4,105.1 L139.8,105.5 L140.1,105.9 L140.4,106.3 L140.7,106.7 L141,107.1 L141.2,107.5 L141.5,107.9 L141.8,108.3 L142.1,108.7 L142.3,109 L142.6,109.3 L142.8,109.6 L143.1,109.9 L143.3,110.1 L143.6,110.3 L143.8,110.4 L144.1,110.5 L144.3,110.6 L144.5,110.6 L144.7,110.6 L144.9,110.5 L145.2,110.4 L145.4,110.3 L145.6,110.1 L145.8,109.9 L146,109.7 L146.2,109.5 L146.4,109.3 L146.6,109 L146.7,108.7 L146.9,108.5 L147.1,108.2 L147.3,108 L147.5,107.7 L147.6,107.5 L147.8,107.3 L148,107.1 L148.1,106.9 L148.3,106.7 L148.5,106.6 L148.6,106.5 L148.8,106.4 L148.9,106.3 L149.1,106.3 L149.2,106.3 L149.4,106.3 L149.5,106.3 L149.7,106.4 L149.8,106.5 L149.9,106.6 L150.1,106.7 L150.2,106.9 L150.3,107 L150.5,107.2 L150.6,107.4 L150.7,107.5 L150.9,107.7 L151,107.9 L151.1,108.1 L151.2,108.3 L151.4,108.4 L151.5,108.6 L151.6,108.7 L151.7,108.8 L151.8,108.9 L151.9,109 L152,109.1 L152.1,109.2 L152.3,109.2 L152.4,109.2 L152.5,109.2 L152.6,109.2 L152.7,109.2 L152.8,109.1 L152.9,109.1 L153,109 L153.1,108.9 L153.2,108.8 L153.3,108.7 L153.4,108.5 L153.5,108.4 L153.6,108.3 L153.7,108.2 L153.7,108 L153.8,107.9 L153.9,107.8 L154,107.7 L154.1,107.5 L154.2,107.4 L154.3,107.4 L154.4,107.3 L154.4,107.2 L154.5,107.2 L154.6,107.1 L154.7,107.1 L154.8,107.1 L154.8,107.1 L154.9,107.1 L155,107.1 L155.1,107.2 L155.1,107.2 L155.2,107.3 L155.3,107.4 L155.4,107.4 L155.4,107.5 L155.5,107.6 L155.6,107.7 L155.7,107.8 L155.7,107.9 L155.8,108 L155.9,108.1 L155.9,108.2 L156,108.3 L156.1,108.4 L156.1,108.5 L156.2,108.5 L156.3,108.6 L156.3,108.6 L156.4,108.7 L156.5,108.7 L156.5,108.7 L156.6,108.7 L156.6,108.7 L156.7,108.7 L156.8,108.7 L156.8,108.6 L156.9,108.6 L156.9,108.5 L157,108.5 L157.1,108.4 L157.1,108.4 L157.2,108.3 L157.2,108.2 L157.3,108.1 L157.3,108 L157.4,108 L157.4,107.9 L157.5,107.8 L157.6,107.7 L157.6,107.7 L157.7,107.6 L157.7,107.6 L157.8,107.5 L157.8,107.5 L157.9,107.5 L157.9,107.4 L158,107.4 L158,107.4 L158.1,107.4 L158.1,107.4 L158.2,107.5 L158.2,107.5 L158.3,107.5 L158.3,107.6 L158.4,107.6 L158.4,107.7 L158.4,107.7 L158.5,107.8 L158.5,107.9 L158.6,107.9 L158.6,108 L158.7,108.1 L158.7,108.1 L158.8,108.2 L158.8,108.2 L158.8,108.3 L158.9,108.3 L158.9,108.4 L159,108.4 L159,108.4 L159.1,108.4 L159.1,108.5 L159.1,108.5 L159.2,108.5 L159.2,108.5 L159.3,108.4 L159.3,108.4 L159.3,108.4 L159.4,108.4 L159.4,108.3 L159.4,108.3 L159.5,108.2 L159.5,108.2 L159.6,108.1 L159.6,108.1 L159.6,108 L159.7,108 L159.7,107.9 L159.7,107.9 L159.8,107.8 L159.8,107.8 L159.9,107.8 L159.9,107.7 L159.9,107.7 L160,107.7 L160,107.6 L160,107.6 L160.1,107.6 L160.1,107.6 L160.1,107.6 L160.2,107.6 L160.2,107.6 L160.2,107.6 L160.3,107.7 L160.3,107.7 L160.3,107.7 L160.4,107.8 L160.4,107.8 L160.4,107.8 L160.4,107.9 L160.5,107.9 L160.5,108 L160.5,108 L160.6,108.1 L160.6,108.1 L160.6,108.1 L160.7,108.2 L160.7,108.2 L160.7,108.2 L160.8,108.3 L160.8,108.3 L160.8,108.3 L160.8,108.3 L160.9,108.3 L160.9,108.3 L160.9,108.3 L161,108.3 L161,108.3 L161,108.3 L161,108.3 L161.1,108.2 L161.1,108.2 L161.1,108.2 L161.1,108.2 L161.2,108.1 L161.2,108.1 L161.2,108 L161.3,108 L161.3,108 L161.3,107.9 L161.3,107.9 L161.4,107.9 L161.4,107.8 L161.4,107.8 L161.4,107.8 L161.5,107.8 L161.5,107.7 L161.5,107.7 L161.5,107.7 L161.6,107.7 L161.6,107.7 L161.6,107.7 L161.6,107.7 L161.7,107.7 L161.7,107.8 L161.7,107.8 L161.7,107.8 L161.7,107.8 L161.8,107.8 L161.8,107.9 L161.8,107.9 L161.8,107.9 L161.9,108 L161.9,108" class="u" stroke-width="1.7"/><path d="M320,45.8 L312.7,59.4 L306,71.4 L300,82.1 L294.4,91.4 L289.3,99.6 L284.6,106.6 L280.3,112.7 L276.3,117.8 L272.5,122.1 L269.1,125.6 L265.8,128.3 L262.8,130.4 L259.9,131.9 L257.2,132.9 L254.7,133.3 L252.3,133.3 L250,132.9 L247.9,132.1 L245.9,131.1 L244,129.8 L242.1,128.3 L240.4,126.6 L238.7,124.8 L237.1,122.8 L235.6,120.9 L234.2,118.9 L232.8,116.9 L231.5,114.9 L230.2,113 L229,111.2 L227.8,109.4 L226.7,107.8 L225.6,106.3 L224.6,104.9 L223.6,103.7 L222.6,102.6 L221.7,101.7 L220.8,101 L219.9,100.4 L219.1,99.9 L218.3,99.6 L217.5,99.5 L216.7,99.4 L216,99.6 L215.3,99.8 L214.6,100.1 L213.9,100.6 L213.3,101.1 L212.6,101.7 L212,102.4 L211.4,103.1 L210.8,103.8 L210.3,104.6 L209.7,105.3 L209.2,106.1 L208.7,106.9 L208.2,107.6 L207.7,108.3 L207.2,109 L206.7,109.6 L206.3,110.2 L205.8,110.7 L205.4,111.1 L205,111.5 L204.5,111.8 L204.1,112 L203.7,112.2 L203.4,112.3 L203,112.3 L202.6,112.3 L202.3,112.2 L201.9,112 L201.6,111.8 L201.2,111.5 L200.9,111.2 L200.6,110.9 L200.2,110.5 L199.9,110.1 L199.6,109.7 L199.3,109.3 L199,108.9 L198.8,108.5 L198.5,108.1 L198.2,107.7 L197.9,107.3 L197.7,107 L197.4,106.7 L197.2,106.4 L196.9,106.1 L196.7,105.9 L196.4,105.7 L196.2,105.6 L195.9,105.5 L195.7,105.4 L195.5,105.4 L195.3,105.4 L195.1,105.5 L194.8,105.6 L194.6,105.7 L194.4,105.9 L194.2,106.1 L194,106.3 L193.8,106.5 L193.6,106.7 L193.4,107 L193.3,107.3 L193.1,107.5 L192.9,107.8 L192.7,108 L192.5,108.3 L192.4,108.5 L192.2,108.7 L192,108.9 L191.9,109.1 L191.7,109.3 L191.5,109.4 L191.4,109.5 L191.2,109.6 L191.1,109.7 L190.9,109.7 L190.8,109.7 L190.6,109.7 L190.5,109.7 L190.3,109.6 L190.2,109.5 L190.1,109.4 L189.9,109.3 L189.8,109.1 L189.7,109 L189.5,108.8 L189.4,108.6 L189.3,108.5 L189.1,108.3 L189,108.1 L188.9,107.9 L188.8,107.7 L188.6,107.6 L188.5,107.4 L188.4,107.3 L188.3,107.2 L188.2,107.1 L188.1,107 L188,106.9 L187.9,106.8 L187.7,106.8 L187.6,106.8 L187.5,106.8 L187.4,106.8 L187.3,106.8 L187.2,106.9 L187.1,106.9 L187,107 L186.9,107.1 L186.8,107.2 L186.7,107.3 L186.6,107.5 L186.5,107.6 L186.4,107.7 L186.3,107.8 L186.3,108 L186.2,108.1 L186.1,108.2 L186,108.3 L185.9,108.5 L185.8,108.6 L185.7,108.6 L185.6,108.7 L185.6,108.8 L185.5,108.8 L185.4,108.9 L185.3,108.9 L185.2,108.9 L185.2,108.9 L185.1,108.9 L185,108.9 L184.9,108.8 L184.9,108.8 L184.8,108.7 L184.7,108.6 L184.6,108.6 L184.6,108.5 L184.5,108.4 L184.4,108.3 L184.3,108.2 L184.3,108.1 L184.2,108 L184.1,107.9 L184.1,107.8 L184,107.7 L183.9,107.6 L183.9,107.5 L183.8,107.5 L183.7,107.4 L183.7,107.4 L183.6,107.3 L183.5,107.3 L183.5,107.3 L183.4,107.3 L183.4,107.3 L183.3,107.3 L183.2,107.3 L183.2,107.4 L183.1,107.4 L183.1,107.5 L183,107.5 L182.9,107.6 L182.9,107.6 L182.8,107.7 L182.8,107.8 L182.7,107.9 L182.7,108 L182.6,108 L182.6,108.1 L182.5,108.2 L182.4,108.3 L182.4,108.3 L182.3,108.4 L182.3,108.4 L182.2,108.5 L182.2,108.5 L182.1,108.5 L182.1,108.6 L182,108.6 L182,108.6 L181.9,108.6 L181.9,108.6 L181.8,108.5 L181.8,108.5 L181.7,108.5 L181.7,108.4 L181.6,108.4 L181.6,108.3 L181.6,108.3 L181.5,108.2 L181.5,108.1 L181.4,108.1 L181.4,108 L181.3,107.9 L181.3,107.9 L181.2,107.8 L181.2,107.8 L181.2,107.7 L181.1,107.7 L181.1,107.6 L181,107.6 L181,107.6 L180.9,107.6 L180.9,107.5 L180.9,107.5 L180.8,107.5 L180.8,107.5 L180.7,107.6 L180.7,107.6 L180.7,107.6 L180.6,107.6 L180.6,107.7 L180.6,107.7 L180.5,107.8 L180.5,107.8 L180.4,107.9 L180.4,107.9 L180.4,108 L180.3,108 L180.3,108.1 L180.3,108.1 L180.2,108.2 L180.2,108.2 L180.1,108.2 L180.1,108.3 L180.1,108.3 L180,108.3 L180,108.4 L180,108.4 L179.9,108.4 L179.9,108.4 L179.9,108.4 L179.8,108.4 L179.8,108.4 L179.8,108.4 L179.7,108.3 L179.7,108.3 L179.7,108.3 L179.6,108.2 L179.6,108.2 L179.6,108.2 L179.6,108.1 L179.5,108.1 L179.5,108 L179.5,108 L179.4,107.9 L179.4,107.9 L179.4,107.9 L179.3,107.8 L179.3,107.8 L179.3,107.8 L179.2,107.7 L179.2,107.7 L179.2,107.7 L179.2,107.7 L179.1,107.7 L179.1,107.7 L179.1,107.7 L179,107.7 L179,107.7 L179,107.7 L179,107.7 L178.9,107.8 L178.9,107.8 L178.9,107.8 L178.9,107.8 L178.8,107.9 L178.8,107.9 L178.8,108 L178.7,108 L178.7,108 L178.7,108.1 L178.7,108.1 L178.6,108.1 L178.6,108.2 L178.6,108.2 L178.6,108.2 L178.5,108.2 L178.5,108.3 L178.5,108.3 L178.5,108.3 L178.4,108.3 L178.4,108.3 L178.4,108.3 L178.4,108.3 L178.3,108.3 L178.3,108.2 L178.3,108.2 L178.3,108.2 L178.3,108.2 L178.2,108.2 L178.2,108.1 L178.2,108.1 L178.2,108.1 L178.1,108 L178.1,108" class="u" stroke-width="1.7"/><circle cx="170" cy="108" r="6" fill="#E0B400" stroke="none"/><text x="233.3" y="39" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">y = x²</text><text x="229.3" y="185" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">y = −x²</text></svg>
<figcaption>The two black curves meet in the gold point. So does everything between them.</figcaption>
</figure>

:::formula Sandwich theorem
If ${f(x)\le g(x)\le h(x)}$ near a, and f and h both tend to ${l}$ as ${x\to a}{,}$ then
$$\lim_{x\to a}g(x)=l$$
:::

The [[sandwich theorem|sandwich-theorem]] turns a hard limit into two easy ones.

```ng-explain
id: check-squeeze
prompt: Near 0 we know 3 − x² ≤ g(x) ≤ 3 + x². What is the limit of g at 0?
lines: 1
answer: Both borders head for 3, so g does too.
```

**In one breath:** Two walls meet, and whatever is between them arrives there.

## Three areas in one circle

*NCERT 12.4, Fig 12.10*

```ng-figure
id: sector
title: Small triangle, sector, big triangle
svg:
<svg viewBox="0 0 340 250" role="img" aria-label="Unit circle with a small triangle, a sector and a big triangle" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M40,206 L240,206 L240,49.7 Z" fill="currentColor" fill-opacity="0.07" stroke="none"/><path d="M40,206 L240,206 L240,201.6 L239.8,197.2 L239.6,192.7 L239.2,188.3 L238.8,183.9 L238.2,179.5 L237.6,175.2 L236.9,170.8 L236.1,166.5 L235.1,162.1 L234.1,157.8 L233,153.6 L231.8,149.3 L230.5,145.1 L229.1,140.9 L227.6,136.7 L226,132.6 L224.4,128.5 L222.6,124.4 L220.8,120.4 L218.8,116.4 L216.8,112.5 L214.7,108.6 L212.5,104.8 L210.2,101 L207.9,97.3 L205.4,93.6 L202.9,90 L200.3,86.4 L197.6,82.9 Z" class="uf" fill-opacity="0.22" stroke="none"/><path d="M40,206 L240,206 L197.6,82.9 Z" fill="#E0B400" fill-opacity="0.35" stroke="none"/><path d="M40,206 L240,206 L240,49.7 Z" stroke-width="1.8"/><path d="M240,206 L240,201.6 L239.8,197.2 L239.6,192.7 L239.2,188.3 L238.8,183.9 L238.2,179.5 L237.6,175.2 L236.9,170.8 L236.1,166.5 L235.1,162.1 L234.1,157.8 L233,153.6 L231.8,149.3 L230.5,145.1 L229.1,140.9 L227.6,136.7 L226,132.6 L224.4,128.5 L222.6,124.4 L220.8,120.4 L218.8,116.4 L216.8,112.5 L214.7,108.6 L212.5,104.8 L210.2,101 L207.9,97.3 L205.4,93.6 L202.9,90 L200.3,86.4 L197.6,82.9" class="u" stroke-width="3"/><path d="M240,206 L197.6,82.9" stroke="#E0B400" stroke-width="2.4"/><path d="M197.6,82.9 L197.6,206" stroke-width="1.4" stroke-dasharray="4 4"/><path d="M231,206 L231,197 L240,197" stroke-width="1.1"/><path d="M74,206 L73.9,204.1 L73.8,202.2 L73.5,200.4 L73.2,198.5 L72.7,196.7 L72.1,194.9 L71.5,193.2 L70.7,191.5 L69.9,189.8 L68.9,188.2 L67.9,186.6 L66.8,185.1" stroke-width="1.4"/><text x="28" y="212" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">O</text><text x="244" y="223" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">A</text><text x="244" y="42.7" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">B</text><text x="188.6" y="73.9" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">C</text><text x="197.6" y="223" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">D</text><text x="88" y="197" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">x</text><text x="134" y="223" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="250" y="117.9" font-size="13" text-anchor="start" fill="currentColor" stroke="none">tan x</text><text x="189.6" y="164.4" font-size="13" text-anchor="end" fill="currentColor" stroke="none">sin x</text></svg>
caption: Radius 1, angle x in radians. Each shape lies inside the next.
part: 112, 184 | Triangle OAC | Base 1, height sin x. Area ½ sin x.
part: 227, 148 | Sector OAC | Its part of the circle: area ½ x.
part: 228, 84 | Triangle OAB | Base 1, height tan x. Area ½ tan x.
```

Compare the areas and drop the ½. For ${0<x<\frac\pi2}{:}$

$$\sin x<x<\tan x$$

Divide by ${\sin x}{,}$ which is positive, and turn the fractions over. The signs turn too:

$$\cos x<\frac{\sin x}x<1$$

Here is the sandwich. As ${x\to0}{,}$ cos x heads for 1, and the other wall **is** 1.

```ng-derive
id: derive-sinx
title: Prove the sine limit
prompt: Prove with a labelled drawing that ${\dfrac{\sin x}x}$ tends to 1 as x tends to 0 (x in radians).
time: 8
check: Unit circle with O, A, B, C and the angle x labelled | 1
check: Three areas compared: ½ sin x < ½ x < ½ tan x | 1
check: Divided by sin x and turned over: cos x < sin x / x < 1 | 1
check: The same for negative x, because sin(−x)/(−x) = sin x / x | 1
check: cos x tends to 1, sandwich theorem, result | 1
```

```ng-draw
id: draw-sector
title: Draw the three areas
svg: ref: notes#sector
time: 4
```

**In one breath:** Triangle, sector, triangle: sin x < x < tan x.

## The angle and its sine become twins

*NCERT Theorem 5 (i)*

:::formula The sine limit
$$\lim_{x\to0}\frac{\sin x}x=1$$
x in **radians**; also ${\lim\limits_{x\to0}\dfrac{\tan x}x=1}$
:::

```ng-graph
id: sinc-graph
title: Between two walls
x: angle x (rad) | -3 | 3
y: height | -0.2 | 1.2
curve: sin x ÷ x | sin(k*x)/x
curve: cos x | cos(x)
curve: wall | 1
slider: k | k in sin kx ÷ x | 0.2 | 1 | 0.1 | 1
note: With k = 1 the curve is caught at height 1. Make k smaller: now it heads for k. Why? The next section tells.
```

**Why radians?** In degrees the angle is a bigger number for the same turn. The limit would be ${\frac\pi{180}\approx0.0175}.$ Radians are chosen so that it is 1.

<figure class="fig" id="poly">
<svg viewBox="0 0 340 142" role="img" aria-label="A circle with a polygon of 6, 12 and 24 corners inside" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="58" cy="56" r="46" stroke="#E0B400" stroke-width="2"/><path d="M104,56 L81,16.2 L35,16.2 L12,56 L35,95.8 L81,95.8 Z" class="uf" fill-opacity="0.18" stroke="none"/><path d="M104,56 L81,16.2 L35,16.2 L12,56 L35,95.8 L81,95.8 Z" class="u" stroke-width="1.8"/><path d="M58,56 L104,56" stroke-width="1.1"/><path d="M58,56 L81,16.2" stroke-width="1.1"/><text x="58" y="120" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">6 corners</text><text x="58" y="136" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">2.598</text><circle cx="170" cy="56" r="46" stroke="#E0B400" stroke-width="2"/><path d="M216,56 L209.8,33 L193,16.2 L170,10 L147,16.2 L130.2,33 L124,56 L130.2,79 L147,95.8 L170,102 L193,95.8 L209.8,79 Z" class="uf" fill-opacity="0.18" stroke="none"/><path d="M216,56 L209.8,33 L193,16.2 L170,10 L147,16.2 L130.2,33 L124,56 L130.2,79 L147,95.8 L170,102 L193,95.8 L209.8,79 Z" class="u" stroke-width="1.8"/><path d="M170,56 L216,56" stroke-width="1.1"/><path d="M170,56 L209.8,33" stroke-width="1.1"/><text x="170" y="120" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">12 corners</text><text x="170" y="136" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3.000</text><circle cx="282" cy="56" r="46" stroke="#E0B400" stroke-width="2"/><path d="M328,56 L326.4,44.1 L321.8,33 L314.5,23.5 L305,16.2 L293.9,11.6 L282,10 L270.1,11.6 L259,16.2 L249.5,23.5 L242.2,33 L237.6,44.1 L236,56 L237.6,67.9 L242.2,79 L249.5,88.5 L259,95.8 L270.1,100.4 L282,102 L293.9,100.4 L305,95.8 L314.5,88.5 L321.8,79 L326.4,67.9 Z" class="uf" fill-opacity="0.18" stroke="none"/><path d="M328,56 L326.4,44.1 L321.8,33 L314.5,23.5 L305,16.2 L293.9,11.6 L282,10 L270.1,11.6 L259,16.2 L249.5,23.5 L242.2,33 L237.6,44.1 L236,56 L237.6,67.9 L242.2,79 L249.5,88.5 L259,95.8 L270.1,100.4 L282,102 L293.9,100.4 L305,95.8 L314.5,88.5 L321.8,79 L326.4,67.9 Z" class="u" stroke-width="1.8"/><path d="M282,56 L328,56" stroke-width="1.1"/><path d="M282,56 L326.4,44.1" stroke-width="1.1"/><text x="282" y="120" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">24 corners</text><text x="282" y="136" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3.106</text></svg>
<figcaption>Area of the polygon in a circle of radius 1.</figcaption>
</figure>

A polygon with n corners consists of n thin triangles. Its area is ${\frac n2\sin\frac{2\pi}n}.$ For large n the angle and its sine are twins, so the area heads for ${\frac n2\cdot\frac{2\pi}n=\pi}.$

```ng-explain
id: check-sine
prompt: Without a calculator: what is sin 0.02, roughly? And what is sin 2°, roughly?
lines: 2
answer: sin 0.02 ≈ 0.02. Two degrees are 2π/180 ≈ 0.035 radians, so sin 2° ≈ 0.035.
```

**In one breath:** For small radians, sin x and tan x are as good as x.

## Make the angles match

*NCERT Example 4 · Exercise 12.1, Q 13 to 22*

The limit is 1 only if the **same** angle stands in the sine and below it. Put in what is missing and take it out again.

:::skeleton Find the limit of sin 6x ÷ sin 4x at 0 (2 marks)
$$\begin{aligned}&\lim_{x\to0}\frac{\sin6x}{6x}\cdot\frac{4x}{\sin4x}\cdot\frac{6x}{4x}\quad[1]\\&=1\cdot1\cdot\frac64=\boxed{\frac32}\quad[1]\end{aligned}$$
:::

:::formula Sine and tangent with factors
$$\lim_{x\to0}\frac{\sin ax}{bx}=\frac ab$$
$$\lim_{x\to0}\frac{\sin ax}{\sin bx}=\frac ab$$
the same with tan; ${b\ne0}$
:::

```ng-video
id: video-trig
title: Limit of trigonometric functions | Limits and derivatives | Grade 11 | Math | Khan Academy
youtube: https://www.youtube.com/watch?v=-g2p9PGkic0
channel: Khan Academy India - English
note: Then make up three limits of your own that come out as 1, as 5 and as 2/7.
```

```ng-numerical
id: num-sine
title: Matching angles
question: Find the limit of sin {{a}}x ÷ tan {{b}}x as x → 0. Give a decimal number.
var: a | 2 | 9 | 1
var: b | 2 | 8 | 1
answer: a/b
dp: 2
step: Near 0, sin {{a}}x behaves like {{a}}x and tan {{b}}x like {{b}}x.
step: {{a}} ÷ {{b}} = **{{a/b:2}}**
```

**In one breath:** Same angle above and below, then 1; the left-over numbers are the answer.

## One minus cosine

*NCERT Theorem 5 (ii) · Exercise 12.1, Q 17, 21*

Turn it into a sine: ${1-\cos x=2\sin^2\frac x2}.$

$$\begin{aligned}\frac{1-\cos x}{x^2}&=\frac{2\sin^2\frac x2}{4\left(\frac x2\right)^2}\\&=\frac12\left(\frac{\sin\frac x2}{\frac x2}\right)^2\to\frac12\end{aligned}$$

:::formula The cosine limits
$$\lim_{x\to0}\frac{1-\cos x}x=0$$
$$\lim_{x\to0}\frac{1-\cos x}{x^2}=\frac12$$
:::

Over x it dies, over x² it lives: near 0, ${1-\cos x}$ is about ${\frac{x^2}2}.$

**If x goes somewhere else,** shift it to 0. For ${\lim\limits_{x\to\pi/2}\dfrac{\cos x}{\frac\pi2-x}}$ put ${y=\frac\pi2-x}.$ Then ${\cos x=\sin y}{,}$ and the limit is 1.

```ng-explain
id: check-cos
prompt: Find the limit of (1 − cos 2x) ÷ x² as x → 0.
lines: 2
answer: 1 − cos 2x = 2 sin² x. So it is 2 (sin x / x)², and the limit is 2.
```

**In one breath:** 1 − cos x becomes 2 sin² of the half angle.

## Two limits with e

*In CBSE's syllabus line, not in the reprint of the book*

Every curve ${y=b^x}$ passes through ${(0,1)}{,}$ but with different steepness. For 2 the slope there is about 0.69, for 3 about 1.10. In between lies one base with slope exactly 1: ${e\approx2.718}.$

<figure class="fig" id="expo">
<svg viewBox="0 0 340 232" role="img" aria-label="The curves of e to the x and ln x with their tangents of slope 1" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M26,137.2 L312,137.2" stroke-width="1.3" stroke-opacity=".7"/><path d="M307,133.7 L313,137.2 L307,140.7" stroke-width="1.3" stroke-opacity=".7"/><path d="M145.3,214 L145.3,14" stroke-width="1.3" stroke-opacity=".7"/><path d="M141.8,19 L145.3,13 L148.8,19" stroke-width="1.3" stroke-opacity=".7"/><text x="312" y="130.2" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">x</text><text x="153.3" y="19" font-size="12" text-anchor="start" fill="currentColor" stroke="none">y</text><path d="M26,133.2 L28.9,132.9 L31.8,132.7 L34.7,132.4 L37.6,132.1 L40.5,131.8 L43.4,131.5 L46.3,131.2 L49.2,130.9 L52.1,130.5 L55,130.1 L57.9,129.7 L60.8,129.3 L63.7,128.8 L66.7,128.3 L69.6,127.8 L72.5,127.3 L75.4,126.7 L78.3,126.1 L81.2,125.5 L84.1,124.8 L87,124.1 L89.9,123.3 L92.8,122.5 L95.7,121.7 L98.6,120.8 L101.5,119.8 L104.4,118.8 L107.3,117.8 L110.2,116.7 L113.1,115.5 L116,114.2 L118.9,112.9 L121.8,111.5 L124.7,110 L127.6,108.4 L130.5,106.8 L133.4,105 L136.3,103.2 L139.2,101.2 L142.1,99.1 L145.1,97 L148,94.6 L150.9,92.2 L153.8,89.6 L156.7,86.8 L159.6,83.9 L162.5,80.9 L165.4,77.6 L168.3,74.2 L171.2,70.6 L174.1,66.7 L177,62.7 L179.9,58.4 L182.8,53.8 L185.7,49 L188.6,44 L191.5,38.6 L194.4,32.9 L197.3,26.9 L200.2,20.6" class="u" stroke-width="2.4"/><path d="M153,213.9 L154.9,205 L156.9,197.7 L158.8,191.6 L160.7,186.2 L162.6,181.5 L164.5,177.3 L166.4,173.4 L168.3,169.9 L170.2,166.7 L172.2,163.7 L174.1,161 L176,158.4 L177.9,155.9 L179.8,153.6 L181.7,151.4 L183.6,149.4 L185.5,147.4 L187.5,145.5 L189.4,143.7 L191.3,142 L193.2,140.4 L195.1,138.8 L197,137.3 L198.9,135.8 L200.8,134.4 L202.7,133 L204.7,131.7 L206.6,130.4 L208.5,129.2 L210.4,128 L212.3,126.8 L214.2,125.7 L216.1,124.6 L218,123.5 L220,122.5 L221.9,121.4 L223.8,120.4 L225.7,119.5 L227.6,118.5 L229.5,117.6 L231.4,116.7 L233.3,115.8 L235.3,114.9 L237.2,114.1 L239.1,113.2 L241,112.4 L242.9,111.6 L244.8,110.8 L246.7,110.1 L248.6,109.3 L250.6,108.6 L252.5,107.9 L254.4,107.1 L256.3,106.4 L258.2,105.7 L260.1,105.1 L262,104.4 L263.9,103.7 L265.8,103.1 L267.8,102.5 L269.7,101.8 L271.6,101.2 L273.5,100.6 L275.4,100 L277.3,99.4 L279.2,98.8 L281.1,98.3 L283.1,97.7 L285,97.1 L286.9,96.6 L288.8,96.1 L290.7,95.5 L292.6,95 L294.5,94.5 L296.4,94 L298.4,93.5 L300.3,92.9 L302.2,92.5 L304.1,92 L306,91.5" stroke-width="2"/><path d="M41.6,177.6 L238.6,24" stroke="#E0B400" stroke-width="2.2"/><path d="M101.2,212 L300.8,56.4" stroke="#E0B400" stroke-width="2.2"/><circle cx="145.3" cy="96.8" r="4.5" fill="currentColor" stroke="none"/><circle cx="197.1" cy="137.2" r="4.5" fill="currentColor" stroke="none"/><text x="135.3" y="92.8" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="202.1" y="153.2" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="178.2" y="34" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">eˣ</text><text x="296.8" y="112.8" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">ln x</text></svg>
<figcaption>The gold tangents both have slope 1.</figcaption>
</figure>

:::formula Limits with e and ln
$$\lim_{x\to0}\frac{e^x-1}x=1$$
$$\lim_{x\to0}\frac{\ln(1+x)}x=1$$
CBSE and many books write log for ln here
:::

The second follows from the first: put ${y=e^x-1}{,}$ then ${x=\ln(1+y)}.$ Matching works as with sine: ${\dfrac{e^{3x}-1}x=3\cdot\dfrac{e^{3x}-1}{3x}\to3}.$

```ng-explain
id: check-e
prompt: Find the limits at 0 of (e⁵ˣ − 1) ÷ 2x and of ln(1 + 2x) ÷ x.
lines: 2
answer: 5/2 and 2.
```

**In one breath:** At 0 both curves leave with slope 1.

## The derivative at a point

*NCERT 12.5, Definition 1 · Examples 5 to 8*

Now the trolley's question can be asked of any function. How fast does f change at a?

:::formula Derivative at a
$$f'(a)=\lim_{h\to0}\frac{f(a+h)-f(a)}h$$
if this limit exists; read “f dash of a”
:::

It is always ${\frac00}$ at first, and it is always the same **four steps**: write f(a + h) · subtract f(a) · divide by h · let h go to 0.

:::skeleton Find f′(2) for f(x) = 2x² − 3x from the definition (3 marks)
$$\begin{aligned}f(2+h)&=2(2+h)^2-3(2+h)\\&=2+5h+2h^2\quad[1]\end{aligned}$$
$$\frac{f(2+h)-f(2)}h=5+2h\quad[1]$$
$$\boxed{f'(2)=\lim_{h\to0}(5+2h)=5}\quad[1]$$
:::

:::tip Everything without h must go
After the subtraction every term has a factor h. If a term without h is left over, there is a slip in f(a + h).
:::

```ng-numerical
id: num-point
title: Derivative at a point
question: f(x) = {{p}}x² + {{q}}x. Find f′({{a}}) from the definition.
var: p | 2 | 6 | 1
var: q | 2 | 9 | 1
var: a | 1 | 5 | 1
answer: 2*p*a+q
step: f(a + h) − f(a) = {{p}}(2 · {{a}} · h + h²) + {{q}}h
step: Divided by h: {{2*p*a}} + {{q}} + {{p}}h
step: h → 0: **{{2*p*a+q}}**
```

**In one breath:** a + h, minus, divided by h, h to zero.

## The slope of the tangent

*NCERT 12.5, Fig 12.11*

```ng-figure
id: tri
title: The picture behind the definition
svg:
<svg viewBox="0 0 340 238" role="img" aria-label="A curve with the chord PQ, the triangle PQR and the tangent at P" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M34,208 L316,208" stroke-width="1.3" stroke-opacity=".7"/><path d="M311,204.5 L317,208 L311,211.5" stroke-width="1.3" stroke-opacity=".7"/><path d="M34,208 L34,12" stroke-width="1.3" stroke-opacity=".7"/><path d="M30.5,17 L34,11 L37.5,17" stroke-width="1.3" stroke-opacity=".7"/><path d="M34,181.9 L38.7,181.8 L43.3,181.7 L48,181.5 L52.6,181.2 L57.3,180.8 L61.9,180.3 L66.6,179.8 L71.3,179.1 L75.9,178.4 L80.6,177.5 L85.2,176.6 L89.9,175.6 L94.5,174.6 L99.2,173.4 L103.9,172.1 L108.5,170.8 L113.2,169.4 L117.8,167.9 L122.5,166.2 L127.2,164.6 L131.8,162.8 L136.5,160.9 L141.1,159 L145.8,156.9 L150.4,154.8 L155.1,152.6 L159.8,150.3 L164.4,147.9 L169.1,145.5 L173.7,142.9 L178.4,140.3 L183,137.6 L187.7,134.7 L192.4,131.8 L197,128.9 L201.7,125.8 L206.3,122.6 L211,119.4 L215.6,116 L220.3,112.6 L225,109.1 L229.6,105.5 L234.3,101.8 L238.9,98.1 L243.6,94.2 L248.2,90.3 L252.9,86.3 L257.6,82.1 L262.2,77.9 L266.9,73.7 L271.5,69.3 L276.2,64.8 L280.8,60.3 L285.5,55.7 L290.2,50.9 L294.8,46.1 L299.5,41.2 L304.1,36.3 L308.8,31.2 L313.4,26.1" class="u" stroke-width="2.4"/><path d="M37.5,201.8 L306.6,90.7" stroke="#E0B400" stroke-width="2.6"/><path d="M75.4,202.4 L306.6,46.5" stroke-width="1.4" stroke-dasharray="5 4"/><path d="M137.5,160.5 L268.6,160.5" stroke-width="1.8"/><path d="M268.6,160.5 L268.6,72.1" stroke-width="1.8"/><path d="M137.5,208 L137.5,160.5" stroke-width="1.1" stroke-dasharray="3 4" stroke-opacity=".6"/><path d="M268.6,208 L268.6,160.5" stroke-width="1.1" stroke-dasharray="3 4" stroke-opacity=".6"/><circle cx="137.5" cy="160.5" r="4.5" fill="currentColor" stroke="none"/><circle cx="268.6" cy="72.1" r="4.5" fill="currentColor" stroke="none"/><text x="128.5" y="152.5" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">P</text><text x="258.6" y="63.1" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">Q</text><text x="278.6" y="174.5" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">R</text><text x="137.5" y="224" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">a</text><text x="268.6" y="224" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">a + h</text><text x="203.1" y="176.5" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">h</text></svg>
caption: PR is h. RQ is f(a + h) − f(a). Their quotient is the slope of PQ.
part: 180, 131 | The secant PQ | Its slope is the fraction in the definition.
part: 268, 134 | The rise RQ | f(a + h) − f(a).
part: 290, 97 | The tangent at P | Its slope is the limit: f′(a) = tan ψ, with ψ the angle to the x-axis.
```

So ${f'(a)}$ **is** the slope of the [[tangent|tangent-line]]. With a point and a slope you have its equation (Ch 9).

Take ${y=x^2}$ at ${(1,1)}{,}$ where the slope is 2: ${y-1=2(x-1)}{,}$ so ${y=2x-1}.$

```ng-explain
id: check-tangent
prompt: For f(x) = 2x² − 3x we found f′(2) = 5. Write the tangent at x = 2.
lines: 2
answer: f(2) = 2, so y − 2 = 5(x − 2), or y = 5x − 8.
```

**In one breath:** Derivative at a = slope of the tangent at a.

## Uphill, downhill, flat

*NCERT 12.5, a look ahead*

<figure class="fig" id="signs">
<svg viewBox="0 0 340 176" role="img" aria-label="A hill and a valley: slopes positive, zero, negative, zero, positive" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M26.1,145.3 L29.7,134.5 L33.2,124.5 L36.8,115.1 L40.3,106.4 L43.9,98.3 L47.4,90.9 L51,84.1 L54.5,77.8 L58.1,72.2 L61.6,67.1 L65.1,62.5 L68.7,58.5 L72.2,54.9 L75.8,51.9 L79.3,49.3 L82.9,47.2 L86.4,45.5 L90,44.2 L93.5,43.3 L97.1,42.8 L100.6,42.6 L104.2,42.8 L107.7,43.3 L111.3,44.1 L114.8,45.2 L118.3,46.6 L121.9,48.2 L125.4,50.1 L129,52.1 L132.5,54.4 L136.1,56.9 L139.6,59.5 L143.2,62.2 L146.7,65.1 L150.3,68.1 L153.8,71.2 L157.4,74.3 L160.9,77.5 L164.5,80.7 L168,84 L171.5,87.3 L175.1,90.5 L178.6,93.7 L182.2,96.8 L185.7,99.9 L189.3,102.9 L192.8,105.8 L196.4,108.5 L199.9,111.1 L203.5,113.6 L207,115.9 L210.6,117.9 L214.1,119.8 L217.7,121.4 L221.2,122.8 L224.7,123.9 L228.3,124.7 L231.8,125.2 L235.4,125.4 L238.9,125.2 L242.5,124.7 L246,123.8 L249.6,122.5 L253.1,120.8 L256.7,118.7 L260.2,116.1 L263.8,113.1 L267.3,109.5 L270.9,105.5 L274.4,100.9 L277.9,95.8 L281.5,90.2 L285,83.9 L288.6,77.1 L292.1,69.7 L295.7,61.6 L299.2,52.9 L302.8,43.5 L306.3,33.5 L309.9,22.7" class="u" stroke-width="2.4"/><path d="M41.3,100.8 L65,59.5" stroke="#E0B400" stroke-width="3"/><text x="37.2" y="74.1" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">+</text><path d="M74,42.6 L126.9,42.6" stroke="#E0B400" stroke-width="3"/><text x="100.4" y="28.6" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">0</text><path d="M149.8,67.3 L186.2,100.7" stroke="#E0B400" stroke-width="3"/><text x="184" y="78" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">−</text><path d="M209.1,125.4 L262,125.4" stroke="#E0B400" stroke-width="3"/><text x="235.6" y="149.4" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">0</text><path d="M271,108.5 L294.7,67.2" stroke="#E0B400" stroke-width="3"/><text x="266.8" y="87.9" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">+</text><text x="170" y="170" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">the sign of the slope, from left to right</text></svg>
<figcaption>Walk from left to right and watch only the gold pieces.</figcaption>
</figure>

A positive derivative means **rising**, a negative one **falling**, zero means **flat** for a moment. The sign has a meaning in every story: a tank that empties, a fever that falls, a price that climbs. Its unit is always “unit of f per unit of x”.

Where a graph has a **corner**, there is no derivative. At 0 the slope of ${|x|}$ is −1 on the left and 1 on the right: no common limit.

<figure class="fig" id="corner">
<svg viewBox="0 0 340 150" role="img" aria-label="The graph of the modulus of x with a corner at zero" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M40,126 L306,126" stroke-width="1.3" stroke-opacity=".7"/><path d="M301,122.5 L307,126 L301,129.5" stroke-width="1.3" stroke-opacity=".7"/><path d="M170,126 L170,12" stroke-width="1.3" stroke-opacity=".7"/><path d="M166.5,17 L170,11 L173.5,17" stroke-width="1.3" stroke-opacity=".7"/><text x="306" y="119" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">x</text><text x="178" y="17" font-size="12" text-anchor="start" fill="currentColor" stroke="none">y</text><path d="M40,18 L170,126" class="u" stroke-width="2.6"/><path d="M170,126 L300,18" class="u" stroke-width="2.6"/><circle cx="170" cy="126" r="6" fill="#E0B400" stroke="none"/><text x="45" y="96" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">slope −1</text><text x="293" y="96" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">slope 1</text></svg>
<figcaption>Two slopes meet at the gold point, so there is no tangent.</figcaption>
</figure>

```ng-explain
id: check-sign
prompt: V(t) is the water in a tank in litres, t in minutes. What does V′(10) = −3 say?
lines: 2
answer: At the 10th minute the tank loses 3 litres per minute. It says nothing about how much water is in it.
```

**In one breath:** Plus is up, minus is down, zero is flat.

## Every point gets a slope

*NCERT Definition 2 · Examples 9 to 12*

Do the four steps with the letter x in place of a number, and you get all slopes at once: a new function, the [[derivative]]. This way is called the [[first principle|first-principle]].

:::formula First principle
$$f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}h$$
also written ${\dfrac{dy}{dx}}$ or ${\dfrac{d}{dx}f(x)}$
:::

<figure class="fig" id="pair">
<svg viewBox="0 0 340 300" role="img" aria-label="Above y = x squared with three tangents, below the line y = 2x of their slopes" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M40,168 L316,168" stroke-width="1.3" stroke-opacity=".7"/><path d="M311,164.5 L317,168 L311,171.5" stroke-width="1.3" stroke-opacity=".7"/><path d="M175,168 L175,12" stroke-width="1.3" stroke-opacity=".7"/><path d="M171.5,17 L175,11 L178.5,17" stroke-width="1.3" stroke-opacity=".7"/><text x="316" y="161" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">x</text><path d="M40,236 L316,236" stroke-width="1.3" stroke-opacity=".7"/><path d="M311,232.5 L317,236 L311,239.5" stroke-width="1.3" stroke-opacity=".7"/><path d="M175,286 L175,180" stroke-width="1.3" stroke-opacity=".7"/><path d="M171.5,185 L175,179 L178.5,185" stroke-width="1.3" stroke-opacity=".7"/><text x="316" y="229" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">x</text><path d="M46.1,17.7 L50.4,27.5 L54.7,37 L59,46.2 L63.3,55.1 L67.6,63.6 L71.9,71.8 L76.2,79.6 L80.5,87.2 L84.8,94.3 L89.1,101.2 L93.4,107.7 L97.7,113.9 L102,119.7 L106.3,125.2 L110.6,130.4 L114.9,135.3 L119.2,139.8 L123.5,143.9 L127.7,147.8 L132,151.3 L136.3,154.5 L140.6,157.3 L144.9,159.8 L149.2,162 L153.5,163.8 L157.8,165.3 L162.1,166.5 L166.4,167.3 L170.7,167.8 L175,168 L179.3,167.8 L183.6,167.3 L187.9,166.5 L192.2,165.3 L196.5,163.8 L200.8,162 L205.1,159.8 L209.4,157.3 L213.7,154.5 L218,151.3 L222.2,147.8 L226.5,143.9 L230.8,139.8 L235.1,135.3 L239.4,130.4 L243.7,125.2 L248,119.7 L252.3,113.9 L256.6,107.7 L260.9,101.2 L265.2,94.3 L269.5,87.2 L273.8,79.6 L278.1,71.8 L282.4,63.6 L286.7,55.1 L291,46.2 L295.3,37 L299.6,27.5 L303.9,17.7" class="u" stroke-width="2.4"/><path d="M40,286 L44.5,284.3 L49,282.7 L53.5,281 L58,279.3 L62.5,277.7 L67,276 L71.5,274.3 L76,272.7 L80.5,271 L85,269.3 L89.5,267.7 L94,266 L98.5,264.3 L103,262.7 L107.5,261 L112,259.3 L116.5,257.7 L121,256 L125.5,254.3 L130,252.7 L134.5,251 L139,249.3 L143.5,247.7 L148,246 L152.5,244.3 L157,242.7 L161.5,241 L166,239.3 L170.5,237.7 L175,236 L179.5,234.3 L184,232.7 L188.5,231 L193,229.3 L197.5,227.7 L202,226 L206.5,224.3 L211,222.7 L215.5,221 L220,219.3 L224.5,217.7 L229,216 L233.5,214.3 L238,212.7 L242.5,211 L247,209.3 L251.5,207.7 L256,206 L260.5,204.3 L265,202.7 L269.5,201 L274,199.3 L278.5,197.7 L283,196 L287.5,194.3 L292,192.7 L296.5,191 L301,189.3 L305.5,187.7 L310,186" stroke="#E0B400" stroke-width="2.6"/><path d="M86,103.2 L141.2,164.6" stroke="#E0B400" stroke-width="2.6"/><circle cx="113.6" cy="133.9" r="4" fill="currentColor" stroke="none"/><path d="M113.6,138.9 L113.6,253.7" stroke-width="1" stroke-dasharray="2 4" stroke-opacity=".6"/><circle cx="113.6" cy="258.7" r="4" fill="currentColor" stroke="none"/><path d="M138.2,168 L211.8,168" stroke="#E0B400" stroke-width="2.6"/><circle cx="175" cy="168" r="4" fill="currentColor" stroke="none"/><path d="M175,173 L175,231" stroke-width="1" stroke-dasharray="2 4" stroke-opacity=".6"/><circle cx="175" cy="236" r="4" fill="currentColor" stroke="none"/><path d="M208.8,164.6 L264,103.2" stroke="#E0B400" stroke-width="2.6"/><circle cx="236.4" cy="133.9" r="4" fill="currentColor" stroke="none"/><path d="M236.4,138.9 L236.4,208.3" stroke-width="1" stroke-dasharray="2 4" stroke-opacity=".6"/><circle cx="236.4" cy="213.3" r="4" fill="currentColor" stroke="none"/><text x="283.9" y="26" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">y = x²</text><text x="40" y="190" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">slope = 2x</text><text x="247.4" y="221.3" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">2</text><text x="99.6" y="260.7" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">−2</text><text x="186" y="251" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">0</text></svg>
<figcaption>Above the curve, below its slopes. Each dotted line joins a point with its own slope.</figcaption>
</figure>

${\dfrac{dy}{dx}}$ is **one symbol**, not a fraction. It reminds you where it came from: small change of y over small change of x.

```ng-video
id: video-first
title: Derivatives using first principle | Limits and derivatives | Grade 11 | Math | Khan Academy
youtube: https://www.youtube.com/watch?v=HvrHNR26irM
channel: Khan Academy India - English
note: Then find the derivatives of x² + 3x and of 1/x from first principle, without the video.
```

```ng-draw
id: draw-pair
title: Draw the curve and its slopes
svg: ref: notes#pair
time: 5
```

**In one breath:** The derivative is the function of all slopes.

## A square grows

*NCERT Example 10, seen with the eyes*

<figure class="fig" id="square">
<svg viewBox="0 0 340 208" role="img" aria-label="A square of side x with two gold strips of width h and a tiny corner" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M92,60 L222,60 L222,190 L92,190 Z" class="uf" fill-opacity="0.15" stroke="none"/><path d="M92,60 L222,60 L222,190 L92,190 Z" class="u" stroke-width="2"/><path d="M92,34 L222,34 L222,60 L92,60 Z" fill="#E0B400" fill-opacity="0.55" stroke="none"/><path d="M92,34 L222,34 L222,60 L92,60 Z" stroke-width="1.3"/><path d="M222,60 L248,60 L248,190 L222,190 Z" fill="#E0B400" fill-opacity="0.55" stroke="none"/><path d="M222,60 L248,60 L248,190 L222,190 Z" stroke-width="1.3"/><path d="M222,34 L248,34 L248,60 L222,60 Z" stroke-width="1.3"/><text x="157" y="130" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">x²</text><text x="157" y="52" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">x · h</text><text transform="translate(230.5,125.0) rotate(90)" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">x · h</text><text x="258" y="51" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">h²</text><text x="80" y="130" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">x</text><text x="80" y="52" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">h</text><text x="157" y="205" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">x</text><text x="235" y="205" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">h</text></svg>
<figcaption>What is new: two strips of x · h and one tiny corner.</figcaption>
</figure>

A square of side x grows by h on each side. Its area gains ${2xh+h^2}.$ Divide by h: ${2x+h}.$ The corner fades away, the two strips stay: ${(x^2)'=2x}.$

**Use it:** the field of 10 m gains about ${2\cdot10\cdot0.01=0.2}$ m². Exactly it is 0.2001. The derivative is a very good estimate for small changes.

```ng-explain
id: check-cube
prompt: A cube of edge x grows by h on three sides. Which new pieces count, and what is the derivative of x³?
lines: 2
answer: Three plates of x² · h. Three bars and a corner fade away. So the derivative is 3x².
```

**In one breath:** x² grows at two edges: 2x.

## The power rule

*NCERT Theorem 6 · Example 13 · Exercise 12.2, Q 4*

In Ch 7 you saw how ${(x+h)^n}$ begins: ${x^n+n\,x^{n-1}h+\dots}{,}$ and all further terms carry ${h^2}$ or more. Subtract ${x^n}{,}$ divide by h, let h go to 0. One term survives.

:::formula Power rule
$$\frac d{dx}\,x^n=n\,x^{n-1}$$
true for every real power n; the derivative of a constant is 0
:::

Write roots and fractions **as powers** first.

```ng-fill
id: power-fill
title: Power down in front, one less above
cols: f(x) | As a power | f′(x)
row: $x^7$ | $x^7$ | [[$7x^6$]]
row: $\dfrac1x$ | $x^{-1}$ | [[$-\dfrac1{x^2}$]]
row: $\dfrac1{x^3}$ | $x^{-3}$ | [[$-\dfrac3{x^4}$]]
row: $\sqrt x$ | $x^{1/2}$ | [[$\dfrac1{2\sqrt x}$]]
row: $5$ | $5x^0$ | [[$0$]]
```

:::skeleton Derivative of √x from first principle (3 marks)
$$\begin{aligned}&\lim_{h\to0}\frac{\sqrt{x+h}-\sqrt x}h\quad[1]\\&=\lim_{h\to0}\frac{(x+h)-x}{h(\sqrt{x+h}+\sqrt x)}\quad[1]\\&=\boxed{\frac1{2\sqrt x}}\quad[1]\end{aligned}$$
:::

**In one breath:** Power in front, then one less.

## Sums go term by term

*NCERT 12.5.1, Theorems 5 (i), (ii) and 7 · Examples 13, 14*

Slopes add like heights. A constant factor stays in front. So a polynomial is done in one line.

:::skeleton Where is the tangent of 2x³ − 9x² + 12x horizontal? (3 marks)
$$f'(x)=6x^2-18x+12\quad[1]$$
Horizontal means ${f'(x)=0}{:}$ [1]
$$6(x-1)(x-2)=0$$
$$\boxed{x=1\ \text{ or }\ x=2}\quad[1]$$
:::

**A long sum, one look:** for ${1+x+x^2+\dots+x^{20}}$ the derivative at 1 is ${1+2+\dots+20=210}.$

```ng-explain
id: check-poly
prompt: Differentiate 4x⁵ − 3x² + 7x − 9 and find the slope at x = 1.
lines: 2
answer: 20x⁴ − 6x + 7. At 1: 20 − 6 + 7 = 21.
```

**In one breath:** Term by term, factors stay, constants vanish.

## The product rule

*NCERT Theorem 5 (iii) · Example 18 · Exercise 12.2, Q 9*

Is the derivative of a product the product of the derivatives? Test it: ${x\cdot x}$ has the derivative 2x, but ${1\cdot1=1}.$ **No.** Look at a rectangle.

<figure class="fig" id="rect">
<svg viewBox="0 0 340 190" role="img" aria-label="A rectangle u by v that grows on two sides" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M70,52 L240,52 L240,156 L70,156 Z" class="uf" fill-opacity="0.15" stroke="none"/><path d="M70,52 L240,52 L240,156 L70,156 Z" class="u" stroke-width="2"/><path d="M70,30 L240,30 L240,52 L70,52 Z" fill="#E0B400" fill-opacity="0.55" stroke="none"/><path d="M70,30 L240,30 L240,52 L70,52 Z" stroke-width="1.3"/><path d="M240,52 L270,52 L270,156 L240,156 Z" fill="#E0B400" fill-opacity="0.55" stroke="none"/><path d="M240,52 L270,52 L270,156 L240,156 Z" stroke-width="1.3"/><path d="M240,30 L270,30 L270,52 L240,52 Z" stroke-width="1.3"/><text x="155" y="109" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">u · v</text><text x="155" y="46" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">u · Δv</text><text transform="translate(250.5,104.0) rotate(90)" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">v · Δu</text><text x="155" y="173" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">u</text><text x="255" y="173" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">Δu</text><text x="58" y="109" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">v</text><text x="56" y="46" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">Δv</text><text x="276" y="45" font-size="12" text-anchor="start" fill="currentColor" stroke="none">tiny</text></svg>
<figcaption>Both sides grow. The tiny corner fades, two strips remain.</figcaption>
</figure>

:::formula Product rule
$$(uv)'=u'v+uv'$$
one grows while the other waits, then the other way round
:::

For ${(x^2+1)(x^3-2)}{:}$

$$\begin{aligned}&2x(x^3-2)+(x^2+1)\,3x^2\\&=5x^4+3x^2-4x\end{aligned}$$

Multiply out first and you get the same: a free check.

```ng-explain
id: check-product
prompt: Differentiate x² sin x. You may use that the derivative of sin x is cos x.
lines: 2
answer: 2x sin x + x² cos x.
```

**In one breath:** Two strips: u′v plus uv′.

## The quotient rule

*NCERT Theorem 5 (iv) · Example 15 · Exercise 12.2, Q 7 to 9*

:::formula Quotient rule
$$\left(\frac uv\right)'=\frac{u'v-uv'}{v^2}$$
where ${v\ne0}$
:::

It is the product rule in disguise. Write ${u=q\,v}{,}$ so ${u'=q'v+qv'}{,}$ and solve for ${q'}.$

:::skeleton Differentiate (3x − 1) ÷ (x + 2) (2 marks)
${u=3x-1}{,}$ ${u'=3}{,}$ ${v=x+2}{,}$ ${v'=1}$
$$\begin{aligned}&\frac{3(x+2)-(3x-1)\cdot1}{(x+2)^2}\quad[1]\\&=\boxed{\frac7{(x+2)^2}}\quad[1]\end{aligned}$$
:::

```ng-mnemonic
id: mn-quotient
title: The order in the quotient rule
trick: **Low d-high minus high d-low, square the low and away we go.**
meaning: **Low** is the part below, **high** the part above, **d** means “derivative of”. Low · d(high) − high · d(low), all over low².
prompt: Say the quotient rule as a rhyme. What comes first, and what stands below?
```

:::tip Bracket the second part
The minus belongs to all of ${u\,v'}.$ Write a bracket before you multiply out.
:::

```ng-explain
id: check-quotient
prompt: Differentiate x ÷ (x² + 1). Where is the slope zero?
lines: 2
answer: (1 · (x² + 1) − x · 2x) ÷ (x² + 1)² = (1 − x²) ÷ (x² + 1)². Zero at x = 1 and x = −1.
```

**In one breath:** Low d-high minus high d-low, over low squared.

## The slope of a wave

*NCERT Example 16 · Exercise 12.2, Q 10*

<figure class="fig" id="waves">
<svg viewBox="0 0 340 258" role="img" aria-label="Above the sine curve with slopes, below the cosine curve of these slopes" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M30,66 L320,66" stroke-width="1.3" stroke-opacity=".7"/><path d="M315,62.5 L321,66 L315,69.5" stroke-width="1.3" stroke-opacity=".7"/><path d="M30,108 L30,18" stroke-width="1.3" stroke-opacity=".7"/><path d="M26.5,23 L30,17 L33.5,23" stroke-width="1.3" stroke-opacity=".7"/><text x="320" y="59" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">x</text><path d="M30,188 L320,188" stroke-width="1.3" stroke-opacity=".7"/><path d="M315,184.5 L321,188 L315,191.5" stroke-width="1.3" stroke-opacity=".7"/><path d="M30,230 L30,140" stroke-width="1.3" stroke-opacity=".7"/><path d="M26.5,145 L30,139 L33.5,145" stroke-width="1.3" stroke-opacity=".7"/><text x="320" y="181" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">x</text><path d="M30,66 L33.1,63.4 L36.2,60.8 L39.3,58.3 L42.4,55.8 L45.5,53.3 L48.6,50.9 L51.7,48.6 L54.9,46.3 L58,44.2 L61.1,42.2 L64.2,40.3 L67.3,38.5 L70.4,36.8 L73.5,35.4 L76.6,34 L79.7,32.8 L82.8,31.8 L85.9,31 L89,30.4 L92.1,29.9 L95.2,29.6 L98.4,29.5 L101.5,29.6 L104.6,29.8 L107.7,30.3 L110.8,30.9 L113.9,31.7 L117,32.7 L120.1,33.8 L123.2,35.1 L126.3,36.6 L129.4,38.2 L132.5,39.9 L135.6,41.8 L138.7,43.8 L141.9,45.9 L145,48.2 L148.1,50.5 L151.2,52.9 L154.3,55.3 L157.4,57.8 L160.5,60.4 L163.6,62.9 L166.7,65.5 L169.8,68.1 L172.9,70.7 L176,73.3 L179.1,75.8 L182.2,78.3 L185.4,80.7 L188.5,83 L191.6,85.3 L194.7,87.4 L197.8,89.5 L200.9,91.4 L204,93.2 L207.1,94.9 L210.2,96.4 L213.3,97.8 L216.4,99 L219.5,100 L222.6,100.9 L225.7,101.5 L228.8,102 L232,102.4 L235.1,102.5 L238.2,102.5 L241.3,102.2 L244.4,101.8 L247.5,101.2 L250.6,100.5 L253.7,99.5 L256.8,98.4 L259.9,97.1 L263,95.7 L266.1,94.1 L269.2,92.4 L272.3,90.5 L275.5,88.5 L278.6,86.4 L281.7,84.2 L284.8,82 L287.9,79.6 L291,77.1 L294.1,74.6 L297.2,72.1 L300.3,69.5 L303.4,66.9 L306.5,64.3 L309.6,61.7" class="u" stroke-width="2.4"/><path d="M30,151.5 L33.1,151.6 L36.2,151.8 L39.3,152.3 L42.4,152.9 L45.5,153.8 L48.6,154.8 L51.7,155.9 L54.9,157.2 L58,158.7 L61.1,160.3 L64.2,162.1 L67.3,164 L70.4,166 L73.5,168.1 L76.6,170.4 L79.7,172.7 L82.8,175.1 L85.9,177.5 L89,180 L92.1,182.6 L95.2,185.2 L98.4,187.8 L101.5,190.4 L104.6,192.9 L107.7,195.5 L110.8,198 L113.9,200.5 L117,202.9 L120.1,205.2 L123.2,207.5 L126.3,209.6 L129.4,211.7 L132.5,213.6 L135.6,215.4 L138.7,217 L141.9,218.5 L145,219.9 L148.1,221.1 L151.2,222.1 L154.3,222.9 L157.4,223.6 L160.5,224.1 L163.6,224.4 L166.7,224.5 L169.8,224.5 L172.9,224.2 L176,223.8 L179.1,223.2 L182.2,222.4 L185.4,221.4 L188.5,220.3 L191.6,219 L194.7,217.6 L197.8,216 L200.9,214.2 L204,212.4 L207.1,210.4 L210.2,208.3 L213.3,206 L216.4,203.7 L219.5,201.4 L222.6,198.9 L225.7,196.4 L228.8,193.9 L232,191.3 L235.1,188.7 L238.2,186.1 L241.3,183.5 L244.4,180.9 L247.5,178.4 L250.6,175.9 L253.7,173.5 L256.8,171.2 L259.9,168.9 L263,166.8 L266.1,164.7 L269.2,162.8 L272.3,160.9 L275.5,159.3 L278.6,157.7 L281.7,156.4 L284.8,155.1 L287.9,154.1 L291,153.2 L294.1,152.5 L297.2,152 L300.3,151.6 L303.4,151.5 L306.5,151.5 L309.6,151.7" stroke="#E0B400" stroke-width="2.6"/><path d="M30,66 L48.4,50.7" stroke="#E0B400" stroke-width="3"/><circle cx="30" cy="66" r="3.6" fill="currentColor" stroke="none"/><path d="M30,71 L30,146.5" stroke-width="1" stroke-dasharray="2 4" stroke-opacity=".55"/><circle cx="30" cy="151.5" r="4" fill="currentColor" stroke="none"/><path d="M76.8,29.5 L120.5,29.5" stroke="#E0B400" stroke-width="3"/><circle cx="98.6" cy="29.5" r="3.6" fill="currentColor" stroke="none"/><path d="M98.6,34.5 L98.6,183" stroke-width="1" stroke-dasharray="2 4" stroke-opacity=".55"/><circle cx="98.6" cy="188" r="4" fill="currentColor" stroke="none"/><text x="112.6" y="182" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">π/2</text><path d="M148.9,50.7 L185.6,81.3" stroke="#E0B400" stroke-width="3"/><circle cx="167.3" cy="66" r="3.6" fill="currentColor" stroke="none"/><path d="M167.3,71 L167.3,219.5" stroke-width="1" stroke-dasharray="2 4" stroke-opacity=".55"/><circle cx="167.3" cy="224.5" r="4" fill="currentColor" stroke="none"/><text x="179.3" y="181" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">π</text><path d="M214,102.5 L257.7,102.5" stroke="#E0B400" stroke-width="3"/><circle cx="235.9" cy="102.5" r="3.6" fill="currentColor" stroke="none"/><path d="M235.9,107.5 L235.9,183" stroke-width="1" stroke-dasharray="2 4" stroke-opacity=".55"/><circle cx="235.9" cy="188" r="4" fill="currentColor" stroke="none"/><text x="251.9" y="203" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3π/2</text><path d="M286.2,81.3 L309.6,61.7" stroke="#E0B400" stroke-width="3"/><circle cx="304.5" cy="66" r="3.6" fill="currentColor" stroke="none"/><path d="M304.5,71 L304.5,146.5" stroke-width="1" stroke-dasharray="2 4" stroke-opacity=".55"/><circle cx="304.5" cy="151.5" r="4" fill="currentColor" stroke="none"/><text x="295.5" y="203" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">2π</text><text x="132.7" y="27.5" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">y = sin x</text><text x="108.6" y="151.5" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">slope = cos x</text><text x="19" y="155.5" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="17" y="228.5" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">−1</text></svg>
<figcaption>Read the slopes of the sine: 1, 0, −1, 0, 1. That is the cosine.</figcaption>
</figure>

The picture already tells the answer. The proof uses ${\sin A-\sin B}$ and the sine limit:

$$\begin{aligned}&\frac{\sin(x+h)-\sin x}h\\&=\cos\left(x+\tfrac h2\right)\cdot\frac{\sin\frac h2}{\frac h2}\to\cos x\end{aligned}$$

:::formula Sine and cosine
$$(\sin x)'=\cos x$$
$$(\cos x)'=-\sin x$$
x in radians
:::

```ng-graph
id: wave-graph
title: The difference quotient turns into the cosine
x: x (rad) | 0 | 6.3
y: height | -1.2 | 1.2
curve: sin x | sin(x)
curve: quotient with h | (sin(x+h)-sin(x))/h
curve: cos x | cos(x)
slider: h | step h | 0.05 | 2 | 0.05 | 2
preset: coarse | h=2
preset: fine | h=0.3
preset: very fine | h=0.05
note: With h = 2 the quotient is a flat, shifted wave. As h shrinks it slides onto the cosine.
```

```ng-derive
id: derive-sine
title: The sine from first principle
prompt: Find the derivative of sin x from first principle.
time: 6
check: The definition written with sin(x + h) − sin x over h | 1
check: sin A − sin B turned into 2 cos(x + h/2) sin(h/2) | 1
check: The 2 moved below, so that sin(h/2) stands over h/2 | 1
check: The sine limit 1 and cos(x + h/2) → cos x used | 1
check: Result cos x | 1
```

```ng-video
id: video-dtrig
title: Derivatives of trigonometric functions | Limits and derivatives | Grade 11 | Math | Khan Academy
youtube: https://www.youtube.com/watch?v=WdVX7nQqow0
channel: Khan Academy India - English
note: Then do cos x from first principle on paper. Watch the minus sign.
```

**In one breath:** The slopes of sine are the cosine.

## The other four

*NCERT Examples 17, 21 (ii) · Exercise 12.2, Q 11*

Each of them is a quotient of sine and cosine.

$$\begin{aligned}(\tan x)'&=\frac{\cos x\cos x+\sin x\sin x}{\cos^2x}\\&=\frac1{\cos^2x}=\sec^2x\end{aligned}$$

```ng-fill
id: trig-fill
title: Six derivatives
cols: f(x) | f′(x)
row: sin x | [[cos x]]
row: cos x | [[−sin x]]
row: tan x | [[sec² x]]
row: cot x | [[−cosec² x]]
row: sec x | [[sec x tan x]]
row: cosec x | [[−cosec x cot x]]
```

```ng-mnemonic
id: mn-co
title: Which derivatives get a minus?
trick: Every **co-** brings a **minus**.
meaning: **co**s, **co**t and **co**sec have a minus sign. sin, tan and sec have none. And the partner gets a co- too: tan → sec², cot → −cosec².
prompt: Three of the six trigonometric functions have a derivative with a minus sign. Which ones?
```

**In one breath:** Quotient rule once each; co- means minus.

## All rules together

*NCERT Examples 18, 20 to 22 · Miscellaneous Exercise*

First look at the **outermost** operation: sum, product or quotient? Then go inside.

:::skeleton Differentiate sin x ÷ (1 + cos x) (3 marks)
$$\begin{aligned}&\frac{\cos x(1+\cos x)-\sin x(-\sin x)}{(1+\cos x)^2}\quad[1]\\&=\frac{\cos x+\cos^2x+\sin^2x}{(1+\cos x)^2}\quad[1]\\&=\boxed{\frac1{1+\cos x}}\quad[1]\end{aligned}$$
:::

:::tip A function inside a function
${\sin2x}$ does **not** have the derivative cos 2x. Write ${2\sin x\cos x}{,}$ use the product rule, and get ${2\cos2x}.$ The short way is the [[chain rule|chain-rule]]. CBSE lists it as class work only in Class 11; you will need it every day in Class 12.
:::

In the same way ${(2x+1)^2}$ is ${4x^2+4x+1}{,}$ with the derivative ${8x+4}{,}$ and ${\sin(x+a)}$ opens with the sum formula.

```ng-explain
id: check-all
prompt: Differentiate (x + cos x) ÷ x and x² tan x.
lines: 3
answer: First: ((1 − sin x) · x − (x + cos x)) ÷ x² = −(x sin x + cos x) ÷ x². Second: 2x tan x + x² sec² x.
```

**In one breath:** Name the outermost operation first.

## Which way in?

*NCERT, the whole chapter*

```ng-fill
id: way-fill
title: You see … you do …
cols: You see | Your first move
row: a number after putting a in | [[finished]]
row: 0/0 with polynomials | [[factorise, cancel x − a]]
row: 0/0 with a root | [[multiply by the conjugate]]
row: xⁿ − aⁿ | [[n times a to the n − 1]]
row: sine or tan, x → 0 | [[make the angles match]]
row: 1 − cos | [[2 sin² of half the angle]]
row: rule in pieces, modulus | [[left and right apart]]
row: “first principle” | [[four steps with h]]
row: “slope”, “rate”, “tangent” | [[differentiate, then put in]]
```

```ng-explain
id: check-way
prompt: The limit of (x³ − 8) ÷ (x − 2) as x → 2 can be read as a derivative. Of which function, at which point? Find it in one line.
lines: 2
answer: Of x³ at x = 2. So it is 3 · 2² = 12.
```

**In one breath:** Put in, look, choose the tool.

## Six answers

*Back to the first section*

1. **The limit** of average speeds over shorter and shorter times. That is a real number, although 0/0 is not.
2. **To the number 2.** The fraction is ${x+1}$ with a hole at 1.
3. Because ${\frac{\sin x}x\to1}.$ The small triangle and the sector become the same.
4. **π.**
5. **None.** From the left 30, from the right 50. The value at exactly 2 hours is 30.
6. About **0.2 m²**: two strips of 10 m by 1 cm.

```ng-explain
id: six-final
prompt: Compare with your guesses. Then write, without looking, the definition of f′(x) and the derivatives of xⁿ, sin x, cos x, tan x, uv and u/v.
lines: 4
answer: Check with the boxes above. A line you missed goes on your formula sheet today.
```

**In one breath:** The limit asks where it is heading; the derivative asks it of a slope.
