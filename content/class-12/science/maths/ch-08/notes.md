# Ch 8 · Application of Integrals

You can already integrate. This chapter uses it for one job: the exact [[area]] of a region with a curved edge. The integration is short. Most marks are won or lost before it, in the drawing. So ask one question every time: ***what does one strip look like, and where does it change?***

*Read beside the book:* [NCERT Mathematics Part II, Chapter 8](https://ncert.nic.in/textbook.php?lemh2=2-7).

:::tip You need from earlier
- **[[Definite integrals|definite-integral]]**, and the integral of $\sqrt{a^2-x^2}$ (Class 12 Ch 7).
- **Standard equations** of the circle, [[parabola]] and [[ellipse]] (Class 11, Conic Sections).
- **Values such as $\sin^{-1}\dfrac12=\dfrac\pi6$** (Class 12 Ch 2).
- **The graph of $|x|$** (Class 11, Relations and Functions).
:::

## A shape with a curved edge

*NCERT 8.1*

A field with straight sides can be cut into triangles, and a triangle has a formula. A pond, a leaf or a wound on the skin has a curved edge. What then?

The oldest answer is to count squares. Here is a quarter of a circle of radius 10 on graph paper.

<figure class="fig" id="ch08-grid">
<svg viewBox="0 0 320 204" role="img" aria-label="A quarter circle of radius 10 on squared paper: whole squares inside and squares cut by the edge" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M44,178h16v-16h-16zM44,162h16v-16h-16zM44,146h16v-16h-16zM44,130h16v-16h-16zM44,114h16v-16h-16zM44,98h16v-16h-16zM44,82h16v-16h-16zM44,66h16v-16h-16zM44,50h16v-16h-16zM60,178h16v-16h-16zM60,162h16v-16h-16zM60,146h16v-16h-16zM60,130h16v-16h-16zM60,114h16v-16h-16zM60,98h16v-16h-16zM60,82h16v-16h-16zM60,66h16v-16h-16zM60,50h16v-16h-16zM76,178h16v-16h-16zM76,162h16v-16h-16zM76,146h16v-16h-16zM76,130h16v-16h-16zM76,114h16v-16h-16zM76,98h16v-16h-16zM76,82h16v-16h-16zM76,66h16v-16h-16zM76,50h16v-16h-16zM92,178h16v-16h-16zM92,162h16v-16h-16zM92,146h16v-16h-16zM92,130h16v-16h-16zM92,114h16v-16h-16zM92,98h16v-16h-16zM92,82h16v-16h-16zM92,66h16v-16h-16zM92,50h16v-16h-16zM108,178h16v-16h-16zM108,162h16v-16h-16zM108,146h16v-16h-16zM108,130h16v-16h-16zM108,114h16v-16h-16zM108,98h16v-16h-16zM108,82h16v-16h-16zM108,66h16v-16h-16zM124,178h16v-16h-16zM124,162h16v-16h-16zM124,146h16v-16h-16zM124,130h16v-16h-16zM124,114h16v-16h-16zM124,98h16v-16h-16zM124,82h16v-16h-16zM124,66h16v-16h-16zM140,178h16v-16h-16zM140,162h16v-16h-16zM140,146h16v-16h-16zM140,130h16v-16h-16zM140,114h16v-16h-16zM140,98h16v-16h-16zM140,82h16v-16h-16zM156,178h16v-16h-16zM156,162h16v-16h-16zM156,146h16v-16h-16zM156,130h16v-16h-16zM156,114h16v-16h-16zM156,98h16v-16h-16zM172,178h16v-16h-16zM172,162h16v-16h-16zM172,146h16v-16h-16zM172,130h16v-16h-16z" class="uf" fill-opacity="0.16" stroke-width="0.6" stroke-opacity="0.5"/><path d="M44,34h16v-16h-16zM60,34h16v-16h-16zM76,34h16v-16h-16zM92,34h16v-16h-16zM108,50h16v-16h-16zM108,34h16v-16h-16zM124,50h16v-16h-16zM140,66h16v-16h-16zM156,82h16v-16h-16zM156,66h16v-16h-16zM172,114h16v-16h-16zM172,98h16v-16h-16zM188,178h16v-16h-16zM188,162h16v-16h-16zM188,146h16v-16h-16zM188,130h16v-16h-16zM188,114h16v-16h-16z" fill="#E0B400" fill-opacity="0.4" stroke-width="0.6" stroke-opacity="0.5"/><path d="M204,178L203.9,172.8L203.7,167.5L203.2,162.3L202.6,157.1L201.9,151.9L200.9,146.8L199.8,141.7L198.5,136.6L197.1,131.6L195.5,126.6L193.7,121.6L191.8,116.8L189.7,112L187.5,107.2L185.1,102.6L182.6,98L179.9,93.5L177,89.1L174.1,84.8L170.9,80.6L167.7,76.5L164.3,72.5L160.8,68.6L157.1,64.9L153.4,61.2L149.5,57.7L145.5,54.3L141.4,51.1L137.2,47.9L132.9,45L128.5,42.1L124,39.4L119.4,36.9L114.8,34.5L110,32.3L105.2,30.2L100.4,28.3L95.4,26.5L90.4,24.9L85.4,23.5L80.3,22.2L75.2,21.1L70.1,20.1L64.9,19.4L59.7,18.8L54.5,18.3L49.2,18.1L44,18" class="u" stroke-width="2.4"/><text x="44" y="194" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">0</text><text x="204" y="194" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">10</text><text x="222" y="60" text-anchor="start" font-size="13" fill="currentColor" stroke="none">69 whole</text><text x="222" y="76" text-anchor="start" font-size="13" fill="currentColor" stroke="none">squares</text><text x="222" y="112" text-anchor="start" font-size="13" fill="currentColor" stroke="none">17 cut by</text><text x="222" y="128" text-anchor="start" font-size="13" fill="currentColor" stroke="none">the edge</text></svg>
<figcaption>Tinted squares are surely inside. Gold squares are partly inside.</figcaption>
</figure>

The area is more than 69, and less than $69+17=86$. Nobody can say more from this picture. With smaller squares the two numbers move closer, and between them there is room for only one value: $\dfrac14\pi(10)^2\approx78.5$.

Integration does the same thing with thin strips in place of squares, and it goes all the way to the end.

```ng-fill
id: fill-squeeze
title: The gap closes
cols: Squares across the radius | Area lies between (radius 10)
row: 10 | [[69 and 86]]
row: 20 | [[73.50 and 82.75]]
row: 100 | [[77.54 and 79.49]]
row: strips thinner than any width | [[$25\pi$, exactly]]
```

**In one breath:** A curved edge has no ready formula. Trap the area between two sums, and let the pieces become thin.

## One standing strip

*NCERT 8.2 · Fig 8.1*

Take a curve $y=f(x)$ above the $x$-axis, from $x=a$ to $x=b$. Cut the region into thin standing strips.

<figure class="fig" id="ch08-strip">
<svg viewBox="0 0 320 185" role="img" aria-label="Region under a curve between x equals a and x equals b with one thin vertical strip of width dx and height y">
<line x1="20" y1="160" x2="305" y2="160" stroke="currentColor" stroke-width="1"/>
<line x1="40" y1="15" x2="40" y2="175" stroke="currentColor" stroke-width="1"/>
<text x="297" y="174" font-size="12" fill="currentColor">x</text>
<text x="26" y="25" font-size="12" fill="currentColor">y</text>
<polygon points="100,160 100.0,82.7 103.8,81.4 107.5,80.0 111.2,78.7 115.0,77.4 118.8,76.2 122.5,74.9 126.2,73.7 130.0,72.6 133.8,71.4 137.5,70.3 141.2,69.2 145.0,68.1 148.8,67.1 152.5,66.0 156.2,65.0 160.0,64.0 163.8,63.0 167.5,62.0 171.2,61.1 175.0,60.1 178.8,59.2 182.5,58.3 186.2,57.3 190.0,56.4 193.8,55.6 197.5,54.7 201.2,53.8 205.0,53.0 208.8,52.1 212.5,51.3 216.2,50.4 220.0,49.6 223.8,48.8 227.5,48.0 231.2,47.2 235.0,46.4 238.8,45.6 242.5,44.9 246.2,44.1 250.0,43.3 250,160" fill="#6A3FA0" opacity="0.18"/>
<polyline points="40.0,128.0 46.3,113.3 52.6,107.3 58.9,102.6 65.2,98.7 71.5,95.2 77.8,92.1 84.1,89.2 90.4,86.5 96.7,84.0 103.0,81.6 109.3,79.4 115.6,77.2 121.9,75.1 128.2,73.1 134.5,71.2 140.8,69.3 147.1,67.5 153.4,65.8 159.7,64.1 166.0,62.4 172.3,60.8 178.6,59.2 184.9,57.7 191.2,56.2 197.5,54.7 203.8,53.2 210.1,51.8 216.4,50.4 222.7,49.0 229.0,47.7 235.3,46.4 241.6,45.0 247.9,43.8 254.2,42.5 260.5,41.2 266.8,40.0 273.1,38.8 279.4,37.6 285.7,36.4 292.0,35.3" fill="none" stroke="#6A3FA0" stroke-width="2.5"/>
<rect x="166.0" y="62.4" width="9" height="97.6" fill="#E0B400" opacity="0.8"/>
<text x="96" y="174" font-size="12" fill="currentColor">a</text><text x="246" y="174" font-size="12" fill="currentColor">b</text><text x="164.0" y="174" font-size="12" fill="currentColor">dx</text><text x="180.0" y="120" font-size="12" fill="currentColor">y</text><text x="230" y="40" font-size="12" fill="#6A3FA0">y = f(x)</text>
<line x1="100" y1="160" x2="100" y2="82.7" stroke="currentColor" stroke-width="1" stroke-dasharray="4 3"/>
<line x1="250" y1="160" x2="250" y2="43.3" stroke="currentColor" stroke-width="1" stroke-dasharray="4 3"/>
</svg>
<figcaption>A thin vertical strip has area y dx. Adding the strips from x = a to x = b gives the area under the curve.</figcaption>
</figure>

One strip is $y$ tall and $dx$ wide. Its area is $y\,dx$. The sign $\displaystyle\int_a^b$ adds up all of them.

:::formula Area with standing strips
$$A=\int_a^by\,dx=\int_a^bf(x)\,dx$$
Edges: the curve, the $x$-axis and the two [[ordinates|ordinate]] $x=a$, $x=b$.
:::

:::skeleton Worked example: area under a parabola (3 marks)
*Find the area of the region bounded by $y^2=9x$, the lines $x=2$ and $x=4$, and the $x$-axis in the first quadrant.*

In the first [[quadrant]] $y=3\sqrt x$ (sketch with the strip) [1]

$A=\displaystyle\int_2^43\sqrt x\,dx=3\left[\dfrac23x^{3/2}\right]_2^4=2\left[x^{3/2}\right]_2^4$ [1]

$=2\left(8-2\sqrt2\right)=\boxed{(16-4\sqrt2)\text{ sq. units}}$ [1]
:::

```ng-steps
id: steps-area
title: Every area question
step: Sketch the curve and the bounding lines; shade the required region.
step: Draw one thin strip: vertical if the region sits on the $x$-axis, horizontal if it sits on the $y$-axis.
step: Read the limits from the sketch (find any intersection points by solving).
step: Write the integral: $\int y\,dx$ or $\int x\,dy$, and use symmetry if there is any.
step: Integrate, apply the limits and end with "sq. units".
```

```ng-video
id: video-area-x-axis
title: Exact area under a parabola
youtube: https://www.youtube.com/watch?v=xR4AnXDBnsw
channel: Khan Academy
note: Pause once the region is drawn and write the integral yourself. Then sketch the region on paper with one strip and check the area, 21 sq. units.
```

```ng-mnemonic
id: standing-or-sleeping-strip
title: dx or dy?
trick: **Standing strip → dx. Sleeping strip → dy.**
meaning: A vertical (standing) strip has width $dx$ and height $y$: area $=\int y\,dx$.
meaning: A horizontal (sleeping) strip has height $dy$ and length $x$: area $=\int x\,dy$.
prompt: A horizontal strip is used. Is the integral in dx or dy?
```

```ng-draw
id: draw-strip
title: Sketch a region with its strip
svg: ref: notes#ch08-strip
time: 2
```

```ng-numerical
id: num-root-curve
title: From one ordinate to another
question: Find the area in the first quadrant bounded by $y^2={{k^2:0}}x$, the $x$-axis and the lines $x=1$ and $x={{b^2:0}}$.
var: k | 2 | 6 | 1
var: b | 2 | 5 | 1
answer: 2*k*(b^3-1)/3
unit: sq. units
dp: 2
step: In the first quadrant $y={{k}}\sqrt x$.
step: $A=\displaystyle\int_1^{ {{b^2:0}} }{{k}}\sqrt x\,dx=\dfrac{ {{2*k:0}} }{3}\left[x^{3/2}\right]_1^{ {{b^2:0}} }$
step: $=\dfrac{ {{2*k:0}} }{3}\times{{b^3-1:0}}=$ **{{2*k*(b^3-1)/3:2}} sq. units**
```

**In one breath:** Height $y$, width $dx$, area $y\,dx$. The integral adds the strips from the first ordinate to the last.

## Know these six graphs

*NCERT 8.1 · used in every example*

The strip comes from the sketch, so the sketch comes first. Almost every question in this chapter uses one of these.

<figure class="fig" id="ch08-gallery">
<svg viewBox="0 0 320 200" role="img" aria-label="Six graphs to know: line, circle, ellipse, parabola to the right, parabola upwards, modulus" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12,46L96,46" stroke-opacity="0.5"/><path d="M54,82L54,8" stroke-opacity="0.5"/><path d="M16,62L92,12" class="u" stroke-width="2.4"/><text x="54" y="94" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">y = mx + c</text><path d="M118,46L202,46" stroke-opacity="0.5"/><path d="M160,82L160,8" stroke-opacity="0.5"/><circle cx="160" cy="46" r="28" class="u" stroke-width="2.4"/><text x="160" y="94" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">x² + y² = a²</text><path d="M224,46L308,46" stroke-opacity="0.5"/><path d="M266,82L266,8" stroke-opacity="0.5"/><ellipse cx="266" cy="46" rx="38" ry="23" class="u" stroke-width="2.4"/><text x="266" y="94" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">x²/a² + y²/b² = 1</text><path d="M12,144L96,144" stroke-opacity="0.5"/><path d="M54,180L54,106" stroke-opacity="0.5"/><path d="M90.3,177L84,174L78.3,171L73.2,168L68.7,165L64.8,162L61.5,159L58.8,156L56.7,153L55.2,150L54.3,147L54,144L54.3,141L55.2,138L56.7,135L58.8,132L61.5,129L64.8,126L68.7,123L73.2,120L78.3,117L84,114L90.3,111" class="u" stroke-width="2.4"/><text x="54" y="192" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">y² = 4ax</text><path d="M118,144L202,144" stroke-opacity="0.5"/><path d="M160,180L160,106" stroke-opacity="0.5"/><path d="M127,107.7L130,114L133,119.7L136,124.8L139,129.3L142,133.2L145,136.5L148,139.2L151,141.3L154,142.8L157,143.7L160,144L163,143.7L166,142.8L169,141.3L172,139.2L175,136.5L178,133.2L181,129.3L184,124.8L187,119.7L190,114L193,107.7" class="u" stroke-width="2.4"/><text x="160" y="192" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">x² = 4ay</text><path d="M224,144L308,144" stroke-opacity="0.5"/><path d="M266,180L266,106" stroke-opacity="0.5"/><path d="M244,110L278,144L306,116" class="u" stroke-width="2.4"/><text x="266" y="192" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">y = |x − a|</text></svg>
<figcaption>Six shapes. Say the equation, then draw it with your eyes closed.</figcaption>
</figure>

A graph such as $x^2+y^2=a^2$ has two $y$ values for one $x$. A strip needs *one* height. So solve for $y$ and keep the [[quadrant]] you want: in the first quadrant, take the $+$ root.

```ng-fill
id: fill-height-of-strip
title: How tall is the strip? (first quadrant)
cols: Curve | Height $y$
row: $x^2+y^2=25$ | [[$\sqrt{25-x^2}$]]
row: $\dfrac{x^2}{9}+\dfrac{y^2}{4}=1$ | [[$\dfrac23\sqrt{9-x^2}$]]
row: $y^2=12x$ | [[$2\sqrt3\,\sqrt x$]]
row: $x^2=8y$ | [[$\dfrac{x^2}{8}$]]
row: $2x+y=6$ | [[$6-2x$, up to $x=3$]]
```

```ng-draw
id: draw-six-graphs
title: Six graphs from memory
svg: ref: notes#ch08-gallery
time: 5
```

**In one breath:** Sketch first. Then solve for $y$, and keep the root that belongs to your quadrant.

## Under a line, under a power

*NCERT Miscellaneous Exercise, Q 1*

Test the new tool where you know the answer. The region under $y=2x+1$ from $x=1$ to $x=4$ is a [[trapezium]].

<figure class="fig" id="ch08-line">
<svg viewBox="0 0 300 190" role="img" aria-label="The region under y = 2x + 1 from 1 to 4 is a trapezium" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20,166L292,166" stroke-opacity="0.6"/><path d="M50,176L50,14" stroke-opacity="0.6"/><text x="290" y="182" text-anchor="end" font-size="13" fill="currentColor" stroke="none">x</text><text x="43" y="24" text-anchor="end" font-size="13" fill="currentColor" stroke="none">y</text><path d="M98,121L101,119.1L104,117.2L107,115.4L110,113.5L113,111.6L116,109.8L119,107.9L122,106L125,104.1L128,102.2L131,100.4L134,98.5L137,96.6L140,94.8L143,92.9L146,91L149,89.1L152,87.2L155,85.4L158,83.5L161,81.6L164,79.8L167,77.9L170,76L173,74.1L176,72.2L179,70.4L182,68.5L185,66.6L188,64.8L191,62.9L194,61L197,59.1L200,57.2L203,55.4L206,53.5L209,51.6L212,49.8L215,47.9L218,46L221,44.1L224,42.2L227,40.4L230,38.5L233,36.6L236,34.8L239,32.9L242,31L242,166L98,166Z" class="uf" fill-opacity="0.16" stroke="none"/><rect x="165.5" y="76" width="9" height="90" fill="#E0B400" fill-opacity="0.85" stroke="none"/><path d="M35.6,160L153.2,86.5L270.8,13" class="u" stroke-width="2.4"/><path d="M98,166L98,121" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M242,166L242,31" stroke-dasharray="4 4" stroke-opacity="0.7"/><text x="98" y="182" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">1</text><text x="242" y="182" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">4</text><text x="90" y="143" text-anchor="end" font-size="13" fill="currentColor" stroke="none">3</text><text x="250" y="98.5" text-anchor="start" font-size="13" fill="currentColor" stroke="none">9</text><text x="188" y="43" text-anchor="end" font-size="13" fill="currentColor" stroke="none">y = 2x + 1</text></svg>
<figcaption>Parallel sides 3 and 9, distance 3 apart: area ½(3 + 9) × 3 = 18.</figcaption>
</figure>

$$\int_1^4(2x+1)\,dx=\left[x^2+x\right]_1^4=20-2=18$$

The same number. Now a curve that school geometry cannot do.

```ng-figure
id: ch08-third
title: The parabola takes one third
svg:
<svg viewBox="0 0 300 192" role="img" aria-label="The curve y = x squared splits the rectangle into one third and two thirds" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20,168L290,168" stroke-opacity="0.6"/><path d="M40,178L40,14" stroke-opacity="0.6"/><text x="288" y="184" text-anchor="end" font-size="13" fill="currentColor" stroke="none">x</text><text x="33" y="24" text-anchor="end" font-size="13" fill="currentColor" stroke="none">y</text><path d="M40,168L44.1,167.9L48.2,167.7L52.4,167.4L56.5,166.9L60.6,166.3L64.8,165.6L68.9,164.7L73,163.8L77.1,162.6L81.2,161.4L85.4,160L89.5,158.4L93.6,156.8L97.8,155L101.9,153.1L106,151L110.1,148.8L114.2,146.5L118.4,144L122.5,141.4L126.6,138.7L130.8,135.9L134.9,132.9L139,129.8L143.1,126.5L147.2,123.1L151.4,119.6L155.5,115.9L159.6,112.2L163.8,108.2L167.9,104.2L172,100L176.1,95.7L180.2,91.2L184.4,86.7L188.5,81.9L192.6,77.1L196.8,72.1L200.9,67L205,61.8L209.1,56.4L213.2,50.9L217.4,45.2L221.5,39.4L225.6,33.5L229.8,27.5L233.9,21.3L238,15L238,168L40,168Z" class="uf" fill-opacity="0.16" stroke="none"/><path d="M40,168L44.1,167.9L48.2,167.7L52.4,167.4L56.5,166.9L60.6,166.3L64.8,165.6L68.9,164.7L73,163.8L77.1,162.6L81.2,161.4L85.4,160L89.5,158.4L93.6,156.8L97.8,155L101.9,153.1L106,151L110.1,148.8L114.2,146.5L118.4,144L122.5,141.4L126.6,138.7L130.8,135.9L134.9,132.9L139,129.8L143.1,126.5L147.2,123.1L151.4,119.6L155.5,115.9L159.6,112.2L163.8,108.2L167.9,104.2L172,100L176.1,95.7L180.2,91.2L184.4,86.7L188.5,81.9L192.6,77.1L196.8,72.1L200.9,67L205,61.8L209.1,56.4L213.2,50.9L217.4,45.2L221.5,39.4L225.6,33.5L229.8,27.5L233.9,21.3L238,15L40,15Z" fill="#E0B400" fill-opacity="0.3" stroke="none"/><path d="M40,168L238,168L238,15L40,15Z" stroke-opacity="0.7"/><path d="M40,168L44.2,167.9L48.3,167.7L52.5,167.4L56.6,166.9L60.8,166.3L64.9,165.6L69.1,164.7L73.2,163.7L77.4,162.5L81.5,161.3L85.7,159.9L89.8,158.3L94,156.6L98.1,154.8L102.3,152.9L106.4,150.8L110.6,148.6L114.7,146.2L118.9,143.7L123,141.1L127.2,138.3L131.4,135.4L135.5,132.4L139.7,129.2L143.8,125.9L148,122.5L152.1,118.9L156.3,115.2L160.4,111.4L164.6,107.4L168.7,103.3L172.9,99.1L177,94.7L181.2,90.2L185.3,85.6L189.5,80.8L193.6,75.9L197.8,70.8L201.9,65.6L206.1,60.3L210.3,54.9L214.4,49.3L218.6,43.6L222.7,37.7L226.9,31.7L231,25.6L235.2,19.3L239.3,13" class="u" stroke-width="2.4"/><text x="238" y="184" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">a</text><text x="246" y="20" text-anchor="start" font-size="13" fill="currentColor" stroke="none">a²</text><text x="34" y="184" text-anchor="end" font-size="13" fill="currentColor" stroke="none">O</text></svg>
caption: The curve y = x² inside the rectangle of width a and height a².
part: 186, 134 | Under the curve | a³/3: one third of the rectangle.
part: 100, 80 | Above the curve | The other two thirds. Seen from the y-axis, this is the region under a square root.
```

The rectangle has area $a\times a^2=a^3$. The region under the curve has area

$$\int_0^ax^2\,dx=\frac{a^3}{3}$$

So a parabola always cuts its box into **one third and two thirds**. Keep this: it checks half the answers in this chapter.

```ng-numerical
id: num-area-parabola
title: Area under a parabola
question: Find the area bounded by the curve $y=x^2$, the $x$-axis and the lines $x=0$ and $x={{a}}$.
var: a | 1 | 6 | 1
answer: a^3/3
unit: sq. units
dp: 2
step: Area $=\displaystyle\int_0^{\,{{a}}\,}x^2\,dx=\left[\dfrac{x^3}{3}\right]_0^{\,{{a}}\,}$
step: $=\dfrac{\,{{a}}^3}{3}=$ **{{a^3/3:2}} sq. units**
```

```ng-graph
id: graph-power-share
title: What share of the box lies under the curve?
x: x | 0 | 1
y: height y | 0 | 1
curve: y = xⁿ | x^n
slider: n | $n$ | 0.5 | 6 | 0.5 | 2
preset: line | n=1
preset: parabola | n=2
preset: square root | n=0.5
note: The box is 1 by 1. The area under $y=x^n$ is $\dfrac{1}{n+1}$: a half for a line, a third for $n=2$, two thirds for a square root.
```

**In one breath:** For straight edges the integral repeats the old formulas. Under a parabola it gives one third of the box.

## The sleeping strip

*NCERT 8.2, Fig 8.2 · Exercise 8.1, Q 4*

Sometimes the region leans on the $y$-axis, between $y=c$ and $y=d$. Then let the strip lie down. It is $x$ long and $dy$ thick, so write the curve as $x$ in terms of $y$.

<figure class="fig" id="ch08-horizontal">
<svg viewBox="0 0 300 192" role="img" aria-label="Region between x squared = 4y and the y-axis from y = 2 to y = 4, with one horizontal strip" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20,170L290,170" stroke-opacity="0.6"/><path d="M40,180L40,14" stroke-opacity="0.6"/><text x="288" y="186" text-anchor="end" font-size="13" fill="currentColor" stroke="none">x</text><text x="33" y="24" text-anchor="end" font-size="13" fill="currentColor" stroke="none">y</text><path d="M40,102L158.8,102L161.2,99.2L163.6,96.3L166,93.5L168.3,90.7L170.6,87.8L172.8,85L175,82.2L177.2,79.3L179.3,76.5L181.4,73.7L183.5,70.8L185.5,68L187.5,65.2L189.5,62.3L191.4,59.5L193.4,56.7L195.3,53.8L197.1,51L199,48.2L200.8,45.3L202.7,42.5L204.5,39.7L206.2,36.8L208,34L40,34Z" class="uf" fill-opacity="0.16" stroke="none"/><rect x="40" y="63.5" width="145.5" height="9" fill="#E0B400" fill-opacity="0.85" stroke="none"/><path d="M40,170L43.7,169.9L47.4,169.7L51,169.4L54.7,169L58.4,168.4L62,167.7L65.7,166.8L69.4,165.8L73.1,164.7L76.8,163.5L80.4,162.1L84.1,160.6L87.8,159L91.5,157.2L95.1,155.4L98.8,153.3L102.5,151.2L106.2,148.9L109.8,146.5L113.5,144L117.2,141.3L120.9,138.5L124.5,135.6L128.2,132.5L131.9,129.3L135.6,126L139.2,122.6L142.9,119L146.6,115.3L150.2,111.4L153.9,107.5L157.6,103.4L161.3,99.1L164.9,94.8L168.6,90.3L172.3,85.7L176,80.9L179.6,76L183.3,71L187,65.9L190.7,60.6L194.4,55.2L198,49.7L201.7,44L205.4,38.2L209.1,32.3L212.7,26.2L216.4,20.1" class="u" stroke-width="2.4"/><path d="M40,102L158.8,102" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M40,34L208,34" stroke-dasharray="4 4" stroke-opacity="0.7"/><text x="32" y="106" text-anchor="end" font-size="13" fill="currentColor" stroke="none">2</text><text x="32" y="38" text-anchor="end" font-size="13" fill="currentColor" stroke="none">4</text><text x="113.5" y="58" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">x</text><text x="192" y="73" text-anchor="start" font-size="13" fill="currentColor" stroke="none">dy</text><text x="187" y="112.2" text-anchor="start" font-size="13" fill="currentColor" stroke="none">x² = 4y</text></svg>
<figcaption>Every strip starts on the y-axis and ends on the curve.</figcaption>
</figure>

:::formula Area with sleeping strips
$$A=\int_c^dx\,dy$$
Edges: the curve $x=g(y)$, the $y$-axis and the lines $y=c$, $y=d$.
:::

:::skeleton Worked example: horizontal strips (3 marks)
*Find the area of the region bounded by $x^2=4y$, the lines $y=2$ and $y=4$, and the $y$-axis in the first quadrant.*

In the first quadrant $x=2\sqrt y$ (sketch with a horizontal strip) [1]

$A=\displaystyle\int_2^42\sqrt y\,dy=2\left[\dfrac23y^{3/2}\right]_2^4$ [1]

$=\dfrac43\left(8-2\sqrt2\right)=\boxed{\dfrac{32-8\sqrt2}{3}\text{ sq. units}}$ [1]
:::

```ng-video
id: video-area-y-axis
title: Area between a curve and the y-axis
youtube: https://www.youtube.com/watch?v=6XqsLv0QDUE
channel: Khan Academy
note: Watch how $y=\dfrac{15}{x}$ is rewritten as $x=\dfrac{15}{y}$ before integrating in $dy$. Then draw a horizontal strip for the question below.
```

```ng-numerical
id: num-horizontal-strips
title: Integrate along the y-axis
question: Find the area bounded by the curve $y^2={{k}}x$, the $y$-axis and the lines $y={{c}}$ and $y={{d}}$.
var: k | 2 | 6 | 1
var: c | 1 | 2 | 1
var: d | 3 | 6 | 1
answer: (d^3-c^3)/(3*k)
unit: sq. units
dp: 2
step: Horizontal strip: length $x=\dfrac{y^2}{\,{{k}}\,}$, thickness $dy$.
step: $A=\displaystyle\int_{\,{{c}}\,}^{\,{{d}}\,}\dfrac{y^2}{\,{{k}}\,}\,dy=\dfrac{\,{{d}}^3-{{c}}^3}{\,{{3*k:0}}\,}$
step: $=$ **{{(d^3-c^3)/(3*k):2}} sq. units**
```

**In one breath:** The region leans on the $y$-axis: length $x$, thickness $dy$, limits read off the $y$-axis.

## Same region, two ways to cut

*NCERT Figs 8.5 and 8.6: one circle, both ways*

A region does not know how you cut it. Take the one bounded by $y^2=4x$, the $y$-axis and the line $y=3$.

<figure class="fig" id="ch08-twoways">
<svg viewBox="0 0 320 194" role="img" aria-label="The same region cut into sleeping strips on the left and standing strips on the right" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M10,150L148,150" stroke-opacity="0.6"/><path d="M24,160L24,16" stroke-opacity="0.6"/><path d="M24,150L24,150L24.2,145L24.7,140L25.5,135L26.8,130L28.3,125L30.2,120L32.4,115L35,110L37.9,105L41.2,100L44.8,95L48.8,90L53,85L57.7,80L62.7,75L68,70L73.7,65L79.7,60L86,55L92.8,50L99.8,45L107.2,40L114.9,35L123,30L24,30Z" class="uf" fill-opacity="0.16" stroke="none"/><rect x="24" y="65.5" width="44" height="9" fill="#E0B400" fill-opacity="0.85" stroke="none"/><path d="M24,150L24.2,145L24.7,140L25.5,135L26.8,130L28.3,125L30.2,120L32.4,115L35,110L37.9,105L41.2,100L44.8,95L48.8,90L53,85L57.7,80L62.7,75L68,70L73.7,65L79.7,60L86,55L92.8,50L99.8,45L107.2,40L114.9,35L123,30L131.4,25L140.2,20" class="u" stroke-width="2.4"/><path d="M24,30L142.8,30" stroke-dasharray="4 4" stroke-opacity="0.7"/><text x="18" y="34" text-anchor="end" font-size="13" fill="currentColor" stroke="none">3</text><text x="76" y="182" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">∫ y²/4 dy</text><path d="M172,150L310,150" stroke-opacity="0.6"/><path d="M186,160L186,16" stroke-opacity="0.6"/><path d="M186,150L186,150L186.2,145L186.7,140L187.5,135L188.8,130L190.3,125L192.2,120L194.4,115L197,110L199.9,105L203.2,100L206.8,95L210.8,90L215,85L219.7,80L224.7,75L230,70L235.7,65L241.7,60L248,55L254.8,50L261.8,45L269.2,40L276.9,35L285,30L186,30Z" class="uf" fill-opacity="0.16" stroke="none"/><rect x="225.5" y="30" width="9" height="40" fill="#E0B400" fill-opacity="0.85" stroke="none"/><path d="M186,150L186.2,145L186.7,140L187.5,135L188.8,130L190.3,125L192.2,120L194.4,115L197,110L199.9,105L203.2,100L206.8,95L210.8,90L215,85L219.7,80L224.7,75L230,70L235.7,65L241.7,60L248,55L254.8,50L261.8,45L269.2,40L276.9,35L285,30L293.4,25L302.2,20" class="u" stroke-width="2.4"/><path d="M186,30L304.8,30" stroke-dasharray="4 4" stroke-opacity="0.7"/><text x="180" y="34" text-anchor="end" font-size="13" fill="currentColor" stroke="none">3</text><text x="238" y="182" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">∫ (3 − 2√x) dx</text></svg>
<figcaption>Left: strips lie down, from 0 to the curve. Right: strips stand, from the curve up to y = 3.</figcaption>
</figure>

**Sleeping:** $\displaystyle\int_0^3\dfrac{y^2}{4}\,dy=\dfrac{27}{12}=\dfrac94$.

**Standing:** the strip goes from the curve up to 3, so its height is $3-2\sqrt x$. The curve meets $y=3$ at $x=\dfrac94$.

$$\begin{aligned}\int_0^{9/4}(3-2\sqrt x)\,dx&=\frac{27}{4}-\frac43\cdot\frac{27}{8}\\&=\frac{27}{4}-\frac92=\frac94\end{aligned}$$

Same area, more work. Choose the cut in which *every* strip begins and ends on the same two edges.

```ng-compare
id: standing-vs-sleeping
title: Which strip?
cols: Standing | Sleeping
row: Area | $\int y\,dx$ | $\int x\,dy$
row: Leans on | the $x$-axis | the $y$-axis
row: Limits | $x$-values | $y$-values
row: Solve for | $y$ | $x$
```

```ng-explain
id: explain-choose-strip
prompt: In two lines, say which strip you would use for the region between $x^2=y$ and the line $y=9$ in the first quadrant, and why.
lines: 2
answer: Sleeping strips: each one starts on the y-axis and ends on the curve, so the area is ∫√y dy from 0 to 9 = 18. Standing strips also work, with height 9 − x².
```

**In one breath:** Both cuts give one area. Pick the one whose strips keep the same two ends.

## A quarter of the circle, four times

*NCERT Example 1, Figs 8.5 and 8.6*

A circle about the [[origin]] is the same in all four quadrants. That is [[symmetry]], and it saves work: find one quarter, where $y$ is positive, and take it four times.

<figure class="fig" id="ch08-circle">
<svg viewBox="0 0 300 200" role="img" aria-label="A circle with the first quadrant shaded and one standing strip" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M40,100L270,100" stroke-opacity="0.6"/><path d="M150,194L150,6" stroke-opacity="0.6"/><text x="268" y="116" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">x</text><path d="M150,100L234,100L233.9,95.6L233.5,91.2L233,86.9L232.2,82.5L231.1,78.3L229.9,74L228.4,69.9L226.7,65.8L224.8,61.9L222.7,58L220.4,54.3L218,50.6L215.3,47.1L212.4,43.8L209.4,40.6L206.2,37.6L202.9,34.7L199.4,32L195.7,29.6L192,27.3L188.1,25.2L184.2,23.3L180.1,21.6L176,20.1L171.7,18.9L167.5,17.8L163.1,17L158.8,16.5L154.4,16.1L150,16Z" class="uf" fill-opacity="0.16" stroke="none"/><rect x="192.2" y="29.8" width="8" height="70.2" fill="#E0B400" fill-opacity="0.85" stroke="none"/><circle cx="150" cy="100" r="84" class="u" stroke-width="2.4"/><text x="143" y="116" text-anchor="end" font-size="13" fill="currentColor" stroke="none">O</text><text x="241" y="116" text-anchor="start" font-size="13" fill="currentColor" stroke="none">a</text><text x="217.2" y="28.8" text-anchor="start" font-size="13" fill="currentColor" stroke="none">y = √(a² − x²)</text><text x="196.2" y="116" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">dx</text></svg>
<figcaption>One strip in the first quadrant: height √(a² − x²), width dx.</figcaption>
</figure>

One integral appears every time. You met it in Ch 7 as a triangle plus a slice of the circle:

:::formula The integral behind every circle
$$\begin{aligned}\int\sqrt{a^2-x^2}\,dx&=\frac x2\sqrt{a^2-x^2}\\ &\quad+\frac{a^2}{2}\sin^{-1}\frac xa+C\end{aligned}$$
:::

$$\begin{aligned}A&=4\int_0^a\sqrt{a^2-x^2}\,dx\\&=4\left[0+\frac{a^2}{2}\cdot\frac\pi2-0\right]=\pi a^2\end{aligned}$$

At $x=a$ the root is 0. At $x=0$ everything is 0. Only one term lives, so the last step is one line.

```ng-derive
id: derive-circle-area
title: The area of a circle
prompt: Using integration, prove that the area enclosed by $x^2+y^2=a^2$ is $\pi a^2$.
time: 6
check: Sketch with the first quadrant shaded and one strip; $y=\sqrt{a^2-x^2}$ | 1
check: "By symmetry", area $=4\displaystyle\int_0^a\sqrt{a^2-x^2}\,dx$ | 1
check: $\left[\dfrac x2\sqrt{a^2-x^2}+\dfrac{a^2}{2}\sin^{-1}\dfrac xa\right]_0^a$ | 1.5
check: $4\cdot\dfrac{a^2}{2}\cdot\dfrac\pi2=\pi a^2$ sq. units | 1.5
```

```ng-video
id: video-half-circle
title: See the circle before you integrate
youtube: https://www.youtube.com/watch?v=hTTDI49LhjE
channel: Khan Academy
note: Pause when $y=\sqrt{9-x^2}$ appears and sketch it. Then get the same $\dfrac{9\pi}{2}$ with the formula above.
```

```ng-numerical
id: num-quarter-circle
title: One quadrant only
question: Find the area in the first quadrant enclosed by $x^2+y^2={{a^2:0}}$ and the axes.
var: a | 2 | 9 | 1
answer: pi*a^2/4
unit: sq. units
dp: 2
step: $\displaystyle\int_0^{ {{a}} }\sqrt{ {{a^2:0}}-x^2}\,dx=\dfrac{ {{a^2:0}} }{2}\sin^{-1}1$
step: $=\dfrac{ {{a^2:0}}\,\pi}{4}=$ **{{pi*a^2/4:2}} sq. units**
```

**In one breath:** One quadrant, the $\sqrt{a^2-x^2}$ formula, times 4. Write "by symmetry".

## A strip can be a ring

*Beyond the book: a second proof*

Who said strips must be straight? Cut the disc into thin rings. A ring of [[radius]] $r$, opened out, is a strip $2\pi r$ long and $dr$ wide.

<figure class="fig" id="ch08-rings">
<svg viewBox="0 0 330 196" role="img" aria-label="A disc cut into rings. One ring of radius r and width dr opens into a strip of length 2 pi r" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="86" cy="96" r="72" class="u" stroke-width="2.4"/><circle cx="86" cy="96" r="12" stroke-opacity="0.35"/><circle cx="86" cy="96" r="24" stroke-opacity="0.35"/><circle cx="86" cy="96" r="36" stroke-opacity="0.35"/><circle cx="86" cy="96" r="60" stroke-opacity="0.35"/><circle cx="86" cy="96" r="48" stroke="#E0B400" stroke-width="8"/><path d="M86,96L51.9,61.9"/><text x="76" y="72" text-anchor="start" font-size="13" fill="currentColor" stroke="none">r</text><text x="86" y="188" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">radius a</text><path d="M172,96H190M184,91L190,96L184,101"/><rect x="206" y="92" width="112" height="8" fill="#E0B400" fill-opacity="0.85" stroke="none"/><text x="262" y="82" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">2πr long</text><text x="262" y="120" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">dr wide</text></svg>
<figcaption>A thin ring opens into a thin strip.</figcaption>
</figure>

$$A=\int_0^a2\pi r\,dr=\pi a^2$$

No square roots at all. The two integrals look nothing alike, and they must agree, because the disc is one disc.

```ng-video
id: video-rings
title: Rings, strips and the idea of an integral
youtube: https://www.youtube.com/watch?v=WUvTyaaNkzM
channel: 3Blue1Brown
note: The first minutes open a disc into rings. Pause there, draw five rings as five strips side by side, and find the triangle they make.
```

```ng-numerical
id: num-ring
title: A path round a pond
question: A round pond has radius {{b}} m. A path runs all round it, and its outer edge has radius {{a}} m. Find the area of the path.
var: b | 2 | 6 | 1
var: a | 7 | 12 | 1
answer: pi*(a^2-b^2)
unit: m²
dp: 1
step: Rings from $r={{b}}$ to $r={{a}}$: $\displaystyle\int_{ {{b}} }^{ {{a}} }2\pi r\,dr=\pi\left[r^2\right]_{ {{b}} }^{ {{a}} }$
step: $=\pi({{a^2:0}}-{{b^2:0}})=$ **{{pi*(a^2-b^2):1}} m²**
```

An area between two circles with one centre is called an [[annulus]].

**In one breath:** Any thin piece whose area you know will do. A ring gives $2\pi r\,dr$, and the disc gives $\pi a^2$ again.

## The ellipse is a squashed circle

*NCERT Example 2 · Exercise 8.1, Q 1, 2*

Press a circle down evenly and it becomes an ellipse. Every strip keeps its width and loses the same share of its height.

<figure class="fig" id="ch08-ellipse">
<svg viewBox="0 0 300 204" role="img" aria-label="The ellipse with semi-axes 6 and 4 inside the circle of radius 6. At the same x the strip is two thirds as tall" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M36,102L276,102" stroke-opacity="0.6"/><path d="M150,200L150,4" stroke-opacity="0.6"/><text x="274" y="118" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">x</text><circle cx="150" cy="102" r="90" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M150,42L151.9,42L153.8,42.1L155.6,42.1L157.5,42.2L159.4,42.3L161.2,42.5L163.1,42.6L165,42.8L166.9,43.1L168.8,43.3L170.6,43.6L172.5,43.9L174.4,44.2L176.2,44.6L178.1,45L180,45.4L181.9,45.9L183.8,46.4L185.6,46.9L187.5,47.5L189.4,48L191.2,48.7L193.1,49.3L195,50L196.9,50.8L198.8,51.6L200.6,52.4L202.5,53.3L204.4,54.2L206.2,55.2L208.1,56.2L210,57.3L211.9,58.4L213.8,59.6L215.6,60.9L217.5,62.3L219.4,63.8L221.2,65.3L223.1,67L225,68.8L226.9,70.8L228.8,73L230.6,75.3L232.5,78L234.4,81.1L236.2,84.9L238.1,89.8L240,102L240,102L150,102Z" class="uf" fill-opacity="0.16" stroke="none"/><rect x="191" y="24.1" width="8" height="26" stroke="#E0B400" stroke-width="1.2"/><rect x="191" y="50" width="8" height="52" fill="#E0B400" fill-opacity="0.85" stroke="none"/><ellipse cx="150" cy="102" rx="90" ry="60" class="u" stroke-width="2.4"/><text x="143" y="118" text-anchor="end" font-size="13" fill="currentColor" stroke="none">O</text><text x="247" y="118" text-anchor="start" font-size="13" fill="currentColor" stroke="none">6</text><text x="143" y="37" text-anchor="end" font-size="13" fill="currentColor" stroke="none">4</text><text x="195" y="118" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">dx</text><text x="216" y="21" text-anchor="start" font-size="12" fill="currentColor" stroke="none">radius 6</text></svg>
<figcaption>x²/36 + y²/16 = 1 inside the circle of radius 6. At every x the ellipse is 4/6 as tall.</figcaption>
</figure>

From $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1$ we get $y=\dfrac ba\sqrt{a^2-x^2}$: the circle's height times $\dfrac ba$. So the area is the circle's area times $\dfrac ba$:

$$\frac ba\times\pi a^2=\pi ab$$

:::skeleton Worked example: area of an ellipse (5 marks)
*Using integration, find the area enclosed by the ellipse $\dfrac{x^2}{36}+\dfrac{y^2}{16}=1$.*

Labelled figure with the first quadrant shaded and a standing strip [1]

In the first quadrant $y=\dfrac23\sqrt{36-x^2}$. By symmetry about both axes, area $=4\displaystyle\int_0^6\dfrac23\sqrt{36-x^2}\,dx$ [1]

$=\dfrac83\left[\dfrac x2\sqrt{36-x^2}+18\sin^{-1}\dfrac x6\right]_0^6$ [1½]

$=\dfrac83\left[0+18\cdot\dfrac\pi2-0\right]=\boxed{24\pi\text{ sq. units}}$ [1½]
:::

:::tip Which number is a?
$a^2$ is the number under $x^2$, even when it is the smaller one. In $\dfrac{x^2}{4}+\dfrac{y^2}{25}=1$ the [[semi-axis]] along $x$ is 2, so $x$ runs only to 2.
:::

```ng-numerical
id: num-ellipse-area
title: Area of an ellipse
question: Find the area enclosed by the ellipse $\dfrac{x^2}{\,{{a^2:0}}\,}+\dfrac{y^2}{\,{{b^2:0}}\,}=1$.
var: a | 3 | 6 | 1
var: b | 1 | 2 | 1
answer: pi*a*b
unit: sq. units
dp: 2
step: Here $a={{a}}$, $b={{b}}$. Area $=4\displaystyle\int_0^{\,{{a}}\,}\dfrac{\,{{b}}\,}{\,{{a}}\,}\sqrt{\,{{a^2:0}}-x^2}\,dx$
step: $=\pi ab=\pi\times{{a}}\times{{b}}=$ **{{pi*a*b:2}} sq. units** (in the exam, show the integration)
```

```ng-draw
id: draw-ellipse
title: Sketch the ellipse with the first quadrant shaded
svg: ref: notes#ch08-ellipse
time: 3
```

**In one breath:** An ellipse is a circle with every strip cut to $\dfrac ba$ of its height, so $\pi a^2$ becomes $\pi ab$. In the exam, show the integral.

## Below the axis, and across it

*NCERT Remark, Figs 8.3 and 8.4 · Examples 3, 4 · Miscellaneous, Q 3, 4*

Below the $x$-axis $y$ is negative, so $y\,dx$ is negative too. The strip still covers real paper. Its height is $-y$, that is, the [[modulus|absolute-value]].

```ng-figure
id: ch08-cross
title: A strip that turns over
svg:
<svg viewBox="0 0 300 190" role="img" aria-label="The line y = 2x − 3 from 0 to 4: a triangle below the axis and a larger one above it" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M16,104L292,104" stroke-opacity="0.6"/><path d="M34,178L34,12" stroke-opacity="0.6"/><path d="M34,146L35.8,145.1L37.6,144.2L39.4,143.4L41.2,142.5L43.1,141.6L44.9,140.8L46.7,139.9L48.5,139L50.3,138.1L52.1,137.2L53.9,136.4L55.8,135.5L57.6,134.6L59.4,133.8L61.2,132.9L63,132L64.8,131.1L66.6,130.2L68.4,129.4L70.2,128.5L72.1,127.6L73.9,126.8L75.7,125.9L77.5,125L79.3,124.1L81.1,123.2L82.9,122.4L84.8,121.5L86.6,120.6L88.4,119.8L90.2,118.9L92,118L93.8,117.1L95.6,116.2L97.4,115.4L99.2,114.5L101.1,113.6L102.9,112.8L104.7,111.9L106.5,111L108.3,110.1L110.1,109.2L111.9,108.4L113.8,107.5L115.6,106.6L117.4,105.8L119.2,104.9L121,104L121,104L34,104Z" fill="#E0B400" fill-opacity="0.45" stroke="none"/><path d="M121,104L124,102.5L127,101.1L130.1,99.6L133.1,98.2L136.1,96.7L139.1,95.2L142.1,93.8L145.2,92.3L148.2,90.9L151.2,89.4L154.2,88L157.2,86.5L160.3,85L163.3,83.6L166.3,82.1L169.3,80.7L172.4,79.2L175.4,77.8L178.4,76.3L181.4,74.8L184.4,73.4L187.5,71.9L190.5,70.5L193.5,69L196.5,67.5L199.5,66.1L202.6,64.6L205.6,63.2L208.6,61.7L211.6,60.2L214.6,58.8L217.7,57.3L220.7,55.9L223.7,54.4L226.7,53L229.8,51.5L232.8,50L235.8,48.6L238.8,47.1L241.8,45.7L244.9,44.2L247.9,42.8L250.9,41.3L253.9,39.8L256.9,38.4L260,36.9L263,35.5L266,34L266,104L121,104Z" class="uf" fill-opacity="0.16" stroke="none"/><path d="M34,146L157.2,86.5L280.5,27" class="u" stroke-width="2.4"/><path d="M266,104L266,34" stroke-dasharray="4 4" stroke-opacity="0.7"/><text x="273" y="69" text-anchor="start" font-size="13" fill="currentColor" stroke="none">5</text><text x="266" y="120" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">4</text><text x="129" y="120" text-anchor="start" font-size="13" fill="currentColor" stroke="none">3/2</text><text x="27" y="150" text-anchor="end" font-size="13" fill="currentColor" stroke="none">−3</text><text x="184.8" y="45.2" text-anchor="end" font-size="13" fill="currentColor" stroke="none">y = 2x − 3</text><text x="288" y="98" text-anchor="end" font-size="13" fill="currentColor" stroke="none">x</text></svg>
caption: y = 2x − 3 from x = 0 to x = 4. The strip turns over at x = 3/2.
part: 56, 122 | Below the axis | The integral is −9/4. The area is 9/4.
part: 226, 82 | Above the axis | Integral and area are both 25/4.
```

:::skeleton Worked example: a line that crosses the axis (3 marks)
*Find the area bounded by the line $y=2x-3$, the $x$-axis and the lines $x=0$ and $x=4$.*

Sketch. The line meets the $x$-axis at $x=\dfrac32$: below it before, above it after [1]

$$\begin{aligned}A&=\left|\int_0^{3/2}(2x-3)\,dx\right|\\&\quad+\int_{3/2}^4(2x-3)\,dx\end{aligned}$$

Two parts, modulus on the first [1]

$=\left|-\dfrac94\right|+\dfrac{25}{4}=\boxed{\dfrac{17}{2}\text{ sq. units}}$ [1]
:::

:::tip Integrating straight across
$\displaystyle\int_0^4(2x-3)\,dx=4$. That is $\dfrac{25}{4}-\dfrac94$: the two parts have fought each other. Find the crossing first, and split there.
:::

With $\sin x$ and $\cos x$ this is the whole question. Each full arch has area 2, on either side of the axis.

```ng-graph
id: graph-sine-area
title: Area is not always the integral
x: x | 0 | 6.2832
y: height y | -3 | 3
curve: y = a sin x | a*sin(x)
slider: a | $a$ | 1 | 3 | 0.5 | 1
preset: y = sin x | a=1
note: From $0$ to $2\pi$ the integral of $\sin x$ is 0, but the area is $2+2=4$: the part below the axis is counted with its modulus.
```

```ng-video
id: video-negative-area
title: When the integral comes out negative
youtube: https://www.youtube.com/watch?v=MM0FTzvedH4
channel: Khan Academy
note: The video uses $y=\cos x$, which is below the axis from $\dfrac\pi2$ to $\dfrac{3\pi}{2}$. Then find on paper the area between $y=\cos x$ and the axis from $0$ to $2\pi$ (it is 4, not 0).
```

```ng-mnemonic
id: area-is-never-negative
title: Below the axis
trick: **Area never goes negative: split and take the modulus**
meaning: Where the curve is below the $x$-axis, the integral comes out negative; take its absolute value before adding.
meaning: Where there is a corner (a modulus), split the integral at the corner.
prompt: The integral for part of a region comes out as −2. What do you add to the area?
```

```ng-numerical
id: num-split-at-the-axis
title: Split where it crosses
question: Find the area between the curve $y=x^2-{{a^2:0}}$ and the $x$-axis from $x=0$ to $x={{2*a:0}}$.
var: a | 1 | 4 | 1
answer: 2*a^3
unit: sq. units
dp: 2
step: The curve crosses the axis at $x={{a}}$: below it before, above it after.
step: From $0$ to ${{a}}$ the integral is ${{-2*a^3/3:2}}$, so this piece has area ${{2*a^3/3:2}}$.
step: From ${{a}}$ to ${{2*a:0}}$ the integral is ${{4*a^3/3:2}}$.
step: Area $={{2*a^3/3:2}}+{{4*a^3/3:2}}=$ **{{2*a^3:2}} sq. units** (integrating straight across gives only ${{2*a^3/3:2}}$)
```

**In one breath:** Put $y=0$ first. Split at every crossing inside the [[interval]], and add the sizes.

## A corner: two formulas in one graph

*NCERT Miscellaneous Exercise, Q 2, 5*

$|x-2|$ never goes below the axis, but its formula changes at the corner. Left of the corner the strip is $2-x$ tall. Right of it, $x-2$.

<figure class="fig" id="ch08-mod">
<svg viewBox="0 0 300 176" role="img" aria-label="The graph of y = |x − 2| from −1 to 4: two triangles" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20,152L292,152" stroke-opacity="0.6"/><path d="M84,164L84,10" stroke-opacity="0.6"/><path d="M38,26L107,89L176,152L176,152L38,152Z" class="uf" fill-opacity="0.16" stroke="none"/><path d="M176,152L222,110L268,68L268,152L176,152Z" fill="#E0B400" fill-opacity="0.45" stroke="none"/><path d="M28.8,17.6L176,152L281.8,55.4" class="u" stroke-width="2.4"/><path d="M38,152L38,26" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M268,152L268,68" stroke-dasharray="4 4" stroke-opacity="0.7"/><text x="38" y="168" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">−1</text><text x="176" y="168" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">2</text><text x="268" y="168" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">4</text><text x="32" y="89" text-anchor="end" font-size="13" fill="currentColor" stroke="none">3</text><text x="275" y="110" text-anchor="start" font-size="13" fill="currentColor" stroke="none">2</text><text x="111.6" y="42.8" text-anchor="start" font-size="13" fill="currentColor" stroke="none">y = 2 − x</text><text x="226.6" y="80.6" text-anchor="end" font-size="13" fill="currentColor" stroke="none">y = x − 2</text></svg>
<figcaption>y = |x − 2| from −1 to 4: triangles of area 9/2 and 2.</figcaption>
</figure>

:::skeleton Worked example: area under a modulus graph (3 marks)
*Sketch $y=|x-2|$ and find the area under it from $x=-1$ to $x=4$.*

Sketch: a V with its corner at $(2,0)$; $y=2-x$ for $x<2$ and $y=x-2$ for $x\ge2$ [1]

$A=\displaystyle\int_{-1}^{2}(2-x)\,dx+\int_{2}^{4}(x-2)\,dx$ [1]

$=\dfrac92+2=\boxed{\dfrac{13}{2}\text{ sq. units}}$ [1]
:::

The curve $y=x|x|$ hides both troubles. It is $-x^2$ to the left of 0 and $x^2$ to the right. The formula changes at 0, and so does the side of the axis.

```ng-fill
id: fill-where-to-split
title: Where do you split?
cols: Curve and range | Split at, then the area
row: $y=\lvert x+1\rvert$, $-3$ to $1$ | [[$-1$; $2+2=4$]]
row: $y=x\lvert x\rvert$, $-2$ to $2$ | [[$0$; $\frac83+\frac83=\frac{16}{3}$]]
row: $y=\cos x$, $0$ to $\pi$ | [[$\frac\pi2$; $1+1=2$]]
row: $y=x^3$, $-1$ to $2$ | [[$0$; $\frac14+4=\frac{17}{4}$]]
row: $y=x^2$, $-1$ to $2$ | [[no split: never below; $3$]]
```

**In one breath:** A corner changes the formula, a crossing changes the sign. Split at both.

## A line cuts off a slice

*Lines and arcs of circles: the book's promise in 8.1*

How much of a round window lies to one side of a straight bar? The piece between a [[chord]] and the arc is a [[segment|circular-segment]].

<figure class="fig" id="ch08-segment">
<svg viewBox="0 0 300 200" role="img" aria-label="The circle of radius 4 cut by the line x = 2, with the smaller part shaded" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M26,100L292,100" stroke-opacity="0.6"/><path d="M120,194L120,8" stroke-opacity="0.6"/><path d="M162,27.3L162.9,27.8L163.8,28.3L164.6,28.8L165.5,29.4L166.4,30L167.2,30.5L168.1,31.2L169,31.8L169.9,32.4L170.8,33.1L171.6,33.7L172.5,34.4L173.4,35.1L174.2,35.9L175.1,36.6L176,37.4L176.9,38.2L177.8,39L178.6,39.8L179.5,40.7L180.4,41.6L181.2,42.5L182.1,43.5L183,44.4L183.9,45.4L184.8,46.5L185.6,47.6L186.5,48.7L187.4,49.8L188.2,51L189.1,52.3L190,53.6L190.9,54.9L191.8,56.3L192.6,57.8L193.5,59.3L194.4,61L195.2,62.7L196.1,64.5L197,66.4L197.9,68.5L198.8,70.8L199.6,73.2L200.5,76L201.4,79.2L202.2,82.9L203.1,87.9L204,100L204,100L203.1,112.1L202.2,117.1L201.4,120.8L200.5,124L199.6,126.8L198.8,129.2L197.9,131.5L197,133.6L196.1,135.5L195.2,137.3L194.4,139L193.5,140.7L192.6,142.2L191.8,143.7L190.9,145.1L190,146.4L189.1,147.7L188.2,149L187.4,150.2L186.5,151.3L185.6,152.4L184.8,153.5L183.9,154.6L183,155.6L182.1,156.5L181.2,157.5L180.4,158.4L179.5,159.3L178.6,160.2L177.8,161L176.9,161.8L176,162.6L175.1,163.4L174.2,164.1L173.4,164.9L172.5,165.6L171.6,166.3L170.8,166.9L169.9,167.6L169,168.2L168.1,168.8L167.2,169.5L166.4,170L165.5,170.6L164.6,171.2L163.8,171.7L162.9,172.2L162,172.7Z" class="uf" fill-opacity="0.16" stroke="none"/><rect x="176.9" y="42.1" width="8" height="57.9" fill="#E0B400" fill-opacity="0.85" stroke="none"/><circle cx="120" cy="100" r="84" class="u" stroke-width="2.4"/><path d="M162,10L162,192"/><text x="169" y="20" text-anchor="start" font-size="13" fill="currentColor" stroke="none">x = 2</text><text x="113" y="116" text-anchor="end" font-size="13" fill="currentColor" stroke="none">O</text><text x="211" y="116" text-anchor="start" font-size="13" fill="currentColor" stroke="none">4</text><text x="191.4" y="34.9" text-anchor="start" font-size="12" fill="currentColor" stroke="none">y = √(16 − x²)</text></svg>
<figcaption>x² + y² = 16 cut by x = 2. The strips run from x = 2 to x = 4.</figcaption>
</figure>

:::skeleton Worked example: the smaller part of a circle (5 marks)
*Find the area of the smaller part of the circle $x^2+y^2=16$ cut off by the line $x=2$.*

Sketch; the part lies between $x=2$ and $x=4$, and is symmetric about the $x$-axis [1]

$A=2\displaystyle\int_2^4\sqrt{16-x^2}\,dx$ [1]

$=2\left[\dfrac x2\sqrt{16-x^2}+8\sin^{-1}\dfrac x4\right]_2^4$ [1]

$=2\left[4\pi-\left(2\sqrt3+\dfrac{4\pi}{3}\right)\right]$ [1]

$=\boxed{\left(\dfrac{16\pi}{3}-4\sqrt3\right)\text{ sq. units}}$ [1]
:::

:::tip The lower limit is not zero now
At $x=2$ both terms are alive. The root term is $2\sqrt3$, and $8\sin^{-1}\dfrac12$ is $\dfrac{4\pi}{3}$ here. Work them out one by one, in a bracket.
:::

```ng-numerical
id: num-segment
title: Cut at half the radius
question: Find the area of the smaller part of $x^2+y^2={{4*h^2:0}}$ cut off by the line $x={{h}}$.
var: h | 1 | 6 | 1
answer: h^2*(4*pi/3-sqrt(3))
unit: sq. units
dp: 2
step: The radius is ${{2*h:0}}$, so $A=2\displaystyle\int_{ {{h}} }^{ {{2*h:0}} }\sqrt{ {{4*h^2:0}}-x^2}\,dx$.
step: $\sin^{-1}\dfrac12=\dfrac\pi6$, which leaves $A={{h^2:0}}\left(\dfrac{4\pi}{3}-\sqrt3\right)$.
step: $=$ **{{h^2*(4*pi/3-sqrt(3)):2}} sq. units**
```

**In one breath:** Integrate from the line to the edge of the circle, double it, and keep both terms at the lower limit.

## When the top of the strip changes

*Line and circle in one region*

Slide a strip across this region. At first its top is on the line. After the crossing, its top is on the circle. Two tops, two integrals.

<figure class="fig" id="ch08-circle-line">
<svg viewBox="0 0 320 180" role="img" aria-label="First quadrant region bounded by the x axis, the line x equals root 3 times y and the circle x squared plus y squared equals 4">
<line x1="20" y1="150" x2="305" y2="150" stroke="currentColor" stroke-width="1"/>
<line x1="70" y1="10" x2="70" y2="170" stroke="currentColor" stroke-width="1"/>
<text x="297" y="164" font-size="12" fill="currentColor">x</text>
<text x="56" y="20" font-size="12" fill="currentColor">y</text>
<polygon points="70,150 177.4,88.0 177.4,88.0 178.2,89.5 179.0,91.0 179.9,92.5 180.7,94.1 181.5,95.8 182.4,97.6 183.2,99.4 184.0,101.3 184.9,103.3 185.7,105.4 186.5,107.6 187.4,110.0 188.2,112.5 189.0,115.2 189.8,118.2 190.7,121.5 191.5,125.3 192.3,129.8 193.2,135.7 194.0,150.0" fill="#6A3FA0" opacity="0.2"/>
<polyline points="70.0,26.0 72.1,26.0 74.1,26.1 76.2,26.2 78.3,26.3 80.3,26.4 82.4,26.6 84.5,26.8 86.5,27.1 88.6,27.4 90.7,27.7 92.7,28.1 94.8,28.5 96.9,28.9 98.9,29.4 101.0,29.9 103.1,30.5 105.1,31.1 107.2,31.7 109.3,32.4 111.3,33.1 113.4,33.8 115.5,34.6 117.5,35.5 119.6,36.4 121.7,37.3 123.7,38.2 125.8,39.3 127.9,40.3 129.9,41.4 132.0,42.6 134.1,43.8 136.1,45.1 138.2,46.4 140.3,47.8 142.3,49.3 144.4,50.8 146.5,52.4 148.5,54.0 150.6,55.8 152.7,57.6 154.7,59.5 156.8,61.4 158.9,63.5 160.9,65.7 163.0,68.0 165.1,70.4 167.1,72.9 169.2,75.6 171.3,78.4 173.3,81.5 175.4,84.7 177.5,88.1 179.5,91.9 181.6,95.9 183.7,100.4 185.7,105.5 187.8,111.3 189.9,118.3 191.9,127.5 194.0,150.0" fill="none" stroke="#6A3FA0" stroke-width="2.5"/>
<line x1="70" y1="150" x2="231.2" y2="56.9" stroke="currentColor" stroke-width="1.5"/>
<line x1="177.4" y1="150" x2="177.4" y2="88.0" stroke="currentColor" stroke-width="1" stroke-dasharray="4 3"/>
<circle cx="177.4" cy="88.0" r="3.5" fill="#E0B400"/>
<text x="189.38715006927038" y="104" font-size="12" fill="currentColor">(√3, 1)</text><text x="169.38715006927038" y="164" font-size="12" fill="currentColor">√3</text><text x="192" y="164" font-size="12" fill="currentColor">2</text><text x="58" y="164" font-size="12" fill="currentColor">O</text><text x="221.9" y="81.8" font-size="12" fill="currentColor">x = √3 y</text><text x="205" y="24" font-size="12" fill="#6A3FA0">x² + y² = 4</text>
</svg>
<figcaption>The line meets the circle at (√3, 1). Left of the dashed line the top boundary is the line; right of it, the circle.</figcaption>
</figure>

:::skeleton Worked example: a line and a circle (5 marks)
*Find the area of the region in the first quadrant enclosed by the circle $x^2+y^2=4$, the line $x=\sqrt3\,y$ and the $x$-axis.*

Sketch; solving $x=\sqrt3y$ with $x^2+y^2=4$ gives $4y^2=4$, so they meet at $(\sqrt3,1)$ [1]

$A=\displaystyle\int_0^{\sqrt3}\dfrac{x}{\sqrt3}\,dx+\int_{\sqrt3}^2\sqrt{4-x^2}\,dx$ [1]

$=\left[\dfrac{x^2}{2\sqrt3}\right]_0^{\sqrt3}+\left[\dfrac x2\sqrt{4-x^2}+2\sin^{-1}\dfrac x2\right]_{\sqrt3}^2$ [1]

$=\dfrac{\sqrt3}{2}+\left(\pi-\dfrac{\sqrt3}{2}-\dfrac{2\pi}{3}\right)$ [1]

$=\boxed{\dfrac\pi3\text{ sq. units}}$ [1]
:::

**Check it:** the line makes $30^\circ$ with the $x$-axis. So the region is a [[sector]] of $30^\circ$, one twelfth of the disc: $\dfrac{4\pi}{12}=\dfrac\pi3$. The same check works for every line through the centre.

```ng-derive
id: derive-circle-line-area
title: Circle, line and axis
prompt: Find the area of the region in the first quadrant enclosed by the $x$-axis, the line $x=\sqrt3\,y$ and the circle $x^2+y^2=4$.
time: 8
check: Sketch with the region shaded; point of intersection $(\sqrt3,1)$ | 1
check: Area $=\displaystyle\int_0^{\sqrt3}\dfrac{x}{\sqrt3}\,dx+\int_{\sqrt3}^{2}\sqrt{4-x^2}\,dx$ | 1.5
check: First integral $=\dfrac{\sqrt3}{2}$; second $=\left[\dfrac x2\sqrt{4-x^2}+2\sin^{-1}\dfrac x2\right]_{\sqrt3}^{2}=\dfrac\pi3-\dfrac{\sqrt3}{2}$ | 1.5
check: Area $=\dfrac\pi3$ sq. units | 1
```

```ng-draw
id: draw-circle-line
title: Sketch the circle, the line and the shaded region
svg: ref: notes#ch08-circle-line
time: 3
```

```ng-numerical
id: num-line-circle
title: The line y = x and a circle
question: Find the area in the first quadrant enclosed by the $x$-axis, the line $y=x$ and the circle $x^2+y^2={{2*p^2:0}}$.
var: p | 1 | 6 | 1
answer: pi*p^2/4
unit: sq. units
dp: 2
step: They meet where $2x^2={{2*p^2:0}}$, at $x={{p}}$.
step: Under the line, 0 to ${{p}}$: $\dfrac{ {{p^2:0}} }{2}$.
step: Under the circle, from ${{p}}$ to the edge: $\dfrac{ {{p^2:0}}\,\pi}{4}-\dfrac{ {{p^2:0}} }{2}$.
step: Together **{{pi*p^2/4:2}} sq. units**: one eighth of the disc, as it should be for $45^\circ$.
```

**In one breath:** Solve for the [[point of intersection|point-of-intersection]]. Split where the strip's top changes. Add.

## A parabola and its gate

*Parabolas in standard form, 8.1*

$y^2=4ax$ opens to the right and never closes. A line $x=h$ shuts it like a gate. When the gate stands at the focus, $x=a$, it is the [[latus rectum|latus-rectum]].

<figure class="fig" id="ch08-latus">
<svg viewBox="0 0 300 204" role="img" aria-label="A parabola opening right, cut by its latus rectum x = a, inside its enclosing box" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M24,102L290,102" stroke-opacity="0.6"/><path d="M50,196L50,10" stroke-opacity="0.6"/><path d="M50,102L52.2,90.5L54.5,85.7L56.8,82L59,78.9L61.2,76.2L63.5,73.7L65.8,71.4L68,69.3L70.2,67.4L72.5,65.5L74.8,63.7L77,62L79.2,60.4L81.5,58.8L83.8,57.3L86,55.8L88.2,54.4L90.5,53L92.8,51.7L95,50.4L97.2,49.1L99.5,47.8L101.8,46.6L104,45.4L106.2,44.3L108.5,43.1L110.8,42L113,40.9L115.2,39.8L117.5,38.8L119.8,37.7L122,36.7L124.2,35.7L126.5,34.7L128.8,33.7L131,32.7L133.2,31.8L135.5,30.8L137.8,29.9L140,29L142.2,28.1L144.5,27.2L146.8,26.3L149,25.4L151.2,24.5L153.5,23.7L155.8,22.8L158,22L158,182L155.8,181.2L153.5,180.3L151.2,179.5L149,178.6L146.8,177.7L144.5,176.8L142.2,175.9L140,175L137.8,174.1L135.5,173.2L133.2,172.2L131,171.3L128.8,170.3L126.5,169.3L124.2,168.3L122,167.3L119.8,166.3L117.5,165.2L115.2,164.2L113,163.1L110.8,162L108.5,160.9L106.2,159.7L104,158.6L101.8,157.4L99.5,156.2L97.2,154.9L95,153.6L92.8,152.3L90.5,151L88.2,149.6L86,148.2L83.8,146.7L81.5,145.2L79.2,143.6L77,142L74.8,140.3L72.5,138.5L70.2,136.6L68,134.7L65.8,132.6L63.5,130.3L61.2,127.8L59,125.1L56.8,122L54.5,118.3L52.2,113.5L50,102Z" class="uf" fill-opacity="0.16" stroke="none"/><path d="M50,22L158,22L158,182L50,182Z" stroke-opacity="0.7"/><rect x="110.8" y="40" width="8" height="62" fill="#E0B400" fill-opacity="0.85" stroke="none"/><path d="M186.7,192L171.9,187L158,182L144.9,177L132.7,172L121.3,167L110.8,162L101,157L92.2,152L84.2,147L77,142L70.7,137L65.2,132L60.5,127L56.8,122L53.8,117L51.7,112L50.4,107L50,102L50.4,97L51.7,92L53.8,87L56.8,82L60.5,77L65.2,72L70.7,67L77,62L84.2,57L92.2,52L101,47L110.8,42L121.3,37L132.7,32L144.9,27L158,22L171.9,17L186.7,12" class="u" stroke-width="2.4"/><circle cx="158" cy="102" r="4" fill="#E0B400" stroke="none"/><text x="166" y="118" text-anchor="start" font-size="13" fill="currentColor" stroke="none">(a, 0)</text><text x="166" y="36" text-anchor="start" font-size="13" fill="currentColor" stroke="none">(a, 2a)</text><text x="42" y="118" text-anchor="end" font-size="13" fill="currentColor" stroke="none">O</text><text x="198.5" y="10" text-anchor="start" font-size="13" fill="currentColor" stroke="none">y² = 4ax</text><path d="M158,22L158,182" stroke-width="2"/></svg>
<figcaption>The region cut off by the latus rectum, inside its box. It takes two thirds of the box.</figcaption>
</figure>

$$\begin{aligned}A&=2\int_0^a2\sqrt a\,\sqrt x\,dx\\&=4\sqrt a\cdot\frac23a^{3/2}=\frac83a^2\end{aligned}$$

The box is $a$ wide and $4a$ tall, so its area is $4a^2$. Two thirds of that is $\dfrac83a^2$. This is the rule of the earlier section, seen from the other side.

:::formula Parabola cut by a line across its axis
$$A=\frac23\times\text{the box around it}$$
True for any gate $x=h$ on $y^2=4ax$, and for $y=k$ on $x^2=4ay$. Use it to **check**, not in place of the integral.
:::

```ng-numerical
id: num-latus-rectum-area
title: A parabola cut by its latus rectum
question: Find the area of the region bounded by the parabola $y^2={{4*a:0}}x$ and its latus rectum $x={{a}}$.
var: a | 1 | 6 | 1
answer: 8*a^2/3
unit: sq. units
dp: 2
step: Upper half: $y=\sqrt{\,{{4*a:0}}x}$. The region is symmetric about the $x$-axis, so double it.
step: $A=2\displaystyle\int_0^{\,{{a}}\,}\sqrt{\,{{4*a:0}}x}\,dx=\dfrac83\times{{a}}^2$
step: $=$ **{{8*a^2/3:2}} sq. units**
```

```ng-mnemonic
id: two-thirds-box
title: The parabola and its box
trick: **Inside the bowl, two thirds. Outside, one third.**
meaning: The region between a parabola and a line across its axis fills $\dfrac23$ of the box around it.
meaning: What is left between the curve and the box is $\dfrac13$: the area under $y=x^2$.
prompt: What share of its box does a parabola cut by its latus rectum fill?
```

**In one breath:** Upper half, times 2. Then check: two thirds of the box.

## A triangle, using integration

*An older board favourite*

The area of a triangle needs no calculus. A question may still ask for it "using integration", to see if you can handle edges. The method is *under the top minus under the bottom*.

<figure class="fig" id="ch08-triangle">
<svg viewBox="0 0 300 190" role="img" aria-label="Triangle with corners (1, 0), (2, 2) and (3, 1)" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M14,164L290,164" stroke-opacity="0.6"/><path d="M30,176L30,14" stroke-opacity="0.6"/><path d="M108,164L186,40L264,102Z" class="uf" fill-opacity="0.16" stroke="none"/><rect x="182" y="40" width="8" height="93" fill="#E0B400" fill-opacity="0.85" stroke="none"/><path d="M108,164L186,40L264,102Z" class="u" stroke-width="2.4"/><path d="M186,164L186,133" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M264,164L264,102" stroke-dasharray="4 4" stroke-opacity="0.7"/><text x="108" y="180" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">1</text><text x="186" y="180" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">2</text><text x="264" y="180" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">3</text><text x="100" y="158" text-anchor="end" font-size="13" fill="currentColor" stroke="none">A</text><text x="186" y="33" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">B</text><text x="272" y="106" text-anchor="start" font-size="13" fill="currentColor" stroke="none">C</text></svg>
<figcaption>A(1, 0), B(2, 2), C(3, 1). The strip hangs between the top edges and the bottom edge AC.</figcaption>
</figure>

Sides: $AB$ is $y=2x-2$, $BC$ is $y=4-x$, $AC$ is $y=\dfrac{x-1}{2}$. The top edge changes at B.

$$\begin{aligned}A&=\int_1^2(2x-2)\,dx+\int_2^3(4-x)\,dx\\&\quad-\int_1^3\frac{x-1}{2}\,dx\\&=1+\frac32-1=\frac32\end{aligned}$$

```ng-numerical
id: num-triangle-corners
title: Under the top, minus under the bottom
question: Find the area of the triangle with vertices $(0,0)$, $({{p}},{{q}})$ and $({{2*p:0}},0)$ by integration.
var: p | 1 | 6 | 1
var: q | 2 | 9 | 1
answer: p*q
unit: sq. units
dp: 0
tol: 1
step: Left side: $y=\dfrac{ {{q}} }{ {{p}} }x$. Area under it, 0 to ${{p}}$: $\dfrac{ {{q}}\times{{p}} }{2}$.
step: The right side is its mirror image, with the same area. The bottom is the $x$-axis: nothing to subtract.
step: Total $={{p}}\times{{q}}=$ **{{p*q:0}} sq. units**
```

"Area between two curves" is not a listed topic in the 2026–27 syllabus. A region with one curve and lines is handled by splitting, as here.

**In one breath:** Three equations, split at the middle corner, top minus bottom.

## What the area means

*Why the idea is everywhere*

Put time along the bottom and a *rate* up the side. One strip is rate × time, so the area is an amount: speed gives distance, current gives charge, flow gives volume.

<figure class="fig" id="ch08-breath">
<svg viewBox="0 0 310 190" role="img" aria-label="Air flow in one breath: above the axis for two seconds, below it for two seconds" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M26,100L302,100" stroke-opacity="0.6"/><path d="M40,180L40,12" stroke-opacity="0.6"/><path d="M40,100L42.5,95.6L45,91.1L47.5,86.7L50,82.4L52.5,78.1L55,74L57.5,69.9L60,66L62.5,62.2L65,58.6L67.5,55.2L70,51.9L72.5,48.9L75,46.1L77.5,43.5L80,41.1L82.5,39L85,37.2L87.5,35.6L90,34.3L92.5,33.3L95,32.6L97.5,32.1L100,32L102.5,32.1L105,32.6L107.5,33.3L110,34.3L112.5,35.6L115,37.2L117.5,39L120,41.1L122.5,43.5L125,46.1L127.5,48.9L130,51.9L132.5,55.2L135,58.6L137.5,62.2L140,66L142.5,69.9L145,74L147.5,78.1L150,82.4L152.5,86.7L155,91.1L157.5,95.6L160,100L160,100L40,100Z" class="uf" fill-opacity="0.16" stroke="none"/><path d="M160,100L162.5,104.4L165,108.9L167.5,113.3L170,117.6L172.5,121.9L175,126L177.5,130.1L180,134L182.5,137.8L185,141.4L187.5,144.8L190,148.1L192.5,151.1L195,153.9L197.5,156.5L200,158.9L202.5,161L205,162.8L207.5,164.4L210,165.7L212.5,166.7L215,167.4L217.5,167.9L220,168L222.5,167.9L225,167.4L227.5,166.7L230,165.7L232.5,164.4L235,162.8L237.5,161L240,158.9L242.5,156.5L245,153.9L247.5,151.1L250,148.1L252.5,144.8L255,141.4L257.5,137.8L260,134L262.5,130.1L265,126L267.5,121.9L270,117.6L272.5,113.3L275,108.9L277.5,104.4L280,100L280,100L160,100Z" fill="#E0B400" fill-opacity="0.45" stroke="none"/><path d="M40,100L45,91.1L50,82.4L55,74L60,66L65,58.6L70,51.9L75,46.1L80,41.1L85,37.2L90,34.3L95,32.6L100,32L105,32.6L110,34.3L115,37.2L120,41.1L125,46.1L130,51.9L135,58.6L140,66L145,74L150,82.4L155,91.1L160,100L165,108.9L170,117.6L175,126L180,134L185,141.4L190,148.1L195,153.9L200,158.9L205,162.8L210,165.7L215,167.4L220,168L225,167.4L230,165.7L235,162.8L240,158.9L245,153.9L250,148.1L255,141.4L260,134L265,126L270,117.6L275,108.9L280,100" class="u" stroke-width="2.4"/><text x="48" y="18" text-anchor="start" font-size="13" fill="currentColor" stroke="none">flow (L/s)</text><text x="164" y="94" text-anchor="start" font-size="13" fill="currentColor" stroke="none">2</text><text x="284" y="94" text-anchor="start" font-size="13" fill="currentColor" stroke="none">4</text><text x="306" y="130" text-anchor="end" font-size="13" fill="currentColor" stroke="none">t (s)</text><text x="34" y="36" text-anchor="end" font-size="13" fill="currentColor" stroke="none">0.4</text><path d="M38,32L42,32"/><text x="100" y="84" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">in</text><text x="220" y="128" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">out</text></svg>
<figcaption>Air flow in quiet breathing: in for two seconds, out for two.</figcaption>
</figure>

A calm breath flows in roughly like $0.4\sin\dfrac{\pi t}{2}$ litres per second. The air drawn in is the area of the first arch:

$$\int_0^20.4\sin\frac{\pi t}{2}\,dt=\frac{0.4\times2}{\pi/2}\approx0.51\text{ litre}$$

That is about half a litre, the usual size of a quiet breath. Over all four seconds the *integral* is 0: the lungs are back where they began. The *area* is 1.02 litres: the air that passed your nose. **Integral = net change. Area = total traffic.**

```ng-video
id: video-rate-area
title: The area under a rate is an amount
youtube: https://www.youtube.com/watch?v=6FTiHeius1c
channel: Khan Academy
note: Write the units of the two axes and multiply them. Then do the same for a graph of current against time.
```

```ng-numerical
id: num-breath
title: One deeper breath
question: While you climb stairs the air flows in at ${{f}}\sin\dfrac{\pi t}{ {{T}} }$ litres per second for ${{T}}$ seconds. How much air is that?
var: f | 0.6 | 1.6 | 0.2
var: T | 1 | 2 | 0.5
answer: 2*f*T/pi
unit: litres
dp: 2
step: $\displaystyle\int_0^{ {{T}} }{{f}}\sin\dfrac{\pi t}{ {{T}} }\,dt={{f}}\cdot\dfrac{ {{T}} }{\pi}\Big[-\cos\dfrac{\pi t}{ {{T}} }\Big]_0^{ {{T}} }$
step: $={{f}}\cdot\dfrac{ {{T}} }{\pi}\cdot2=$ **{{2*f*T/pi:2}} litres**
```

**In one breath:** Units of the side × units of the bottom = units of the area. Below the axis means "going back".

## Ten seconds of checking

*For every answer*

An area is easy to check, because you can see it. Put the region in a box. The answer must be positive and smaller than the box.

```ng-fill
id: fill-quick-check
title: Right or wrong, without integrating again
cols: Someone's answer | Your verdict
row: Quarter of $x^2+y^2=9$: $9\pi$ | [[Too big. The box is 9; the quarter is $\frac{9\pi}{4}\approx7.1$]]
row: $y=\cos x$, 0 to $2\pi$: 0 | [[Wrong. There is paper there: 4]]
row: $y^2=8x$ with $x=2$: $\frac{32}{3}$ | [[Right. Box $2\times8=16$, two thirds of it]]
row: $\frac{x^2}{25}+\frac{y^2}{4}=1$: $100\pi$ | [[Wrong. It used $a^2b^2$; $\pi ab=10\pi$]]
```

:::tip Where the marks go
Sketch with the region shaded and one strip · the integral *with its limits* · the words "by symmetry" · the integration · the value with "sq. units". A right number with no sketch and no integral earns very little.
:::

```ng-explain
id: explain-integral-vs-area
prompt: In three lines, explain to a friend why an integral can be 0 when the area is not.
lines: 3
answer: The integral adds y dx with its sign, so parts below the axis are subtracted. The area counts every part with its size. If the parts above and below are equal, the integral is 0 and the area is twice one part.
```

**In one breath:** Box it, compare, look at the sign, write the units.
