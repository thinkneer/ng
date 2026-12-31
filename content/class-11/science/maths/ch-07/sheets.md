# Ch 7 · Binomial Theorem — sheets

## Derivation sheet: The theorem by counting

*About 9 lines · 6 minutes · the shortest proof.*

**To prove:** ${(a+b)^n=\displaystyle\sum_{r=0}^{n}{}^{n}C_{r}\,a^{n-r}b^{r}}$ for ${n}$ = 1, 2, 3, …

<figure class="fig">
<svg viewBox="0 0 340 166" role="img" aria-label="Eight words of three letters sorted by the number of b" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="44" y="18" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">no b</text><rect x="11" y="28" width="22" height="22" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="11" y="28" width="22" height="22" rx="3"/><text x="22" y="44" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a</text><rect x="33" y="28" width="22" height="22" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="33" y="28" width="22" height="22" rx="3"/><text x="44" y="44" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a</text><rect x="55" y="28" width="22" height="22" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="55" y="28" width="22" height="22" rx="3"/><text x="66" y="44" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a</text><text x="44" y="134" font-size="20" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><text x="44" y="156" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">a³</text><text x="128" y="18" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">one b</text><rect x="95" y="28" width="22" height="22" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="95" y="28" width="22" height="22" rx="3"/><text x="106" y="44" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a</text><rect x="117" y="28" width="22" height="22" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="117" y="28" width="22" height="22" rx="3"/><text x="128" y="44" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a</text><rect x="139" y="28" width="22" height="22" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="150" y="44" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b</text><rect x="95" y="56" width="22" height="22" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="95" y="56" width="22" height="22" rx="3"/><text x="106" y="72" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a</text><rect x="117" y="56" width="22" height="22" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="128" y="72" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b</text><rect x="139" y="56" width="22" height="22" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="139" y="56" width="22" height="22" rx="3"/><text x="150" y="72" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a</text><rect x="95" y="84" width="22" height="22" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="106" y="100" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b</text><rect x="117" y="84" width="22" height="22" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="117" y="84" width="22" height="22" rx="3"/><text x="128" y="100" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a</text><rect x="139" y="84" width="22" height="22" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="139" y="84" width="22" height="22" rx="3"/><text x="150" y="100" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a</text><text x="128" y="134" font-size="20" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><text x="128" y="156" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">a²b</text><text x="212" y="18" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">two b</text><rect x="179" y="28" width="22" height="22" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="179" y="28" width="22" height="22" rx="3"/><text x="190" y="44" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a</text><rect x="201" y="28" width="22" height="22" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="212" y="44" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b</text><rect x="223" y="28" width="22" height="22" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="234" y="44" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b</text><rect x="179" y="56" width="22" height="22" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="190" y="72" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b</text><rect x="201" y="56" width="22" height="22" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="201" y="56" width="22" height="22" rx="3"/><text x="212" y="72" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a</text><rect x="223" y="56" width="22" height="22" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="234" y="72" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b</text><rect x="179" y="84" width="22" height="22" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="190" y="100" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b</text><rect x="201" y="84" width="22" height="22" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="212" y="100" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b</text><rect x="223" y="84" width="22" height="22" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="223" y="84" width="22" height="22" rx="3"/><text x="234" y="100" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a</text><text x="212" y="134" font-size="20" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><text x="212" y="156" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">ab²</text><text x="296" y="18" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">three b</text><rect x="263" y="28" width="22" height="22" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="274" y="44" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b</text><rect x="285" y="28" width="22" height="22" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="296" y="44" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b</text><rect x="307" y="28" width="22" height="22" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="318" y="44" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b</text><text x="296" y="134" font-size="20" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><text x="296" y="156" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">b³</text></svg>
<figcaption>The case n = 3: one letter from each bracket, sorted by the number of b.</figcaption>
</figure>

1. ${(a+b)^n}$ is a product of ${n}$ equal brackets.
2. By the distributive law each product takes exactly one letter from each bracket. Every possible choice occurs once.
3. Look at a choice in which ${r}$ brackets give b. The other ${n-r}$ brackets give a. The product is
$$a^{n-r}b^{r}$$
4. In how many ways can this happen? Choose the ${r}$ brackets that give b. Order plays no part:
$${}^{n}C_{r}\text{ ways}$$
5. So the like terms add up to ${{}^{n}C_{r}\,a^{n-r}b^{r}}.$
6. ${r}$ can be 0, 1, 2, …, ${n}.$ Add all of them:
$$\boxed{(a+b)^n=\sum_{r=0}^{n}{}^{n}C_{r}\,a^{n-r}b^{r}}$$

