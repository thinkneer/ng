# Ch 4 · Exploring Algebraic Identities

Some statements in algebra are true only for one or two special numbers: $x+4=11$ needs $x=7$. Others are true for **every** number you put in, like $(a+b)^2=a^2+2ab+b^2$. Those are **[[identities|identity]]**, and they are the most useful tools in the subject. They let you square 52 in your head, break a long [[algebraic expression]] into a product of short ones, and cancel a fraction full of letters. This chapter gives every identity a **picture** first (a square cut into pieces, tiles on a table, a cube cut into blocks), checks it with numbers, and only then proves it with the [[distributive law]]. One question runs through it all: **what shape is this expression hiding?**

:::tip You need from earlier
- **Expressions and terms** (Class 7–8, ch-02): [[terms|term]], [[coefficients|coefficient]], the [[constant]] term; adding like terms.
- **The distributive law** (Class 7–8): $p(q+r)=pq+pr$, and so $(a+b)(c+d)=ac+ad+bc+bd$.
- **Area and volume** (Class 6–8): area of a rectangle $=lb$, volume of a cuboid $=lbh$.
- **Squares and cubes of numbers** (Class 8): $13^2=169$, $5^3=125$, $(-2)^3=-8$.
:::

**Where this goes next:** Class 10 Chapter 2, *Polynomials* (zeroes and factors) and Chapter 4, *Quadratic Equations* (solving by factorising); in this book, Chapter 8 (sequences) and Chapter 13 (lines).

## A pattern that always gives 2

Take three [[consecutive]] square numbers, say 36, 49 and 64. Add the smallest and the largest: $36+64=100$. Take away twice the middle one: $100-98=2$. Try 81, 100, 121: $81+121=202$, and $202-200=2$. Try 1, 4, 9: $10-8=2$. However far along you go, the answer is 2. Checking a hundred cases makes you confident, but it does not **prove** anything: case 101 could break. Algebra can prove it for every case at once, and by the end of the next two sections you will see exactly why it is always 2.

<aside class="discovery"><span class="discovery__kicker">Discovery · Alexandria, c. 300 BCE</span><b class="discovery__title">Identities drawn, not written</b><p>Greek geometers had no letters for unknown numbers. In Book II of the <i>Elements</i>, Euclid proves facts that we now write as identities by cutting a square or a rectangle into pieces and comparing areas. His fourth proposition is a square on a line cut in two: two smaller squares and two equal rectangles.</p><p class="discovery__why"><b>Why it matters here:</b> every identity in this chapter has a picture behind it, and the picture is often the easiest way to remember it.</p></aside>

```ng-fill
id: consecutive-check
title: Three consecutive squares
cols: Squares | smallest + largest − 2 × middle
row: 4, 9, 16 | [[$20-18=2$]]
row: 25, 36, 49 | [[$74-72=2$]]
row: 144, 169, 196 | [[$340-338=2$]]
```

**In one breath:** For any three consecutive squares, smallest + largest − 2 × middle is always 2. Testing cases builds belief; only algebra proves it for all of them.

## Identity or equation?

Both are statements with an equals sign. The difference is **how many values make them true**.

- An **[[equation]]** is true only for some values. $x^2+1=50$ holds for $x=7$ and $x=-7$ and for nothing else.
- An **identity** is true for **every** value of its letters. $(x+3)(x-3)=x^2-9$ holds for $x=0, 1, -5, \tfrac12$, for every number at all.

To show a statement is **not** an identity, one counter-example is enough. Is $(x+3)^2=x^2+9$ an identity? Try $x=1$: the left side is $16$, the right side is $10$. Not equal, so it is not an identity (it is an equation, true only at $x=0$).

To show a statement **is** an identity, checking numbers is not enough; you need an argument that works for all values, usually the distributive law. Still, numbers are a good test. For $(a+b)^2=a^2+2ab+b^2$ with $a=-4$, $b=1$: left $(-3)^2=9$, right $16-8+1=9$. With $a=\tfrac12$, $b=-\tfrac13$: left $\left(\tfrac16\right)^2=\tfrac1{36}$, right $\tfrac14-\tfrac13+\tfrac19=\tfrac{9-12+4}{36}=\tfrac1{36}$. It survives negatives and fractions too.

:::tip One case can only break, never prove
A single value where both sides differ **disproves** an identity. Ten values where they agree prove nothing; you still need algebra.
:::

```ng-fill
id: identity-or-equation
title: Identity or equation?
cols: Statement | Which, and why
row: $2x+5=13$ | [[equation: only $x=4$]]
row: $3(x+2)=3x+6$ | [[identity: distributive law]]
row: $(x+1)^2=x^2+1$ | [[equation: fails at $x=1$ ($4\neq2$)]]
row: $x(x-4)=x^2-4x$ | [[identity]]
```

**In one breath:** An equation is true for some values; an identity is true for all values. One counter-example disproves an identity; proving one needs algebra, not just numbers.

## (a + b)²: a square cut into four pieces

Join a stick of length $a$ to a stick of length $b$, and build a square on the whole length $a+b$. Cut it along the join in both directions and you get four pieces.

