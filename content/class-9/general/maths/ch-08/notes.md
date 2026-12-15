# Ch 8 · Predicting What Comes Next: Exploring Sequences and Progressions

Stack cups for a stall: one on top, two below it, three below that. How many cups for a tower ten rows high? A fixed amount of a medicine leaves the blood at the same rate every few hours: how much is left after a day? A ball bounces lower and lower: when does it stop rising above half its height? Each question is about a **list of numbers that follows a rule**, and each answer comes from **finding the rule and using it to jump ahead**. One question runs through this chapter: **what is the rule, and how far ahead can it see?**

:::tip You need from earlier
- **Number patterns** (Class 6 Chapter 1): odd, square and triangular numbers drawn as dots.
- **Exponents** (Class 7–8): $2^5=32$, $\left(\tfrac34\right)^2=\tfrac{9}{16}$, and $a^0=1$.
- **Linear polynomials and their lines** (Class 9 Chapter 2): *start + step × how many*, slope and the line $y=ax+b$.
- **Solving linear equations** (Class 8, Class 9 Chapter 2): $5n-2=308$ gives $n=62$.
:::

**Where this goes next:** Class 10 Chapter 5, *Arithmetic Progressions* (the sum of any AP), and Class 11, where geometric progressions get their sum formula and sequences meet compound interest and growth.

## Sequences: numbers in a fixed order

You have met many patterns already: the **[[natural numbers|natural-number]]** 1, 2, 3, 4, …; the odd numbers 1, 3, 5, 7, …; the square numbers 1, 4, 9, 16, …; the triangular numbers 1, 3, 6, 10, …. The three dots mean "and so on, for ever".

A **[[sequence]]** is an **ordered list** of numbers. Each number in it is a **[[term]]**, and its place in the list matters: in 1, 4, 9, 16, the first term is 1 and the fourth is 16. Swap two numbers and you have a different sequence.

A sequence can be **[[finite|finite-sequence]]**, such as the five page numbers 2, 4, 6, 8, 10 of a short worksheet, or **[[infinite|infinite-sequence]]**, like the odd numbers. Its terms may grow (1, 4, 9, …), shrink (1, ½, ⅓, ¼, …) or be negative (−7, −3, 1, 5, …).

To talk about terms we use **[[subscripts|subscript]]**: $t_1$ is the first term, $t_2$ the second, and $t_n$ the term in place $n$. For the odd numbers, $t_4=7$ says "the fourth term is 7". The position $n$ is always a natural number (1, 2, 3, …); the term itself can be any number. A second sequence in the same problem gets another letter: $s_n$ or $u_n$.

```ng-fill
id: read-the-notation
title: Read the notation
cols: Sequence | Asked | Answer
row: 2, 4, 8, 16, 32 | $t_3$ | [[8]]
row: 10, 7, 4, 1, −2 | $t_5$ | [[−2]]
row: 1, ½, ⅓, ¼, … | $t_6$ | [[⅙]]
row: 6, 12, 24, 48, 96 | finite or infinite? | [[finite: 5 terms]]
```

**In one breath:** A sequence is an ordered list of numbers called terms. We write $t_n$ for the term in position $n$; $n$ is always 1, 2, 3, …, but the terms can be any numbers.

## Triangular and square numbers: sums you can see

Draw the triangular numbers as dots. Each triangle is the one before with **one more row**, and that row is one dot longer than the last. So each triangular number is a sum: $1$, $1+2$, $1+2+3$, $1+2+3+4$, ….

```ng-figure
id: triangular-numbers
title: The first five triangular numbers
svg:
<svg viewBox="0 0 300 106" role="img" aria-label="The first five triangular numbers as triangles of dots: 1, 3, 6, 10, 15; the newest row of 5 dots in the last one is highlighted" fill="currentColor" stroke="none"><circle cx="22" cy="20" r="3.2"/><circle cx="58" cy="20" r="3.2"/><circle cx="53.5" cy="29" r="3.2"/><circle cx="62.5" cy="29" r="3.2"/><circle cx="104" cy="20" r="3.2"/><circle cx="99.5" cy="29" r="3.2"/><circle cx="108.5" cy="29" r="3.2"/><circle cx="95" cy="38" r="3.2"/><circle cx="104" cy="38" r="3.2"/><circle cx="113" cy="38" r="3.2"/><circle cx="164" cy="20" r="3.2"/><circle cx="159.5" cy="29" r="3.2"/><circle cx="168.5" cy="29" r="3.2"/><circle cx="155" cy="38" r="3.2"/><circle cx="164" cy="38" r="3.2"/><circle cx="173" cy="38" r="3.2"/><circle cx="150.5" cy="47" r="3.2"/><circle cx="159.5" cy="47" r="3.2"/><circle cx="168.5" cy="47" r="3.2"/><circle cx="177.5" cy="47" r="3.2"/><circle cx="240" cy="20" r="3.2"/><circle cx="235.5" cy="29" r="3.2"/><circle cx="244.5" cy="29" r="3.2"/><circle cx="231" cy="38" r="3.2"/><circle cx="240" cy="38" r="3.2"/><circle cx="249" cy="38" r="3.2"/><circle cx="226.5" cy="47" r="3.2"/><circle cx="235.5" cy="47" r="3.2"/><circle cx="244.5" cy="47" r="3.2"/><circle cx="253.5" cy="47" r="3.2"/><circle cx="222" cy="56" r="3.2" fill="#E0B400"/><circle cx="231" cy="56" r="3.2" fill="#E0B400"/><circle cx="240" cy="56" r="3.2" fill="#E0B400"/><circle cx="249" cy="56" r="3.2" fill="#E0B400"/><circle cx="258" cy="56" r="3.2" fill="#E0B400"/><text x="22" y="82" font-size="12" text-anchor="middle">1</text><text x="22" y="98" font-size="10" text-anchor="middle">t₁</text><text x="58" y="82" font-size="12" text-anchor="middle">3</text><text x="58" y="98" font-size="10" text-anchor="middle">t₂</text><text x="104" y="82" font-size="12" text-anchor="middle">6</text><text x="104" y="98" font-size="10" text-anchor="middle">t₃</text><text x="164" y="82" font-size="12" text-anchor="middle">10</text><text x="164" y="98" font-size="10" text-anchor="middle">t₄</text><text x="240" y="82" font-size="12" text-anchor="middle">15</text><text x="240" y="98" font-size="10" text-anchor="middle">t₅</text></svg>
caption: Each triangle adds a new bottom row one dot longer than the last: 1, 3, 6, 10, 15.
part: 22, 20 | First triangular number | A single dot: $t_1=1$.
part: 104, 29 | Third triangular number | Rows of 1, 2, 3 dots: $1+2+3=6$.
part: 240, 56 | Newest row of $t_5$ | 5 dots, so $t_5=t_4+5=15$.
```

The square numbers hide a different sum. Build a square in bands shaped like the letter L: the corner square, then 3 squares round it, then 5, then 7. Each band is the next **odd number**, and each new square is the old one plus a band.