**Marks examiners look for:** one letter from each bracket · why the power of a is ${n-r}$ · why ${{}^{n}C_{r}}$ and not ${{}^{n}P_{r}}.$

**Check it:** put ${a=b=1}.$ Both sides are ${2^n}.$

## Derivation sheet: The theorem by induction

*About 14 lines · 10 minutes · the proof in the book.*

**To prove:** the same statement, called P(n).

<figure class="fig">
<svg viewBox="0 0 340 162" role="img" aria-label="Row 1 3 3 1 written twice, the second time moved by one place, added to 1 4 6 4 1" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="62" y="30" width="44" height="30" rx="5" class="uf" fill-opacity="0.22" stroke="none"/><rect x="62" y="30" width="44" height="30" rx="5"/><text x="84" y="51" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><rect x="118" y="68" width="44" height="30" rx="5" fill="#E0B400" fill-opacity="0.55"/><text x="140" y="89" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><rect x="118" y="30" width="44" height="30" rx="5" class="uf" fill-opacity="0.22" stroke="none"/><rect x="118" y="30" width="44" height="30" rx="5"/><text x="140" y="51" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><rect x="174" y="68" width="44" height="30" rx="5" fill="#E0B400" fill-opacity="0.55"/><text x="196" y="89" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><rect x="174" y="30" width="44" height="30" rx="5" class="uf" fill-opacity="0.22" stroke="none"/><rect x="174" y="30" width="44" height="30" rx="5"/><text x="196" y="51" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><rect x="230" y="68" width="44" height="30" rx="5" fill="#E0B400" fill-opacity="0.55"/><text x="252" y="89" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><rect x="230" y="30" width="44" height="30" rx="5" class="uf" fill-opacity="0.22" stroke="none"/><rect x="230" y="30" width="44" height="30" rx="5"/><text x="252" y="51" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><rect x="286" y="68" width="44" height="30" rx="5" fill="#E0B400" fill-opacity="0.55"/><text x="308" y="89" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><text x="28" y="51" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">× a</text><text x="28" y="89" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">× b</text><path d="M56,108H332"/><text x="84" y="130" font-size="18" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><text x="84" y="152" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">a⁴</text><text x="140" y="130" font-size="18" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">4</text><text x="140" y="152" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">a³b</text><text x="196" y="130" font-size="18" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">6</text><text x="196" y="152" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">a²b²</text><text x="252" y="130" font-size="18" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">4</text><text x="252" y="152" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">ab³</text><text x="308" y="130" font-size="18" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><text x="308" y="152" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">b⁴</text><text x="28" y="130" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">sum</text></svg>
<figcaption>The step from 3 to 4. The general step is the same drawing with row k.</figcaption>
</figure>

1. **Start.** For ${n=1}{:}$ ${{}^{1}C_{0}\,a+{}^{1}C_{1}\,b=a+b}.$ P(1) is true.
2. **Assume** P(k) for some natural number ${k}{:}$
$$\begin{aligned}(a+b)^k={}&{}^{k}C_{0}\,a^k+{}^{k}C_{1}\,a^{k-1}b\\&+\cdots+{}^{k}C_{k}\,b^k\end{aligned}$$
3. **Step.** Multiply both sides by ${a+b}.$ First by a:
$$\begin{aligned}&{}^{k}C_{0}\,a^{k+1}+{}^{k}C_{1}\,a^{k}b\\&\quad+\cdots+{}^{k}C_{k}\,ab^k\end{aligned}$$
4. Then by b:
$$\begin{aligned}&{}^{k}C_{0}\,a^{k}b+{}^{k}C_{1}\,a^{k-1}b^2\\&\quad+\cdots+{}^{k}C_{k}\,b^{k+1}\end{aligned}$$
5. Add like terms. For ${1\le r\le k}$ the term ${a^{k+1-r}b^{r}}$ gets one number from each line:
$${}^{k}C_{r}+{}^{k}C_{r-1}={}^{k+1}C_{r}$$
6. The two ends are ${{}^{k}C_{0}=1={}^{k+1}C_{0}}$ and ${{}^{k}C_{k}=1={}^{k+1}C_{k+1}}.$
7. So
$$\begin{aligned}(a+b)^{k+1}={}&{}^{k+1}C_{0}\,a^{k+1}\\&+{}^{k+1}C_{1}\,a^{k}b\\&+\cdots\\&+{}^{k+1}C_{k+1}\,b^{k+1}\end{aligned}$$
That is P(k + 1).
8. P(1) is true, and P(k) always gives P(k + 1). Hence P(n) is true for every natural number ${n}.$