```ng-figure
id: square-a-plus-b
title: The square on a + b
svg:
<svg viewBox="0 0 280 225" role="img" aria-label="A square of side a plus b cut into a square a squared, a square b squared and two rectangles a b" fill="none" stroke="currentColor" stroke-width="1.5">
<rect x="160" y="30" width="60" height="100" fill="#E0B400" fill-opacity="0.22" stroke="none"/>
<rect x="60" y="130" width="100" height="60" fill="#E0B400" fill-opacity="0.22" stroke="none"/>
<rect x="60" y="30" width="160" height="160" class="u" stroke-width="2.5"/>
<path d="M160,30 V190 M60,130 H220" stroke-width="1.5"/>
<g fill="currentColor" stroke="none" font-size="13" text-anchor="middle">
<text x="110" y="22">a</text><text x="190" y="22">b</text>
<text x="44" y="84">a</text><text x="44" y="164">b</text>
<text x="110" y="85" font-size="15">a²</text><text x="190" y="85">ab</text>
<text x="110" y="165">ab</text><text x="190" y="165">b²</text>
<text x="140" y="212">side a + b</text>
</g>
</svg>
caption: Area of the whole square, (a + b)², equals a² + ab + ab + b².
part: 80, 50 | The square a² | Side a, area a².
part: 190, 50 | Rectangle ab | a by b; there are two of these.
part: 80, 180 | The second rectangle ab | b by a: the same area ab.
part: 207, 182 | The square b² | Side b, area b².
```

The whole area is $(a+b)^2$; the pieces add to $a^2+ab+ab+b^2$. So

:::formula Square of a sum
$$(a+b)^2=a^2+2ab+b^2$$
Used for: expanding, quick squares, spotting perfect squares. The middle term is **twice** the product.
:::

The picture only works for lengths, which are positive. The distributive law works for every number:

$$(a+b)^2=(a+b)(a+b)$$
$$=a(a+b)+b(a+b)$$
$$=a^2+ab+ba+b^2=a^2+2ab+b^2$$

**Using it.** Each letter can stand for a whole term. In $(3p+2q)^2$, $a=3p$ and $b=2q$:

$$(3p)^2+2(3p)(2q)+(2q)^2$$
$$=9p^2+12pq+4q^2$$

And for numbers: $52^2=(50+2)^2=2500+200+4=2704$.

```ng-mnemonic
id: first-last-double
title: Squaring a binomial
trick: **First squared, last squared, double the product in the middle.**
meaning: $(a+b)^2$: $a^2$ first, $b^2$ last, $2ab$ in between.
meaning: The sign of the middle term follows the sign between $a$ and $b$.
prompt: What are the three terms of the square of a binomial?
```

:::tip (a + b)² is not a² + b²
$(6+5)^2=121$ but $6^2+5^2=61$. The missing $60$ is the two rectangles, $2ab$. Never drop the middle term.
:::

Which is bigger, $(a+b)^2$ or $a^2+b^2$? They differ by exactly $2ab$. If $a$ and $b$ have the **same sign**, $2ab>0$ and $(a+b)^2$ is bigger; if their signs **differ**, it is smaller ($a=6$, $b=-5$: $1$ against $61$); if either is $0$, they are equal. Drag the slider to watch the gap.

```ng-graph
id: gap-2ab
title: How far apart are (a + b)² and a² + b²?
x: b | -8 | 8
y: value | 0 | 200
curve: (a + b)² | (a + x)^2
curve: a² + b² | a^2 + x^2
slider: a | $a$ | 0 | 6 | 0.5 | 4
preset: a = 4 | a=4
preset: a = 0 | a=0
note: The two curves are always $2ab$ apart. Right of $b=0$ (same sign as $a$) the square of the sum is higher; left of it, lower; they meet where $b=0$, and coincide when $a=0$.
```

```ng-video
id: watch-square-of-sum
title: Introduction to special products of binomials | Algebra I | Khan Academy
youtube: https://www.youtube.com/watch?v=bFtjG45-Udk
channel: Khan Academy
note: Pause after the first example and draw the square of side $x+9$ cut into four pieces. Label each piece's area, then add them to get the expansion.
```

```ng-numerical
id: square-above-round
title: Square a number just above a round one
question: Find {{N}}² by writing it as $({{10*t}}+{{u}})^2$.
var: t | 2 | 9 | 1
var: u | 1 | 4 | 1
let: N = 10*t + u
answer: N^2
dp: 0
tol: 0.1
step: $a={{10*t}}$, $b={{u}}$: $a^2={{100*t*t}}$, $2ab={{20*t*u}}$, $b^2={{u*u}}$
step: ${{N}}^2={{100*t*t}}+{{20*t*u}}+{{u*u}}=$ **{{N^2}}**
```

**In one breath:** A square of side $a+b$ splits into $a^2$, $b^2$ and two rectangles $ab$, so $(a+b)^2=a^2+2ab+b^2$ for all numbers. It is never $a^2+b^2$: the gap is $2ab$.

## (a − b)² and squares just below a round number

Put $-b$ in place of $b$ in the last identity: $(a-b)^2=a^2+2a(-b)+(-b)^2$, which gives

:::formula Square of a difference
$$(a-b)^2=a^2-2ab+b^2$$
Only the middle sign changes; $b^2$ stays **plus**.
:::

The picture: start with a square of side $a$ and cut a strip of width $b$ off the right and off the bottom. What is left in the corner is the square $(a-b)^2$.

```ng-figure
id: square-a-minus-b
title: Cutting (a − b)² out of a²
svg:
<svg viewBox="0 0 290 215" role="img" aria-label="A square of side a with a strip of width b removed on the right and at the bottom, leaving a square of side a minus b" fill="none" stroke="currentColor" stroke-width="1.5">
<rect x="160" y="30" width="50" height="150" fill="#E0B400" fill-opacity="0.22" stroke="none"/>
<rect x="60" y="130" width="100" height="50" fill="#E0B400" fill-opacity="0.12" stroke="none"/>
<rect x="60" y="30" width="150" height="150" stroke-width="2"/>
<rect x="60" y="30" width="100" height="100" class="u" stroke-width="2.5"/>
<path d="M160,130 V180 M60,130 H160" stroke-width="1.5" stroke-dasharray="4 3"/>
<g fill="currentColor" stroke="none" font-size="13" text-anchor="middle">
<text x="110" y="22">a − b</text><text x="185" y="22">b</text>
<text x="34" y="84">a − b</text><text x="46" y="160">b</text>
<text x="110" y="86" font-size="14">(a − b)²</text><text x="185" y="110">ab</text>
<text x="125" y="160">b(a − b)</text><text x="135" y="203">side a</text>
</g>
</svg>
caption: (a − b)² = a² − ab − b(a − b): the big square minus the tall strip and the short strip.
part: 80, 48 | The square (a − b)² | What is left in the corner.
part: 185, 60 | Tall strip ab | Width b, the full height a.
part: 75, 170 | Short strip b(a − b) | Width b, length a − b.
```