```ng-figure
id: odd-squares
title: Squares built from odd numbers
svg:
<svg viewBox="0 0 300 136" role="img" aria-label="A 5 by 5 square built from L-shaped bands of 1, 3, 5, 7 and 9 small squares" fill="none" stroke="currentColor" stroke-width="1"><rect x="40" y="84" width="18" height="18" class="uf" fill-opacity="0.35"/><rect x="58" y="84" width="18" height="18"/><rect x="76" y="84" width="18" height="18" class="uf" fill-opacity="0.35"/><rect x="94" y="84" width="18" height="18"/><rect x="112" y="84" width="18" height="18" fill="#E0B400" fill-opacity="0.45"/><rect x="40" y="66" width="18" height="18"/><rect x="58" y="66" width="18" height="18"/><rect x="76" y="66" width="18" height="18" class="uf" fill-opacity="0.35"/><rect x="94" y="66" width="18" height="18"/><rect x="112" y="66" width="18" height="18" fill="#E0B400" fill-opacity="0.45"/><rect x="40" y="48" width="18" height="18" class="uf" fill-opacity="0.35"/><rect x="58" y="48" width="18" height="18" class="uf" fill-opacity="0.35"/><rect x="76" y="48" width="18" height="18" class="uf" fill-opacity="0.35"/><rect x="94" y="48" width="18" height="18"/><rect x="112" y="48" width="18" height="18" fill="#E0B400" fill-opacity="0.45"/><rect x="40" y="30" width="18" height="18"/><rect x="58" y="30" width="18" height="18"/><rect x="76" y="30" width="18" height="18"/><rect x="94" y="30" width="18" height="18"/><rect x="112" y="30" width="18" height="18" fill="#E0B400" fill-opacity="0.45"/><rect x="40" y="12" width="18" height="18" fill="#E0B400" fill-opacity="0.45"/><rect x="58" y="12" width="18" height="18" fill="#E0B400" fill-opacity="0.45"/><rect x="76" y="12" width="18" height="18" fill="#E0B400" fill-opacity="0.45"/><rect x="94" y="12" width="18" height="18" fill="#E0B400" fill-opacity="0.45"/><rect x="112" y="12" width="18" height="18" fill="#E0B400" fill-opacity="0.45"/><g fill="currentColor" stroke="none"><text x="49" y="118" font-size="11" text-anchor="middle">1</text><text x="67" y="118" font-size="11" text-anchor="middle">3</text><text x="85" y="118" font-size="11" text-anchor="middle">5</text><text x="103" y="118" font-size="11" text-anchor="middle">7</text><text x="121" y="118" font-size="11" text-anchor="middle">9</text><text x="200" y="40" font-size="11" text-anchor="middle">1 = 1</text><text x="200" y="58" font-size="11" text-anchor="middle">1 + 3 = 4</text><text x="200" y="76" font-size="11" text-anchor="middle">1 + 3 + 5 = 9</text><text x="200" y="94" font-size="11" text-anchor="middle">… + 7 = 16</text><text x="200" y="112" font-size="11" text-anchor="middle">… + 9 = 25</text></g></svg>
caption: L-shaped bands of 1, 3, 5, 7 and 9 squares build squares of side 1 to 5: the sum of the first n odd numbers is n².
part: 49, 93 | Corner square | The first odd number, 1, is the first square.
part: 85, 57 | Third band: 5 squares | $1+3+5=9=3^2$.
part: 121, 21 | Fifth band: 9 squares | $1+3+5+7+9=25=5^2$.
```

```ng-draw
id: draw-odd-squares
title: Draw a square from odd-number bands
svg: ref: notes#odd-squares
time: 3
```

```ng-mnemonic
id: odd-l-squares
title: Odd numbers and squares
trick: **"Every L makes the square one bigger."**
meaning: Add the next odd number as an L-shaped band: $1+3+5+\dots$ (n odd numbers) $=n^2$.
prompt: What is the sum of the first 7 odd numbers, and why?
```

```ng-fill
id: patterns-next
title: Predict the next terms
cols: Sequence | Next two terms | Rule in words
row: 1, 3, 6, 10, 15 | [[21, 28]] | add 6, then 7
row: 1, 4, 9, 16, 25 | [[36, 49]] | [[add the next odd number]]
row: 1, 4, 7, 10, 13 | [[16, 19]] | add 3 each time
```

<aside class="side-note x-link"><b>Explained on X:</b> <a href="https://x.com/brilliantorg/status/1177931052507107328">Odd numbers add up to squares, in dots</a> · Brilliant.org (@brilliantorg), 2019. A proof without words. Draw the L-shaped layers yourself up to 7 × 7 and write the sum under each. <i>Opens X in a new tab.</i></aside>

**In one breath:** Triangular numbers are $1+2+\dots+n$: each triangle gains a row. Square numbers are sums of odd numbers: each square gains an L-shaped band, so the first $n$ odd numbers add up to $n^2$.

## The explicit rule: jump straight to any term

An **[[explicit rule]]** gives $t_n$ as a formula in $n$, the position. Take $t_n=4n-1$. Put $n=1,2,3$: $t_1=3$, $t_2=7$, $t_3=11$. The power of such a rule is that you never need the terms before: the 25th term is $4\times25-1=99$ at once.

The same rule answers the reverse question: **is a number a term, and in which place?** Set the rule equal to the number and solve for $n$.

:::skeleton Is 203 a term of t_n = 4n − 1?
**Solution:** $4n-1=203$<br>$4n=204$, so $n=51$ [1]<br>51 is a natural number, so <mark>203 is the 51st term</mark>. [1]
:::

Try 150: $4n=151$ gives $n=37.75$. There is no 37.75th place, so **150 is not a term**.

:::tip n must be a natural number
If solving gives a fraction, a decimal or a negative $n$, the number is not a term. Always say why.
:::

Not every sequence has a neat explicit rule. The primes 2, 3, 5, 7, 11, 13, … follow no known formula that gives the next one directly; that is part of why they still fascinate mathematicians.

For the square numbers the explicit rule is just $t_n=n^2$, and for the odd numbers $t_n=2n-1$.

```ng-numerical
id: which-term
title: Which term is it?
question: A sequence has the explicit rule $t_n={{p}}n-{{q}}$. Which term of it is {{v}}?
var: p | 3 | 9 | 1
var: q | 1 | 5 | 1
var: k | 20 | 90 | 1
let: v = p*k-q
answer: k
dp: 0
tol: 0.5
step: Set $t_n={{v}}$: ${{p}}n-{{q}}={{v}}$
step: ${{p}}n={{v+q}}$, so $n=$ **{{k}}**, a natural number, so it is the {{k}}th term.
```

**In one breath:** An explicit rule gives the $n$th term from its position, so any term can be found at once. To test whether a number is a term, solve $t_n=$ the number; it is a term only if $n$ comes out a natural number.

## The recursive rule: each term from the ones before

There is a second way to describe a sequence. In 1, 4, 7, 10, 13, … each term is **3 more than the one before**: $t_2=t_1+3$, $t_3=t_2+3$, and in general
$$t_1=1,\quad t_n=t_{n-1}+3\ \ (n\ge2)$$
A rule that builds each term from earlier terms is a **[[recursive rule]]**. It always needs a **starting term**; without $t_1$ the rule "add 3" could give 1, 4, 7, … or 5, 8, 11, ….

