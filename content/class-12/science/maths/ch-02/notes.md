# Ch 2 · Inverse Trigonometric Functions

"$\sin\dfrac\pi6=\dfrac12$" answers *what is the sine of this angle?* An [[inverse trigonometric function|inverse-trigonometric-function]] asks it the other way round. The trouble is that many angles have sine $\dfrac12$: $\dfrac\pi6$, $\dfrac{5\pi}{6}$, $\dfrac{13\pi}{6}$ and so on. So each function is given a **home**, one stretch of angles, and only the answer at home counts. One question runs through the whole chapter: ***which angle, at home, has this value?*** It is worth about 3 marks, and they are quick marks.

*Read beside the book:* [NCERT Mathematics Part I, Chapter 2](https://ncert.nic.in/textbook.php?lemh1=2-6). The line in italics under each heading says where the idea sits in the book.

:::tip You need from earlier
- **Trig ratios of $\dfrac\pi6,\dfrac\pi4,\dfrac\pi3$** (Class 10, Introduction to Trigonometry).
- **Radians, allied angles $\pi-\theta$, $2\pi-\theta$, and the formulas for $2\theta$ and $A+B$** (Class 11, Trigonometric Functions).
- **Graphs of $\sin x$, $\cos x$, $\tan x$** (Class 11, Trigonometric Functions).
- **One-one and onto functions** (Class 12, Ch 1).
:::

## Why a restricted branch is needed

*NCERT 2.1, 2.2 · Fig 2.1*

A function has an [[inverse|inverse-function]] only if it is [[one-one|one-one-function]] and [[onto|onto-function]]. $\sin x$ on the whole real line is not one-one, because it is [[periodic|periodic-function]]: it repeats every $2\pi$. Below, the dashed line at height $\dfrac12$ meets the curve again and again.

```ng-figure
id: ch02-sine-pieces
title: One curve, many pieces
svg:
<svg viewBox="0 0 334 144" role="img" aria-label="The sine curve cut into rising and falling pieces; the piece from minus pi by 2 to pi by 2 is gold" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4,62L330.2,62" stroke-width="1"/><path d="M125.8,8L125.8,116" stroke-width="1"/><path d="M8,20L10.6,20.2L13.2,20.9L15.9,22.1L18.5,23.6L21.1,25.6L23.7,28L26.3,30.8L28.9,33.9L31.6,37.3L34.2,41L36.8,44.9L39.4,49L42,53.3L44.7,57.6L47.3,62L49.9,66.4L52.5,70.7L55.1,75L57.7,79.1L60.4,83L63,86.7L65.6,90.1L68.2,93.2L70.8,96L73.4,98.4L76.1,100.4L78.7,101.9L81.3,103.1L83.9,103.8L86.5,104L89.2,103.8L91.8,103.1L94.4,101.9L97,100.4L99.6,98.4L102.2,96L104.9,93.2L107.5,90.1L110.1,86.7L112.7,83L115.3,79.1L118,75L120.6,70.7L123.2,66.4L125.8,62L128.4,57.6L131,53.3L133.7,49L136.3,44.9L138.9,41L141.5,37.3L144.1,33.9L146.8,30.8L149.4,28L152,25.6L154.6,23.6L157.2,22.1L159.8,20.9L162.5,20.2L165.1,20L167.7,20.2L170.3,20.9L172.9,22.1L175.6,23.6L178.2,25.6L180.8,28L183.4,30.8L186,33.9L188.6,37.3L191.3,41L193.9,44.9L196.5,49L199.1,53.3L201.7,57.6L204.3,62L207,66.4L209.6,70.7L212.2,75L214.8,79.1L217.4,83L220.1,86.7L222.7,90.1L225.3,93.2L227.9,96L230.5,98.4L233.1,100.4L235.8,101.9L238.4,103.1L241,103.8L243.6,104L246.2,103.8L248.9,103.1L251.5,101.9L254.1,100.4L256.7,98.4L259.3,96L261.9,93.2L264.6,90.1L267.2,86.7L269.8,83L272.4,79.1L275,75L277.7,70.7L280.3,66.4L282.9,62L285.5,57.6L288.1,53.3L290.7,49L293.4,44.9L296,41L298.6,37.3L301.2,33.9L303.8,30.8L306.5,28L309.1,25.6L311.7,23.6L314.3,22.1L316.9,20.9L319.5,20.2L322.2,20" class="u" stroke-width="1.6"/><path d="M86.5,104L89.2,103.8L91.8,103.1L94.4,101.9L97,100.4L99.6,98.4L102.2,96L104.9,93.2L107.5,90.1L110.1,86.7L112.7,83L115.3,79.1L118,75L120.6,70.7L123.2,66.4L125.8,62L128.4,57.6L131,53.3L133.7,49L136.3,44.9L138.9,41L141.5,37.3L144.1,33.9L146.8,30.8L149.4,28L152,25.6L154.6,23.6L157.2,22.1L159.8,20.9L162.5,20.2L165.1,20" stroke="#E0B400" stroke-width="4"/><path d="M6,41L330.2,41" stroke-width="1" stroke-dasharray="4 3"/><circle cx="34.2" cy="41" r="3.6" fill="currentColor" stroke="none"/><circle cx="138.9" cy="41" r="3.6" fill="currentColor" stroke="none"/><circle cx="191.3" cy="41" r="3.6" fill="currentColor" stroke="none"/><circle cx="296" cy="41" r="3.6" fill="currentColor" stroke="none"/><path d="M8,20L8,122" stroke-width="1" stroke-dasharray="4 3"/><text x="18" y="137" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">−3π/2</text><path d="M86.5,104L86.5,122" stroke-width="1" stroke-dasharray="4 3"/><text x="86.5" y="137" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">−π/2</text><path d="M165.1,20L165.1,122" stroke-width="1" stroke-dasharray="4 3"/><text x="165.1" y="137" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">π/2</text><path d="M243.6,104L243.6,122" stroke-width="1" stroke-dasharray="4 3"/><text x="243.6" y="137" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">3π/2</text><path d="M322.2,20L322.2,122" stroke-width="1" stroke-dasharray="4 3"/><text x="316.2" y="137" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">5π/2</text></svg>
caption: On each piece the sine takes every value from −1 to 1 exactly once. The gold piece is the one everybody agrees to use.
part: 116, 78 | Home | From −π/2 to π/2. It holds the acute angles, and zero.
part: 200, 84 | The next piece | From π/2 to 3π/2. It would also work, but it is not the chosen one.
part: 58, 80 | The piece before | From −3π/2 to −π/2: another possible branch.
```

So we cut $\sin x$ down to the [[interval]] $\left[-\dfrac\pi2,\dfrac\pi2\right]$. There the inverse exists, and it is written $\sin^{-1}x$. It takes $x$ from its [[domain]] $[-1,1]$, and its answers, its [[range]], lie in $\left[-\dfrac\pi2,\dfrac\pi2\right]$.

:::tip An angle, not a reciprocal
$\sin^{-1}x$ is an angle. It is not $(\sin x)^{-1}$, which means $\dfrac{1}{\sin x}$.
:::

```ng-video
id: video-arcsin
title: Inverse trig functions: arcsin | Trigonometry | Khan Academy
youtube: https://www.youtube.com/watch?v=JGU74wbZMLg
channel: Khan Academy
note: Watch why the answer has to be pinned to one piece of the circle. Then write on paper why $\sin^{-1}\dfrac12$ is $\dfrac\pi6$ and not $\dfrac{5\pi}{6}$.
```

```ng-explain
id: explain-why-restrict
prompt: In three lines, explain why $\sin x$ has no inverse on all of $\mathbb R$, and what cutting it down to $\left[-\dfrac\pi2,\dfrac\pi2\right]$ fixes.
lines: 3
```

**In one breath:** A trig function must be cut down to a piece where it is one-one before it can be inverted. $\sin^{-1}x$ is the one angle from $-\dfrac\pi2$ to $\dfrac\pi2$ whose sine is $x$.

## Other pieces, other branches

*NCERT 2.2, the paragraphs on branches*

Any piece on which $\sin x$ runs once from $-1$ to $1$ gives an inverse. Each choice is called a **branch**. The branch everybody uses is the **[[principal value branch|principal-branch]]**, and an answer from it is the **[[principal value|principal-value]]**. When no branch is named, the principal one is meant.

An exam question may name a different piece. Then ask the same question about the new home. On $\left[\dfrac\pi2,\dfrac{3\pi}2\right]$ the angle with sine $\dfrac12$ is $\dfrac{5\pi}{6}$.

For cosine the pieces are $[-\pi,0]$, $[0,\pi]$, $[\pi,2\pi]$ and so on. The home is $[0,\pi]$. The piece from $-\dfrac\pi2$ to $\dfrac\pi2$ would fail: there $\cos x$ goes up and comes down again.

```ng-fill
id: fill-other-branches
title: Same value, different home
cols: Angle with | in the piece | is
row: sine $\frac12$ | $\left[-\frac\pi2,\frac\pi2\right]$ | [[$\frac{\pi}{6}$]]
row: sine $\frac12$ | $\left[\frac{3\pi}2,\frac{5\pi}2\right]$ | [[$\frac{13\pi}{6}$]]
row: cosine $\frac12$ | $[0,\pi]$ | [[$\frac{\pi}{3}$]]
row: cosine $\frac12$ | $[\pi,2\pi]$ | [[$\frac{5\pi}{3}$]]
```

**In one breath:** Many pieces could serve; each gives a branch. The agreed one is the principal branch, unless the question names another.

## The graph is a mirror image

*NCERT 2.2, Remarks · Figs 2.1, 2.2*

If $(a,b)$ lies on $y=\sin x$ then $(b,a)$ lies on $y=\sin^{-1}x$. Swapping the two coordinates is [[reflection]] in the line $y=x$. So draw the home piece and mirror it.

<figure class="fig" id="ch02-arcsin-graph">
<svg viewBox="0 0 300 208" role="img" aria-label="Graph of y equals inverse sine of x, rising from minus 1, minus pi by 2 to 1, pi by 2, as the mirror image of the sine branch in the line y equals x" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M40,104L268,104" stroke-width="1"/><path d="M150,8L150,200" stroke-width="1"/><path d="M60.4,193.6L227.3,26.7" stroke-width="1" stroke-dasharray="4 3"/><path d="M62,160L66.4,159.8L70.8,159.3L75.2,158.5L79.6,157.3L84,155.7L88.4,153.9L92.8,151.7L97.2,149.3L101.6,146.6L106,143.6L110.4,140.4L114.8,136.9L119.2,133.3L123.6,129.4L128,125.4L132.4,121.3L136.8,117.1L141.2,112.8L145.6,108.4L150,104L154.4,99.6L158.8,95.2L163.2,90.9L167.6,86.7L172,82.6L176.4,78.6L180.8,74.7L185.2,71.1L189.6,67.6L194,64.4L198.4,61.4L202.8,58.7L207.2,56.3L211.6,54.1L216,52.3L220.4,50.7L224.8,49.5L229.2,48.7L233.6,48.2L238,48" stroke-width="1.6"/><path d="M94,192L94.1,188.4L94.4,184.9L95,181.4L95.8,177.9L96.7,174.4L97.9,170.9L99.3,167.3L100.9,163.8L102.7,160.3L104.7,156.8L106.9,153.3L109.2,149.7L111.7,146.2L114.3,142.7L117.1,139.2L120,135.7L123,132.1L126.2,128.6L129.4,125.1L132.7,121.6L136.1,118.1L139.5,114.6L143,111L146.5,107.5L150,104L153.5,100.5L157,97L160.5,93.4L163.9,89.9L167.3,86.4L170.6,82.9L173.8,79.4L177,75.9L180,72.3L182.9,68.8L185.7,65.3L188.3,61.8L190.8,58.3L193.1,54.7L195.3,51.2L197.3,47.7L199.1,44.2L200.7,40.7L202.1,37.1L203.3,33.6L204.2,30.1L205,26.6L205.6,23.1L205.9,19.6L206,16" class="u" stroke-width="3"/><path d="M206,104L206,16" stroke-width="1" stroke-dasharray="4 3"/><path d="M150,16L206,16" stroke-width="1" stroke-dasharray="4 3"/><path d="M94,104L94,192" stroke-width="1" stroke-dasharray="4 3"/><path d="M150,192L94,192" stroke-width="1" stroke-dasharray="4 3"/><circle cx="206" cy="16" r="4.4" fill="#E0B400" stroke="none"/><circle cx="94" cy="192" r="4.4" fill="#E0B400" stroke="none"/><text x="208" y="120" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">1</text><text x="92" y="96" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">−1</text><text x="144" y="20" text-anchor="end" font-size="13" fill="currentColor" stroke="none">π/2</text><text x="156" y="197" text-anchor="start" font-size="13" fill="currentColor" stroke="none">−π/2</text><text x="210.5" y="14" text-anchor="start" font-size="14" fill="currentColor" stroke="none">y = sin⁻¹x</text><text x="245" y="61" text-anchor="start" font-size="13" fill="currentColor" stroke="none">y = sin x</text><text x="232.3" y="32.7" text-anchor="start" font-size="12" fill="currentColor" stroke="none">y = x</text><text x="268" y="119" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">x</text><text x="158" y="14" text-anchor="start" font-size="13" fill="currentColor" stroke="none">y</text></svg>
<figcaption>y = sin⁻¹x: domain [−1, 1], range [−π/2, π/2]. It rises, and it passes through the origin.</figcaption>
</figure>

```ng-draw
id: draw-arcsin-graph
title: Sketch the graph of sin⁻¹x
svg: ref: notes#ch02-arcsin-graph
time: 3
```

<figure class="fig" id="ch02-arccos-graph">
<svg viewBox="0 0 306 232" role="img" aria-label="Graph of y equals inverse cosine of x, falling from minus 1, pi through 0, pi by 2 to 1, 0" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M30,168L284,168" stroke-width="1"/><path d="M110,6L110,226" stroke-width="1"/><path d="M59.6,218.4L258.8,19.2" stroke-width="1" stroke-dasharray="4 3"/><path d="M110,120L113.8,120.1L117.5,120.6L121.3,121.3L125.1,122.3L128.8,123.7L132.6,125.2L136.4,127.1L140.2,129.2L143.9,131.5L147.7,134.1L151.5,136.8L155.2,139.8L159,142.9L162.8,146.2L166.5,149.6L170.3,153.2L174.1,156.8L177.9,160.5L181.6,164.2L185.4,168L189.2,171.8L192.9,175.5L196.7,179.2L200.5,182.8L204.2,186.4L208,189.8L211.8,193.1L215.6,196.2L219.3,199.2L223.1,201.9L226.9,204.5L230.6,206.8L234.4,208.9L238.2,210.8L241.9,212.3L245.7,213.7L249.5,214.7L253.3,215.4L257,215.9L260.8,216" stroke-width="1.6"/><path d="M158,168L157.9,165L157.6,162L157.1,159L156.5,155.9L155.7,152.9L154.6,149.9L153.4,146.9L152.1,143.9L150.5,140.9L148.8,137.8L147,134.8L145,131.8L142.9,128.8L140.6,125.8L138.2,122.8L135.7,119.7L133.1,116.7L130.4,113.7L127.7,110.7L124.8,107.7L121.9,104.7L119,101.6L116,98.6L113,95.6L110,92.6L107,89.6L104,86.6L101,83.6L98.1,80.5L95.2,77.5L92.3,74.5L89.6,71.5L86.9,68.5L84.3,65.5L81.8,62.4L79.4,59.4L77.1,56.4L75,53.4L73,50.4L71.2,47.4L69.5,44.3L67.9,41.3L66.6,38.3L65.4,35.3L64.3,32.3L63.5,29.3L62.9,26.3L62.4,23.2L62.1,20.2L62,17.2" class="u" stroke-width="3"/><path d="M62,168L62,17.2" stroke-width="1" stroke-dasharray="4 3"/><path d="M110,17.2L62,17.2" stroke-width="1" stroke-dasharray="4 3"/><circle cx="62" cy="17.2" r="4.4" fill="#E0B400" stroke="none"/><circle cx="110" cy="92.6" r="4.4" fill="#E0B400" stroke="none"/><circle cx="158" cy="168" r="4.4" fill="#E0B400" stroke="none"/><text x="161" y="184" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">1</text><text x="62" y="184" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">−1</text><text x="118" y="22.2" text-anchor="start" font-size="13" fill="currentColor" stroke="none">π</text><text x="119" y="89.6" text-anchor="start" font-size="13" fill="currentColor" stroke="none">π/2</text><text x="54" y="45.6" text-anchor="end" font-size="13" fill="currentColor" stroke="none"></text><text x="130.2" y="45.6" text-anchor="start" font-size="14" fill="currentColor" stroke="none">y = cos⁻¹x</text><text x="194" y="222" text-anchor="end" font-size="13" fill="currentColor" stroke="none">y = cos x</text><text x="256.8" y="43.2" text-anchor="start" font-size="12" fill="currentColor" stroke="none">y = x</text><text x="284" y="183" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">x</text><text x="100" y="14" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">y</text></svg>
<figcaption>y = cos⁻¹x: domain [−1, 1], range [0, π]. It falls all the way, and it never goes below the x-axis.</figcaption>
</figure>

```ng-draw
id: draw-arccos-graph
title: Sketch the graph of cos⁻¹x
svg: ref: notes#ch02-arccos-graph
time: 3
```

Three points fix each sketch. For $\cos^{-1}x$ they are $(-1,\pi)$, $\left(0,\dfrac\pi2\right)$ and $(1,0)$. Mark them first, then join them.

```ng-video
id: video-arcsin-arccos-graphs
title: Graphs of arccos and arcsin | Precalculus | Khan Academy
youtube: https://www.youtube.com/watch?v=UinjqPjVrWU
channel: Khan Academy
note: Watch how each graph is the mirror image of one branch. Then sketch $y=\sin^{-1}x$ and $y=\cos^{-1}x$ on one pair of axes on paper and mark the four end points.
```

```ng-fill
id: fill-swap-points
title: Swap the coordinates
cols: Point on the direct graph | Point on the inverse graph
row: $\left(\frac\pi6,\frac12\right)$ on sine | [[$\left(\frac12,\frac\pi6\right)$]]
row: $\left(\frac{2\pi}3,-\frac12\right)$ on cosine | [[$\left(-\frac12,\frac{2\pi}3\right)$]]
row: $\left(\frac{5\pi}6,\frac12\right)$ on sine | [[none: not on the home piece]]
```

**In one breath:** Mirror the home piece in $y=x$. The sine inverse rises through the origin; the cosine inverse falls from height $\pi$ to 0.

## The six principal branches

*NCERT 2.2, the table · Summary*

Each function has its own home. Know them exactly, with the end points that are left out.

| Function | Domain | Range (principal branch) |
|---|---|---|
| $\sin^{-1}x$ | $[-1,1]$ | $\left[-\dfrac\pi2,\dfrac\pi2\right]$ |
| $\cos^{-1}x$ | $[-1,1]$ | $[0,\pi]$ |
| $\tan^{-1}x$ | $\mathbb{R}$ | $\left(-\dfrac\pi2,\dfrac\pi2\right)$ |
| $\cot^{-1}x$ | $\mathbb{R}$ | $(0,\pi)$ |
| $\sec^{-1}x$ | $\mathbb{R}-(-1,1)$ | $[0,\pi]-\left\{\dfrac\pi2\right\}$ |
| $\operatorname{cosec}^{-1}x$ | $\mathbb{R}-(-1,1)$ | $\left[-\dfrac\pi2,\dfrac\pi2\right]-\{0\}$ |

There are really only two homes.

```ng-figure
id: ch02-two-homes
title: Two homes for six functions
svg:
<svg viewBox="0 0 340 180" role="img" aria-label="Two unit circles: the right half is the home of inverse sin, tan and cosec; the upper half is the home of inverse cos, cot and sec" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="88" cy="80" r="50" stroke-width="1"/><path d="M88,80L88,130L94.5,129.6L100.9,128.3L107.1,126.2L113,123.3L118.4,119.7L123.4,115.4L127.7,110.4L131.3,105L134.2,99.1L136.3,92.9L137.6,86.5L138,80L137.6,73.5L136.3,67.1L134.2,60.9L131.3,55L127.7,49.6L123.4,44.6L118.4,40.3L113,36.7L107.1,33.8L100.9,31.7L94.5,30.4L88,30L88,80" fill="#E0B400" fill-opacity="0.22" stroke="none"/><path d="M88,130L94.5,129.6L100.9,128.3L107.1,126.2L113,123.3L118.4,119.7L123.4,115.4L127.7,110.4L131.3,105L134.2,99.1L136.3,92.9L137.6,86.5L138,80L137.6,73.5L136.3,67.1L134.2,60.9L131.3,55L127.7,49.6L123.4,44.6L118.4,40.3L113,36.7L107.1,33.8L100.9,31.7L94.5,30.4L88,30" stroke="#E0B400" stroke-width="3"/><path d="M28,80L148,80" stroke-width="1"/><path d="M88,20L88,140" stroke-width="1"/><text x="98" y="16" text-anchor="start" font-size="13" fill="currentColor" stroke="none">π/2</text><text x="98" y="146" text-anchor="start" font-size="13" fill="currentColor" stroke="none">−π/2</text><text x="145" y="74" text-anchor="start" font-size="13" fill="currentColor" stroke="none">0</text><text x="88" y="172" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">sin⁻¹ tan⁻¹ cosec⁻¹</text><circle cx="252" cy="80" r="50" stroke-width="1"/><path d="M252,80L302,80L301.6,73.5L300.3,67.1L298.2,60.9L295.3,55L291.7,49.6L287.4,44.6L282.4,40.3L277,36.7L271.1,33.8L264.9,31.7L258.5,30.4L252,30L245.5,30.4L239.1,31.7L232.9,33.8L227,36.7L221.6,40.3L216.6,44.6L212.3,49.6L208.7,55L205.8,60.9L203.7,67.1L202.4,73.5L202,80L252,80" fill="#E0B400" fill-opacity="0.22" stroke="none"/><path d="M302,80L301.6,73.5L300.3,67.1L298.2,60.9L295.3,55L291.7,49.6L287.4,44.6L282.4,40.3L277,36.7L271.1,33.8L264.9,31.7L258.5,30.4L252,30L245.5,30.4L239.1,31.7L232.9,33.8L227,36.7L221.6,40.3L216.6,44.6L212.3,49.6L208.7,55L205.8,60.9L203.7,67.1L202.4,73.5L202,80" stroke="#E0B400" stroke-width="3"/><path d="M192,80L312,80" stroke-width="1"/><path d="M252,20L252,140" stroke-width="1"/><text x="262" y="16" text-anchor="start" font-size="13" fill="currentColor" stroke="none">π/2</text><text x="309" y="74" text-anchor="start" font-size="13" fill="currentColor" stroke="none">0</text><text x="195" y="74" text-anchor="end" font-size="13" fill="currentColor" stroke="none">π</text><text x="252" y="172" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">cos⁻¹ cot⁻¹ sec⁻¹</text></svg>
caption: Both homes contain the first quadrant. They differ in where the negative inputs go.
part: 106, 60 | First quadrant | Positive input: all six functions answer here.
part: 106, 100 | Fourth quadrant | Negative input for sine, tangent, cosecant: a negative angle.
part: 234, 60 | Second quadrant | Negative input for cosine, cotangent, secant: an obtuse angle.
```

- $\sin^{-1}$, $\tan^{-1}$, $\operatorname{cosec}^{-1}$ use the **right half** of the circle ([[quadrants|quadrant]] I and IV). They *can* be negative.
- $\cos^{-1}$, $\cot^{-1}$, $\sec^{-1}$ use the **upper half** (quadrants I and II). They are *never* negative.

The gaps have reasons. $\tan\dfrac\pi2$, $\sec\dfrac\pi2$, $\cot0$ and $\operatorname{cosec}0$ do not exist, so no input can lead there.

```ng-fill
id: fill-principal-branches
title: Domains and principal branches
cols: Function | Domain | Principal value branch
row: $\sin^{-1}x$ | $[-1,1]$ | [[$\left[-\dfrac\pi2,\dfrac\pi2\right]$]]
row: $\cos^{-1}x$ | $[-1,1]$ | [[$[0,\pi]$]]
row: $\tan^{-1}x$ | [[$\mathbb R$]] | [[$\left(-\dfrac\pi2,\dfrac\pi2\right)$]]
row: $\cot^{-1}x$ | $\mathbb R$ | [[$(0,\pi)$]]
row: $\sec^{-1}x$ | [[$\mathbb R-(-1,1)$]] | [[$[0,\pi]-\left\{\dfrac\pi2\right\}$]]
row: $\operatorname{cosec}^{-1}x$ | $\mathbb R-(-1,1)$ | [[$\left[-\dfrac\pi2,\dfrac\pi2\right]-\{0\}$]]
```

**In one breath:** sin, tan, cosec: right half of the circle. cos, cot, sec: upper half. An angle is left out where the direct function does not exist.

## The other four graphs

*NCERT Figs 2.3 to 2.6*

$\tan^{-1}x$ and $\cot^{-1}x$ accept every [[real number|real-number]], but their answers never reach the ends of the home. The dashed lines are [[asymptotes|asymptote]].

<figure class="fig" id="ch02-arctan-arccot">
<svg viewBox="0 0 330 206" role="img" aria-label="Graphs of inverse tan, between minus pi by 2 and pi by 2, and inverse cot, between 0 and pi, crossing at x equals 1" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20,130L312,130" stroke-width="1"/><path d="M165,4L165,200" stroke-width="1"/><path d="M20,16.9L312,16.9" stroke-width="1" stroke-dasharray="4 3"/><path d="M20,73.5L312,73.5" stroke-width="1" stroke-dasharray="4 3"/><path d="M20,186.5L312,186.5" stroke-width="1" stroke-dasharray="4 3"/><path d="M21.9,179.8L26,179.6L30.1,179.4L34.2,179.2L38.3,179L42.3,178.7L46.4,178.5L50.5,178.2L54.6,177.9L58.7,177.6L62.8,177.3L66.9,176.9L71,176.5L75.1,176.1L79.1,175.6L83.2,175.1L87.3,174.5L91.4,173.9L95.5,173.2L99.6,172.5L103.7,171.6L107.8,170.7L111.8,169.6L115.9,168.4L120,167.1L124.1,165.5L128.2,163.8L132.3,161.7L136.4,159.3L140.5,156.6L144.6,153.3L148.6,149.6L152.7,145.4L156.8,140.6L160.9,135.4L165,130L169.1,124.6L173.2,119.4L177.3,114.6L181.4,110.4L185.4,106.7L189.5,103.4L193.6,100.7L197.7,98.3L201.8,96.2L205.9,94.5L210,92.9L214.1,91.6L218.2,90.4L222.2,89.3L226.3,88.4L230.4,87.5L234.5,86.8L238.6,86.1L242.7,85.5L246.8,84.9L250.9,84.4L254.9,83.9L259,83.5L263.1,83.1L267.2,82.7L271.3,82.4L275.4,82.1L279.5,81.8L283.6,81.5L287.7,81.3L291.7,81L295.8,80.8L299.9,80.6L304,80.4L308.1,80.2" class="u" stroke-width="3"/><path d="M21.9,23.6L26,23.8L30.1,24L34.2,24.2L38.3,24.5L42.3,24.7L46.4,25L50.5,25.2L54.6,25.5L58.7,25.9L62.8,26.2L66.9,26.6L71,27L75.1,27.4L79.1,27.9L83.2,28.4L87.3,28.9L91.4,29.6L95.5,30.2L99.6,31L103.7,31.8L107.8,32.8L111.8,33.8L115.9,35L120,36.4L124.1,37.9L128.2,39.7L132.3,41.7L136.4,44.1L140.5,46.9L144.6,50.1L148.6,53.8L152.7,58.1L156.8,62.9L160.9,68L165,73.5L169.1,78.9L173.2,84L177.3,88.8L181.4,93.1L185.4,96.8L189.5,100L193.6,102.8L197.7,105.2L201.8,107.2L205.9,109L210,110.5L214.1,111.9L218.2,113.1L222.2,114.1L226.3,115.1L230.4,115.9L234.5,116.7L238.6,117.3L242.7,118L246.8,118.5L250.9,119L254.9,119.5L259,119.9L263.1,120.3L267.2,120.7L271.3,121L275.4,121.4L279.5,121.7L283.6,121.9L287.7,122.2L291.7,122.4L295.8,122.7L299.9,122.9L304,123.1L308.1,123.3" stroke-width="2"/><circle cx="192" cy="101.7" r="4.4" fill="#E0B400" stroke="none"/><text x="171" y="11.9" text-anchor="start" font-size="13" fill="currentColor" stroke="none">π</text><text x="171" y="67.5" text-anchor="start" font-size="13" fill="currentColor" stroke="none">π/2</text><text x="171" y="202.5" text-anchor="start" font-size="13" fill="currentColor" stroke="none">−π/2</text><text x="312" y="96.9" text-anchor="end" font-size="14" fill="currentColor" stroke="none">tan⁻¹x</text><text x="312" y="148" text-anchor="end" font-size="13" fill="currentColor" stroke="none"></text><text x="20" y="41.8" text-anchor="start" font-size="14" fill="currentColor" stroke="none">cot⁻¹x</text><text x="312" y="146" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">x</text></svg>
<figcaption>tan⁻¹x (thick) climbs from −π/2 towards π/2. cot⁻¹x falls from π towards 0. They meet at (1, π/4).</figcaption>
</figure>

$\sec x$ and $\operatorname{cosec}x$ are never between $-1$ and $1$. So their inverses have nothing above that stretch of the axis.

<figure class="fig" id="ch02-arcsec-arccosec">
<svg viewBox="0 0 342 184" role="img" aria-label="Graphs of inverse sec and inverse cosec, each in two pieces, with nothing drawn between minus 1 and 1" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="66.5" y="12" width="35" height="142" fill="#E0B400" fill-opacity="0.16" stroke="none"/><path d="M8.8,140L159.2,140" stroke-width="1"/><path d="M84,12L84,154" stroke-width="1"/><path d="M8.8,83.5L159.2,83.5" stroke-width="1" stroke-dasharray="4 3"/><path d="M101.5,140L101.5,137.7L101.6,135.4L101.8,133.1L102.1,130.9L102.4,128.7L102.8,126.5L103.3,124.5L103.8,122.4L104.4,120.5L105.1,118.6L105.9,116.9L106.7,115.1L107.6,113.5L108.6,112L109.6,110.5L110.7,109.1L111.9,107.8L113.2,106.6L114.5,105.4L115.9,104.3L117.4,103.3L119,102.3L120.6,101.4L122.3,100.5L124.1,99.7L125.9,99L127.8,98.2L129.8,97.6L131.9,96.9L134,96.3L136.2,95.8L138.5,95.2L140.8,94.7L143.2,94.3L145.7,93.8L148.3,93.4L150.9,93L153.6,92.6L156.4,92.2L159.2,91.9" class="u" stroke-width="3"/><path d="M66.5,26.9L66.5,29.2L66.4,31.5L66.2,33.8L65.9,36L65.6,38.2L65.2,40.4L64.7,42.4L64.2,44.5L63.6,46.4L62.9,48.3L62.1,50.1L61.3,51.8L60.4,53.4L59.4,54.9L58.4,56.4L57.3,57.8L56.1,59.1L54.8,60.3L53.5,61.5L52.1,62.6L50.6,63.6L49,64.6L47.4,65.5L45.7,66.4L43.9,67.2L42.1,67.9L40.2,68.7L38.2,69.3L36.1,70L34,70.6L31.8,71.1L29.5,71.7L27.2,72.2L24.8,72.7L22.3,73.1L19.7,73.5L17.1,73.9L14.4,74.3L11.6,74.7L8.8,75" class="u" stroke-width="3"/><circle cx="101.5" cy="140" r="4.4" fill="#E0B400" stroke="none"/><circle cx="66.5" cy="26.9" r="4.4" fill="#E0B400" stroke="none"/><text x="112" y="151.9" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">1</text><text x="56" y="151.9" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">−1</text><text x="86.6" y="26.2" text-anchor="start" font-size="13" fill="currentColor" stroke="none">π</text><text x="63" y="78.4" text-anchor="end" font-size="13" fill="currentColor" stroke="none">π/2</text><text x="84" y="176" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">sec⁻¹x</text><rect x="240.5" y="12" width="35" height="142" fill="#E0B400" fill-opacity="0.16" stroke="none"/><path d="M182.8,83L333.2,83" stroke-width="1"/><path d="M258,12L258,154" stroke-width="1"/><path d="M275.5,26.5L275.5,28.8L275.6,31.1L275.8,33.3L276.1,35.6L276.4,37.8L276.8,39.9L277.3,42L277.8,44L278.4,46L279.1,47.8L279.9,49.6L280.7,51.3L281.6,52.9L282.6,54.5L283.6,55.9L284.7,57.3L285.9,58.6L287.2,59.9L288.5,61L289.9,62.1L291.4,63.2L293,64.1L294.6,65L296.3,65.9L298.1,66.7L299.9,67.5L301.8,68.2L303.8,68.9L305.9,69.5L308,70.1L310.2,70.7L312.5,71.2L314.8,71.7L317.2,72.2L319.7,72.6L322.3,73.1L324.9,73.5L327.6,73.9L330.4,74.2L333.2,74.6" class="u" stroke-width="3"/><path d="M240.5,139.5L240.5,137.2L240.4,134.9L240.2,132.7L239.9,130.4L239.6,128.2L239.2,126.1L238.7,124L238.2,122L237.6,120L236.9,118.2L236.1,116.4L235.3,114.7L234.4,113.1L233.4,111.5L232.4,110.1L231.3,108.7L230.1,107.4L228.8,106.1L227.5,105L226.1,103.9L224.6,102.8L223,101.9L221.4,101L219.7,100.1L217.9,99.3L216.1,98.5L214.2,97.8L212.2,97.1L210.1,96.5L208,95.9L205.8,95.3L203.5,94.8L201.2,94.3L198.8,93.8L196.3,93.4L193.7,92.9L191.1,92.5L188.4,92.1L185.6,91.8L182.8,91.4" class="u" stroke-width="3"/><circle cx="275.5" cy="26.5" r="4.4" fill="#E0B400" stroke="none"/><circle cx="240.5" cy="139.5" r="4.4" fill="#E0B400" stroke="none"/><text x="286" y="97.4" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">1</text><text x="228.2" y="77.2" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">−1</text><text x="281.6" y="27.2" text-anchor="start" font-size="13" fill="currentColor" stroke="none">π/2</text><text x="234.4" y="143.1" text-anchor="end" font-size="13" fill="currentColor" stroke="none">−π/2</text><text x="258" y="176" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">cosec⁻¹x</text></svg>
<figcaption>The tinted strip is empty: no angle has a secant or cosecant between −1 and 1. Left, dashed: y = π/2, never reached.</figcaption>
</figure>

```ng-video
id: video-arctan
title: Inverse trig functions: arctan | Trigonometry | Khan Academy
youtube: https://www.youtube.com/watch?v=Idxeo49szW0
channel: Khan Academy
note: Watch why the two ends are left out. Then sketch $y=\tan^{-1}x$ on paper with both dashed lines and write its range beside it.
```

```ng-fill
id: fill-name-the-graph
title: Say what each graph does, then look
cols: Function | What you see
row: $\tan^{-1}x$ | [[rises for ever, between two dashed lines]]
row: $\cot^{-1}x$ | [[falls for ever, always above the axis]]
row: $\sec^{-1}x$, $x\ge1$ | [[starts at $(1,0)$ and rises]]
row: $\operatorname{cosec}^{-1}x$, $x\ge1$ | [[starts at $\left(1,\frac\pi2\right)$ and falls]]
```

**In one breath:** tan and cot inverses: all $x$, open ends. sec and cosec inverses: two pieces, with an empty strip from $-1$ to $1$.

## Finding principal values

*NCERT Example 1 · Exercise 2.1, Q 2, 3, 7, 8*

For a positive input the principal value is the familiar first-quadrant angle, in [[radians|radian]]. Read the symbol aloud as a question: "$\cos^{-1}\dfrac12$: which angle at home has cosine $\dfrac12$?"

```ng-steps
id: steps-principal-value
title: Finding a principal value
step: Let the expression be $y$, for example $y=\cos^{-1}\left(-\dfrac12\right)$.
step: Rewrite it as a trigonometric equation: $\cos y=-\dfrac12$.
step: Write the principal branch of that function: for $\cos^{-1}$ it is $[0,\pi]$.
step: Pick the one angle in the branch: $\cos\dfrac{2\pi}{3}=-\dfrac12$ and $\dfrac{2\pi}{3}\in[0,\pi]$.
step: State the answer: the principal value is $\dfrac{2\pi}{3}$.
```

For $\sec^{-1}$, $\operatorname{cosec}^{-1}$ and $\cot^{-1}$, turn the number over and use the [[reciprocal]] function. $\sec y=\sqrt2$ says $\cos y=\dfrac1{\sqrt2}$, and that angle is $\dfrac\pi4$, already at home.

```ng-fill
id: fill-positive-values
title: First-quadrant values
cols: Expression | Turn over if needed | Value
row: $\sin^{-1}\frac{\sqrt3}2$ | $\sin y=\frac{\sqrt3}2$ | [[$\frac\pi3$]]
row: $\sec^{-1}2$ | [[$\cos y=\frac12$]] | [[$\frac\pi3$]]
row: $\operatorname{cosec}^{-1}\sqrt2$ | [[$\sin y=\frac1{\sqrt2}$]] | [[$\frac\pi4$]]
row: $\cot^{-1}\sqrt3$ | [[$\tan y=\frac1{\sqrt3}$]] | [[$\frac\pi6$]]
```

**In one breath:** Call it $y$, write the direct equation, name the home, pick the one angle in it. Answer in radians.

## A minus sign inside

*NCERT Example 2 · Exercise 2.1, Q 1, 4–6, 9–12, 14*

What does a negative input do? Look at the two homes again.

```ng-figure
id: ch02-minus-rule
title: Where a negative input lands
svg:
<svg viewBox="0 0 334 178" role="img" aria-label="Left: angles alpha and minus alpha have opposite sines. Right: angles alpha and pi minus alpha have opposite cosines" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="84" cy="82" r="54" stroke-width="1"/><path d="M18,82L150,82" stroke-width="1"/><path d="M84,16L84,148" stroke-width="1"/><path d="M84,82L128.2,51" class="u" stroke-width="2.4"/><path d="M84,82L128.2,113" stroke="#E0B400" stroke-width="3"/><path d="M108,82L108,81.4L108,80.8L107.9,80.2L107.9,79.6L107.8,79L107.7,78.3L107.6,77.7L107.5,77.1L107.4,76.6L107.2,76L107.1,75.4L106.9,74.8L106.7,74.2L106.5,73.6L106.3,73.1L106,72.5L105.8,71.9L105.5,71.4L105.2,70.8L105,70.3L104.7,69.8L104.3,69.3L104,68.7L103.7,68.2" /><path d="M103.7,95.8L104,95.3L104.3,94.7L104.7,94.2L105,93.7L105.2,93.2L105.5,92.6L105.8,92.1L106,91.5L106.3,90.9L106.5,90.4L106.7,89.8L106.9,89.2L107.1,88.6L107.2,88L107.4,87.4L107.5,86.9L107.6,86.3L107.7,85.7L107.8,85L107.9,84.4L107.9,83.8L108,83.2L108,82.6L108,82" /><path d="M128.2,51L128.2,113" stroke-width="1" stroke-dasharray="4 3"/><circle cx="128.2" cy="51" r="3.6" fill="currentColor" stroke="none"/><circle cx="128.2" cy="113" r="4.4" fill="#E0B400" stroke="none"/><text x="136.2" y="53" text-anchor="start" font-size="15" fill="currentColor" stroke="none">α</text><text x="135.2" y="121" text-anchor="start" font-size="15" fill="currentColor" stroke="none">−α</text><text x="84" y="170" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">sine: heights x, −x</text><circle cx="250" cy="82" r="54" stroke-width="1"/><path d="M184,82L316,82" stroke-width="1"/><path d="M250,16L250,148" stroke-width="1"/><path d="M250,82L284.7,40.6" class="u" stroke-width="2.4"/><path d="M250,82L215.3,40.6" stroke="#E0B400" stroke-width="3"/><path d="M270,82L270,81.3L269.9,80.5L269.9,79.8L269.8,79.1L269.7,78.4L269.5,77.7L269.4,77L269.2,76.3L268.9,75.6L268.7,74.9L268.4,74.2L268.1,73.5L267.8,72.9L267.5,72.3L267.1,71.6L266.7,71L266.3,70.4L265.9,69.8L265.4,69.3L264.9,68.7L264.4,68.2L263.9,67.7L263.4,67.2L262.9,66.7" /><path d="M278,82L277.9,79.4L277.5,76.7L276.9,74.2L276,71.7L274.9,69.3L273.6,67L272.1,64.8L270.4,62.8L268.5,60.9L266.4,59.3L264.2,57.9L261.8,56.6L259.4,55.6L256.9,54.9L254.3,54.3L251.6,54L249,54L246.3,54.2L243.7,54.7L241.2,55.4L238.7,56.4L236.4,57.6L234.1,58.9L232,60.6" stroke="#E0B400"/><path d="M284.7,40.6L284.7,82" stroke-width="1" stroke-dasharray="4 3"/><path d="M215.3,40.6L215.3,82" stroke-width="1" stroke-dasharray="4 3"/><circle cx="284.7" cy="40.6" r="3.6" fill="currentColor" stroke="none"/><circle cx="215.3" cy="40.6" r="4.4" fill="#E0B400" stroke="none"/><text x="291.7" y="37.6" text-anchor="start" font-size="15" fill="currentColor" stroke="none">α</text><text x="208.3" y="37.6" text-anchor="end" font-size="15" fill="currentColor" stroke="none">π − α</text><text x="286.7" y="98" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">x</text><text x="213.3" y="98" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">−x</text><text x="250" y="170" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">cosine: across x, −x</text></svg>
caption: Opposite heights belong to α and −α. Opposite distances across belong to α and π − α.
part: 102, 46 | Sine home | Sine x is the angle α.
part: 102, 118 | Minus comes out | Sine −x is the angle −α, still in the right half.
part: 212, 71 | Pi minus | Cosine −x is the angle π − α, still in the upper half.
```

:::formula Negative arguments
$\sin^{-1}(-x)=-\sin^{-1}x$<br>
$\tan^{-1}(-x)=-\tan^{-1}x$<br>
$\operatorname{cosec}^{-1}(-x)=-\operatorname{cosec}^{-1}x$<br>
$\cos^{-1}(-x)=\pi-\cos^{-1}x$<br>
$\cot^{-1}(-x)=\pi-\cot^{-1}x$<br>
$\sec^{-1}(-x)=\pi-\sec^{-1}x$
:::

```ng-derive
id: derive-arccos-negative
title: Prove the rule for cos⁻¹(−x)
prompt: Prove that $\cos^{-1}(-x)=\pi-\cos^{-1}x$ for every $x$ from $-1$ to $1$.
time: 4
check: Let $\cos^{-1}x=\theta$, so $\cos\theta=x$ and $\theta\in[0,\pi]$ | 1
check: $\cos(\pi-\theta)=-\cos\theta=-x$ | 1
check: $\pi-\theta$ also lies in $[0,\pi]$, so $\cos^{-1}(-x)=\pi-\theta=\pi-\cos^{-1}x$ | 1
```

```ng-mnemonic
id: minus-sign-out-or-pi
title: What happens to a minus sign inside
trick: **sin, tan, cosec** throw the minus **out**; **cos, cot, sec** turn it into **π −**
meaning: $\sin^{-1}(-x)=-\sin^{-1}x$, and the same for $\tan^{-1}$ and $\operatorname{cosec}^{-1}$: their branch is centred on 0.
meaning: $\cos^{-1}(-x)=\pi-\cos^{-1}x$, and the same for $\cot^{-1}$ and $\sec^{-1}$: their branch runs from 0 to $\pi$.
prompt: Which inverse functions give π − (…) for a negative input?
```

:::skeleton Worked example: a sum of three (2 marks)
*Find the value of $\tan^{-1}(-1)+\cos^{-1}\left(-\dfrac{\sqrt3}2\right)+\sin^{-1}\dfrac{\sqrt3}2$.*

$\tan^{-1}(-1)=-\dfrac\pi4$ [½]

$\cos^{-1}\left(-\dfrac{\sqrt3}2\right)=\pi-\dfrac\pi6=\dfrac{5\pi}{6}$ [½]

$\sin^{-1}\dfrac{\sqrt3}2=\dfrac\pi3$ [½]

Sum $=-\dfrac\pi4+\dfrac{5\pi}{6}+\dfrac\pi3=\boxed{\dfrac{11\pi}{12}}$ [½]
:::

:::tip $\cos^{-1}$ of a negative number
$\cos^{-1}\left(-\dfrac12\right)$ is $\dfrac{2\pi}{3}$, not $-\dfrac\pi3$. The functions $\cos^{-1}$, $\cot^{-1}$ and $\sec^{-1}$ never give a negative answer.
:::

```ng-video
id: video-arccos
title: Inverse trig functions: arccos | Trigonometry | Khan Academy
youtube: https://www.youtube.com/watch?v=eTDaJ4ebK28
channel: Khan Academy
note: A negative input to $\cos^{-1}$ lands in the second quadrant. Afterwards, find $\cos^{-1}\left(-\dfrac{\sqrt3}{2}\right)$ on paper using the five steps above.
```

```ng-numerical
id: num-arccos-negative
title: cos⁻¹ of a negative value
question: Find the principal value of $\cos^{-1}(-\cos {{a}}^\circ)$ in degrees.
var: a | 10 | 80 | 5
answer: 180-a
unit: °
dp: 0
tol: 0.5
step: $\cos^{-1}(-x)=180^\circ-\cos^{-1}x$, because the branch is $[0^\circ,180^\circ]$.
step: ${{a}}^\circ$ lies in $[0^\circ,180^\circ]$, so $\cos^{-1}(\cos{{a}}^\circ)={{a}}^\circ$.
step: Value $=180^\circ-{{a}}^\circ=$ **{{180-a:0}}°**
```

**In one breath:** For a negative input, sin, tan, cosec give "minus"; cos, cot, sec give "$\pi$ minus".

## Turning over a negative number: the cot trap

*Builds on NCERT Example 2*

Turning over is safe for $\sec^{-1}$ and $\operatorname{cosec}^{-1}$, because each shares its home with its partner:

$$\sec^{-1}x=\cos^{-1}\dfrac1x\qquad\operatorname{cosec}^{-1}x=\sin^{-1}\dfrac1x$$

$\cot^{-1}$ and $\tan^{-1}$ live in **different** homes. For positive $x$ both answer in the first quadrant, so $\cot^{-1}x=\tan^{-1}\dfrac1x$. For negative $x$ they part.

:::tip Cot of a negative number
$\cot^{-1}(-1)$ is $\dfrac{3\pi}4$. But $\tan^{-1}(-1)$ is $-\dfrac\pi4$. For $x<0$, add $\pi$: $\cot^{-1}x=\pi+\tan^{-1}\dfrac1x$.
:::

A calculator has no $\cot^{-1}$ key, so this trap catches people with calculators too.

```ng-fill
id: fill-turn-over
title: Turn over, then check the home
cols: Expression | Value
row: $\sec^{-1}\left(-\frac2{\sqrt3}\right)$ | [[$\pi-\frac\pi6=\frac{5\pi}6$]]
row: $\operatorname{cosec}^{-1}(-2)$ | [[$-\frac\pi6$]]
row: $\cot^{-1}\left(-\frac1{\sqrt3}\right)$ | [[$\pi-\frac\pi3=\frac{2\pi}3$]]
```

**In one breath:** sec goes with cos, cosec with sin, always. cot goes with tan only for positive numbers; for negative ones add $\pi$.

## Two angles that make a right angle

*Used in NCERT Exercise 2.2 and older papers*

Draw a right triangle with [[hypotenuse]] 1 and one side $x$. One acute angle has sine $x$ and the other has cosine $x$. The two are [[complementary|complementary-angles]].

<figure class="fig" id="ch02-complement">
<svg viewBox="0 0 290 142" role="img" aria-label="Right triangle with hypotenuse 1 and one side x; its two acute angles are inverse sine x and inverse cosine x" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M40,128L250,128L250,28L40,128" class="u" stroke-width="2.4"/><path d="M238,128L238,116L250,116" /><path d="M86,128L86,127.1L86,126.3L85.9,125.4L85.9,124.6L85.8,123.7L85.7,122.9L85.6,122.1L85.5,121.2L85.4,120.4L85.2,119.5L85,118.7L84.9,117.9L84.7,117L84.5,116.2L84.2,115.4L84,114.6L83.7,113.8L83.5,112.9L83.2,112.1L82.9,111.4L82.6,110.6L82.2,109.8L81.9,109L81.5,108.2" stroke="#E0B400" stroke-width="3"/><path d="M222.9,40.9L223.5,42.2L224.2,43.4L225,44.6L225.8,45.7L226.7,46.8L227.6,47.9L228.5,48.9L229.5,49.9L230.6,50.9L231.7,51.8L232.8,52.6L234,53.4L235.2,54.1L236.4,54.8L237.7,55.4L239,55.9L240.3,56.4L241.7,56.8L243,57.2L244.4,57.5L245.8,57.7L247.2,57.9L248.6,58L250,58" stroke-width="2.4"/><text x="262" y="82" text-anchor="start" font-size="15" fill="currentColor" stroke="none">x</text><text x="134" y="70" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">1</text><text x="96" y="120" text-anchor="start" font-size="14" fill="currentColor" stroke="none">sin⁻¹x</text><text x="236" y="74" text-anchor="end" font-size="14" fill="currentColor" stroke="none">cos⁻¹x</text></svg>
<figcaption>The same side x is opposite one angle and next to the other.</figcaption>
</figure>

:::formula Complementary pairs
$\sin^{-1}x+\cos^{-1}x=\dfrac\pi2$ for $|x|\le1$<br>
$\tan^{-1}x+\cot^{-1}x=\dfrac\pi2$ for all $x$<br>
$\sec^{-1}x+\operatorname{cosec}^{-1}x=\dfrac\pi2$ for $|x|\ge1$
:::

The triangle proves it only for positive $x$. The proof for every $x$ is on the *Sheets* page. These results are not named in the syllabus, but they make objective questions short.

```ng-fill
id: fill-complement
title: Use the pair
cols: Given | Find
row: $\sin^{-1}x=\frac\pi5$ | [[$\cos^{-1}x=\frac{3\pi}{10}$]]
row: $\cot^{-1}x=\frac{5\pi}6$ | [[$\tan^{-1}x=-\frac\pi3$]]
row: $\sin\left(\sin^{-1}\frac27+\cos^{-1}\frac27\right)$ | [[$\sin\frac\pi2=1$]]
row: $\sin^{-1}x=\cos^{-1}x$ | [[both $\frac\pi4$, so $x=\frac1{\sqrt2}$]]
```

**In one breath:** For the same $x$, the sine inverse and cosine inverse add up to $\dfrac\pi2$. So do tan with cot and sec with cosec.

## When the angle is outside the branch

*NCERT 2.3 · Example 6 · Exercise 2.2, Q 10, 11, 13 · Miscellaneous, Q 1, 2*

It is tempting to say $\sin^{-1}(\sin\theta)=\theta$. But $\sin^{-1}$ never saw $\theta$. It only received a number, and it answers with the angle *at home* that has this sine.

<figure class="fig" id="ch02-zigzag">
<svg viewBox="0 0 342 256" role="img" aria-label="Zigzag graphs: inverse sine of sine theta and inverse cosine of cosine theta equal theta only on the gold pieces" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M6,70L336,70" stroke-width="1"/><path d="M88.5,12L88.5,116" stroke-width="1"/><path d="M34.3,124.3L144.8,13.8" stroke-width="1" stroke-dasharray="4 3"/><path d="M10,70L49.3,109.3L127.8,30.7L206.3,109.3L284.9,30.7L324.2,70" class="u" stroke-width="2.4"/><path d="M49.3,109.3L127.8,30.7" stroke="#E0B400" stroke-width="4.5"/><text x="129.8" y="86" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">π/2</text><text x="206.3" y="64" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">3π/2</text><text x="284.9" y="86" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">5π/2</text><text x="45.3" y="64" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">−π/2</text><text x="152.3" y="22" text-anchor="start" font-size="14" fill="currentColor" stroke="none">sin⁻¹(sin θ)</text><path d="M6,234L336,234" stroke-width="1"/><path d="M88.5,146L88.5,244" stroke-width="1"/><path d="M81,241.5L176,146.5" stroke-width="1" stroke-dasharray="4 3"/><path d="M10,155.5L88.5,234L167.1,155.5L245.6,234L324.2,155.5" class="u" stroke-width="2.4"/><path d="M88.5,234L167.1,155.5" stroke="#E0B400" stroke-width="4.5"/><text x="167.1" y="250" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">π</text><text x="245.6" y="250" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">2π</text><text x="320.2" y="250" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">3π</text><text x="189.8" y="150" text-anchor="start" font-size="14" fill="currentColor" stroke="none">cos⁻¹(cos θ)</text></svg>
<figcaption>Only on the gold piece is the answer θ itself (dashed line). Everywhere else the answer folds back into the home.</figcaption>
</figure>

:::formula Cancelling inverse with direct
$\sin^{-1}(\sin\theta)=\theta$ only if $\theta\in\left[-\dfrac\pi2,\dfrac\pi2\right]$<br>
$\cos^{-1}(\cos\theta)=\theta$ only if $\theta\in[0,\pi]$<br>
$\tan^{-1}(\tan\theta)=\theta$ only if $\theta\in\left(-\dfrac\pi2,\dfrac\pi2\right)$
:::

If $\theta$ is not at home, first swap it for a home angle with the same value: $\pi-\theta$ for sine, $2\pi-\theta$ for cosine, $\theta-\pi$ for tangent. For large angles, take away whole turns first.

:::skeleton Worked example: angle outside the branch (2 marks)
*Evaluate $\sin^{-1}\left(\sin\dfrac{5\pi}{7}\right)+\cos^{-1}\left(\cos\dfrac{9\pi}{7}\right)$.*

$\dfrac{5\pi}{7}\notin\left[-\dfrac\pi2,\dfrac\pi2\right]$, but $\sin\dfrac{5\pi}{7}=\sin\left(\pi-\dfrac{5\pi}{7}\right)=\sin\dfrac{2\pi}{7}$. First term: $\dfrac{2\pi}{7}$ [1]

$\dfrac{9\pi}{7}\notin[0,\pi]$, but $\cos\dfrac{9\pi}{7}=\cos\left(2\pi-\dfrac{9\pi}{7}\right)=\cos\dfrac{5\pi}{7}$. Second term: $\dfrac{5\pi}{7}$ [½]

Sum $=\dfrac{2\pi}{7}+\dfrac{5\pi}{7}=\boxed{\pi}$ [½]
:::

```ng-mnemonic
id: bring-the-angle-home
title: sin⁻¹(sin θ) is not always θ
trick: **Bring the angle home first**
meaning: $\sin^{-1}(\sin\theta)=\theta$ only when $\theta$ is "at home" in $\left[-\dfrac\pi2,\dfrac\pi2\right]$.
meaning: If it is not, replace $\theta$ by an angle in the branch with the same sine, such as $\pi-\theta$, and then cancel.
prompt: When is sin⁻¹(sin θ) equal to θ?
```

```ng-numerical
id: num-arcsin-of-sin
title: Bring the angle into the branch
question: Find the value of $\sin^{-1}(\sin {{t}}^\circ)$ in degrees.
var: t | 100 | 260 | 10
answer: 180-t
unit: °
dp: 0
tol: 0.5
step: ${{t}}^\circ$ is not in $[-90^\circ,90^\circ]$, so the answer is not ${{t}}^\circ$.
step: $\sin{{t}}^\circ=\sin(180^\circ-{{t}}^\circ)=\sin({{180-t:0}}^\circ)$
step: ${{180-t:0}}^\circ$ lies in $[-90^\circ,90^\circ]$, so the value is **{{180-t:0}}°**
```

**In one breath:** Before cancelling, check that the angle is at home. If not, use $\pi-\theta$ for sine, $2\pi-\theta$ for cosine, or $\theta-\pi$ for tangent to bring it in.

## Angles written as plain numbers

*Goes with NCERT Exercise 2.2, Q 10, 11*

What is $\sin^{-1}(\sin3)$? There is no $\pi$ and no degree sign, so the angle is 3 radians. Compare it with the home: $\dfrac\pi2\approx1.57$, $\pi\approx3.14$. Three is outside.

$\sin3=\sin(\pi-3)$, and $\pi-3\approx0.14$ is at home. So $\sin^{-1}(\sin3)=\pi-3$.

:::tip Three ways to go wrong
The answer is not 3 (outside the home), not $3-\pi$ (sine of the opposite sign), and not a number in degrees. Always check the size: about $0.14$.
:::

```ng-fill
id: fill-plain-numbers
title: Bring these home
cols: Expression | Compare | Value
row: $\cos^{-1}(\cos3)$ | $0\le3\le\pi$ | [[$3$]]
row: $\cos^{-1}(\cos4)$ | $4>\pi$ | [[$2\pi-4$]]
row: $\tan^{-1}(\tan2)$ | $2>\frac\pi2$ | [[$2-\pi$]]
row: $\sin^{-1}(\sin6)$ | $6$ is near $2\pi$ | [[$6-2\pi$]]
```

**In one breath:** A bare number is in radians. Compare it with $1.57$ and $3.14$, shift it home with $\pi$ or $2\pi$, then check the size.

## A trig function outside: draw the triangle

*NCERT Exercise 2.2, Q 8, 14 · Miscellaneous, Q 3, 13*

The other order is safe: $\sin(\sin^{-1}x)=x$ for every $x$ in $[-1,1]$. When the two functions differ, as in $\tan\left(\sin^{-1}\dfrac5{13}\right)$, call the inside $\theta$ and draw it.

<figure class="fig" id="ch02-triangle">
<svg viewBox="0 0 342 150" role="img" aria-label="Two right triangles for inverse sine: one with sides x, 1 and root of 1 minus x squared; one with sides 5, 12, 13" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M24,122L132,122L132,59L24,122" class="u" stroke-width="2.4"/><path d="M122,122L122,112L132,112" /><path d="M54,122L54,121.3L54,120.7L53.9,120L53.9,119.4L53.8,118.7L53.7,118.1L53.6,117.4L53.5,116.7L53.4,116.1L53.3,115.5L53.1,114.8L53,114.2L52.8,113.5L52.6,112.9L52.4,112.3L52.2,111.7L51.9,111L51.7,110.4L51.4,109.8L51.1,109.2L50.9,108.6L50.6,108L50.2,107.5L49.9,106.9" stroke="#E0B400" stroke-width="3"/><text x="66" y="116" text-anchor="start" font-size="14" fill="currentColor" stroke="none">θ</text><text x="140" y="96" text-anchor="start" font-size="15" fill="currentColor" stroke="none">x</text><text x="74" y="82" text-anchor="end" font-size="15" fill="currentColor" stroke="none">1</text><text x="78" y="141" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">√(1 − x²)</text><text x="82" y="30" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">θ = sin⁻¹x</text><path d="M196,122L316,122L316,72L196,122" class="u" stroke-width="2.4"/><path d="M306,122L306,112L316,112" /><path d="M230,122L230,121.4L230,120.9L230,120.3L229.9,119.8L229.9,119.2L229.8,118.6L229.8,118.1L229.7,117.5L229.6,117L229.5,116.4L229.4,115.9L229.3,115.3L229.2,114.8L229.1,114.2L229,113.7L228.8,113.2L228.7,112.6L228.5,112.1L228.4,111.5L228.2,111L228,110.5L227.8,110L227.6,109.4L227.4,108.9" stroke="#E0B400" stroke-width="3"/><text x="240" y="117" text-anchor="start" font-size="14" fill="currentColor" stroke="none">θ</text><text x="322" y="101" text-anchor="start" font-size="15" fill="currentColor" stroke="none">5</text><text x="254" y="88" text-anchor="end" font-size="15" fill="currentColor" stroke="none">13</text><text x="258" y="141" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">12</text><text x="262" y="30" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">θ = sin⁻¹(5/13)</text></svg>
<figcaption>Put the given ratio on two sides; Pythagoras gives the third. Then read off any ratio you like.</figcaption>
</figure>

From the right-hand triangle, $\tan\theta=\dfrac5{12}$. From the left-hand one, $\cos(\sin^{-1}x)=\sqrt{1-x^2}$ and $\tan(\sin^{-1}x)=\dfrac{x}{\sqrt{1-x^2}}$.

A 2 in front needs a double-angle formula:

$$\begin{aligned}\sin\left(2\sin^{-1}\tfrac5{13}\right)&=2\sin\theta\cos\theta\\&=2\cdot\tfrac5{13}\cdot\tfrac{12}{13}=\tfrac{120}{169}\end{aligned}$$

:::tip The triangle does not know the sign
For a negative number, take the size from the triangle and the sign from the home. $\cos^{-1}\left(-\dfrac35\right)$ is in the second quadrant, so its tangent is $-\dfrac43$.
:::

```ng-numerical
id: num-double-arctan
title: Read it off the triangle
question: Find the value of $\sin\left(2\tan^{-1}\dfrac{ {{a}} }{ {{b}} }\right)$.
var: a | 2 | 4 | 2
var: b | 5 | 9 | 2
let: h = a^2+b^2
answer: 2*a*b/h
dp: 3
tol: 1
step: Let $\theta$ be the angle with $\tan\theta=\dfrac{ {{a}} }{ {{b}} }$. The hypotenuse is $\sqrt{ {{h}} }$.
step: $\sin2\theta=2\sin\theta\cos\theta=\dfrac{2\times{{a}}\times{{b}} }{ {{h}} }$
step: Value $=$ **{{2*a*b/h:3}}**
```

**In one breath:** Name the inside angle, draw its right triangle, read off the ratio. The home gives the sign.

## Two inverse angles together, no new formula

*NCERT Exercise 2.2, Q 12 · Miscellaneous, Q 4–7*

Formulas such as $\tan^{-1}x+\tan^{-1}y$ are not in boards now. The book still asks for sums, and Class 11 is enough. Name each angle, find its ratios, use $\sin(A+B)$, $\cos(A+B)$ or $\tan(A+B)$.

<figure class="fig" id="ch02-two-angles">
<svg viewBox="0 0 310 156" role="img" aria-label="Two right triangles sharing the side 24, so that their angles A and B lie side by side" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M150,20L67.2,130.4L182.2,130.4L150,20" class="u" stroke-width="2.4"/><path d="M150,20L150,130.4" stroke-width="1" stroke-dasharray="4 3"/><path d="M150,120.4L160,120.4L160,130.4" /><path d="M129.6,47.2L130.3,47.7L131.1,48.3L131.9,48.8L132.6,49.2L133.4,49.7L134.2,50.1L135,50.5L135.9,50.9L136.7,51.3L137.5,51.6L138.4,52L139.2,52.3L140.1,52.5L141,52.8L141.9,53L142.8,53.2L143.7,53.4L144.6,53.6L145.5,53.7L146.4,53.8L147.3,53.9L148.2,54L149.1,54L150,54" stroke="#E0B400" stroke-width="3"/><path d="M150,66L150.5,66L151.1,66L151.6,66L152.2,65.9L152.7,65.9L153.3,65.9L153.8,65.8L154.3,65.8L154.9,65.7L155.4,65.7L156,65.6L156.5,65.5L157,65.5L157.6,65.4L158.1,65.3L158.7,65.2L159.2,65.1L159.7,65L160.2,64.8L160.8,64.7L161.3,64.6L161.8,64.5L162.4,64.3L162.9,64.2" stroke-width="2.4"/><text x="141" y="72" text-anchor="end" font-size="15" fill="currentColor" stroke="none">A</text><text x="158" y="82" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">B</text><text x="96" y="70.4" text-anchor="end" font-size="14" fill="currentColor" stroke="none">30</text><text x="178.2" y="68.4" text-anchor="start" font-size="14" fill="currentColor" stroke="none">25</text><text x="108.6" y="147.4" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">18</text><text x="166.1" y="147.4" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">7</text><text x="145" y="116.4" text-anchor="end" font-size="13" fill="currentColor" stroke="none">24</text><text x="214" y="36" text-anchor="start" font-size="13" fill="currentColor" stroke="none">sin A = 3/5</text><text x="214" y="56" text-anchor="start" font-size="13" fill="currentColor" stroke="none">sin B = 7/25</text></svg>
<figcaption>A = sin⁻¹(3/5) and B = sin⁻¹(7/25), side by side. The shared side is 24.</figcaption>
</figure>

:::skeleton Worked example: adding two angles (3 marks)
*Show that $\sin^{-1}\dfrac35+\sin^{-1}\dfrac7{25}=\sin^{-1}\dfrac45$.*

Let the angles be $A$ and $B$, both acute. $\sin A=\dfrac35$, $\cos A=\dfrac45$; $\sin B=\dfrac7{25}$, $\cos B=\dfrac{24}{25}$ [1]

$\sin(A+B)=\dfrac35\cdot\dfrac{24}{25}+\dfrac45\cdot\dfrac7{25}=\dfrac{72+28}{125}=\dfrac45$ [1]

$\sin A$ and $\sin B$ are both less than $\dfrac1{\sqrt2}$, so $A,B<\dfrac\pi4$ and $A+B<\dfrac\pi2$: at home. Hence $A+B=\sin^{-1}\dfrac45$ [1]
:::

:::tip Is the sum still at home?
Let $A=\tan^{-1}2$, $B=\tan^{-1}3$. Then $\tan(A+B)=\dfrac5{1-6}=-1$. The sum is not $-\dfrac\pi4$: two acute angles add to a positive angle. It is $\dfrac{3\pi}4$.
:::

```ng-video
id: video-three-squares
title: The Three Square Geometry Problem - Numberphile
youtube: https://www.youtube.com/watch?v=m5evLoL0xwg
channel: Numberphile
note: Three inverse tangents add up to a right angle, with no formula at all. Pause when the problem is stated and try it on squared paper first. The *Sheets* page has a second way.
```

```ng-explain
id: explain-sum-home
prompt: $A=\tan^{-1}\dfrac12$ and $B=\tan^{-1}\dfrac13$. In three lines, find $\tan(A+B)$, say why $A+B$ is at home, and give $A+B$.
lines: 3
answer: tan(A + B) = (1/2 + 1/3) ÷ (1 − 1/6) = 1. Each of A and B is less than π/4, so the sum lies between 0 and π/2. Hence A + B = π/4.
```

**In one breath:** Name the angles, use a Class 11 formula, then check that the sum is at home before you write the inverse.

## Domain questions

*NCERT 2.2, the table*

To find the domain of $\sin^{-1}(\text{something})$, the something must lie in $[-1,1]$. Write that as an [[inequality]] and solve.

<figure class="fig" id="ch02-domain-band">
<svg viewBox="0 0 330 156" role="img" aria-label="The parabola y equals x squared minus 3 inside the band from minus 1 to 1 on two pieces: from root 2 to 2 and from minus 2 to minus root 2" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="20" y="42" width="290" height="48" fill="#E0B400" fill-opacity="0.2" stroke="none"/><path d="M16,66L314,66" stroke-width="1"/><path d="M165,8L165,150" stroke-width="1"/><path d="M55.6,13.2L59.9,23L64.3,32.4L68.7,41.4L73.1,50L77.4,58.2L81.8,65.9L86.2,73.3L90.6,80.3L95,86.9L99.3,93.1L103.7,98.9L108.1,104.3L112.5,109.3L116.8,113.8L121.2,118L125.6,121.8L130,125.2L134.4,128.2L138.7,130.8L143.1,133L147.5,134.8L151.9,136.2L156.2,137.2L160.6,137.8L165,138L169.4,137.8L173.8,137.2L178.1,136.2L182.5,134.8L186.9,133L191.3,130.8L195.6,128.2L200,125.2L204.4,121.8L208.8,118L213.2,113.8L217.5,109.3L221.9,104.3L226.3,98.9L230.7,93.1L235,86.9L239.4,80.3L243.8,73.3L248.2,65.9L252.6,58.2L256.9,50L261.3,41.4L265.7,32.4L270.1,23L274.4,13.2" class="u" stroke-width="2.4"/><path d="M232.9,90L235.2,86.6L237.6,83.1L239.9,79.5L242.3,75.8L244.6,72L246.9,68.1L249.3,64L251.6,59.8L254,55.5L256.3,51.1L258.7,46.6L261,42" stroke="#E0B400" stroke-width="4.5"/><path d="M232.9,90L232.9,66" stroke-width="1" stroke-dasharray="4 3"/><path d="M261,42L261,66" stroke-width="1" stroke-dasharray="4 3"/><path d="M232.9,66L261,66" stroke-width="4"/><circle cx="232.9" cy="66" r="3.6" fill="currentColor" stroke="none"/><circle cx="261" cy="66" r="3.6" fill="currentColor" stroke="none"/><path d="M97.1,90L94.8,86.6L92.4,83.1L90.1,79.5L87.7,75.8L85.4,72L83.1,68.1L80.7,64L78.4,59.8L76,55.5L73.7,51.1L71.3,46.6L69,42" stroke="#E0B400" stroke-width="4.5"/><path d="M97.1,90L97.1,66" stroke-width="1" stroke-dasharray="4 3"/><path d="M69,42L69,66" stroke-width="1" stroke-dasharray="4 3"/><path d="M97.1,66L69,66" stroke-width="4"/><circle cx="97.1" cy="66" r="3.6" fill="currentColor" stroke="none"/><circle cx="69" cy="66" r="3.6" fill="currentColor" stroke="none"/><text x="227.9" y="58" text-anchor="end" font-size="13" fill="currentColor" stroke="none">√2</text><text x="268" y="82" text-anchor="start" font-size="13" fill="currentColor" stroke="none">2</text><text x="102.1" y="58" text-anchor="start" font-size="13" fill="currentColor" stroke="none">−√2</text><text x="62" y="82" text-anchor="end" font-size="13" fill="currentColor" stroke="none">−2</text><text x="171" y="37" text-anchor="start" font-size="13" fill="currentColor" stroke="none">1</text><text x="171" y="105" text-anchor="start" font-size="13" fill="currentColor" stroke="none">−1</text><text x="225" y="148" text-anchor="start" font-size="13" fill="currentColor" stroke="none">y = x² − 3</text></svg>
<figcaption>The curve is what goes into sin⁻¹. Only where it is inside the tinted band, −1 to 1, does sin⁻¹ accept it.</figcaption>
</figure>

:::skeleton Worked example: domain (2 marks)
*Find the domain of $f(x)=\sin^{-1}(x^2-3)$.*

We need $-1\le x^2-3\le1$ [½]

So $2\le x^2\le4$ [½], which means $\sqrt2\le|x|\le2$ [½]

Domain $=\boxed{[-2,-\sqrt2]\cup[\sqrt2,2]}$ [½]
:::

For $\sec^{-1}$ and $\operatorname{cosec}^{-1}$ the inside must satisfy $|\text{inside}|\ge1$: the domain of $\sec^{-1}(2x)$ is $x\le-\dfrac12$ or $x\ge\dfrac12$.

```ng-numerical
id: num-domain-end
title: Domain of sin⁻¹(ax − b)
question: The domain of $\sin^{-1}({{a}}x-{{b}})$ is $[p,q]$. Find $q$.
var: a | 2 | 5 | 1
var: b | 1 | 6 | 1
answer: (b+1)/a
dp: 2
tol: 1
step: Need $-1\le {{a}}x-{{b}}\le 1$.
step: Add ${{b}}$: ${{b-1:0}}\le {{a}}x\le {{b+1:0}}$.
step: Divide by ${{a}}$: $q=\dfrac{ {{b+1:0}} }{ {{a}} }=$ **{{(b+1)/a:2}}**
```

**In one breath:** Put the inside expression into the allowed set of the outer function and solve the inequality.

## Range questions

*NCERT Exercise 2.1, Q 13*

Start from the home and do to it whatever is done to the function. Here the function is $2\sin^{-1}x+\dfrac\pi2$, called $y$ for short.

$$\begin{gathered}-\dfrac\pi2\le\sin^{-1}x\le\dfrac\pi2\\-\pi\le2\sin^{-1}x\le\pi\\-\dfrac\pi2\le y\le\dfrac{3\pi}2\end{gathered}$$

A minus sign turns the interval round. $\pi-\cos^{-1}x$ runs over $[0,\pi]$ again, but backwards.

If several inverses stand together, find the common domain first. For $\sin^{-1}x+\cos^{-1}x+\tan^{-1}x$ it is $[-1,1]$. The first two add to $\dfrac\pi2$, and $\tan^{-1}x$ now runs only from $-\dfrac\pi4$ to $\dfrac\pi4$. So the range is $\left[\dfrac\pi4,\dfrac{3\pi}4\right]$.

```ng-fill
id: fill-ranges
title: Carry the home along
cols: Function | Range
row: $3\cos^{-1}x$ | [[$[0,3\pi]$]]
row: $\sin^{-1}x+\pi$ | [[$\left[\frac\pi2,\frac{3\pi}2\right]$]]
row: $\pi-2\tan^{-1}x$ | [[$(0,2\pi)$]]
row: $\lvert\sin^{-1}x\rvert$ | [[$\left[0,\frac\pi2\right]$]]
```

**In one breath:** Write the home as an inequality, then multiply and add step by step. Open ends stay open.

## Simplifying with half angles

*NCERT Example 4 · Exercise 2.2, Q 4, 5 · Miscellaneous, Q 9*

"Write in the simplest form" means: turn the inside into one $\tan(\dots)$, so that $\tan^{-1}$ can cancel it. Use half angles whenever $1\pm\cos x$ or $1\pm\sin x$ appears. This [[identity]] does most of the work:

$$\dfrac{\sin\alpha}{1+\cos\alpha}=\dfrac{2\sin\frac\alpha2\cos\frac\alpha2}{2\cos^2\frac\alpha2}=\tan\dfrac\alpha2$$

:::skeleton Worked example: simplest form (3 marks)
*Write $\tan^{-1}\dfrac{\cos x}{1+\sin x}$, $-\dfrac\pi2<x<\dfrac{3\pi}2$, in the simplest form.*

Put $\alpha=\dfrac\pi2-x$. Then $\cos x=\sin\alpha$ and $\sin x=\cos\alpha$ [1]

$\dfrac{\cos x}{1+\sin x}=\dfrac{\sin\alpha}{1+\cos\alpha}=\tan\dfrac\alpha2=\tan\left(\dfrac\pi4-\dfrac x2\right)$ [1]

For the given $x$, $\dfrac\pi4-\dfrac x2$ lies in $\left(-\dfrac\pi2,\dfrac\pi2\right)$, so the expression equals $\boxed{\dfrac\pi4-\dfrac x2}$ [1]
:::

If you see $\dfrac{\cos x-\sin x}{\cos x+\sin x}$, divide by $\cos x$: it becomes $\dfrac{1-\tan x}{1+\tan x}=\tan\left(\dfrac\pi4-x\right)$.

```ng-fill
id: fill-half-angles
title: Turn the inside into one tan
cols: Inside | One tan
row: $\frac{1-\cos x}{\sin x}$ | [[$\tan\frac x2$]]
row: $\sqrt{\frac{1-\cos x}{1+\cos x}}$, $0<x<\pi$ | [[$\tan\frac x2$]]
row: $\frac{1+\tan x}{1-\tan x}$ | [[$\tan\left(\frac\pi4+x\right)$]]
```

**In one breath:** Half-angle forms turn $1\pm\cos x$ into squares. Reach one $\tan$, then show that its angle is at home.

## Simplifying with a substitution

*NCERT Examples 3, 5 · Exercise 2.2, Q 3, 6, 7 · Miscellaneous, Q 8, 10*

No trig function inside, only roots of $x$? Bring one in. Choose the one that makes the root disappear.

```ng-fill
id: fill-substitutions
title: Which substitution?
cols: Expression contains | Put
row: $\sqrt{a^2-x^2}$ | [[$x=a\sin\theta$]]
row: $a^2+x^2$ or $\sqrt{a^2+x^2}$ | [[$x=a\tan\theta$]]
row: $\sqrt{x^2-a^2}$ | [[$x=a\sec\theta$]]
row: $\sqrt{\dfrac{1-x}{1+x}}$ or $\sqrt{1\pm x}$ | [[$x=\cos2\theta$]]
```

:::skeleton Worked example: substitute and return (3 marks)
*Write $\cot^{-1}\left(\sqrt{1+x^2}-x\right)$ in the simplest form.*

Put $x=\tan\theta$, so $\theta=\tan^{-1}x$ lies in $\left(-\dfrac\pi2,\dfrac\pi2\right)$ and<br>inside $=\sec\theta-\tan\theta=\dfrac{1-\sin\theta}{\cos\theta}$ [1]

$\dfrac{1-\sin\theta}{\cos\theta}=\tan\left(\dfrac\pi4-\dfrac\theta2\right)=\cot\left(\dfrac\pi4+\dfrac\theta2\right)$ [1]

$\dfrac\pi4+\dfrac\theta2$ lies in $\left(0,\dfrac\pi2\right)$, so the value is $\boxed{\dfrac\pi4+\dfrac12\tan^{-1}x}$ [1]
:::

:::tip Go back to x
The question is in $x$, so the answer must be too. Leaving $\theta$ in the last line costs a mark.
:::

```ng-explain
id: explain-choose-substitution
prompt: $\tan^{-1}\dfrac{x}{\sqrt{25-x^2}}$ with $|x|<5$: name the substitution, say what the root becomes, and give the answer in $x$.
lines: 3
answer: Put x = 5 sin θ, with θ between −π/2 and π/2. The root becomes 5 cos θ, which is positive, so the inside is tan θ. The answer is θ = sin⁻¹(x/5).
```

**In one breath:** Pick the substitution that removes the root, simplify to one ratio, cancel at home, and go back to $x$.

## One expression, two answers

*NCERT Example 3 · Exercise 2.2, Q 1, 2*

Put $x=\sin\theta$ in $\sin^{-1}\left(2x\sqrt{1-x^2}\right)$ and it becomes $\sin^{-1}(\sin2\theta)$. Is that $2\theta$? Only while $2\theta$ is at home, so $\theta$ must be within $\dfrac\pi4$ of 0. That is why such questions print an interval: it is a promise that you may cancel.

```ng-graph
id: graph-multiple-angle
title: How long does nθ stay at home?
x: angle θ | -1.6 | 1.6
y: answer in radians | -3.2 | 3.2
curve: sin⁻¹(sin nθ) | abs(n*x+pi/2-2*pi*round((n*x+pi/2)/(2*pi)))-pi/2
curve: nθ | n*x
slider: n | $n$ | 1 | 3 | 1 | 2
preset: n = 1 | n=1
preset: n = 2 | n=2
preset: n = 3 | n=3
note: The two graphs agree only while $n\theta$ is at home, from $-\frac\pi2$ to $\frac\pi2$. For $n=2$ that means $|\theta|\le\frac\pi4$; for $n=3$, $|\theta|\le\frac\pi6$.
```

| $x$ | $\sin^{-1}\left(2x\sqrt{1-x^2}\right)$ |
|---|---|
| $-\dfrac1{\sqrt2}\le x\le\dfrac1{\sqrt2}$ | $2\sin^{-1}x$ |
| $\dfrac1{\sqrt2}\le x\le1$ | $2\cos^{-1}x$ |

At $x=\dfrac1{\sqrt2}$ both give $\dfrac\pi2$, so the two pieces join.

```ng-derive
id: derive-triple-arcsin
title: Prove a triple-angle result
prompt: Prove that $3\sin^{-1}x=\sin^{-1}(3x-4x^3)$ for $x\in\left[-\dfrac12,\dfrac12\right]$, and say where the interval is used.
time: 5
check: Put $x=\sin\theta$, so $\theta=\sin^{-1}x\in\left[-\dfrac\pi6,\dfrac\pi6\right]$ | 1
check: $3x-4x^3=3\sin\theta-4\sin^3\theta=\sin3\theta$ | 1
check: $3\theta\in\left[-\dfrac\pi2,\dfrac\pi2\right]$, so $\sin^{-1}(\sin3\theta)=3\theta=3\sin^{-1}x$ | 1
```

```ng-explain
id: explain-interval
prompt: A friend uses $\sin^{-1}\left(2x\sqrt{1-x^2}\right)=2\sin^{-1}x$ at $x=1$. In two lines, show what goes wrong.
lines: 2
answer: The left side is sin⁻¹0 = 0. The right side is 2 × π/2 = π, which is not even in the home of sin⁻¹. At x = 1 the correct form is 2cos⁻¹1 = 0.
```

**In one breath:** The interval in the question tells you the angle is at home. A different interval can mean a different answer.

## Equations: solve, then test

*NCERT Miscellaneous, Q 11, 12, 14*

Take a trig function of both sides, solve the ordinary equation, then **test every root**. The trig step can bring in false roots, because it forgets which home the angle came from.

:::skeleton Worked example: one root is false (3 marks)
*Solve $2\sin^{-1}x=\cos^{-1}x$.*

Let $\sin^{-1}x=\theta$. Taking cosines, $\cos2\theta=x$, so $1-2x^2=x$ [1]

$2x^2+x-1=0$, i.e. $(2x-1)(x+1)=0$, so $x=\dfrac12$ or $x=-1$ [1]

Test $x=-1$: left $=-\pi$, right $=\pi$. Rejected. Test $x=\dfrac12$: both sides are $\dfrac\pi3$. So $\boxed{x=\dfrac12}$ [1]
:::

```ng-explain
id: explain-false-root
prompt: In two lines, say why $x=-1$ passed the equation with cosines but failed the real one.
lines: 2
answer: cos(−π) and cos π are equal, so taking cosines cannot tell −π from π. The left side was −π and the right side π: different angles with the same cosine.
```

**In one breath:** Equal angles have equal cosines, but equal cosines need not mean equal angles. So put each root back and keep only those that fit.