**Marks examiners look for:** the start · the assumption written out · Pascal's rule by name · the closing sentence.

## Famous problem: Three giants

Which is larger: ${101^{50}}{,}$ or ${100^{50}+99^{50}}$ together?

**Try on paper:** the numbers have about 100 digits, so do not work them out. Move ${99^{50}}$ to the other side. What do 101 and 99 have in common?

<details><summary>Our worked solution</summary>

Both are 100 with a 1 added or taken away:

$$101^{50}-99^{50}=(100+1)^{50}-(100-1)^{50}$$

**What cancels?** The terms with even powers of 1. The odd ones appear twice:

$$2\left[{}^{50}C_{1}\,100^{49}+{}^{50}C_{3}\,100^{47}+\cdots\right]$$

**Look at the first term alone:**

$$2\cdot50\cdot100^{49}=100\cdot100^{49}=100^{50}$$

All other terms are positive. So the difference is *more* than ${100^{50}}{:}$

$$\boxed{101^{50}>100^{50}+99^{50}}$$

**What it shows.** Two terms of an expansion can beat a hundred digits. With 101², 100² and 99² it is the other way round: 10201 is far less than 19801. The large power does it.

</details>

## Famous problem: Interest every second

A strange bank gives 100 % interest a year. One rupee becomes two. If it pays 50 % twice a year, you get ${1.5^2=2.25}$ rupees. What if it pays every day, every second? Will you be rich?

**Try on paper:** find ${\left(1+\frac1n\right)^n}$ for ${n=1,\,2,\,4}$ and ${12}$ with a calculator. Then expand it with the theorem and look at the third and fourth terms.

<details><summary>Our worked solution</summary>

| Payments a year | One rupee becomes |
|---|---|
| 1 | 2.0000 |
| 2 | 2.2500 |
| 12 | 2.6130 |
| 365 | 2.7146 |
| 1 000 000 | 2.7183 |

It grows, but more and more slowly. **Why is there a ceiling?**

$$\left(1+\frac1n\right)^n=1+1+\frac{n(n-1)}{2!\,n^2}+\cdots$$

The third term is less than ${\frac1{2!}}{,}$ because ${n(n-1)<n^2}.$ In the same way the next is less than ${\frac1{3!}}{,}$ then ${\frac1{4!}}.$ So the sum is less than

$$1+1+\frac12+\frac1{3!}+\frac1{4!}+\cdots$$

Since ${3!>2\cdot2}{,}$ ${4!>2\cdot2\cdot2}$ and so on, that is less than

$$1+\left(1+\frac12+\frac14+\frac18+\cdots\right)=3$$

$$\boxed{\text{Never as much as 3 rupees}}$$

**What it shows.** Jacob Bernoulli asked this question in 1683. The ceiling is the number **e** = 2.71828…, the base of natural growth. You will meet it in Chapter 12 and all through Class 12.

</details>

## Famous problem: Colour the odd numbers

Write Pascal's triangle to row 15 and colour every odd number. What appears?

**Try on paper:** you need no large numbers. Work only with *odd* and *even*: odd + odd = even, odd + even = odd.

<details><summary>Our worked solution</summary>