Recursive rules can do more than add. Take $u_1=2$, $u_n=3u_{n-1}-1$: then $u_2=3\times2-1=5$, $u_3=14$, $u_4=41$, $u_5=122$. Or $s_1=1$, $s_n=s_{n-1}^2+1$: the terms 1, 2, 5, 26 grow very fast.

The catch: to reach the 50th term recursively you must walk through all 49 before it. To ask "is 122 a term of $u_n$?", keep computing until you pass 122: it is $u_5$.

```ng-compare
id: explicit-vs-recursive
title: Explicit rule vs recursive rule
cols: Explicit rule | Recursive rule
row: Gives $t_n$ from | the position $n$ | the term or terms before
row: Example (odd numbers) | $t_n=2n-1$ | $t_1=1$, $t_n=t_{n-1}+2$
row: The 100th term | at once | only after the first 99
row: Needs a starting value | no | yes
```

```ng-fill
id: recursive-terms
title: Work out the first terms
cols: Start | Rule for n ≥ 2 | First four terms
row: t₁ = 5 | tₙ = tₙ₋₁ − 4 | [[5, 1, −3, −7]]
row: t₁ = 3 | tₙ = 2tₙ₋₁ | [[3, 6, 12, 24]]
row: t₁ = 1 | tₙ = 2tₙ₋₁ + 1 | [[1, 3, 7, 15]]
```

**In one breath:** A recursive rule gives each term from the ones before it and needs a starting term. It is natural for building a sequence step by step; an explicit rule is better for jumping far ahead.

## Virahāṅka's sequence: add the two before

A recursive rule may use **two** earlier terms. The most famous one starts $V_1=1$, $V_2=2$ and then
$$V_n=V_{n-1}+V_{n-2}\quad(n\ge3)$$
which gives 1, 2, 3, 5, 8, 13, 21, 34, 55, ….

<aside class="discovery"><span class="discovery__kicker">Discovery · India, 7th century CE</span><b class="discovery__title">Counting the rhythms of poetry</b><p>Poets in Prakrit and Sanskrit built lines from short syllables (one beat) and long ones (two beats). The scholar Virahāṅka asked how many rhythms fill a line of a given number of beats, and found that each count is the sum of the two before. Gopāla (about 1135) and Hemachandra (about 1150) explained it again; Fibonacci met the same numbers in Italy around 1202.</p><p class="discovery__why"><b>Why it matters here:</b> it is one of the oldest recursive rules ever written down, found by counting, not by guessing.</p></aside>

Why does adding work? Look at the rhythms of 4 beats. Each one **begins** either with a short syllable, leaving 3 beats to fill (3 ways), or with a long one, leaving 2 beats (2 ways). So 4 beats can be filled in $3+2=5$ ways, and the same argument works for every number of beats.

<figure class="fig" id="rhythms-four-beats">
<svg viewBox="0 0 270 130" role="img" aria-label="The five rhythms of 4 beats made of short (1 beat) and long (2 beat) syllables: three begin with a short, two begin with a long" fill="none" stroke="currentColor" stroke-width="1"><g fill="currentColor" stroke="none"><circle cx="47.0" cy="18" r="5" class="uf"/><circle cx="77.0" cy="18" r="5" class="uf"/><circle cx="107.0" cy="18" r="5" class="uf"/><circle cx="137.0" cy="18" r="5" class="uf"/><text x="170" y="22" font-size="11" text-anchor="start">1 + 1 + 1 + 1 = 4</text><circle cx="47.0" cy="40" r="5" class="uf"/><circle cx="77.0" cy="40" r="5" class="uf"/><rect x="102" y="35" width="40" height="10" rx="5" fill="#E0B400"/><text x="170" y="44" font-size="11" text-anchor="start">1 + 1 + 2 = 4</text><circle cx="47.0" cy="62" r="5" class="uf"/><rect x="72" y="57" width="40" height="10" rx="5" fill="#E0B400"/><circle cx="137.0" cy="62" r="5" class="uf"/><text x="170" y="66" font-size="11" text-anchor="start">1 + 2 + 1 = 4</text><rect x="42" y="79" width="40" height="10" rx="5" fill="#E0B400"/><circle cx="107.0" cy="84" r="5" class="uf"/><circle cx="137.0" cy="84" r="5" class="uf"/><text x="170" y="88" font-size="11" text-anchor="start">2 + 1 + 1 = 4</text><rect x="42" y="101" width="40" height="10" rx="5" fill="#E0B400"/><rect x="102" y="101" width="40" height="10" rx="5" fill="#E0B400"/><text x="170" y="110" font-size="11" text-anchor="start">2 + 2 = 4</text><path d="M30,10 V70" class="u" stroke-width="2"/><path d="M30,76 V114" stroke="#E0B400" stroke-width="2"/><text x="24" y="44" font-size="12" text-anchor="end">3</text><text x="24" y="99" font-size="12" text-anchor="end">2</text><text x="135" y="126" font-size="10" text-anchor="middle">● short = 1 beat   ▬ long = 2 beats</text></g></svg>
<figcaption>The five rhythms of 4 beats: three begin with a short syllable (then any 3-beat rhythm), two begin with a long one (then any 2-beat rhythm). 3 + 2 = 5.</figcaption>
</figure>

Rules can reach further back too: start 1, 1, 2 and let each term be the **sum of the three before**, and you get 1, 1, 2, 4, 7, 13, 24, ….

```ng-explain
id: why-rhythms-add
prompt: In three lines, explain why the number of rhythms of 6 beats is the number for 5 beats plus the number for 4 beats.
lines: 3
answer: Every 6-beat rhythm begins with a short syllable or a long one. After a short one, 5 beats are left, filled in V5 ways; after a long one, 4 beats are left, in V4 ways. No rhythm is counted twice, so V6 = V5 + V4 = 8 + 5 = 13.
```

<aside class="side-note admin-link"><b>Watch on YouTube:</b> <a href="https://www.youtube.com/watch?v=tIOo7qySqEw">The Virahāṅka–Fibonacci Numbers!</a> · Khan Academy India. Counting rhythms of short and long beats, the way Virahāṅka found the sequence. List all rhythms of 5 beats on paper and check you get 8. <i>Opens YouTube in a new tab.</i></aside>

**In one breath:** Virahāṅka's sequence 1, 2, 3, 5, 8, 13, … adds the two terms before. It counts the rhythms of short and long syllables: every rhythm starts with a short (then $n-1$ beats) or a long (then $n-2$ beats).

## Arithmetic progressions: add the same number every time

Look at this tile pattern. Each stage adds **two** tiles, one at the top and one at the end, so the counts are 3, 5, 7, 9, ….

