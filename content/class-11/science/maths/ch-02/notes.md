# Ch 2 · Relations and Functions

Chapter 1 asked one question of every object: in or out? This chapter takes two objects at a time and asks: **who goes with whom?** Some partnerships are loose. The most useful ones are strict: **put in an x, and exactly one y comes out.** Those are the functions.

*Read beside the book:* [NCERT Mathematics Class 11, Chapter 2](https://ncert.nic.in/textbook.php?kemh1=2-14). The italic line under a heading names the place there. Gold always marks **what comes out**: the images, the range, the graph.

:::tip You need from earlier
- **Sets, subsets, intervals** and the number $2^n$ of subsets (Class 11, Sets).
- **Points in the plane** and their coordinates (Class 9, Coordinate Geometry).
- **The parabola** $y=x^2$ and factorising quadratics (Class 10, Polynomials).
- **Absolute value** $|x|$ as distance from 0 (Class 9).
:::

## Six questions to settle

*NCERT 2.1*

<figure class="fig" id="six">
<svg viewBox="0 0 340 206" role="img" aria-label="Six small pictures: two dice, the pairs 28 comma 77 and 77 comma 28, a phone contact with two numbers, an age of 17 years and 364 days, a circle on axes, and two codons for one amino acid" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="6" width="106" height="92" rx="8" stroke-opacity="0.35"/><text x="17" y="22" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><rect x="118" y="6" width="106" height="92" rx="8" stroke-opacity="0.35"/><text x="129" y="22" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">2</text><rect x="230" y="6" width="106" height="92" rx="8" stroke-opacity="0.35"/><text x="241" y="22" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><rect x="6" y="108" width="106" height="92" rx="8" stroke-opacity="0.35"/><text x="17" y="124" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">4</text><rect x="118" y="108" width="106" height="92" rx="8" stroke-opacity="0.35"/><text x="129" y="124" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">5</text><rect x="230" y="108" width="106" height="92" rx="8" stroke-opacity="0.35"/><text x="241" y="124" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">6</text><rect x="20" y="36" width="34" height="34" rx="7" class="u" stroke-width="2"/><circle cx="28" cy="44" r="2.8" fill="currentColor" stroke="none"/><circle cx="46" cy="62" r="2.8" fill="currentColor" stroke="none"/><rect x="64" y="36" width="34" height="34" rx="7" stroke="#E0B400" stroke-width="2.8"/><circle cx="72" cy="44" r="2.8" fill="currentColor" stroke="none"/><circle cx="90" cy="62" r="2.8" fill="currentColor" stroke="none"/><circle cx="81" cy="53" r="2.8" fill="currentColor" stroke="none"/><circle cx="72" cy="62" r="2.8" fill="currentColor" stroke="none"/><circle cx="90" cy="44" r="2.8" fill="currentColor" stroke="none"/><text x="59" y="90" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">how many results?</text><text x="171" y="42" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">(28, 77)</text><text x="171" y="62" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">(77, 28)</text><text x="171" y="88" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">same place?</text><rect x="262" y="30" width="42" height="60" rx="7"/><text x="283" y="48" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">Ravi</text><path d="M270,54L296,54"/><text x="283" y="68" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">98…</text><text x="283" y="83" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">70…</text><text x="59" y="148" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">17 y 364 d</text><text x="59" y="170" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">age = ?</text><text x="59" y="190" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">(in years)</text><circle cx="171" cy="152" r="26" stroke="#E0B400" stroke-width="2.8"/><path d="M140,152L202,152"/><path d="M171,122L171,182"/><text x="171" y="196" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">a function?</text><text x="283" y="138" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">GCU, GCC</text><path d="M283.0,144.0L283.0,164.0M286.0,157.7L283.0,164.0L280.0,157.7"/><text x="283" y="178" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">alanine</text><text x="283" y="194" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">and back?</text></svg>
<figcaption>Six small questions. Guess first.</figcaption>
</figure>

1. A blue and a gold die are thrown together. How many different results?
2. Delhi lies near latitude 28°, longitude 77°. What lies at latitude 77°, longitude 28°?
3. Ravi has two phone numbers. Can "the number of …" be a function of the name?
4. You are 17 years and 364 days old. What does a form want for your age?
5. Is a circle the graph of a function?
6. GCU and GCC in a gene both stand for alanine. From the amino acid, can you find the three letters?

```ng-explain
id: six-guess
prompt: On paper, write 1 to 6 with a guess for each. Leave a line free under every guess.
lines: 3
answer: Keep the page. The last section returns to all six.
```

**In one breath:** This chapter pairs things up, then asks whether each x has exactly one y.

## An ordered pair: the place matters

*NCERT 2.2, Remark (i) · Example 1 · Exercise 2.1, Q 1*

<figure class="fig" id="swap">
<svg viewBox="0 0 300 178" role="img" aria-label="The points (2, 5) and (5, 2) lie on opposite sides of the dashed line y equals x" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M26.8,150.0L216.0,150.0M210.6,147.4L216.0,150.0L210.6,152.6"/><path d="M40.0,163.2L40.0,11.4M37.4,16.8L40.0,11.4L42.6,16.8"/><text x="217" y="144" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">x</text><text x="49" y="17.4" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">y</text><path d="M62,147L62,153"/><text x="62" y="165" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">1</text><path d="M84,147L84,153"/><text x="84" y="165" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2</text><path d="M106,147L106,153"/><text x="106" y="165" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">3</text><path d="M128,147L128,153"/><text x="128" y="165" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">4</text><path d="M150,147L150,153"/><text x="150" y="165" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">5</text><path d="M172,147L172,153"/><text x="172" y="165" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">6</text><path d="M194,147L194,153"/><text x="194" y="165" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">7</text><path d="M37,128L43,128"/><text x="33" y="132" font-size="11" text-anchor="end" fill="currentColor" stroke="none">1</text><path d="M37,106L43,106"/><text x="33" y="110" font-size="11" text-anchor="end" fill="currentColor" stroke="none">2</text><path d="M37,84L43,84"/><text x="33" y="88" font-size="11" text-anchor="end" fill="currentColor" stroke="none">3</text><path d="M37,62L43,62"/><text x="33" y="66" font-size="11" text-anchor="end" fill="currentColor" stroke="none">4</text><path d="M37,40L43,40"/><text x="33" y="44" font-size="11" text-anchor="end" fill="currentColor" stroke="none">5</text><path d="M40.0,150.0L42.2,147.8L44.4,145.6L46.6,143.4L48.8,141.2L51.0,139.0L53.2,136.8L55.4,134.6L57.6,132.4L59.8,130.2L62.0,128.0L64.2,125.8L66.4,123.6L68.6,121.4L70.8,119.2L73.0,117.0L75.2,114.8L77.4,112.6L79.6,110.4L81.8,108.2L84.0,106.0L86.2,103.8L88.4,101.6L90.6,99.4L92.8,97.2L95.0,95.0L97.2,92.8L99.4,90.6L101.6,88.4L103.8,86.2L106.0,84.0L108.2,81.8L110.4,79.6L112.6,77.4L114.8,75.2L117.0,73.0L119.2,70.8L121.4,68.6L123.6,66.4L125.8,64.2L128.0,62.0L130.2,59.8L132.4,57.6L134.6,55.4L136.8,53.2L139.0,51.0L141.2,48.8L143.4,46.6L145.6,44.4L147.8,42.2L150.0,40.0L152.2,37.8L154.4,35.6L156.6,33.4L158.8,31.2L161.0,29.0L163.2,26.8L165.4,24.6L167.6,22.4L169.8,20.2L172.0,18.0" stroke-dasharray="4 4" stroke-opacity="0.6"/><path d="M84,150L84,40" stroke-dasharray="4 4" stroke-opacity="0.6"/><path d="M150,150L150,106" stroke-dasharray="4 4" stroke-opacity="0.6"/><circle cx="84" cy="40" r="5" fill="#E0B400" stroke="none"/><circle cx="150" cy="106" r="5" class="uf" stroke="none"/><text x="114" y="44" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">(2, 5)</text><text x="180" y="110" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">(5, 2)</text><text x="202" y="24" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">y = x</text></svg>
<figcaption>The same two numbers, two different points.</figcaption>
</figure>

In a set, $\{2,5\}=\{5,2\}$. In an **[[ordered pair|ordered-pair]]** the places have different jobs, so $(2,5)\ne(5,2)$. First place: along. Second place: up.

:::formula Equal ordered pairs
$$(a,b)=(c,d)\iff a=c\ \text{ and }\ b=d$$
:::

One equation between pairs is really **two** equations.

:::skeleton Worked example: equal pairs (2 marks)
*Find $x$ and $y$ if $(2x-1,\ y+3)=(x+4,\ 1)$.*

First places: $2x-1=x+4$, so $x=5$ [1]

Second places: $y+3=1$, so $y=-2$ [1]
:::

```ng-numerical
id: num-equal-pairs
title: Two equations in one
question: If $\left(\dfrac{x}{ {{m}} }+1,\ y-{{k}}\right)=({{p}},\ {{q}})$, what is $x+y$?
var: m | 2 | 5 | 1
var: k | 2 | 6 | 1
var: p | 3 | 7 | 1
var: q | 2 | 8 | 1
let: X = m*(p-1)
let: Y = q+k
answer: m*(p-1)+q+k
dp: 0
tol: 0.01
step: First places: $\dfrac{x}{ {{m}} }={{p}}-1$, so $x={{X}}$.
step: Second places: $y={{q}}+{{k}}={{Y}}$.
step: $x+y=$ **{{X+Y:0}}**
```

**In one breath:** Two ordered pairs are equal only if they agree place by place.

## All the pairs: A × B

*NCERT 2.2, Definition 1 · Example 2 · Exercise 2.1, Q 3, 4*

Take $A=\{2,3,5\}$ and $B=\{4,6,7,9\}$. Pair everybody in $A$ with everybody in $B$:

<figure class="fig" id="product">
<svg viewBox="0 0 300 196" role="img" aria-label="A grid of twelve dots: 2, 3, 5 along the bottom, 4, 6, 7, 9 up the side, every dot labelled with its pair" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="110" y="182" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">2</text><text x="76" y="155" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">4</text><circle cx="110" cy="150" r="7" fill="#E0B400" stroke="none"/><text x="110" y="138" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">(2, 4)</text><text x="76" y="117" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">6</text><circle cx="110" cy="112" r="7" fill="#E0B400" stroke="none"/><text x="110" y="100" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">(2, 6)</text><text x="76" y="79" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">7</text><circle cx="110" cy="74" r="7" fill="#E0B400" stroke="none"/><text x="110" y="62" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">(2, 7)</text><text x="76" y="41" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">9</text><circle cx="110" cy="36" r="7" fill="#E0B400" stroke="none"/><text x="110" y="24" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">(2, 9)</text><text x="172" y="182" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">3</text><circle cx="172" cy="150" r="7" fill="#E0B400" stroke="none"/><text x="172" y="138" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">(3, 4)</text><circle cx="172" cy="112" r="7" fill="#E0B400" stroke="none"/><text x="172" y="100" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">(3, 6)</text><circle cx="172" cy="74" r="7" fill="#E0B400" stroke="none"/><text x="172" y="62" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">(3, 7)</text><circle cx="172" cy="36" r="7" fill="#E0B400" stroke="none"/><text x="172" y="24" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">(3, 9)</text><text x="234" y="182" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">5</text><circle cx="234" cy="150" r="7" fill="#E0B400" stroke="none"/><text x="234" y="138" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">(5, 4)</text><circle cx="234" cy="112" r="7" fill="#E0B400" stroke="none"/><text x="234" y="100" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">(5, 6)</text><circle cx="234" cy="74" r="7" fill="#E0B400" stroke="none"/><text x="234" y="62" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">(5, 7)</text><circle cx="234" cy="36" r="7" fill="#E0B400" stroke="none"/><text x="234" y="24" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">(5, 9)</text><path d="M90,166L256,166"/><path d="M90,166L90,18"/><text x="274" y="187" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">A</text><text x="76" y="16" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">B</text></svg>
<figcaption>A × B is the full grid: 3 columns, 4 rows, 12 pairs.</figcaption>
</figure>

:::formula Cartesian product
$$A\times B=\{(a,b):a\in A,\ b\in B\}$$
:::

This is the **[[Cartesian product|cartesian-product]]**, read "A cross B". First member from the first set, second member from the second.

- $B\times A$ holds the swapped pairs, such as $(4,2)$. So in general $A\times B\ne B\times A$. They have the same *number* of pairs.
- $A\times\phi=\phi$: no second member, no pair.

:::tip Pairs are not a list of members
For $P=\{m,n\}$ and $Q=\{n,m\}$ the product has **four** pairs: $(m,n)$, $(m,m)$, $(n,n)$, $(n,m)$. Work along the first set, one member at a time.
:::

```ng-explain
id: product-check
prompt: Write G × H and H × G for G = {7, 8} and H = {1, 5}. Do they share a pair?
lines: 3
answer: G × H = {(7, 1), (7, 5), (8, 1), (8, 5)}; H × G = {(1, 7), (1, 8), (5, 7), (5, 8)}. No pair is common.
```

**In one breath:** A × B is every pair with first member from A and second from B.

## How many pairs, how many triplets?

*NCERT 2.2, Remarks (ii) to (iv) · Example 4 · Exercise 2.1, Q 2, 5*

:::formula Counting pairs
$$n(A\times B)=n(A)\times n(B)$$
:::

Three choices, each with four partners: $3\times4=12$. If one set is infinite and the other is not empty, the product is infinite.

With three places you get an **[[ordered triplet|ordered-triplet]]** $(a,b,c)$. For $A=\{0,1\}$:

<figure class="fig" id="cube">
<svg viewBox="0 0 330 176" role="img" aria-label="The eight triplets of 0 and 1 at the corners of a cube" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M112,150L218,150"/><path d="M112,150L162,114" stroke-opacity="0.35"/><path d="M112,150L112,66"/><path d="M218,150L268,114"/><path d="M218,150L218,66"/><path d="M162,114L268,114" stroke-opacity="0.35"/><path d="M162,114L162,30" stroke-opacity="0.35"/><path d="M112,66L218,66"/><path d="M112,66L162,30"/><path d="M268,114L268,30"/><path d="M218,66L268,30"/><path d="M162,30L268,30" stroke-opacity="0.35"/><circle cx="112" cy="150" r="4" fill="#E0B400" stroke="none"/><text x="103" y="154" font-size="11.5" text-anchor="end" fill="currentColor" stroke="none">(0, 0, 0)</text><circle cx="112" cy="66" r="4" fill="#E0B400" stroke="none"/><text x="103" y="70" font-size="11.5" text-anchor="end" fill="currentColor" stroke="none">(0, 0, 1)</text><circle cx="162" cy="114" r="4" fill="#E0B400" stroke="none"/><text x="169" y="107" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">(0, 1, 0)</text><circle cx="162" cy="30" r="4" fill="#E0B400" stroke="none"/><text x="153" y="32" font-size="11.5" text-anchor="end" fill="currentColor" stroke="none">(0, 1, 1)</text><circle cx="218" cy="150" r="4" fill="#E0B400" stroke="none"/><text x="227" y="158" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">(1, 0, 0)</text><circle cx="218" cy="66" r="4" fill="#E0B400" stroke="none"/><text x="210" y="82" font-size="11.5" text-anchor="end" fill="currentColor" stroke="none">(1, 0, 1)</text><circle cx="268" cy="114" r="4" fill="#E0B400" stroke="none"/><text x="277" y="118" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">(1, 1, 0)</text><circle cx="268" cy="30" r="4" fill="#E0B400" stroke="none"/><text x="254" y="22" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">(1, 1, 1)</text></svg>
<figcaption>A × A × A for A = {0, 1}: eight triplets, the corners of a cube.</figcaption>
</figure>

```ng-numerical
id: num-pairs
title: Count without listing
question: $n(A)={{a}}$ and $n(B)={{b}}$. How many members does $A\times B\times A$ have?
var: a | 2 | 6 | 1
var: b | 2 | 7 | 1
answer: a*a*b
dp: 0
tol: 0.01
step: One factor for every place: ${{a}}\times{{b}}\times{{a}}=$ **{{a*a*b:0}}**
```

**In one breath:** Multiply the sizes, one factor for every place.

## The whole plane is a product

*NCERT Example 5*

Let both places run through all real numbers.

- $\mathbf R\times\mathbf R=\{(x,y):x,y\in\mathbf R\}$: every point of the plane.
- $\mathbf R\times\mathbf R\times\mathbf R$: every point $(x,y,z)$ of space.

<figure class="fig" id="boxprod">
<svg viewBox="0 0 300 172" role="img" aria-label="The product of two intervals is a rectangle, the product of 1, 2, 3 and 1, 2 is six points" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M26.4,140.0L278.0,140.0M272.6,137.4L278.0,140.0L272.6,142.6"/><path d="M40.0,150.4L40.0,25.6M37.4,31.0L40.0,25.6L42.6,31.0"/><text x="279" y="134" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">x</text><text x="49" y="31.6" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">y</text><path d="M74,137L74,143"/><text x="74" y="155" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">1</text><path d="M108,137L108,143"/><text x="108" y="155" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2</text><path d="M142,137L142,143"/><text x="142" y="155" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">3</text><path d="M176,137L176,143"/><text x="176" y="155" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">4</text><path d="M210,137L210,143"/><text x="210" y="155" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">5</text><path d="M244,137L244,143"/><text x="244" y="155" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">6</text><path d="M37,114L43,114"/><text x="33" y="118" font-size="11" text-anchor="end" fill="currentColor" stroke="none">1</text><path d="M37,88L43,88"/><text x="33" y="92" font-size="11" text-anchor="end" fill="currentColor" stroke="none">2</text><path d="M37,62L43,62"/><text x="33" y="66" font-size="11" text-anchor="end" fill="currentColor" stroke="none">3</text><rect x="74" y="62" width="68" height="52" rx="0" fill="#E0B400" fill-opacity="0.35" stroke="none"/><rect x="74" y="62" width="68" height="52" rx="0"/><circle cx="176" cy="114" r="4" fill="#E0B400" stroke="none"/><circle cx="176" cy="88" r="4" fill="#E0B400" stroke="none"/><circle cx="210" cy="114" r="4" fill="#E0B400" stroke="none"/><circle cx="210" cy="88" r="4" fill="#E0B400" stroke="none"/><circle cx="244" cy="114" r="4" fill="#E0B400" stroke="none"/><circle cx="244" cy="88" r="4" fill="#E0B400" stroke="none"/><text x="108" y="53" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">[1, 3] × [1, 3]</text><text x="210" y="76" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">{4, 5, 6} × {1, 2}</text></svg>
<figcaption>Interval × interval: a filled rectangle. List × list: separate points.</figcaption>
</figure>

```ng-draw
id: draw-products
title: Draw two products
svg: ref: notes#boxprod
time: 4
```

```ng-explain
id: plane-check
prompt: Describe in words the pictures of {2} × R and of R × {0}.
lines: 2
answer: {2} × R is the vertical line x = 2. R × {0} is the x-axis.
```

**In one breath:** R × R is the plane, R × R × R is space.

## Products with ∩ and ∪

*NCERT Example 3 · Exercise 2.1, Q 7*

<figure class="fig" id="rects">
<svg viewBox="0 0 330 184" role="img" aria-label="Over the interval A on the x axis stand two bands, A times B and A times C, that overlap in a gold rectangle" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M30.0,150.0L310.0,150.0M304.6,147.4L310.0,150.0L304.6,152.6"/><path d="M50.0,166.0L50.0,8.0M47.4,13.4L50.0,8.0L52.6,13.4"/><rect x="100" y="70" width="130" height="64" rx="0" class="uf" fill-opacity="0.16" stroke="none"/><rect x="100" y="34" width="130" height="66" rx="0" fill="currentColor" fill-opacity="0.08" stroke="none"/><rect x="100" y="70" width="130" height="30" rx="0" fill="#E0B400" fill-opacity="0.6" stroke="none"/><rect x="100" y="70" width="130" height="64" rx="0" class="u" stroke-width="2"/><rect x="100" y="34" width="130" height="66" rx="0" stroke-dasharray="5 4"/><path d="M100,150L230,150" stroke-width="4"/><text x="165" y="172" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">A</text><path d="M56,70L56,134" class="u" stroke-width="4"/><path d="M43,34L43,100" stroke-width="3" stroke-dasharray="5 4"/><text x="24" y="72" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">C</text><text x="70" y="122" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">B</text><text x="270" y="56" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">A × C</text><text x="270" y="124" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">A × B</text><text x="279" y="90" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">A × (B ∩ C)</text></svg>
<figcaption>Two bands over the same base A. They overlap exactly over B ∩ C.</figcaption>
</figure>

:::formula Products spread over ∩ and ∪
$$A\times(B\cap C)=(A\times B)\cap(A\times C)$$

$$A\times(B\cup C)=(A\times B)\cup(A\times C)$$
:::

Check with $A=\{1,4\}$, $B=\{2,3,5\}$, $C=\{3,5,7\}$. Here $B\cap C=\{3,5\}$, so the left side of the first law is

$$\{(1,3),(1,5),(4,3),(4,5)\}$$

The common pairs of $A\times B$ and $A\times C$ are the same four.

If $A\subset B$ and $C\subset D$, then $A\times C\subset B\times D$: a small rectangle inside a big one.

```ng-derive
id: derive-product-law
title: Prove the first law
prompt: Prove that $A\times(B\cap C)=(A\times B)\cap(A\times C)$ by following one pair $(x,y)$.
time: 6
check: Let $(x,y)\in A\times(B\cap C)$; then $x\in A$ and $y\in B\cap C$ | 1
check: So $y\in B$ and $y\in C$, hence $(x,y)$ is in $A\times B$ and in $A\times C$ | 1
check: Converse: $(x,y)$ in both products gives $x\in A$, $y\in B$, $y\in C$, so $(x,y)\in A\times(B\cap C)$ | 1
```

**In one breath:** Multiply first or combine first: the pairs are the same.

## From the pairs back to the sets

*NCERT Example 6 · Exercise 2.1, Q 6, 9, 10*

First places make $A$, second places make $B$. Often you see only **some** of the pairs, and the size tells you when to stop.

:::skeleton Worked example: some pairs are enough (3 marks)
*$A\times A$ has 16 members, among them $(0,2)$ and $(5,9)$. Find $A$.*

$n(A)\times n(A)=16$, so $n(A)=4$ [1]

In $A\times A$ **both** places belong to $A$: 0, 2, 5 and 9 are in $A$ [1]

These are four members already: $A=\{0,2,5,9\}$ [1]
:::

```ng-video
id: video-product-back
title: Cartesian product (AxB given) | Relations and Functions | Grade 11 | Math | Khan Academy
youtube: https://www.youtube.com/watch?v=jIy-K54uqhg
channel: Khan Academy India - English
note: Stop when the question is on the screen and find both sets on paper first.
```

```ng-explain
id: back-check
prompt: n(A) = 3, n(B) = 2, and (1, p), (2, q), (3, p) are in A × B. Find A and B.
lines: 2
answer: A = {1, 2, 3} and B = {p, q}. The other three pairs are (1, q), (2, p), (3, q).
```

**In one breath:** First places give A, second places give B, the count says when you are done.

## A relation: keep some of the pairs

*NCERT 2.3, Definition 2*

In the grid of $A\times B$ keep only the pairs where **$x$ divides $y$**:

<figure class="fig" id="relation">
<svg viewBox="0 0 300 196" role="img" aria-label="The same grid of twelve pairs. Only (2, 4), (2, 6), (3, 6) and (3, 9) are gold" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="110" y="182" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">2</text><text x="76" y="155" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">4</text><circle cx="110" cy="150" r="7" fill="#E0B400" stroke="none"/><text x="76" y="117" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">6</text><circle cx="110" cy="112" r="7" fill="#E0B400" stroke="none"/><text x="76" y="79" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">7</text><circle cx="110" cy="74" r="4.5" stroke-opacity="0.6"/><text x="76" y="41" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">9</text><circle cx="110" cy="36" r="4.5" stroke-opacity="0.6"/><text x="172" y="182" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">3</text><circle cx="172" cy="150" r="4.5" stroke-opacity="0.6"/><circle cx="172" cy="112" r="7" fill="#E0B400" stroke="none"/><circle cx="172" cy="74" r="4.5" stroke-opacity="0.6"/><circle cx="172" cy="36" r="7" fill="#E0B400" stroke="none"/><text x="234" y="182" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">5</text><circle cx="234" cy="150" r="4.5" stroke-opacity="0.6"/><circle cx="234" cy="112" r="4.5" stroke-opacity="0.6"/><circle cx="234" cy="74" r="4.5" stroke-opacity="0.6"/><circle cx="234" cy="36" r="4.5" stroke-opacity="0.6"/><path d="M90,166L256,166"/><path d="M90,166L90,18"/><text x="274" y="187" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">A</text><text x="76" y="16" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">B</text></svg>
<figcaption>Four of the twelve pairs pass the test.</figcaption>
</figure>

$$R=\{(2,4),(2,6),(3,6),(3,9)\}$$

:::formula Relation from A to B
A **relation** from $A$ to $B$ is any subset of $A\times B$.
:::

That is all a **[[relation]]** is: a set of pairs. A rule such as "divides" is a way to choose them, but any choice counts, even one without a reason. If $(x,y)\in R$, then $y$ is called an **[[image]]** of $x$.

A relation from $A$ to $A$ is called a relation **on** $A$.

```ng-explain
id: relation-check
prompt: From the same A = {2, 3, 5} and B = {4, 6, 7, 9}, list the relation “x + y is a multiple of 4”.
lines: 2
answer: 2 + 6 = 8, 3 + 9 = 12, 5 + 7 = 12: {(2, 6), (3, 9), (5, 7)}.
```

**In one breath:** A relation from A to B is a subset of A × B.

## Arrows, domain, codomain, range

*NCERT 2.3, Definitions 3, 4, Fig 2.4 · Exercise 2.2, Q 1*

The same relation as an **[[arrow diagram|arrow-diagram]]**: one arrow for each pair.

```ng-figure
id: arrows
title: Who has an arrow?
svg:
<svg viewBox="0 0 340 186" role="img" aria-label="Arrow diagram: 2 goes to 4 and 6, 3 goes to 6 and 9. No arrow leaves 5 and none reaches 7" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="80" cy="102" rx="38" ry="72" class="u" stroke-width="2"/><ellipse cx="262" cy="98" rx="42" ry="82" stroke-width="2"/><text x="80" y="20" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">A</text><text x="262" y="12" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="600">B</text><text x="72" y="67" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">2</text><circle cx="88" cy="62" r="2.6" fill="currentColor" stroke="none"/><text x="72" y="107" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">3</text><circle cx="88" cy="102" r="2.6" fill="currentColor" stroke="none"/><text x="72" y="147" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">5</text><circle cx="88" cy="142" r="2.6" fill="currentColor" stroke="none"/><circle cx="248" cy="46" r="3.4" fill="#E0B400" stroke="none"/><text x="268" y="51" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">4</text><circle cx="248" cy="80" r="3.4" fill="#E0B400" stroke="none"/><text x="268" y="85" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">6</text><circle cx="248" cy="114" r="2.6" fill="currentColor" stroke="none"/><text x="268" y="119" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">7</text><circle cx="248" cy="148" r="3.4" fill="#E0B400" stroke="none"/><text x="268" y="153" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">9</text><path d="M94.0,62.0L241.0,46.0M234.4,43.7L241.0,46.0L235.1,49.7"/><path d="M94.0,62.0L241.0,80.0M235.1,76.2L241.0,80.0L234.4,82.3"/><path d="M94.0,102.0L241.0,80.0M234.3,77.9L241.0,80.0L235.2,83.9"/><path d="M94.0,102.0L241.0,148.0M235.9,143.2L241.0,148.0L234.1,149.0"/></svg>
caption: x divides y. Gold: the members of B that are reached.
part: 44, 102 | Domain | Everyone from whom an arrow starts: {2, 3}.
part: 304, 98 | Codomain | The whole target set B = {4, 6, 7, 9}, reached or not.
part: 168, 126 | One arrow, one pair | This arrow is the pair (3, 9). Gold ends make the range {4, 6, 9}.
part: 80, 173 | Left out | 5 divides none of them, so it is not in the domain.
```

- **[[Domain|domain]]:** all first members of the pairs.
- **[[Range|range]]:** all second members of the pairs.
- **[[Codomain|codomain]]:** the whole of $B$. So range ⊂ codomain.

```ng-video
id: video-relations
title: What are relations? | Relations and Functions | Grade 11 | Math | Khan Academy
youtube: https://www.youtube.com/watch?v=22Tc2hE2ATY
channel: Khan Academy India - English
note: Afterwards draw the arrow diagram for “x is a factor of y” from {2, 4, 5} to {8, 10, 12}.
```

```ng-mnemonic
id: mn-domain-range
title: Domain or range?
trick: **D**omain **d**eparts, **r**ange is **r**eached.
meaning: Arrows start in the **d**omain.
meaning: Arrow heads land on the **r**ange. The codomain is the whole airport.
prompt: Arrows start in one set and land in another. Which is the domain, which the range?
```

```ng-draw
id: draw-arrows
title: Draw the arrow diagram
svg: ref: notes#arrows
time: 4
```

**In one breath:** Domain: where arrows start. Range: where they land. Codomain: all of B.

## From a rule to a list, and back

*NCERT Examples 7, 8 · Exercise 2.2, Q 1–7*

**Rule → list.** Go through the first set one by one, and check that the partner lives in the second.

:::skeleton Worked example: rule to list (3 marks)
*$R=\{(x,y):2x+y=11,\ x,y\in\mathbf N\}$. Write $R$ in roster form, with its domain and range.*

$y=11-2x$, and $y\ge1$ needs $x\le5$ [1]

$$\begin{aligned}R=\{&(1,9),(2,7),(3,5),\\&(4,3),(5,1)\}\end{aligned}$$ [1]

Domain $\{1,2,3,4,5\}$, range $\{1,3,5,7,9\}$ [1]
:::

**List → rule.** Ask what $y$ is made from $x$ by. Then name both homes.

$$\{(4,2),(4,-2),(9,3),(9,-3)\}$$

Here $x=y^2$ with $x\in\{4,9\}$ and $y\in\{-3,-2,2,3\}$.

```ng-fill
id: rule-list-fill
title: Rule and list
cols: Rule | Pairs
row: $y=x^3$, $x$ prime, $x<6$ | [[(2, 8), (3, 27), (5, 125)]]
row: $y=x+4$, $x\in\{0,1,2\}$ | [[(0, 4), (1, 5), (2, 6)]]
row: [[$y=3x$, $x\in\{2,3,4\}$]] | (2, 6), (3, 9), (4, 12)
row: $x-y$ odd, on $\{1,2,3\}$ | [[(1, 2), (2, 1), (2, 3), (3, 2)]]
```

:::tip Not every x takes part
For $y=3x$ on $\{1,2,\dots,14\}$ only 1, 2, 3, 4 have a partner. The domain is $\{1,2,3,4\}$, although the relation is "on" the big set.
:::

**In one breath:** Test each x: does its partner live in the second set?

## Relations on endless sets

*NCERT Example 19 · Exercise 2.2, Q 9 · Miscellaneous Exercise, Q 9*

On $\mathbf Z$ you cannot list the pairs, so you argue with letters. Three claims come up again and again. Is it true for **all** members?

1. $(a,a)\in R$?
2. If $(a,b)\in R$, then $(b,a)\in R$?
3. If $(a,b)$ and $(b,c)\in R$, then $(a,c)\in R$?

Let $R=\{(a,b):a,b\in\mathbf Z,\ a-b\text{ is even}\}$. (1) $a-a=0$ is even. (2) If $a-b$ is even, so is $b-a$. (3) $a-c=(a-b)+(b-c)$, a sum of two even numbers. All true.

For $a=b^2$ on $\mathbf N$ all three fail. One counter-example each:

- $(2,2)$: $2\ne4$.
- $(4,2)$ is in, $(2,4)$ is not.
- $(16,4)$ and $(4,2)$ are in, $(16,2)$ is not.

```ng-explain
id: three-claims-check
prompt: Test the three claims for “a < b” on N.
lines: 3
answer: (1) false: 1 < 1 fails. (2) false: 1 < 2 but not 2 < 1. (3) true: a < b and b < c give a < c.
```

**In one breath:** Prove with letters, or break it with one pair of numbers.

## How many relations are there?

*NCERT 2.3, Note · Example 9 · Exercise 2.2, Q 8*

Every pair of $A\times B$ is either kept or left. That is one yes or no for each of $pq$ pairs:

:::formula Number of relations
If $n(A)=p$ and $n(B)=q$, there are
$$2^{pq}$$
relations from $A$ to $B$.
:::

Keeping none is allowed ($\phi$), and so is keeping all ($A\times B$). For our 12 pairs: $2^{12}=4096$ relations, and "divides" is only one of them.

```ng-numerical
id: num-relations
title: Count the relations
question: $n(A)={{p}}$ and $n(B)={{q}}$. How many relations are there from $A$ to $B$?
var: p | 2 | 3 | 1
var: q | 2 | 4 | 1
let: m = p*q
answer: 2^(p*q)
dp: 0
tol: 0.01
step: There are ${{p}}\times{{q}}={{m}}$ pairs, each kept or left.
step: $2^{ {{m}} }=$ **{{2^(p*q):0}}**
```

**In one breath:** 2 to the power "number of pairs".

## A function: exactly one y for every x

*NCERT 2.4, Definition 5*

<figure class="fig" id="tests">
<svg viewBox="0 0 340 176" role="img" aria-label="Three arrow diagrams. Left: every x has one arrow, two arrows meet at one y. Middle: one x has two arrows. Right: one x has no arrow" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="24" cy="92" rx="15" ry="52" class="u" stroke-width="2"/><ellipse cx="88" cy="92" rx="15" ry="52" stroke-width="2"/><circle cx="24" cy="56" r="3" fill="currentColor" stroke="none"/><circle cx="24" cy="92" r="3" fill="currentColor" stroke="none"/><circle cx="24" cy="128" r="3" fill="currentColor" stroke="none"/><circle cx="88" cy="56" r="3.6" fill="#E0B400" stroke="none"/><circle cx="88" cy="92" r="3" fill="currentColor" stroke="none"/><circle cx="88" cy="128" r="3.6" fill="#E0B400" stroke="none"/><path d="M29.0,56.0L82.0,56.0M76.6,53.4L82.0,56.0L76.6,58.6"/><path d="M29.0,92.0L82.0,56.0M76.1,56.9L82.0,56.0L79.0,61.2"/><path d="M29.0,128.0L82.0,128.0M76.6,125.4L82.0,128.0L76.6,130.6"/><text x="56" y="22" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">function</text><text x="56" y="166" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">one each</text><ellipse cx="138" cy="92" rx="15" ry="52" class="u" stroke-width="2"/><ellipse cx="202" cy="92" rx="15" ry="52" stroke-width="2"/><circle cx="138" cy="56" r="3" fill="currentColor" stroke="none"/><circle cx="138" cy="92" r="3" fill="currentColor" stroke="none"/><circle cx="138" cy="128" r="3" fill="currentColor" stroke="none"/><circle cx="202" cy="56" r="3.6" fill="#E0B400" stroke="none"/><circle cx="202" cy="92" r="3.6" fill="#E0B400" stroke="none"/><circle cx="202" cy="128" r="3.6" fill="#E0B400" stroke="none"/><path d="M143.0,56.0L196.0,56.0M190.6,53.4L196.0,56.0L190.6,58.6"/><path d="M143.0,56.0L196.0,92.0M193.0,86.8L196.0,92.0L190.1,91.1"/><path d="M143.0,92.0L196.0,92.0M190.6,89.4L196.0,92.0L190.6,94.6"/><path d="M143.0,128.0L196.0,128.0M190.6,125.4L196.0,128.0L190.6,130.6"/><text x="170" y="22" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">not</text><text x="170" y="166" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">two from one x</text><ellipse cx="252" cy="92" rx="15" ry="52" class="u" stroke-width="2"/><ellipse cx="316" cy="92" rx="15" ry="52" stroke-width="2"/><circle cx="252" cy="56" r="3" fill="currentColor" stroke="none"/><circle cx="252" cy="92" r="3" fill="currentColor" stroke="none"/><circle cx="252" cy="128" r="3" fill="currentColor" stroke="none"/><circle cx="316" cy="56" r="3.6" fill="#E0B400" stroke="none"/><circle cx="316" cy="92" r="3.6" fill="#E0B400" stroke="none"/><circle cx="316" cy="128" r="3" fill="currentColor" stroke="none"/><path d="M257.0,56.0L310.0,92.0M307.0,86.8L310.0,92.0L304.1,91.1"/><path d="M257.0,92.0L310.0,56.0M304.1,56.9L310.0,56.0L307.0,61.2"/><text x="284" y="22" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">not</text><text x="284" y="166" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">one x has none</text></svg>
<figcaption>Look only at the left side: does exactly one arrow leave every x?</figcaption>
</figure>

:::formula Function from A to B
A relation from $A$ to $B$ is a **function** if **every** member of $A$ has **one and only one** image in $B$.
:::

Two ways to fail:

- some $x$ has **no** image,
- some $x$ has **two** images.

Two arrows may meet at one $y$, and members of $B$ may be left out. Every member of your class has exactly one birthday; two friends may share it.

"Divides" fails twice: 5 has no image, and 2 has two.

```ng-video
id: video-function
title: Relations and functions | Grade 11 | Math | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=26Jj8WCbodU
channel: Khan Academy India - English
note: For each example say aloud which x breaks the rule, or that none does.
```

```ng-mnemonic
id: mn-one-arrow
title: What makes a function?
trick: **Every x speaks, and nobody says two things.**
meaning: Every x speaks: no x without an image.
meaning: Nobody says two things: never two images for one x. Two x may say the same.
prompt: Which two things are forbidden in a function?
```

```ng-fill
id: function-fill
title: Function or not?
cols: From → to | Function?
row: person → blood group | [[yes: one each]]
row: blood group → person | [[no: many people]]
row: child → mother | [[yes]]
row: mother → child | [[no: maybe two]]
row: book → number of pages | [[yes]]
```

**In one breath:** Every x has an image, and only one.

## Test a list of pairs

*NCERT Examples 10, 11 · Exercise 2.3, Q 1 · Miscellaneous Exercise, Q 10*

Two checks, always on the **first** places:

1. Is every member of $A$ there?
2. Does a first member come back with a different partner?

:::skeleton Worked example: from A = {1, 2, 3, 4} to N (3 marks)
$f=\{(1,5),(2,5),(3,8),(4,2)\}$: each of 1 to 4 occurs once: a function. Range $\{2,5,8\}$ [1]

$g=\{(1,3),(2,4),(2,6),(3,1),(4,1)\}$: 2 has the images 4 and 6: not a function [1]

$h=\{(1,2),(3,4),(4,5)\}$: 2 has no image: not a function from $A$ [1]
:::

:::tip No first set given?
If the question gives only the pairs, the domain is the set of first members, and only check 2 is left.
:::

```ng-explain
id: list-test-check
prompt: Is {(2, 7), (4, 7), (6, 7)} a function? Is the relation with all pairs swapped?
lines: 2
answer: Yes: domain {2, 4, 6}, range {7}. Swapped it is {(7, 2), (7, 4), (7, 6)}: 7 has three images, so no.
```

**In one breath:** Repeated first member with a new partner: not a function.

## f(x): the machine

*NCERT 2.4, Example 12 · Exercise 2.3, Q 3, 4*

<figure class="fig" id="machine">
<svg viewBox="0 0 340 112" role="img" aria-label="The number 4 goes into a box marked double, then add 1, and 9 comes out" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="38" y="62" font-size="22" text-anchor="middle" fill="currentColor" stroke="none">4</text><path d="M56.0,55.0L98.0,55.0M91.7,52.0L98.0,55.0L91.7,58.0"/><rect x="104" y="22" width="132" height="66" rx="10" class="u" stroke-width="2"/><text x="170" y="48" font-size="18" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic" font-weight="700">f</text><text x="170" y="70" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">double, then add 1</text><path d="M242.0,55.0L284.0,55.0M277.7,52.0L284.0,55.0L277.7,58.0"/><text x="306" y="62" font-size="22" text-anchor="middle" fill="currentColor" stroke="none">9</text><circle cx="306" cy="55" r="19" stroke="#E0B400" stroke-width="2.8"/><text x="38" y="96" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">x, the input</text><text x="300" y="96" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">f(x), the image</text></svg>
<figcaption>f is the machine. f(4) = 9 is what comes out for 4.</figcaption>
</figure>

$f:A\to B$ is read "$f$ from $A$ to $B$". If $(a,b)\in f$, we write

$$f(a)=b$$

$b$ is the **image** of $a$, and $a$ is a **[[pre-image]]** of $b$. For the machine, $f(x)=2x+1$: put the input into **every** place where $x$ stands. $f(-3)=-5$ and $f(a+1)=2(a+1)+1=2a+3$.

A thermometer scale is such a machine: $t(C)=\dfrac{9C}5+32$ turns °C into °F. Body temperature: $t(37)=98.6$.

```ng-numerical
id: num-fahrenheit
title: Read the machine backwards
question: $t(C)=\dfrac{9C}{5}+32$. For which $C$ is $t(C)={{F}}$?
var: C | 10 | 45 | 5
let: F = 9*C/5+32
answer: C
dp: 0
tol: 0.5
step: $\dfrac{9C}{5}={{F}}-32={{F-32}}$
step: $C=\dfrac59\times{{F-32}}=$ **{{C:0}}**
```

:::tip f is not f(x)
$f$ is the whole function, $f(x)$ is one number. And $f(a+1)$ is not $f(a)+1$.
:::

**In one breath:** f(x) is the one y that belongs to x.

## Real functions: find the domain

*NCERT Definition 6 · Example 21 · Miscellaneous Exercise, Q 3*

A **[[real function|real-function]]** takes real numbers in and gives real numbers out. Often only a formula is given. Then the domain is **every real $x$ for which the formula gives a real number**. Two things can stop it:

:::formula Two gates for the domain
Under a fraction bar: not 0

Under a square root: not negative
:::

:::skeleton Worked example: fraction (3 marks)
*Domain of $f(x)=\dfrac{x^2+1}{x^2-x-6}$*

Not allowed: $x^2-x-6=0$ [1]

$(x-3)(x+2)=0$, so $x=3$ or $x=-2$ [1]

Domain $=\mathbf R-\{-2,3\}$ [1]
:::

:::skeleton Worked example: root (2 marks)
*Domain of $g(x)=\sqrt{2x-7}$*

$2x-7\ge0$ gives $x\ge\dfrac72$ [1½]. Domain $=\left[\dfrac72,\infty\right)$ [½]
:::

A root in the denominator meets both gates: $\dfrac1{\sqrt{x-2}}$ needs $x-2>0$.

```ng-fill
id: domain-fill
title: Which x may enter?
cols: Formula | Domain
row: $x^2-5x$ | [[$\mathbf R$]]
row: $\frac{1}{x+4}$ | [[$\mathbf R-\{-4\}$]]
row: $\sqrt{5-x}$ | [[$(-\infty,5]$]]
row: $\frac{x}{x^2+1}$ | [[$\mathbf R$: never 0 below]]
row: $\frac{1}{\sqrt{x-2}}$ | [[$(2,\infty)$]]
```

**In one breath:** No zero below, no negative under a root; all other x may enter.

## Read domain and range from a graph

*NCERT 2.4.1*

The **graph** of $f$ is the set of all points $(x,f(x))$.

```ng-figure
id: shadow
title: Two shadows
svg:
<svg viewBox="0 0 330 184" role="img" aria-label="A curve above the x axis from 1 to 5. Its shadow on the x axis is the domain, its shadow on the y axis is the range" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M46.0,146.0L310.0,146.0M304.6,143.4L310.0,146.0L304.6,148.6"/><path d="M66.0,159.6L66.0,10.0M63.4,15.4L66.0,10.0L68.6,15.4"/><text x="311" y="140" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">x</text><text x="75" y="16" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">y</text><path d="M106.0,108.0L108.7,109.2L111.3,110.3L114.0,111.3L116.7,112.3L119.3,113.2L122.0,114.0L124.7,114.8L127.3,115.5L130.0,116.1L132.7,116.7L135.3,117.2L138.0,117.6L140.7,118.0L143.3,118.3L146.0,118.5L148.7,118.7L151.3,118.8L154.0,118.8L156.7,118.8L159.3,118.7L162.0,118.5L164.7,118.3L167.3,118.0L170.0,117.6L172.7,117.2L175.3,116.7L178.0,116.1L180.7,115.5L183.3,114.8L186.0,114.0L188.7,113.2L191.3,112.3L194.0,111.3L196.7,110.3L199.3,109.2L202.0,108.0L204.7,106.8L207.3,105.5L210.0,104.1L212.7,102.7L215.3,101.2L218.0,99.7L220.7,98.0L223.3,96.3L226.0,94.6L228.7,92.7L231.3,90.8L234.0,88.9L236.7,86.9L239.3,84.8L242.0,82.6L244.7,80.4L247.3,78.1L250.0,75.7L252.7,73.3L255.3,70.8L258.0,68.2L260.7,65.6L263.3,62.9L266.0,60.2" stroke-width="2.2"/><circle cx="106" cy="108.029" r="3.4" fill="currentColor" stroke="none"/><circle cx="266" cy="60.1568" r="3.4" fill="currentColor" stroke="none"/><path d="M106,146L106,108.029" stroke-dasharray="4 4" stroke-opacity="0.6"/><path d="M266,146L266,60.1568" stroke-dasharray="4 4" stroke-opacity="0.6"/><path d="M66,118.8L154,118.8" stroke-dasharray="4 4" stroke-opacity="0.6"/><path d="M66,60.1568L266,60.1568" stroke-dasharray="4 4" stroke-opacity="0.6"/><path d="M106,146L266,146" class="u" stroke-width="5"/><path d="M66,118.8L66,60.1568" stroke="#E0B400" stroke-width="5"/><text x="186" y="166" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">domain</text><text x="30" y="93.9" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">range</text></svg>
caption: Light from above gives the domain, light from the side gives the range.
part: 246, 146 | Domain | All x that have a point of the graph above or below them. Here [1, 5].
part: 66, 112 | Range | All heights that occur. It starts at the lowest point, not at the left end.
part: 154, 119 | Lowest point | The range begins at this height.
```

Which curves are graphs of functions? Slide a vertical line across: that is the **[[vertical line test|vertical-line-test]]**.

<figure class="fig" id="vline">
<svg viewBox="0 0 340 182" role="img" aria-label="Left: a vertical line cuts a circle twice. Right: it cuts a parabola once" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M15.8,92.0L154.4,92.0M149.0,89.4L154.4,92.0L149.0,94.6"/><path d="M84.0,158.0L84.0,17.2M81.4,22.6L84.0,17.2L86.6,22.6"/><text x="155.4" y="86" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">x</text><text x="93" y="23.2" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">y</text><circle cx="84" cy="92" r="48" stroke-width="2.2"/><path d="M110.4,162.4L110.4,21.6" class="u" stroke-width="2"/><circle cx="110.4" cy="51.9121" r="3.6" fill="#E0B400" stroke="none"/><circle cx="110.4" cy="132.088" r="3.6" fill="#E0B400" stroke="none"/><text x="84" y="178" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">two y for one x: no</text><path d="M178.0,146.0L326.8,146.0M321.4,143.4L326.8,146.0L321.4,148.6"/><path d="M250.0,156.0L250.0,18.0M247.4,23.4L250.0,18.0L252.6,23.4"/><text x="327.8" y="140" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">x</text><text x="259" y="24" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">y</text><path d="M187.6,37.8L189.7,44.9L191.8,51.8L193.8,58.4L195.9,64.8L198.0,70.9L200.1,76.8L202.2,82.4L204.2,87.8L206.3,93.0L208.4,97.9L210.5,102.6L212.6,107.1L214.6,111.3L216.7,115.2L218.8,119.0L220.9,122.4L223.0,125.7L225.0,128.7L227.1,131.5L229.2,134.0L231.3,136.3L233.4,138.3L235.4,140.1L237.5,141.7L239.6,143.0L241.7,144.1L243.8,144.9L245.8,145.5L247.9,145.9L250.0,146.0L252.1,145.9L254.2,145.5L256.2,144.9L258.3,144.1L260.4,143.0L262.5,141.7L264.6,140.1L266.6,138.3L268.7,136.3L270.8,134.0L272.9,131.5L275.0,128.7L277.0,125.7L279.1,122.4L281.2,119.0L283.3,115.2L285.4,111.3L287.4,107.1L289.5,102.6L291.6,97.9L293.7,93.0L295.8,87.8L297.8,82.4L299.9,76.8L302.0,70.9L304.1,64.8L306.2,58.4L308.2,51.8L310.3,44.9L312.4,37.8" stroke-width="2.2"/><path d="M288.4,164L288.4,22" class="u" stroke-width="2"/><circle cx="288.4" cy="105.04" r="3.6" fill="#E0B400" stroke="none"/><text x="250" y="178" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">one y for every x: yes</text></svg>
<figcaption>A vertical line stands for one x. It may meet the graph once at most.</figcaption>
</figure>

```ng-explain
id: vline-check
prompt: Is x = y² the graph of a function of x? Name an x that decides.
lines: 2
answer: No. For x = 4 both y = 2 and y = −2 fit, so the line x = 4 cuts the curve twice.
```

**In one breath:** Shadow on the x-axis: domain. Shadow on the y-axis: range.

## Straight graphs: identity, constant, linear

*NCERT 2.4.1 (i), (ii) · Examples 18, 20 · Miscellaneous Exercise, Q 8*

<figure class="fig" id="lines">
<svg viewBox="0 0 340 160" role="img" aria-label="Three straight graphs: y equals x through the origin, the level line y equals 2, and y equals 2x minus 1 which cuts the y axis at minus 1" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M7.6,78.0L108.4,78.0M103.0,75.4L108.4,78.0L103.0,80.6"/><path d="M58.0,132.0L58.0,18.6M55.4,24.0L58.0,18.6L60.6,24.0"/><path d="M14.8,121.2L16.2,119.8L17.7,118.3L19.1,116.9L20.6,115.4L22.0,114.0L23.4,112.6L24.9,111.1L26.3,109.7L27.8,108.2L29.2,106.8L30.6,105.4L32.1,103.9L33.5,102.5L35.0,101.0L36.4,99.6L37.8,98.2L39.3,96.7L40.7,95.3L42.2,93.8L43.6,92.4L45.0,91.0L46.5,89.5L47.9,88.1L49.4,86.6L50.8,85.2L52.2,83.8L53.7,82.3L55.1,80.9L56.6,79.4L58.0,78.0L59.4,76.6L60.9,75.1L62.3,73.7L63.8,72.2L65.2,70.8L66.6,69.4L68.1,67.9L69.5,66.5L71.0,65.0L72.4,63.6L73.8,62.2L75.3,60.7L76.7,59.3L78.2,57.8L79.6,56.4L81.0,55.0L82.5,53.5L83.9,52.1L85.4,50.6L86.8,49.2L88.2,47.8L89.7,46.3L91.1,44.9L92.6,43.4L94.0,42.0L95.4,40.6L96.9,39.1L98.3,37.7L99.8,36.2L101.2,34.8" stroke="#E0B400" stroke-width="2.8"/><text x="58" y="152" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">f(x) = x</text><circle cx="76" cy="60" r="3.6" fill="#E0B400" stroke="none"/><circle cx="94" cy="42" r="3.6" fill="#E0B400" stroke="none"/><path d="M119.6,78.0L220.4,78.0M215.0,75.4L220.4,78.0L215.0,80.6"/><path d="M170.0,132.0L170.0,18.6M167.4,24.0L170.0,18.6L172.6,24.0"/><path d="M123.2,42.0L124.8,42.0L126.3,42.0L127.9,42.0L129.4,42.0L131.0,42.0L132.6,42.0L134.1,42.0L135.7,42.0L137.2,42.0L138.8,42.0L140.4,42.0L141.9,42.0L143.5,42.0L145.0,42.0L146.6,42.0L148.2,42.0L149.7,42.0L151.3,42.0L152.8,42.0L154.4,42.0L156.0,42.0L157.5,42.0L159.1,42.0L160.6,42.0L162.2,42.0L163.8,42.0L165.3,42.0L166.9,42.0L168.4,42.0L170.0,42.0L171.6,42.0L173.1,42.0L174.7,42.0L176.2,42.0L177.8,42.0L179.4,42.0L180.9,42.0L182.5,42.0L184.0,42.0L185.6,42.0L187.2,42.0L188.7,42.0L190.3,42.0L191.8,42.0L193.4,42.0L195.0,42.0L196.5,42.0L198.1,42.0L199.6,42.0L201.2,42.0L202.8,42.0L204.3,42.0L205.9,42.0L207.4,42.0L209.0,42.0L210.6,42.0L212.1,42.0L213.7,42.0L215.2,42.0L216.8,42.0" stroke="#E0B400" stroke-width="2.8"/><text x="170" y="152" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">f(x) = 2</text><text x="161" y="35" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2</text><path d="M231.6,78.0L332.4,78.0M327.0,75.4L332.4,78.0L327.0,80.6"/><path d="M282.0,132.0L282.0,18.6M279.4,24.0L282.0,18.6L284.6,24.0"/><path d="M267.6,124.8L268.4,123.2L269.2,121.6L270.0,119.9L270.8,118.3L271.6,116.7L272.5,115.1L273.3,113.5L274.1,111.8L274.9,110.2L275.7,108.6L276.5,107.0L277.3,105.4L278.1,103.7L278.9,102.1L279.8,100.5L280.6,98.9L281.4,97.3L282.2,95.6L283.0,94.0L283.8,92.4L284.6,90.8L285.4,89.2L286.2,87.5L287.0,85.9L287.9,84.3L288.7,82.7L289.5,81.1L290.3,79.4L291.1,77.8L291.9,76.2L292.7,74.6L293.5,73.0L294.3,71.3L295.1,69.7L295.9,68.1L296.8,66.5L297.6,64.9L298.4,63.2L299.2,61.6L300.0,60.0L300.8,58.4L301.6,56.8L302.4,55.1L303.2,53.5L304.1,51.9L304.9,50.3L305.7,48.7L306.5,47.0L307.3,45.4L308.1,43.8L308.9,42.2L309.7,40.6L310.5,38.9L311.3,37.3L312.1,35.7L313.0,34.1L313.8,32.5L314.6,30.8L315.4,29.2L316.2,27.6" stroke="#E0B400" stroke-width="2.8"/><text x="282" y="152" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">f(x) = 2x − 1</text><circle cx="282" cy="96" r="3.6" fill="#E0B400" stroke="none"/><text x="270" y="101" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">−1</text><circle cx="300" cy="60" r="3.6" fill="#E0B400" stroke="none"/></svg>
<figcaption>Return x · always say 2 · a slope and a start.</figcaption>
</figure>

- **[[Identity function|identity-function]]** $f(x)=x$: domain $\mathbf R$, range $\mathbf R$.
- **[[Constant function|constant-function]]** $f(x)=c$: domain $\mathbf R$, range $\{c\}$, one single number.
- **[[Linear function|linear-function]]** $f(x)=mx+c$: $m$ is the [[slope]], $c$ the height at $x=0$.

:::skeleton Worked example: two values fix a line (3 marks)
*$f$ is linear, $f(2)=1$ and $f(5)=10$. Find $f(x)$.*

Let $f(x)=mx+c$: $\ 2m+c=1$ and $5m+c=10$ [1]

Subtract: $3m=9$, so $m=3$, $c=-5$ [1½]

$$\boxed{f(x)=3x-5}$$ [½]
:::

```ng-graph
id: graph-linear
title: What do m and c do?
x: value of x | -4 | 4
y: height | -8 | 8
curve: y = mx + c | m*x+c
slider: m | slope $m$ | -3 | 3 | 0.5 | 2
slider: c | start $c$ | -5 | 5 | 1 | -1
preset: identity | m=1, c=0
preset: constant 3 | m=0, c=3
note: $m=0$ gives a constant function, $m=1$ with $c=0$ the identity.
```

```ng-explain
id: linear-check
prompt: f = {(0, 4), (1, 1), (2, −2), (3, −5)} is part of a linear function. Find f(x) and f(10).
lines: 2
answer: Each step of 1 in x lowers y by 3 and f(0) = 4, so f(x) = 4 − 3x and f(10) = −26.
```

**In one breath:** x gives x, x gives c, x gives mx + c: three straight lines.

## Polynomial functions: x² and x³

*NCERT 2.4.1 (iii) · Examples 13, 14*

A **[[polynomial function|polynomial-function]]** has the form

$$a_0+a_1x+a_2x^2+\dots+a_nx^n$$

with real coefficients and powers $0,1,2,\dots$ Its domain is all of $\mathbf R$. So $x^4+\sqrt2\,x$ is one: the root sits on the coefficient. $x^{2/3}+2x$ is not: the power is no whole number.

<figure class="fig" id="squarecube">
<svg viewBox="0 0 340 184" role="img" aria-label="Left: the parabola y equals x squared, never below the x axis. Right: y equals x cubed, from bottom left to top right" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M8.8,118.0L167.2,118.0M161.8,115.4L167.2,118.0L161.8,120.6"/><path d="M88.0,129.0L88.0,8.0M85.4,13.4L88.0,8.0L90.6,13.4"/><text x="168.2" y="112" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">x</text><text x="97" y="14" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">y</text><path d="M40,115L40,121"/><text x="40" y="133" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">−2</text><path d="M136,115L136,121"/><text x="136" y="133" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2</text><path d="M85,74L91,74"/><text x="81" y="78" font-size="11" text-anchor="end" fill="currentColor" stroke="none">4</text><path d="M85,19L91,19"/><text x="81" y="23" font-size="11" text-anchor="end" fill="currentColor" stroke="none">9</text><path d="M14.8,15.7L17.2,22.4L19.7,28.9L22.1,35.1L24.6,41.1L27.0,46.9L29.4,52.5L31.9,57.9L34.3,63.0L36.8,67.9L39.2,72.5L41.6,77.0L44.1,81.2L46.5,85.1L49.0,88.9L51.4,92.4L53.8,95.7L56.3,98.8L58.7,101.6L61.2,104.2L63.6,106.6L66.0,108.8L68.5,110.7L70.9,112.4L73.4,113.9L75.8,115.2L78.2,116.2L80.7,117.0L83.1,117.5L85.6,117.9L88.0,118.0L90.4,117.9L92.9,117.5L95.3,117.0L97.8,116.2L100.2,115.2L102.6,113.9L105.1,112.4L107.5,110.7L110.0,108.8L112.4,106.6L114.8,104.2L117.3,101.6L119.7,98.8L122.2,95.7L124.6,92.4L127.0,88.9L129.5,85.1L131.9,81.2L134.4,77.0L136.8,72.5L139.2,67.9L141.7,63.0L144.1,57.9L146.6,52.5L149.0,46.9L151.4,41.1L153.9,35.1L156.3,28.9L158.8,22.4L161.2,15.7" stroke="#E0B400" stroke-width="2.8"/><circle cx="136" cy="74" r="3.6" fill="#E0B400" stroke="none"/><circle cx="40" cy="74" r="3.6" fill="#E0B400" stroke="none"/><text x="88" y="152" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">y = x²</text><text x="88" y="172" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">range [0, ∞)</text><path d="M174.0,82.0L330.0,82.0M324.6,79.4L330.0,82.0L324.6,84.6"/><path d="M252.0,150.0L252.0,7.6M249.4,13.0L252.0,7.6L254.6,13.0"/><text x="331" y="76" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">x</text><text x="261" y="13.6" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">y</text><path d="M282,79L282,85"/><text x="282" y="97" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">1</text><path d="M192.0,146.0L194.0,139.8L196.0,134.0L198.0,128.7L200.0,123.7L202.0,119.0L204.0,114.8L206.0,110.8L208.0,107.2L210.0,104.0L212.0,101.0L214.0,98.3L216.0,95.8L218.0,93.6L220.0,91.7L222.0,90.0L224.0,88.5L226.0,87.2L228.0,86.1L230.0,85.2L232.0,84.4L234.0,83.7L236.0,83.2L238.0,82.8L240.0,82.5L242.0,82.3L244.0,82.2L246.0,82.1L248.0,82.0L250.0,82.0L252.0,82.0L254.0,82.0L256.0,82.0L258.0,81.9L260.0,81.8L262.0,81.7L264.0,81.5L266.0,81.2L268.0,80.8L270.0,80.3L272.0,79.6L274.0,78.8L276.0,77.9L278.0,76.8L280.0,75.5L282.0,74.0L284.0,72.3L286.0,70.4L288.0,68.2L290.0,65.7L292.0,63.0L294.0,60.0L296.0,56.8L298.0,53.2L300.0,49.2L302.0,45.0L304.0,40.3L306.0,35.3L308.0,30.0L310.0,24.2L312.0,18.0" stroke="#E0B400" stroke-width="2.8"/><circle cx="282" cy="74" r="3.6" fill="#E0B400" stroke="none"/><circle cx="222" cy="90" r="3.6" fill="#E0B400" stroke="none"/><text x="300" y="120" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">y = x³</text><text x="300" y="140" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">range R</text></svg>
<figcaption>Squares are never negative. Cubes keep the sign.</figcaption>
</figure>

$x$ and $-x$ have the same square, so the [[parabola]] is a mirror image of itself in the y-axis. Range $[0,\infty)$.

For the cube, $(-x)^3=-x^3$: a half turn about the [[origin]] maps the curve to itself.

```ng-fill
id: poly-fill
title: Polynomial function or not?
cols: Formula | Verdict
row: $3x^3-\frac12x+7$ | [[yes]]
row: $\sqrt x+1$ | [[no: power ½]]
row: $5$ | [[yes: only $a_0$]]
row: $x+\frac1x$ | [[no: power −1]]
```

**In one breath:** Whole-number powers only; x² has range [0, ∞), x³ has range R.

## Rational functions: 1/x

*NCERT 2.4.1 (iv) · Example 15*

A **[[rational function|rational-function]]** is one polynomial divided by another, for all $x$ where the lower one is not 0. The simplest is $f(x)=\dfrac1x$ on $\mathbf R-\{0\}$.

<figure class="fig" id="recip">
<svg viewBox="0 0 330 184" role="img" aria-label="The two branches of y equals 1 over x: top right and bottom left, never touching the axes" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M10.4,90.0L249.6,90.0M244.2,87.4L249.6,90.0L244.2,92.6"/><path d="M130.0,173.6L130.0,6.4M127.4,11.8L130.0,6.4L132.6,11.8"/><text x="250.6" y="84" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">x</text><text x="139" y="12.4" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">y</text><path d="M156,87L156,93"/><text x="156" y="105" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">1</text><path d="M182,87L182,93"/><text x="182" y="105" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2</text><path d="M127,71L133,71"/><text x="123" y="75" font-size="11" text-anchor="end" fill="currentColor" stroke="none">1</text><path d="M127,52L133,52"/><text x="123" y="56" font-size="11" text-anchor="end" fill="currentColor" stroke="none">2</text><path d="M136.2,10.8L138.0,28.2L139.8,39.4L141.5,47.1L143.3,52.8L145.0,57.1L146.8,60.6L148.6,63.4L150.3,65.7L152.1,67.6L153.8,69.3L155.6,70.7L157.4,71.9L159.1,73.0L160.9,74.0L162.6,74.9L164.4,75.6L166.1,76.3L167.9,77.0L169.7,77.5L171.4,78.1L173.2,78.6L174.9,79.0L176.7,79.4L178.5,79.8L180.2,80.2L182.0,80.5L183.7,80.8L185.5,81.1L187.3,81.4L189.0,81.6L190.8,81.9L192.5,82.1L194.3,82.3L196.1,82.5L197.8,82.7L199.6,82.9L201.3,83.1L203.1,83.2L204.9,83.4L206.6,83.6L208.4,83.7L210.1,83.8L211.9,84.0L213.7,84.1L215.4,84.2L217.2,84.3L218.9,84.4L220.7,84.6L222.4,84.7L224.2,84.8L226.0,84.9L227.7,84.9L229.5,85.0L231.2,85.1L233.0,85.2L234.8,85.3L236.5,85.4L238.3,85.4L240.0,85.5L241.8,85.6" stroke="#E0B400" stroke-width="2.8"/><path d="M18.2,94.4L20.0,94.5L21.7,94.6L23.5,94.6L25.2,94.7L27.0,94.8L28.8,94.9L30.5,95.0L32.3,95.1L34.0,95.1L35.8,95.2L37.6,95.3L39.3,95.4L41.1,95.6L42.8,95.7L44.6,95.8L46.3,95.9L48.1,96.0L49.9,96.2L51.6,96.3L53.4,96.4L55.1,96.6L56.9,96.8L58.7,96.9L60.4,97.1L62.2,97.3L63.9,97.5L65.7,97.7L67.5,97.9L69.2,98.1L71.0,98.4L72.7,98.6L74.5,98.9L76.3,99.2L78.0,99.5L79.8,99.8L81.5,100.2L83.3,100.6L85.1,101.0L86.8,101.4L88.6,101.9L90.3,102.5L92.1,103.0L93.9,103.7L95.6,104.4L97.4,105.1L99.1,106.0L100.9,107.0L102.6,108.1L104.4,109.3L106.2,110.7L107.9,112.4L109.7,114.3L111.4,116.6L113.2,119.4L115.0,122.9L116.7,127.2L118.5,132.9L120.2,140.6L122.0,151.8L123.8,169.2" stroke="#E0B400" stroke-width="2.8"/><circle cx="182" cy="80.5" r="3.6" fill="#E0B400" stroke="none"/><circle cx="143" cy="52" r="3.6" fill="#E0B400" stroke="none"/><circle cx="156" cy="71" r="3.6" fill="#E0B400" stroke="none"/><circle cx="104" cy="109" r="3.6" fill="#E0B400" stroke="none"/><text x="290" y="44" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">(½, 2)</text><path d="M268,42L150,52" stroke-dasharray="4 4" stroke-opacity="0.6"/><text x="290" y="122" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">(2, ½)</text><path d="M268,117L186,83.5" stroke-dasharray="4 4" stroke-opacity="0.6"/></svg>
<figcaption>Small x, large 1/x. The curve comes close to both axes and touches neither.</figcaption>
</figure>

$x=0.01$ gives 100, and $x=100$ gives 0.01.

Range: could $\dfrac1x$ ever be 0? No. Every other $y$ occurs, at $x=\dfrac1y$. So the range is $\mathbf R-\{0\}$ too.

```ng-explain
id: recip-check
prompt: Describe the graph of y = 1/(x − 3): which line does it never touch, what are domain and range?
lines: 2
answer: The same two branches moved 3 to the right. It never meets x = 3 or y = 0. Domain R − {3}, range R − {0}.
```

**In one breath:** 1/x takes every number except 0 and gives every number except 0.

## Modulus: how far from zero?

*NCERT 2.4.1 (v) · Exercise 2.3, Q 2 · Miscellaneous Exercise, Q 5*

5 degrees below zero and 5 above are equally far from 0. That distance is $|x|$, the **[[modulus|modulus-function]]**.

:::formula Modulus function
$$|x|=\begin{cases}x,&x\ge0\\-x,&x<0\end{cases}$$
Domain $\mathbf R$, range $[0,\infty)$
:::

:::tip −x can be positive
For $x=-5$ the lower line gives $-(-5)=5$. The minus sign repairs the sign; it does not make the answer negative.
:::

<figure class="fig" id="modulus">
<svg viewBox="0 0 340 166" role="img" aria-label="Left: the V shaped graph of the modulus of x with its corner at the origin. Right: the same V moved so that the corner is at 2" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M18.8,126.0L203.6,126.0M198.2,123.4L203.6,126.0L198.2,128.6"/><path d="M110.0,140.4L110.0,20.4M107.4,25.8L110.0,20.4L112.6,25.8"/><text x="204.6" y="120" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">x</text><text x="119" y="26.4" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">y</text><path d="M38,123L38,129"/><text x="38" y="141" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">−3</text><path d="M182,123L182,129"/><text x="182" y="141" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">3</text><path d="M107,54L113,54"/><text x="103" y="58" font-size="11" text-anchor="end" fill="currentColor" stroke="none">3</text><path d="M23.6,39.6L26.5,42.5L29.4,45.4L32.2,48.2L35.1,51.1L38.0,54.0L40.9,56.9L43.8,59.8L46.6,62.6L49.5,65.5L52.4,68.4L55.3,71.3L58.2,74.2L61.0,77.0L63.9,79.9L66.8,82.8L69.7,85.7L72.6,88.6L75.4,91.4L78.3,94.3L81.2,97.2L84.1,100.1L87.0,103.0L89.8,105.8L92.7,108.7L95.6,111.6L98.5,114.5L101.4,117.4L104.2,120.2L107.1,123.1L110.0,126.0L112.9,123.1L115.8,120.2L118.6,117.4L121.5,114.5L124.4,111.6L127.3,108.7L130.2,105.8L133.0,103.0L135.9,100.1L138.8,97.2L141.7,94.3L144.6,91.4L147.4,88.6L150.3,85.7L153.2,82.8L156.1,79.9L159.0,77.0L161.8,74.2L164.7,71.3L167.6,68.4L170.5,65.5L173.4,62.6L176.2,59.8L179.1,56.9L182.0,54.0L184.9,51.1L187.8,48.2L190.6,45.4L193.5,42.5L196.4,39.6" stroke="#E0B400" stroke-width="2.8"/><circle cx="182" cy="54" r="3.6" fill="#E0B400" stroke="none"/><circle cx="38" cy="54" r="3.6" fill="#E0B400" stroke="none"/><text x="110" y="162" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">y = |x|</text><path d="M210.0,126.0L322.0,126.0M316.6,123.4L322.0,126.0L316.6,128.6"/><path d="M250.0,140.4L250.0,20.4M247.4,25.8L250.0,20.4L252.6,25.8"/><text x="323" y="120" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">x</text><text x="259" y="26.4" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">y</text><path d="M218.0,51.6L219.7,53.6L221.4,55.7L223.1,57.7L224.8,59.8L226.5,61.8L228.2,63.8L229.9,65.9L231.6,67.9L233.3,70.0L235.0,72.0L236.7,74.0L238.4,76.1L240.1,78.1L241.8,80.2L243.5,82.2L245.2,84.2L246.9,86.3L248.6,88.3L250.3,90.4L252.0,92.4L253.7,94.4L255.4,96.5L257.1,98.5L258.8,100.6L260.5,102.6L262.2,104.6L263.9,106.7L265.6,108.7L267.3,110.8L269.0,112.8L270.7,114.8L272.4,116.9L274.1,118.9L275.8,121.0L277.5,123.0L279.2,125.0L280.9,124.9L282.6,122.9L284.3,120.8L286.0,118.8L287.7,116.8L289.4,114.7L291.1,112.7L292.8,110.6L294.5,108.6L296.2,106.6L297.9,104.5L299.6,102.5L301.3,100.4L303.0,98.4L304.7,96.4L306.4,94.3L308.1,92.3L309.8,90.2L311.5,88.2L313.2,86.2L314.9,84.1L316.6,82.1L318.3,80.0L320.0,78.0" stroke="#E0B400" stroke-width="2.8"/><text x="280" y="141" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">a</text><text x="275" y="162" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">y = |x − a|</text></svg>
<figcaption>|x − a| is the distance from a: the same V with its corner at a.</figcaption>
</figure>

```ng-graph
id: graph-modulus
title: Move the V
x: value of x | -5 | 5
y: height | -3 | 7
curve: the V | s*abs(x-a)+b
slider: a | corner $a$ | -3 | 3 | 1 | 1
slider: b | lift $b$ | -2 | 3 | 1 | 0
slider: s | $s$ | -1 | 1 | 2 | 1
preset: plain V | a=0, b=0, s=1
preset: upside down | a=0, b=3, s=-1
note: The corner is at $(a,b)$. For $s=1$ the range is $[b,\infty)$, for $s=-1$ it is $(-\infty,b]$.
```

```ng-video
id: video-modulus
title: Modulus function | Relations and Functions | Grade 11 | Math | Khan Academy
youtube: https://www.youtube.com/watch?v=CiZ1cUU1dgI
channel: Khan Academy India - English
note: Then sketch y = |x + 2| and write its domain and range.
```

```ng-explain
id: modulus-check
prompt: Give the range of −|x| and of |x − 4| + 1.
lines: 2
answer: −|x| is never positive: (−∞, 0]. |x − 4| is at least 0, so the second range is [1, ∞).
```

**In one breath:** |x| is distance from 0; the graph is a V.

## Signum: only the sign

*NCERT 2.4.1 (vi)*

The **[[signum function|signum-function]]** forgets the size and keeps the sign:

$$\operatorname{sgn}(x)=\begin{cases}1,&x>0\\0,&x=0\\-1,&x<0\end{cases}$$

<figure class="fig" id="signum">
<svg viewBox="0 0 300 146" role="img" aria-label="Signum: a ray at height 1 for positive x, the single point (0, 0), and a ray at height minus 1 for negative x" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M30.0,70.0L276.0,70.0M270.6,67.4L276.0,70.0L270.6,72.6"/><path d="M150.0,127.8L150.0,8.8M147.4,14.2L150.0,8.8L152.6,14.2"/><text x="277" y="64" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">x</text><text x="159" y="14.8" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">y</text><path d="M153.9,36L264,36" stroke="#E0B400" stroke-width="2.8"/><path d="M146.1,104L36,104" stroke="#E0B400" stroke-width="2.8"/><circle cx="150" cy="36" r="3.8" fill="var(--surface, #fff)" stroke="#E0B400" stroke-width="2"/><circle cx="150" cy="104" r="3.8" fill="var(--surface, #fff)" stroke="#E0B400" stroke-width="2"/><circle cx="150" cy="70" r="4.4" fill="#E0B400" stroke="none"/><text x="138" y="40" font-size="12" text-anchor="end" fill="currentColor" stroke="none">1</text><text x="164" y="108" font-size="12" text-anchor="start" fill="currentColor" stroke="none">−1</text><text x="226" y="26" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">x > 0: 1</text><text x="74" y="124" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">x &lt; 0: −1</text></svg>
<figcaption>Domain R, range {−1, 0, 1}. Rings: these points do not belong to the graph.</figcaption>
</figure>

For $x\ne0$ it equals $\dfrac{|x|}x$. At $x=0$ the fraction has no value, so 0 needs its own line.

```ng-explain
id: signum-check
prompt: Find sgn(−0.001), sgn(500) and sgn(3 − 3). For which x is sgn(x − 2) = −1?
lines: 2
answer: −1, 1, 0. For all x < 2.
```

**In one breath:** Positive gives 1, negative gives −1, zero gives 0.

## Greatest integer: the staircase

*NCERT 2.4.1 (vii)*

On the day before your 18th birthday you are "17". Age counts only completed years: that is the **[[greatest integer function|greatest-integer-function]]**. $[x]$ is the greatest integer that is **less than or equal to** $x$.

$$[4.7]=4,\quad[6]=6,\quad[-4.7]=-5$$

:::tip Negative numbers go down, too
$[-4.7]$ is $-5$, not $-4$: the integer must not be larger than $-4.7$. On the number line, always step **left**.
:::

```ng-steps
id: build-stairs
title: Build the staircase
svg:
<svg viewBox="0 0 320 176" role="img" aria-label="The staircase built step by step" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M40.8,150.0L300.0,150.0M294.6,147.4L300.0,150.0L294.6,152.6"/><path d="M60.0,168.0L60.0,13.2M57.4,18.6L60.0,13.2L62.6,18.6"/><text x="301" y="144" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">x</text><text x="69" y="19.2" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">y</text><path d="M108,147L108,153"/><text x="108" y="165" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">1</text><path d="M156,147L156,153"/><text x="156" y="165" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2</text><path d="M204,147L204,153"/><text x="204" y="165" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">3</text><path d="M252,147L252,153"/><text x="252" y="165" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">4</text><path d="M57,114L63,114"/><text x="53" y="118" font-size="11" text-anchor="end" fill="currentColor" stroke="none">1</text><path d="M57,78L63,78"/><text x="53" y="82" font-size="11" text-anchor="end" fill="currentColor" stroke="none">2</text><path d="M57,42L63,42"/><text x="53" y="46" font-size="11" text-anchor="end" fill="currentColor" stroke="none">3</text><g data-step="1"><path d="M156,78L204,78" stroke="#E0B400" stroke-width="2.8"/><circle cx="156" cy="78" r="4.4" fill="#E0B400" stroke="none"/></g><g data-step="2"><circle cx="204" cy="78" r="4.6" fill="var(--surface, #fff)" stroke="#E0B400" stroke-width="2"/><path d="M204,150L204,83.04" stroke-dasharray="4 4" stroke-opacity="0.6"/></g><g data-step="3"><circle cx="204" cy="42" r="4.4" fill="#E0B400" stroke="none"/><path d="M204,42L252,42" stroke="#E0B400" stroke-width="2.8"/><circle cx="252" cy="42" r="4.6" fill="var(--surface, #fff)" stroke="#E0B400" stroke-width="2"/></g><g data-step="4"><path d="M60,150L108,150" stroke="#E0B400" stroke-width="2.8"/><circle cx="60" cy="150" r="4.4" fill="#E0B400" stroke="none"/><circle cx="108" cy="150" r="4.6" fill="var(--surface, #fff)" stroke="#E0B400" stroke-width="2"/><path d="M108,114L156,114" stroke="#E0B400" stroke-width="2.8"/><circle cx="108" cy="114" r="4.4" fill="#E0B400" stroke="none"/><circle cx="156" cy="114" r="4.6" fill="var(--surface, #fff)" stroke="#E0B400" stroke-width="2"/></g></svg>
step: From 2 up to, but not including, 3 the answer is 2. At $x=2$ itself it is 2: a **filled dot**.
step: At $x=3$ the answer is no longer 2: a **ring** at the end of the step.
step: It jumps to 3, and the next step begins with a filled dot.
step: The same between all neighbouring integers.
```

```ng-figure
id: stairs
title: The whole staircase
svg:
<svg viewBox="0 0 300 200" role="img" aria-label="The staircase of the greatest integer function: each step starts with a filled dot at an integer and ends with a ring just before the next" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M23.0,112.0L275.0,112.0M269.6,109.4L275.0,112.0L269.6,114.6"/><path d="M140.0,193.6L140.0,18.4M137.4,23.8L140.0,18.4L142.6,23.8"/><text x="276" y="106" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">x</text><text x="149" y="24.4" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">y</text><path d="M50,109L50,115"/><text x="50" y="127" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">−3</text><path d="M80,109L80,115"/><text x="80" y="127" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">−2</text><path d="M110,109L110,115"/><text x="110" y="127" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">−1</text><path d="M170,109L170,115"/><text x="170" y="127" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">1</text><path d="M200,109L200,115"/><text x="200" y="127" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2</text><path d="M230,109L230,115"/><text x="230" y="127" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">3</text><path d="M260,109L260,115"/><text x="260" y="127" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">4</text><path d="M50,184L80,184" stroke="#E0B400" stroke-width="2.8"/><circle cx="50" cy="184" r="3.6" fill="#E0B400" stroke="none"/><circle cx="80" cy="184" r="3.8" fill="var(--surface, #fff)" stroke="#E0B400" stroke-width="2"/><path d="M80,160L110,160" stroke="#E0B400" stroke-width="2.8"/><circle cx="80" cy="160" r="3.6" fill="#E0B400" stroke="none"/><circle cx="110" cy="160" r="3.8" fill="var(--surface, #fff)" stroke="#E0B400" stroke-width="2"/><path d="M110,136L140,136" stroke="#E0B400" stroke-width="2.8"/><circle cx="110" cy="136" r="3.6" fill="#E0B400" stroke="none"/><circle cx="140" cy="136" r="3.8" fill="var(--surface, #fff)" stroke="#E0B400" stroke-width="2"/><path d="M140,112L170,112" stroke="#E0B400" stroke-width="2.8"/><circle cx="140" cy="112" r="3.6" fill="#E0B400" stroke="none"/><circle cx="170" cy="112" r="3.8" fill="var(--surface, #fff)" stroke="#E0B400" stroke-width="2"/><path d="M170,88L200,88" stroke="#E0B400" stroke-width="2.8"/><circle cx="170" cy="88" r="3.6" fill="#E0B400" stroke="none"/><circle cx="200" cy="88" r="3.8" fill="var(--surface, #fff)" stroke="#E0B400" stroke-width="2"/><path d="M200,64L230,64" stroke="#E0B400" stroke-width="2.8"/><circle cx="200" cy="64" r="3.6" fill="#E0B400" stroke="none"/><circle cx="230" cy="64" r="3.8" fill="var(--surface, #fff)" stroke="#E0B400" stroke-width="2"/><path d="M230,40L260,40" stroke="#E0B400" stroke-width="2.8"/><circle cx="230" cy="40" r="3.6" fill="#E0B400" stroke="none"/><circle cx="260" cy="40" r="3.8" fill="var(--surface, #fff)" stroke="#E0B400" stroke-width="2"/><text x="132" y="92" font-size="11" text-anchor="end" fill="currentColor" stroke="none">1</text><text x="132" y="68" font-size="11" text-anchor="end" fill="currentColor" stroke="none">2</text><text x="132" y="44" font-size="11" text-anchor="end" fill="currentColor" stroke="none">3</text><text x="148" y="140" font-size="11" text-anchor="start" fill="currentColor" stroke="none">−1</text><text x="148" y="164" font-size="11" text-anchor="start" fill="currentColor" stroke="none">−2</text><text x="148" y="188" font-size="11" text-anchor="start" fill="currentColor" stroke="none">−3</text></svg>
caption: Domain R, range Z.
part: 211, 38 | Filled: in | [3] = 3. Every step owns its left end.
part: 251, 64 | Ring: out | At 3 the value is no longer 2.
part: 30, 184 | Below zero | [−2.5] = −3, one step to the left.
```

```ng-draw
id: draw-stairs
title: Draw y = [x] from −3 to 4
svg: ref: notes#stairs
time: 4
```

```ng-video
id: video-gif
title: Greatest Integer Function | Relations and Functions | Grade | Subject | Khan Academy
youtube: https://www.youtube.com/watch?v=f0Ne5HIqnmI
channel: Khan Academy India - English
note: Write the values of [2.9], [−2.9] and [−3] before the video gives similar ones.
```

```ng-explain
id: gif-check
prompt: Find [7.99], [−0.2] and [−3]. For which x is [x] = 5?
lines: 2
answer: 7, −1, −3. For 5 ≤ x < 6.
```

**In one breath:** [x]: the nearest integer on the left, or x itself.

## Exponential and logarithm, by sight

*CBSE syllabus; not in the book's chapter*

The syllabus names two more graphs. You need their shape only.

<figure class="fig" id="explog">
<svg viewBox="0 0 340 174" role="img" aria-label="Left: y equals 2 to the power x, always above the x axis, through 1. Right: y equals log to base 2 of x, only for positive x, through 1 on the x axis" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M20.0,110.0L197.0,110.0M191.6,107.4L197.0,110.0L191.6,112.6"/><path d="M110.0,118.4L110.0,17.6M107.4,23.0L110.0,17.6L112.6,23.0"/><text x="198" y="104" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">x</text><text x="119" y="23.6" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">y</text><path d="M140,107L140,113"/><text x="140" y="125" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">1</text><path d="M170,107L170,113"/><text x="170" y="125" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2</text><path d="M107,96L113,96"/><text x="103" y="100" font-size="11" text-anchor="end" fill="currentColor" stroke="none">1</text><path d="M107,54L113,54"/><text x="103" y="58" font-size="11" text-anchor="end" fill="currentColor" stroke="none">4</text><path d="M23.0,108.1L25.8,108.0L28.5,107.9L31.2,107.7L34.0,107.6L36.8,107.4L39.5,107.3L42.2,107.1L45.0,106.9L47.7,106.7L50.5,106.5L53.2,106.2L56.0,106.0L58.8,105.7L61.5,105.4L64.2,105.1L67.0,104.8L69.8,104.5L72.5,104.1L75.2,103.7L78.0,103.3L80.8,102.9L83.5,102.4L86.2,101.9L89.0,101.4L91.8,100.8L94.5,100.2L97.2,99.6L100.0,98.9L102.8,98.2L105.5,97.4L108.2,96.6L111.0,95.7L113.8,94.7L116.5,93.7L119.2,92.7L122.0,91.5L124.8,90.3L127.5,89.0L130.2,87.6L133.0,86.2L135.8,84.6L138.5,83.0L141.2,81.2L144.0,79.3L146.8,77.3L149.5,75.1L152.2,72.8L155.0,70.4L157.8,67.8L160.5,65.0L163.2,62.1L166.0,58.9L168.8,55.6L171.5,52.0L174.2,48.2L177.0,44.2L179.8,39.9L182.5,35.2L185.2,30.3L188.0,25.1" stroke="#E0B400" stroke-width="2.8"/><circle cx="110" cy="96" r="3.6" fill="#E0B400" stroke="none"/><circle cx="140" cy="82" r="3.6" fill="#E0B400" stroke="none"/><circle cx="170" cy="54" r="3.6" fill="#E0B400" stroke="none"/><text x="96" y="164" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">y = 2ˣ</text><path d="M223.6,82.0L335.8,82.0M330.4,79.4L335.8,82.0L330.4,84.6"/><path d="M250.0,139.2L250.0,16.0M247.4,21.4L250.0,16.0L252.6,21.4"/><text x="336.8" y="76" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">x</text><text x="259" y="22" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">y</text><path d="M272,79L272,85"/><text x="272" y="97" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">1</text><path d="M294,79L294,85"/><text x="294" y="97" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2</text><path d="M254.0,136.4L255.3,127.5L256.5,120.5L257.8,114.8L259.1,109.9L260.4,105.7L261.7,102.0L263.0,98.7L264.3,95.7L265.6,93.0L266.9,90.4L268.2,88.1L269.4,85.9L270.7,83.9L272.0,82.0L273.3,80.2L274.6,78.4L275.9,76.8L277.2,75.3L278.5,73.8L279.8,72.4L281.1,71.0L282.4,69.8L283.6,68.5L284.9,67.3L286.2,66.2L287.5,65.1L288.8,64.0L290.1,62.9L291.4,61.9L292.7,61.0L294.0,60.0L295.3,59.1L296.6,58.2L297.8,57.3L299.1,56.5L300.4,55.7L301.7,54.9L303.0,54.1L304.3,53.3L305.6,52.6L306.9,51.9L308.2,51.1L309.5,50.4L310.7,49.8L312.0,49.1L313.3,48.4L314.6,47.8L315.9,47.2L317.2,46.6L318.5,46.0L319.8,45.4L321.1,44.8L322.4,44.2L323.7,43.6L324.9,43.1L326.2,42.6L327.5,42.0L328.8,41.5L330.1,41.0L331.4,40.5" stroke="#E0B400" stroke-width="2.8"/><circle cx="272" cy="82" r="3.6" fill="#E0B400" stroke="none"/><circle cx="294" cy="60" r="3.6" fill="#E0B400" stroke="none"/><text x="268" y="164" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">y = log₂ x</text></svg>
<figcaption>One doubles with every step. The other asks: how many doublings?</figcaption>
</figure>

- **$y=2^x$:** domain $\mathbf R$, range $(0,\infty)$. $2^0=1$ and $2^{-1}=\dfrac12$: small, never 0.
- **$y=\log_2x$:** the question turned round. $\log_28=3$ because $2^3=8$. Domain $(0,\infty)$, range $\mathbf R$.

Bacteria that divide every 20 minutes grow like $2^x$, with $x$ counted in 20-minute steps: after 3 hours one cell has become $2^9=512$.

```ng-explain
id: explog-check
prompt: Find 2⁻³, log₂ 32 and log₂ 1. Why is there no log₂ (−4)?
lines: 2
answer: 1/8, 5, 0. No power of 2 is negative, so nothing gives −4.
```

**In one breath:** 2ˣ is always positive; log₂ x takes only positive x.

## Two rules, one function

*NCERT Example 22 · Miscellaneous Exercise, Q 1*

A function may use different rules for different $x$. Trouble is possible only where the pieces meet.

<figure class="fig" id="join">
<svg viewBox="0 0 340 182" role="img" aria-label="Left: two pieces that meet at the same height at x equal to 2. Right: two pieces that give two heights, 4 and 6, at x equal to 2" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M26.0,140.0L167.0,140.0M161.6,137.4L167.0,140.0L161.6,142.6"/><path d="M38.0,147.8L38.0,10.0M35.4,15.4L38.0,10.0L40.6,15.4"/><text x="168" y="134" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">x</text><text x="47" y="16" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">y</text><path d="M98,137L98,143"/><text x="98" y="155" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2</text><path d="M35,88L41,88"/><text x="31" y="92" font-size="11" text-anchor="end" fill="currentColor" stroke="none">4</text><path d="M38.0,140.0L39.0,140.0L40.0,139.9L41.0,139.9L42.0,139.8L43.0,139.6L44.0,139.5L45.0,139.3L46.0,139.1L47.0,138.8L48.0,138.6L49.0,138.3L50.0,137.9L51.0,137.6L52.0,137.2L53.0,136.8L54.0,136.3L55.0,135.8L56.0,135.3L57.0,134.8L58.0,134.2L59.0,133.6L60.0,133.0L61.0,132.4L62.0,131.7L63.0,131.0L64.0,130.2L65.0,129.5L66.0,128.7L67.0,127.9L68.0,127.0L69.0,126.1L70.0,125.2L71.0,124.3L72.0,123.3L73.0,122.3L74.0,121.3L75.0,120.2L76.0,119.1L77.0,118.0L78.0,116.9L79.0,115.7L80.0,114.5L81.0,113.3L82.0,112.0L83.0,110.8L84.0,109.4L85.0,108.1L86.0,106.7L87.0,105.3L88.0,103.9L89.0,102.4L90.0,100.9L91.0,99.4L92.0,97.9L93.0,96.3L94.0,94.7L95.0,93.1L96.0,91.4L97.0,89.7L98.0,88.0" stroke="#E0B400" stroke-width="2.8"/><path d="M98.0,88.0L99.0,87.1L100.0,86.3L101.0,85.4L102.0,84.5L103.0,83.7L104.0,82.8L105.0,81.9L106.0,81.1L107.0,80.2L108.0,79.3L109.0,78.5L110.0,77.6L111.0,76.7L112.0,75.9L113.0,75.0L114.0,74.1L115.0,73.3L116.0,72.4L117.0,71.5L118.0,70.7L119.0,69.8L120.0,68.9L121.0,68.1L122.0,67.2L123.0,66.3L124.0,65.5L125.0,64.6L126.0,63.7L127.0,62.9L128.0,62.0L129.0,61.1L130.0,60.3L131.0,59.4L132.0,58.5L133.0,57.7L134.0,56.8L135.0,55.9L136.0,55.1L137.0,54.2L138.0,53.3L139.0,52.5L140.0,51.6L141.0,50.7L142.0,49.9L143.0,49.0L144.0,48.1L145.0,47.3L146.0,46.4L147.0,45.5L148.0,44.7L149.0,43.8L150.0,42.9L151.0,42.1L152.0,41.2L153.0,40.3L154.0,39.5L155.0,38.6L156.0,37.7L157.0,36.9L158.0,36.0" class="u" stroke-width="2.8"/><circle cx="98" cy="88" r="4.4" fill="#E0B400" stroke="none"/><text x="100" y="172" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">both say 4: function</text><path d="M194.0,140.0L335.0,140.0M329.6,137.4L335.0,140.0L329.6,142.6"/><path d="M206.0,147.8L206.0,10.0M203.4,15.4L206.0,10.0L208.6,15.4"/><text x="336" y="134" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">x</text><text x="215" y="16" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">y</text><path d="M266,137L266,143"/><text x="266" y="155" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2</text><path d="M203,88L209,88"/><text x="199" y="92" font-size="11" text-anchor="end" fill="currentColor" stroke="none">4</text><path d="M203,62L209,62"/><text x="199" y="66" font-size="11" text-anchor="end" fill="currentColor" stroke="none">6</text><path d="M206.0,140.0L207.0,140.0L208.0,139.9L209.0,139.9L210.0,139.8L211.0,139.6L212.0,139.5L213.0,139.3L214.0,139.1L215.0,138.8L216.0,138.6L217.0,138.3L218.0,137.9L219.0,137.6L220.0,137.2L221.0,136.8L222.0,136.3L223.0,135.8L224.0,135.3L225.0,134.8L226.0,134.2L227.0,133.6L228.0,133.0L229.0,132.4L230.0,131.7L231.0,131.0L232.0,130.2L233.0,129.5L234.0,128.7L235.0,127.9L236.0,127.0L237.0,126.1L238.0,125.2L239.0,124.3L240.0,123.3L241.0,122.3L242.0,121.3L243.0,120.2L244.0,119.1L245.0,118.0L246.0,116.9L247.0,115.7L248.0,114.5L249.0,113.3L250.0,112.0L251.0,110.8L252.0,109.4L253.0,108.1L254.0,106.7L255.0,105.3L256.0,103.9L257.0,102.4L258.0,100.9L259.0,99.4L260.0,97.9L261.0,96.3L262.0,94.7L263.0,93.1L264.0,91.4L265.0,89.7L266.0,88.0" stroke="#E0B400" stroke-width="2.8"/><path d="M266.0,62.0L266.6,61.2L267.2,60.4L267.8,59.7L268.4,58.9L269.0,58.1L269.6,57.3L270.2,56.5L270.8,55.8L271.4,55.0L272.0,54.2L272.6,53.4L273.2,52.6L273.8,51.9L274.4,51.1L275.0,50.3L275.6,49.5L276.2,48.7L276.8,48.0L277.4,47.2L278.0,46.4L278.6,45.6L279.2,44.8L279.8,44.1L280.4,43.3L281.0,42.5L281.6,41.7L282.2,40.9L282.8,40.2L283.4,39.4L284.0,38.6L284.6,37.8L285.2,37.0L285.8,36.3L286.4,35.5L287.0,34.7L287.6,33.9L288.2,33.1L288.8,32.4L289.4,31.6L290.0,30.8L290.6,30.0L291.2,29.2L291.8,28.5L292.4,27.7L293.0,26.9L293.6,26.1L294.2,25.3L294.8,24.6L295.4,23.8L296.0,23.0L296.6,22.2L297.2,21.4L297.8,20.7L298.4,19.9L299.0,19.1L299.6,18.3L300.2,17.5L300.8,16.8L301.4,16.0L302.0,15.2" class="u" stroke-width="2.8"/><circle cx="266" cy="88" r="4.4" fill="#E0B400" stroke="none"/><circle cx="266" cy="62" r="4.4" fill="#E0B400" stroke="none"/><path d="M266,140L266,62" stroke-dasharray="4 4" stroke-opacity="0.6"/><text x="268" y="172" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">4 and 6: not one</text></svg>
<figcaption>x² up to 2, then 2x (left) or 3x (right), both also at x = 2.</figcaption>
</figure>

$$f(x)=\begin{cases}x^2,&0\le x\le2\\2x,&2\le x\le4\end{cases}$$

At $x=2$ both lines speak: $2^2=4$ and $2\cdot2=4$. They agree, so $f$ is a function. With $3x$ in the second line, 2 would have the images 4 **and** 6: no function.

To draw such a graph, make a small table for each piece and mark each end: filled or ring.

```ng-explain
id: join-check
prompt: f(x) = x + k for x ≤ 1 and f(x) = 5 − x for x ≥ 1. For which k is f a function?
lines: 2
answer: At x = 1 both must agree: 1 + k = 4, so k = 3.
```

**In one breath:** Where two rules overlap, they must give the same y.

## Find the range

*NCERT Exercise 2.3, Q 2, 5 · Miscellaneous Exercise, Q 4–6*

**Way 1: build it up from what is known.** For $5-2x^2$: $x^2\ge0$, so $-2x^2\le0$, so $5-2x^2\le5$. Range $(-\infty,5]$.

**Way 2: solve for $x$.** Which $y$ have an $x$ at all?

:::skeleton Worked example: solve for x (3 marks)
*Range of $f(x)=\dfrac{x^2}{x^2+4}$, $x\in\mathbf R$*

$y(x^2+4)=x^2$, so $x^2=\dfrac{4y}{1-y}$ with $y\ne1$ [1]

$x^2\ge0$ needs $\dfrac{4y}{1-y}\ge0$, that is $0\le y<1$ [1½]

Range $=[0,1)$ [½]
:::

**Way 3: see the curve.** $y=\sqrt{16-x^2}$ means $y\ge0$ and $x^2+y^2=16$: half a circle.

<figure class="fig" id="semi">
<svg viewBox="0 0 300 164" role="img" aria-label="The upper half of a circle of radius 4: from minus 4 to 4 on the x axis, and from 0 to 4 in height" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M20.4,130.0L284.4,130.0M279.0,127.4L284.4,130.0L279.0,132.6"/><path d="M150.0,139.6L150.0,12.4M147.4,17.8L150.0,12.4L152.6,17.8"/><text x="285.4" y="124" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">x</text><text x="159" y="18.4" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">y</text><path d="M54,127L54,133"/><text x="54" y="145" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">−4</text><path d="M246,127L246,133"/><text x="246" y="145" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">4</text><text x="141" y="28" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">4</text><path d="M54.0,130.0L55.6,112.5L57.2,105.4L58.8,100.0L60.4,95.5L62.0,91.6L63.6,88.2L65.2,85.0L66.8,82.1L68.4,79.4L70.0,76.9L71.6,74.6L73.2,72.4L74.8,70.3L76.4,68.4L78.0,66.5L79.6,64.7L81.2,63.0L82.8,61.4L84.4,59.9L86.0,58.4L87.6,57.0L89.2,55.7L90.8,54.4L92.4,53.2L94.0,52.0L95.6,50.9L97.2,49.8L98.8,48.8L100.4,47.8L102.0,46.9L103.6,46.0L105.2,45.1L106.8,44.3L108.4,43.5L110.0,42.7L111.6,42.0L113.2,41.3L114.8,40.7L116.4,40.1L118.0,39.5L119.6,38.9L121.2,38.4L122.8,37.9L124.4,37.5L126.0,37.0L127.6,36.6L129.2,36.3L130.8,35.9L132.4,35.6L134.0,35.3L135.6,35.1L137.2,34.9L138.8,34.7L140.4,34.5L142.0,34.3L143.6,34.2L145.2,34.1L146.8,34.1L148.4,34.0L150.0,34.0L151.6,34.0L153.2,34.1L154.8,34.1L156.4,34.2L158.0,34.3L159.6,34.5L161.2,34.7L162.8,34.9L164.4,35.1L166.0,35.3L167.6,35.6L169.2,35.9L170.8,36.3L172.4,36.6L174.0,37.0L175.6,37.5L177.2,37.9L178.8,38.4L180.4,38.9L182.0,39.5L183.6,40.1L185.2,40.7L186.8,41.3L188.4,42.0L190.0,42.7L191.6,43.5L193.2,44.3L194.8,45.1L196.4,46.0L198.0,46.9L199.6,47.8L201.2,48.8L202.8,49.8L204.4,50.9L206.0,52.0L207.6,53.2L209.2,54.4L210.8,55.7L212.4,57.0L214.0,58.4L215.6,59.9L217.2,61.4L218.8,63.0L220.4,64.7L222.0,66.5L223.6,68.4L225.2,70.3L226.8,72.4L228.4,74.6L230.0,76.9L231.6,79.4L233.2,82.1L234.8,85.0L236.4,88.2L238.0,91.6L239.6,95.5L241.2,100.0L242.8,105.4L244.4,112.5L246.0,130.0" stroke-width="2.4"/><path d="M54,130L246,130" class="u" stroke-width="5"/><path d="M150,130L150,34" stroke="#E0B400" stroke-width="5"/><path d="M150,130L207.6,53.2" stroke-dasharray="4 4" stroke-opacity="0.6"/><path d="M207.6,130L207.6,53.2" stroke-dasharray="4 4" stroke-opacity="0.6"/><circle cx="207.6" cy="53.2" r="3.4" fill="currentColor" stroke="none"/><text x="229.6" y="49.2" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">(x, y)</text><text x="176" y="83.4" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">4</text></svg>
<figcaption>Domain [−4, 4], range [0, 4].</figcaption>
</figure>

:::tip Check the ends
Is the end value reached? $\dfrac{x^2}{x^2+4}$ is 0 at $x=0$, but never 1, since the denominator is always larger. So $[0,1)$.
:::

```ng-explain
id: range-check
prompt: Find the range of 3 − x for x > 0, and of √(x − 5).
lines: 2
answer: x > 0 gives 3 − x < 3: (−∞, 3). A root is never negative and takes every value from 0 on: [0, ∞).
```

**In one breath:** Build up from x² ≥ 0, or solve for x, or look at the curve.

## Add, subtract, multiply functions

*NCERT 2.4.2 (i)–(iv) · Example 16 · Miscellaneous Exercise, Q 7*

At each $x$ two functions give two numbers. Calculate with those numbers.

<figure class="fig" id="sum">
<svg viewBox="0 0 320 166" role="img" aria-label="At one x the height of g and the height of f are put on top of each other to give the height of f plus g" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M32.6,140.0L305.2,140.0M299.8,137.4L305.2,140.0L299.8,142.6"/><path d="M50.0,147.2L50.0,15.2M47.4,20.6L50.0,15.2L52.6,20.6"/><text x="306.2" y="134" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">x</text><text x="59" y="21.2" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">y</text><path d="M50.0,130.4L52.8,130.4L55.6,130.3L58.4,130.2L61.2,130.1L64.0,129.9L66.8,129.7L69.6,129.4L72.4,129.1L75.2,128.8L78.0,128.4L80.8,128.0L83.6,127.6L86.4,127.1L89.2,126.6L92.0,126.0L94.9,125.4L97.7,124.7L100.5,124.0L103.3,123.3L106.1,122.6L108.9,121.7L111.7,120.9L114.5,120.0L117.3,119.1L120.1,118.1L122.9,117.1L125.7,116.1L128.5,115.0L131.3,113.9L134.1,112.7L136.9,111.5L139.7,110.3L142.5,109.0L145.3,107.7L148.1,106.4L150.9,105.0L153.7,103.5L156.5,102.1L159.3,100.6L162.1,99.0L164.9,97.4L167.7,95.8L170.5,94.1L173.3,92.4L176.1,90.7L179.0,88.9L181.8,87.1L184.6,85.2L187.4,83.3L190.2,81.3L193.0,79.4L195.8,77.3L198.6,75.3L201.4,73.2L204.2,71.0L207.0,68.9L209.8,66.6L212.6,64.4L215.4,62.1L218.2,59.8" class="u" stroke-width="2"/><path d="M50.0,108.8L53.8,108.8L57.5,108.8L61.3,108.8L65.1,108.8L68.8,108.8L72.6,108.8L76.4,108.8L80.2,108.8L83.9,108.8L87.7,108.8L91.5,108.8L95.2,108.8L99.0,108.8L102.8,108.8L106.5,108.8L110.3,108.8L114.1,108.8L117.9,108.8L121.6,108.8L125.4,108.8L129.2,108.8L132.9,108.8L136.7,108.8L140.5,108.8L144.2,108.8L148.0,108.8L151.8,108.8L155.6,108.8L159.3,108.8L163.1,108.8L166.9,108.8L170.6,108.8L174.4,108.8L178.2,108.8L181.9,108.8L185.7,108.8L189.5,108.8L193.3,108.8L197.0,108.8L200.8,108.8L204.6,108.8L208.3,108.8L212.1,108.8L215.9,108.8L219.6,108.8L223.4,108.8L227.2,108.8L231.0,108.8L234.7,108.8L238.5,108.8L242.3,108.8L246.0,108.8L249.8,108.8L253.6,108.8L257.4,108.8L261.1,108.8L264.9,108.8L268.7,108.8L272.4,108.8L276.2,108.8" stroke-dasharray="5 4"/><path d="M50.0,99.2L52.7,99.2L55.3,99.1L58.0,99.0L60.6,98.9L63.3,98.8L66.0,98.6L68.6,98.3L71.3,98.1L73.9,97.8L76.6,97.4L79.2,97.1L81.9,96.7L84.6,96.2L87.2,95.7L89.9,95.2L92.5,94.7L95.2,94.1L97.8,93.5L100.5,92.8L103.2,92.1L105.8,91.4L108.5,90.7L111.1,89.9L113.8,89.0L116.5,88.2L119.1,87.3L121.8,86.3L124.4,85.4L127.1,84.4L129.8,83.3L132.4,82.2L135.1,81.1L137.7,80.0L140.4,78.8L143.0,77.6L145.7,76.3L148.4,75.0L151.0,73.7L153.7,72.4L156.3,71.0L159.0,69.5L161.7,68.1L164.3,66.6L167.0,65.0L169.6,63.5L172.3,61.9L174.9,60.2L177.6,58.5L180.3,56.8L182.9,55.1L185.6,53.3L188.2,51.5L190.9,49.6L193.6,47.7L196.2,45.8L198.9,43.9L201.5,41.9L204.2,39.8L206.8,37.8L209.5,35.7" stroke="#E0B400" stroke-width="2.8"/><path d="M177.6,140L177.6,108.8" stroke-width="3" stroke-dasharray="5 4"/><path d="M177.6,108.8L177.6,58.544" class="u" stroke-width="3"/><circle cx="177.6" cy="58.544" r="4.4" fill="#E0B400" stroke="none"/><text x="177.6" y="156" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">x</text><text x="290" y="101.8" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">g</text><text x="228.2" y="67.756" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">f</text><text x="213.5" y="31.675" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-style="italic">f + g</text></svg>
<figcaption>At each x, put the height of f on top of the height of g.</figcaption>
</figure>

:::formula Algebra of functions
$$\begin{aligned}(f+g)(x)&=f(x)+g(x)\\(f-g)(x)&=f(x)-g(x)\\(fg)(x)&=f(x)\,g(x)\\(\alpha f)(x)&=\alpha\,f(x)\end{aligned}$$
:::

$\alpha$ is a [[scalar]], here simply a real number. $f$ and $g$ must have the same domain; otherwise work where **both** exist.

Let $f(x)=x^2$ and $g(x)=3x-1$. Then $(f-g)(x)=x^2-3x+1$ and $(fg)(x)=3x^3-x^2$.

```ng-numerical
id: num-algebra
title: One x, then arithmetic
question: $f(x)=x^2+{{a}}$ and $g(x)={{b}}x-1$. Find $(fg)({{t}})$.
var: a | 2 | 6 | 1
var: b | 2 | 5 | 1
var: t | 2 | 4 | 1
let: F = t*t+a
let: H = b*t-1
answer: (t*t+a)*(b*t-1)
dp: 0
tol: 0.01
step: $f({{t}})={{F}}$ and $g({{t}})={{H}}$.
step: $(fg)({{t}})={{F}}\times{{H}}=$ **{{F*H:0}}**
```

:::tip Bracket the second function
$(f-g)(x)=x^2-(3x-1)=x^2-3x+1$. Without the bracket the last sign goes wrong.
:::

**In one breath:** (f + g)(x) means: find both numbers, then add.

## Divide functions, and watch the domain

*NCERT 2.4.2 (v) · Examples 16, 17 · Miscellaneous Exercise, Q 7*

$$\left(\frac fg\right)(x)=\frac{f(x)}{g(x)},\qquad g(x)\ne0$$

Every $x$ with $g(x)=0$ leaves the domain. For $f(x)=x^2$ and $g(x)=3x-1$ the quotient is $\dfrac{x^2}{3x-1}$ with $x\ne\dfrac13$. Write that condition; it carries a mark.

**Cancelling does not bring an $x$ back.** Compare $f(x)=x$ with $g(x)=\dfrac{x^2}x$:

<figure class="fig" id="hole">
<svg viewBox="0 0 330 178" role="img" aria-label="Left: the line y equals x. Right: the same line with a ring at the origin" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M24.0,112.0L143.6,112.0M138.2,109.4L143.6,112.0L138.2,114.6"/><path d="M76.0,153.6L76.0,34.0M73.4,39.4L76.0,34.0L78.6,39.4"/><text x="144.6" y="106" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">x</text><text x="85" y="40" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">y</text><path d="M37.0,151.0L38.7,149.3L40.4,147.6L42.1,145.9L43.8,144.2L45.5,142.6L47.1,140.9L48.8,139.2L50.5,137.5L52.2,135.8L53.9,134.1L55.6,132.4L57.3,130.7L59.0,129.0L60.7,127.3L62.4,125.7L64.0,124.0L65.7,122.3L67.4,120.6L69.1,118.9L70.8,117.2L72.5,115.5L74.2,113.8L75.9,112.1L77.6,110.4L79.2,108.8L80.9,107.1L82.6,105.4L84.3,103.7L86.0,102.0L87.7,100.3L89.4,98.6L91.1,96.9L92.8,95.2L94.5,93.5L96.2,91.8L97.8,90.2L99.5,88.5L101.2,86.8L102.9,85.1L104.6,83.4L106.3,81.7L108.0,80.0L109.7,78.3L111.4,76.6L113.0,75.0L114.7,73.3L116.4,71.6L118.1,69.9L119.8,68.2L121.5,66.5L123.2,64.8L124.9,63.1L126.6,61.4L128.3,59.7L129.9,58.0L131.6,56.4L133.3,54.7L135.0,53.0L136.7,51.3L138.4,49.6" stroke="#E0B400" stroke-width="2.8"/><text x="76" y="172" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">y = x</text><path d="M184.0,112.0L303.6,112.0M298.2,109.4L303.6,112.0L298.2,114.6"/><path d="M236.0,153.6L236.0,34.0M233.4,39.4L236.0,34.0L238.6,39.4"/><text x="304.6" y="106" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">x</text><text x="245" y="40" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">y</text><path d="M197.0,151.0L198.7,149.3L200.4,147.6L202.1,145.9L203.8,144.2L205.4,142.6L207.1,140.9L208.8,139.2L210.5,137.5L212.2,135.8L213.9,134.1L215.6,132.4L217.3,130.7L219.0,129.0L220.7,127.3L222.3,125.7L224.0,124.0L225.7,122.3L227.4,120.6L229.1,118.9L230.8,117.2L232.5,115.5L234.2,113.8L235.9,112.1L237.6,110.4L239.2,108.8L240.9,107.1L242.6,105.4L244.3,103.7L246.0,102.0L247.7,100.3L249.4,98.6L251.1,96.9L252.8,95.2L254.5,93.5L256.1,91.8L257.8,90.2L259.5,88.5L261.2,86.8L262.9,85.1L264.6,83.4L266.3,81.7L268.0,80.0L269.7,78.3L271.4,76.6L273.1,75.0L274.7,73.3L276.4,71.6L278.1,69.9L279.8,68.2L281.5,66.5L283.2,64.8L284.9,63.1L286.6,61.4L288.3,59.7L289.9,58.0L291.6,56.4L293.3,54.7L295.0,53.0L296.7,51.3L298.4,49.6" stroke="#E0B400" stroke-width="2.8"/><circle cx="236" cy="112" r="5" fill="var(--surface, #fff)" stroke="#E0B400" stroke-width="2"/><text x="236" y="172" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">y = x² ÷ x</text></svg>
<figcaption>Same formula after cancelling, but the second function has no value at 0.</figcaption>
</figure>

Two functions are equal only if they have the **same domain** and the same value at every $x$ of it.

```ng-explain
id: quotient-check
prompt: f(x) = √x and g(x) = x on [0, ∞). Find f/g and its domain.
lines: 2
answer: √x / x = 1/√x for x ≠ 0, so the domain is (0, ∞).
```

**In one breath:** Fix the domain before you cancel.

## Rules that hide a second answer

*NCERT Miscellaneous Exercise, Q 11, 12*

A rule that starts from something else than $x$ may give two answers for the same $x$.

Take $\{(ab,\ a+b):a,b\in\mathbf Z\}$. Write 6 in two ways: $6=1\cdot6$ and $6=2\cdot3$. The sums are 7 and 5. So 6 has two images: **not a function**.

The rule "$\frac pq\mapsto p$" on fractions fails the same way: $\frac12=\frac24$ would have the images 1 and 2.

Safe rules start from the number itself: "the highest prime factor of $n$" is a function on $\{2,3,4,\dots\}$, since every $n$ has exactly one.

```ng-explain
id: hidden-check
prompt: A = {14, 15, 16, 17, 18} and f(n) = the highest prime factor of n. List f and its range.
lines: 2
answer: f(14) = 7, f(15) = 5, f(16) = 2, f(17) = 17, f(18) = 3. Range {2, 3, 5, 7, 17}.
```

**In one breath:** Can the same x be written in two ways? Test both.

## How fast does f change?

*NCERT Miscellaneous Exercise, Q 2*

<figure class="fig" id="chord">
<svg viewBox="0 0 310 180" role="img" aria-label="The parabola with the points at x equal to 1 and x equal to 2 joined by a straight line; a rise of 3 over a run of 1" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M39.0,150.0L284.0,150.0M278.6,147.4L284.0,150.0L278.6,152.6"/><path d="M60.0,158.4L60.0,10.0M57.4,15.4L60.0,10.0L62.6,15.4"/><text x="285" y="144" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">x</text><text x="69" y="16" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-style="italic">y</text><path d="M130,147L130,153"/><text x="130" y="165" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">1</text><path d="M200,147L200,153"/><text x="200" y="165" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2</text><path d="M57,122L63,122"/><text x="53" y="126" font-size="11" text-anchor="end" fill="currentColor" stroke="none">1</text><path d="M57,38L63,38"/><text x="53" y="42" font-size="11" text-anchor="end" fill="currentColor" stroke="none">4</text><path d="M60.0,150.0L62.6,150.0L65.1,149.8L67.7,149.7L70.3,149.4L72.8,149.1L75.4,148.6L78.0,148.2L80.5,147.6L83.1,147.0L85.7,146.2L88.2,145.4L90.8,144.6L93.4,143.6L95.9,142.6L98.5,141.5L101.1,140.4L103.6,139.1L106.2,137.8L108.8,136.4L111.3,134.9L113.9,133.4L116.5,131.8L119.0,130.1L121.6,128.3L124.2,126.5L126.7,124.6L129.3,122.6L131.9,120.5L134.4,118.3L137.0,116.1L139.6,113.8L142.1,111.5L144.7,109.0L147.3,106.5L149.8,103.9L152.4,101.2L155.0,98.5L157.5,95.6L160.1,92.7L162.7,89.8L165.2,86.7L167.8,83.6L170.4,80.4L172.9,77.1L175.5,73.8L178.1,70.3L180.6,66.8L183.2,63.3L185.8,59.6L188.3,55.9L190.9,52.1L193.5,48.2L196.0,44.3L198.6,40.2L201.2,36.1L203.7,31.9L206.3,27.7L208.9,23.4L211.4,19.0L214.0,14.5" stroke-width="2.2"/><path d="M130,122L200,38" stroke="#E0B400" stroke-width="2.8"/><path d="M130,122L200,122" stroke-dasharray="4 4" stroke-opacity="0.6"/><path d="M200,122L200,38" stroke-dasharray="4 4" stroke-opacity="0.6"/><circle cx="130" cy="122" r="4" fill="#E0B400" stroke="none"/><circle cx="200" cy="38" r="4" fill="#E0B400" stroke="none"/><text x="165" y="137" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">run 1</text><text x="208" y="82.8" font-size="12" text-anchor="start" fill="currentColor" stroke="none">rise 3</text></svg>
<figcaption>From x = 1 to x = 2, x² rises by 3.</figcaption>
</figure>

The change of $f$ divided by the change of $x$ is the slope of the gold line. For $f(x)=x^2$ and a tiny step:

$$\frac{f(2.1)-f(2)}{2.1-2}=\frac{4.41-4}{0.1}=4.1$$

With a step $h$: $\dfrac{(2+h)^2-2^2}h=4+h$. The smaller the step, the closer to 4. Chapter 12 turns this into the derivative.

```ng-numerical
id: num-change
title: Average rate of change
question: $f(x)=x^2$. Find $\dfrac{f({{b}})-f({{a}})}{ {{b}}-{{a}} }$.
var: a | 1 | 5 | 1
var: s | 0.1 | 0.5 | 0.1
let: b = a+s
answer: 2*a+s
dp: 1
tol: 0.5
step: $b^2-a^2=(b-a)(b+a)$, so the fraction is simply $a+b$.
step: ${{a}}+{{b}}=$ **{{2*a+s:1}}**
```

**In one breath:** Rise over run between two points of a graph.

## All graphs on one page

*NCERT 2.4.1*

<figure class="fig" id="gallery">
<svg viewBox="0 0 340 190" role="img" aria-label="Eight small graphs marked A to H: a straight line through the origin, a parabola, a cubic, two branches, a V, two level rays with a point, a staircase and a level line" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M9.3,48.0L82.4,48.0M77.0,45.4L82.4,48.0L77.0,50.6"/><path d="M45.0,83.7L45.0,10.6M42.4,16.0L45.0,10.6L47.6,16.0"/><path d="M14.4,78.6L15.4,77.6L16.4,76.6L17.5,75.5L18.5,74.5L19.5,73.5L20.5,72.5L21.5,71.5L22.6,70.4L23.6,69.4L24.6,68.4L25.6,67.4L26.6,66.4L27.7,65.3L28.7,64.3L29.7,63.3L30.7,62.3L31.7,61.3L32.8,60.2L33.8,59.2L34.8,58.2L35.8,57.2L36.8,56.2L37.9,55.1L38.9,54.1L39.9,53.1L40.9,52.1L41.9,51.1L43.0,50.0L44.0,49.0L45.0,48.0L46.0,47.0L47.0,46.0L48.1,44.9L49.1,43.9L50.1,42.9L51.1,41.9L52.1,40.9L53.2,39.8L54.2,38.8L55.2,37.8L56.2,36.8L57.2,35.8L58.3,34.7L59.3,33.7L60.3,32.7L61.3,31.7L62.3,30.7L63.4,29.6L64.4,28.6L65.4,27.6L66.4,26.6L67.4,25.6L68.5,24.5L69.5,23.5L70.5,22.5L71.5,21.5L72.5,20.5L73.6,19.4L74.6,18.4L75.6,17.4" stroke="#E0B400" stroke-width="2.8"/><text x="9" y="18" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">A</text><path d="M93.3,48.0L166.4,48.0M161.0,45.4L166.4,48.0L161.0,50.6"/><path d="M129.0,83.7L129.0,10.6M126.4,16.0L129.0,10.6L131.6,16.0"/><path d="M104.3,12.3L105.2,14.6L106.0,16.9L106.8,19.0L107.6,21.2L108.5,23.2L109.3,25.1L110.1,27.0L110.9,28.8L111.7,30.5L112.6,32.1L113.4,33.7L114.2,35.1L115.0,36.5L115.9,37.8L116.7,39.1L117.5,40.2L118.3,41.3L119.1,42.3L120.0,43.2L120.8,44.0L121.6,44.8L122.4,45.5L123.2,46.1L124.1,46.6L124.9,47.0L125.7,47.4L126.5,47.6L127.4,47.8L128.2,48.0L129.0,48.0L129.8,48.0L130.6,47.8L131.5,47.6L132.3,47.4L133.1,47.0L133.9,46.6L134.8,46.1L135.6,45.5L136.4,44.8L137.2,44.0L138.0,43.2L138.9,42.3L139.7,41.3L140.5,40.2L141.3,39.1L142.1,37.8L143.0,36.5L143.8,35.1L144.6,33.7L145.4,32.1L146.3,30.5L147.1,28.8L147.9,27.0L148.7,25.1L149.5,23.2L150.4,21.2L151.2,19.0L152.0,16.9L152.8,14.6L153.7,12.3" stroke="#E0B400" stroke-width="2.8"/><text x="93" y="18" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">B</text><path d="M177.3,48.0L250.4,48.0M245.0,45.4L250.4,48.0L245.0,50.6"/><path d="M213.0,83.7L213.0,10.6M210.4,16.0L213.0,10.6L215.6,16.0"/><path d="M191.8,81.2L192.5,78.0L193.2,75.0L193.9,72.2L194.6,69.6L195.3,67.2L196.0,65.0L196.7,63.0L197.4,61.1L198.1,59.4L198.8,57.8L199.5,56.4L200.2,55.2L201.0,54.0L201.7,53.0L202.4,52.2L203.1,51.4L203.8,50.7L204.5,50.1L205.2,49.6L205.9,49.2L206.6,48.9L207.3,48.6L208.0,48.4L208.8,48.3L209.5,48.2L210.2,48.1L210.9,48.0L211.6,48.0L212.3,48.0L213.0,48.0L213.7,48.0L214.4,48.0L215.1,48.0L215.8,47.9L216.5,47.8L217.2,47.7L218.0,47.6L218.7,47.4L219.4,47.1L220.1,46.8L220.8,46.4L221.5,45.9L222.2,45.3L222.9,44.6L223.6,43.8L224.3,43.0L225.0,42.0L225.8,40.8L226.5,39.6L227.2,38.2L227.9,36.6L228.6,34.9L229.3,33.0L230.0,31.0L230.7,28.8L231.4,26.4L232.1,23.8L232.8,21.0L233.5,18.0L234.2,14.8" stroke="#E0B400" stroke-width="2.8"/><text x="177" y="18" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">C</text><path d="M261.3,48.0L334.4,48.0M329.0,45.4L334.4,48.0L329.0,50.6"/><path d="M297.0,83.7L297.0,10.6M294.4,16.0L297.0,10.6L299.6,16.0"/><path d="M305.2,12.6L305.6,14.4L306.0,16.0L306.5,17.4L306.9,18.8L307.3,20.0L307.7,21.1L308.2,22.1L308.6,23.1L309.0,24.0L309.5,24.8L309.9,25.6L310.3,26.3L310.8,27.0L311.2,27.6L311.6,28.2L312.1,28.8L312.5,29.3L312.9,29.8L313.3,30.3L313.8,30.8L314.2,31.2L314.6,31.6L315.1,32.0L315.5,32.4L315.9,32.7L316.4,33.1L316.8,33.4L317.2,33.7L317.6,34.0L318.1,34.3L318.5,34.6L318.9,34.8L319.4,35.1L319.8,35.3L320.2,35.6L320.7,35.8L321.1,36.0L321.5,36.2L322.0,36.4L322.4,36.6L322.8,36.8L323.2,37.0L323.7,37.2L324.1,37.3L324.5,37.5L325.0,37.7L325.4,37.8L325.8,38.0L326.3,38.1L326.7,38.3L327.1,38.4L327.6,38.5L328.0,38.7L328.4,38.8L328.8,38.9L329.3,39.0L329.7,39.2L330.1,39.3L330.6,39.4L331.0,39.5" stroke="#E0B400" stroke-width="2.8"/><path d="M263.0,56.5L263.4,56.6L263.9,56.7L264.3,56.8L264.7,57.0L265.2,57.1L265.6,57.2L266.0,57.3L266.4,57.5L266.9,57.6L267.3,57.7L267.7,57.9L268.2,58.0L268.6,58.2L269.0,58.3L269.5,58.5L269.9,58.7L270.3,58.8L270.8,59.0L271.2,59.2L271.6,59.4L272.0,59.6L272.5,59.8L272.9,60.0L273.3,60.2L273.8,60.4L274.2,60.7L274.6,60.9L275.1,61.2L275.5,61.4L275.9,61.7L276.4,62.0L276.8,62.3L277.2,62.6L277.6,62.9L278.1,63.3L278.5,63.6L278.9,64.0L279.4,64.4L279.8,64.8L280.2,65.2L280.7,65.7L281.1,66.2L281.5,66.7L281.9,67.2L282.4,67.8L282.8,68.4L283.2,69.0L283.7,69.7L284.1,70.4L284.5,71.2L285.0,72.0L285.4,72.9L285.8,73.9L286.3,74.9L286.7,76.0L287.1,77.2L287.5,78.6L288.0,80.0L288.4,81.6L288.8,83.4" stroke="#E0B400" stroke-width="2.8"/><text x="261" y="18" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">D</text><path d="M9.3,142.0L82.4,142.0M77.0,139.4L82.4,142.0L77.0,144.6"/><path d="M45.0,177.7L45.0,104.6M42.4,110.0L45.0,104.6L47.6,110.0"/><path d="M14.4,111.4L15.4,112.4L16.4,113.4L17.5,114.5L18.5,115.5L19.5,116.5L20.5,117.5L21.5,118.5L22.6,119.6L23.6,120.6L24.6,121.6L25.6,122.6L26.6,123.6L27.7,124.7L28.7,125.7L29.7,126.7L30.7,127.7L31.7,128.7L32.8,129.8L33.8,130.8L34.8,131.8L35.8,132.8L36.8,133.8L37.9,134.9L38.9,135.9L39.9,136.9L40.9,137.9L41.9,138.9L43.0,140.0L44.0,141.0L45.0,142.0L46.0,141.0L47.0,140.0L48.1,138.9L49.1,137.9L50.1,136.9L51.1,135.9L52.1,134.9L53.2,133.8L54.2,132.8L55.2,131.8L56.2,130.8L57.2,129.8L58.3,128.7L59.3,127.7L60.3,126.7L61.3,125.7L62.3,124.7L63.4,123.6L64.4,122.6L65.4,121.6L66.4,120.6L67.4,119.6L68.5,118.5L69.5,117.5L70.5,116.5L71.5,115.5L72.5,114.5L73.6,113.4L74.6,112.4L75.6,111.4" stroke="#E0B400" stroke-width="2.8"/><text x="9" y="112" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">E</text><path d="M93.3,142.0L166.4,142.0M161.0,139.4L166.4,142.0L161.0,144.6"/><path d="M129.0,177.7L129.0,104.6M126.4,110.0L129.0,104.6L131.6,110.0"/><path d="M131.55,125L161.3,125" stroke="#E0B400" stroke-width="2.8"/><path d="M96.7,159L126.45,159" stroke="#E0B400" stroke-width="2.8"/><circle cx="129" cy="125" r="3" fill="var(--surface, #fff)" stroke="#E0B400" stroke-width="2"/><circle cx="129" cy="159" r="3" fill="var(--surface, #fff)" stroke="#E0B400" stroke-width="2"/><circle cx="129" cy="142" r="3" fill="#E0B400" stroke="none"/><text x="93" y="112" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">F</text><path d="M177.3,142.0L250.4,142.0M245.0,139.4L250.4,142.0L245.0,144.6"/><path d="M213.0,177.7L213.0,104.6M210.4,110.0L213.0,104.6L215.6,110.0"/><path d="M179,176L196,176" stroke="#E0B400" stroke-width="2.8"/><circle cx="179" cy="176" r="2.6" fill="#E0B400" stroke="none"/><circle cx="196" cy="176" r="2.6" fill="var(--surface, #fff)" stroke="#E0B400" stroke-width="2"/><path d="M196,159L213,159" stroke="#E0B400" stroke-width="2.8"/><circle cx="196" cy="159" r="2.6" fill="#E0B400" stroke="none"/><circle cx="213" cy="159" r="2.6" fill="var(--surface, #fff)" stroke="#E0B400" stroke-width="2"/><path d="M213,142L230,142" stroke="#E0B400" stroke-width="2.8"/><circle cx="213" cy="142" r="2.6" fill="#E0B400" stroke="none"/><circle cx="230" cy="142" r="2.6" fill="var(--surface, #fff)" stroke="#E0B400" stroke-width="2"/><path d="M230,125L247,125" stroke="#E0B400" stroke-width="2.8"/><circle cx="230" cy="125" r="2.6" fill="#E0B400" stroke="none"/><circle cx="247" cy="125" r="2.6" fill="var(--surface, #fff)" stroke="#E0B400" stroke-width="2"/><text x="177" y="112" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">G</text><path d="M261.3,142.0L334.4,142.0M329.0,139.4L334.4,142.0L329.0,144.6"/><path d="M297.0,177.7L297.0,104.6M294.4,110.0L297.0,104.6L299.6,110.0"/><path d="M264.7,121.6L265.8,121.6L266.9,121.6L267.9,121.6L269.0,121.6L270.1,121.6L271.2,121.6L272.2,121.6L273.3,121.6L274.4,121.6L275.5,121.6L276.5,121.6L277.6,121.6L278.7,121.6L279.8,121.6L280.9,121.6L281.9,121.6L283.0,121.6L284.1,121.6L285.2,121.6L286.2,121.6L287.3,121.6L288.4,121.6L289.5,121.6L290.5,121.6L291.6,121.6L292.7,121.6L293.8,121.6L294.8,121.6L295.9,121.6L297.0,121.6L298.1,121.6L299.2,121.6L300.2,121.6L301.3,121.6L302.4,121.6L303.5,121.6L304.5,121.6L305.6,121.6L306.7,121.6L307.8,121.6L308.8,121.6L309.9,121.6L311.0,121.6L312.1,121.6L313.1,121.6L314.2,121.6L315.3,121.6L316.4,121.6L317.5,121.6L318.5,121.6L319.6,121.6L320.7,121.6L321.8,121.6L322.8,121.6L323.9,121.6L325.0,121.6L326.1,121.6L327.1,121.6L328.2,121.6L329.3,121.6" stroke="#E0B400" stroke-width="2.8"/><text x="261" y="112" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">H</text></svg>
<figcaption>Cover the table. Name all eight, with domain and range.</figcaption>
</figure>

```ng-fill
id: gallery-fill
title: Name, domain, range
cols: Graph | Domain | Range
row: A: $x$ | [[$\mathbf R$]] | [[$\mathbf R$]]
row: B: $x^2$ | [[$\mathbf R$]] | [[$[0,\infty)$]]
row: C: $x^3$ | [[$\mathbf R$]] | [[$\mathbf R$]]
row: D: $1/x$ | [[$\mathbf R-\{0\}$]] | [[$\mathbf R-\{0\}$]]
row: E: $\lvert x\rvert$ | [[$\mathbf R$]] | [[$[0,\infty)$]]
row: F: sgn | [[$\mathbf R$]] | [[{−1, 0, 1}]]
row: G: $[x]$ | [[$\mathbf R$]] | [[$\mathbf Z$]]
row: H: constant $c$ | [[$\mathbf R$]] | [[$\{c\}$]]
```

```ng-draw
id: draw-gallery
title: Draw all eight from memory
svg: ref: notes#gallery
time: 8
```

**In one breath:** Eight shapes: know each with its domain and range.

## The six questions, settled

1. **Two dice.** $6\times6=36$ ordered pairs: blue 2, gold 5 is not blue 5, gold 2.
2. **Swapped.** Icy sea near Svalbard, in the Arctic. Order matters.
3. **Ravi.** Not a function: one name, two numbers. Number → owner is one.
4. **Age.** $[17.99\dots]=17$, the greatest integer function.
5. **Circle.** No: a vertical line cuts it twice. The upper half alone is one.
6. **The gene.** Three letters → amino acid is a function: a cell never has to choose. Backwards it is not: alanine has four spellings.

```ng-fill
id: say-fill
title: The question says … you write …
cols: The question says | You do
row: “find x and y” from equal pairs | [[two equations, place by place]]
row: “number of relations” | [[$2^{pq}$]]
row: “is it a function?” | [[every x? only one y?]]
row: “find the domain” | [[no 0 below, no negative under a root]]
row: “find the range” | [[build up, or solve for x]]
row: “f/g” | [[the fraction and where g = 0]]
row: “draw the graph” | [[table, points, filled dots and rings]]
```

**In one breath:** Who goes with whom? If every x has exactly one y, it is a function.