Area left $=a^2-ab-b(a-b)=a^2-ab-ab+b^2=a^2-2ab+b^2$. The same answer as the algebra.

**Squares just below a round number** come out fast: $49^2=(50-1)^2=2500-100+1=2401$, and $98^2=(100-2)^2=10000-400+4=9604$.

**The pattern that always gives 2, proved.** Call the three consecutive numbers $n-1$, $n$, $n+1$. Then

$$(n-1)^2+(n+1)^2$$
$$=(n^2-2n+1)+(n^2+2n+1)$$
$$=2n^2+2$$

Take away twice the middle square, $2n^2$, and $2$ is left, whatever $n$ is. The $-2n$ and $+2n$ cancel: that is the whole secret.

```ng-numerical
id: square-below-round
title: Square a number just below a round one
question: Find {{N}}² by writing it as $({{10*t}}-{{u}})^2$.
var: t | 3 | 9 | 1
var: u | 1 | 3 | 1
let: N = 10*t - u
answer: N^2
dp: 0
tol: 0.1
step: $a^2={{100*t*t}}$, $2ab={{20*t*u}}$, $b^2={{u*u}}$
step: ${{N}}^2={{100*t*t}}-{{20*t*u}}+{{u*u}}=$ **{{N^2}}**
```

**In one breath:** $(a-b)^2=a^2-2ab+b^2$: only the middle sign flips. It squares numbers just below a round one and proves the "always 2" pattern, because $-2n$ and $+2n$ cancel.

## Factorising with the square identities

Read an identity from right to left and it **factorises**. To [[factorise]] means to write an expression as a product. If you can see $a^2+2ab+b^2$ inside an expression, it is the [[perfect square]] $(a+b)^2$.

**The test.** Write the first and last terms as squares, $a^2$ and $b^2$. If the middle term is $\pm2ab$, you have a perfect square.

- $x^2+6x+9$: $x^2=(x)^2$, $9=3^2$, and $6x=2(x)(3)$. So $x^2+6x+9=(x+3)^2$.
- $49y^2+28y+4$: $(7y)^2$, $2^2$, and $2(7y)(2)=28y$. So it is $(7y+2)^2$.
- $16a^2-40ab+25b^2$: $(4a)^2$, $(5b)^2$, $2(4a)(5b)=40ab$ with a minus sign. So it is $(4a-5b)^2$.

**Take out a [[common factor]] first** when the numbers are not squares. In $18m^2+48mn+32n^2$, neither 18 nor 32 is a perfect square, but all three numbers are even:

$$18m^2+48mn+32n^2$$
$$=2(9m^2+24mn+16n^2)$$
$$=2(3m+4n)^2$$

:::tip Check the middle term every time
$x^2+5x+9$ has $x^2$ and $3^2$, but $2(x)(3)=6x$, not $5x$. It is **not** a perfect square. Test the middle term before you write a bracket squared.
:::

```ng-fill
id: perfect-square-check
title: Perfect square or not?
cols: Expression | Factorised
row: $x^2+10x+25$ | [[$(x+5)^2$]]
row: $9p^2-12p+4$ | [[$(3p-2)^2$]]
row: $4x^2+12xy+9y^2$ | [[$(2x+3y)^2$]]
row: $x^2+8x+25$ | [[not a perfect square ($2\cdot x\cdot5=10x$)]]
```

**In one breath:** Read $(a\pm b)^2=a^2\pm2ab+b^2$ backwards to factorise: find the square roots of the end terms and check that the middle term is twice their product. Take out a common factor first.

## (a + b + c)²: a square in nine pieces

What is the square of a sum of **three** terms? Treat $b+c$ as one block $d$:

$$(a+d)^2=a^2+2ad+d^2$$
$$=a^2+2a(b+c)+(b+c)^2$$
$$=a^2+2ab+2ac+b^2+2bc+c^2$$

:::formula Square of a trinomial
$$\begin{aligned}(a+b+c)^2&=a^2+b^2+c^2\\&\quad+2ab+2bc+2ca\end{aligned}$$
Every square once, every pair twice. Signs come with the letters.
:::

The picture is a square of side $a+b+c$ cut both ways into a $3\times3$ grid: three squares on the diagonal and three pairs of equal rectangles.

```ng-figure
id: square-abc
title: The square on a + b + c
svg:
<svg viewBox="0 0 260 230" role="img" aria-label="A square of side a plus b plus c cut into nine pieces: squares a squared, b squared, c squared on the diagonal and two each of ab, bc and ca" fill="none" stroke="currentColor" stroke-width="1.5">
<rect x="50" y="30" width="90" height="90" fill="#E0B400" fill-opacity="0.18" stroke="none"/>
<rect x="140" y="120" width="55" height="55" fill="#E0B400" fill-opacity="0.18" stroke="none"/>
<rect x="195" y="175" width="35" height="35" fill="#E0B400" fill-opacity="0.18" stroke="none"/>
<rect x="50" y="30" width="180" height="180" class="u" stroke-width="2.5"/>
<path d="M140,30 V210 M195,30 V210 M50,120 H230 M50,175 H230"/>
<g fill="currentColor" stroke="none" font-size="12" text-anchor="middle">
<text x="95" y="22">a</text><text x="167" y="22">b</text><text x="212" y="22">c</text>
<text x="38" y="80">a</text><text x="38" y="152">b</text><text x="38" y="197">c</text>
<text x="95" y="80" font-size="14">a²</text><text x="167" y="80">ab</text><text x="212" y="80">ca</text>
<text x="95" y="152">ab</text><text x="167" y="152">b²</text><text x="212" y="152">bc</text>
<text x="95" y="197">ca</text><text x="167" y="197">bc</text><text x="212" y="197">c²</text>
</g>
</svg>
caption: Three squares on the diagonal; ab, bc and ca each appear twice.
part: 66, 46 | Square a² | Top-left corner, side a.
part: 155, 45 | Rectangle ab | Its twin sits below a².
part: 182, 134 | Square b² | Centre of the grid, side b.
```