```ng-figure
id: ap-tiles
title: A growing L of tiles
svg:
<svg viewBox="0 40 310 106" role="img" aria-label="L-shaped tile patterns with 3, 5, 7 and 9 tiles; the two tiles added at each stage are highlighted" fill="none" stroke="currentColor" stroke-width="1"><rect x="20" y="98" width="12" height="12" class="uf" fill-opacity="0.3"/><rect x="20" y="86" width="12" height="12" class="uf" fill-opacity="0.3"/><rect x="32" y="98" width="12" height="12" class="uf" fill-opacity="0.3"/><rect x="80" y="98" width="12" height="12" class="uf" fill-opacity="0.3"/><rect x="80" y="86" width="12" height="12" class="uf" fill-opacity="0.3"/><rect x="80" y="74" width="12" height="12" fill="#E0B400"/><rect x="92" y="98" width="12" height="12" class="uf" fill-opacity="0.3"/><rect x="104" y="98" width="12" height="12" fill="#E0B400"/><rect x="152" y="98" width="12" height="12" class="uf" fill-opacity="0.3"/><rect x="152" y="86" width="12" height="12" class="uf" fill-opacity="0.3"/><rect x="152" y="74" width="12" height="12" class="uf" fill-opacity="0.3"/><rect x="152" y="62" width="12" height="12" fill="#E0B400"/><rect x="164" y="98" width="12" height="12" class="uf" fill-opacity="0.3"/><rect x="176" y="98" width="12" height="12" class="uf" fill-opacity="0.3"/><rect x="188" y="98" width="12" height="12" fill="#E0B400"/><rect x="236" y="98" width="12" height="12" class="uf" fill-opacity="0.3"/><rect x="236" y="86" width="12" height="12" class="uf" fill-opacity="0.3"/><rect x="236" y="74" width="12" height="12" class="uf" fill-opacity="0.3"/><rect x="236" y="62" width="12" height="12" class="uf" fill-opacity="0.3"/><rect x="236" y="50" width="12" height="12" fill="#E0B400"/><rect x="248" y="98" width="12" height="12" class="uf" fill-opacity="0.3"/><rect x="260" y="98" width="12" height="12" class="uf" fill-opacity="0.3"/><rect x="272" y="98" width="12" height="12" class="uf" fill-opacity="0.3"/><rect x="284" y="98" width="12" height="12" fill="#E0B400"/><g fill="currentColor" stroke="none"><text x="32" y="126" font-size="11" text-anchor="middle">Stage 1</text><text x="98" y="126" font-size="11" text-anchor="middle">Stage 2</text><text x="176" y="126" font-size="11" text-anchor="middle">Stage 3</text><text x="266" y="126" font-size="11" text-anchor="middle">Stage 4</text><text x="32" y="140" font-size="10" text-anchor="middle">3 tiles</text><text x="98" y="140" font-size="10" text-anchor="middle">5 tiles</text><text x="176" y="140" font-size="10" text-anchor="middle">7 tiles</text><text x="266" y="140" font-size="10" text-anchor="middle">9 tiles</text></g></svg>
caption: Each stage adds one tile on top and one at the end: 3, 5, 7, 9, … tiles, a common difference of 2.
part: 32, 98 | Stage 1 | 3 tiles: the first term $a=3$.
part: 268, 56 | Tile added on top | One of the 2 new tiles at each stage.
part: 290, 104 | Tile added at the end | The other new tile: $d=2$.
```

Write the counts as $3$, $3+2$, $3+2\times2$, $3+3\times2$, …. The $n$th stage has had $(n-1)$ steps of 2 added to the first 3:
$$t_n=3+(n-1)\times2=2n+1$$

A sequence in which **the difference between consecutive terms is always the same** is an **[[arithmetic progression]]** (AP). The first term is $a$ and the fixed difference is the **[[common difference]]** $d$:
$$a,\ a+d,\ a+2d,\ a+3d,\ \dots$$

:::formula nth term of an AP
$$t_n=a+(n-1)d$$
$a$ = first term, $d=t_2-t_1$ = common difference (can be negative or a fraction).
:::

The difference can be negative: 50, 44, 38, 32, … has $a=50$, $d=-6$, and $t_n=50+(n-1)(-6)=56-6n$. As a recursive rule every AP is simply $t_1=a$, $t_n=t_{n-1}+d$.

```ng-mnemonic
id: n-minus-one-steps
title: Why n − 1?
trick: **"Ten fence posts, nine gaps."**
meaning: From the 1st term to the $n$th you take only $n-1$ steps of $d$, so $t_n=a+(n-1)d$.
prompt: How many steps of d lie between the 1st and the 20th term of an AP?
```

:::tip Find d as later minus earlier
$d=t_2-t_1$, never $t_1-t_2$. For 50, 44, 38 it is $44-50=-6$.
:::

```ng-fill
id: ap-or-not
title: Is it an AP?
cols: Sequence | AP? | a and d (or why not)
row: 7, 11, 15, 19 | [[Yes]] | [[a = 7, d = 4]]
row: 20, 14, 8, 2 | [[Yes]] | [[a = 20, d = −6]]
row: 1, 4, 9, 16 | [[No]] | [[differences 3, 5, 7 change]]
row: ½, 2, 7⁄2, 5 | [[Yes]] | [[a = ½, d = 3⁄2]]
```

**In one breath:** An AP adds the same number $d$ at every step. With first term $a$, the $n$th term is $t_n=a+(n-1)d$, because $n-1$ steps of $d$ separate it from the first; recursively, $t_n=t_{n-1}+d$.

## Using the nth term of an AP

One formula answers four kinds of question.

**1. Find a term.** In 7, 11, 15, …, $a=7$, $d=4$, so $t_{20}=7+19\times4=83$.

**2. Which term is it?** In 50, 44, 38, …, which term is −10? $56-6n=-10$ gives $n=11$. Is 0 a term? $56-6n=0$ gives $n=9.33$, not a natural number, so no.

**3. Two terms given.** The 4th term of an AP is 19 and the 10th is 43. Then
$$a+3d=19,\quad a+9d=43$$
Subtracting, $6d=24$, so $d=4$ and $a=7$: the AP is 7, 11, 15, …, and $t_{25}=7+24\times4=103$. This is a [[pair of linear equations|linear-equation]] you can solve by taking one from the other.

**4. Counting.** How many two-digit numbers are divisible by 4? They form the AP 12, 16, …, 96. Solve $12+(n-1)\times4=96$: $n-1=21$, so **22 numbers**.

:::skeleton Salary with a fixed yearly increment
**Given:** start ₹3,60,000, increment ₹15,000 a year. <br>**To find:** the year the salary reaches ₹4,50,000.<br>**Solution:** $a=360000$, $d=15000$ [½]<br>$360000+(n-1)\times15000=450000$ [½]<br>$n-1=6$, so $n=7$ [½]<br><mark>In the 7th year</mark> (after 6 increments). [½]
:::

```ng-numerical
id: ap-nth-term
title: A term far down an AP
question: An AP has first term {{a}} and common difference {{d}}. Find its {{n}}th term.
var: a | -20 | 30 | 1
var: d | -7 | 9 | 2
var: n | 15 | 60 | 1
answer: a+(n-1)*d
dp: 0
tol: 0.5
step: $t_n=a+(n-1)d$
step: $t_{ {{n}} }={{a}}+({{n}}-1)\times({{d}})=$ **{{a+(n-1)*d}}**
```

**In one breath:** $t_n=a+(n-1)d$ finds any term, tells which place a number holds (and whether it is a term at all), finds $a$ and $d$ from two terms, and counts numbers in a range such as the multiples of 4.

## Seeing an AP: points on a straight line

