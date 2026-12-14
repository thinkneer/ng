## Derivation sheet: (a + b)³ and (a − b)³

*About 10 lines · 6 minutes · the expansion every Class 9 paper uses for cubes of numbers and for factorising.*

**To prove:** $(a+b)^3=a^3+3a^2b+3ab^2+b^3$, and from it $(a-b)^3=a^3-3a^2b+3ab^2-b^3$.

<figure class="fig">
<svg viewBox="0 0 250 200" role="img" aria-label="A cube of edge a plus b with cut lines at a on every edge" fill="none" stroke="currentColor" stroke-width="1.5">
<path d="M30,60 H150 V180 H30 Z" class="u" stroke-width="2"/>
<path d="M30,60 L72,18 H192 L150,60 M192,18 V138 L150,180" class="u" stroke-width="2"/>
<path d="M107,60 V180 M30,103 H150 M107,60 L149,18 M57,33 H177 M150,103 L192,61 M177,33 V153"/>
<g fill="currentColor" stroke="none" font-size="12" text-anchor="middle">
<text x="68" y="196">a</text><text x="128" y="196">b</text><text x="18" y="84">b</text><text x="18" y="146">a</text>
<text x="68" y="146">a³</text><text x="215" y="110">edge a + b</text>
</g>
</svg>
<figcaption>Volume of the cube = sum of its eight blocks: a³, b³, three a²b and three ab².</figcaption>
</figure>

1. **Write the cube as a product.**
$$(a+b)^3=(a+b)(a+b)^2$$
2. **Use the square identity.**
$$=(a+b)(a^2+2ab+b^2)$$
3. **Distribute $a$, then $b$.**
$$=a^3+2a^2b+ab^2$$
$$\quad+a^2b+2ab^2+b^3$$
4. **Collect like terms.**
$$\boxed{(a+b)^3=a^3+3a^2b+3ab^2+b^3}$$
5. **Replace $b$ by $-b$.** $(-b)^2=b^2$ but $(-b)^3=-b^3$:
$$\boxed{(a-b)^3=a^3-3a^2b+3ab^2-b^3}$$
6. **The short form.** Take $3ab$ common from the middle terms: $(a+b)^3=a^3+b^3+3ab(a+b)$.

**Marks examiners look for:** $(a+b)^3$ written as $(a+b)(a+b)^2$; all six products shown before collecting; the $3a^2b$ and $3ab^2$ collected correctly; the sign rule $(-b)^3=-b^3$ stated for the second identity.

## Famous problem: Ramanujan's taxi number

When G. H. Hardy told Srinivasa Ramanujan that his taxi's number, 1729, seemed dull, Ramanujan answered at once that it is the smallest number that is a sum of two cubes in two different ways. **Find the two ways, and use the sum-of-cubes identity to factorise 1729 from each.**

**Try it on paper first:** list the cubes up to $12^3$. Which pairs add to 1729?

<details><summary>Our worked solution</summary>

**The cubes:** 1, 8, 27, 64, 125, 216, 343, 512, 729, 1000, 1331, 1728.

**The two ways.**
$$1^3+12^3=1+1728=1729$$
$$9^3+10^3=729+1000=1729$$

**Factorise with** $x^3+y^3=(x+y)(x^2-xy+y^2)$:
$$1^3+12^3=13\times(1-12+144)=13\times133$$
$$9^3+10^3=19\times(81-90+100)=19\times91$$

**They agree:** $133=7\times19$ and $91=7\times13$, so both give
$$\boxed{1729=7\times13\times19}$$

**What it teaches:** the identity tells you that $x+y$ always divides $x^3+y^3$. That is why 13 and 19, the two sums, are both factors of 1729. The number was known to Frénicle de Bessy in 1657; Ramanujan's instant reply made it famous.
</details>

## Famous problem: Every odd number is a difference of two squares

$9=5^2-4^2$, $15=8^2-7^2$, $21=11^2-10^2$. **Does every odd number work, and how do you find the two squares at once?**

**Try it on paper first:** write $(n+1)^2-n^2$ with the identity $a^2-b^2=(a+b)(a-b)$.

<details><summary>Our worked solution</summary>

**The identity.**
$$(n+1)^2-n^2=(n+1+n)(n+1-n)$$
$$=2n+1$$

**So** every odd number $2n+1$ is $(n+1)^2-n^2$: take the two numbers either side of half of it. For 99: half is 49.5, so $99=50^2-49^2=2500-2401$.

**Even numbers?** $(a+b)(a-b)$ with $a+b$ and $a-b$ both even or both odd. A multiple of 4 works ($12=4^2-2^2$), but a number like 6 or 10 (even, not a multiple of 4) is never a difference of two whole-number squares.

**What it teaches:** an identity read backwards answers a question about all numbers at once, which no amount of trying can do.
</details>