**For numbers:** $213^2=(200+10+3)^2$

$$=40000+100+9+4000+1200+60$$
$$=45369$$

**With minus signs,** carry each sign with its letter. For $(2x-3y+z)^2$ take $a=2x$, $b=-3y$, $c=z$:

$$4x^2+9y^2+z^2-12xy-6yz+4zx$$

The squares are all positive; a product term is negative when exactly one of its two letters is negative.

**Backwards:** $x^2+4y^2+9z^2+4xy+12yz+6zx$ has squares of $x$, $2y$, $3z$, and every pair term is twice a product, so it is $(x+2y+3z)^2$.

```ng-fill
id: trinomial-square-check
title: Nine pieces, six terms
cols: Expression | Expanded or factorised
row: $(p+q+r)^2$ | [[$p^2+q^2+r^2+2pq+2qr+2rp$]]
row: $(x+2y+1)^2$ | [[$x^2+4y^2+1+4xy+4y+2x$]]
row: $a^2+b^2+c^2-2ab+2bc-2ca$ | [[$(a-b-c)^2$ or $(-a+b+c)^2$]]
```

**In one breath:** $(a+b+c)^2=a^2+b^2+c^2+2ab+2bc+2ca$: every square once, every pair twice, signs carried with the letters. The picture is a $3\times3$ grid.

## Difference of squares and Śrīdhara's quick squares

Multiply a sum by the matching difference and the middle terms cancel:

$$(a+b)(a-b)=a^2-ab+ab-b^2$$

:::formula Difference of squares
$$a^2-b^2=(a+b)(a-b)$$
Two squares with a **minus** between them always factorise.
:::

This makes some products easy: $52\times48=(50+2)(50-2)=2500-4=2496$, and $103\times97=10000-9=9991$. It also factorises at once: $49a^2-64b^2=(7a+8b)(7a-8b)$.

Move $b^2$ to the other side and you get a rule for **squares**: $a^2=(a+b)(a-b)+b^2$. Choose $b$ so that $a+b$ or $a-b$ is a round number.

<aside class="discovery"><span class="discovery__kicker">Discovery · India, c. 750 CE (dates disputed)</span><b class="discovery__title">Śrīdharāchārya's shortcut for squares</b><p>The mathematician Śrīdharāchārya, author of the <i>Pāṭīgaṇita</i>, used this form of the identity to square numbers quickly. The textbook dates him to 750 CE; many historians place him nearer 900 CE. His work also gave a rule for solving quadratic equations.</p><p class="discovery__why"><b>Why it matters here:</b> an identity is a calculating machine. Pick the helper number $b$ well and a hard square becomes an easy product.</p></aside>

**Worked:** $47^2=(47+3)(47-3)+3^2=50\times44+9=2209$.

<figure class="fig" id="sridhara-picture">
<svg viewBox="0 0 320 160" role="img" aria-label="A rectangle a plus b by a minus b, plus a small square of side b, together make the same area as a square of side a" fill="none" stroke="currentColor" stroke-width="1.5">
<rect x="34" y="40" width="170" height="80" class="u" stroke-width="2"/>
<rect x="250" y="80" width="40" height="40" stroke="#E0B400" stroke-width="2"/>
<g fill="currentColor" stroke="none" font-size="12" text-anchor="middle">
<text x="119" y="85">(a + b)(a − b)</text><text x="119" y="140">a + b</text><text x="22" y="84" transform="rotate(-90 22 84)">a − b</text>
<text x="225" y="86" font-size="16">+</text><text x="270" y="105">b²</text><text x="270" y="140">b</text>
<text x="160" y="24">together: the area of a square of side a</text>
</g>
</svg>
<figcaption>Śrīdhara's form: a² = (a + b)(a − b) + b².</figcaption>
</figure>

**Squares ending in 5.** Take $a=10n+5$ and $b=5$: then $a+b=10(n+1)$ and $a-b=10n$, so

$$(10n+5)^2=100\,n(n+1)+25$$

Multiply the tens digit by the next number up, then write 25: $45^2$ is $4\times5=20$, then $25$: **2025**. $75^2$: $7\times8=56$, so **5625**.

```ng-mnemonic
id: ends-in-five
title: Squaring a number that ends in 5
trick: **Times the next one up, then stick on 25.**
meaning: $65^2$: $6\times7=42$, so $4225$. $105^2$: $10\times11=110$, so $11025$.
prompt: How do you square a number that ends in 5 in your head?
```

```ng-video
id: watch-difference-of-squares
title: Difference of squares intro | Mathematics II | High School Math | Khan Academy
youtube: https://www.youtube.com/watch?v=HLNSouzygw0
channel: Khan Academy
note: After watching, factorise three of your own on paper, such as $y^2-49$ and $144-t^2$, and multiply back to check. Then write why $a^2+b^2$ does not factorise this way.
```