Plot the stage number $n$ across and the term $t_n$ up: (1, 3), (2, 5), (3, 7), (4, 9). The points **lie on a straight line**. That is no accident: $t_n=a+(n-1)d=dn+(a-d)$ is a **[[linear polynomial]]** in $n$, exactly like the lines $y=ax+b$ of Chapter 2. The common difference $d$ is the **[[slope]]**: each step right climbs by $d$.

A taxi company charges a booking fee of ₹150 and ₹25 a kilometre. After 1, 2, 3 km the fares are ₹175, ₹200, ₹225: an AP with $a=175$, $d=25$, and $t_n=175+(n-1)25=150+25n$. A 12 km ride costs $150+300=₹450$. The booking fee is where the line would meet the axis at $n=0$.

```ng-graph
id: ap-line
title: The terms of an AP lie on a line
x: n (position) | 0 | 10
y: t (term) | -30 | 60
curve: line through the terms | a + (x - 1)*d
slider: a | first term a | -10 | 20 | 1 | 3
slider: d | common difference d | -6 | 8 | 1 | 2
preset: Tiles 3, 5, 7, … | a=3, d=2
preset: Falling 50, 44, 38, … | a=50, d=-6
note: Only the points at n = 1, 2, 3, … are terms. Raising d tilts the line more steeply; a negative d makes it fall. Changing a slides it up or down.
```

**In one breath:** Plotted against their positions, the terms of an AP lie on a straight line, because $t_n=dn+(a-d)$ is linear in $n$. The common difference is the slope.

## Adding 1 + 2 + 3 + … + n: write it twice

How many cups in a tower of 10 rows (1 + 2 + … + 10)? Adding one by one is slow. Instead write the sum **forwards and backwards** and add the two lines:
$$\begin{aligned}S&=1+2+3+\dots+10\\S&=10+9+8+\dots+1\end{aligned}$$
Every column adds to 11, and there are 10 columns, so $2S=10\times11=110$ and $S=55$.

The same trick works for any $n$: every column is $n+1$ and there are $n$ columns.

:::formula Sum of the first n natural numbers
$$1+2+\dots+n=\frac{n(n+1)}{2}$$
:::

<aside class="side-note"><b>Side note:</b> A favourite story says the young Carl Friedrich Gauss added 1 to 100 this way in seconds. It may well be true, but the first account, written after he died, does not give the numbers; "1 to 100" was added by later retellings.</aside>

The picture of the proof: two copies of the staircase 1, 2, …, 6, one turned round, fill a 6 × 7 rectangle.

```ng-figure
id: staircase-sum
title: Two staircases make a rectangle
svg:
<svg viewBox="0 0 260 128" role="img" aria-label="Two staircases of 1, 2, 3, 4, 5, 6 squares, one shaded and one turned round, fit together into a rectangle of 6 rows and 7 columns" fill="none" stroke="currentColor" stroke-width="1"><rect x="70" y="14" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="86" y="14" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="102" y="14" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="118" y="14" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="134" y="14" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="150" y="14" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="166" y="14" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="70" y="30" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="86" y="30" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="102" y="30" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="118" y="30" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="134" y="30" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="150" y="30" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="166" y="30" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="70" y="46" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="86" y="46" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="102" y="46" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="118" y="46" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="134" y="46" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="150" y="46" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="166" y="46" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="70" y="62" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="86" y="62" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="102" y="62" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="118" y="62" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="134" y="62" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="150" y="62" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="166" y="62" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="70" y="78" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="86" y="78" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="102" y="78" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="118" y="78" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="134" y="78" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="150" y="78" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="166" y="78" width="16" height="16" class="uf" fill-opacity="0.18"/><rect x="70" y="94" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="86" y="94" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="102" y="94" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="118" y="94" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="134" y="94" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="150" y="94" width="16" height="16" fill="#E0B400" fill-opacity="0.55"/><rect x="166" y="94" width="16" height="16" class="uf" fill-opacity="0.18"/><path d="M70,14 H86 V30 H102 V46 H118 V62 H134 V78 H150 V94 H166 V110 H182" class="u" stroke-width="2.5"/><g fill="currentColor" stroke="none"><text x="126" y="126" font-size="11" text-anchor="middle">7 columns</text><text x="62" y="66" font-size="11" text-anchor="end">6 rows</text></g></svg>
caption: Two copies of 1 + 2 + … + 6 fill a 6 × 7 rectangle, so 2 × (1 + 2 + … + 6) = 6 × 7 = 42 and the sum is 21.
part: 78, 90 | Shaded staircase | Rows of 1, 2, 3, 4, 5, 6 squares: the sum we want.
part: 174, 30 | Second staircase, turned round | The same sum again, fitting the gap.
```

```ng-draw
id: draw-staircase
title: Draw the two-staircase proof
svg: ref: notes#staircase-sum
time: 4
```

```ng-derive
id: derive-sum-n
title: Prove 1 + 2 + … + n = n(n + 1)/2
prompt: Write the sum $S=1+2+\dots+n$ forwards and backwards, add, and find $S$. Use it to find $1+2+\dots+50$.
time: 5
check: Write $S$ forwards and $S=n+(n-1)+\dots+1$ backwards | 1
check: Each column adds to $n+1$, and there are $n$ columns | 1
check: $2S=n(n+1)$, so $S=\dfrac{n(n+1)}{2}$ | 1
check: $1+\dots+50=\dfrac{50\times51}{2}=1275$ | 1
```

```ng-mnemonic
id: pair-the-ends
title: Adding a long run of numbers
trick: **"First plus last, times how many, halved."**
meaning: Pair the ends: each pair makes first + last, and there are $n$ numbers, so the sum is $\dfrac{n(\text{first}+\text{last})}{2}$.
prompt: How do you add 30 + 31 + … + 70 quickly?
```

**In one breath:** Write $1+2+\dots+n$ forwards and backwards: each column makes $n+1$ and there are $n$ columns, so the sum is $\tfrac{n(n+1)}{2}$. Two staircases filling an $n\times(n+1)$ rectangle show the same thing.

## Using the sum: triangular numbers and runs of numbers

<aside class="discovery"><span class="discovery__kicker">Discovery · Kusumapura (Patna), 499 CE</span><b class="discovery__title">Āryabhaṭa's rule for a sum</b><p>In the mathematics chapter of his <i>Āryabhaṭīya</i>, Āryabhaṭa gave rules for adding numbers that rise by equal steps. One of them says: take the first and last terms, halve their sum to get the average, and multiply by the number of terms. It is the oldest known written statement of the rule in this section.</p><p class="discovery__why"><b>Why it matters here:</b> "average times how many" is the pairing trick said in words.</p></aside>

The $n$th **[[triangular number]]** is $1+2+\dots+n$, so $t_n=\tfrac{n(n+1)}{2}$. A stack of cans 15 rows high (1 on top) holds $\tfrac{15\times16}{2}=120$ cans; the 12th triangular number is 78.

A sum that does not start at 1 is a difference of two sums. For $30+31+\dots+70$, add 1 to 70 and take away 1 to 29:
$$S_{70}-S_{29}=\frac{70\times71}{2}-\frac{29\times30}{2}$$
$$=2485-435=2050$$
Check with the pairing rule: 41 numbers, average $\tfrac{30+70}{2}=50$, so $41\times50=2050$ ✓.

