# Ch 4 · Complex Numbers and Quadratic Equations

On the number line you can only go right or left. Now you may turn. A **complex number** is a point of the whole plane, and every sum in this chapter is a move: a walk, a turn, a mirror, a stretch. One question runs through all of it: **where is the arrow now?** How far across, how far up?

*Read beside the book:* [NCERT Mathematics Class 11, Chapter 4](https://ncert.nic.in/textbook.php?kemh1=4-14). The italic line under a heading names the place there. In the drawings the coloured arrows are the **numbers you start with**; gold is the **number you get**.

:::tip You need from earlier
- **Discriminant** $b^2-4ac$ and the quadratic formula (Class 10, Quadratic Equations).
- $(a+b)^2{,}$ $(a+b)^3{,}$ $a^2-b^2$ (Class 9, identities).
- **Rationalising**: $(2+\sqrt3)(2-\sqrt3)=1$ (Class 9, Number Systems).
- **Distance formula** (Class 10, Coordinate Geometry).
:::

## Six questions to settle

*NCERT 4.1*

<figure class="fig" id="six">
<svg viewBox="0 0 340 206" role="img" aria-label="Six small pictures: a sum and product, a power of i, two roots of negative numbers, two points, a turning arrow, sums of squares" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="6" width="106" height="94" rx="8" stroke-opacity="0.35"/><text x="17" y="22" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><rect x="118" y="6" width="106" height="94" rx="8" stroke-opacity="0.35"/><text x="129" y="22" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">2</text><rect x="230" y="6" width="106" height="94" rx="8" stroke-opacity="0.35"/><text x="241" y="22" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><rect x="6" y="108" width="106" height="94" rx="8" stroke-opacity="0.35"/><text x="17" y="124" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">4</text><rect x="118" y="108" width="106" height="94" rx="8" stroke-opacity="0.35"/><text x="129" y="124" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">5</text><rect x="230" y="108" width="106" height="94" rx="8" stroke-opacity="0.35"/><text x="241" y="124" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">6</text><text x="59" y="46" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">x + y = 10</text><text x="59" y="68" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">x · y = 40</text><text x="59" y="90" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">any such pair?</text><text x="158" y="66" font-size="34" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">i</text><text x="168" y="44" font-size="14" text-anchor="start" fill="currentColor" stroke="none">2027</text><text x="171" y="90" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">= ?</text><text x="283" y="46" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">√−4 · √−9</text><text x="283" y="72" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">6 or −6?</text><path d="M34,178L34,144" stroke-width="1" stroke-opacity="0.13"/><path d="M51,178L51,144" stroke-width="1" stroke-opacity="0.13"/><path d="M68,178L68,144" stroke-width="1" stroke-opacity="0.13"/><path d="M85,178L85,144" stroke-width="1" stroke-opacity="0.13"/><path d="M34,178L85,178" stroke-width="1" stroke-opacity="0.13"/><path d="M34,161L85,161" stroke-width="1" stroke-opacity="0.13"/><path d="M34,144L85,144" stroke-width="1" stroke-opacity="0.13"/><path d="M34,178L93.5,178" stroke-opacity="0.55"/><path d="M88,175.6L93.5,178L88,180.4" stroke-opacity="0.55"/><path d="M34,178L34,135.5" stroke-opacity="0.55"/><path d="M31.6,141L34,135.5L36.4,141" stroke-opacity="0.55"/><circle cx="85" cy="161" r="5" class="uf" stroke="none"/><circle cx="51" cy="144" r="5" class="uf" stroke="none"/><text x="62" y="197" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">which is larger?</text><path d="M143,178L143,127" stroke-width="1" stroke-opacity="0.13"/><path d="M160,178L160,127" stroke-width="1" stroke-opacity="0.13"/><path d="M177,178L177,127" stroke-width="1" stroke-opacity="0.13"/><path d="M194,178L194,127" stroke-width="1" stroke-opacity="0.13"/><path d="M211,178L211,127" stroke-width="1" stroke-opacity="0.13"/><path d="M143,178L211,178" stroke-width="1" stroke-opacity="0.13"/><path d="M143,161L211,161" stroke-width="1" stroke-opacity="0.13"/><path d="M143,144L211,144" stroke-width="1" stroke-opacity="0.13"/><path d="M143,127L211,127" stroke-width="1" stroke-opacity="0.13"/><path d="M143,178L219.5,178" stroke-opacity="0.55"/><path d="M214,175.6L219.5,178L214,180.4" stroke-opacity="0.55"/><path d="M160,178L160,118.5" stroke-opacity="0.55"/><path d="M157.6,124L160,118.5L162.4,124" stroke-opacity="0.55"/><path d="M160,178L211,161" class="u" stroke-width="3"/><path d="M203,160.2L211,161L205.1,166.4" class="u" stroke-width="3"/><path d="M199.5,158.7L197.3,154.7L194.7,150.9L191.7,147.4L188.3,144.3L184.6,141.5L180.7,139.2L176.5,137.2L172.1,135.7L167.6,134.7L163.1,134.1L158.5,134" stroke="#E0B400" stroke-width="3"/><path d="M164.6,137.3L158.5,134L164.9,131.3" stroke="#E0B400" stroke-width="3"/><text x="171" y="197" font-size="10" text-anchor="middle" fill="currentColor" stroke="none">quarter turn: where?</text><text x="283" y="140" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">5 = 1² + 2²</text><text x="283" y="160" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">13 = 2² + 3²</text><text x="283" y="184" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">65 = ?² + ?²</text></svg>
<figcaption>Six small questions. Guess first.</figcaption>
</figure>

1. Two numbers add up to 10 and multiply to 40. Do they exist?
2. What is $i^{2027}$ when $i^2=-1$?
3. Is $\sqrt{-4}\times\sqrt{-9}$ equal to 6 or to −6?
4. Which is larger, 3 + i or 1 + 2i?
5. The arrow to the point (3, 1) makes a quarter turn anticlockwise. Where does it end?
6. 5 and 13 are sums of two squares. Is 5 × 13 one as well, and could you know without trying?

```ng-explain
id: six-guess
prompt: On paper, write 1 to 6 with a guess for each. Leave a line free under every guess.
lines: 3
answer: Keep the page. The last section returns to all six.
```

**In one breath:** A complex number is an arrow in the plane; every operation moves the arrow.

## An equation without an answer

*NCERT 4.1*

<figure class="fig" id="lift">
<svg viewBox="0 0 330 176" role="img" aria-label="Two parabolas: x squared minus 1 crosses the axis at minus 1 and 1; x squared plus 1 stays above it" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M16,112L152,112" stroke-opacity="0.55"/><path d="M146.5,109.6L152,112L146.5,114.4" stroke-opacity="0.55"/><path d="M82,150L82,14" stroke-opacity="0.55"/><path d="M79.6,19.5L82,14L84.4,19.5" stroke-opacity="0.55"/><path d="M26,44.8L28.8,53.5L31.6,61.8L34.4,69.7L37.2,77.1L40,84L42.8,90.5L45.6,96.5L48.4,102.1L51.2,107.3L54,112L56.8,116.3L59.6,120.1L62.4,123.4L65.2,126.3L68,128.8L70.8,130.8L73.6,132.4L76.4,133.5L79.2,134.2L82,134.4L84.8,134.2L87.6,133.5L90.4,132.4L93.2,130.8L96,128.8L98.8,126.3L101.6,123.4L104.4,120.1L107.2,116.3L110,112L112.8,107.3L115.6,102.1L118.4,96.5L121.2,90.5L124,84L126.8,77.1L129.6,69.7L132.4,61.8L135.2,53.5L138,44.8" class="u" stroke-width="3"/><text x="82" y="170" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">y = x² − 1</text><path d="M180,112L316,112" stroke-opacity="0.55"/><path d="M310.5,109.6L316,112L310.5,114.4" stroke-opacity="0.55"/><path d="M246,150L246,14" stroke-opacity="0.55"/><path d="M243.6,19.5L246,14L248.4,19.5" stroke-opacity="0.55"/><path d="M204,39.2L206.8,45.7L209.6,51.7L212.4,57.3L215.2,62.5L218,67.2L220.8,71.5L223.6,75.3L226.4,78.6L229.2,81.5L232,84L234.8,86L237.6,87.6L240.4,88.7L243.2,89.4L246,89.6L248.8,89.4L251.6,88.7L254.4,87.6L257.2,86L260,84L262.8,81.5L265.6,78.6L268.4,75.3L271.2,71.5L274,67.2L276.8,62.5L279.6,57.3L282.4,51.7L285.2,45.7L288,39.2" class="u" stroke-width="3"/><text x="246" y="170" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">y = x² + 1</text><circle cx="54" cy="112" r="5" fill="#E0B400" stroke="none"/><circle cx="110" cy="112" r="5" fill="#E0B400" stroke="none"/><text x="46" y="130" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">−1</text><text x="118" y="130" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="280" y="130" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">never meets</text><text x="280" y="143" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">the axis</text></svg>
<figcaption>The left curve meets the axis twice, the right one never.</figcaption>
</figure>

$x^2-1=0$ has the roots 1 and −1. But $x^2+1=0$ asks for a number whose square is −1. No [[real number|real-number]] has one: squares are never negative.

People have met this wall before. 3 − 5 had no answer until there were negative numbers, 1 ÷ 2 none until there were fractions. Each time the old numbers stayed and new ones were added.

<figure class="fig" id="families">
<svg viewBox="0 0 330 196" role="img" aria-label="Nested boxes: natural numbers inside integers inside rationals inside reals inside the complex numbers" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="6" width="318" height="184" rx="10" stroke="#E0B400" stroke-width="3"/><text x="15" y="25" font-size="12" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">complex numbers</text><text x="314" y="25" font-size="12" text-anchor="end" fill="currentColor" stroke="none">2 + 3i,  i</text><rect x="20" y="34" width="286" height="146" rx="9" stroke-opacity="0.6"/><text x="29" y="53" font-size="12" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">real numbers</text><text x="296" y="53" font-size="12" text-anchor="end" fill="currentColor" stroke="none">√2,  π</text><rect x="34" y="62" width="234" height="108" rx="9" stroke-opacity="0.6"/><text x="43" y="81" font-size="12" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">rationals</text><text x="258" y="81" font-size="12" text-anchor="end" fill="currentColor" stroke="none">½,  −0.7</text><rect x="48" y="90" width="178" height="70" rx="9" stroke-opacity="0.6"/><text x="57" y="109" font-size="12" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">integers</text><text x="216" y="109" font-size="12" text-anchor="end" fill="currentColor" stroke="none">−1,  −8</text><rect x="62" y="118" width="120" height="34" rx="9" stroke-opacity="0.6"/><text x="70" y="139" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">naturals  1, 2, 3</text></svg>
<figcaption>Each family contains the one before.</figcaption>
</figure>

```ng-fill
id: families-fill
title: Which family gave the answer?
cols: Equation | First family with a root
row: x + 5 = 3 | [[integers]]
row: 2x = 1 | [[rational numbers]]
row: $x^2=2$ | [[real numbers]]
row: $x^2=-1$ | [[complex numbers]]
```

**In one breath:** x² + 1 = 0 has no real root, so the number system grows once more.

## Half of a half turn

*Behind NCERT 4.2*

Where could such a number live? Watch what multiplying by −1 does: it throws 1 over to −1. That is a **half turn** about 0.

<figure class="fig" id="halfturn">
<svg viewBox="0 0 334 176" role="img" aria-label="Left: a half turn takes 1 to minus 1. Right: two quarter turns do the same, stopping at i" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M14,112L156,112" stroke-opacity="0.55"/><path d="M150.5,109.6L156,112L150.5,114.4" stroke-opacity="0.55"/><path d="M180,112L322,112" stroke-opacity="0.55"/><path d="M316.5,109.6L322,112L316.5,114.4" stroke-opacity="0.55"/><path d="M250,150L250,28" stroke-opacity="0.55"/><path d="M247.6,33.5L250,28L252.4,33.5" stroke-opacity="0.55"/><path d="M84,112L132,112" class="u" stroke-width="3"/><path d="M124.7,108.7L132,112L124.7,115.3" class="u" stroke-width="3"/><circle cx="36" cy="112" r="4" fill="currentColor" stroke="none"/><text x="132" y="130" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="36" y="130" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">−1</text><text x="87" y="128" font-size="11" text-anchor="start" fill="currentColor" stroke="none">0</text><path d="M250,112L298,112" class="u" stroke-width="3"/><path d="M290.7,108.7L298,112L290.7,115.3" class="u" stroke-width="3"/><circle cx="202" cy="112" r="4" fill="currentColor" stroke="none"/><text x="298" y="130" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="202" y="130" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">−1</text><text x="253" y="128" font-size="11" text-anchor="start" fill="currentColor" stroke="none">0</text><path d="M123.6,106.4L122.8,102.3L121.6,98.2L119.9,94.3L117.8,90.6L115.4,87.2L112.6,84L109.4,81.1L106,78.6L102.4,76.5L98.5,74.7L94.5,73.4L90.3,72.5L86.1,72.1L81.9,72.1L77.7,72.5L73.5,73.4L69.5,74.7L65.6,76.5L62,78.6L58.6,81.1L55.4,84L52.6,87.2L50.2,90.6L48.1,94.3L46.4,98.2L45.2,102.3L44.4,106.4" stroke="#E0B400" stroke-width="3"/><path d="M48.8,101L44.4,106.4L42.8,99.6" stroke="#E0B400" stroke-width="3"/><text x="84" y="62" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">× (−1)</text><text x="84" y="166" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">one half turn</text><path d="M289.6,106.4L288.8,102.2L287.5,98.1L285.8,94.2L283.7,90.4L281.2,86.9L278.3,83.7L275.1,80.8L271.6,78.3L267.8,76.2L263.9,74.5L259.8,73.2L255.6,72.4" stroke="#E0B400" stroke-width="3"/><path d="M261,76.8L255.6,72.4L262.4,70.8" stroke="#E0B400" stroke-width="3"/><path d="M244.4,72.4L240.2,73.2L236.1,74.5L232.2,76.2L228.4,78.3L224.9,80.8L221.7,83.7L218.8,86.9L216.3,90.4L214.2,94.2L212.5,98.1L211.2,102.2L210.4,106.4" stroke="#E0B400" stroke-width="3"/><path d="M214.8,101L210.4,106.4L208.8,99.6" stroke="#E0B400" stroke-width="3"/><circle cx="250" cy="64" r="5" fill="#E0B400" stroke="none"/><text x="262" y="58" font-size="16" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">?</text><text x="300" y="76" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">× ?</text><text x="200" y="76" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">× ?</text><text x="250" y="166" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">two equal turns</text></svg>
<figcaption>One half turn, or two equal turns of 90° each.</figcaption>
</figure>

A number whose **square** is −1 must reach the same place in **two equal steps**. So one step is a quarter turn, and 1 lands straight above 0, off the line. That spot is the new number.

```ng-explain
id: turn-twice
prompt: Two quarter turns the other way, clockwise, also bring 1 to −1. What does that tell you about the roots of x² = −1?
lines: 2
answer: There are two of them. The second one sits straight below 0, at the mirror place of the first.
```

**In one breath:** Multiplying by −1 is a half turn, so a square root of −1 is a quarter turn.

## The number i

*NCERT 4.2*

:::formula The new unit
$$i=\sqrt{-1},\qquad i^2=-1$$
:::

$i$ and $-i$ are the two roots of $x^2+1=0{,}$ because $(-i)^2=i^2=-1.$ The sign $\sqrt{-1}$ always means $i{,}$ never $-i.$

You calculate with $i$ as with any letter. There is one extra rule: **wherever $i^2$ appears, write −1.**

<aside class="side-note"><b>Side note:</b> Descartes called such roots “imaginary” in 1637, and the name stuck. Gauss disliked it: had people said <i>direct</i>, <i>inverse</i> and <i>lateral</i> unit for 1, −1 and √−1, he wrote in 1831, nobody would have found them mysterious. In books on electricity the letter is j, because i is the current.</aside>

```ng-video
id: video-intro-i
title: Introduction to i and imaginary numbers | Imaginary and complex numbers | Precalculus | Khan Academy
youtube: https://www.youtube.com/watch?v=ysVcAYo7UPI
channel: Khan Academy
note: Then write i, i², i³, i⁴ on paper and go on to i⁸ without the video.
```

```ng-explain
id: check-i
prompt: Work out (2i)², (−3i)² and 5i × 4i.
lines: 2
answer: −4, −9 and −20. The numbers multiply as usual, and i² gives the minus.
```

**In one breath:** i² = −1; the rest is ordinary algebra.

## Powers of i go round in four

*NCERT 4.3.5 · Example 6 (ii) · Exercise 4.1, Q 2, 3*

Each factor $i$ is one more quarter turn. After four you are back at 1.

<figure class="fig" id="clock">
<svg viewBox="0 0 300 204" role="img" aria-label="The four powers of i on a circle: 1, i, minus 1, minus i, each a quarter turn further" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="150" cy="102" r="62" stroke-opacity="0.3"/><path d="M210.6,89.1L208.8,82.4L206.3,76L203,69.9L199.1,64.2L194.6,58.9L189.5,54.2L183.9,50.1L178,46.7L171.6,43.9L165,41.8" stroke="#E0B400" stroke-width="3"/><path d="M170.1,46.6L165,41.8L171.9,40.8" stroke="#E0B400" stroke-width="3"/><path d="M137.1,41.4L130.4,43.2L124,45.7L117.9,49L112.2,52.9L106.9,57.4L102.2,62.5L98.1,68.1L94.7,74L91.9,80.4L89.8,87" stroke="#E0B400" stroke-width="3"/><path d="M94.6,81.9L89.8,87L88.8,80.1" stroke="#E0B400" stroke-width="3"/><path d="M89.4,114.9L91.2,121.6L93.7,128L97,134.1L100.9,139.8L105.4,145.1L110.5,149.8L116.1,153.9L122,157.3L128.4,160.1L135,162.2" stroke="#E0B400" stroke-width="3"/><path d="M129.9,157.4L135,162.2L128.1,163.2" stroke="#E0B400" stroke-width="3"/><path d="M162.9,162.6L169.6,160.8L176,158.3L182.1,155L187.8,151.1L193.1,146.6L197.8,141.5L201.9,135.9L205.3,130L208.1,123.6L210.2,117" stroke="#E0B400" stroke-width="3"/><path d="M205.4,122.1L210.2,117L211.2,123.9" stroke="#E0B400" stroke-width="3"/><circle cx="212" cy="102" r="5" fill="currentColor" stroke="none"/><text x="226" y="100" font-size="17" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">1</text><text x="226" y="117" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">rest 0</text><circle cx="150" cy="40" r="5" fill="currentColor" stroke="none"/><text x="150" y="17" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">i </text><text x="166" y="17" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">rest 1</text><circle cx="88" cy="102" r="5" fill="currentColor" stroke="none"/><text x="76" y="100" font-size="17" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">−1</text><text x="76" y="117" font-size="11.5" text-anchor="end" fill="currentColor" stroke="none">rest 2</text><circle cx="150" cy="164" r="5" fill="currentColor" stroke="none"/><text x="150" y="192" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">−i</text><text x="166" y="192" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">rest 3</text><text x="150" y="107" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">× i</text></svg>
<figcaption>Divide the power by 4. The rest tells you where you stop.</figcaption>
</figure>

:::formula Powers of the unit
$$\begin{gathered}i^{4k}=1,\quad i^{4k+1}=i\\[4pt]i^{4k+2}=-1,\quad i^{4k+3}=-i\end{gathered}$$
for every integer $k$
:::

:::skeleton Worked example: a large and a negative power (2 marks)
*Find $i^{2027}$ and $i^{-13}.$*

$2027=4\times506+3{,}$ so $i^{2027}=i^3=\boxed{-i}$ [1]

$-13=4\times(-4)+3{,}$ so $i^{-13}=i^3=\boxed{-i}$ [1]
:::

A negative power turns clockwise: $i^{-1}=\dfrac1i=-i.$ The last **two digits** decide the rest: for 2027 divide 27 by 4.

```ng-mnemonic
id: mn-clock
title: The four stops of i
trick: **i** want **−1** **−i**ce-cream, only **1**
meaning: Powers 1, 2, 3, 4 give i, −1, −i, 1. Then the song starts again.
prompt: What are i, i², i³, i⁴ in order?
```

```ng-numerical
id: num-power
title: Which rest?
question: $i^{n}$ with $n={{n}}$ equals $i^r$ with $r$ = 0, 1, 2 or 3. Find $r.$
var: n | 21 | 399 | 1
let: r = round(4*(n/4 - round(n/4 - 0.49)))
answer: r
unit: (the rest)
dp: 0
tol: 0.1
step: Divide by 4: ${{n}}=4\times{{(n-r)/4:0}}+{{r:0}}$
step: So $r=$ **{{r:0}}**. Rest 0, 1, 2, 3 gives 1, i, −1, −i.
```

**In one breath:** Divide the power by 4 and look at the rest: 1, i, −1, −i.

## Two parts, one number

*NCERT 4.2*

:::formula Standard form
$$z=a+ib,\qquad a,b\ \text{real}$$

Real part: $\operatorname{Re}z=a$

Imaginary part: $\operatorname{Im}z=b$
:::

Such a $z$ is called a **[[complex number|complex-number]]**. $3+2i$ and $3+i2$ are the same; with roots we write $i\sqrt3{,}$ so that $i$ does not slip under the root.

If $b=0$ the number is real. If $a=0$ and $b\ne0$ it is **[[purely imaginary|imaginary-number]]**. So every real number is a complex number too.

```ng-fill
id: parts-fill
title: Name the two parts
cols: Number | Real part | Imaginary part
row: 3 + i | [[3]] | [[1]]
row: 4 − 7i | [[4]] | [[−7]]
row: −6 | [[−6]] | [[0]]
row: $i\sqrt5$ | [[0]] | [[$\sqrt5$]]
```

:::tip The imaginary part is real
For 4 − 7i the [[imaginary part|imaginary-part]] is **−7**, not −7i. It only says how far up or down.
:::

**In one breath:** a + ib has a real part a and an imaginary part b, and both are real numbers.

## Every number gets a place

*NCERT 4.5, Fig 4.1, 4.2*

$a+ib$ is given by an [[ordered pair|ordered-pair]] $(a,b).$ So it has a point in the plane: $a$ across, $b$ up.

```ng-figure
id: address
title: The address of 3 + i
svg:
<svg viewBox="0 0 340 216" role="img" aria-label="The number z = 3 + i as a point, three across and one up" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M22,202L22,78" stroke-width="1" stroke-opacity="0.13"/><path d="M84,202L84,78" stroke-width="1" stroke-opacity="0.13"/><path d="M146,202L146,78" stroke-width="1" stroke-opacity="0.13"/><path d="M208,202L208,78" stroke-width="1" stroke-opacity="0.13"/><path d="M270,202L270,78" stroke-width="1" stroke-opacity="0.13"/><path d="M22,202L270,202" stroke-width="1" stroke-opacity="0.13"/><path d="M22,140L270,140" stroke-width="1" stroke-opacity="0.13"/><path d="M22,78L270,78" stroke-width="1" stroke-opacity="0.13"/><path d="M22,140L283.5,140" stroke-opacity="0.55"/><path d="M278,137.6L283.5,140L278,142.4" stroke-opacity="0.55"/><path d="M84,202L84,64.5" stroke-opacity="0.55"/><path d="M81.6,70L84,64.5L86.4,70" stroke-opacity="0.55"/><path d="M270,140L270,78" class="u" stroke-width="2" stroke-dasharray="5 4"/><path d="M84,78L270,78" class="u" stroke-width="2" stroke-dasharray="5 4"/><path d="M84,140L270,78" class="u" stroke-width="3"/><path d="M262,77.2L270,78L264.1,83.4" class="u" stroke-width="3"/><circle cx="270" cy="78" r="6" fill="#E0B400" stroke="none"/><text x="270" y="66" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">z = 3 + i</text><text x="14" y="158" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">−1</text><text x="146" y="158" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="208" y="158" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">2</text><text x="270" y="158" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3</text><text x="74" y="72" font-size="13" text-anchor="end" fill="currentColor" stroke="none">i</text><text x="74" y="212" font-size="13" text-anchor="end" fill="currentColor" stroke="none">−i</text></svg>
caption: Three across, one up.
part: 270, 78 | The number z = 3 + i | One point for one number.
part: 172, 78 | Real part | Three steps across.
part: 270, 110 | Imaginary part | One step up.
part: 236, 140 | Real axis | All real numbers live here: b = 0.
part: 84, 108 | Imaginary axis | The purely imaginary numbers: a = 0.
part: 172, 111 | Modulus | The length of the arrow, its distance from 0.
```

This plane is the **[[Argand plane|argand-plane]]** or complex plane. The $x$-axis is the **real axis**, the $y$-axis the **imaginary axis**.

<figure class="fig" id="points">
<svg viewBox="0 0 330 236" role="img" aria-label="Six numbers as points of the Argand plane" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M26,215L26,29" stroke-width="1" stroke-opacity="0.13"/><path d="M57,215L57,29" stroke-width="1" stroke-opacity="0.13"/><path d="M88,215L88,29" stroke-width="1" stroke-opacity="0.13"/><path d="M119,215L119,29" stroke-width="1" stroke-opacity="0.13"/><path d="M150,215L150,29" stroke-width="1" stroke-opacity="0.13"/><path d="M181,215L181,29" stroke-width="1" stroke-opacity="0.13"/><path d="M212,215L212,29" stroke-width="1" stroke-opacity="0.13"/><path d="M243,215L243,29" stroke-width="1" stroke-opacity="0.13"/><path d="M274,215L274,29" stroke-width="1" stroke-opacity="0.13"/><path d="M26,215L274,215" stroke-width="1" stroke-opacity="0.13"/><path d="M26,184L274,184" stroke-width="1" stroke-opacity="0.13"/><path d="M26,153L274,153" stroke-width="1" stroke-opacity="0.13"/><path d="M26,122L274,122" stroke-width="1" stroke-opacity="0.13"/><path d="M26,91L274,91" stroke-width="1" stroke-opacity="0.13"/><path d="M26,60L274,60" stroke-width="1" stroke-opacity="0.13"/><path d="M26,29L274,29" stroke-width="1" stroke-opacity="0.13"/><path d="M26,122L287.5,122" stroke-opacity="0.55"/><path d="M282,119.6L287.5,122L282,124.4" stroke-opacity="0.55"/><path d="M150,215L150,15.5" stroke-opacity="0.55"/><path d="M147.6,21L150,15.5L152.4,21" stroke-opacity="0.55"/><text x="289.5" y="137" font-size="11" text-anchor="end" fill="currentColor" stroke="none">Re</text><text x="143" y="23.5" font-size="11" text-anchor="end" fill="currentColor" stroke="none">Im</text><circle cx="243" cy="91" r="5" class="uf" stroke="none"/><text x="252" y="85" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">A</text><circle cx="181" cy="60" r="5" class="uf" stroke="none"/><text x="190" y="54" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">B</text><circle cx="88" cy="29" r="5" class="uf" stroke="none"/><text x="79" y="33" font-size="14" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">C</text><circle cx="57" cy="122" r="5" class="uf" stroke="none"/><text x="57" y="112" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">D</text><circle cx="150" cy="184" r="5" class="uf" stroke="none"/><text x="159" y="189" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">E</text><circle cx="212" cy="184" r="5" class="uf" stroke="none"/><text x="221" y="189" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">F</text><text x="181" y="137" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="143" y="95" font-size="11" text-anchor="end" fill="currentColor" stroke="none">i</text></svg>
<figcaption>Read off all six numbers before you open the table.</figcaption>
</figure>

```ng-fill
id: points-fill
title: Read the numbers
cols: Point | Number
row: A | [[3 + i]]
row: B | [[1 + 2i]]
row: C | [[−2 + 3i]]
row: D | [[−3]]
row: E | [[−2i]]
row: F | [[2 − 2i]]
```

```ng-draw
id: draw-argand
title: Draw the plane with six numbers
svg: ref: notes#points
time: 4
```

```ng-video
id: video-plane
title: Plotting numbers on the complex plane | Grade 11 | Math | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=0wiTaq0ziBo
channel: Khan Academy India - English
note: Rule your own plane and plot −4 + 2i and its negative.
```

**In one breath:** a + ib is the point (a, b) of the Argand plane.

## Equal means twice equal

*NCERT 4.2, Example 1 · Miscellaneous, Q 8*

Two complex numbers are equal only if both parts agree. So **one** complex equation is **two** real ones.

:::formula Equality
$a+ib=c+id$ exactly when $a=c$ and $b=d$
:::

:::skeleton Worked example: two equations in one (2 marks)
*Find real $x,y$ with $2x+i(x-y)=6+5i.$*

Real parts: $2x=6{,}$ so $x=3$ [1]

Imaginary parts: $3-y=5{,}$ so $\boxed{x=3,\ y=-2}$ [1]
:::

```ng-explain
id: check-equal
prompt: Find real x and y with (x + y) + i(x − y) = 8 + 2i.
lines: 2
answer: x + y = 8 and x − y = 2, so x = 5 and y = 3.
```

**In one breath:** Compare real with real, imaginary with imaginary.

## No larger, no smaller

*For puzzle 4*

On a line “further right” means larger. In a plane there is no such order. And no clever rule can save it.

Suppose $i>0.$ Multiply both sides by $i{,}$ a positive number: $i^2>0{,}$ that is $-1>0.$ False. Suppose $i<0.$ Then $-i>0{,}$ and squaring gives $-1>0$ once more. False again.

So $z<w$ has **no meaning** unless both numbers are real. You may compare their distances from 0, which are real numbers.

```ng-explain
id: check-order
prompt: A friend writes “5i > 2i, because 5 > 2”. What is wrong, and what could be said instead?
lines: 2
answer: Complex numbers have no order. True is: 5i is further from 0 than 2i, or: the imaginary part 5 is greater than 2.
```

**In one breath:** Complex numbers can be equal or not, but never larger or smaller.

## Adding: walk on

*NCERT 4.3.1 · Exercise 4.1, Q 4 to 7*

Add part by part. Two numbers stay with us from now on: $z=3+i$ and $w=1+2i.$

$$z+w=(3+1)+(1+2)i=4+3i$$

<figure class="fig" id="add">
<svg viewBox="0 0 330 196" role="img" aria-label="z = 3 + i and w = 1 + 2i laid tip to tail end at 4 + 3i" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M62,164L62,38" stroke-width="1" stroke-opacity="0.13"/><path d="M104,164L104,38" stroke-width="1" stroke-opacity="0.13"/><path d="M146,164L146,38" stroke-width="1" stroke-opacity="0.13"/><path d="M188,164L188,38" stroke-width="1" stroke-opacity="0.13"/><path d="M230,164L230,38" stroke-width="1" stroke-opacity="0.13"/><path d="M272,164L272,38" stroke-width="1" stroke-opacity="0.13"/><path d="M62,164L272,164" stroke-width="1" stroke-opacity="0.13"/><path d="M62,122L272,122" stroke-width="1" stroke-opacity="0.13"/><path d="M62,80L272,80" stroke-width="1" stroke-opacity="0.13"/><path d="M62,38L272,38" stroke-width="1" stroke-opacity="0.13"/><path d="M62,164L285.5,164" stroke-opacity="0.55"/><path d="M280,161.6L285.5,164L280,166.4" stroke-opacity="0.55"/><path d="M62,164L62,24.5" stroke-opacity="0.55"/><path d="M59.6,30L62,24.5L64.4,30" stroke-opacity="0.55"/><text x="287.5" y="179" font-size="11" text-anchor="end" fill="currentColor" stroke="none">Re</text><text x="55" y="32.5" font-size="11" text-anchor="end" fill="currentColor" stroke="none">Im</text><path d="M62,164L188,122L230,38L104,80Z" class="uf" fill-opacity="0.1" stroke="none"/><path d="M62,164L188,122" class="u" stroke-width="3"/><path d="M180,121.2L188,122L182.1,127.4" class="u" stroke-width="3"/><path d="M62,164L104,80" class="u" stroke-width="3"/><path d="M97.8,85.1L104,80L103.7,88" class="u" stroke-width="3"/><path d="M188,122L230,38" class="u" stroke-width="2" stroke-dasharray="5 4"/><path d="M104,80L230,38" class="u" stroke-width="2" stroke-dasharray="5 4"/><path d="M62,164L230,38" stroke="#E0B400" stroke-width="3"/><path d="M222.2,39.8L230,38L226.1,45" stroke="#E0B400" stroke-width="3"/><text x="196" y="136" font-size="13" text-anchor="start" fill="currentColor" stroke="none">z = 3 + i</text><text x="92" y="72" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">w = 1 + 2i</text><text x="236" y="26" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">z + w = 4 + 3i</text></svg>
<figcaption>Walk z, then walk w. Either order ends at the same corner.</figcaption>
</figure>

:::formula Sum
$$(a+ib)+(c+id)=(a+c)+i(b+d)$$
:::

The two dashed roads show why the order does not matter: addition is [[commutative]]. It is [[associative]] too, 0 changes nothing, and $-z$ is the [[additive inverse|additive-inverse]].

```ng-numerical
id: num-add
title: Where does the walk end?
question: Add ${{a}}+{{b}}i$ and $-{{c}}+{{d}}i.$ How large is the imaginary part of the sum?
var: a | 2 | 9 | 1
var: b | 2 | 9 | 1
var: c | 2 | 9 | 1
var: d | 2 | 9 | 1
answer: b+d
unit: (Im)
dp: 0
tol: 0.1
step: Imaginary parts only: ${{b}}+{{d}}=$ **{{b+d:0}}**
step: The real part would be ${{a}}-{{c}}={{a-c}}.$
```

**In one breath:** Add across to across and up to up: one walk after the other.

## Subtracting: the way from one to the other

*NCERT 4.3.2 · Exercise 4.1, Q 5*

$$z-w=(3-1)+(1-2)i=2-i$$

<figure class="fig" id="sub">
<svg viewBox="0 0 330 206" role="img" aria-label="The arrow from w to z is the same as the arrow z minus w = 2 − i" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M46,170L46,32" stroke-width="1" stroke-opacity="0.13"/><path d="M92,170L92,32" stroke-width="1" stroke-opacity="0.13"/><path d="M138,170L138,32" stroke-width="1" stroke-opacity="0.13"/><path d="M184,170L184,32" stroke-width="1" stroke-opacity="0.13"/><path d="M230,170L230,32" stroke-width="1" stroke-opacity="0.13"/><path d="M276,170L276,32" stroke-width="1" stroke-opacity="0.13"/><path d="M46,170L276,170" stroke-width="1" stroke-opacity="0.13"/><path d="M46,124L276,124" stroke-width="1" stroke-opacity="0.13"/><path d="M46,78L276,78" stroke-width="1" stroke-opacity="0.13"/><path d="M46,32L276,32" stroke-width="1" stroke-opacity="0.13"/><path d="M46,124L289.5,124" stroke-opacity="0.55"/><path d="M284,121.6L289.5,124L284,126.4" stroke-opacity="0.55"/><path d="M92,170L92,18.5" stroke-opacity="0.55"/><path d="M89.6,24L92,18.5L94.4,24" stroke-opacity="0.55"/><text x="291.5" y="139" font-size="11" text-anchor="end" fill="currentColor" stroke="none">Re</text><text x="85" y="26.5" font-size="11" text-anchor="end" fill="currentColor" stroke="none">Im</text><path d="M92,124L230,78" class="u" stroke-width="3"/><path d="M222,77.2L230,78L224.1,83.4" class="u" stroke-width="3"/><path d="M92,124L138,32" class="u" stroke-width="3"/><path d="M131.8,37.1L138,32L137.7,40" class="u" stroke-width="3"/><path d="M138,32L230,78" stroke="#E0B400" stroke-width="3"/><path d="M224.9,71.8L230,78L222,77.7" stroke="#E0B400" stroke-width="3"/><path d="M92,124L184,170" stroke="#E0B400" stroke-width="3"/><path d="M178.9,163.8L184,170L176,169.7" stroke="#E0B400" stroke-width="3"/><text x="236" y="70" font-size="15" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">z</text><text x="136" y="24" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">w</text><text x="190" y="44" font-size="13" text-anchor="start" fill="currentColor" stroke="none">z − w</text><text x="192" y="184" font-size="13" text-anchor="start" fill="currentColor" stroke="none">z − w = 2 − i</text></svg>
<figcaption>z − w is the road from w to z.</figcaption>
</figure>

$w+(z-w)=z{:}$ start at $w{,}$ walk $z-w{,}$ and you stand at $z.$ The arrow of $-w$ is $w$ after a half turn.

:::tip The minus meets both parts
$(2-3i)-(-1+4i)=2-3i+1-4i=3-7i.$ Open the bracket first; the sign changes for the real **and** the imaginary part.
:::

```ng-explain
id: check-sub
prompt: Work out w − z for z = 3 + i, w = 1 + 2i. How do the arrows of z − w and w − z compare?
lines: 2
answer: −2 + i. Same length, opposite direction: a half turn.
```

**In one breath:** z − w is the arrow from w to z.

## Multiplying: open the brackets

*NCERT 4.3.3*

Multiply each part by each part, then write −1 for $i^2{:}$

$$\begin{aligned}zw&=(3+i)(1+2i)\\&=3+6i+i+2i^2\\&=3+7i-2=1+7i\end{aligned}$$

:::formula Product
$$\begin{aligned}&(a+ib)(c+id)\\&=(ac-bd)+i(ad+bc)\end{aligned}$$
:::

The minus in $ac-bd$ is $i^2$ at work. Order and grouping do not matter, 1 changes nothing, and the [[distributive]] law holds: that law is what opened the brackets.

```ng-numerical
id: num-product
title: The real part of a product
question: Find the real part of $({{a}}+{{b}}i)({{c}}+{{d}}i).$
var: a | 2 | 9 | 1
var: b | 2 | 6 | 1
var: c | 2 | 9 | 1
var: d | 2 | 6 | 1
answer: a*c-b*d
unit: (Re)
dp: 0
tol: 0.1
step: First times first: ${{a}}\times{{c}}={{a*c}}$
step: Last times last: ${{b}}\times{{d}}\times i^2=-{{b*d}}$
step: Together **{{a*c-b*d:0}}**. The imaginary part is ${{a}}\times{{d}}+{{b}}\times{{c}}={{a*d+b*c}}.$
```

**In one breath:** Open the brackets, put −1 for i², sort into two parts.

## Times i: the quarter turn, proved

*NCERT 4.3.3 with Fig 4.1*

$$i(3+i)=3i+i^2=-1+3i$$

<figure class="fig" id="timesi">
<svg viewBox="0 0 330 204" role="img" aria-label="3 + i becomes −1 + 3i after a quarter turn" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M36,170L36,38" stroke-width="1" stroke-opacity="0.13"/><path d="M80,170L80,38" stroke-width="1" stroke-opacity="0.13"/><path d="M124,170L124,38" stroke-width="1" stroke-opacity="0.13"/><path d="M168,170L168,38" stroke-width="1" stroke-opacity="0.13"/><path d="M212,170L212,38" stroke-width="1" stroke-opacity="0.13"/><path d="M256,170L256,38" stroke-width="1" stroke-opacity="0.13"/><path d="M300,170L300,38" stroke-width="1" stroke-opacity="0.13"/><path d="M36,170L300,170" stroke-width="1" stroke-opacity="0.13"/><path d="M36,126L300,126" stroke-width="1" stroke-opacity="0.13"/><path d="M36,82L300,82" stroke-width="1" stroke-opacity="0.13"/><path d="M36,38L300,38" stroke-width="1" stroke-opacity="0.13"/><path d="M36,170L313.5,170" stroke-opacity="0.55"/><path d="M308,167.6L313.5,170L308,172.4" stroke-opacity="0.55"/><path d="M124,170L124,24.5" stroke-opacity="0.55"/><path d="M121.6,30L124,24.5L126.4,30" stroke-opacity="0.55"/><text x="315.5" y="185" font-size="11" text-anchor="end" fill="currentColor" stroke="none">Re</text><text x="117" y="32.5" font-size="11" text-anchor="end" fill="currentColor" stroke="none">Im</text><path d="M124,170L256,170L256,126Z" class="uf" fill-opacity="0.22" stroke="none"/><path d="M124,170L124,38L80,38Z" fill="#E0B400" fill-opacity="0.35" stroke="none"/><path d="M124,170L256,126" class="u" stroke-width="3"/><path d="M248,125.2L256,126L250.1,131.4" class="u" stroke-width="3"/><path d="M124,170L80,38" stroke="#E0B400" stroke-width="3"/><path d="M79.2,46L80,38L85.4,43.9" stroke="#E0B400" stroke-width="3"/><path d="M187.9,141.5L184.6,135L180.6,128.9L176,123.2L170.8,118L165.1,113.4L159,109.4L152.5,106.1L145.6,103.4L138.6,101.5L131.3,100.4L124,100L116.7,100.4L109.4,101.5" stroke-width="1.5"/><path d="M116.2,103.5L109.4,101.5L115.2,97.5" stroke-width="1.5"/><text x="262" y="120" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">z = 3 + i</text><text x="66" y="30" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">iz = −1 + 3i</text><text x="190" y="186" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3</text><text x="264" y="152" font-size="12" text-anchor="start" fill="currentColor" stroke="none">1</text><text x="130" y="82" font-size="12" text-anchor="start" fill="currentColor" stroke="none">3</text><text x="103" y="54" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="186" y="92" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">× i</text></svg>
<figcaption>The coloured triangle stands up and becomes the gold one.</figcaption>
</figure>

In general $i(a+ib)=-b+ia.$ The point $(a,b)$ goes to $(-b,a){:}$ across and up change places, and the new “across” gets a minus. The triangle is the same one, turned by 90° anticlockwise. That settles puzzle 5.

```ng-steps
id: four-turns
title: Four quarter turns bring you home
svg:
<svg viewBox="0 0 330 276" role="img" aria-label="Four quarter turns of 3 + i" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M46,254L46,26" stroke-width="1" stroke-opacity="0.13"/><path d="M84,254L84,26" stroke-width="1" stroke-opacity="0.13"/><path d="M122,254L122,26" stroke-width="1" stroke-opacity="0.13"/><path d="M160,254L160,26" stroke-width="1" stroke-opacity="0.13"/><path d="M198,254L198,26" stroke-width="1" stroke-opacity="0.13"/><path d="M236,254L236,26" stroke-width="1" stroke-opacity="0.13"/><path d="M274,254L274,26" stroke-width="1" stroke-opacity="0.13"/><path d="M46,254L274,254" stroke-width="1" stroke-opacity="0.13"/><path d="M46,216L274,216" stroke-width="1" stroke-opacity="0.13"/><path d="M46,178L274,178" stroke-width="1" stroke-opacity="0.13"/><path d="M46,140L274,140" stroke-width="1" stroke-opacity="0.13"/><path d="M46,102L274,102" stroke-width="1" stroke-opacity="0.13"/><path d="M46,64L274,64" stroke-width="1" stroke-opacity="0.13"/><path d="M46,26L274,26" stroke-width="1" stroke-opacity="0.13"/><path d="M46,140L287.5,140" stroke-opacity="0.55"/><path d="M282,137.6L287.5,140L282,142.4" stroke-opacity="0.55"/><path d="M160,254L160,12.5" stroke-opacity="0.55"/><path d="M157.6,18L160,12.5L162.4,18" stroke-opacity="0.55"/><text x="289.5" y="155" font-size="11" text-anchor="end" fill="currentColor" stroke="none">Re</text><text x="153" y="20.5" font-size="11" text-anchor="end" fill="currentColor" stroke="none">Im</text><g data-step="1"><path d="M160,140L274,102" class="u" stroke-width="3"/><path d="M266,101.2L274,102L268.1,107.4" class="u" stroke-width="3"/><text x="290" y="96" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3 + i</text></g><g data-step="2"><path d="M160,140L122,26" stroke="#E0B400" stroke-width="3"/><path d="M121.2,34L122,26L127.4,31.9" stroke="#E0B400" stroke-width="3"/><path d="M207.3,118.5L204.8,113.7L201.8,109.1L198.4,104.9L194.5,101.1L190.2,97.7L185.7,94.8L180.8,92.3L175.7,90.4L170.4,89.1L165,88.2L159.6,88L154.2,88.3L148.8,89.2" stroke-width="1.5"/><path d="M155.5,91.3L148.8,89.2L154.6,85.3" stroke-width="1.5"/><text x="112" y="20" font-size="13" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">−1 + 3i</text></g><g data-step="3"><path d="M160,140L46,178" stroke="#E0B400" stroke-width="3"/><path d="M54,178.8L46,178L51.9,172.6" stroke="#E0B400" stroke-width="3"/><path d="M138.5,92.7L133.7,95.2L129.1,98.2L124.9,101.6L121.1,105.5L117.7,109.8L114.8,114.3L112.3,119.2L110.4,124.3L109.1,129.6L108.2,135L108,140.4L108.3,145.8L109.2,151.2" stroke-width="1.5"/><path d="M111.3,144.5L109.2,151.2L105.3,145.4" stroke-width="1.5"/><text x="44" y="196" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">−3 − i</text></g><g data-step="4"><path d="M160,140L198,254" stroke="#E0B400" stroke-width="3"/><path d="M198.8,246L198,254L192.6,248.1" stroke="#E0B400" stroke-width="3"/><path d="M112.7,161.5L115.2,166.3L118.2,170.9L121.6,175.1L125.5,178.9L129.8,182.3L134.3,185.2L139.2,187.7L144.3,189.6L149.6,190.9L155,191.8L160.4,192L165.8,191.7L171.2,190.8" stroke-width="1.5"/><path d="M164.5,188.7L171.2,190.8L165.4,194.7" stroke-width="1.5"/><text x="206" y="268" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">1 − 3i</text></g><g data-step="5"><path d="M181.5,187.3L186.3,184.8L190.9,181.8L195.1,178.4L198.9,174.5L202.3,170.2L205.2,165.7L207.7,160.8L209.6,155.7L210.9,150.4L211.8,145L212,139.6L211.7,134.2L210.8,128.8" stroke-width="1.5"/><path d="M208.7,135.5L210.8,128.8L214.7,134.6" stroke-width="1.5"/><text x="254" y="80" font-size="10" text-anchor="middle" fill="currentColor" stroke="none"></text><circle cx="274" cy="102" r="6" fill="#E0B400" stroke="none"/></g></svg>
step: Start with $3+i.$
step: Times $i{:}$ $-1+3i.$
step: Times $i$ again: $-3-i.$ Two turns make $i^2=-1{,}$ the exact opposite.
step: A third time: $1-3i.$ Three turns: $i^3=-i.$
step: The fourth brings $3+i$ back: $i^4=1.$
```

```ng-explain
id: check-turn
prompt: Turn the arrow of 2 − 5i by 90° anticlockwise, then the same arrow by 90° clockwise. Give both numbers.
lines: 2
answer: Times i gives 5 + 2i. Times −i gives −5 − 2i.
```

**In one breath:** Multiplying by i turns every arrow by 90° anticlockwise: a + ib becomes −b + ia.

## The old identities still hold

*NCERT 4.3.7 · Example 3 · Exercise 4.1, Q 8 to 10*

The identities of Class 9 were proved from the distributive and commutative laws alone. Both laws hold here, so the identities do as well:

$$(z_1+z_2)^2=z_1^2+2z_1z_2+z_2^2$$

and in the same way $(z_1\pm z_2)^3$ and $z_1^2-z_2^2.$

:::skeleton Worked example: a cube (3 marks)
*Write $(2-3i)^3$ as $a+ib.$*

$$\begin{aligned}&2^3-3\cdot2^2(3i)\\&\ +3\cdot2(3i)^2-(3i)^3\end{aligned}$$ [1]

$(3i)^2=-9$ and $(3i)^3=-27i$ [1]

$$8-36i-54+27i=\boxed{-46-9i}$$ [1]
:::

```ng-explain
id: check-square
prompt: Work out (1 + i)², then (1 + i)⁴ and (1 + i)⁸ without opening another bracket.
lines: 2
answer: (1 + i)² = 1 + 2i − 1 = 2i. Its square is −4, and the square of that is 16.
```

:::tip Worth knowing by heart
$(1+i)^2=2i$ and $(1-i)^2=-2i.$ Powers of $1\pm i$ fall apart at once.
:::

**In one breath:** Same identities, one extra step: replace i² by −1 and i³ by −i.

## Roots of negative numbers

*NCERT 4.3.6 · Example 4*

For a positive number $a{:}$

:::formula Root of a negative number
$$\sqrt{-a}=i\sqrt a\qquad(a>0)$$
:::

The equation $x^2=-9$ has two roots, $3i$ and $-3i.$ The sign $\sqrt{-9}$ means only $3i.$

:::tip First the unit, then multiply
$\sqrt{-4}\times\sqrt{-9}=2i\times3i=6i^2=\mathbf{-6}.$ The rule $\sqrt a\sqrt b=\sqrt{ab}$ breaks if **both** numbers are negative. Else $-1=\sqrt{-1}\sqrt{-1}=\sqrt1=1.$
:::

:::skeleton Worked example: roots in a product (2 marks)
*Write $(\sqrt2+\sqrt{-3})(\sqrt2-\sqrt{-12})$ as $a+ib.$*

$(\sqrt2+i\sqrt3)(\sqrt2-2i\sqrt3)$ [1]

$$\begin{aligned}&2-2i\sqrt6+i\sqrt6+6\\&=\boxed{8-i\sqrt6}\end{aligned}$$ [1]
:::

```ng-video
id: video-roots
title: Simplifying roots of negative numbers | Grade 11 | Math | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=DxfVYHU8rn8
channel: Khan Academy India - English
note: Then simplify √−50 and √−2 × √−8 on paper.
```

```ng-fill
id: roots-fill
title: Take the unit out first
cols: Expression | Value
row: $\sqrt{-25}$ | [[$5i$]]
row: $\sqrt{-2}\times\sqrt{-8}$ | [[$-4$]]
row: $\sqrt{-2}\times\sqrt8$ | [[$4i$]]
row: $\sqrt{-27}\div\sqrt{-3}$ | [[$3$]]
```

**In one breath:** Write √−a as i√a before you do anything else.

## The mirror image: conjugate

*NCERT 4.4, 4.5, Fig 4.3*

:::formula Conjugate
$$z=a+ib\ \Rightarrow\ \bar z=a-ib$$
:::

```ng-figure
id: mirror
title: A number and its conjugate
svg:
<svg viewBox="0 0 330 196" role="img" aria-label="z = 3 + i and its mirror image 3 − i in the real axis" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M10,152L10,40" stroke-width="1" stroke-opacity="0.13"/><path d="M66,152L66,40" stroke-width="1" stroke-opacity="0.13"/><path d="M122,152L122,40" stroke-width="1" stroke-opacity="0.13"/><path d="M178,152L178,40" stroke-width="1" stroke-opacity="0.13"/><path d="M234,152L234,40" stroke-width="1" stroke-opacity="0.13"/><path d="M290,152L290,40" stroke-width="1" stroke-opacity="0.13"/><path d="M10,152L290,152" stroke-width="1" stroke-opacity="0.13"/><path d="M10,96L290,96" stroke-width="1" stroke-opacity="0.13"/><path d="M10,40L290,40" stroke-width="1" stroke-opacity="0.13"/><path d="M10,96L303.5,96" stroke-opacity="0.55"/><path d="M298,93.6L303.5,96L298,98.4" stroke-opacity="0.55"/><path d="M66,152L66,26.5" stroke-opacity="0.55"/><path d="M63.6,32L66,26.5L68.4,32" stroke-opacity="0.55"/><text x="305.5" y="111" font-size="11" text-anchor="end" fill="currentColor" stroke="none">Re</text><text x="59" y="34.5" font-size="11" text-anchor="end" fill="currentColor" stroke="none">Im</text><path d="M234,40L234,152" stroke-dasharray="5 4" stroke-opacity="0.6"/><path d="M66,96L234,40" class="u" stroke-width="3"/><path d="M226,39.2L234,40L228.1,45.4" class="u" stroke-width="3"/><path d="M66,96L234,152" stroke="#E0B400" stroke-width="3"/><path d="M228.1,146.6L234,152L226,152.8" stroke="#E0B400" stroke-width="3"/><circle cx="234" cy="40" r="5" class="uf" stroke="none"/><circle cx="234" cy="152" r="5" fill="#E0B400" stroke="none"/><text x="262" y="28" font-size="13.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">z = 3 + i</text><text x="262" y="172" font-size="13.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">mirror: 3 − i</text><text x="242" y="72" font-size="12" text-anchor="start" fill="currentColor" stroke="none">1</text><text x="242" y="128" font-size="12" text-anchor="start" fill="currentColor" stroke="none">1</text><text x="200" y="113" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">the mirror</text></svg>
caption: The real axis is the mirror.
part: 176, 58 | The number z | 3 across, 1 up.
part: 176, 135 | Its conjugate | 3 across, 1 down.
part: 36, 96 | The mirror | The real axis: its points do not move.
```

Only the sign of the imaginary part changes. The [[conjugate]] of $-5-3i$ is $-5+3i{,}$ of $4i$ it is $-4i{,}$ and a real number is its own conjugate.

A number and its mirror image together are always real or purely imaginary:

$$z+\bar z=2a,\qquad z-\bar z=2ib$$

```ng-fill
id: conj-fill
title: Conjugate or negative?
cols: z | Conjugate | −z
row: 2 + 5i | [[2 − 5i]] | [[−2 − 5i]]
row: −1 − 4i | [[−1 + 4i]] | [[1 + 4i]]
row: 6i | [[−6i]] | [[−6i]]
row: 7 | [[7]] | [[−7]]
```

```ng-draw
id: draw-mirror
title: Draw a number and its conjugate
svg: ref: notes#mirror
time: 3
```

```ng-video
id: video-conjugate
title: Complex number conjugates | Grade 11 | Math | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=O6Sg98bNIjI
channel: Khan Academy India - English
note: Plot 7 − 5i and its conjugate, then add them.
```

**In one breath:** The conjugate changes the sign of the imaginary part: a mirror on the real axis.

## The distance from 0: modulus

*NCERT 4.4, 4.5, Fig 4.2*

<figure class="fig" id="modulus">
<svg viewBox="0 0 330 206" role="img" aria-label="The number 4 + 3i is 5 away from 0" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M60,170L60,32" stroke-width="1" stroke-opacity="0.13"/><path d="M106,170L106,32" stroke-width="1" stroke-opacity="0.13"/><path d="M152,170L152,32" stroke-width="1" stroke-opacity="0.13"/><path d="M198,170L198,32" stroke-width="1" stroke-opacity="0.13"/><path d="M244,170L244,32" stroke-width="1" stroke-opacity="0.13"/><path d="M290,170L290,32" stroke-width="1" stroke-opacity="0.13"/><path d="M60,170L290,170" stroke-width="1" stroke-opacity="0.13"/><path d="M60,124L290,124" stroke-width="1" stroke-opacity="0.13"/><path d="M60,78L290,78" stroke-width="1" stroke-opacity="0.13"/><path d="M60,32L290,32" stroke-width="1" stroke-opacity="0.13"/><path d="M60,170L303.5,170" stroke-opacity="0.55"/><path d="M298,167.6L303.5,170L298,172.4" stroke-opacity="0.55"/><path d="M60,170L60,18.5" stroke-opacity="0.55"/><path d="M57.6,24L60,18.5L62.4,24" stroke-opacity="0.55"/><text x="305.5" y="185" font-size="11" text-anchor="end" fill="currentColor" stroke="none">Re</text><text x="53" y="26.5" font-size="11" text-anchor="end" fill="currentColor" stroke="none">Im</text><path d="M60,170L244,170L244,32Z" class="uf" fill-opacity="0.14" stroke="none"/><path d="M60,170L244,170" class="u" stroke-width="3"/><path d="M244,170L244,32" class="u" stroke-width="3"/><path d="M60,170L244,32" stroke="#E0B400" stroke-width="4"/><path d="M230.2,170L230.2,156.2L244,156.2" stroke-width="1"/><circle cx="244" cy="32" r="5" fill="currentColor" stroke="none"/><text x="152" y="188" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">4</text><text x="254" y="106" font-size="14" text-anchor="start" fill="currentColor" stroke="none">3</text><text x="138" y="88" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">5</text><text x="238" y="22" font-size="14" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">4 + 3i</text></svg>
<figcaption>z + w = 4 + 3i is 5 away from 0.</figcaption>
</figure>

:::formula Modulus
$$|a+ib|=\sqrt{a^2+b^2}$$
:::

Pythagoras gives the length of the arrow. The **[[modulus|modulus-complex]]** is never negative, and it is 0 only for $z=0.$ For a real number it is the old [[absolute value|absolute-value]]: $|{-7}|=7.$

```ng-graph
id: graph-modulus
title: How far is x + ib from 0?
x: x (real part) | -6 | 6
y: distance | 0 | 8
curve: distance | sqrt(x^2+b^2)
slider: b | height $b$ | 0 | 5 | 1 | 3
preset: on the axis | b=0
preset: three up | b=3
note: For $b=0$ it is the old V of the modulus function. Higher up the V becomes round: you can never be closer to 0 than $b.$
```

:::tip No unit under the root
$|3-2i|=\sqrt{3^2+(-2)^2}=\sqrt{13}.$ Put in the **parts** 3 and −2, not −2i.
:::

```ng-video
id: video-modulus
title: Absolute value of complex numbers | Grade 11 | Math | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=90eQVxpbvEo
channel: Khan Academy India - English
note: Draw the right triangle for −5 + 12i before you work out its modulus.
```

```ng-numerical
id: num-modulus
title: How long is the arrow?
question: Find $|{{a}}-{{b}}i|.$
var: a | 2 | 9 | 1
var: b | 2 | 9 | 1
answer: sqrt(a^2+b^2)
unit: units
dp: 2
tol: 1
step: $|z|^2={{a}}^2+{{b}}^2={{a^2+b^2}}$
step: $|z|=\sqrt{ {{a^2+b^2}} }=$ **{{sqrt(a^2+b^2):2}}**
```

**In one breath:** The modulus is the length of the arrow, √(a² + b²).

## A number times its mirror

*NCERT 4.4*

$$\begin{aligned}z\bar z&=(a+ib)(a-ib)\\&=a^2-i^2b^2=a^2+b^2\end{aligned}$$

:::formula The key of the chapter
$$z\,\bar z=|z|^2$$
:::

The $i$ is gone: the product is a real number, never negative. Class 9 knows the trick. $(2+\sqrt3)(2-\sqrt3)$ got rid of a root; here the conjugate gets rid of $i.$ Division, inverses and nearly every proof turn this one key.

For our $w=1+2i$ we get $(1+2i)(1-2i)=1+4=5.$

```ng-explain
id: check-key
prompt: Factorise x² + 9 and a² + b² with complex numbers.
lines: 2
answer: (x + 3i)(x − 3i) and (a + ib)(a − ib). Sums of squares, which had no factors in Class 9, now have two.
```

**In one breath:** z times its conjugate is |z|⁠², a real number.

## One over z

*NCERT 4.3.3 (v), 4.4 · Example 5 · Exercise 4.1, Q 11 to 13*

What is $\dfrac1w$? Turn the key: multiply top and bottom by the conjugate.

$$\frac1{1+2i}=\frac{1-2i}{(1+2i)(1-2i)}=\frac{1-2i}5$$

:::formula Multiplicative inverse
$$z^{-1}=\frac{\bar z}{|z|^2}=\frac{a-ib}{a^2+b^2}\quad(z\ne0)$$
:::

<figure class="fig" id="inverse">
<svg viewBox="0 0 330 250" role="img" aria-label="w = 1 + 2i, its mirror 1 − 2i, and 1/w on the same ray, inside the circle of radius 1" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M26,220L26,28" stroke-width="1" stroke-opacity="0.13"/><path d="M74,220L74,28" stroke-width="1" stroke-opacity="0.13"/><path d="M122,220L122,28" stroke-width="1" stroke-opacity="0.13"/><path d="M170,220L170,28" stroke-width="1" stroke-opacity="0.13"/><path d="M218,220L218,28" stroke-width="1" stroke-opacity="0.13"/><path d="M266,220L266,28" stroke-width="1" stroke-opacity="0.13"/><path d="M26,220L266,220" stroke-width="1" stroke-opacity="0.13"/><path d="M26,172L266,172" stroke-width="1" stroke-opacity="0.13"/><path d="M26,124L266,124" stroke-width="1" stroke-opacity="0.13"/><path d="M26,76L266,76" stroke-width="1" stroke-opacity="0.13"/><path d="M26,28L266,28" stroke-width="1" stroke-opacity="0.13"/><path d="M26,124L279.5,124" stroke-opacity="0.55"/><path d="M274,121.6L279.5,124L274,126.4" stroke-opacity="0.55"/><path d="M122,220L122,14.5" stroke-opacity="0.55"/><path d="M119.6,20L122,14.5L124.4,20" stroke-opacity="0.55"/><text x="281.5" y="139" font-size="11" text-anchor="end" fill="currentColor" stroke="none">Re</text><text x="115" y="22.5" font-size="11" text-anchor="end" fill="currentColor" stroke="none">Im</text><circle cx="122" cy="124" r="48" stroke-opacity="0.45"/><path d="M122,124L170,220" stroke-dasharray="5 4" stroke-opacity="0.8"/><circle cx="170" cy="220" r="4" fill="currentColor" stroke="none"/><path d="M122,124L170,28" class="u" stroke-width="3"/><path d="M163.8,33.1L170,28L169.7,36" class="u" stroke-width="3"/><path d="M122,124L131.6,143.2" stroke="#E0B400" stroke-width="4"/><path d="M131.2,134.2L131.6,143.2L124.6,137.5" stroke="#E0B400" stroke-width="4"/><text x="180" y="30" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">w = 1 + 2i</text><text x="180" y="226" font-size="13" text-anchor="start" fill="currentColor" stroke="none">mirror: 1 − 2i</text><text x="178" y="160" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">1/w</text><path d="M174,156L135,144.2" stroke-width="1" stroke-opacity="0.6"/><text x="176" y="177" font-size="11" text-anchor="start" fill="currentColor" stroke="none">the mirror, divided by 5</text></svg>
<figcaption>First the mirror, then divide by |w|⁠² = 5.</figcaption>
</figure>

A long arrow has a short [[inverse|multiplicative-inverse]]: $|w|=\sqrt5$ and $\left|\dfrac1w\right|=\dfrac1{\sqrt5}.$

:::skeleton Worked example: an inverse (2 marks)
*Find the multiplicative inverse of $-2+3i.$*

$\bar z=-2-3i$ and $|z|^2=4+9=13$ [1]

$$z^{-1}=\boxed{-\frac2{13}-\frac3{13}i}$$ [1]
:::

```ng-explain
id: check-inverse
prompt: Find the inverse of −i and check it by multiplying.
lines: 2
answer: The conjugate is i and the modulus is 1, so the inverse is i. Check: (−i)(i) = −i² = 1.
```

**In one breath:** The inverse is the conjugate divided by the modulus squared.

## Dividing

*NCERT 4.3.4 · Example 6 (i)*

Same key: multiply top and bottom by the conjugate **of the bottom**.

$$\begin{aligned}\frac zw&=\frac{(3+i)(1-2i)}{(1+2i)(1-2i)}\\[4pt]&=\frac{3-6i+i+2}5=1-i\end{aligned}$$

Check by multiplying back: $(1-i)(1+2i)=1+2i-i+2=3+i.$

:::skeleton Worked example: divide (2 marks)
*Write $\dfrac{4+7i}{2-i}$ as $a+ib.$*

$$\frac{(4+7i)(2+i)}{(2-i)(2+i)}$$ [1]

$$\frac{8+4i+14i-7}5=\boxed{\frac15+\frac{18}5i}$$ [1]
:::

```ng-mnemonic
id: mn-divide
title: What do I multiply by?
trick: The **b**ottom looks in the mirror; the top must come along.
meaning: Take the conjugate of the bottom, not of the top.
meaning: Multiply both, so the value of the fraction stays the same.
prompt: To divide by 2 − i, multiply top and bottom by what?
```

```ng-numerical
id: num-divide
title: The real part of a quotient
question: Find the real part of $\dfrac{ {{a}}+{{b}}i}{ {{c}}-{{d}}i}.$
var: a | 2 | 9 | 1
var: b | 2 | 9 | 1
var: c | 2 | 5 | 1
var: d | 2 | 5 | 1
answer: (a*c-b*d)/(c^2+d^2)
unit: (Re)
dp: 2
tol: 1
step: Multiply top and bottom by ${{c}}+{{d}}i.$
step: Bottom: ${{c}}^2+{{d}}^2={{c^2+d^2}}$
step: Real part on top: ${{a}}\times{{c}}-{{b}}\times{{d}}={{a*c-b*d}}$
step: $\dfrac{ {{a*c-b*d}} }{ {{c^2+d^2}} }=$ **{{(a*c-b*d)/(c^2+d^2):2}}**
```

**In one breath:** Multiply top and bottom by the conjugate of the bottom.

## Long expressions, one order of work

*NCERT Example 7 · Exercise 4.1, Q 14 · Miscellaneous, Q 1, 3, 5*

1. Powers of $i$ and roots first.
2. Open the brackets on top, then below.
3. One fraction, one conjugate, two parts.

:::skeleton Worked example: conjugate of a quotient (3 marks)
*Find the conjugate of $\dfrac{(1+i)(4+i)}{(2-i)}.$*

Top: $4+i+4i-1=3+5i$ [1]

$$\frac{(3+5i)(2+i)}{4+1}=\frac{1+13i}5$$ [1]

Conjugate: $\boxed{\dfrac15-\dfrac{13}5i}$ [1]
:::

Powers of a fraction: make the fraction simple **before** you raise it.

$$\frac{1+i}{1-i}=\frac{(1+i)^2}2=\frac{2i}2=i$$

So $\left(\dfrac{1+i}{1-i}\right)^{30}=i^{30}=-1$ in one line.

```ng-explain
id: check-long
prompt: Work out i¹⁵ + 1/i¹³ and cube the result.
lines: 3
answer: i¹⁵ = −i. 1/i¹³ = 1/i = −i. The sum is −2i, and (−2i)³ = −8i³ = 8i.
```

**In one breath:** Simplify the powers, make one fraction, then use one conjugate.

## What modulus does to products

*NCERT 4.4, results (i), (ii) · Miscellaneous, Q 9, 13*

$|z|^2=10{,}$ $|w|^2=5{,}$ and $zw=1+7i$ has $|zw|^2=1+49=50.$ No accident:

:::formula Modulus of product and quotient
$$|z_1z_2|=|z_1|\,|z_2|,\qquad\left|\frac{z_1}{z_2}\right|=\frac{|z_1|}{|z_2|}$$
:::

So you need not multiply out to find a modulus:

$$\left|\frac{(3+4i)(1-i)}{1+i}\right|=\frac{5\times\sqrt2}{\sqrt2}=5$$

Squared, the rule says: a sum of two squares times a sum of two squares is again one. From $5=|1+2i|^2$ and $13=|2+3i|^2{:}$

$$(1+2i)(2+3i)=-4+7i$$

and $4^2+7^2=65.$ Puzzle 6 is settled.

:::tip Not for sums
$|z+w|$ is 5, but $|z|+|w|=\sqrt{10}+\sqrt5\approx5.4.$ The straight road is shorter than the walk round the corner.
:::

```ng-explain
id: check-mod
prompt: Find the modulus of (2 − i)²(1 + 3i) without opening a bracket.
lines: 2
answer: √5 × √5 × √10 = 5√10.
```

**In one breath:** The modulus goes through products and quotients, not through sums.

## The mirror goes through everything

*NCERT 4.4, results (iii) to (v)*

<figure class="fig" id="mirrorsum">
<svg viewBox="0 0 330 276" role="img" aria-label="The sum and its mirror picture" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M62,256L62,16" stroke-width="1" stroke-opacity="0.13"/><path d="M102,256L102,16" stroke-width="1" stroke-opacity="0.13"/><path d="M142,256L142,16" stroke-width="1" stroke-opacity="0.13"/><path d="M182,256L182,16" stroke-width="1" stroke-opacity="0.13"/><path d="M222,256L222,16" stroke-width="1" stroke-opacity="0.13"/><path d="M262,256L262,16" stroke-width="1" stroke-opacity="0.13"/><path d="M62,256L262,256" stroke-width="1" stroke-opacity="0.13"/><path d="M62,216L262,216" stroke-width="1" stroke-opacity="0.13"/><path d="M62,176L262,176" stroke-width="1" stroke-opacity="0.13"/><path d="M62,136L262,136" stroke-width="1" stroke-opacity="0.13"/><path d="M62,96L262,96" stroke-width="1" stroke-opacity="0.13"/><path d="M62,56L262,56" stroke-width="1" stroke-opacity="0.13"/><path d="M62,16L262,16" stroke-width="1" stroke-opacity="0.13"/><path d="M62,136L275.5,136" stroke-opacity="0.55"/><path d="M270,133.6L275.5,136L270,138.4" stroke-opacity="0.55"/><path d="M62,256L62,2.5" stroke-opacity="0.55"/><path d="M59.6,8L62,2.5L64.4,8" stroke-opacity="0.55"/><text x="277.5" y="151" font-size="11" text-anchor="end" fill="currentColor" stroke="none">Re</text><text x="55" y="10.5" font-size="11" text-anchor="end" fill="currentColor" stroke="none">Im</text><path d="M182,96L222,16L102,56" class="u" stroke-width="1.8" stroke-dasharray="5 4"/><path d="M62,136L182,96" class="u" stroke-width="2.4"/><path d="M174,95.2L182,96L176.1,101.4" class="u" stroke-width="2.4"/><path d="M62,136L102,56" class="u" stroke-width="2.4"/><path d="M95.8,61.1L102,56L101.7,64" class="u" stroke-width="2.4"/><path d="M62,136L222,16" stroke="#E0B400" stroke-width="3"/><path d="M214.2,17.8L222,16L218.1,23" stroke="#E0B400" stroke-width="3"/><path d="M182,176L222,256L102,216" class="u" stroke-width="1.8" stroke-dasharray="5 4"/><path d="M62,136L182,176" class="u" stroke-width="2.4"/><path d="M176.1,170.6L182,176L174,176.8" class="u" stroke-width="2.4"/><path d="M62,136L102,216" class="u" stroke-width="2.4"/><path d="M101.7,208L102,216L95.8,210.9" class="u" stroke-width="2.4"/><path d="M62,136L222,256" stroke="#E0B400" stroke-width="3"/><path d="M218.1,249L222,256L214.2,254.2" stroke="#E0B400" stroke-width="3"/><text x="196" y="92" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">z</text><text x="94" y="46" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">w</text><text x="230" y="30" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">z + w</text><text x="230" y="254" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">mirror of z + w</text><text x="196" y="190" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">mirror of z</text><text x="108" y="236" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">mirror of w</text></svg>
<figcaption>Add first and then mirror, or mirror first and then add: the same point.</figcaption>
</figure>

:::formula Conjugate of sums, products, quotients
$$\overline{z_1\pm z_2}=\bar z_1\pm\bar z_2$$

$$\overline{z_1z_2}=\bar z_1\,\bar z_2,\qquad\overline{\left(\frac{z_1}{z_2}\right)}=\frac{\bar z_1}{\bar z_2}$$
:::

In practice: to conjugate a whole expression, change **every** $i$ into $-i.$ Nothing else changes.

```ng-explain
id: check-through
prompt: Write the conjugate of (2 + 3i)⁴/(1 − i) without working anything out.
lines: 2
answer: (2 − 3i)⁴/(1 + i). Every i became −i; plus and minus between real parts stay.
```

**In one breath:** To conjugate an expression, replace every i by −i.

## Proofs, way 1: the conjugate equation

*NCERT Example 8 · Miscellaneous, Q 4, 6*

The question gives $x+iy$ as a fraction and asks for $x^2+y^2.$ But $x^2+y^2$ is $|x+iy|^2.$

:::skeleton Worked example: take the modulus (3 marks)
*If $x+iy=\dfrac{a+ib}{a-ib}{,}$ prove that $x^2+y^2=1.$*

Conjugate of both sides: $x-iy=\dfrac{a-ib}{a+ib}$ [1]

Multiply the two equations: $(x+iy)(x-iy)=1$ [1]

$(x+iy)(x-iy)=x^2+y^2{,}$ so $\boxed{x^2+y^2=1}$ [1]
:::

No need to find $x$ and $y.$ The fraction is a number divided by its mirror image, and both have the same length.

```ng-derive
id: derive-inverse
title: Prove the formula for the inverse
prompt: Let z = a + ib be different from 0. Find real x and y with (a + ib)(x + iy) = 1, and show that 1/z is the conjugate divided by the modulus squared.
time: 6
check: Multiply out: $(ax-by)+i(bx+ay)=1$ | 1
check: Two equations: $ax-by=1$ and $bx+ay=0$ | 1
check: $x=\frac{a}{a^2+b^2}$ and $y=\frac{-b}{a^2+b^2}$ | 2
check: $x+iy=\frac{a-ib}{a^2+b^2}=\frac{\bar z}{\lvert z\rvert^2}{,}$ with $a^2+b^2\ne0$ | 1
```

```ng-explain
id: check-way1
prompt: If x − iy = (2 + i)/(3 − 4i), what is x² + y²?
lines: 2
answer: The squares of the moduli divide: 5/25 = 1/5. The sign in x − iy does not matter.
```

**In one breath:** x² + y² asked? Take the modulus squared of both sides.

## Proofs, way 2: compare the parts

*NCERT Miscellaneous, Q 2, 10*

If the question speaks of the parts themselves, open the bracket and compare.

:::skeleton Worked example: compare parts (3 marks)
*If $(x+iy)^3=u+iv$ with $x,y\ne0{,}$ show that $\dfrac ux-\dfrac vy=-2(x^2+y^2).$*

$$\begin{aligned}(x+iy)^3=\ &x^3-3xy^2\\&+i(3x^2y-y^3)\end{aligned}$$ [1]

$\dfrac ux=x^2-3y^2$ and $\dfrac vy=3x^2-y^2$ [1]

Subtract: $-2x^2-2y^2=\boxed{-2(x^2+y^2)}$ [1]
:::

```ng-explain
id: check-way2
prompt: Show with z₁ = a + ib and z₂ = c + id that Im(z₁z₂) = Re z₁ Im z₂ + Im z₁ Re z₂.
lines: 3
answer: z₁z₂ = (ac − bd) + i(ad + bc). The imaginary part ad + bc is Re z₁ × Im z₂ + Im z₁ × Re z₂.
```

**In one breath:** Parts asked? Expand, then compare real with real and imaginary with imaginary.

## The distance between two numbers

*Behind NCERT 4.5 and Miscellaneous, Q 11*

$z-w$ is the arrow from $w$ to $z.$ So its length is the distance between the points:

<figure class="fig" id="distance">
<svg viewBox="0 0 330 196" role="img" aria-label="The distance between z = 3 + i and w = 1 + 2i" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M62,164L62,56" stroke-width="1" stroke-opacity="0.13"/><path d="M116,164L116,56" stroke-width="1" stroke-opacity="0.13"/><path d="M170,164L170,56" stroke-width="1" stroke-opacity="0.13"/><path d="M224,164L224,56" stroke-width="1" stroke-opacity="0.13"/><path d="M278,164L278,56" stroke-width="1" stroke-opacity="0.13"/><path d="M62,164L278,164" stroke-width="1" stroke-opacity="0.13"/><path d="M62,110L278,110" stroke-width="1" stroke-opacity="0.13"/><path d="M62,56L278,56" stroke-width="1" stroke-opacity="0.13"/><path d="M62,164L291.5,164" stroke-opacity="0.55"/><path d="M286,161.6L291.5,164L286,166.4" stroke-opacity="0.55"/><path d="M62,164L62,42.5" stroke-opacity="0.55"/><path d="M59.6,48L62,42.5L64.4,48" stroke-opacity="0.55"/><text x="293.5" y="179" font-size="11" text-anchor="end" fill="currentColor" stroke="none">Re</text><text x="55" y="50.5" font-size="11" text-anchor="end" fill="currentColor" stroke="none">Im</text><path d="M116,56L116,110L224,110" stroke-dasharray="5 4" stroke-opacity="0.7"/><path d="M116,56L224,110" stroke="#E0B400" stroke-width="4"/><circle cx="116" cy="56" r="6" class="uf" stroke="none"/><circle cx="224" cy="110" r="6" class="uf" stroke="none"/><text x="104" y="46" font-size="15" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">w</text><text x="234" y="106" font-size="15" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">z</text><text x="170" y="128" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">2</text><text x="106" y="88" font-size="13" text-anchor="end" fill="currentColor" stroke="none">1</text><text x="178" y="72" font-size="15" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">√5</text></svg>
<figcaption>The distance formula in two signs: |z − w|.</figcaption>
</figure>

$$|z-w|=|2-i|=\sqrt5$$

Read $|z|=5$ as a sentence: *“z is 5 away from 0.”* All such points form a circle.

<figure class="fig" id="circle5">
<svg viewBox="0 0 300 250" role="img" aria-label="The circle of all numbers with modulus 5; twelve of them have whole parts" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M32,238L32,22" stroke-width="1" stroke-opacity="0.13"/><path d="M50,238L50,22" stroke-width="1" stroke-opacity="0.13"/><path d="M68,238L68,22" stroke-width="1" stroke-opacity="0.13"/><path d="M86,238L86,22" stroke-width="1" stroke-opacity="0.13"/><path d="M104,238L104,22" stroke-width="1" stroke-opacity="0.13"/><path d="M122,238L122,22" stroke-width="1" stroke-opacity="0.13"/><path d="M140,238L140,22" stroke-width="1" stroke-opacity="0.13"/><path d="M158,238L158,22" stroke-width="1" stroke-opacity="0.13"/><path d="M176,238L176,22" stroke-width="1" stroke-opacity="0.13"/><path d="M194,238L194,22" stroke-width="1" stroke-opacity="0.13"/><path d="M212,238L212,22" stroke-width="1" stroke-opacity="0.13"/><path d="M230,238L230,22" stroke-width="1" stroke-opacity="0.13"/><path d="M248,238L248,22" stroke-width="1" stroke-opacity="0.13"/><path d="M32,238L248,238" stroke-width="1" stroke-opacity="0.13"/><path d="M32,220L248,220" stroke-width="1" stroke-opacity="0.13"/><path d="M32,202L248,202" stroke-width="1" stroke-opacity="0.13"/><path d="M32,184L248,184" stroke-width="1" stroke-opacity="0.13"/><path d="M32,166L248,166" stroke-width="1" stroke-opacity="0.13"/><path d="M32,148L248,148" stroke-width="1" stroke-opacity="0.13"/><path d="M32,130L248,130" stroke-width="1" stroke-opacity="0.13"/><path d="M32,112L248,112" stroke-width="1" stroke-opacity="0.13"/><path d="M32,94L248,94" stroke-width="1" stroke-opacity="0.13"/><path d="M32,76L248,76" stroke-width="1" stroke-opacity="0.13"/><path d="M32,58L248,58" stroke-width="1" stroke-opacity="0.13"/><path d="M32,40L248,40" stroke-width="1" stroke-opacity="0.13"/><path d="M32,22L248,22" stroke-width="1" stroke-opacity="0.13"/><path d="M32,130L257,130" stroke-opacity="0.55"/><path d="M251.5,127.6L257,130L251.5,132.4" stroke-opacity="0.55"/><path d="M140,238L140,13" stroke-opacity="0.55"/><path d="M137.6,18.5L140,13L142.4,18.5" stroke-opacity="0.55"/><text x="259" y="145" font-size="11" text-anchor="end" fill="currentColor" stroke="none">Re</text><text x="133" y="21" font-size="11" text-anchor="end" fill="currentColor" stroke="none">Im</text><circle cx="140" cy="130" r="90" stroke="#E0B400" stroke-width="3"/><circle cx="50" cy="130" r="4.5" class="uf" stroke="none"/><circle cx="68" cy="184" r="4.5" class="uf" stroke="none"/><circle cx="68" cy="76" r="4.5" class="uf" stroke="none"/><circle cx="86" cy="202" r="4.5" class="uf" stroke="none"/><circle cx="86" cy="58" r="4.5" class="uf" stroke="none"/><circle cx="140" cy="220" r="4.5" class="uf" stroke="none"/><circle cx="140" cy="40" r="4.5" class="uf" stroke="none"/><circle cx="194" cy="202" r="4.5" class="uf" stroke="none"/><circle cx="194" cy="58" r="4.5" class="uf" stroke="none"/><circle cx="212" cy="184" r="4.5" class="uf" stroke="none"/><circle cx="212" cy="76" r="4.5" class="uf" stroke="none"/><circle cx="230" cy="130" r="4.5" class="uf" stroke="none"/><text x="202" y="54" font-size="12" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">3 + 4i</text><text x="221" y="78" font-size="12" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">4 + 3i</text></svg>
<figcaption>All numbers with modulus 5. Twelve of them have whole parts.</figcaption>
</figure>

```ng-explain
id: check-distance
prompt: What do all z with |z − 2i| = 3 form? And all z with |z| = |z − 4|?
lines: 2
answer: A circle of radius 3 about 2i. The second: equally far from 0 and from 4, so the upright line with real part 2.
```

**In one breath:** |z − w| is the distance between the points z and w.

## Quadratics with a negative discriminant

*NCERT 4.1*

This is why the chapter exists. For $ax^2+bx+c=0$ with $D=b^2-4ac<0$ the old formula goes on working:

$$x=\frac{-b\pm i\sqrt{4ac-b^2}}{2a}$$

For $x^2-4x+5=0$ we get $D=-4$ and $x=\dfrac{4\pm2i}2=2\pm i.$

<figure class="fig" id="flip">
<svg viewBox="0 0 330 226" role="img" aria-label="The parabola above the axis, the same one turned over at its lowest point, and the two roots" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M52,200L52,38" stroke-width="1" stroke-opacity="0.13"/><path d="M106,200L106,38" stroke-width="1" stroke-opacity="0.13"/><path d="M160,200L160,38" stroke-width="1" stroke-opacity="0.13"/><path d="M214,200L214,38" stroke-width="1" stroke-opacity="0.13"/><path d="M268,200L268,38" stroke-width="1" stroke-opacity="0.13"/><path d="M52,200L268,200" stroke-width="1" stroke-opacity="0.13"/><path d="M52,146L268,146" stroke-width="1" stroke-opacity="0.13"/><path d="M52,92L268,92" stroke-width="1" stroke-opacity="0.13"/><path d="M52,38L268,38" stroke-width="1" stroke-opacity="0.13"/><path d="M52,146L281.5,146" stroke-opacity="0.55"/><path d="M276,143.6L281.5,146L276,148.4" stroke-opacity="0.55"/><path d="M52,200L52,24.5" stroke-opacity="0.55"/><path d="M49.6,30L52,24.5L54.4,30" stroke-opacity="0.55"/><text x="283.5" y="161" font-size="11" text-anchor="end" fill="currentColor" stroke="none">Re</text><text x="45" y="32.5" font-size="11" text-anchor="end" fill="currentColor" stroke="none">Im</text><path d="M100.6,26.7L103.3,32.5L106,38L108.7,43.3L111.4,48.3L114.1,53L116.8,57.4L119.5,61.6L122.2,65.5L124.9,69.2L127.6,72.6L130.3,75.7L133,78.5L135.7,81.1L138.4,83.4L141.1,85.4L143.8,87.1L146.5,88.6L149.2,89.8L151.9,90.8L154.6,91.5L157.3,91.9L160,92L162.7,91.9L165.4,91.5L168.1,90.8L170.8,89.8L173.5,88.6L176.2,87.1L178.9,85.4L181.6,83.4L184.3,81.1L187,78.5L189.7,75.7L192.4,72.6L195.1,69.2L197.8,65.5L200.5,61.6L203.2,57.4L205.9,53L208.6,48.3L211.3,43.3L214,38L216.7,32.5L219.4,26.7" class="u" stroke-width="3"/><path d="M84.4,197.8L87.1,190.4L89.8,183.3L92.5,176.4L95.2,169.8L97.9,163.4L100.6,157.3L103.3,151.5L106,146L108.7,140.7L111.4,135.7L114.1,131L116.8,126.6L119.5,122.4L122.2,118.5L124.9,114.8L127.6,111.4L130.3,108.3L133,105.5L135.7,102.9L138.4,100.6L141.1,98.6L143.8,96.9L146.5,95.4L149.2,94.2L151.9,93.2L154.6,92.5L157.3,92.1L160,92L162.7,92.1L165.4,92.5L168.1,93.2L170.8,94.2L173.5,95.4L176.2,96.9L178.9,98.6L181.6,100.6L184.3,102.9L187,105.5L189.7,108.3L192.4,111.4L195.1,114.8L197.8,118.5L200.5,122.4L203.2,126.6L205.9,131L208.6,135.7L211.3,140.7L214,146L216.7,151.5L219.4,157.3L222.1,163.4L224.8,169.8L227.5,176.4L230.2,183.3L232.9,190.4L235.6,197.8" stroke-dasharray="5 4" stroke-opacity="0.8"/><circle cx="106" cy="146" r="4" fill="currentColor" stroke="none"/><circle cx="214" cy="146" r="4" fill="currentColor" stroke="none"/><path d="M160,92L160,200" stroke="#E0B400" stroke-width="2"/><circle cx="160" cy="92" r="6" fill="#E0B400" stroke="none"/><circle cx="160" cy="200" r="6" fill="#E0B400" stroke="none"/><text x="117" y="162" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="203" y="162" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3</text><text x="160" y="72" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">2 + i</text><text x="172" y="204" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">2 − i</text><text x="236" y="50" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none">x² − 4x + 5</text></svg>
<figcaption>Turn the parabola over at its lowest point. It cuts the axis one step left and one step right of 2; the roots lie one step up and one step down.</figcaption>
</figure>

The two roots of a real [[quadratic equation|quadratic-equation]] with a negative [[discriminant]] are always **conjugates**.

:::skeleton Worked example: puzzle 1 (3 marks)
*Two numbers add up to 10 and multiply to 40. Find them.*

They are the roots of $x^2-10x+40=0$ [1]

$D=100-160=-60{,}$ $\sqrt D=2i\sqrt{15}$ [1]

$$\boxed{x=5\pm i\sqrt{15}}$$ [1]

Check: the sum is 10, the product $25+15=40.$
:::

```ng-graph
id: graph-lift
title: Lift the parabola
x: x | -4 | 6
y: y (height) | -8 | 12
curve: (x − p)² + h | (x-p)^2+h
curve: turned over | h-(x-p)^2
slider: p | $p$ | -2 | 4 | 1 | 1
slider: h | height $h$ | -4 | 6 | 1 | 4
preset: two real roots | p=1, h=-4
preset: one double root | p=1, h=0
preset: two complex roots | p=1, h=4
note: Below the axis the roots are real. Above it they are $p\pm i\sqrt h{:}$ read $\sqrt h$ off the curve turned over.
```

<aside class="side-note"><b>Side note:</b> the present book names this aim in 4.1 but has no exercise on it any more. A school paper may still ask one, and other chapters use it.</aside>

```ng-explain
id: check-quad
prompt: Solve x² + 2x + 5 = 0 and check the product of the roots.
lines: 3
answer: D = 4 − 20 = −16, so x = −1 ± 2i. Product: 1 + 4 = 5, the constant term.
```

**In one breath:** If D is negative, take i out of the root: the two roots are conjugates.

## Turn and stretch (class work only)

*NCERT 4.5, the heading · not in the annual paper*

<figure class="fig" id="turnstretch">
<svg viewBox="0 0 330 226" role="img" aria-label="Angles add: z at 18 degrees, w at 63 degrees, zw at 82 degrees" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M70,204L70,22" stroke-width="1" stroke-opacity="0.13"/><path d="M96,204L96,22" stroke-width="1" stroke-opacity="0.13"/><path d="M122,204L122,22" stroke-width="1" stroke-opacity="0.13"/><path d="M148,204L148,22" stroke-width="1" stroke-opacity="0.13"/><path d="M174,204L174,22" stroke-width="1" stroke-opacity="0.13"/><path d="M200,204L200,22" stroke-width="1" stroke-opacity="0.13"/><path d="M226,204L226,22" stroke-width="1" stroke-opacity="0.13"/><path d="M252,204L252,22" stroke-width="1" stroke-opacity="0.13"/><path d="M278,204L278,22" stroke-width="1" stroke-opacity="0.13"/><path d="M70,204L278,204" stroke-width="1" stroke-opacity="0.13"/><path d="M70,178L278,178" stroke-width="1" stroke-opacity="0.13"/><path d="M70,152L278,152" stroke-width="1" stroke-opacity="0.13"/><path d="M70,126L278,126" stroke-width="1" stroke-opacity="0.13"/><path d="M70,100L278,100" stroke-width="1" stroke-opacity="0.13"/><path d="M70,74L278,74" stroke-width="1" stroke-opacity="0.13"/><path d="M70,48L278,48" stroke-width="1" stroke-opacity="0.13"/><path d="M70,22L278,22" stroke-width="1" stroke-opacity="0.13"/><path d="M70,204L291.5,204" stroke-opacity="0.55"/><path d="M286,201.6L291.5,204L286,206.4" stroke-opacity="0.55"/><path d="M96,204L96,8.5" stroke-opacity="0.55"/><path d="M93.6,14L96,8.5L98.4,14" stroke-opacity="0.55"/><text x="293.5" y="219" font-size="11" text-anchor="end" fill="currentColor" stroke="none">Re</text><text x="89" y="16.5" font-size="11" text-anchor="end" fill="currentColor" stroke="none">Im</text><path d="M96,204L174,178" class="u" stroke-width="3"/><path d="M166,177.2L174,178L168.1,183.4" class="u" stroke-width="3"/><path d="M96,204L122,152" class="u" stroke-width="3"/><path d="M115.8,157.1L122,152L121.7,160" class="u" stroke-width="3"/><path d="M96,204L122,22" stroke="#E0B400" stroke-width="3"/><path d="M117.7,28.8L122,22L124.2,29.7" stroke="#E0B400" stroke-width="3"/><path d="M140,203.2L139.9,201.7L139.8,200.2L139.7,198.6L139.5,197.1L139.2,195.6L138.9,194.1L138.5,192.6L138.1,191.1" stroke-width="1.3"/><path d="M130,203.4L129.7,199.8L129.1,196.2L128.1,192.8L126.7,189.4L125,186.2L122.9,183.3L120.6,180.5L117.9,178L115.1,175.8L112,174" stroke-width="1.3"/><path d="M200,202.2L199.2,191L197.2,180.1L194.1,169.3L189.8,159L184.4,149.2L178,140.1L170.7,131.7L162.5,124.1L153.6,117.4L144,111.7L133.8,107.1L123.2,103.6L112.3,101.3" stroke-width="1.3"/><path d="M117.9,105.5L112.3,101.3L119,99.5" stroke-width="1.3"/><text x="206" y="186" font-size="13" text-anchor="start" fill="currentColor" stroke="none">z   18°</text><text x="126" y="144" font-size="13" text-anchor="start" fill="currentColor" stroke="none">w   63°</text><text x="134" y="30" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">zw   82° = 18° + 63°</text><text x="134" y="48" font-size="11" text-anchor="start" fill="currentColor" stroke="none">(rounded)</text></svg>
<figcaption>zw = 1 + 7i. The two angles add up.</figcaption>
</figure>

Measure the angle $\theta$ of an arrow from the real axis and its length $r.$ Then $a=r\cos\theta{,}$ $b=r\sin\theta{,}$ and

$$z=r(\cos\theta+i\sin\theta)$$

is the **[[polar form|polar-form]]**. Multiply two such numbers and the sum formulas of Chapter 3 appear: **lengths multiply, angles add**. That is what multiplication does: turn and stretch.

$i$ has length 1 and angle 90°. So it only turns.

<aside class="side-note"><b>Side note:</b> an MRI scanner picks up a turning magnetic signal. It stores every reading as a complex number, because strength and direction belong together. The picture of the knee is worked out from a great many such numbers.</aside>

```ng-explain
id: check-polar
prompt: The number 1 + i has length √2 and angle 45°. Predict (1 + i)² by turning and stretching.
lines: 2
answer: Length √2 × √2 = 2, angle 90°: straight up, 2i. Multiplying out gives the same.
```

**In one breath:** To multiply, multiply the lengths and add the angles.

## The six questions, settled

1. **Sum 10, product 40.** They exist: $5\pm i\sqrt{15}.$ Cardano wrote them down in 1545.
2. **The power 2027.** Rest 3, so $-i.$
3. **√−4 × √−9.** −6. Take out $i$ first.
4. **3 + i or 1 + 2i.** Neither: there is no order. But 3 + i is further from 0.
5. **The quarter turn.** Times $i{:}$ the point (−1, 3).
6. **5 × 13.** Yes, $65=4^2+7^2{,}$ because the modulus of a product is the product of the moduli.

```ng-fill
id: say-fill
title: The question says … you write …
cols: The question says | You do
row: “in the form a + ib” | [[open brackets, −1 for i²]]
row: a fraction with i below | [[conjugate of the bottom]]
row: “find real x and y” | [[compare the two parts]]
row: a high power of i | [[divide the power by 4]]
row: x² + y² from x + iy | [[modulus squared, both sides]]
row: two roots of negatives | [[take out i first]]
row: “multiplicative inverse” | [[conjugate over modulus squared]]
```

**In one breath:** Add to walk, multiply to turn, conjugate to mirror, modulus to measure.