```ng-numerical
id: square-ending-5
title: Square a number ending in 5
question: Find {{N}}² using $(10n+5)^2=100n(n+1)+25$.
var: n | 1 | 12 | 1
let: N = 10*n + 5
answer: 100*n*(n+1) + 25
dp: 0
tol: 0.1
step: $n={{n}}$, so $n(n+1)={{n}}\times{{n+1}}={{n*(n+1)}}$
step: ${{N}}^2=$ **{{100*n*(n+1)+25}}**
```

**In one breath:** $a^2-b^2=(a+b)(a-b)$ turns near-round products into easy ones and factorises any difference of two squares. Rearranged as $a^2=(a+b)(a-b)+b^2$, it is Śrīdhara's quick way to square.

## Algebra tiles: multiply by building a rectangle

**[[Algebra tiles|algebra-tile]]** turn a product into a floor plan. A big square tile has side $x$ (area $x^2$); a long tile is $x$ by 1 (area $x$); a small square is 1 by 1 (area 1). A rectangle with sides $x+2$ and $x+4$ is built from one $x^2$ tile, $2+4=6$ long tiles and $2\times4=8$ unit tiles.

```ng-figure
id: tiles-x2-x4
title: (x + 2)(x + 4) in tiles
svg:
<svg viewBox="0 0 270 195" role="img" aria-label="Algebra tiles: one x squared tile, four x tiles on the right, two x tiles below and eight unit tiles in the corner make a rectangle x plus 4 by x plus 2" fill="none" stroke="currentColor" stroke-width="1.5">
<rect x="150" y="130" width="88" height="44" fill="#E0B400" fill-opacity="0.3" stroke="none"/>
<rect x="60" y="40" width="90" height="90" class="u" stroke-width="2"/>
<path d="M150,40 H238 V130 H150 M172,40 V130 M194,40 V130 M216,40 V130" class="u"/>
<path d="M60,130 V174 H150 V130 M60,152 H150" class="u"/>
<path d="M150,130 V174 H238 V130 M172,130 V174 M194,130 V174 M216,130 V174 M150,152 H238"/>
<g fill="currentColor" stroke="none" font-size="12" text-anchor="middle">
<text x="105" y="30">x</text><text x="161" y="30">1</text><text x="183" y="30">1</text><text x="205" y="30">1</text><text x="227" y="30">1</text>
<text x="46" y="89">x</text><text x="48" y="145">1</text><text x="48" y="167">1</text>
<text x="105" y="90" font-size="15">x²</text>
</g>
</svg>
caption: One x² tile, 6 x-tiles (4 at the side, 2 below) and 8 unit tiles: x² + 6x + 8 = (x + 2)(x + 4).
part: 80, 60 | The x² tile | Side x by x.
part: 183, 78 | Four x-tiles at the side | Each x by 1: together 4x.
part: 105, 163 | Two x-tiles below | Each x by 1: together 2x.
part: 205, 141 | Eight unit tiles | A 2 by 4 block: the constant 8.
```

```ng-steps
id: build-tiles
title: Factorising x² + 6x + 8 with tiles
svg:
<svg viewBox="0 0 270 195" fill="none" stroke="currentColor" stroke-width="1.5">
<g data-step="1"><rect x="60" y="40" width="90" height="90" class="u" stroke-width="2"/></g>
<g data-step="2"><path d="M150,40 H238 V130 H150 M172,40 V130 M194,40 V130 M216,40 V130 M60,130 V174 H150 V130 M60,152 H150" class="u"/></g>
<g data-step="3"><rect x="150" y="130" width="88" height="44" fill="#E0B400" fill-opacity="0.3"/><path d="M172,130 V174 M194,130 V174 M216,130 V174 M150,152 H238"/></g>
<g data-step="1" fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="105" y="90" font-size="15">x²</text></g>
</svg>
step: **Lay down the $x^2$ tile.** Every rectangle for $x^2+\dots$ starts with it in a corner.
step: **Split the 6 x-tiles** between the side and the bottom so that the gap in the corner can hold exactly 8 unit tiles: 4 at the side and 2 below leave a 2 by 4 gap.
step: **Fill the corner** with the 8 unit tiles. The sides of the finished rectangle are $x+4$ and $x+2$, the factors.
```

```ng-draw
id: draw-tiles
title: Draw the tiles for x² + 6x + 8
svg: ref: notes#tiles-x2-x4
time: 4
```

The tiles show the rule for any two brackets of the form $x+a$ and $x+b$: the long tiles add, the unit tiles multiply.

:::formula Product of two linear factors
$$(x+a)(x+b)=x^2+(a+b)x+ab$$
More generally: $(px+a)(qx+b)=pqx^2+(pb+qa)x+ab$.
:::

**Worked:** $(2x+1)(x+3)$ needs two $x^2$ tiles: $2x^2+(2\cdot3+1\cdot1)x+3=2x^2+7x+3$.

```ng-fill
id: tiles-check
title: Count the tiles
cols: Rectangle | Area as an expression
row: $(x+1)(x+5)$ | [[$x^2+6x+5$]]
row: $(x+3)(x+3)$ | [[$x^2+6x+9$]]
row: $(2x+3)(x+4)$ | [[$2x^2+11x+12$]]
row: $(3x+1)(x+2)$ | [[$3x^2+7x+2$]]
```

**In one breath:** In tiles, $(x+a)(x+b)$ is one $x^2$ tile, $a+b$ long tiles and $ab$ unit tiles, so $(x+a)(x+b)=x^2+(a+b)x+ab$. Factorising means arranging the tiles into a rectangle.

## Splitting the middle term without tiles

To factorise $x^2+bx+c$, find two numbers whose **sum** is $b$ and whose **product** is $c$. That is the tile rule read backwards, and it is the main way to factorise a [[quadratic expression]].