The pairing rule works for **any AP**, because its terms also rise in equal steps. The two-digit multiples of 4 (12, 16, …, 96, 22 numbers) add up to $22\times\tfrac{12+96}{2}=22\times54=1188$.

:::tip Count the terms with +1
From 30 to 70 there are $70-30+1=41$ numbers, not 40. Forgetting the +1 is the commonest slip.
:::

```ng-numerical
id: sum-of-a-run
title: Add a run of numbers
question: Find {{m}} + {{m+1}} + … + {{n}}.
var: m | 11 | 40 | 1
var: n | 55 | 99 | 1
answer: n*(n+1)/2-(m-1)*m/2
dp: 0
tol: 0.5
step: $S_{ {{n}} }-S_{ {{m-1}} }=\dfrac{ {{n}}\times{{n+1}} }{2}-\dfrac{ {{m-1}}\times{{m}} }{2}$
step: $={{n*(n+1)/2}}-{{(m-1)*m/2}}=$ **{{n*(n+1)/2-(m-1)*m/2}}**
```

**In one breath:** Triangular numbers are $\tfrac{n(n+1)}{2}$. A run that starts later is a difference of two such sums, and any AP adds up to (number of terms) × (first + last) ÷ 2, Āryabhaṭa's rule.

## Geometric progressions: multiply by the same number

Fold a sheet of paper in half: 2 layers. Fold again: 4. Then 8, 16, 32. Each fold **doubles** the layers; nothing is added, everything is multiplied.

A sequence in which **each term is the one before multiplied by the same number** is a **[[geometric progression]]** (GP). The fixed multiplier is the **[[common ratio]]** $r$:
$$a,\ ar,\ ar^2,\ ar^3,\ \dots$$

:::formula nth term of a GP
$$t_n=ar^{n-1}$$
$a$ = first term, $r=\dfrac{t_2}{t_1}$ = common ratio; recursively $t_n=r\,t_{n-1}$.
:::

To test for a GP, **divide** each term by the one before. For 8, 6, $\tfrac92$, $\tfrac{27}{8}$: $\tfrac68=\tfrac34$, $\tfrac{9/2}{6}=\tfrac34$, $\tfrac{27/8}{9/2}=\tfrac34$. All equal, so it is a GP with $a=8$, $r=\tfrac34$:
$$t_n=8\left(\tfrac34\right)^{n-1}$$
The ratio can be negative: 6, −12, 24, −48 has $r=-2$, so the signs take turns. In 2, 6, 12, 20 the ratios are 3, 2, $\tfrac53$: neither a GP nor (differences 4, 6, 8) an AP.

```ng-mnemonic
id: ap-adds-gp-multiplies
title: AP or GP?
trick: **"A for Add, G for Grow by times."**
meaning: An AP adds the same $d$ (check differences); a GP multiplies by the same $r$ (check ratios).
prompt: Which test, differences or ratios, shows that 5, 15, 45 is a GP?
```

```ng-fill
id: gp-or-not
title: AP, GP or neither?
cols: Sequence | Type | d or r
row: 5, 15, 45, 135 | [[GP]] | [[r = 3]]
row: 81, 27, 9, 3 | [[GP]] | [[r = ⅓]]
row: 3, −6, 12, −24 | [[GP]] | [[r = −2]]
row: 4, 9, 14, 19 | [[AP]] | [[d = 5]]
row: 1, 2, 4, 7 | [[neither]] | [[differences 1, 2, 3]]
```

**In one breath:** A GP multiplies by the same ratio $r$ at every step: $a, ar, ar^2, \dots$, so $t_n=ar^{n-1}$. Divide consecutive terms to find $r$; it may be a fraction or negative.

## Using the nth term of a GP

**Which term is it?** In 3, 6, 12, …, which term is 768? $3\times2^{n-1}=768$ gives $2^{n-1}=256=2^8$, so $n-1=8$ and **768 is the 9th term**. Match powers of the same base; this is where knowing $2^8=256$, $3^5=243$ and $5^4=625$ pays off.

**A later term from an earlier one.** If the 6th term is 160 and $r=2$, the 10th term is four steps on: $160\times2^4=2560$. You do not need $a$.

**The first term from a later one.** If the 6th term is 96 and $r=2$: $a\times2^5=96$, so $a=3$, and the 9th term is $3\times2^8=768$.

:::tip Power is n − 1, not n
The first term has no factor of $r$, so the $n$th term has $r^{n-1}$. In 3, 6, 12, … the 4th term is $3\times2^3=24$, not $3\times2^4$.
:::

```ng-numerical
id: gp-nth-term
title: A term of a GP
question: A GP has first term {{a}} and common ratio {{r}}. Find its {{n}}th term.
var: a | 2 | 9 | 1
var: r | 2 | 4 | 1
var: n | 5 | 9 | 1
answer: a*r^(n-1)
dp: 0
tol: 0.5
step: $t_n=ar^{n-1}$
step: $t_{ {{n}} }={{a}}\times{{r}}^{ {{n-1}} }=$ **{{a*r^(n-1)}}**
```

**In one breath:** With $t_n=ar^{n-1}$ you find terms, find which place a number holds by matching powers, and step from one term to another by multiplying by $r$ for each place moved.

## Seeing a GP: growth, decay and a bouncing ball

Plot a GP against $n$ and the points **do not lie on a line**: 1, 2, 4, 8, 16 bends upward faster and faster.

<figure class="fig" id="ap-gp-points">
<svg viewBox="0 0 300 126" role="img" aria-label="Left: the terms of an AP plotted against n lie on a straight line. Right: the terms of a GP lie on a curve that bends upward" fill="none" stroke="currentColor" stroke-width="1.2"><path d="M20,100 H140 M20,100 V20"/><path d="M40.0,92.9 L120.0,74.1" class="u" stroke-dasharray="4 3"/><circle cx="40.0" cy="92.9" r="3.5" fill="#E0B400" stroke="none"/><circle cx="60.0" cy="88.2" r="3.5" fill="#E0B400" stroke="none"/><circle cx="80.0" cy="83.5" r="3.5" fill="#E0B400" stroke="none"/><circle cx="100.0" cy="78.8" r="3.5" fill="#E0B400" stroke="none"/><circle cx="120.0" cy="74.1" r="3.5" fill="#E0B400" stroke="none"/><path d="M160,100 H280 M160,100 V20"/><path d="M180.0,95.3 L200.0,90.6 L220.0,81.2 L240.0,62.4 L260.0,24.7" class="u" stroke-dasharray="4 3"/><circle cx="180.0" cy="95.3" r="3.5" fill="#E0B400" stroke="none"/><circle cx="200.0" cy="90.6" r="3.5" fill="#E0B400" stroke="none"/><circle cx="220.0" cy="81.2" r="3.5" fill="#E0B400" stroke="none"/><circle cx="240.0" cy="62.4" r="3.5" fill="#E0B400" stroke="none"/><circle cx="260.0" cy="24.7" r="3.5" fill="#E0B400" stroke="none"/><g fill="currentColor" stroke="none"><text x="80" y="118" font-size="10" text-anchor="middle">AP 3, 5, 7, 9, 11</text><text x="220" y="118" font-size="10" text-anchor="middle">GP 1, 2, 4, 8, 16</text></g></svg>
<figcaption>The terms of an AP rise in equal steps along a straight line; the terms of a GP rise by equal factors along a curve that bends upward.</figcaption>
</figure>