<figure class="fig">
<svg viewBox="0 0 340 222" role="img" aria-label="Rows 0 to 15 with odd numbers as filled dots, a pattern of triangles" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="170" cy="14" r="5.4" class="uf" stroke="none"/><circle cx="161" cy="27" r="5.4" class="uf" stroke="none"/><circle cx="179" cy="27" r="5.4" class="uf" stroke="none"/><circle cx="152" cy="40" r="5.4" class="uf" stroke="none"/><circle cx="170" cy="40" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="188" cy="40" r="5.4" class="uf" stroke="none"/><circle cx="143" cy="53" r="5.4" class="uf" stroke="none"/><circle cx="161" cy="53" r="5.4" class="uf" stroke="none"/><circle cx="179" cy="53" r="5.4" class="uf" stroke="none"/><circle cx="197" cy="53" r="5.4" class="uf" stroke="none"/><circle cx="134" cy="66" r="5.4" class="uf" stroke="none"/><circle cx="152" cy="66" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="170" cy="66" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="188" cy="66" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="206" cy="66" r="5.4" class="uf" stroke="none"/><circle cx="125" cy="79" r="5.4" class="uf" stroke="none"/><circle cx="143" cy="79" r="5.4" class="uf" stroke="none"/><circle cx="161" cy="79" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="179" cy="79" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="197" cy="79" r="5.4" class="uf" stroke="none"/><circle cx="215" cy="79" r="5.4" class="uf" stroke="none"/><circle cx="116" cy="92" r="5.4" class="uf" stroke="none"/><circle cx="134" cy="92" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="152" cy="92" r="5.4" class="uf" stroke="none"/><circle cx="170" cy="92" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="188" cy="92" r="5.4" class="uf" stroke="none"/><circle cx="206" cy="92" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="224" cy="92" r="5.4" class="uf" stroke="none"/><circle cx="107" cy="105" r="5.4" class="uf" stroke="none"/><circle cx="125" cy="105" r="5.4" class="uf" stroke="none"/><circle cx="143" cy="105" r="5.4" class="uf" stroke="none"/><circle cx="161" cy="105" r="5.4" class="uf" stroke="none"/><circle cx="179" cy="105" r="5.4" class="uf" stroke="none"/><circle cx="197" cy="105" r="5.4" class="uf" stroke="none"/><circle cx="215" cy="105" r="5.4" class="uf" stroke="none"/><circle cx="233" cy="105" r="5.4" class="uf" stroke="none"/><circle cx="98" cy="118" r="5.4" class="uf" stroke="none"/><circle cx="116" cy="118" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="134" cy="118" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="152" cy="118" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="170" cy="118" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="188" cy="118" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="206" cy="118" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="224" cy="118" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="242" cy="118" r="5.4" class="uf" stroke="none"/><circle cx="89" cy="131" r="5.4" class="uf" stroke="none"/><circle cx="107" cy="131" r="5.4" class="uf" stroke="none"/><circle cx="125" cy="131" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="143" cy="131" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="161" cy="131" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="179" cy="131" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="197" cy="131" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="215" cy="131" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="233" cy="131" r="5.4" class="uf" stroke="none"/><circle cx="251" cy="131" r="5.4" class="uf" stroke="none"/><circle cx="80" cy="144" r="5.4" class="uf" stroke="none"/><circle cx="98" cy="144" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="116" cy="144" r="5.4" class="uf" stroke="none"/><circle cx="134" cy="144" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="152" cy="144" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="170" cy="144" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="188" cy="144" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="206" cy="144" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="224" cy="144" r="5.4" class="uf" stroke="none"/><circle cx="242" cy="144" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="260" cy="144" r="5.4" class="uf" stroke="none"/><circle cx="71" cy="157" r="5.4" class="uf" stroke="none"/><circle cx="89" cy="157" r="5.4" class="uf" stroke="none"/><circle cx="107" cy="157" r="5.4" class="uf" stroke="none"/><circle cx="125" cy="157" r="5.4" class="uf" stroke="none"/><circle cx="143" cy="157" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="161" cy="157" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="179" cy="157" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="197" cy="157" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="215" cy="157" r="5.4" class="uf" stroke="none"/><circle cx="233" cy="157" r="5.4" class="uf" stroke="none"/><circle cx="251" cy="157" r="5.4" class="uf" stroke="none"/><circle cx="269" cy="157" r="5.4" class="uf" stroke="none"/><circle cx="62" cy="170" r="5.4" class="uf" stroke="none"/><circle cx="80" cy="170" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="98" cy="170" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="116" cy="170" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="134" cy="170" r="5.4" class="uf" stroke="none"/><circle cx="152" cy="170" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="170" cy="170" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="188" cy="170" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="206" cy="170" r="5.4" class="uf" stroke="none"/><circle cx="224" cy="170" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="242" cy="170" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="260" cy="170" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="278" cy="170" r="5.4" class="uf" stroke="none"/><circle cx="53" cy="183" r="5.4" class="uf" stroke="none"/><circle cx="71" cy="183" r="5.4" class="uf" stroke="none"/><circle cx="89" cy="183" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="107" cy="183" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="125" cy="183" r="5.4" class="uf" stroke="none"/><circle cx="143" cy="183" r="5.4" class="uf" stroke="none"/><circle cx="161" cy="183" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="179" cy="183" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="197" cy="183" r="5.4" class="uf" stroke="none"/><circle cx="215" cy="183" r="5.4" class="uf" stroke="none"/><circle cx="233" cy="183" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="251" cy="183" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="269" cy="183" r="5.4" class="uf" stroke="none"/><circle cx="287" cy="183" r="5.4" class="uf" stroke="none"/><circle cx="44" cy="196" r="5.4" class="uf" stroke="none"/><circle cx="62" cy="196" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="80" cy="196" r="5.4" class="uf" stroke="none"/><circle cx="98" cy="196" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="116" cy="196" r="5.4" class="uf" stroke="none"/><circle cx="134" cy="196" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="152" cy="196" r="5.4" class="uf" stroke="none"/><circle cx="170" cy="196" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="188" cy="196" r="5.4" class="uf" stroke="none"/><circle cx="206" cy="196" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="224" cy="196" r="5.4" class="uf" stroke="none"/><circle cx="242" cy="196" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="260" cy="196" r="5.4" class="uf" stroke="none"/><circle cx="278" cy="196" r="5.4" stroke-opacity="0.35" stroke-width="1"/><circle cx="296" cy="196" r="5.4" class="uf" stroke="none"/><circle cx="35" cy="209" r="5.4" class="uf" stroke="none"/><circle cx="53" cy="209" r="5.4" class="uf" stroke="none"/><circle cx="71" cy="209" r="5.4" class="uf" stroke="none"/><circle cx="89" cy="209" r="5.4" class="uf" stroke="none"/><circle cx="107" cy="209" r="5.4" class="uf" stroke="none"/><circle cx="125" cy="209" r="5.4" class="uf" stroke="none"/><circle cx="143" cy="209" r="5.4" class="uf" stroke="none"/><circle cx="161" cy="209" r="5.4" class="uf" stroke="none"/><circle cx="179" cy="209" r="5.4" class="uf" stroke="none"/><circle cx="197" cy="209" r="5.4" class="uf" stroke="none"/><circle cx="215" cy="209" r="5.4" class="uf" stroke="none"/><circle cx="233" cy="209" r="5.4" class="uf" stroke="none"/><circle cx="251" cy="209" r="5.4" class="uf" stroke="none"/><circle cx="269" cy="209" r="5.4" class="uf" stroke="none"/><circle cx="287" cy="209" r="5.4" class="uf" stroke="none"/><circle cx="305" cy="209" r="5.4" class="uf" stroke="none"/></svg>
<figcaption>Rows 0 to 15. Filled = odd. Rows 1, 3, 7 and 15 are filled completely.</figcaption>
</figure>

Triangles in triangles in triangles. **Why?** Look at row 2: 1, 2, 1. The middle is even. If only odd and even matter,

$$(1+x)^2\ \to\ 1+x^2$$

Square again: row 4 has odd numbers only at its two ends, then row 8, then row 16. From two lonely ones at the ends the pattern of the first rows starts twice, side by side, with nothing but even numbers between them. So the picture for 8 rows consists of three copies of the picture for 4 rows.

**Count:** 1 row has 1 odd number, 2 rows have 3, 4 rows have 9, 8 rows have 27, 16 rows have

$$\boxed{3^4=81}$$

of 136 numbers in all. The larger the triangle, the rarer the odd numbers.

**What it shows.** The picture is called Sierpinski's triangle, after a Polish mathematician who described it in 1915. A rule of one line, “add your two neighbours”, can draw something nobody expects.

</details>