- $x^2+9x+20$: product 20, sum 9 → **4 and 5**. So $(x+4)(x+5)$.
- $x^2-9x+14$: product $+14$, sum $-9$ → **−2 and −7**. So $(x-2)(x-7)$.
- $x^2+2x-15$: product $-15$, sum $+2$ → **5 and −3**. So $(x+5)(x-3)$.
- $x^2-x-30$: product $-30$, sum $-1$ → **−6 and 5**. So $(x-6)(x+5)$.

List the factor pairs of $c$ and stop at the pair with the right sum: for 20 they are $1\times20$, $2\times10$, $4\times5$.

```ng-mnemonic
id: sign-of-split
title: Signs of the two numbers
trick: **Last term plus: same signs, borrowed from the middle. Last term minus: opposite signs, and the bigger one takes the middle's sign.**
meaning: $x^2-9x+14$: $+14$, so both negative ($-2$, $-7$).
meaning: $x^2+2x-15$: $-15$, so opposite signs, bigger one positive ($+5$, $-3$).
prompt: If the constant term is negative, what signs do the two split numbers have?
```

**When $x^2$ has a coefficient,** $ax^2+bx+c$: find two numbers with product $a\times c$ and sum $b$, split the middle term, and group in pairs.

:::skeleton Factorise 6x² + 11x + 3 (3 marks)
Product $6\times3=18$, sum $11$, so the two numbers are $9$ and $2$ [1] → split: $6x^2+9x+2x+3$ $=3x(2x+3)+1(2x+3)$ [1] → $\boxed{(2x+3)(3x+1)}$, checked by multiplying back [1].
:::

:::tip Multiply back to check
Factors are easy to check and easy to get wrong. Expand your answer in your head: if the middle term is wrong, swap a sign or the pair.
:::

```ng-fill
id: split-check
title: Sum and product
cols: Expression | Two numbers | Factors
row: $x^2+8x+15$ | [[3, 5]] | [[$(x+3)(x+5)$]]
row: $x^2-10x+21$ | [[−3, −7]] | [[$(x-3)(x-7)$]]
row: $x^2-2x-24$ | [[−6, 4]] | [[$(x-6)(x+4)$]]
row: $2x^2+7x+3$ | [[6, 1]] | [[$(2x+1)(x+3)$]]
```

**In one breath:** For $x^2+bx+c$ find two numbers with sum $b$ and product $c$; for $ax^2+bx+c$ use product $ac$, split the middle term and group. The sign of $c$ tells you the signs; always multiply back.

## (a + b)³: a cube cut into eight blocks

Multiply $(a+b)^2$ by one more $(a+b)$:

$$(a+b)^3=(a+b)(a^2+2ab+b^2)$$
$$=a^3+2a^2b+ab^2+a^2b+2ab^2+b^3$$
$$=a^3+3a^2b+3ab^2+b^3$$

:::formula Cube of a sum and of a difference
$$(a+b)^3=a^3+3a^2b+3ab^2+b^3$$
$$(a-b)^3=a^3-3a^2b+3ab^2-b^3$$
Also written $(a+b)^3=a^3+b^3+3ab(a+b)$.
:::

The picture is a [[cube]] of edge $a+b$, cut at $a$ along all three edges. It falls into eight blocks: one cube $a^3$, one cube $b^3$, three [[cuboids|cuboid]] $a\times a\times b$ and three cuboids $a\times b\times b$.

<figure class="fig" id="cube-a-plus-b">
<svg viewBox="0 0 330 240" role="img" aria-label="A cube of edge a plus b cut at a along every edge into eight blocks" fill="none" stroke="currentColor" stroke-width="1.5">
<path d="M40,70 H180 V210 H40 Z" class="u" stroke-width="2"/>
<path d="M40,70 L89.5,20.5 H229.5 L180,70 M229.5,20.5 V160.5 L180,210" class="u" stroke-width="2"/>
<path d="M130,70 V210 M40,120 H180"/>
<path d="M130,70 L179.5,20.5 M71.8,38.2 H211.8"/>
<path d="M180,120 L229.5,70.5 M211.8,38.2 V178.2"/>
<rect x="40" y="120" width="90" height="90" fill="#E0B400" fill-opacity="0.2" stroke="none"/>
<g fill="currentColor" stroke="none" font-size="12" text-anchor="middle">
<text x="85" y="228">a</text><text x="155" y="228">b</text>
<text x="28" y="99">b</text><text x="28" y="169">a</text>
<text x="202" y="206">a</text><text x="228" y="180">b</text>
<text x="85" y="170">a³</text>
</g>
<g fill="currentColor" stroke="none" font-size="12">
<text x="250" y="90">a³ × 1</text><text x="250" y="112">a²b × 3</text><text x="250" y="134">ab² × 3</text><text x="250" y="156">b³ × 1</text>
</g>
</svg>
<figcaption>A cube of edge a + b, cut at a along each edge: 1 + 3 + 3 + 1 = 8 blocks. The b³ cube is hidden at the back, top right.</figcaption>
</figure>

```ng-mnemonic
id: one-three-three-one
title: The coefficients of a cube
trick: **1, 3, 3, 1: a's power falls, b's power climbs.**
meaning: $a^3$, $a^2b$, $ab^2$, $b^3$ with $1, 3, 3, 1$ in front.
meaning: For $(a-b)^3$ the signs alternate $+,-,+,-$.
prompt: What are the coefficients in the expansion of (a + b)³?
```

**Using it.** $103^3=(100+3)^3=1\,000\,000+90\,000+2700+27=1\,092\,727$. And $99^3=(100-1)^3=1\,000\,000-30\,000+300-1=970\,299$.

**Backwards.** A box of volume $8a^3+36a^2b+54ab^2+27b^3$ is a cube: $8a^3=(2a)^3$, $27b^3=(3b)^3$, and $3(2a)^2(3b)=36a^2b$, $3(2a)(3b)^2=54ab^2$. So its edge is $2a+3b$. Likewise $27p^3-54p^2q+36pq^2-8q^3=(3p-2q)^3$.