When $r>1$ a GP shows **[[exponential growth]]**: a colony of bacteria doubling every hour goes from 30 to 60, 120, 240, … and is $30\times2^{n}$ after $n$ hours. When $0<r<1$ the terms shrink by the same fraction each time. A dose of 400 mg of a medicine whose amount in the blood halves every 6 hours leaves 200, 100, 50, 25 mg: after 24 hours, only $\tfrac1{16}$ is left. This is why many tablets are taken at regular hours.

A ball dropped from 20 m that rises to $\tfrac45$ of its height each bounce reaches 16, 12.8, 10.24, 8.19 m, …: a GP with $a=16$, $r=0.8$. It first fails to rise above 10 m (half the drop) on the **4th** bounce.

<figure class="fig" id="bouncing-ball">
<svg viewBox="0 0 300 130" role="img" aria-label="Bar chart of a ball dropped from 20 m rising to 16, 12.8, 10.24, 8.19 and 6.55 m on its first five bounces" fill="none" stroke="currentColor" stroke-width="1"><rect x="40" y="20.0" width="22" height="92.0" fill="#E0B400" fill-opacity="0.6"/><g fill="currentColor" stroke="none"><text x="51" y="16" font-size="10" text-anchor="middle">20</text><text x="51" y="126" font-size="10" text-anchor="middle">drop</text></g><rect x="82" y="38.4" width="22" height="73.6" class="uf" fill-opacity="0.35"/><g fill="currentColor" stroke="none"><text x="93" y="34.4" font-size="10" text-anchor="middle">16</text><text x="93" y="126" font-size="10" text-anchor="middle">b1</text></g><rect x="124" y="53.1" width="22" height="58.9" class="uf" fill-opacity="0.35"/><g fill="currentColor" stroke="none"><text x="135" y="49.12" font-size="10" text-anchor="middle">12.8</text><text x="135" y="126" font-size="10" text-anchor="middle">b2</text></g><rect x="166" y="64.9" width="22" height="47.1" class="uf" fill-opacity="0.35"/><g fill="currentColor" stroke="none"><text x="177" y="60.896" font-size="10" text-anchor="middle">10.24</text><text x="177" y="126" font-size="10" text-anchor="middle">b3</text></g><rect x="208" y="74.3" width="22" height="37.7" class="uf" fill-opacity="0.35"/><g fill="currentColor" stroke="none"><text x="219" y="70.3168" font-size="10" text-anchor="middle">8.19</text><text x="219" y="126" font-size="10" text-anchor="middle">b4</text></g><rect x="250" y="81.9" width="22" height="30.1" class="uf" fill-opacity="0.35"/><g fill="currentColor" stroke="none"><text x="261" y="77.8534" font-size="10" text-anchor="middle">6.55</text><text x="261" y="126" font-size="10" text-anchor="middle">b5</text></g><path d="M30,112 H292"/></svg>
<figcaption>Bounce heights of a ball dropped from 20 m: each is 4/5 of the one before, a GP with r = 0.8.</figcaption>
</figure>

```ng-graph
id: add-vs-multiply
title: The race: adding vs multiplying
x: n (step) | 1 | 12
y: value | 0 | 200
curve: AP: 4 + (n − 1)d | 4 + (x - 1)*d
curve: GP: 4 × r^(n − 1) | 4*r^(x - 1)
slider: d | common difference d | 1 | 20 | 1 | 10
slider: r | common ratio r | 0.5 | 2 | 0.05 | 1.5
preset: Add 10 vs ×1.5 | d=10, r=1.5
preset: Halving | d=5, r=0.5
note: Both start at 4. With any ratio above 1 the GP falls behind at first but overtakes the AP in the end, however large d is. With r below 1 the GP sinks towards 0.
```

```ng-numerical
id: ball-bounce
title: How high after a few bounces?
question: A ball is dropped from {{h}} m and each bounce rises to {{p}}% of the height before. How high does it rise on the {{k}}th bounce?
var: h | 10 | 50 | 5
var: p | 50 | 90 | 10
var: k | 2 | 5 | 1
answer: h*(p/100)^k
dp: 2
tol: 1
step: Heights form a GP with $a={{h}}\times{{p/100}}$ and $r={{p/100}}$
step: $h_{ {{k}} }={{h}}\times({{p/100}})^{ {{k}} }=$ **{{h*(p/100)^k:2}} m**
```

**In one breath:** GP terms plotted against $n$ lie on a curve, not a line. With $r>1$ they grow faster and faster (doubling bacteria) and always overtake an AP; with $0<r<1$ they shrink towards 0 (a medicine halving, a bouncing ball).

## Fractals: a triangle with more and more holes

Start with a black equilateral triangle (Stage 0). Join the **[[midpoints|midpoint]]** of its sides to make four smaller triangles and remove the middle one (Stage 1). Do the same to each black triangle that is left, again and again. The result is the **[[Sierpiński triangle|sierpinski-triangle]]**, a **[[fractal]]**: zoom into any corner and you see the whole pattern again.

<aside class="discovery"><span class="discovery__kicker">Discovery · Warsaw, 1915</span><b class="discovery__title">A curve full of holes</b><p>The Polish mathematician Wacław Sierpiński (1882–1969) described this triangle in 1915 as a strange shape: made of endlessly many pieces, yet with no area left at all. A year later he described a square version, the Sierpiński carpet.</p><p class="discovery__why"><b>Why it matters here:</b> the count of pieces and the area left are two GPs, one growing and one shrinking.</p></aside>

