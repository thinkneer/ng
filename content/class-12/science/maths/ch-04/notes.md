# Ch 4 · Determinants

A [[square matrix|square-matrix]] is a table of numbers. Its **[[determinant]]** is one number squeezed out of that table. What could a single number say about nine others? Quite a lot, because it answers one question: ***how much does this matrix stretch area, and is the answer zero?*** The last part matters most. Zero means something has been flattened, and what is flat cannot be blown up again. The famous 5-marker of this chapter, "find $A^{-1}$ and hence solve", always starts with that check.

*Read beside the book:* [NCERT Mathematics Part I, Chapter 4](https://ncert.nic.in/textbook.php?lemh1=4-6). The line in italics under each heading says where the idea sits in the book.

:::tip You need from earlier
- **Products and transposes of matrices** (Class 12, Ch 3 Matrices): row times column, $(AB)'=B'A'$.
- **Area of a triangle from its vertices** (Class 10, Coordinate Geometry): the same formula, now written as a determinant.
- **A pair of linear equations** and when it has a unique solution (Class 10, Pair of Linear Equations in Two Variables).
- **Absolute value** $|x|$ (Class 11, Linear Inequalities; Class 9, Number Systems).
:::

## One number for a square table

*NCERT 4.1, 4.2.1, 4.2.2 · Examples 1, 2 · Exercise 4.1, Q 1, 2*

A $2\times2$ matrix moves points: $\begin{bmatrix}3&1\\1&2\end{bmatrix}$ sends $(1,0)$ to its first column $(3,1)$ and $(0,1)$ to its second column $(1,2)$. Watch the unit square between them.

```ng-figure
id: ch04-stretch
title: What the matrix does to a square
svg:
<svg viewBox="0 0 330 166" role="img" aria-label="A unit square becomes a parallelogram of area 5 with sides to (3, 1) and (1, 2)" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M14,140L14,20" stroke-width="0.6" stroke-opacity="0.3"/><path d="M54,140L54,20" stroke-width="0.6" stroke-opacity="0.3"/><path d="M94,140L94,20" stroke-width="0.6" stroke-opacity="0.3"/><path d="M14,140L94,140" stroke-width="0.6" stroke-opacity="0.3"/><path d="M14,100L94,100" stroke-width="0.6" stroke-opacity="0.3"/><path d="M14,60L94,60" stroke-width="0.6" stroke-opacity="0.3"/><path d="M14,20L94,20" stroke-width="0.6" stroke-opacity="0.3"/><rect x="14" y="100" width="40" height="40" class="uf" fill-opacity="0.18" stroke="none"/><path d="M14,140L54,140L54,100L14,100Z" class="u" stroke-width="2"/><path d="M14,140L54,140M45.8,136.3L54,140L45.8,143.7" stroke-width="2.4"/><path d="M14,140L14,100M10.3,108.2L14,100L17.7,108.2" stroke-width="2.4"/><path d="M100,80L126,80M117.8,76.3L126,80L117.8,83.7" stroke="#E0B400" stroke-width="3"/><path d="M132,140L132,20" stroke-width="0.6" stroke-opacity="0.3"/><path d="M172,140L172,20" stroke-width="0.6" stroke-opacity="0.3"/><path d="M212,140L212,20" stroke-width="0.6" stroke-opacity="0.3"/><path d="M252,140L252,20" stroke-width="0.6" stroke-opacity="0.3"/><path d="M292,140L292,20" stroke-width="0.6" stroke-opacity="0.3"/><path d="M132,140L292,140" stroke-width="0.6" stroke-opacity="0.3"/><path d="M132,100L292,100" stroke-width="0.6" stroke-opacity="0.3"/><path d="M132,60L292,60" stroke-width="0.6" stroke-opacity="0.3"/><path d="M132,20L292,20" stroke-width="0.6" stroke-opacity="0.3"/><path d="M132,140L252,100L292,20L172,60Z" class="uf" fill-opacity="0.18" stroke="none"/><path d="M132,140L252,100L292,20L172,60Z" class="u" stroke-width="2"/><path d="M132,140L252,100M243.0,99.1L252,100L245.4,106.1" stroke-width="2.4"/><path d="M132,140L172,60M165.0,65.7L172,60L171.6,69.0" stroke-width="2.4"/><text x="34" y="158" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">area 1</text><text x="212" y="158" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">area 5</text><text x="260" y="114" text-anchor="start" font-size="13" fill="currentColor" stroke="none">(3, 1)</text><text x="170" y="53" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">(1, 2)</text></svg>
caption: The unit square becomes a parallelogram of area 5. That 5 is the determinant.
part: 192, 120 | Column 1: (3, 1) | Where the side along the x-axis goes.
part: 152, 100 | Column 2: (1, 2) | Where the side along the y-axis goes.
part: 222, 72 | The new area | 3 × 2 − 1 × 1 = 5 square units.
```

The number is "main [[diagonal]] minus the other diagonal":

:::formula Determinant of a $2\times2$ matrix
$$\begin{vmatrix}a&b\\c&d\end{vmatrix}=ad-bc$$
:::

It is written $|A|$, $\det A$ or $\Delta$. Only square matrices have one. For a $1\times1$ matrix, $|[a]|=a$.

:::tip These bars are not modulus
$|A|$ is read "determinant of $A$", and it may be negative. $\begin{vmatrix}1&2\\3&4\end{vmatrix}=-2$. The minus sign says the square was also turned over, like a page.
:::

```ng-video
id: video-det-area
title: The determinant | Chapter 6, Essence of linear algebra
youtube: https://www.youtube.com/watch?v=Ip3X9LOh2dk
channel: 3Blue1Brown
note: Watch the square being stretched, squashed and turned over. Then draw on squared paper what $\begin{bmatrix}2&1\\0&3\end{bmatrix}$ does to the unit square, and count its new area (6).
```

```ng-fill
id: fill-det-two
title: Find the determinant
cols: Matrix | Determinant
row: $\begin{bmatrix}4&3\\2&5\end{bmatrix}$ | [[$20-6=14$]]
row: $\begin{bmatrix}2&-3\\4&1\end{bmatrix}$ | [[$2-(-12)=14$]]
row: $\begin{bmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{bmatrix}$ | [[$\cos^2\theta+\sin^2\theta=1$: a turn keeps area]]
row: $\begin{bmatrix}-7\end{bmatrix}$ | [[$-7$]]
```

**In one breath:** $\begin{vmatrix}a&b\\c&d\end{vmatrix}=ad-bc$. It is the number of times area grows, with a minus sign if the shape is turned over.

## Why ad − bc

*NCERT 4.2.2, with a proof the book leaves out*

Put the [[parallelogram]] in a box and cut away what is not wanted.

<figure class="fig" id="ch04-cut">
<svg viewBox="0 0 330 216" role="img" aria-label="A box a+b wide and c+d high with two rectangles bc and four triangles cut away leaves the parallelogram" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M44,192L218,134L276,18L102,76Z" fill="#E0B400" fill-opacity="0.35" stroke="none"/><rect x="218" y="134" width="58" height="58" class="uf" fill-opacity="0.18" stroke="none"/><rect x="44" y="18" width="58" height="58" class="uf" fill-opacity="0.18" stroke="none"/><rect x="44" y="18" width="232" height="174" stroke-width="1.6"/><path d="M44,192L218,134L276,18L102,76Z" stroke-width="2.2"/><path d="M218,192L218,134" /><path d="M218,134L276,134" /><path d="M44,76L102,76" /><path d="M102,76L102,18" /><text x="247" y="167.64" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">bc</text><text x="73" y="51.64" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">bc</text><text x="174.5" y="180.4" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">½ac</text><text x="151.3" y="36.56" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">½ac</text><text x="259.76" y="109.64" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">½bd</text><text x="60.82" y="105" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">½bd</text><text x="160" y="109.64" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">ad − bc</text><text x="131" y="210" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">a = 3</text><text x="247" y="210" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">b = 1</text><text x="284" y="165.9" text-anchor="start" font-size="13" fill="currentColor" stroke="none">c = 1</text><text x="284" y="76" text-anchor="start" font-size="13" fill="currentColor" stroke="none">d = 2</text></svg>
<figcaption>Box minus two rectangles minus four triangles. The columns are (a, c) and (b, d).</figcaption>
</figure>

The box is $(a+b)$ wide and $(c+d)$ high. The two triangles marked $\tfrac12ac$ make $ac$, the two marked $\tfrac12bd$ make $bd$, and there are two rectangles $bc$:

$$\begin{aligned}&(a+b)(c+d)-ac-bd-2bc\\&=ad-bc\end{aligned}$$

With our numbers: $12-3-2-2=5$.

```ng-draw
id: draw-cut
title: The box proof of ad − bc
svg: ref: notes#ch04-cut
time: 5
```

```ng-explain
id: explain-box
prompt: Redo the cut for the columns $(4,1)$ and $(1,3)$. Write the area of the box and of each piece, then the area left.
lines: 3
answer: Box 5 × 4 = 20. Triangles: 4 × 1 = 4 and 1 × 3 = 3 in pairs. Rectangles: 2 × (1 × 1) = 2. Left: 20 − 4 − 3 − 2 = 11, and 4 × 3 − 1 × 1 = 11.
```

**In one breath:** Box, minus two rectangles, minus two pairs of triangles, leaves $ad-bc$.

## When the number is zero

*NCERT 4.1 · Definitions 4, 5*

Take $\begin{bmatrix}2&4\\1&2\end{bmatrix}$. Its columns $(2,1)$ and $(4,2)$ point the same way, so the square has nowhere to spread.

<figure class="fig" id="ch04-flat">
<svg viewBox="0 0 330 150" role="img" aria-label="A unit square squashed on to a single line through (2, 1) and (4, 2)" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M16,122L16,20" stroke-width="0.6" stroke-opacity="0.3"/><path d="M50,122L50,20" stroke-width="0.6" stroke-opacity="0.3"/><path d="M84,122L84,20" stroke-width="0.6" stroke-opacity="0.3"/><path d="M16,122L84,122" stroke-width="0.6" stroke-opacity="0.3"/><path d="M16,88L84,88" stroke-width="0.6" stroke-opacity="0.3"/><path d="M16,54L84,54" stroke-width="0.6" stroke-opacity="0.3"/><path d="M16,20L84,20" stroke-width="0.6" stroke-opacity="0.3"/><rect x="16" y="88" width="34" height="34" class="uf" fill-opacity="0.18" stroke="none"/><path d="M16,122L50,122L50,88L16,88Z" class="u" stroke-width="2"/><path d="M98,74L128,74M119.8,70.3L128,74L119.8,77.7" stroke="#E0B400" stroke-width="3"/><path d="M140,122L140,20" stroke-width="0.6" stroke-opacity="0.3"/><path d="M174,122L174,20" stroke-width="0.6" stroke-opacity="0.3"/><path d="M208,122L208,20" stroke-width="0.6" stroke-opacity="0.3"/><path d="M242,122L242,20" stroke-width="0.6" stroke-opacity="0.3"/><path d="M276,122L276,20" stroke-width="0.6" stroke-opacity="0.3"/><path d="M310,122L310,20" stroke-width="0.6" stroke-opacity="0.3"/><path d="M140,122L310,122" stroke-width="0.6" stroke-opacity="0.3"/><path d="M140,88L310,88" stroke-width="0.6" stroke-opacity="0.3"/><path d="M140,54L310,54" stroke-width="0.6" stroke-opacity="0.3"/><path d="M140,20L310,20" stroke-width="0.6" stroke-opacity="0.3"/><path d="M140,122L310,37" stroke-dasharray="4 4" stroke-opacity="0.7"/><path d="M140,122L276,54M267.0,54.4L276,54L270.3,61.0" class="u" stroke-width="3"/><path d="M140,122L208,88M199.0,88.4L208,88L202.3,95.0" stroke-width="3"/><text x="216" y="104" text-anchor="start" font-size="13" fill="currentColor" stroke="none">(2, 1)</text><text x="270" y="45" text-anchor="end" font-size="13" fill="currentColor" stroke="none">(4, 2)</text><text x="33" y="142" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">area 1</text><text x="225" y="142" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">area 0: one line</text></svg>
<figcaption>Every point lands on one line. Many points share a landing place, so nobody can say where they came from.</figcaption>
</figure>

The determinant is $2\times2-4\times1=0$. Such a matrix is **[[singular|singular-matrix]]**. If $|A|\ne0$ it is **[[non-singular|non-singular-matrix]]**.

You met this in Class 10. Two equations with coefficients $a_1,b_1$ and $a_2,b_2$ have one solution when $\dfrac{a_1}{a_2}\ne\dfrac{b_1}{b_2}$. Clear the fractions and it says $a_1b_2-a_2b_1\ne0$: the determinant is not zero.

```ng-numerical
id: num-singular-k
title: Make it singular
question: For which value of $k$ is $\begin{bmatrix} {{a}}&{{a*m:0}}\\{{c}}&k\end{bmatrix}$ singular?
var: a | 2 | 5 | 1
var: m | 2 | 4 | 1
var: c | 2 | 7 | 1
answer: c*m
dp: 0
tol: 0.01
step: Singular means determinant 0: ${{a}}k-{{a*m:0}}\times{{c}}=0$.
step: $k={{a*m*c:0}}\div{{a}}=$ **{{c*m:0}}**
step: Look at the matrix: column 2 is {{m}} times column 1. That is what flat means.
```

**In one breath:** $|A|=0$ means singular: the shape is flattened and cannot be recovered. $|A|\ne0$ means non-singular.

## Opening a determinant of order 3

*NCERT 4.2.3 · Exercise 4.1, Q 5, 6*

For order 3, let each number of row 1 strike out its own row and column. A small determinant of order 2 remains. Multiply, and join with the signs $+,-,+$.

<figure class="fig" id="ch04-strikes">
<svg viewBox="0 0 330 166" role="img" aria-label="Row 1 of M: strike out its row and each column in turn, with signs plus, minus, plus" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="36" y="54" width="30" height="56" class="uf" fill-opacity="0.18" stroke="none"/><rect x="66" y="54" width="30" height="56" class="uf" fill-opacity="0.18" stroke="none"/><rect x="8" y="28" width="26" height="24" fill="#E0B400" fill-opacity="0.35" stroke="none"/><path d="M6,26V110M96,26V110" stroke-width="1.6"/><text x="21" y="45" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">1</text><text x="51" y="45" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">2</text><text x="81" y="45" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">1</text><text x="21" y="73" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">0</text><text x="51" y="73" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">1</text><text x="81" y="73" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">3</text><text x="21" y="101" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">2</text><text x="51" y="101" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">1</text><text x="81" y="101" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">−1</text><path d="M10,40L92,40" stroke-opacity="0.45"/><path d="M21,29L21,107" stroke-opacity="0.45"/><text x="51" y="16" text-anchor="middle" font-size="17" fill="currentColor" stroke="none">+</text><text x="51" y="132" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">1 × (−4)</text><rect x="116" y="54" width="30" height="56" class="uf" fill-opacity="0.18" stroke="none"/><rect x="176" y="54" width="30" height="56" class="uf" fill-opacity="0.18" stroke="none"/><rect x="148" y="28" width="26" height="24" fill="#E0B400" fill-opacity="0.35" stroke="none"/><path d="M116,26V110M206,26V110" stroke-width="1.6"/><text x="131" y="45" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">1</text><text x="161" y="45" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">2</text><text x="191" y="45" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">1</text><text x="131" y="73" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">0</text><text x="161" y="73" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">1</text><text x="191" y="73" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">3</text><text x="131" y="101" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">2</text><text x="161" y="101" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">1</text><text x="191" y="101" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">−1</text><path d="M120,40L202,40" stroke-opacity="0.45"/><path d="M161,29L161,107" stroke-opacity="0.45"/><text x="161" y="16" text-anchor="middle" font-size="17" fill="currentColor" stroke="none">−</text><text x="161" y="132" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">2 × (−6)</text><rect x="226" y="54" width="30" height="56" class="uf" fill-opacity="0.18" stroke="none"/><rect x="256" y="54" width="30" height="56" class="uf" fill-opacity="0.18" stroke="none"/><rect x="288" y="28" width="26" height="24" fill="#E0B400" fill-opacity="0.35" stroke="none"/><path d="M226,26V110M316,26V110" stroke-width="1.6"/><text x="241" y="45" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">1</text><text x="271" y="45" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">2</text><text x="301" y="45" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">1</text><text x="241" y="73" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">0</text><text x="271" y="73" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">1</text><text x="301" y="73" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">3</text><text x="241" y="101" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">2</text><text x="271" y="101" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">1</text><text x="301" y="101" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">−1</text><path d="M230,40L312,40" stroke-opacity="0.45"/><path d="M301,29L301,107" stroke-opacity="0.45"/><text x="271" y="16" text-anchor="middle" font-size="17" fill="currentColor" stroke="none">+</text><text x="271" y="132" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">1 × (−2)</text><text x="165" y="156" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">(−4) − (−12) + (−2) = 6</text></svg>
<figcaption>Our matrix M for the whole chapter. Each number of row 1 meets the 2 × 2 block it leaves behind.</figcaption>
</figure>

:::skeleton Worked example: expanding along row 1 (2 marks)
*Evaluate $|M|$ for $M=\begin{bmatrix}1&2&1\\0&1&3\\2&1&-1\end{bmatrix}$.*

$|M|=1\begin{vmatrix}1&3\\1&-1\end{vmatrix}-2\begin{vmatrix}0&3\\2&-1\end{vmatrix}+1\begin{vmatrix}0&1\\2&1\end{vmatrix}$ [1]

$=1(-4)-2(-6)+1(-2)=\boxed{6}$ [1]
:::

What does 6 measure? In three dimensions the matrix turns a unit cube into a slanted box, and its [[volume]] is 6.

```ng-video
id: video-det-3x3
title: Finding the determinant of a 3x3 matrix method 1 | Matrices | Precalculus | Khan Academy
youtube: https://www.youtube.com/watch?v=v4MenooI1J0
channel: Khan Academy
note: Watch the expansion along the first row with signs $+,-,+$. Then evaluate $\begin{vmatrix}1&2&0\\3&-1&4\\0&2&1\end{vmatrix}$ on paper (answer $-15$).
```

```ng-numerical
id: num-expand-three
title: Expand and evaluate
question: Evaluate $\begin{vmatrix} {{a}}&2&1\\3&{{b}}&-1\\{{c}}&1&2\end{vmatrix}$.
var: a | 2 | 6 | 1
var: b | 2 | 5 | 1
var: c | 1 | 4 | 1
answer: a*(2*b+1)-2*(6+c)+(3-b*c)
dp: 0
tol: 0.01
step: First block: ${{a}}[{{b}}\times2-(-1)(1)]={{a}}\times{{2*b+1:0}}={{a*(2*b+1):0}}$
step: Second block: $-2[3\times2-(-1)({{c}})]=-2\times{{6+c:0}}={{-2*(6+c):0}}$
step: Third block: $+1[3\times1-{{b}}\times{{c}}]={{3-b*c:0}}$
step: Total $=$ **{{a*(2*b+1)-2*(6+c)+(3-b*c):0}}**
```

**In one breath:** Strike the row and column, take the $2\times2$ block, multiply, and join with $+,-,+$.

## Choose the laziest line

*NCERT 4.2.3, Remarks · Examples 3, 4 · Exercise 4.1, Q 5*

You may expand along any row or any column. All six ways give the same value, so pick the line with the most zeros. Only the signs need care: they follow a chessboard with $+$ in the corner.

<figure class="fig" id="ch04-signs">
<svg viewBox="0 0 330 178" role="img" aria-label="A chessboard of signs starting with plus in the corner; row 2 column 3 is minus" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="60" y="16" width="46" height="46" class="uf" fill-opacity="0.18" stroke="none"/><rect x="106" y="16" width="46" height="46" stroke="none"/><rect x="152" y="16" width="46" height="46" class="uf" fill-opacity="0.18" stroke="none"/><rect x="60" y="62" width="46" height="46" stroke="none"/><rect x="106" y="62" width="46" height="46" class="uf" fill-opacity="0.18" stroke="none"/><rect x="152" y="62" width="46" height="46" stroke="none"/><rect x="60" y="108" width="46" height="46" class="uf" fill-opacity="0.18" stroke="none"/><rect x="106" y="108" width="46" height="46" stroke="none"/><rect x="152" y="108" width="46" height="46" class="uf" fill-opacity="0.18" stroke="none"/><rect x="152" y="62" width="46" height="46" fill="#E0B400" fill-opacity="0.35" stroke="none"/><rect x="60" y="16" width="138" height="138" stroke-width="1.6"/><path d="M106,16L106,154" stroke-opacity="0.5"/><path d="M152,16L152,154" stroke-opacity="0.5"/><path d="M60,62L198,62" stroke-opacity="0.5"/><path d="M60,108L198,108" stroke-opacity="0.5"/><text x="83" y="45" text-anchor="middle" font-size="20" fill="currentColor" stroke="none">+</text><text x="129" y="45" text-anchor="middle" font-size="20" fill="currentColor" stroke="none">−</text><text x="175" y="45" text-anchor="middle" font-size="20" fill="currentColor" stroke="none">+</text><text x="83" y="91" text-anchor="middle" font-size="20" fill="currentColor" stroke="none">−</text><text x="129" y="91" text-anchor="middle" font-size="20" fill="currentColor" stroke="none">+</text><text x="175" y="91" text-anchor="middle" font-size="20" fill="currentColor" stroke="none">−</text><text x="83" y="137" text-anchor="middle" font-size="20" fill="currentColor" stroke="none">+</text><text x="129" y="137" text-anchor="middle" font-size="20" fill="currentColor" stroke="none">−</text><text x="175" y="137" text-anchor="middle" font-size="20" fill="currentColor" stroke="none">+</text><text x="50" y="44" text-anchor="end" font-size="12" fill="currentColor" stroke="none">row 1</text><text x="50" y="90" text-anchor="end" font-size="12" fill="currentColor" stroke="none">row 2</text><text x="50" y="136" text-anchor="end" font-size="12" fill="currentColor" stroke="none">row 3</text><text x="83" y="170" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">col 1</text><text x="129" y="170" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">col 2</text><text x="175" y="170" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">col 3</text><text x="264" y="58" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">row 2, column 3</text><text x="264" y="76" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">2 + 3 = 5, odd</text><text x="264" y="94" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">so −</text><path d="M202,76L212,72" /></svg>
<figcaption>The sign of a seat is + when row number + column number is even, − when it is odd.</figcaption>
</figure>

Column 1 of $M$ has a zero. Its signs are $+,-,+$:

$$1(-4)-0+2(6-1)=-4+10=6$$

Two minors instead of three, and the same 6. With zeros everywhere below the diagonal (a **[[triangular matrix|triangular-matrix]]**), the determinant is just the product of the diagonal entries.

```ng-mnemonic
id: sign-chessboard
title: Signs of the cofactors
trick: A **chessboard** of signs, starting with **+** in the corner
meaning: $\begin{matrix}+&-&+\\-&+&-\\+&-&+\end{matrix}$: the sign of position $(i,j)$ is $(-1)^{i+j}$.
meaning: Cofactor $A_{ij}=(-1)^{i+j}M_{ij}$, where the minor $M_{ij}$ is the determinant left after deleting row $i$ and column $j$.
prompt: What is the sign attached to the minor at position (2, 3)?
```

```ng-fill
id: fill-lazy-line
title: Which line, and what value?
cols: Determinant | Expand along, value
row: $\begin{vmatrix}4&1&0\\2&3&0\\5&7&2\end{vmatrix}$ | [[column 3: $2(12-2)=20$]]
row: $\begin{vmatrix}0&0&3\\1&2&5\\4&6&7\end{vmatrix}$ | [[row 1: $3(6-8)=-6$]]
row: $\begin{vmatrix}2&5&8\\0&3&6\\0&0&4\end{vmatrix}$ | [[triangular: $2\times3\times4=24$]]
row: $\begin{vmatrix}0&a&-b\\-a&0&c\\b&-c&0\end{vmatrix}$ | [[row 1: $-a(-bc)-b(ac)=0$]]
```

**In one breath:** Any row or column gives the same value. Follow the zeros, and take signs from the chessboard.

## Equations inside the bars

*NCERT Example 5 · Exercise 4.1, Q 7, 8 · Miscellaneous, Q 1, 2, 5, 9*

A determinant with $x$ in it is only an expression waiting to be opened. Open it, then solve as usual.

:::skeleton Worked example: find x (2 marks)
*Find $x$ if $\begin{vmatrix}x&3\\12&x\end{vmatrix}=\begin{vmatrix}5&4\\3&5\end{vmatrix}-4$.*

$x^2-36=(25-12)-4=9$ [1]

$x^2=45$, so $\boxed{x=\pm3\sqrt5}$ [1]
:::

:::tip Keep both roots
A square root brings $\pm$. Writing only the positive root is the usual half-mark loss.
:::

Sometimes the question is a range. $\begin{vmatrix}1&\cos\theta\\-\cos\theta&1\end{vmatrix}=1+\cos^2\theta$. Since $\cos^2\theta$ runs from 0 to 1, the value lies in $[1,2]$.

```ng-numerical
id: num-solve-det
title: Solve for the positive x
question: Find the positive value of $x$ if $\begin{vmatrix}x&{{b}}\\{{b}}&x\end{vmatrix}={{r^2-b^2:0}}$.
var: r | 6 | 12 | 1
var: b | 2 | 5 | 1
answer: r
dp: 0
tol: 0.01
step: Expanding: $x^2-{{b^2:0}}={{r^2-b^2:0}}$, so $x^2={{r^2:0}}$.
step: $x=\pm{{r}}$. The positive value is **{{r}}**.
```

**In one breath:** Open the determinant first, then solve. Keep every root the question allows.

## Facts you can see

*NCERT 4.2.3, Remark (iii) · Theorems 2, 3 · Exercise 4.1, Q 3, 4*

Read each fact as a sentence about stretching.

- $|AB|=|A|\,|B|$: stretch 5 times, then 2 times, and the area has grown 10 times.
- $|I|=1$: doing nothing changes nothing.
- $|A'|=|A|$: rows and columns may be swapped, since every line gives the same value.
- $|kA|=k^n|A|$ for order $n$: look at the picture.

<figure class="fig" id="ch04-scale">
<svg viewBox="0 0 330 150" role="img" aria-label="Doubling the sides of a square gives 4 squares, of a cube gives 8 cubes" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="14" y="86" width="34" height="34" class="uf" fill-opacity="0.18" stroke="none"/><rect x="14" y="86" width="34" height="34" class="u" stroke-width="2"/><text x="31" y="140" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">area 1</text><rect x="76" y="52" width="34" height="34" fill="#E0B400" fill-opacity="0.35" stroke="none"/><rect x="76" y="86" width="34" height="34" class="uf" fill-opacity="0.18" stroke="none"/><rect x="110" y="52" width="34" height="34" class="uf" fill-opacity="0.18" stroke="none"/><rect x="110" y="86" width="34" height="34" fill="#E0B400" fill-opacity="0.35" stroke="none"/><rect x="76" y="52" width="68" height="68" class="u" stroke-width="2"/><path d="M110,52L110,120" /><path d="M76,86L144,86" /><text x="110" y="140" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">2² = 4</text><path d="M170,120L198,120L198,92L170,92Z" class="uf" fill-opacity="0.18" stroke="none"/><path d="M170,92L182.6,79.4L210.6,79.4L198,92Z" fill="#E0B400" fill-opacity="0.35" stroke="none"/><path d="M170,120L198,120L198,92L170,92Z" stroke-width="1.6"/><path d="M170,92L182.6,79.4L210.6,79.4L198,92Z" stroke-width="1.6"/><path d="M198,120L210.6,107.4L210.6,79.4L198,92Z" stroke-width="1.6"/><text x="190" y="140" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">volume 1</text><path d="M236,120L292,120L292,64L236,64Z" class="uf" fill-opacity="0.18" stroke="none"/><path d="M236,64L261.2,38.8L317.2,38.8L292,64Z" fill="#E0B400" fill-opacity="0.35" stroke="none"/><path d="M236,120L292,120L292,64L236,64Z" stroke-width="1.6"/><path d="M236,64L261.2,38.8L317.2,38.8L292,64Z" stroke-width="1.6"/><path d="M292,120L317.2,94.8L317.2,38.8L292,64Z" stroke-width="1.6"/><path d="M264,120L264,64" /><path d="M236,92L292,92" /><path d="M264,64L289.2,38.8" /><path d="M248.6,51.4L304.6,51.4" /><path d="M304.6,107.4L304.6,51.4" /><path d="M292,92L317.2,66.8" /><text x="276" y="140" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">2³ = 8</text></svg>
<figcaption>Double every length: area grows 2² times, volume 2³ times.</figcaption>
</figure>

:::formula Determinant facts (order $n$)
$|A'|=|A|$<br>
$|AB|=|A|\,|B|$<br>
$|A^m|=|A|^m$<br>
$|kA|=k^n|A|$
:::

:::tip A scalar comes out once per row
Multiplying a matrix by $k$ multiplies *every row* by $k$, and each row gives out one factor. For order 3 with $|A|=4$, $|2A|=2^3\times4=32$. Also, there is **no** rule for $|A+B|$.
:::

```ng-numerical
id: num-det-ka
title: Determinant of a multiple
question: A matrix $A$ of order 3 has $\lvert A\rvert={{d}}$. Find $\lvert {{k}}A\rvert$.
var: d | 2 | 6 | 1
var: k | 2 | 4 | 1
answer: k^3*d
dp: 0
tol: 0.01
step: For order $n$: $\lvert kA\rvert=k^n\lvert A\rvert$. Here $n=3$.
step: $\lvert {{k}}A\rvert={{k}}^3\times{{d}}=$ **{{k^3*d:0}}**
```

**In one breath:** Stretches multiply: $|AB|=|A||B|$. A scalar counts once for every dimension: $|kA|=k^n|A|$.

## Area of a triangle

*NCERT 4.3 · Example 6 · Exercise 4.2, Q 1*

A triangle is half a parallelogram, and a parallelogram is a determinant.

```ng-figure
id: ch04-triangle
title: Half of a parallelogram
svg:
<svg viewBox="0 0 330 204" role="img" aria-label="Triangle PQR is half of the parallelogram built on PQ and PR" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M22,196L22,16" stroke-width="0.6" stroke-opacity="0.3"/><path d="M58,196L58,16" stroke-width="0.6" stroke-opacity="0.3"/><path d="M94,196L94,16" stroke-width="0.6" stroke-opacity="0.3"/><path d="M130,196L130,16" stroke-width="0.6" stroke-opacity="0.3"/><path d="M166,196L166,16" stroke-width="0.6" stroke-opacity="0.3"/><path d="M202,196L202,16" stroke-width="0.6" stroke-opacity="0.3"/><path d="M238,196L238,16" stroke-width="0.6" stroke-opacity="0.3"/><path d="M274,196L274,16" stroke-width="0.6" stroke-opacity="0.3"/><path d="M22,196L274,196" stroke-width="0.6" stroke-opacity="0.3"/><path d="M22,160L274,160" stroke-width="0.6" stroke-opacity="0.3"/><path d="M22,124L274,124" stroke-width="0.6" stroke-opacity="0.3"/><path d="M22,88L274,88" stroke-width="0.6" stroke-opacity="0.3"/><path d="M22,52L274,52" stroke-width="0.6" stroke-opacity="0.3"/><path d="M22,16L274,16" stroke-width="0.6" stroke-opacity="0.3"/><path d="M22,196L274,196" stroke-opacity="0.7"/><path d="M22,196L22,16" stroke-opacity="0.7"/><path d="M58,160L202,124L94,52Z" fill="#E0B400" fill-opacity="0.35" stroke="none"/><path d="M202,124L238,16L94,52" stroke-dasharray="5 5" stroke-width="1.6"/><path d="M58,160L202,124L94,52Z" class="u" stroke-width="2.4"/><text x="56" y="177" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">P (1, 1)</text><text x="210" y="139" text-anchor="start" font-size="13" fill="currentColor" stroke="none">Q (5, 2)</text><text x="90" y="43" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">R (2, 4)</text><circle cx="58" cy="160" r="4" fill="currentColor" stroke="none"/><circle cx="202" cy="124" r="4" fill="currentColor" stroke="none"/><circle cx="94" cy="52" r="4" fill="currentColor" stroke="none"/><text x="119.2" y="116.8" text-anchor="middle" font-size="16" fill="currentColor" stroke="none">½</text><text x="178.6" y="66.4" text-anchor="middle" font-size="16" fill="currentColor" stroke="none">½</text></svg>
caption: From P, the two sides are the steps (4, 1) and (1, 3).
part: 130, 142 | Side PQ | From (1, 1) to (5, 2): the step (4, 1).
part: 76, 106 | Side PR | From (1, 1) to (2, 4): the step (1, 3).
```

So the area is $\dfrac12\begin{vmatrix}4&1\\1&3\end{vmatrix}=\dfrac{11}{2}$. The book packs the subtraction into a $3\times3$ determinant with a column of ones:

:::formula Area of a triangle from its vertices
$$\Delta=\frac12\left|\,\begin{vmatrix}x_1&y_1&1\\x_2&y_2&1\\x_3&y_3&1\end{vmatrix}\,\right|$$
:::

:::skeleton Worked example: the same triangle, the book's way (2 marks)
*Find the area of the triangle with vertices $(1,1)$, $(5,2)$ and $(2,4)$.*

$\begin{vmatrix}1&1&1\\5&2&1\\2&4&1\end{vmatrix}=1(2-4)-1(5-2)+1(20-4)$ [1]

$=-2-3+16=11$. Area $=\boxed{\dfrac{11}{2}\text{ sq. units}}$ [1]
:::

The outer bars here *are* modulus: an area is never negative. Name the [[vertices|vertex]] clockwise and the determinant is negative; take its [[absolute value|absolute-value]].

```ng-numerical
id: num-triangle-area
title: Area of a triangle from its vertices
question: Find the area of the triangle with vertices $({{a}},0)$, $(0,{{b}})$ and $({{c}},{{d}})$.
var: a | 2 | 6 | 1
var: b | 2 | 6 | 1
var: c | 7 | 9 | 1
var: d | 7 | 9 | 1
answer: abs(a*(b-d)+c*(0-b))/2
unit: sq. units
dp: 1
step: $\Delta=\dfrac12\begin{vmatrix}{{a}}&0&1\\0&{{b}}&1\\{{c}}&{{d}}&1\end{vmatrix}$
step: Expanding along row 1: ${{a}}({{b}}-{{d}})-0+1(0-{{b}}\times{{c}})={{a*(b-d)-b*c:0}}$
step: Area $=\dfrac12\times$ (absolute value) $=$ **{{abs(a*(b-d)-c*b)/2:1}} sq. units**
```

**In one breath:** Area $=\frac12$ of the determinant with a column of ones, made positive.

## When the area is given

*NCERT Example 7 · Exercise 4.2, Q 3, 5*

If the area is known and a vertex is not, there are usually **two** places for the vertex, one on each side.

<figure class="fig" id="ch04-two-k">
<svg viewBox="0 0 330 150" role="img" aria-label="Two triangles of equal area on either side of (6, 0), with k = 2 and k = 10" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M26,106L323,106" stroke-opacity="0.7"/><path d="M26,114.1L26,11.5" stroke-opacity="0.7"/><path d="M80,106L188,106L26,25Z" fill="#E0B400" fill-opacity="0.35" stroke="none"/><path d="M188,106L296,106L26,25Z" class="uf" fill-opacity="0.18" stroke="none"/><path d="M80,106L188,106L26,25Z" stroke-width="1.8"/><path d="M188,106L296,106L26,25Z" class="u" stroke-width="1.8"/><text x="36" y="19" text-anchor="start" font-size="13" fill="currentColor" stroke="none">(0, 3)</text><text x="188" y="124" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">6</text><text x="80" y="124" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">k = 2</text><text x="296" y="124" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">k = 10</text><circle cx="80" cy="106" r="4" fill="currentColor" stroke="none"/><circle cx="188" cy="106" r="4" fill="currentColor" stroke="none"/><circle cx="296" cy="106" r="4" fill="currentColor" stroke="none"/><circle cx="26" cy="25" r="4" fill="currentColor" stroke="none"/><text x="134" y="142" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">4 units</text><text x="242" y="142" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">4 units</text></svg>
<figcaption>Same height 3, same base 4, so the same area 6. The base may run left or right from (6, 0).</figcaption>
</figure>

:::skeleton Worked example: find k from the area (2 marks)
*The triangle with vertices $(k,0)$, $(6,0)$ and $(0,3)$ has area 6 sq. units. Find $k$.*

$\begin{vmatrix}k&0&1\\6&0&1\\0&3&1\end{vmatrix}=k(0-3)-0+1(18-0)=18-3k$ [1]

$\dfrac12(18-3k)=\pm6\Rightarrow18-3k=\pm12\Rightarrow\boxed{k=2\text{ or }k=10}$ [1]
:::

:::tip Write the ± at once
The determinant may be $+12$ or $-12$. Drop the $\pm$ and you lose one triangle and half the marks.
:::

```ng-numerical
id: num-two-k
title: The larger value of k
question: The triangle with vertices $(k,0)$, $({{p}},0)$, $(0,{{h}})$ has area {{h*b/2:0}} sq. units. Find the **larger** value of $k$.
var: p | 3 | 8 | 1
var: h | 2 | 6 | 2
var: b | 2 | 7 | 1
answer: p+b
dp: 0
tol: 0.01
step: The determinant is $-{{h}}k+{{h*p:0}}$, and it equals $\pm{{h*b:0}}$.
step: So $k-{{p}}=\pm{{b}}$, that is $k={{p-b:0}}$ or $k={{p+b:0}}$.
step: Larger value: **{{p+b:0}}**
```

**In one breath:** Area given: determinant $=\pm2\times$ area. Expect two answers.

## Three points on one line

*NCERT Example 7 · Exercise 4.2, Q 2, 4*

If the three points are **[[collinear]]**, the triangle is flat and the determinant is zero. That gives a test, and also the equation of a line: let $P(x,y)$ be *any* point on it.

<figure class="fig" id="ch04-line">
<svg viewBox="0 0 330 166" role="img" aria-label="Points on the line give area zero, a point off it gives a real triangle" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12.1,150L319,150" stroke-opacity="0.7"/><path d="M22,159.9L22,11.4" stroke-opacity="0.7"/><path d="M55,117L187,51L154,130.2Z" fill="#E0B400" fill-opacity="0.35" stroke="none"/><path d="M8.8,140.1L272.8,8.1" class="u" stroke-width="2.4"/><path d="M55,117L154,130.2" stroke-dasharray="4 4"/><path d="M187,51L154,130.2" stroke-dasharray="4 4"/><circle cx="55" cy="117" r="4" fill="currentColor" stroke="none"/><circle cx="187" cy="51" r="4" fill="currentColor" stroke="none"/><circle cx="154" cy="130.2" r="4" fill="currentColor" stroke="none"/><circle cx="253" cy="18" r="4.5" fill="#E0B400" stroke="none"/><text x="51" y="107" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">(1, 1)</text><text x="179" y="43" text-anchor="end" font-size="13" fill="currentColor" stroke="none">(5, 3)</text><text x="163" y="134.2" text-anchor="start" font-size="12" fill="currentColor" stroke="none">off the line: area</text><text x="245" y="14" text-anchor="end" font-size="12" fill="currentColor" stroke="none">on the line: area 0</text></svg>
<figcaption>P is on the line exactly when the triangle with (1, 1) and (5, 3) has no area.</figcaption>
</figure>

:::skeleton Worked example: the line through two points (2 marks)
*Find the equation of the line joining $(1,1)$ and $(5,3)$, using determinants.*

$P(x,y)$ is on the line, so $\begin{vmatrix}x&y&1\\1&1&1\\5&3&1\end{vmatrix}=0$ [1]

$x(1-3)-y(1-5)+1(3-5)=0$, so $-2x+4y-2=0$, that is $\boxed{x-2y+1=0}$ [1]
:::

Put both points back in: $1-2+1=0$ and $5-6+1=0$. ✓

```ng-explain
id: explain-collinear
prompt: Is $(9,5)$ on this line? Answer in two ways: with the equation, and with a determinant.
lines: 3
answer: Equation: 9 − 10 + 1 = 0, so yes. Determinant with rows (9, 5, 1), (1, 1, 1), (5, 3, 1): 9(1 − 3) − 5(1 − 5) + 1(3 − 5) = −18 + 20 − 2 = 0, so the area is zero and the points are collinear.
```

**In one breath:** Collinear means determinant $=0$. For the line, put $(x,y,1)$ in row 1 and set the determinant to zero.

## Minors and cofactors

*NCERT 4.4 · Examples 8, 9, 10 · Exercise 4.3, Q 1, 2*

You have used these already; now they get names. The **[[minor|minor-of-an-element]]** $M_{ij}$ is the determinant left after striking out row $i$ and column $j$. The **[[cofactor]]** is the minor with its chessboard sign:

:::formula Cofactor of an element
$$A_{ij}=(-1)^{i+j}M_{ij}$$
:::

For our $M$, all nine cofactors are

$$\begin{bmatrix}-4&6&-2\\3&-3&3\\5&-3&1\end{bmatrix}$$

Take one: row 2, column 1. Strike them out, and $\begin{vmatrix}2&1\\1&-1\end{vmatrix}=-3$ is the minor. The seat is odd, so the cofactor is $+3$.

```ng-video
id: video-khan-minors
title: Minors and cofactors | Determinants | Grade 12 | Math | Khan Academy
youtube: https://www.youtube.com/watch?v=MmpHau7YyjA
channel: Khan Academy India - English
note: Pause before each sign and say "even" or "odd". Then check three of the nine cofactors of our $M$ on paper.
```

```ng-fill
id: fill-cofactors
title: Three more seats of M
cols: Seat | Minor, then cofactor
row: row 1, column 2 | [[$0-6=-6$, so $+6$]]
row: row 2, column 2 | [[$-1-2=-3$, so $-3$]]
row: row 3, column 2 | [[$3-0=3$, so $-3$]]
```

**In one breath:** Minor: strike and evaluate. Cofactor: the minor with the sign $(-1)^{i+j}$.

## Own cofactors, borrowed cofactors

*NCERT 4.4, Remark and Note · Example 11 · Exercise 4.3, Q 3, 4, 5*

Multiply each entry of a row by **its own** cofactor and add. You get $|A|$. That is what expansion is:

$$|A|=a_{11}A_{11}+a_{12}A_{12}+a_{13}A_{13}$$

Now try row 2 of $M$ with the cofactors of row **1**:

$$0(-4)+1(6)+3(-2)=0$$

This is no accident. Those cofactors belong to a determinant in which row 1 has been *replaced* by row 2. It has two equal rows, so it is flat, and its value is 0.

:::formula Own and borrowed cofactors
Row $i$ with cofactors of row $i$: $|A|$<br>
Row $i$ with cofactors of any other row: $0$
:::

```ng-video
id: video-khan-expand
title: Finding determinants using cofactors | Determinants | Grade 12 | Math | Khan Academy
youtube: https://www.youtube.com/watch?v=Ehgw0R4ZKT4
channel: Khan Academy India - English
note: Afterwards, find $|M|$ once more along row 3, with its own cofactors $5,-3,1$. It is 6 again.
```

```ng-fill
id: fill-own-borrowed
title: Predict before you multiply (for M)
cols: Sum | Value
row: $a_{21}A_{21}+a_{22}A_{22}+a_{23}A_{23}$ | [[$\lvert M\rvert=6$ (own)]]
row: $a_{11}A_{31}+a_{12}A_{32}+a_{13}A_{33}$ | [[$0$ (borrowed)]]
row: $a_{13}A_{13}+a_{23}A_{23}+a_{33}A_{33}$ | [[$6$ (column 3, own)]]
row: $a_{11}A_{12}+a_{21}A_{22}+a_{31}A_{32}$ | [[$0$ (column 1, borrowed)]]
```

**In one breath:** Own cofactors give $|A|$; borrowed cofactors give 0.

## The adjoint: nine cofactors, turned

*NCERT 4.5.1 · Example 12 · Exercise 4.4, Q 1, 2*

The **[[adjoint]]** of $A$ is the *[[transpose]]* of the matrix of cofactors. For our $M$, row 1 of the cofactors, $-4,6,-2$, becomes column 1:

$$\operatorname{adj}M=\begin{bmatrix}-4&3&5\\6&-3&-3\\-2&3&1\end{bmatrix}$$

:::tip Turn them
Leaving the cofactors in place, without the transpose, is the most common error in this chapter. Write the first row of cofactors *downwards* from the start.
:::

For order 2 there is a shortcut: swap the diagonal entries and change the signs of the other two.

```ng-mnemonic
id: adjoint-two-by-two
title: Adjoint of a 2 × 2 matrix in one glance
trick: **Swap the diagonal, change the signs of the other two**
meaning: $\operatorname{adj}\begin{bmatrix}a&b\\c&d\end{bmatrix}=\begin{bmatrix}d&-b\\-c&a\end{bmatrix}$. For order 3 there is no shortcut: nine cofactors, then **transpose**.
prompt: Write adj A for A = [a b; c d] without working.
```

```ng-video
id: video-minors-cofactors
title: Inverting 3x3 part 1: Calculating matrix of minors and cofactor matrix | Precalculus | Khan Academy
youtube: https://www.youtube.com/watch?v=xZBbfLLfVV4
channel: Khan Academy
note: Watch the nine minors, then the chessboard of signs. Then write the cofactor matrix of $\begin{bmatrix}1&2&0\\3&-1&4\\0&2&1\end{bmatrix}$ on paper.
```

```ng-fill
id: fill-adjoints
title: Write the adjoint at sight
cols: Matrix | Adjoint
row: $\begin{bmatrix}3&1\\1&2\end{bmatrix}$ | [[$\begin{bmatrix}2&-1\\-1&3\end{bmatrix}$]]
row: $\begin{bmatrix}5&-2\\4&0\end{bmatrix}$ | [[$\begin{bmatrix}0&2\\-4&5\end{bmatrix}$]]
row: $\begin{bmatrix}2&0&0\\0&3&0\\0&0&5\end{bmatrix}$ | [[diagonal 15, 10, 6]]
```

**In one breath:** Adjoint = cofactors, then transpose. Order 2: swap the diagonal, flip the other signs.

## One identity runs everything

*NCERT Theorem 1 · Exercise 4.4, Q 3, 4, 17*

Multiply $M$ by its adjoint. Each row of $M$ meets its own cofactors once and borrowed cofactors twice.

<figure class="fig" id="ch04-identity">
<svg viewBox="0 0 330 232" role="img" aria-label="M times adj M: each row meets its own cofactors on the diagonal, giving 6, and foreign cofactors elsewhere, giving 0" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="14" y="148" width="90" height="26" fill="#E0B400" fill-opacity="0.35" stroke="none"/><rect x="128" y="14" width="40" height="78" fill="#E0B400" fill-opacity="0.35" stroke="none"/><rect x="168" y="14" width="40" height="78" class="uf" fill-opacity="0.18" stroke="none"/><path d="M19,122H14V200H19M99,122H104V200H99" stroke-width="1.6"/><text x="29" y="140.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">1</text><text x="59" y="140.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">2</text><text x="89" y="140.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">1</text><text x="29" y="166.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">0</text><text x="59" y="166.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">1</text><text x="89" y="166.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">3</text><text x="29" y="192.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">2</text><text x="59" y="192.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">1</text><text x="89" y="192.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">−1</text><path d="M133,14H128V92H133M243,14H248V92H243" stroke-width="1.6"/><text x="148" y="32.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">−4</text><text x="188" y="32.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">3</text><text x="228" y="32.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">5</text><text x="148" y="58.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">6</text><text x="188" y="58.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">−3</text><text x="228" y="58.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">−3</text><text x="148" y="84.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">−2</text><text x="188" y="84.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">3</text><text x="228" y="84.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">1</text><path d="M133,122H128V200H133M243,122H248V200H243" stroke-width="1.6"/><text x="148" y="140.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">6</text><text x="188" y="140.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">0</text><text x="228" y="140.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">0</text><text x="148" y="166.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">0</text><text x="188" y="166.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">6</text><text x="228" y="166.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">0</text><text x="148" y="192.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">0</text><text x="188" y="192.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">0</text><text x="228" y="192.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">6</text><rect x="128" y="148" width="40" height="26" stroke="#E0B400" stroke-width="3"/><rect x="168" y="148" width="40" height="26" class="u" stroke-width="2.4"/><text x="258" y="38" text-anchor="start" font-size="12" fill="currentColor" stroke="none">adj M:</text><text x="258" y="54" text-anchor="start" font-size="12" fill="currentColor" stroke="none">cofactors,</text><text x="258" y="70" text-anchor="start" font-size="12" fill="currentColor" stroke="none">turned</text><text x="59" y="112" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">M</text><text x="59" y="222" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">row 2 of M</text><text x="188" y="222" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">6 on the diagonal, 0 elsewhere</text></svg>
<figcaption>Row 2 meets its own cofactors at the green 6, and borrowed ones at the gold 0.</figcaption>
</figure>

:::formula The adjoint identity
$$A(\operatorname{adj}A)=(\operatorname{adj}A)A=|A|\,I$$
:::

Take determinants of both sides, for order 3. The right side is $|A|$ three times down a diagonal:

$$|A|\,|\operatorname{adj}A|=|A|^3$$

Divide by $|A|\ne0$:

:::formula Determinant of the adjoint (order $n$)
$|\operatorname{adj}A|=|A|^{n-1}$
:::

So $|\operatorname{adj}M|=6^2=36$.

```ng-numerical
id: num-adj-det
title: Determinant of the adjoint
question: A matrix $A$ of order 3 has $\lvert A\rvert={{d}}$. Find $\lvert\operatorname{adj}A\rvert$.
var: d | 2 | 7 | 1
answer: d^2
dp: 0
tol: 0.01
step: For order $n$: $\lvert\operatorname{adj}A\rvert=\lvert A\rvert^{n-1}$. Here $n-1=2$.
step: $\lvert\operatorname{adj}A\rvert=({{d}})^2=$ **{{d^2:0}}**
```

**In one breath:** $A$ times its adjoint is $|A|$ down the diagonal and 0 elsewhere. Everything else follows.

## The inverse

*NCERT Theorem 4 · Example 13 · Exercise 4.4, Q 5–11*

Divide the identity by $|A|$, and the matrix beside $A$ is its inverse.

:::formula Inverse by the adjoint method
$$A^{-1}=\frac{1}{|A|}\operatorname{adj}A,\qquad|A|\ne0$$
:::

So $A$ is [[invertible|invertible-matrix]] **if and only if** $|A|\ne0$. One half is the formula. For the other half, if $AB=I$ then $|A||B|=1$, and neither factor can be 0.

:::skeleton Worked example: inverse of a matrix of order 3 (3 marks)
*Find the inverse of our $M$.*

$|M|=6\ne0$, so $M^{-1}$ exists [½]

Nine cofactors, as found above [1½]

$M^{-1}=\boxed{\dfrac16\begin{bmatrix}-4&3&5\\6&-3&-3\\-2&3&1\end{bmatrix}}$ [1]
:::

**Check** row 1 of $M$ with column 1: $1(-4)+2(6)+1(-2)=6$, and $6\div6=1$. ✓

```ng-steps
id: steps-inverse-adjoint
title: Inverse by the adjoint method
step: Find $\lvert A\rvert$. If it is 0, stop: $A$ is singular and has no inverse.
step: Find the nine cofactors $A_{11},\dots,A_{33}$ with the chessboard signs.
step: Write the matrix of cofactors and **transpose** it to get $\operatorname{adj}A$.
step: $A^{-1}=\dfrac{1}{\lvert A\rvert}\operatorname{adj}A$.
step: Quick check on one row: (row of $A$) · (column of $A^{-1}$) should give 1 or 0.
```

```ng-video
id: video-adjugate-inverse
title: Inverting 3x3 part 2: Determinant and adjugate of a matrix | Matrices | Precalculus | Khan Academy
youtube: https://www.youtube.com/watch?v=ArcrdMkEmKo
channel: Khan Academy
note: Adjugate is another name for the adjoint. Then use the cofactors you wrote for $\begin{bmatrix}1&2&0\\3&-1&4\\0&2&1\end{bmatrix}$ to finish its inverse on paper (determinant $-15$) and check one row times one column gives 1.
```

```ng-explain
id: explain-no-inverse
prompt: Why can $\begin{bmatrix}2&4\\1&2\end{bmatrix}$ have no inverse? Give one reason from the formula and one from the flat picture.
lines: 3
answer: Formula: the determinant is 0 and we cannot divide by 0. Picture: the whole plane is squashed on to one line, so different points land together, for example (2, 0) and (0, 1) both go to (4, 2). No matrix can send (4, 2) back to both.
```

**In one breath:** $A^{-1}=\dfrac{\operatorname{adj}A}{|A|}$, only when $|A|\ne0$. Say so before you use it.

## Rules that come free

*NCERT Example 14 · Exercise 4.4, Q 12, 18 · Miscellaneous, Q 3, 4, 8*

From $AA^{-1}=I$, $|A||A^{-1}|=1$. So an inverse undoes the stretch: $|A^{-1}|=\dfrac{1}{|A|}$. From the last chapter, $(AB)^{-1}=B^{-1}A^{-1}$ and $(A')^{-1}=(A^{-1})'$. And the adjoint is just $|A|A^{-1}$, so any question on adjoints can be turned into one on inverses.

A diagonal matrix is the easiest of all: invert each diagonal entry.

```ng-fill
id: fill-determinant-results
title: Determinant results for 1-mark questions (A of order 3)
cols: Quantity | Value
row: $\lvert kA\rvert$ | [[$k^3\lvert A\rvert$]]
row: $\lvert A^{-1}\rvert$ | [[$\dfrac{1}{\lvert A\rvert}$]]
row: $\lvert\operatorname{adj}A\rvert$ | [[$\lvert A\rvert^2$]]
row: $A(\operatorname{adj}A)$ | [[$\lvert A\rvert I$]]
row: $\lvert A(\operatorname{adj}A)\rvert$ | [[$\lvert A\rvert^3$]]
row: $\lvert AB\rvert$ | [[$\lvert A\rvert\lvert B\rvert$]]
```

**In one breath:** The inverse divides by the stretch. Reverse the order for a product.

## The inverse inside an equation

*NCERT Example 15 · Exercise 4.4, Q 13–16*

Every $2\times2$ matrix obeys an equation you can write at sight. Add its diagonal, find its determinant:

:::formula The equation of a $2\times2$ matrix
$A^2-(a+d)A+|A|\,I=O$
:::

For $A=\begin{bmatrix}4&1\\2&3\end{bmatrix}$: sum 7, determinant 10, so $A^2-7A+10I=O$. Now multiply by $A^{-1}$ (allowed, since $|A|\ne0$):

$$A-7I+10A^{-1}=O$$

$$A^{-1}=\frac1{10}(7I-A)=\frac1{10}\begin{bmatrix}3&-1\\-2&4\end{bmatrix}$$

In the exam, still *verify* the equation by working out $A^2$; use this only to know the answer in advance.

```ng-numerical
id: num-trace-det
title: Read off the constant
question: $A=\begin{bmatrix} {{a}}&{{b}}\\{{c}}&{{d}}\end{bmatrix}$ satisfies $A^2-{{a+d:0}}A+qI=O$. Find $q$.
var: a | 3 | 7 | 1
var: b | 1 | 3 | 1
var: c | 1 | 3 | 1
var: d | 4 | 8 | 1
answer: a*d-b*c
dp: 0
tol: 0.01
step: The constant is the determinant: ${{a}}\times{{d}}-{{b}}\times{{c}}$.
step: $q=$ **{{a*d-b*c:0}}**
step: So $A^{-1}=\dfrac{1}{ {{a*d-b*c:0}} }({{a+d:0}}I-A)$.
```

**In one breath:** Multiply the matrix equation by $A^{-1}$ and read the inverse off.

## Solving a system: undo the matrix

*NCERT 4.6.1, Case I · Examples 16, 17 · Exercise 4.5, Q 7–15*

A [[system of linear equations|system-of-linear-equations]] is one matrix equation, $AX=B$. $A$ holds the [[coefficients|coefficient]], $X$ the unknowns, $B$ the constants. $A$ did something to $X$ and got $B$. Undo it:

:::formula Matrix method
$$AX=B\ \Rightarrow\ X=A^{-1}B\quad(|A|\ne0)$$
:::

:::skeleton Worked example: solve by the matrix method (5 marks)
*Solve $x+2y+z=7$, $y+3z=10$, $2x+y-z=2$.*

$AX=B$ with $A=\begin{bmatrix}1&2&1\\0&1&3\\2&1&-1\end{bmatrix}$, $B=\begin{bmatrix}7\\10\\2\end{bmatrix}$ [½]

This is our $M$. $|A|=6\ne0$, so there is a unique solution [1]

Cofactors, then $\operatorname{adj}A=\begin{bmatrix}-4&3&5\\6&-3&-3\\-2&3&1\end{bmatrix}$ [2]

$X=A^{-1}B=\dfrac16\begin{bmatrix}-28+30+10\\42-30-6\\-14+30+2\end{bmatrix}=\dfrac16\begin{bmatrix}12\\6\\18\end{bmatrix}$ [1]

$\boxed{x=2,\ y=1,\ z=3}$ [½]
:::

**Check:** $2(2)+1-3=2$. ✓ Twenty seconds well spent.

:::tip Two slips before you start
A missing variable has coefficient **0** (the second equation has no $x$). And it is $A^{-1}B$, never $BA^{-1}$.
:::

```ng-derive
id: derive-matrix-method
title: Solve a system by the matrix method
prompt: Solve by the matrix method: $x+y+2z=8$, $\ 2x-y+z=1$, $\ x+2y-z=5$.
time: 8
check: Write $AX=B$ with $A$, $X$, $B$ identified | 1
check: $\lvert A\rvert=12\ne0$, so $A^{-1}$ exists and the solution is unique | 1
check: Cofactors and $\operatorname{adj}A=\begin{bmatrix}-1&5&3\\3&-3&3\\5&-1&-3\end{bmatrix}$ | 1.5
check: $X=A^{-1}B=\dfrac{1}{12}(\operatorname{adj}A)B$ | 0.5
check: $x=1,\ y=3,\ z=2$ | 1
```

```ng-video
id: video-matrix-equation
title: Solving the matrix vector equation | Matrices | Precalculus | Khan Academy
youtube: https://www.youtube.com/watch?v=0_DYEFtlCiM
channel: Khan Academy
note: A $2\times2$ system solved as $X=A^{-1}B$: the same three moves as the 5-marker. Then solve $3x+2y=7$, $x+y=3$ on paper by the matrix method (answer $x=1$, $y=2$).
```

```ng-numerical
id: num-matrix-method-2x2
title: The matrix method on a small system
question: Solve $2x+y={{p}}$, $x+y={{q}}$ by the matrix method, using $A^{-1}=\begin{bmatrix}1&-1\\-1&2\end{bmatrix}$. Find $x$.
var: p | 3 | 12 | 1
var: q | 1 | 8 | 1
answer: p-q
dp: 0
tol: 0.01
step: $\lvert A\rvert=2-1=1\ne0$, so $X=A^{-1}B$ with $B=\begin{bmatrix}{{p}}\\{{q}}\end{bmatrix}$.
step: $x=1({{p}})+(-1)({{q}})=$ **{{p-q:0}}**, and $y=-({{p}})+2({{q}})={{2*q-p:0}}$.
```

**In one breath:** Write $AX=B$, check $|A|\ne0$, find $A^{-1}$, then $X=A^{-1}B$. Test the answer in one equation.

## From words to a matrix

*NCERT Example 18 · Exercise 4.5, Q 16*

The mathematics is the same; the marks are in the first three lines. Name each unknown with its unit, keep one order, and turn every sentence into an equation.

:::skeleton Worked example: three bills (5 marks)
*Asha buys 2 pens, 1 notebook and 1 file for ₹85. Ravi buys 1 pen, 2 notebooks and 1 file for ₹115. Meena buys 1 pen, 1 notebook and 3 files for ₹125. Find each price.*

Let a pen, a notebook and a file cost $x$, $y$ and $z$ rupees. Then $2x+y+z=85$, $x+2y+z=115$, $x+y+3z=125$ [1]

$|A|=2(5)-1(2)+1(-1)=7\ne0$ [1]

$\operatorname{adj}A=\begin{bmatrix}5&-2&-1\\-2&5&-1\\-1&-1&3\end{bmatrix}$ [1½]

$X=\dfrac17\begin{bmatrix}425-230-125\\-170+575-125\\-85-115+375\end{bmatrix}=\begin{bmatrix}10\\40\\25\end{bmatrix}$ [1]

$\boxed{\text{Pen ₹10, notebook ₹40, file ₹25}}$ [½]
:::

```ng-explain
id: explain-translate
prompt: Turn into an equation in standard form: "The third number is 4 more than twice the first." Unknowns $x$, $y$, $z$ in that order. Then write its row of $A$ and its entry of $B$.
lines: 2
answer: z = 2x + 4, so −2x + 0y + z = 4. Row of A: −2, 0, 1. Entry of B: 4. The y that is not mentioned still needs its 0.
```

**In one breath:** Name the unknowns, keep one order, write 0 for a missing one, answer in a sentence with units.

## When a product hands you the inverse

*NCERT Miscellaneous Example 19 · Exercise 4.5, Q 15*

If the paper gives two matrices and says "find $AB$, hence solve", do not find a single cofactor. The product will be a multiple of the [[identity matrix|identity-matrix]].

:::skeleton Worked example: use the product (5 marks)
*If $A=\begin{bmatrix}1&1&1\\1&2&0\\0&1&3\end{bmatrix}$ and $B=\begin{bmatrix}6&-2&-2\\-3&3&1\\1&-1&1\end{bmatrix}$, find $AB$. Hence solve $x+y+z=2$, $x+2y=0$, $y+3z=2$.*

Row 1 of $AB$: $(4,\ 0,\ 0)$<br>
Row 2 of $AB$: $(0,\ 4,\ 0)$<br>
Row 3 of $AB$: $(0,\ 0,\ 4)$ [1½]

So $AB=4I$, which gives $A^{-1}=\dfrac14B$ [1]

The system is $AX=C$ with $C=\begin{bmatrix}2\\0\\2\end{bmatrix}$, so $X=\dfrac14BC$ [1]

$X=\dfrac14\begin{bmatrix}12-4\\-6+2\\2+2\end{bmatrix}=\begin{bmatrix}2\\-1\\1\end{bmatrix}$ [1]

$\boxed{x=2,\ y=-1,\ z=1}$ [½]
:::

:::tip Compare the system with the matrix
Look at the system row by row. If its coefficients are the *columns* of $A$, then its matrix is $A'$, and you need $(A')^{-1}=(A^{-1})'$. Board papers love this turn.
:::

```ng-fill
id: fill-from-product
title: What is the inverse?
cols: Given | So
row: $AB=6I$ | [[$A^{-1}=\frac16B$]]
row: $AB=-I$ | [[$A^{-1}=-B$]]
row: $AB=6I$, system has matrix $A'$ | [[$X=\frac16B'C$]]
row: $AB=6I$, system has matrix $B$ | [[$X=\frac16AC$]]
```

**In one breath:** $AB=kI$ gives $A^{-1}=\frac1kB$. Then check whether the system uses $A$, $A'$ or $B$.

## When the determinant is zero

*NCERT 4.6, Case II · Exercise 4.5, Q 1–6*

A system with at least one solution is **[[consistent|consistent-system]]**; with none it is **[[inconsistent|inconsistent-system]]**. In two variables you can see every case.

```ng-figure
id: ch04-lines
title: Three things two lines can do
svg:
<svg viewBox="0 0 330 178" role="img" aria-label="Two lines cross, are parallel, or are the same line" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="8" width="98" height="98" stroke-opacity="0.35" rx="6"/><path d="M14,34L96,80" class="u" stroke-width="2.4"/><path d="M20,96L90,18" stroke-width="2.2"/><circle cx="57" cy="57.5" r="5" fill="#E0B400" stroke="none"/><text x="55" y="126" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">cross</text><text x="55" y="143" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">one solution</text><rect x="116" y="8" width="98" height="98" stroke-opacity="0.35" rx="6"/><path d="M124,26L206,66" class="u" stroke-width="2.4"/><path d="M124,54L206,94" stroke-width="2.2"/><text x="165" y="126" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">parallel</text><text x="165" y="143" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">no solution</text><rect x="226" y="8" width="98" height="98" stroke-opacity="0.35" rx="6"/><path d="M234,36L316,78" class="u" stroke-width="7" stroke-opacity="0.45"/><path d="M234,36L316,78" stroke-width="2.2"/><text x="275" y="126" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">same line</text><text x="275" y="143" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">infinitely many</text><text x="55" y="168" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">|A| ≠ 0</text><text x="220" y="168" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">|A| = 0</text><path d="M116,152L324,152" /></svg>
caption: Same slope means determinant zero. Then the constants decide.
part: 84, 92 | Cross | $\lvert A\rvert\ne0$: exactly one solution. Consistent.
part: 200, 22 | Parallel | $\lvert A\rvert=0$ and the constants disagree. Inconsistent.
part: 246, 90 | Same line | $\lvert A\rvert=0$ and the second equation repeats the first. Consistent.
```

```ng-draw
id: draw-lines
title: Three things two lines can do
svg: ref: notes#ch04-lines
time: 4
```

Without a drawing, work out $(\operatorname{adj}A)B$:

<figure class="fig" id="ch04-tree">
<svg viewBox="0 0 330 200" role="img" aria-label="Decision tree: determinant, then adj A times B" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="110" y="6" width="110" height="30" stroke-width="1.6" rx="8"/><text x="165" y="26" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">Work out |A|</text><rect x="8" y="78" width="130" height="44" class="u" stroke-width="2.2" rx="8"/><text x="73" y="98" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">X = A⁻¹B</text><text x="73" y="114" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">one solution</text><rect x="190" y="78" width="130" height="30" stroke-width="1.6" rx="8"/><text x="255" y="98" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">Work out (adj A)B</text><rect x="120" y="150" width="96" height="44" class="u" stroke-width="2.2" rx="8"/><text x="168" y="170" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">no solution</text><text x="168" y="186" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">inconsistent</text><rect x="224" y="150" width="104" height="44" class="u" stroke-width="2.2" rx="8"/><text x="276" y="170" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">infinitely many</text><text x="276" y="186" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">or none</text><path d="M140,38L84,74M92.9,72.6L84,74L88.9,66.5" /><path d="M192,38L246,74M241.2,66.4L246,74L237.1,72.5" /><text x="98" y="56" text-anchor="end" font-size="13" fill="currentColor" stroke="none">|A| ≠ 0</text><text x="230" y="56" text-anchor="start" font-size="13" fill="currentColor" stroke="none">|A| = 0</text><path d="M236,110L186,146M194.8,144.2L186,146L190.5,138.2" /><path d="M276,110L278,146M281.2,137.6L278,146L273.9,138.0" /><text x="196" y="130" text-anchor="end" font-size="12" fill="currentColor" stroke="none">not O</text><text x="290" y="132" text-anchor="start" font-size="12" fill="currentColor" stroke="none">= O</text></svg>
<figcaption>Two questions settle any system.</figcaption>
</figure>

:::skeleton Worked example: is it consistent? (2 marks)
*Examine $x+2y=4$, $2x+4y=9$.*

$|A|=\begin{vmatrix}1&2\\2&4\end{vmatrix}=0$, so look at $(\operatorname{adj}A)B$ [½]

$\begin{bmatrix}4&-2\\-2&1\end{bmatrix}\begin{bmatrix}4\\9\end{bmatrix}=\begin{bmatrix}-2\\1\end{bmatrix}\ne O$ [1]

$\boxed{\text{Inconsistent: no solution}}$ [½]
:::

```ng-graph
id: graph-two-lines
title: Turn the second line until it is parallel
x: x value | -2 | 8
y: y value | -3 | 6
curve: x + 2y = 4 | (4-x)/2
curve: 2x + ky = c | (c-2*x)/k
slider: k | $k$ | 1 | 7 | 0.5 | 2
slider: c | $c$ | 2 | 14 | 1 | 9
preset: one solution | k=2, c=9
preset: no solution | k=4, c=9
preset: same line | k=4, c=8
note: The determinant is $k-4$. At $k=4$ the lines are parallel; only $c=8$ lays one on the other. Try $k=3.5$ and see how far away the crossing point runs.
```

:::tip Why "or none"
With three unknowns, $(\operatorname{adj}A)B=O$ is not a promise. $x+y+z=1$, $x+y+z=2$, $x+y+z=3$ has $\operatorname{adj}A=O$, yet three parallel planes never meet. Say "infinitely many or none", then look at the equations.
:::

```ng-fill
id: fill-consistency
title: Consistent or not?
cols: System | Verdict
row: $2x-y=1$<br>$x+y=5$ | [[$\lvert A\rvert=3$: one solution]]
row: $x+3y=2$<br>$2x+6y=4$ | [[$\lvert A\rvert=0$, second is double the first: consistent]]
row: $x+3y=2$<br>$2x+6y=7$ | [[$\lvert A\rvert=0$, constants disagree: inconsistent]]
```

**In one breath:** $|A|\ne0$: one solution. $|A|=0$ and $(\operatorname{adj}A)B\ne O$: none. Both zero: infinitely many or none.

## A system in disguise

*NCERT Miscellaneous, Q 7*

$\dfrac4x+\dfrac4y=3$, $\ \dfrac2x-\dfrac8y=-1$ is not linear in $x$ and $y$. It *is* linear in $u=\dfrac1x$ and $v=\dfrac1y$: $4u+4v=3$, $2u-8v=-1$. Solve for $u$ and $v$, then turn them over: $u=\dfrac12$, $v=\dfrac14$, so $x=2$, $y=4$.

:::tip Finish the job
$u=\dfrac12$ is not the answer. The question asked for $x$, so take the [[reciprocal]].
:::

In the 2026–27 syllabus, proving identities with row and column operations and Cramer's rule are **not in boards**. Expand directly.

```ng-video
id: video-inverse-space
title: Inverse matrices, column space and null space | Chapter 7, Essence of linear algebra
youtube: https://www.youtube.com/watch?v=uQhTuRlWMxw
channel: 3Blue1Brown
audience: admin
note: The flat picture of this chapter, taken much further.
```

```ng-explain
id: explain-one-question
prompt: Without looking back, explain why $\lvert A\rvert=0$ spoils three things at once: the area, the inverse and the unique solution.
lines: 4
answer: The matrix flattens the plane, so every area becomes 0. Different points land on the same place, so no inverse can send them back. And AX = B then has either no X (B is off the flat part) or many (B is on it), never exactly one.
```

**In one breath:** Put $u=\frac1x$, solve the linear system, and turn the answers over at the end.
