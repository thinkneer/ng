# Ch 3 · Matrices

A [[matrix]] is a rectangular table of numbers treated as one object. That sounds dull until you ask what the rows and columns *stand for*. Then every rule of this chapter, even the odd way of multiplying, becomes something you could have invented. One question runs through it: ***who is in the rows, and what is in the columns?*** Matrices and determinants together carry 10 marks.

*Read beside the book:* [NCERT Mathematics Part I, Chapter 3](https://ncert.nic.in/textbook.php?lemh1=3-6). The line in italics under each heading says where the idea sits in the book.

:::tip You need from earlier
- **A pair of linear equations** and how to solve it (Class 10, Pair of Linear Equations in Two Variables).
- **Commutative, associative and distributive laws** (Class 9, Number Systems).
- **$(a+b)^2=a^2+2ab+b^2$** (Class 9, Polynomials): this chapter shows where it breaks.
- **$\sin(A+B)$ and $\cos(A+B)$** (Class 11, Trigonometric Functions).
:::

## A table that is one object

*NCERT 3.1, 3.2 · Example 1 · Exercise 3.1, Q 1*

Two hostels send in their weekly orders. These numbers will come back several times.

```ng-figure
id: ch03-table
title: Rows, columns, entries
svg:
<svg viewBox="0 0 320 170" role="img" aria-label="A 2 by 3 table: rows Hostel 1 and Hostel 2, columns rice, dal and oil; row 2 and column 3 are tinted and cross at 6" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="98" y="86" width="150" height="30" fill="#E0B400" fill-opacity="0.35" stroke="none"/><rect x="198" y="52" width="50" height="68" fill="#E0B400" fill-opacity="0.35" stroke="none"/><path d="M103,50H98V118H103M243,50H248V118H243" stroke-width="1.6"/><text x="123" y="72.76" text-anchor="middle" font-size="16" fill="currentColor" stroke="none">30</text><text x="173" y="72.76" text-anchor="middle" font-size="16" fill="currentColor" stroke="none">10</text><text x="223" y="72.76" text-anchor="middle" font-size="16" fill="currentColor" stroke="none">4</text><text x="123" y="106.76" text-anchor="middle" font-size="16" fill="currentColor" stroke="none">20</text><text x="173" y="106.76" text-anchor="middle" font-size="16" fill="currentColor" stroke="none">15</text><text x="223" y="106.76" text-anchor="middle" font-size="16" fill="currentColor" stroke="none">6</text><text x="123" y="40" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">rice</text><text x="173" y="40" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">dal</text><text x="223" y="40" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">oil</text><text x="88" y="72" text-anchor="end" font-size="13" fill="currentColor" stroke="none">Hostel 1</text><text x="88" y="106" text-anchor="end" font-size="13" fill="currentColor" stroke="none">Hostel 2</text><text x="173" y="20" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">columns: what is bought</text><text x="173" y="162" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">kilograms ordered in one week</text></svg>
caption: Hostel 2 meets oil at 6. That entry is called a₂₃: row 2, column 3.
part: 268, 102 | Row 2 | Everything about Hostel 2.
part: 223, 133 | Column 3 | Everything about oil.
part: 84, 134 | The brackets | They turn six numbers into one matrix of order 2 × 3.
```

The table has 2 rows and 3 columns, so its **[[order|order-of-a-matrix]]** is $2\times3$: rows first. The entry in row $i$, column $j$ is $a_{ij}$. The two small numbers are [[subscripts|subscript]], not a product: $a_{23}$ is "a two three".

With only one row it is a **[[row matrix|row-matrix]]**; with only one column, a **[[column matrix|column-matrix]]**. A point $(x,y)$ can be written as the column $\begin{bmatrix}x\\y\end{bmatrix}$. We shall use that to *see* matrices at work.

```ng-mnemonic
id: rows-then-columns
title: Order of a matrix
trick: **R**ows first, **C**olumns next: think **RC** cola
meaning: Order $m\times n$ means $m$ rows and $n$ columns; $a_{ij}$ sits in row $i$, column $j$.
meaning: A matrix with 12 elements can have 6 possible orders: $1\times12$, $2\times6$, $3\times4$, $4\times3$, $6\times2$, $12\times1$.
prompt: In the order m × n and the element a_ij, which comes first: row or column?
```

```ng-video
id: video-intro-matrices
title: Introduction to matrices
youtube: https://www.youtube.com/watch?v=xyAuNHPsq-g
channel: Khan Academy
note: Watch how a table of numbers becomes one object with an order and named entries. Then write on paper a $3\times2$ matrix of your own and name $a_{21}$ and $a_{32}$.
```

```ng-fill
id: fill-read-the-table
title: Read the hostel table
cols: Ask | Answer
row: What is $a_{12}$? | [[10: Hostel 1, dal]]
row: Where is 20? | [[$a_{21}$: Hostel 2, rice]]
row: Is there an $a_{31}$? | [[no, there are only 2 rows]]
```

**In one breath:** Order is rows × columns. $a_{ij}$ is the entry in row $i$, column $j$. Always know what a row and a column stand for.

## How many orders, how many matrices

*NCERT Example 2 · Exercise 3.1, Q 2, 3, 10*

Twelve elements must fill a rectangle with no gaps. So the number of rows can be any [[factor]] of 12.

<figure class="fig" id="ch03-orders">
<svg viewBox="0 0 330 164" role="img" aria-label="Twelve dots arranged as every possible rectangle: 12 by 1, 1 by 12, 2 by 6, 3 by 4, 4 by 3 and 6 by 2" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="20" cy="14" r="3.4" class="uf" stroke="none"/><circle cx="20" cy="25" r="3.4" class="uf" stroke="none"/><circle cx="20" cy="36" r="3.4" class="uf" stroke="none"/><circle cx="20" cy="47" r="3.4" class="uf" stroke="none"/><circle cx="20" cy="58" r="3.4" class="uf" stroke="none"/><circle cx="20" cy="69" r="3.4" class="uf" stroke="none"/><circle cx="20" cy="80" r="3.4" class="uf" stroke="none"/><circle cx="20" cy="91" r="3.4" class="uf" stroke="none"/><circle cx="20" cy="102" r="3.4" class="uf" stroke="none"/><circle cx="20" cy="113" r="3.4" class="uf" stroke="none"/><circle cx="20" cy="124" r="3.4" class="uf" stroke="none"/><circle cx="20" cy="135" r="3.4" class="uf" stroke="none"/><text x="22" y="156" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">12 × 1</text><circle cx="120" cy="14" r="3.4" class="uf" stroke="none"/><circle cx="131" cy="14" r="3.4" class="uf" stroke="none"/><circle cx="142" cy="14" r="3.4" class="uf" stroke="none"/><circle cx="153" cy="14" r="3.4" class="uf" stroke="none"/><circle cx="164" cy="14" r="3.4" class="uf" stroke="none"/><circle cx="175" cy="14" r="3.4" class="uf" stroke="none"/><circle cx="186" cy="14" r="3.4" class="uf" stroke="none"/><circle cx="197" cy="14" r="3.4" class="uf" stroke="none"/><circle cx="208" cy="14" r="3.4" class="uf" stroke="none"/><circle cx="219" cy="14" r="3.4" class="uf" stroke="none"/><circle cx="230" cy="14" r="3.4" class="uf" stroke="none"/><circle cx="241" cy="14" r="3.4" class="uf" stroke="none"/><text x="180" y="36" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">1 × 12</text><circle cx="66" cy="70" r="3.4" class="uf" stroke="none"/><circle cx="77" cy="70" r="3.4" class="uf" stroke="none"/><circle cx="88" cy="70" r="3.4" class="uf" stroke="none"/><circle cx="99" cy="70" r="3.4" class="uf" stroke="none"/><circle cx="110" cy="70" r="3.4" class="uf" stroke="none"/><circle cx="121" cy="70" r="3.4" class="uf" stroke="none"/><circle cx="66" cy="81" r="3.4" class="uf" stroke="none"/><circle cx="77" cy="81" r="3.4" class="uf" stroke="none"/><circle cx="88" cy="81" r="3.4" class="uf" stroke="none"/><circle cx="99" cy="81" r="3.4" class="uf" stroke="none"/><circle cx="110" cy="81" r="3.4" class="uf" stroke="none"/><circle cx="121" cy="81" r="3.4" class="uf" stroke="none"/><text x="94" y="102" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">2 × 6</text><circle cx="160" cy="70" r="3.4" class="uf" stroke="none"/><circle cx="171" cy="70" r="3.4" class="uf" stroke="none"/><circle cx="182" cy="70" r="3.4" class="uf" stroke="none"/><circle cx="193" cy="70" r="3.4" class="uf" stroke="none"/><circle cx="160" cy="81" r="3.4" class="uf" stroke="none"/><circle cx="171" cy="81" r="3.4" class="uf" stroke="none"/><circle cx="182" cy="81" r="3.4" class="uf" stroke="none"/><circle cx="193" cy="81" r="3.4" class="uf" stroke="none"/><circle cx="160" cy="92" r="3.4" class="uf" stroke="none"/><circle cx="171" cy="92" r="3.4" class="uf" stroke="none"/><circle cx="182" cy="92" r="3.4" class="uf" stroke="none"/><circle cx="193" cy="92" r="3.4" class="uf" stroke="none"/><text x="177" y="113" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">3 × 4</text><circle cx="226" cy="70" r="3.4" class="uf" stroke="none"/><circle cx="237" cy="70" r="3.4" class="uf" stroke="none"/><circle cx="248" cy="70" r="3.4" class="uf" stroke="none"/><circle cx="226" cy="81" r="3.4" class="uf" stroke="none"/><circle cx="237" cy="81" r="3.4" class="uf" stroke="none"/><circle cx="248" cy="81" r="3.4" class="uf" stroke="none"/><circle cx="226" cy="92" r="3.4" class="uf" stroke="none"/><circle cx="237" cy="92" r="3.4" class="uf" stroke="none"/><circle cx="248" cy="92" r="3.4" class="uf" stroke="none"/><circle cx="226" cy="103" r="3.4" class="uf" stroke="none"/><circle cx="237" cy="103" r="3.4" class="uf" stroke="none"/><circle cx="248" cy="103" r="3.4" class="uf" stroke="none"/><text x="237" y="124" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">4 × 3</text><circle cx="290" cy="70" r="3.4" class="uf" stroke="none"/><circle cx="301" cy="70" r="3.4" class="uf" stroke="none"/><circle cx="290" cy="81" r="3.4" class="uf" stroke="none"/><circle cx="301" cy="81" r="3.4" class="uf" stroke="none"/><circle cx="290" cy="92" r="3.4" class="uf" stroke="none"/><circle cx="301" cy="92" r="3.4" class="uf" stroke="none"/><circle cx="290" cy="103" r="3.4" class="uf" stroke="none"/><circle cx="301" cy="103" r="3.4" class="uf" stroke="none"/><circle cx="290" cy="114" r="3.4" class="uf" stroke="none"/><circle cx="301" cy="114" r="3.4" class="uf" stroke="none"/><circle cx="290" cy="125" r="3.4" class="uf" stroke="none"/><circle cx="301" cy="125" r="3.4" class="uf" stroke="none"/><text x="296" y="146" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">6 × 2</text></svg>
<figcaption>12 has six factors, so there are six orders. 3 × 4 and 4 × 3 are different orders.</figcaption>
</figure>

A [[prime number|prime-number]] of elements allows only two orders, one long row or one tall column.

A different question: how many $2\times3$ matrices have every entry 0 or 1? Each of the 6 places has 2 choices, so $2^6=64$. In general it is (choices)$^{mn}$.

```ng-numerical
id: num-count-matrices
title: Choices for every place
question: How many matrices of order $2\times {{n}}$ have every entry chosen from {{c}} given numbers?
var: n | 1 | 3 | 1
var: c | 2 | 4 | 1
answer: c^(2*n)
dp: 0
tol: 0.01
step: The matrix has $2\times {{n}}={{2*n:0}}$ places.
step: Each place has ${{c}}$ choices: ${{c}}^{ {{2*n:0}} }=$ **{{c^(2*n):0}}**
```

**In one breath:** Orders: one for each factor of the number of elements. Matrices: choices multiplied once for every place.

## Building a matrix from a rule

*NCERT Example 3 · Exercise 3.1, Q 4, 5*

A formula for $a_{ij}$ is an instruction to every seat: put in your row number and your column number.

:::skeleton Worked example: from rule to matrix (2 marks)
*Construct the $2\times3$ matrix whose elements are $a_{ij}=|2i-j^2|$.*

Row 1: $a_{11}=|2-1|=1$, $a_{12}=|2-4|=2$, $a_{13}=|2-9|=7$ [1]

Row 2: $a_{21}=|4-1|=3$, $a_{22}=|4-4|=0$, $a_{23}=|4-9|=5$ [½]

$\boxed{\begin{bmatrix}1&2&7\\3&0&5\end{bmatrix}}$ [½]
:::

Some rules have a shape. If $a_{ij}$ depends only on $i-j$, each slanting line is constant. If swapping $i$ and $j$ changes nothing, as in $i+j$, the matrix is its own mirror image.

```ng-numerical
id: num-rule-entry
title: One seat, one value
question: If $a_{ij}=(i-{{k}}j)^2$, find $a_{32}$.
var: k | 2 | 6 | 1
answer: (3-2*k)^2
dp: 0
tol: 0.01
step: Here $i=3$ (row) and $j=2$ (column).
step: $a_{32}=(3-{{k}}\times2)^2=({{3-2*k:0}})^2=$ **{{(3-2*k)^2:0}}**
```

**In one breath:** Put the row number for $i$ and the column number for $j$, seat by seat.

## The family of square matrices

*NCERT 3.3 · Exercise 3.1, Q 8*

A **[[square matrix|square-matrix]]** has as many rows as columns. Its entries $a_{11},a_{22},a_{33},\dots$ make the diagonal. Each condition below picks out a smaller family.

```ng-figure
id: ch03-family
title: One family inside another
svg:
<svg viewBox="0 0 330 204" role="img" aria-label="Nested boxes: square matrices contain diagonal matrices, which contain scalar matrices, which contain the identity matrix" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="4" width="322" height="196" rx="12" stroke-width="1.6"/><rect x="18" y="64" width="294" height="128" rx="12" class="u" stroke-width="1.6"/><rect x="120" y="84" width="180" height="100" rx="12" class="u" stroke-width="1.6"/><rect x="214" y="98" width="78" height="78" rx="10" stroke="#E0B400" stroke-width="3"/><text x="18" y="26" text-anchor="start" font-size="14" fill="currentColor" stroke="none">square</text><path d="M95,14H90V54H95M133,14H138V54H133" stroke-width="1.6"/><text x="102" y="28.68" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">4</text><text x="126" y="28.68" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">1</text><text x="102" y="48.68" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">0</text><text x="126" y="48.68" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">7</text><text x="30" y="84" text-anchor="start" font-size="14" fill="currentColor" stroke="none">diagonal</text><path d="M43,112H38V152H43M81,112H86V152H81" stroke-width="1.6"/><text x="50" y="126.68" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">4</text><text x="74" y="126.68" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">0</text><text x="50" y="146.68" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">0</text><text x="74" y="146.68" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">7</text><text x="132" y="104" text-anchor="start" font-size="14" fill="currentColor" stroke="none">scalar</text><path d="M147,124H142V164H147M185,124H190V164H185" stroke-width="1.6"/><text x="154" y="138.68" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">5</text><text x="178" y="138.68" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">0</text><text x="154" y="158.68" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">0</text><text x="178" y="158.68" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">5</text><text x="253" y="117" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">identity</text><path d="M234,126H229V166H234M272,126H277V166H272" stroke-width="1.6"/><text x="241" y="140.68" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">1</text><text x="265" y="140.68" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">0</text><text x="241" y="160.68" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">0</text><text x="265" y="160.68" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">1</text></svg>
caption: Every identity matrix is scalar, every scalar matrix is diagonal, every diagonal matrix is square. None of it works backwards.
part: 286, 34 | Square | Rows = columns. Nothing else is asked.
part: 62, 172 | Diagonal | All entries off the diagonal are 0.
part: 192, 104 | Scalar | Diagonal, with equal diagonal entries.
part: 253, 182 | Identity | Scalar, with every diagonal entry 1.
```

The names are [[diagonal matrix|diagonal-matrix]], [[scalar matrix|scalar-matrix]] and [[identity matrix|identity-matrix]] $I$. The **[[zero matrix|zero-matrix]]** $O$ has every entry 0 and may have any order.

:::tip Zero on the diagonal is allowed
A diagonal matrix must have zeros *off* the diagonal. What stands *on* it is free, so $\begin{bmatrix}3&0\\0&0\end{bmatrix}$ is diagonal. A square zero matrix is both diagonal and scalar.
:::

```ng-fill
id: fill-matrix-types
title: Name the matrix
cols: Matrix | Its name
row: $\begin{bmatrix}5&0\\0&5\end{bmatrix}$ | [[scalar (and diagonal)]]
row: $\begin{bmatrix}1&0\\0&1\end{bmatrix}$ | [[identity $I$]]
row: $\begin{bmatrix}2&0\\0&-7\end{bmatrix}$ | [[diagonal]]
row: $\begin{bmatrix}0&0&0\end{bmatrix}$ | [[zero matrix of order $1\times3$]]
row: Elements in a $3\times4$ matrix | [[12]]
```

**In one breath:** Square ⊃ diagonal ⊃ scalar ⊃ identity. $O$ is all zeros, of any order.

## Equal matrices

*NCERT 3.3.1 · Examples 4, 5 · Exercise 3.1, Q 6, 7, 9*

Two matrices are **equal** when they have the same order *and* agree seat by seat. So one matrix equation is a whole bundle of ordinary equations.

:::skeleton Worked example: a bundle of equations (2 marks)
*Find $x$, $y$ and $z$ if $\begin{bmatrix}x+y&3\\z-x&xy\end{bmatrix}=\begin{bmatrix}7&3\\1&12\end{bmatrix}$.*

Comparing entries: $x+y=7$, $xy=12$, $z-x=1$ [1]

$x$ and $y$ are the roots of $t^2-7t+12=0$, so they are 3 and 4. Hence $\boxed{x=3,y=4,z=4}$ or $\boxed{x=4,y=3,z=5}$ [1]
:::

:::tip The bundle may disagree
If one entry gives $x=2$ and another gives $x=5$, no value works. Then the matrices can never be equal. Check every seat before you answer.
:::

```ng-numerical
id: num-equal-matrices
title: Compare the seats
question: If $\begin{bmatrix}2x&0\\1&x+y\end{bmatrix}=\begin{bmatrix} {{2*x:0}}&0\\1&{{x+y:0}}\end{bmatrix}$, find $y$.
var: x | 2 | 9 | 1
var: y | -6 | 6 | 1
answer: y
dp: 0
tol: 0.01
step: Row 1, column 1: $2x={{2*x:0}}$, so $x={{x}}$.
step: Row 2, column 2: $x+y={{x+y:0}}$, so $y=$ **{{y}}**
```

**In one breath:** Same order, same entry in every seat. One matrix equation gives one ordinary equation per seat.

## Adding, subtracting, scaling

*NCERT 3.4.1 to 3.4.4 · Examples 6, 7, 9, 11 · Exercise 3.2, Q 1–6*

Next week's orders are $\begin{bmatrix}25&12&5\\25&10&4\end{bmatrix}$. The two-week total adds rice to rice and dal to dal:

$$\begin{gathered}\begin{bmatrix}30&10&4\\20&15&6\end{bmatrix}+\begin{bmatrix}25&12&5\\25&10&4\end{bmatrix}\\=\begin{bmatrix}55&22&9\\45&25&10\end{bmatrix}\end{gathered}$$

That works only because both tables have the same rows and columns. Different orders cannot be added. To double an order, double every entry: that is multiplying by a **[[scalar]]**, $kA=[ka_{ij}]$.

Everything here copies ordinary numbers: the sum may be taken in any order, $k(A+B)$ opens as usual, $A+O=A$, and $-A$ is the [[additive inverse|additive-inverse]] of $A$.

:::tip A scalar goes everywhere
$3\begin{bmatrix}1&2\\0&4\end{bmatrix}$ is $\begin{bmatrix}3&6\\0&12\end{bmatrix}$. The 3 multiplies every entry, not just one row.
:::

```ng-fill
id: fill-two-a-minus-b
title: Work out $2A-B$ for $A=\begin{bmatrix}3&-1\\0&4\end{bmatrix}$, $B=\begin{bmatrix}5&2\\-6&1\end{bmatrix}$
cols: Seat | $2a-b$
row: row 1, column 1 | [[$6-5=1$]]
row: row 1, column 2 | [[$-2-2=-4$]]
row: row 2, column 1 | [[$0-(-6)=6$]]
row: row 2, column 2 | [[$8-1=7$]]
```

**In one breath:** Add and scale seat by seat, for tables of the same order. The usual laws hold.

## An unknown matrix

*NCERT Examples 8, 9, 10 · Exercise 3.2, Q 7–12*

For sums and scalars, solve as you would for a number. Put in the entries only at the end.

:::skeleton Worked example: two unknown matrices (2 marks)
*Find $X$ and $Y$ if $X+Y=\begin{bmatrix}6&1\\3&5\end{bmatrix}$ and $X-Y=\begin{bmatrix}2&-3\\7&1\end{bmatrix}$.*

Adding, $2X=\begin{bmatrix}8&-2\\10&6\end{bmatrix}$, so $X=\boxed{\begin{bmatrix}4&-1\\5&3\end{bmatrix}}$ [1]

$Y=(X+Y)-X=\boxed{\begin{bmatrix}2&2\\-2&2\end{bmatrix}}$ [1]
:::

For equations like $2X+3Y=P$ and $3X+2Y=Q$, eliminate as with $x$ and $y$: three times the first minus twice the second leaves $5Y=3P-2Q$.

```ng-explain
id: explain-unknown-matrix
prompt: $2A+3X=5B$. In two lines, get $X$ in terms of $A$ and $B$, and say why you may subtract $2A$ from both sides.
lines: 3
answer: X = (5B − 2A) ÷ 3, that is, one third of (5B − 2A). Subtracting 2A means adding −2A to both sides; 2A + (−2A) = O, and O changes nothing.
```

**In one breath:** Isolate $X$ first with letters, then do the arithmetic once.

## Why rows meet columns

*NCERT 3.4.5 · Exercise 3.2, Q 3*

Two markets quote prices. What will each hostel pay in each market? For Hostel 2 in Market 1 you would write

$$20\times50+15\times120+6\times150=3700$$

without thinking twice. You have just multiplied a row by a column.

<figure class="fig" id="ch03-bill">
<svg viewBox="0 0 330 220" role="img" aria-label="Quantities on the left, prices above, bills in the corner: row Hostel 2 meets column Market 1 at 3700" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="64" y="166" width="96" height="26" fill="#E0B400" fill-opacity="0.35" stroke="none"/><rect x="206" y="34" width="54" height="78" fill="#E0B400" fill-opacity="0.35" stroke="none"/><rect x="206" y="166" width="54" height="26" stroke="#E0B400" stroke-width="3"/><path d="M69,138H64V194H69M155,138H160V194H155" stroke-width="1.6"/><text x="80" y="157.04" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">30</text><text x="112" y="157.04" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">10</text><text x="144" y="157.04" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">4</text><text x="80" y="185.04" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">20</text><text x="112" y="185.04" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">15</text><text x="144" y="185.04" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">6</text><path d="M211,34H206V112H211M309,34H314V112H309" stroke-width="1.6"/><text x="233" y="52.04" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">50</text><text x="287" y="52.04" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">45</text><text x="233" y="78.04" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">120</text><text x="287" y="78.04" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">130</text><text x="233" y="104.04" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">150</text><text x="287" y="104.04" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">160</text><path d="M211,138H206V194H211M309,138H314V194H309" stroke-width="1.6"/><text x="233" y="157.04" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">3300</text><text x="287" y="157.04" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">3290</text><text x="233" y="185.04" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">3700</text><text x="287" y="185.04" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">3810</text><text x="80" y="130" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">rice</text><text x="198" y="52" text-anchor="end" font-size="12" fill="currentColor" stroke="none">rice</text><text x="112" y="130" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">dal</text><text x="198" y="78" text-anchor="end" font-size="12" fill="currentColor" stroke="none">dal</text><text x="144" y="130" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">oil</text><text x="198" y="104" text-anchor="end" font-size="12" fill="currentColor" stroke="none">oil</text><text x="233" y="24" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">Market 1</text><text x="287" y="24" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">Market 2</text><text x="56" y="157" text-anchor="end" font-size="12" fill="currentColor" stroke="none">Hostel 1</text><text x="56" y="185" text-anchor="end" font-size="12" fill="currentColor" stroke="none">Hostel 2</text><path d="M166.0,179.0L200.0,179.0M193.7,176.0L200.0,179.0L193.7,182.0" /><path d="M233.0,116.0L233.0,134.0M236.0,127.7L233.0,134.0L230.0,127.7" /><text x="112" y="212" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">how much</text><text x="260" y="212" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">rupees to pay</text><text x="112" y="72" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">price per kg →</text></svg>
<figcaption>Quantities on the left, prices above. Each bill sits where its row and its column meet.</figcaption>
</figure>

The names tell the story: (hostel × food) times (food × market) gives (hostel × market). The *food* in the middle is used up by adding. Notice what the table shows: Market 1 is cheaper for Hostel 2, but Market 2 is cheaper for Hostel 1.

:::formula Entry of a product
$(AB)_{ik}=a_{i1}b_{1k}+a_{i2}b_{2k}+\dots+a_{in}b_{nk}$<br>
Row $i$ of the first, column $k$ of the second.
:::

```ng-draw
id: draw-bill
title: Set out a product on paper
svg: ref: notes#ch03-bill
time: 5
```

```ng-numerical
id: num-product-entry
title: One entry of a product
question: If $A=\begin{bmatrix}{{a}}&{{b}}\\{{c}}&{{d}}\end{bmatrix}$, find the element in row 1, column 2 of $A^2$.
var: a | 1 | 5 | 1
var: b | 1 | 4 | 1
var: c | -3 | 3 | 1
var: d | -4 | 4 | 1
answer: a*b+b*d
dp: 0
tol: 0.01
step: Row 1 of $A$ is $({{a}},\ {{b}})$; column 2 of $A$ is $({{b}},\ {{d}})$.
step: Element $=({{a}})({{b}})+({{b}})({{d}})=$ **{{a*b+b*d:0}}**
```

**In one breath:** An entry of a product is a bill: how much of each thing, times its price, added up.

## The order test

*NCERT 3.4.5, the Remark · Exercise 3.2, Q 21, 22*

If the hostels order three foods, the price list must have three rows. So **columns of the first = rows of the second**.

<figure class="fig" id="ch03-dominoes">
<svg viewBox="0 0 320 176" role="img" aria-label="Orders as dominoes: 2 3 touches 3 2 and leaves 2 2; 2 3 beside 2 3 does not match" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="58" y="28" width="34" height="32" fill="#E0B400" fill-opacity="0.35" stroke="none"/><rect x="20" y="26" width="74" height="36" rx="6" stroke-width="1.6"/><path d="M57,26L57,62" stroke-width="1"/><text x="38.5" y="50" text-anchor="middle" font-size="17" fill="currentColor" stroke="none">2</text><text x="75.5" y="50" text-anchor="middle" font-size="17" fill="currentColor" stroke="none">3</text><rect x="100" y="28" width="34" height="32" fill="#E0B400" fill-opacity="0.35" stroke="none"/><rect x="98" y="26" width="74" height="36" rx="6" stroke-width="1.6"/><path d="M135,26L135,62" stroke-width="1"/><text x="116.5" y="50" text-anchor="middle" font-size="17" fill="currentColor" stroke="none">3</text><text x="153.5" y="50" text-anchor="middle" font-size="17" fill="currentColor" stroke="none">2</text><text x="57" y="18" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">A</text><text x="135" y="18" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">B</text><path d="M182.0,44.0L206.0,44.0M199.7,41.0L206.0,44.0L199.7,47.0" /><rect x="216" y="26" width="74" height="36" rx="6" stroke-width="1.6"/><path d="M253,26L253,62" stroke-width="1"/><text x="234.5" y="50" text-anchor="middle" font-size="17" fill="currentColor" stroke="none">2</text><text x="271.5" y="50" text-anchor="middle" font-size="17" fill="currentColor" stroke="none">2</text><text x="253" y="18" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">AB</text><text x="96" y="80" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">middle numbers match</text><rect x="20" y="112" width="74" height="36" rx="6" stroke-width="1.6"/><path d="M57,112L57,148" stroke-width="1"/><text x="38.5" y="136" text-anchor="middle" font-size="17" fill="currentColor" stroke="none">2</text><text x="75.5" y="136" text-anchor="middle" font-size="17" fill="currentColor" stroke="none">3</text><rect x="98" y="112" width="74" height="36" rx="6" stroke-width="1.6"/><path d="M135,112L135,148" stroke-width="1"/><text x="116.5" y="136" text-anchor="middle" font-size="17" fill="currentColor" stroke="none">2</text><text x="153.5" y="136" text-anchor="middle" font-size="17" fill="currentColor" stroke="none">3</text><text x="57" y="104" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">A</text><text x="135" y="104" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">C</text><path d="M186,122L202,138M202,122L186,138" stroke-width="2.4"/><text x="216" y="135" text-anchor="start" font-size="13" fill="currentColor" stroke="none">AC not defined</text><text x="96" y="166" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">3 does not meet 3</text></svg>
<figcaption>Write the orders side by side like dominoes. The touching numbers must match; the outer two are the order of the answer.</figcaption>
</figure>

$AB$ may exist while $BA$ does not. For $A$ of order $m\times n$, both exist only when $B$ is $n\times m$.

```ng-steps
id: steps-matrix-product
title: Multiplying two matrices
step: Check the orders: $A$ is $m\times n$ and $B$ is $n\times p$. The inner numbers must match.
step: The product $AB$ has the outer numbers as its order: $m\times p$.
step: Entry in row $i$, column $j$ of $AB$ = (row $i$ of $A$) · (column $j$ of $B$): multiply in pairs and add.
step: Fill every entry this way. Never assume $AB=BA$.
```

```ng-video
id: video-matrix-product
title: Multiplying a matrix by a matrix | Matrices | Precalculus | Khan Academy
youtube: https://www.youtube.com/watch?v=OMA2Mwo0aZg
channel: Khan Academy
note: Watch the row-times-column pattern. Then multiply $\begin{bmatrix}1&2\\3&4\end{bmatrix}$ by $\begin{bmatrix}0&1\\1&0\end{bmatrix}$ both ways on paper and see that $AB\ne BA$.
```

```ng-fill
id: fill-order-test
title: Defined or not?
cols: Product | Order
row: $2\times3$ with $3\times5$ | [[$2\times5$]]
row: $3\times1$ with $1\times3$ | [[$3\times3$]]
row: $1\times3$ with $3\times1$ | [[$1\times1$, a single number]]
row: $2\times3$ with $2\times3$ | [[not defined]]
```

**In one breath:** Inner numbers must match; outer numbers give the order.

## The order of multiplying matters

*NCERT Examples 13, 14 · Exercise 3.2, Q 14*

A $2\times2$ matrix can also *do* something to a point. $R=\begin{bmatrix}0&-1\\1&0\end{bmatrix}$ sends $\begin{bmatrix}x\\y\end{bmatrix}$ to $\begin{bmatrix}-y\\x\end{bmatrix}$, a quarter turn: a [[rotation]]. $M=\begin{bmatrix}1&0\\0&-1\end{bmatrix}$ sends it to $\begin{bmatrix}x\\-y\end{bmatrix}$, a [[reflection]] in the $x$-axis. In a product the matrix **nearest the point acts first**, so $MRv$ means turn, then flip.

<figure class="fig" id="ch03-turn-flip">
<svg viewBox="0 0 332 248" role="img" aria-label="A flag turned a quarter turn then flipped ends in a different place from the flag flipped then turned" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4,52L88,52" stroke-width="0.8" stroke-opacity="0.6"/><path d="M46,10L46,94" stroke-width="0.8" stroke-opacity="0.6"/><path d="M55.1,52.0L55.1,13.0" class="u" stroke-width="2.4"/><path d="M55.1,13.0L82.4,22.1L55.1,32.5Z" class="uf" stroke="none"/><path d="M93.0,52.0L117.0,52.0M110.7,49.0L117.0,52.0L110.7,55.0" /><text x="105" y="42" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">turn</text><path d="M123,52L207,52" stroke-width="0.8" stroke-opacity="0.6"/><path d="M165,10L165,94" stroke-width="0.8" stroke-opacity="0.6"/><path d="M165.0,42.9L126.0,42.9" class="u" stroke-width="2.4"/><path d="M126.0,42.9L135.1,15.6L145.5,42.9Z" class="uf" stroke="none"/><path d="M212.0,52.0L236.0,52.0M229.7,49.0L236.0,52.0L229.7,55.0" /><text x="224" y="42" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">flip</text><path d="M244,52L328,52" stroke-width="0.8" stroke-opacity="0.6"/><path d="M286,10L286,94" stroke-width="0.8" stroke-opacity="0.6"/><path d="M286.0,61.1L247.0,61.1" class="u" stroke-width="2.4"/><path d="M247.0,61.1L256.1,88.4L266.5,61.1Z" fill="#E0B400" stroke="#E0B400"/><text x="165" y="116" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">top row: turn first, so the product is MR</text><path d="M4,176L88,176" stroke-width="0.8" stroke-opacity="0.6"/><path d="M46,134L46,218" stroke-width="0.8" stroke-opacity="0.6"/><path d="M55.1,176.0L55.1,137.0" class="u" stroke-width="2.4"/><path d="M55.1,137.0L82.4,146.1L55.1,156.5Z" class="uf" stroke="none"/><path d="M93.0,176.0L117.0,176.0M110.7,173.0L117.0,176.0L110.7,179.0" /><text x="105" y="166" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">flip</text><path d="M123,176L207,176" stroke-width="0.8" stroke-opacity="0.6"/><path d="M165,134L165,218" stroke-width="0.8" stroke-opacity="0.6"/><path d="M174.1,176.0L174.1,215.0" class="u" stroke-width="2.4"/><path d="M174.1,215.0L201.4,205.9L174.1,195.5Z" class="uf" stroke="none"/><path d="M212.0,176.0L236.0,176.0M229.7,173.0L236.0,176.0L229.7,179.0" /><text x="224" y="166" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">turn</text><path d="M244,176L328,176" stroke-width="0.8" stroke-opacity="0.6"/><path d="M286,134L286,218" stroke-width="0.8" stroke-opacity="0.6"/><path d="M286.0,166.9L325.0,166.9" class="u" stroke-width="2.4"/><path d="M325.0,166.9L315.9,139.6L305.5,166.9Z" fill="#E0B400" stroke="#E0B400"/><text x="165" y="240" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">bottom row: flip first, so the product is RM</text></svg>
<figcaption>Same flag, same two moves, different order. The gold flags do not agree, so MR ≠ RM.</figcaption>
</figure>

$$MR=\begin{bmatrix}0&-1\\-1&0\end{bmatrix}\qquad RM=\begin{bmatrix}0&1\\1&0\end{bmatrix}$$

Matrix multiplication is not [[commutative]]. Some pairs do commute: two diagonal matrices of the same order, two rotations, and $I$ or $kI$ with anything square.

```ng-draw
id: draw-turn-flip
title: Turn then flip, flip then turn
svg: ref: notes#ch03-turn-flip
time: 5
```

```ng-mnemonic
id: ab-not-ba
title: Matrix multiplication is not commutative
trick: **AB ≠ BA**: keep the order, like wearing socks before shoes
meaning: $(A+B)^2=A^2+AB+BA+B^2$. The middle becomes $2AB$ only if $AB=BA$.
meaning: Transposes and inverses reverse the order: shoes come off before socks.
prompt: Expand (A + B)² for matrices. When does it equal A² + 2AB + B²?
```

```ng-video
id: video-commutative
title: Is matrix multiplication commutative? | Grade 12 | Math | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=nWXuEHl6flQ
channel: Khan Academy India - English
note: Pause before each product and decide its order. Afterwards, find on paper one pair of $2\times2$ matrices that does commute.
```

```ng-video
id: video-composition
title: Matrix multiplication as composition | Chapter 4, Essence of linear algebra
youtube: https://www.youtube.com/watch?v=XkY2DOUCWMU
channel: 3Blue1Brown
audience: admin
note: The same idea as the turning flag, taken much further.
```

```ng-explain
id: explain-order-matters
prompt: Take the point $(2,1)$. Turn it, then flip it. Now flip it, then turn it. Where does it land each time? What does that prove about $MR$ and $RM$?
lines: 3
answer: Turn gives (−1, 2), then flip gives (−1, −2). Flip gives (2, −1), then turn gives (1, 2). One point landing in two places is enough: MR ≠ RM.
```

**In one breath:** $AB$ and $BA$ can both exist and still differ. Keep the order as it is written.

## Three habits that break

*NCERT Example 15 · Exercise 3.2*

Numbers have taught you habits. One [[counterexample]] each is enough to drop them.

:::tip Zero without a zero
$\begin{bmatrix}1&2\\2&4\end{bmatrix}\begin{bmatrix}2&-4\\-1&2\end{bmatrix}=O$, yet neither matrix is $O$. So $AB=O$ does not give $A=O$ or $B=O$.
:::

:::tip No cancelling
From $AB=AC$ we get $A(B-C)=O$. By the last box, $B-C$ need not be $O$. So $B$ and $C$ may differ.
:::

:::tip The middle terms stay apart
$(A+B)^2=A^2+AB+BA+B^2$. It becomes $A^2+2AB+B^2$ only when $AB=BA$. In the same way, $(A+B)(A-B)=A^2-AB+BA-B^2$.
:::

```ng-fill
id: fill-true-for-matrices
title: True for all square matrices of one order?
cols: Claim | Verdict
row: $AB=O$, so $BA=O$ | [[false: try $\begin{bmatrix}0&1\\0&0\end{bmatrix}$ and $\begin{bmatrix}1&0\\0&0\end{bmatrix}$]]
row: $A^2=O$, so $A=O$ | [[false: try $\begin{bmatrix}0&1\\0&0\end{bmatrix}$]]
row: $A^2=I$, so $A=\pm I$ | [[false: try $\begin{bmatrix}0&1\\1&0\end{bmatrix}$]]
row: $(A+I)^2=A^2+2A+I$ | [[true: $AI=IA$]]
```

**In one breath:** For matrices, zero products, cancelling and $(A+B)^2$ all need fresh care.

## The laws that survive

*NCERT 3.4.6 · Examples 16, 17 · Miscellaneous, Q 4, 6*

- **[[Associative|associative]]:** $(AB)C=A(BC)$
- **[[Distributive|distributive]]:** $A(B+C)=AB+AC$ and $(A+B)C=AC+BC$
- **Identity:** $AI=IA=A$

You may move the brackets but never swap the letters. The bracket law saves work: in (row)(square)(column), start from either end and only small products appear.

:::skeleton Worked example: a chain of three (3 marks)
*Find $x$ if $\begin{bmatrix}x&1\end{bmatrix}\begin{bmatrix}2&1\\3&-6\end{bmatrix}\begin{bmatrix}x\\2\end{bmatrix}=O$.*

$\begin{bmatrix}x&1\end{bmatrix}\begin{bmatrix}2&1\\3&-6\end{bmatrix}=\begin{bmatrix}2x+3&x-6\end{bmatrix}$ [1]

Times the column: $x(2x+3)+2(x-6)=2x^2+5x-12$, a $1\times1$ matrix [1]

$(2x-3)(x+4)=0$, so $\boxed{x=\dfrac32\ \text{or}\ x=-4}$ [1]
:::

```ng-explain
id: explain-brackets
prompt: $A$ is $1\times3$, $B$ is $3\times3$ and $C$ is $3\times1$. How many multiplications does $(AB)C$ need? If $B$ is multiplied by a $3\times3$ matrix first, how many does that step alone need?
lines: 3
answer: AB has 3 entries, each with 3 multiplications: 9. Then (AB)C needs 3 more, so 12. A product of two 3 × 3 matrices has 9 entries with 3 multiplications each: 27.
```

**In one breath:** Move brackets, open brackets, use $I$ like 1. Never change the order of the letters.

## Powers and matrix equations

*NCERT Example 18 · Exercise 3.2, Q 15–17 · Miscellaneous, Q 5*

$A^2=AA$ and $A^3=A^2A$, for square matrices only. A [[polynomial]] in $x$ becomes one in $A$ if the constant term gets an $I$: $x^2-5x+4$ turns into $A^2-5A+4I$.

:::skeleton Worked example: check an equation (3 marks)
*If $A=\begin{bmatrix}3&2\\1&2\end{bmatrix}$, show that $A^2-5A+4I=O$. Hence find $A^3$.*

$A^2=\begin{bmatrix}9+2&6+4\\3+2&2+4\end{bmatrix}=\begin{bmatrix}11&10\\5&6\end{bmatrix}$ [1]

$A^2-5A+4I=$<br>
$\begin{bmatrix}11&10\\5&6\end{bmatrix}-\begin{bmatrix}15&10\\5&10\end{bmatrix}+\begin{bmatrix}4&0\\0&4\end{bmatrix}=O$ [1]

So $A^2=5A-4I$. Then $A^3=5A^2-4A=\boxed{\begin{bmatrix}43&42\\21&22\end{bmatrix}}$ [1]
:::

The last step is the trick to remember: the equation lets you trade every high power for a lower one.

:::tip $I$ and $O$, not 1 and 0
Write $4I$, not 4, and $=O$, not $=0$. A number cannot be added to a matrix. Examiners deduct for this.
:::

```ng-numerical
id: num-find-k
title: Find k
question: $A=\begin{bmatrix} {{a}}&1\\2&{{d}}\end{bmatrix}$ satisfies $A^2=kA+pI$. Find $k$.
var: a | 1 | 6 | 1
var: d | -3 | 5 | 1
answer: a+d
dp: 0
tol: 0.01
step: Look at row 1, column 2, where $pI$ has a 0.
step: In $A^2$ it is $({{a}})(1)+(1)({{d}})={{a+d:0}}$; in $kA$ it is $k$.
step: So $k=$ **{{a+d:0}}**
```

**In one breath:** Work out $A^2$ line by line, put $I$ with the constant, and use the equation to bring higher powers down.

## Word problems: name the labels

*NCERT Examples 11, 19 · Exercise 3.2, Q 19, 20 · Miscellaneous, Q 7*

These are free marks once the labels match. Write the first matrix as (who × what), the second as (what × price).

:::skeleton Worked example: two deposits (3 marks)
*₹60,000 is split between two deposits paying 6 % and 9 % a year. Use matrices to find the split that earns ₹4,500 a year.*

Let ₹$x$ be at 6 %, so ₹$(60000-x)$ is at 9 %. [½]

$\begin{bmatrix}x&60000-x\end{bmatrix}\begin{bmatrix}0.06\\0.09\end{bmatrix}=[4500]$ [1]

$0.06x+5400-0.09x=4500$, so $0.03x=900$ [1]

$\boxed{x=30000}$: ₹30,000 in each deposit [½]
:::

```ng-numerical
id: num-revenue
title: One bill
question: A shop sells {{p}} pens, {{n}} notebooks and {{b}} bottles at ₹10, ₹40 and ₹150. Find the total in rupees as (row)(column).
var: p | 20 | 60 | 10
var: n | 10 | 30 | 5
var: b | 2 | 8 | 1
answer: 10*p+40*n+150*b
unit: rupees
dp: 0
tol: 0.01
step: $\begin{bmatrix} {{p}}&{{n}}&{{b}}\end{bmatrix}\begin{bmatrix}10\\40\\150\end{bmatrix}$ is $(1\times3)(3\times1)$, one number.
step: ${{p}}\times10+{{n}}\times40+{{b}}\times150=$ **{{10*p+40*n+150*b:0}}**
```

:::tip Units
If costs are in paise or profit is in per cent, change the units before multiplying. Then label the rows of the answer: Shop P, Shop Q.
:::

**In one breath:** (who × what)(what × price) = who × money. Write units and labels on the answer.

## The transpose

*NCERT 3.5 · Examples 20, 21 · Exercise 3.3, Q 1–6*

Turn the table on its side: rows become columns. The result is the **[[transpose]]** $A'$, also written $A^T$.

<figure class="fig" id="ch03-transpose">
<svg viewBox="0 0 310 144" role="img" aria-label="The 2 by 3 table becomes a 3 by 2 table: the first row becomes the first column" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="48" y="40" width="96" height="26" fill="#E0B400" fill-opacity="0.35" stroke="none"/><rect x="222" y="34" width="32" height="78" fill="#E0B400" fill-opacity="0.35" stroke="none"/><path d="M53,40H48V92H53M139,40H144V92H139" stroke-width="1.6"/><text x="64" y="58.04" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">30</text><text x="96" y="58.04" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">10</text><text x="128" y="58.04" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">4</text><text x="64" y="84.04" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">20</text><text x="96" y="84.04" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">15</text><text x="128" y="84.04" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">6</text><path d="M160.0,66.0L190.0,66.0M183.7,63.0L190.0,66.0L183.7,69.0" /><text x="175" y="56" text-anchor="middle" font-size="20" fill="currentColor" stroke="none">′</text><path d="M227,34H222V112H227M281,34H286V112H281" stroke-width="1.6"/><text x="238" y="52.04" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">30</text><text x="270" y="52.04" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">20</text><text x="238" y="78.04" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">10</text><text x="270" y="78.04" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">15</text><text x="238" y="104.04" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">4</text><text x="270" y="104.04" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">6</text><text x="64" y="32" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">rice</text><text x="214" y="52" text-anchor="end" font-size="12" fill="currentColor" stroke="none">rice</text><text x="96" y="32" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">dal</text><text x="214" y="78" text-anchor="end" font-size="12" fill="currentColor" stroke="none">dal</text><text x="128" y="32" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">oil</text><text x="214" y="104" text-anchor="end" font-size="12" fill="currentColor" stroke="none">oil</text><text x="42" y="58" text-anchor="end" font-size="12" fill="currentColor" stroke="none">H1</text><text x="42" y="84" text-anchor="end" font-size="12" fill="currentColor" stroke="none">H2</text><text x="238" y="26" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">H1</text><text x="270" y="26" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">H2</text><text x="96" y="120" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">Q is 2 × 3</text><text x="254" y="134" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">Q′ is 3 × 2</text></svg>
<figcaption>The same facts, asked the other way round: not "what did Hostel 1 order?" but "who ordered rice?"</figcaption>
</figure>

:::formula Properties of the transpose
$(A')'=A$<br>
$(kA)'=kA'$<br>
$(A+B)'=A'+B'$<br>
$(AB)'=B'A'$
:::

Why does the last one reverse? Let $A$ be $2\times3$ and $B$ be $3\times4$. In $A'B'$ the orders are $3\times2$ and $4\times3$, and the dominoes do not touch. In $B'A'$ they are $4\times3$ and $3\times2$, and they do.

```ng-video
id: video-transpose
title: Transpose of a matrix | Matrices | Precalculus | Khan Academy
youtube: https://www.youtube.com/watch?v=TZrKrNVhbjI
channel: Khan Academy
note: Watch rows turn into columns. Then write the transpose of a $2\times3$ matrix of your own on paper and check that its order became $3\times2$.
```

```ng-fill
id: fill-transpose-rules
title: Take the transpose
cols: Expression | Its transpose
row: $3A-2B$ | [[$3A'-2B'$]]
row: $ABC$ | [[$C'B'A'$]]
row: $AA'$ | [[$AA'$ again]]
row: $(A')^2$ | [[$A^2$]]
```

**In one breath:** Rows become columns. Sums keep their order under a transpose; products reverse.

## Mirror matrices

*NCERT 3.6 · Theorem 1 · Exercise 3.3, Q 7–9 · Miscellaneous, Q 10*

What if the rows and the columns are the *same* list? Then the table compares things with each other.

```ng-figure
id: ch03-mirror
title: Two tables that know their mirror image
svg:
<svg viewBox="0 0 330 172" role="img" aria-label="Left, distances between X, Y, Z: symmetric. Right, goal differences: skew-symmetric. Both have zeros on the gold diagonal" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><text x="82" y="16" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">km apart</text><path d="M38,50L126,126" stroke="#E0B400" stroke-width="16" stroke-opacity="0.35"/><path d="M39,46H34V130H39M125,46H130V130H125" stroke-width="1.6"/><text x="50" y="65.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">0</text><text x="82" y="65.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">5</text><text x="114" y="65.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">8</text><text x="50" y="93.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">5</text><text x="82" y="93.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">0</text><text x="114" y="93.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">6</text><text x="50" y="121.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">8</text><text x="82" y="121.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">6</text><text x="114" y="121.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">0</text><text x="50" y="40" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">X</text><text x="26" y="65" text-anchor="end" font-size="12" fill="currentColor" stroke="none">X</text><text x="82" y="40" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">Y</text><text x="26" y="93" text-anchor="end" font-size="12" fill="currentColor" stroke="none">Y</text><text x="114" y="40" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">Z</text><text x="26" y="121" text-anchor="end" font-size="12" fill="currentColor" stroke="none">Z</text><text x="252" y="16" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">goals ahead</text><path d="M208,50L296,126" stroke="#E0B400" stroke-width="16" stroke-opacity="0.35"/><path d="M209,46H204V130H209M295,46H300V130H295" stroke-width="1.6"/><text x="220" y="65.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">0</text><text x="252" y="65.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">2</text><text x="284" y="65.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">−1</text><text x="220" y="93.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">−2</text><text x="252" y="93.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">0</text><text x="284" y="93.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">3</text><text x="220" y="121.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">1</text><text x="252" y="121.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">−3</text><text x="284" y="121.4" text-anchor="middle" font-size="15" fill="currentColor" stroke="none">0</text><text x="220" y="40" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">X</text><text x="196" y="65" text-anchor="end" font-size="12" fill="currentColor" stroke="none">X</text><text x="252" y="40" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">Y</text><text x="196" y="93" text-anchor="end" font-size="12" fill="currentColor" stroke="none">Y</text><text x="284" y="40" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">Z</text><text x="196" y="121" text-anchor="end" font-size="12" fill="currentColor" stroke="none">Z</text><text x="82" y="167" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">mirror pairs equal</text><text x="252" y="167" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">mirror pairs opposite</text></svg>
caption: X to Y is as far as Y to X. But if X beat Y by 2 goals, then Y stands at −2 against X.
part: 143, 141 | Diagonal, left | X to X is 0 km. In other symmetric matrices the diagonal can be anything.
part: 313, 141 | Diagonal, right | Here zeros are forced.
```

**[[Symmetric|symmetric-matrix]]:** $A'=A$, so $a_{ij}=a_{ji}$. **[[Skew-symmetric|skew-symmetric-matrix]]:** $A'=-A$, so $a_{ij}=-a_{ji}$. Put $j=i$ in the second: $a_{ii}=-a_{ii}$, so every diagonal entry is 0.

For any square $A$, $A+A'$ is symmetric: $(A+A')'=A'+A$. And $A-A'$ is skew-symmetric, because its transpose is $A'-A$, its own negative.

```ng-draw
id: draw-mirror
title: A symmetric and a skew-symmetric table
svg: ref: notes#ch03-mirror
time: 4
```

```ng-compare
id: symmetric-vs-skew
title: Symmetric vs skew-symmetric
cols: Symmetric | Skew-symmetric
row: Definition | $A'=A$ | $A'=-A$
row: Elements | $a_{ij}=a_{ji}$ | $a_{ij}=-a_{ji}$
row: Diagonal | anything | all zeros
row: Built from any square $A$ | $\dfrac12(A+A')$ | $\dfrac12(A-A')$
row: Both at once | only the zero matrix | only the zero matrix
```

```ng-numerical
id: num-skew-unknowns
title: Fill in a skew-symmetric matrix
question: $\begin{bmatrix}0&a&{{p}}\\ {{q}}&b&4\\c&-4&0\end{bmatrix}$ is skew-symmetric. Find $a+b+c$.
var: p | 1 | 9 | 1
var: q | -8 | 8 | 1
answer: -p-q
dp: 0
tol: 0.01
step: Diagonal: $b=0$.
step: Mirror pairs are opposite: $a=-({{q}})$ and $c=-{{p}}$.
step: $a+b+c=$ **{{-p-q:0}}**
```

**In one breath:** Symmetric: mirror pairs equal. Skew-symmetric: mirror pairs opposite, diagonal zero.

## Splitting any square matrix

*NCERT Theorem 2 · Example 22 · Exercise 3.3, Q 10*

Take $A=\begin{bmatrix}6&7\\1&-2\end{bmatrix}$. Its mirror pair 7 and 1 do not match. But every pair has a *middle*. Here it is 4, and the two entries are 3 above it and 3 below it.

<figure class="fig" id="ch03-split">
<svg viewBox="0 0 330 120" role="img" aria-label="On a number line, 1 and 7 are 3 below and 3 above their middle, 4" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M16,70L316,70" /><path d="M30,66L30,74" /><text x="30" y="92" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">0</text><path d="M64,66L64,74" /><text x="64" y="92" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">1</text><path d="M98,66L98,74" /><text x="98" y="92" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">2</text><path d="M132,66L132,74" /><text x="132" y="92" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">3</text><path d="M166,66L166,74" /><text x="166" y="92" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">4</text><path d="M200,66L200,74" /><text x="200" y="92" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">5</text><path d="M234,66L234,74" /><text x="234" y="92" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">6</text><path d="M268,66L268,74" /><text x="268" y="92" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">7</text><path d="M302,66L302,74" /><text x="302" y="92" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">8</text><circle cx="64" cy="70" r="5" class="uf" stroke="none"/><circle cx="268" cy="70" r="5" class="uf" stroke="none"/><circle cx="166" cy="70" r="6" fill="#E0B400" stroke="none"/><path d="M157.0,48.0L64.0,48.0M70.3,51.0L64.0,48.0L70.3,45.0" /><path d="M175.0,48.0L268.0,48.0M261.7,45.0L268.0,48.0L261.7,51.0" /><text x="115" y="40" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">−3</text><text x="217" y="40" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">+3</text><text x="166" y="26" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">middle 4</text><text x="64" y="112" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">row 2, col 1</text><text x="268" y="112" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">row 1, col 2</text></svg>
<figcaption>The middles make the symmetric part. The steps from the middle, +3 and −3, make the skew part.</figcaption>
</figure>

$$\begin{gathered}\begin{bmatrix}6&7\\1&-2\end{bmatrix}\\=\begin{bmatrix}6&4\\4&-2\end{bmatrix}+\begin{bmatrix}0&3\\-3&0\end{bmatrix}\end{gathered}$$

:::formula Symmetric + skew-symmetric
$$A=\tfrac12(A+A')+\tfrac12(A-A')$$
:::

Half the sum is the middle; half the difference is the step. That is why the split always exists, and why there is only one (see *Sheets*).

:::skeleton Worked example: the split (3 marks)
*Express $A=\begin{bmatrix}4&9\\-1&3\end{bmatrix}$ as the sum of a symmetric and a skew-symmetric matrix.*

$A'=\begin{bmatrix}4&-1\\9&3\end{bmatrix}$ [½]

$P=\dfrac12(A+A')=\begin{bmatrix}4&4\\4&3\end{bmatrix}$. $P'=P$, so $P$ is symmetric [1]

$Q=\dfrac12(A-A')=\begin{bmatrix}0&5\\-5&0\end{bmatrix}$. $Q'=-Q$, so $Q$ is skew-symmetric [1]

$P+Q=\begin{bmatrix}4&9\\-1&3\end{bmatrix}=A$ [½]
:::

:::tip Show the checks
The lines "$P'=P$", "$Q'=-Q$" and "$P+Q=A$" carry marks. A fast test of $Q$: its diagonal must be all zeros.
:::

```ng-derive
id: derive-symmetric-skew-sum
title: Symmetric + skew-symmetric
prompt: Prove that every square matrix $A$ is the sum of a symmetric and a skew-symmetric matrix. Then split $A=\begin{bmatrix}2&8\\-4&1\end{bmatrix}$.
time: 6
check: $P=\dfrac12(A+A')$ gives $P'=\dfrac12(A'+A)=P$, so $P$ is symmetric | 1
check: $Q=\dfrac12(A-A')$ gives $Q'=\dfrac12(A'-A)=-Q$, so $Q$ is skew-symmetric | 1
check: $P+Q=A$ | 0.5
check: $P=\begin{bmatrix}2&2\\2&1\end{bmatrix}$ and $Q=\begin{bmatrix}0&6\\-6&0\end{bmatrix}$ | 0.5
```

```ng-graph
id: graph-row-a-column
title: The skew part disappears
x: x | -4 | 4
y: value | -10 | 20
curve: row × A × column | a+(b+c)*x+d*x^2
slider: a | $a$ | -6 | 6 | 1 | -3
slider: b | $b$ | -4 | 4 | 1 | 3
slider: c | $c$ | -4 | 4 | 1 | -1
slider: d | $d$ | 1 | 3 | 1 | 1
preset: b = 3, c = −1 | a=-3, b=3, c=-1, d=1
preset: b = 1, c = 1 | a=-3, b=1, c=1, d=1
note: The curve is $\begin{bmatrix}1&x\end{bmatrix}\begin{bmatrix}a&b\\c&d\end{bmatrix}\begin{bmatrix}1\\x\end{bmatrix}$. Raise $b$ by 1 and lower $c$ by 1: it does not move. Only the middle of $b$ and $c$ matters, which is the symmetric part.
```

```ng-video
id: video-symmetric-sum
title: Expressing as a sum of symmetric and skew symmetric matrix| Matrices | Grade 12 | Math |Khan Academy
youtube: https://www.youtube.com/watch?v=MGJTiljFtiw
channel: Khan Academy India - English
note: Pause once $A'$ is written and finish both parts yourself. Then check your $Q$: zeros on the diagonal?
```

```ng-fill
id: fill-split-symmetric-skew
title: Split $A=\begin{bmatrix}1&4\\-2&5\end{bmatrix}$ into $P+Q$
cols: Entry | Symmetric part $P$ | Skew part $Q$
row: row 1, column 1 | [[1]] | [[0]]
row: row 1, column 2 | [[1]] | [[3]]
row: row 2, column 1 | [[1]] | [[−3]]
row: row 2, column 2 | [[5]] | [[0]]
```

**In one breath:** Middle of each mirror pair: symmetric part. Step from the middle: skew part. Prove both and add them back.

## Proofs with the transpose

*NCERT Example 24 · Exercise 3.3, Q 11 · Miscellaneous, Q 1, 2*

Every such proof has three moves. Take the transpose of the whole expression. Reverse the products. Then use what you were given ($A'=A$, or $A'=-A$).

For instance, let $A$ and $B$ be symmetric. When is $AB$ symmetric? Its transpose is $B'A'$, which is $BA$. So $AB$ is symmetric [[if and only if|if-and-only-if]] the two letters commute.

"If and only if" asks for both directions. *If* $AB=BA$, then $(AB)'=AB$. *Only if*: when $(AB)'=AB$, the same line gives $BA=AB$.

```ng-fill
id: fill-transpose-proofs
title: $A$, $B$ symmetric; $K$ skew-symmetric. What is each one?
cols: Expression | Kind
row: $AB+BA$ | [[symmetric]]
row: $AB-BA$ | [[skew-symmetric]]
row: $K^2$ | [[symmetric: $(-K)(-K)=K^2$]]
row: $B'KB$ | [[skew-symmetric]]
```

**In one breath:** Transpose, reverse, substitute. End with a sentence that names what you have shown.

## The inverse undoes

*NCERT 3.7 · Theorems 3, 4 · Exercise 3.4*

A quarter turn left is undone by a quarter turn right. If a square matrix $B$ satisfies $AB=BA=I$, it undoes $A$. We call it the **inverse** $A^{-1}$, and $A$ is **[[invertible|invertible-matrix]]**.

$$\begin{bmatrix}5&2\\2&1\end{bmatrix}\begin{bmatrix}1&-2\\-2&5\end{bmatrix}=\begin{bmatrix}1&0\\0&1\end{bmatrix}$$

So each of these is the inverse of the other. Only a square matrix can have one, and it has at most one. Some square matrices have none: $\begin{bmatrix}1&2\\2&4\end{bmatrix}$ sends $\begin{bmatrix}2\\-1\end{bmatrix}$ to $\begin{bmatrix}0\\0\end{bmatrix}$, and nothing can bring it back.

To undo two steps, undo the last one first.

<figure class="fig" id="ch03-undo">
<svg viewBox="0 0 332 132" role="img" aria-label="v goes to Bv and then ABv; the way back is A inverse first, then B inverse" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="36" cy="64" r="24" stroke-width="1.6"/><text x="36" y="69" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">v</text><circle cx="166" cy="64" r="24" stroke-width="1.6"/><text x="166" y="69" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">Bv</text><circle cx="296" cy="64" r="24" stroke-width="1.6"/><text x="296" y="69" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">ABv</text><path d="M54,44Q101,10 146,43M136,41L146,43L143,33" class="u" stroke-width="2"/><path d="M184,44Q231,10 276,43M266,41L276,43L273,33" class="u" stroke-width="2"/><path d="M276,85Q231,118 186,85M196,87L186,85L189,95" stroke="#E0B400" stroke-width="3"/><path d="M146,85Q101,118 56,85M66,87L56,85L59,95" stroke="#E0B400" stroke-width="3"/><text x="101" y="18" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">B: socks on</text><text x="231" y="18" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">A: shoes on</text><text x="231" y="124" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">A⁻¹: shoes off</text><text x="101" y="124" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">B⁻¹: socks off</text></svg>
<figcaption>AB means B first, then A. On the way back A is undone first.</figcaption>
</figure>

:::formula Inverse rules
$(AB)^{-1}=B^{-1}A^{-1}$<br>
$(A')^{-1}=(A^{-1})'$<br>
$(A^{-1})^{-1}=A$
:::

```ng-fill
id: fill-is-it-inverse
title: Find the undoing step
cols: Matrix | Inverse
row: turn by $\theta$ | [[turn by $-\theta$, its transpose]]
row: flip $\begin{bmatrix}1&0\\0&-1\end{bmatrix}$ | [[itself]]
row: $\begin{bmatrix}2&0\\0&5\end{bmatrix}$ | [[$\begin{bmatrix}\frac12&0\\0&\frac15\end{bmatrix}$]]
row: $\begin{bmatrix}1&3\\0&1\end{bmatrix}$ | [[$\begin{bmatrix}1&-3\\0&1\end{bmatrix}$]]
```

**In one breath:** $AA^{-1}=A^{-1}A=I$. The inverse is unique, exists only for some square matrices, and reverses products.

## The inverse hidden in an equation

*Builds on Miscellaneous, Q 5*

The general method for $A^{-1}$ is in the next chapter. But an equation in $A$ often hands it to you.

:::skeleton Worked example: hence find the inverse (3 marks)
*If $A=\begin{bmatrix}2&5\\1&4\end{bmatrix}$, show that $A^2-6A+3I=O$. Hence find $A^{-1}$.*

$A^2=\begin{bmatrix}4+5&10+20\\2+4&5+16\end{bmatrix}=\begin{bmatrix}9&30\\6&21\end{bmatrix}$ [1]

$A^2-6A+3I=$<br>
$\begin{bmatrix}9&30\\6&21\end{bmatrix}-\begin{bmatrix}12&30\\6&24\end{bmatrix}+\begin{bmatrix}3&0\\0&3\end{bmatrix}=O$ [1]

Take $A$ out: $A(6I-A)=3I$, so $A\cdot\dfrac13(6I-A)=I$ and<br>
$A^{-1}=\dfrac13(6I-A)=\boxed{\dfrac13\begin{bmatrix}4&-5\\-1&2\end{bmatrix}}$ [1]
:::

Taking $A$ out as a factor *shows* that the inverse exists. If you multiply by $A^{-1}$ instead, first say why it exists: $|A|=3\ne0$ (next chapter).

```ng-explain
id: explain-inverse-from-equation
prompt: In three lines, explain how $A^2-5A+7I=O$ gives you $A^{-1}$ without finding any determinant.
lines: 3
```

Finding an inverse by elementary row or column operations is not in the 2026–27 syllabus.

**In one breath:** Put $I$ alone on one side, take out $A$; the other factor is $A^{-1}$.

## Powers with a pattern

*NCERT Example 23 · Exercise 3.2, Q 13, 18*

What is $A^{50}$? Nobody multiplies fifty times. Ask what $A$ *does*. Take

$$A=\begin{bmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{bmatrix}$$

It turns every arrow through $\theta$. Do it $n$ times and you have turned through $n\theta$.

<figure class="fig" id="ch03-powers">
<svg viewBox="0 0 250 176" role="img" aria-label="An arrow v turned by theta again and again: Av, A squared v, A cubed v" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20,150L230,150" stroke-width="0.8" stroke-opacity="0.6"/><path d="M60,170L60,6" stroke-width="0.8" stroke-opacity="0.6"/><path d="M60.0,150.0L177.4,137.7M168.9,134.6L177.4,137.7L169.7,142.4" class="u" stroke-width="2"/><text x="193.266" y="141.307" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">v</text><path d="M113.4,141.7A54,54 0 0 0 107.6,124.5"/><text x="127.331" y="132.471" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">θ</text><path d="M60.0,150.0L161.1,89.2M152.2,90.0L161.1,89.2L156.2,96.8" class="u" stroke-width="2"/><text x="174.86" y="87.53" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">Av</text><path d="M104.8,119.9A54,54 0 0 0 92.4,106.8"/><text x="111.502" y="106.127" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">θ</text><path d="M60.0,150.0L126.0,52.2M118.2,56.7L126.0,52.2L124.7,61.1" class="u" stroke-width="2"/><text x="134.932" y="46.3961" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">A²v</text><path d="M87.9,103.8A54,54 0 0 0 71.1,97.2"/><text x="86.0216" y="88.9404" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">θ</text><path d="M60.0,150.0L78.5,33.5M73.3,40.8L78.5,33.5L81.1,42.1" stroke="#E0B400" stroke-width="2.6"/><text x="80.9622" y="25.6128" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">A³v</text></svg>
<figcaption>Each multiplication by A adds one more θ.</figcaption>
</figure>

$$A^n=\begin{bmatrix}\cos{n\theta}&-\sin{n\theta}\\\sin{n\theta}&\cos{n\theta}\end{bmatrix}$$

The picture tells you the answer; [[mathematical induction|mathematical-induction]] proves it. The step from $k$ to $k+1$ is $A^{k+1}=A^kA$, and its first entry is

$$\cos k\theta\cos\theta-\sin k\theta\sin\theta=\cos(k+1)\theta$$

Other powers go in cycles. If $A^2=I$, the powers alternate $A,I,A,I$. If $A^2=A$, every power is $A$.

```ng-derive
id: derive-power-pattern
title: Prove a power pattern
prompt: If $A=\begin{bmatrix}1&3\\0&1\end{bmatrix}$, prove by induction that $A^n=\begin{bmatrix}1&3n\\0&1\end{bmatrix}$ for every natural number $n$.
time: 5
check: For $n=1$ the formula gives $A$, so it is true | 0.5
check: Assume $A^k=\begin{bmatrix}1&3k\\0&1\end{bmatrix}$ | 0.5
check: $A^{k+1}=A^kA=\begin{bmatrix}1&3+3k\\0&1\end{bmatrix}=\begin{bmatrix}1&3(k+1)\\0&1\end{bmatrix}$ | 1.5
check: True for $k+1$, hence for all $n$ by induction | 0.5
```

```ng-fill
id: fill-power-cycles
title: Big powers, small work
cols: Matrix | Power
row: quarter turn $\begin{bmatrix}0&-1\\1&0\end{bmatrix}$ | [[$A^4=I$, so $A^{50}=A^2=-I$]]
row: $\begin{bmatrix}0&1\\1&0\end{bmatrix}$ | [[$A^2=I$, so $A^{50}=I$]]
row: $\begin{bmatrix}2&0\\0&-1\end{bmatrix}$ | [[$A^5=\begin{bmatrix}32&0\\0&-1\end{bmatrix}$]]
```

**In one breath:** Work out $A^2$ and $A^3$, guess the pattern, prove it by induction, or find the cycle.