```ng-figure
id: sierpinski-stages
title: The Sierpiński triangle, stages 0 to 3
svg:
<svg viewBox="0 0 316 122" role="img" aria-label="Sierpinski triangle, stages 0 to 3, with 1, 3, 9 and 27 black triangles" fill="none" stroke="currentColor"><g class="uf" stroke="currentColor" stroke-width="0.6"><path d="M8.0,84.0 L74.0,84.0 L41.0,26.8 Z"/></g><g class="uf" stroke="currentColor" stroke-width="0.6"><path d="M86.0,84.0 L119.0,84.0 L102.5,55.4 Z"/><path d="M119.0,84.0 L152.0,84.0 L135.5,55.4 Z"/><path d="M102.5,55.4 L135.5,55.4 L119.0,26.8 Z"/></g><g class="uf" stroke="currentColor" stroke-width="0.6"><path d="M164.0,84.0 L180.5,84.0 L172.2,69.7 Z"/><path d="M180.5,84.0 L197.0,84.0 L188.8,69.7 Z"/><path d="M172.2,69.7 L188.8,69.7 L180.5,55.4 Z"/><path d="M197.0,84.0 L213.5,84.0 L205.2,69.7 Z"/><path d="M213.5,84.0 L230.0,84.0 L221.8,69.7 Z"/><path d="M205.2,69.7 L221.8,69.7 L213.5,55.4 Z"/><path d="M180.5,55.4 L197.0,55.4 L188.8,41.1 Z"/><path d="M197.0,55.4 L213.5,55.4 L205.2,41.1 Z"/><path d="M188.8,41.1 L205.2,41.1 L197.0,26.8 Z"/></g><g class="uf" stroke="currentColor" stroke-width="0.6"><path d="M242.0,84.0 L250.2,84.0 L246.1,76.9 Z"/><path d="M250.2,84.0 L258.5,84.0 L254.4,76.9 Z"/><path d="M246.1,76.9 L254.4,76.9 L250.2,69.7 Z"/><path d="M258.5,84.0 L266.8,84.0 L262.6,76.9 Z"/><path d="M266.8,84.0 L275.0,84.0 L270.9,76.9 Z"/><path d="M262.6,76.9 L270.9,76.9 L266.8,69.7 Z"/><path d="M250.2,69.7 L258.5,69.7 L254.4,62.6 Z"/><path d="M258.5,69.7 L266.8,69.7 L262.6,62.6 Z"/><path d="M254.4,62.6 L262.6,62.6 L258.5,55.4 Z"/><path d="M275.0,84.0 L283.2,84.0 L279.1,76.9 Z"/><path d="M283.2,84.0 L291.5,84.0 L287.4,76.9 Z"/><path d="M279.1,76.9 L287.4,76.9 L283.2,69.7 Z"/><path d="M291.5,84.0 L299.8,84.0 L295.6,76.9 Z"/><path d="M299.8,84.0 L308.0,84.0 L303.9,76.9 Z"/><path d="M295.6,76.9 L303.9,76.9 L299.8,69.7 Z"/><path d="M283.2,69.7 L291.5,69.7 L287.4,62.6 Z"/><path d="M291.5,69.7 L299.8,69.7 L295.6,62.6 Z"/><path d="M287.4,62.6 L295.6,62.6 L291.5,55.4 Z"/><path d="M258.5,55.4 L266.8,55.4 L262.6,48.3 Z"/><path d="M266.8,55.4 L275.0,55.4 L270.9,48.3 Z"/><path d="M262.6,48.3 L270.9,48.3 L266.8,41.1 Z"/><path d="M275.0,55.4 L283.2,55.4 L279.1,48.3 Z"/><path d="M283.2,55.4 L291.5,55.4 L287.4,48.3 Z"/><path d="M279.1,48.3 L287.4,48.3 L283.2,41.1 Z"/><path d="M266.8,41.1 L275.0,41.1 L270.9,34.0 Z"/><path d="M275.0,41.1 L283.2,41.1 L279.1,34.0 Z"/><path d="M270.9,34.0 L279.1,34.0 L275.0,26.8 Z"/></g><g fill="currentColor" stroke="none"><text x="41" y="100" font-size="11" text-anchor="middle">Stage 0</text><text x="119" y="100" font-size="11" text-anchor="middle">Stage 1</text><text x="197" y="100" font-size="11" text-anchor="middle">Stage 2</text><text x="275" y="100" font-size="11" text-anchor="middle">Stage 3</text><text x="41" y="114" font-size="10" text-anchor="middle">1 black</text><text x="119" y="114" font-size="10" text-anchor="middle">3 black</text><text x="197" y="114" font-size="10" text-anchor="middle">9 black</text><text x="275" y="114" font-size="10" text-anchor="middle">27 black</text></g></svg>
caption: Each black triangle is replaced by three half-size copies: 1, 3, 9, 27 black triangles, while the black area falls to 3/4 of what it was each time.
part: 41, 60 | Stage 0 | One black triangle, area 1 unit.
part: 119, 74 | Hole cut at stage 1 | The middle quarter removed: area left $\tfrac34$.
part: 172, 79 | One of 9 small triangles | Stage 2: $3^2=9$ triangles, area $\left(\tfrac34\right)^2=\tfrac{9}{16}$.
```

The number of black triangles is 1, 3, 9, 27, 81, …: a GP with $r=3$, so $3^n$ at stage $n$ (counting from stage 0). Each stage keeps $\tfrac34$ of the black area, so the area is 1, $\tfrac34$, $\tfrac{9}{16}$, $\tfrac{27}{64}$, …, that is $\left(\tfrac34\right)^n$. At stage 4 there are 81 triangles but only $\tfrac{81}{256}\approx0.32$ of the area. The pieces multiply while the area shrinks towards 0.

Fractals are everywhere [[self-similar|self-similarity]] shapes appear: a cauliflower floret looks like a small cauliflower, and the branching of the airways in our lungs and of blood vessels repeats at smaller and smaller scales.

```ng-draw
id: draw-sierpinski
title: Draw the Sierpiński triangle to stage 2
svg: ref: notes#sierpinski-stages
time: 5
```

```ng-fill
id: carpet-check
title: The square version: Sierpiński carpet
cols: Stage | Squares left | Area left
row: 0 | 1 | 1
row: 1 | [[8]] | [[8⁄9]]
row: 2 | [[64]] | [[64⁄81]]
row: n | [[8ⁿ]] | [[(8⁄9)ⁿ]]
```

<aside class="side-note admin-link"><b>Watch on YouTube:</b> <a href="https://www.youtube.com/watch?v=FnRhnZbDprE">A 1.58-Dimensional Object</a> · Numberphile. How the Sierpiński triangle is built and why it is called 1.58-dimensional (that part is beyond Class 9). Draw stage 3 on paper and count its shaded triangles. <i>Opens YouTube in a new tab.</i></aside>

**In one breath:** The Sierpiński triangle replaces each black triangle by three half-size ones: the count grows as $3^n$ while the black area shrinks as $\left(\tfrac34\right)^n$, two GPs from one picture.

## Going further (enrichment, not assessed)

The book's starred problems stretch these ideas; they are good puzzles for paper but not exam content.

**A recursive rule in disguise.** $t_1=2$, $t_{n+1}=3t_n-2$ gives 2, 4, 10, 28, 82, …. Subtract 1 from each: 1, 3, 9, 27, 81, a GP. So $t_n=3^{n-1}+1$, and you can find which term is 730 without listing: $3^{n-1}=729=3^6$, $n=7$.

**Sums of consecutive numbers.** 45 can be written as a sum of consecutive natural numbers in several ways: $22+23$, $14+15+16$, $7+8+9+10+11$, $5+6+\dots+10$, $1+2+\dots+9$. Each is (number of terms) × (average) = 45.

**Three terms of a GP.** If three numbers are in GP, the middle one squared equals the product of the other two: in 4, 12, 36, $12^2=144=4\times36$.

**Doubling sums.** Add the terms of 1, 2, 4, 8, …: 1, 3, 7, 15, 31. Each total is one less than the next power of 2: $1+2+4+\dots+2^{n-1}=2^n-1$.

```ng-explain
id: doubling-sum
prompt: In three lines, explain why 1 + 2 + 4 + 8 + 16 = 31 by adding 1 to the sum.
lines: 3
answer: 1 + 1 = 2, then 2 + 2 = 4, then 4 + 4 = 8, 8 + 8 = 16 and 16 + 16 = 32. So the sum plus 1 is 32 and the sum is 31 = 2⁵ − 1.
```

**In one breath:** Some recursive rules turn into a GP after a small shift; runs of consecutive numbers are (count) × (average); in a GP the middle term squared is the product of its neighbours; and $1+2+4+\dots+2^{n-1}=2^n-1$.