```ng-numerical
id: cube-near-hundred
title: Cube a number just above 100
question: Find {{N}}³ using $(100+b)^3$ with $b={{u}}$.
var: u | 1 | 9 | 1
let: N = 100 + u
answer: N^3
dp: 0
tol: 0.01
step: $a^3=1\,000\,000$, $3a^2b={{30000*u}}$, $3ab^2={{300*u*u}}$, $b^3={{u^3}}$
step: Add: ${{N}}^3=$ **{{N^3}}**
```

**In one breath:** $(a+b)^3=a^3+3a^2b+3ab^2+b^3$, the eight blocks of a cube of edge $a+b$; for $(a-b)^3$ the signs alternate. The coefficients are 1, 3, 3, 1.

## Sum and difference of two cubes

Multiply out $(x-y)(x^2+xy+y^2)$:

$$x^3+x^2y+xy^2-x^2y-xy^2-y^3=x^3-y^3$$

Everything in the middle cancels. The same happens with $(x+y)(x^2-xy+y^2)$.

:::formula Sum and difference of cubes
$$x^3-y^3=(x-y)(x^2+xy+y^2)$$
$$x^3+y^3=(x+y)(x^2-xy+y^2)$$
The long bracket is **not** a perfect square: its middle term is $\pm xy$, not $\pm2xy$.
:::

Check with numbers: $5^3-2^3=117$, and $(5-2)(25+10+4)=3\times39=117$ ✓.

```ng-mnemonic
id: soap
title: Signs in a sum or difference of cubes
trick: **SOAP: Same, Opposite, Always Positive.**
meaning: The short bracket has the **same** sign as the question; the long bracket's middle has the **opposite** sign; its last term is **always positive**.
prompt: What do the letters SOAP stand for in factorising a sum or difference of cubes?
```

**Worked:** $27x^3-1=(3x)^3-1^3=(3x-1)(9x^2+3x+1)$, and $8p^3+125=(2p+5)(4p^2-10p+25)$.

**A pattern worth noticing:** $x-y$ is a factor of $x^2-y^2$ and of $x^3-y^3$. It is a factor of $x^4-y^4=(x^2-y^2)(x^2+y^2)$ too, and in fact of $x^n-y^n$ for every natural number $n$.

<aside class="discovery"><span class="discovery__kicker">Discovery · London, c. 1918</span><b class="discovery__title">The taxi number 1729</b><p>G. H. Hardy visited Srinivasa Ramanujan, who was ill, and remarked that his taxi's number, 1729, seemed a dull one. Ramanujan replied that it is the smallest number that can be written as a sum of two cubes in two different ways. Hardy told the story in his writings about Ramanujan.</p><p class="discovery__why"><b>Why it matters here:</b> $1^3+12^3$ and $9^3+10^3$ both give 1729; the sum-of-cubes identity factorises each as $13\times133$ and $19\times91$.</p></aside>

The number had in fact been found by the French mathematician Frénicle de Bessy in 1657; Ramanujan's quick reply made it famous. The Sheets page works through it.

```ng-fill
id: cubes-check
title: Sum or difference of cubes
cols: Expression | Factorised
row: $a^3-8$ | [[$(a-2)(a^2+2a+4)$]]
row: $64m^3+1$ | [[$(4m+1)(16m^2-4m+1)$]]
row: $x^3-27y^3$ | [[$(x-3y)(x^2+3xy+9y^2)$]]
```

**In one breath:** $x^3\mp y^3=(x\mp y)(x^2\pm xy+y^2)$: same sign, opposite sign, always positive. The long bracket never factorises further with these identities.

## x³ + y³ + z³ − 3xyz

One more product gives a powerful identity. Multiply $(x+y+z)$ by $(x^2+y^2+z^2-xy-yz-zx)$ term by term: nine products from $x$, nine from $y$, nine from $z$. All the mixed terms cancel in pairs, the three $-xyz$ add up, and what is left is

:::formula Three cubes
$$\begin{aligned}&x^3+y^3+z^3-3xyz\\&=(x+y+z)(x^2+y^2+z^2\\&\qquad-xy-yz-zx)\end{aligned}$$
Special case: if $x+y+z=0$, then $x^3+y^3+z^3=3xyz$.
:::

```ng-derive
id: derive-three-cubes
title: Prove the three-cubes identity
prompt: Multiply out $(x+y+z)(x^2+y^2+z^2-xy-yz-zx)$ and show it equals $x^3+y^3+z^3-3xyz$. Then deduce what $x^3+y^3+z^3$ is when $x+y+z=0$.
time: 8
check: Multiply each of $x$, $y$, $z$ into the long bracket (18 terms written) | 1
check: Show the pairs $x^2y$, $xy^2$, $y^2z$, $yz^2$, $z^2x$, $zx^2$ cancel | 1
check: Collect $-xyz$ three times to get $-3xyz$ | 1
check: Write the identity $x^3+y^3+z^3-3xyz=\dots$ | 1
check: With $x+y+z=0$ the right side is $0$, so $x^3+y^3+z^3=3xyz$ | 1
```

**The special case at work:** $(-12)^3+7^3+5^3$. Since $-12+7+5=0$, the answer is $3(-12)(7)(5)=-1260$. No cubing needed (check: $-1728+343+125=-1260$ ✓).

**Working with sums.** Three numbers have sum 11, sum of squares 53 and product 24. Their sum of cubes? First find $xy+yz+zx$ from $(x+y+z)^2$:

$$121=53+2(xy+yz+zx)$$
$$xy+yz+zx=34$$

Then the identity: $x^3+y^3+z^3-3(24)=11(53-34)=209$, so $x^3+y^3+z^3=281$. (The numbers are 1, 4, 6: $1+64+216=281$ ✓.)

```ng-numerical
id: cubes-sum-zero
title: Three cubes that add to 3xyz
question: Find $({{a}})^3+({{b}})^3+({{c}})^3$ without cubing each number.
var: a | 2 | 9 | 1
var: b | 2 | 9 | 1
let: c = -(a + b)
answer: 3*a*b*c
dp: 0
tol: 0.1
step: ${{a}}+{{b}}+({{c}})=0$, so the sum of cubes is $3xyz$.
step: $3\times{{a}}\times{{b}}\times({{c}})=$ **{{3*a*b*c}}**
```

**In one breath:** $x^3+y^3+z^3-3xyz=(x+y+z)(x^2+y^2+z^2-xy-yz-zx)$. When $x+y+z=0$ the sum of the cubes is $3xyz$; with a sum and a sum of squares, find $xy+yz+zx$ from $(x+y+z)^2$ first.

## Simplifying rational expressions

A **[[rational expression]]** is a fraction with expressions on top and bottom, such as $\dfrac{x^2-5x+6}{2x^2+4x-30}$. Simplify it exactly as you bring a number fraction to [[lowest terms]]: **factorise both, then cancel common factors.**

$$x^2-5x+6=(x-2)(x-3)$$
$$2x^2+4x-30=2(x+5)(x-3)$$

$$\frac{(x-2)(x-3)}{2(x+5)(x-3)}=\frac{x-2}{2(x+5)}$$

The cancelling is allowed only where $x-3\neq0$; the whole expression needs the denominator non-zero, so $x\neq3$ and $x\neq-5$.

:::tip Cancel factors, never terms
In $\dfrac{x^2+5}{x^2+3}$ you cannot "cancel the $x^2$": it is a term, not a factor. Only something multiplying the **whole** top and the **whole** bottom can be cancelled.
:::

```ng-fill
id: rational-check
title: Factorise, then cancel
cols: Expression | Simplest form
row: $\dfrac{x^2-9}{x^2+5x+6}$ | [[$\dfrac{x-3}{x+2}$]]
row: $\dfrac{x^2-x-12}{x^2-16}$ | [[$\dfrac{x+3}{x+4}$]]
row: $\dfrac{a^3-b^3}{a^2-b^2}$ | [[$\dfrac{a^2+ab+b^2}{a+b}$]]
```

**In one breath:** To simplify a rational expression, factorise the numerator and denominator with the identities and cancel common factors, stating that they are not zero. Cancel factors, never terms.

## Identities at work: tiles, pools and paths

**A rectangle from pieces.** A student has one $x$ by $x$ square, nine $x$ by 1 strips and twenty unit squares, and lays them into one rectangle. Total area $x^2+9x+20=(x+4)(x+5)$, so the sides are $x+4$ and $x+5$.

**A pool.** A rectangular pool is 3 m narrower than it is long and has area 108 m². With length $x$:

$$x(x-3)=108$$
$$x^2-3x-108=0$$
$$(x-12)(x+9)=0$$

So $x=12$ or $x=-9$. A length cannot be negative: the pool is **12 m by 9 m**. Old Indian builders would have measured it in *[[hastas|hasta]]*, a cubit of about 45 cm.

**A path round a lawn.** A square lawn of side $L$ has a path of width $s$ all round it, outside. The outer square has side $L+2s$, so the path's area is

$$(L+2s)^2-L^2=4Ls+4s^2$$

**A number and its [[reciprocal]].** If $x+\dfrac1x=\dfrac{17}4$, multiply by $4x$: $4x^2-17x+4=0$, so $(4x-1)(x-4)=0$ and $x=4$ or $\dfrac14$. Both work, as they should: each is the reciprocal of the other.

```ng-numerical
id: path-area
title: The path round a square lawn
question: A square lawn of side {{L}} m has a path {{s}} m wide all round it, outside. Find the area of the path.
var: L | 20 | 60 | 5
var: s | 1 | 4 | 0.5
answer: 4*L*s + 4*s^2
unit: m²
dp: 2
tol: 1
step: Outer side $={{L}}+2({{s}})={{L+2*s}}$ m
step: Area $={{L+2*s}}^2-{{L}}^2=$ **{{4*L*s+4*s^2:2}} m²**
```

**In one breath:** Word problems become identities: tile counts give an area to factorise, a rectangle's area gives a quadratic to factorise (reject negative lengths), and a path is a difference of two squares.

## Going further (enrichment, not assessed)

The book's starred questions are for curious readers, not for the exam. Try them on paper:

- **Divisible by 6:** $n^3-n=(n-1)n(n+1)$ is a product of three consecutive numbers; one of them is even and one is a multiple of 3, so $n^3-n$ is always a multiple of 6.
- **Two known factors:** if $x-3$ and $x-\tfrac13$ are both factors of $px^2+bx+r$, the product of the roots, $3\times\tfrac13=1$, equals $\tfrac rp$, so $p=r$.
- **A condition hides a zero:** if $x+y=-4$, then $x+y+4=0$, so $x^3+y^3+4^3=3\cdot x\cdot y\cdot4$, which gives $x^3+y^3-12xy+64=0$.
- **More factors:** $x-y$ divides $x^5-y^5$; the other factor is $x^4+x^3y+x^2y^2+xy^3+y^4$.

```ng-explain
id: why-identity-not-equation
prompt: In three lines, explain to a friend why $(a+b)^2=a^2+2ab+b^2$ is an identity but $(a+b)^2=a^2+b^2$ is not.
lines: 3
```

**In one breath:** Starred ideas (products of consecutive numbers, factors from roots, conditions that make $x+y+z=0$) show how far the identities reach; enjoy them, they are not for the exam.
