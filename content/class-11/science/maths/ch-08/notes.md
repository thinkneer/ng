# Ch 8 · Sequences and Series

Savings, bacteria, a bouncing ball, a pill a day: in each of them numbers follow one another by a fixed step. One question opens them all: **what do I multiply by to get the next one, and how many times?**

*Read beside the book:* [NCERT Mathematics Class 11, Chapter 8](https://ncert.nic.in/textbook.php?kemh1=8-14). The italic line under a heading names the place there. In the drawings gold belongs to **multiplying**: the step r, and the mean it leads to.

:::tip You need from earlier
- **Arithmetic progressions**: ${a_n=a+(n-1)d}$ and ${S_n=\frac n2(a+l)}$ (Class 10).
- **Laws of powers**, also with fractions and negative numbers (Class 9).
- **Functions** and their domain (Ch 2).
- **Quadratic equations** by factors (Class 10).
:::

## Six puzzles to settle

*NCERT 8.1*

<figure class="fig" id="six">
<svg viewBox="0 0 340 172" role="img" aria-label="Six small question cards" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="6" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="16" y="23" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">1</text><text x="58" y="48" font-size="13.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">42 folds</text><text x="58" y="68" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">how thick?</text><rect x="118" y="6" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="128" y="23" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">2</text><text x="170" y="48" font-size="13.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1, 2, 4, 8, …</text><text x="170" y="68" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">64 squares</text><rect x="230" y="6" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="240" y="23" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">3</text><text x="282" y="48" font-size="13.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a ball of 10 m</text><text x="282" y="68" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">path for ever?</text><rect x="6" y="90" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="16" y="107" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">4</text><text x="58" y="132" font-size="13.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">0.999…</text><text x="58" y="152" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">less than 1?</text><rect x="118" y="90" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="128" y="107" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">5</text><text x="170" y="132" font-size="13.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">+60 %, −40 %</text><text x="170" y="152" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">up or down?</text><rect x="230" y="90" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="240" y="107" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">6</text><text x="282" y="132" font-size="13.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a pill a day</text><text x="282" y="152" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">more and more?</text></svg>
<figcaption>Six small questions. Guess first.</figcaption>
</figure>

1. A sheet of paper is 0.1 mm thick. You fold it 42 times. Is the pile as high as a house, a mountain, or more?
2. One grain on the first square of a chessboard, two on the second, four on the third. Which holds more: the last square, or all 63 before it?
3. A ball falls from 10 m and always bounces back to 60 % of its height. Does its path grow for ever?
4. Is 0.999… a little less than 1?
5. Savings grow by 60 % in one year and lose 40 % in the next. Are you up or down?
6. You take a tablet every day. A quarter of the medicine is still there the next morning. Does it pile up for ever?

```ng-explain
id: six-guess
prompt: On paper, write 1 to 6 with a guess for each. Leave a line free under every guess.
lines: 3
answer: Keep the page. The last section returns to all six.
```

**In one breath:** One kind of step, multiplying, hides behind all six.

## A list with an order

*NCERT 8.2*

A [[sequence]] is a list in which every number has its place. The numbers are its [[terms|term]]. The small [[subscript]] tells the place: ${a_4}$ is the fourth term.

<figure class="fig" id="places">
<svg viewBox="0 0 340 140" role="img" aria-label="Places 1 to 5 above, the terms 3, 6, 12, 24, 48 below" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="6" y="28" font-size="12" text-anchor="start" fill="currentColor" stroke="none">place n</text><text x="6" y="116" font-size="12" text-anchor="start" fill="currentColor" stroke="none">term</text><text x="76" y="28" font-size="14" text-anchor="middle" class="uf" stroke="none" font-weight="700">1</text><path d="M76,38 V82"  stroke-opacity="0.45"/><path d="M72,76 L76,84 L80,76"  stroke-opacity="0.6"/><rect x="57" y="92" width="38" height="36" rx="5" class="uf" fill-opacity="0.22" stroke="none"/><rect x="57" y="92" width="38" height="36" rx="5"/><text x="76" y="115" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><text x="122" y="28" font-size="14" text-anchor="middle" class="uf" stroke="none" font-weight="700">2</text><path d="M122,38 V82"  stroke-opacity="0.45"/><path d="M118,76 L122,84 L126,76"  stroke-opacity="0.6"/><rect x="103" y="92" width="38" height="36" rx="5" class="uf" fill-opacity="0.22" stroke="none"/><rect x="103" y="92" width="38" height="36" rx="5"/><text x="122" y="115" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">6</text><text x="168" y="28" font-size="14" text-anchor="middle" class="uf" stroke="none" font-weight="700">3</text><path d="M168,38 V82"  stroke-opacity="0.45"/><path d="M164,76 L168,84 L172,76"  stroke-opacity="0.6"/><rect x="149" y="92" width="38" height="36" rx="5" class="uf" fill-opacity="0.22" stroke="none"/><rect x="149" y="92" width="38" height="36" rx="5"/><text x="168" y="115" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">12</text><text x="214" y="28" font-size="14" text-anchor="middle" class="uf" stroke="none" font-weight="700">4</text><path d="M214,38 V82"  stroke-opacity="0.45"/><path d="M210,76 L214,84 L218,76"  stroke-opacity="0.6"/><rect x="195" y="92" width="38" height="36" rx="5" class="uf" fill-opacity="0.22" stroke="none"/><rect x="195" y="92" width="38" height="36" rx="5"/><text x="214" y="115" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">24</text><text x="260" y="28" font-size="14" text-anchor="middle" class="uf" stroke="none" font-weight="700">5</text><path d="M260,38 V82"  stroke-opacity="0.45"/><path d="M256,76 L260,84 L264,76"  stroke-opacity="0.6"/><rect x="241" y="92" width="38" height="36" rx="5" class="uf" fill-opacity="0.22" stroke="none"/><rect x="241" y="92" width="38" height="36" rx="5"/><text x="260" y="115" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">48</text><text x="306" y="28" font-size="14" text-anchor="middle" class="uf" stroke="none" font-weight="700">…</text><path d="M306,38 V82"  stroke-opacity="0.45"/><path d="M302,76 L306,84 L310,76"  stroke-opacity="0.6"/><rect x="287" y="92" width="38" height="36" rx="5" class="uf" fill-opacity="0.22" stroke="none"/><rect x="287" y="92" width="38" height="36" rx="5"/><text x="306" y="115" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">…</text></svg>
<figcaption>Each place has exactly one term: a₁ = 3, a₂ = 6, a₃ = 12.</figcaption>
</figure>

Put in a place, get one number: a sequence is a [[function]] whose [[domain]] is the set of natural numbers, or its first few. With a last term the sequence is [[finite|finite-sequence]], without one [[infinite|infinite-sequence]].

:::tip Place or number?
In 3, 6, 12, 24 the number 4 is the *place* and 24 the *term*. So ${n=4}$ and ${a_4=24}.$
:::

```ng-explain
id: check-places
prompt: Look at 5, 10, 15, … , 60. Is it finite? What are a₃ and the number of terms?
lines: 2
answer: Finite, because it has a last term. a₃ = 15. There are 60 ÷ 5 = 12 terms.
```

**In one breath:** A sequence gives every place n one term aₙ.

## Two kinds of rule

*NCERT 8.2 and 8.3, Examples 1 to 3 · Exercise 8.1*

**A formula** jumps straight to any place. From ${a_n=n^2+1}$ you get ${a_{10}=101}$ at once.

**A [[recurrence relation|recurrence-relation]]** tells you how to get from one term to the next, plus where to start: ${a_1=3}$ and ${a_n=2a_{n-1}}$ give 3, 6, 12, 24. For the tenth term you must walk through the other nine.

The most famous one adds the last *two* terms: ${F_1=F_2=1}$ and ${F_n=F_{n-1}+F_{n-2}}.$

<figure class="fig" id="fib">
<svg viewBox="0 0 340 164" role="img" aria-label="Squares of side 1, 1, 2, 3, 5 and 8 fit into one rectangle" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="53" y="10" width="144" height="144" rx="0" class="uf" fill-opacity="0.1" stroke="none"/><rect x="53" y="10" width="144" height="144" rx="0"/><text x="125" y="87" font-size="30" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">8</text><rect x="197" y="10" width="90" height="90" rx="0" class="uf" fill-opacity="0.16" stroke="none"/><rect x="197" y="10" width="90" height="90" rx="0"/><text x="242" y="60" font-size="24" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">5</text><rect x="233" y="100" width="54" height="54" rx="0" class="uf" fill-opacity="0.24" stroke="none"/><rect x="233" y="100" width="54" height="54" rx="0"/><text x="260" y="132" font-size="19" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><rect x="197" y="118" width="36" height="36" rx="0" class="uf" fill-opacity="0.32" stroke="none"/><rect x="197" y="118" width="36" height="36" rx="0"/><text x="215" y="141" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">2</text><rect x="197" y="100" width="18" height="18" rx="0" class="uf" fill-opacity="0.42" stroke="none"/><rect x="197" y="100" width="18" height="18" rx="0"/><text x="206" y="113.5" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><rect x="215" y="100" width="18" height="18" rx="0" class="uf" fill-opacity="0.42" stroke="none"/><rect x="215" y="100" width="18" height="18" rx="0"/><text x="224" y="113.5" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text></svg>
<figcaption>The Fibonacci numbers 1, 1, 2, 3, 5, 8 as squares. The next square has side 5 + 8 = 13.</figcaption>
</figure>

Indian writers on verse, Virahanka among them, knew these numbers centuries before Fibonacci.

Some lists have no handy formula at all. The prime numbers 2, 3, 5, 7, 11, … are one: you can only describe them.

```ng-fill
id: rule-fill
title: First three terms
cols: Rule | Terms
row: ${a_n=3n-1}$ | [[2, 5, 8]]
row: ${a_n=\dfrac{n}{n+2}}$ | [[${\frac13,\ \frac12,\ \frac35}$]]
row: ${a_n=(-1)^{n-1}\,n^2}$ | [[1, −4, 9]]
row: ${a_1=1,\ a_n=3a_{n-1}+1}$ | [[1, 4, 13]]
```

**In one breath:** A formula jumps, a recurrence walks.

## From list to sum

*NCERT 8.3*

Put plus signs between the terms and you have a [[series]]: 3 + 6 + 12 + 24. The list is the sequence; the written addition is the series; 45 is its **sum**.

Long additions get a short name with the Greek letter sigma:

$$\sum_{k=1}^{4}3\cdot2^{k-1}=3+6+12+24$$

Read it aloud: “add up ${3\cdot2^{k-1}}$ for k from 1 to 4”. The letter k only counts. Any other letter does the same work.

${S_n}$ means the sum of the first n terms. So ${S_1=3}{,}$ ${S_2=9}{,}$ ${S_3=21}.$

:::formula A term from two sums
$$a_n=S_n-S_{n-1}\quad(n\ge2)$$
and ${a_1=S_1}$
:::

```ng-explain
id: check-sigma
prompt: Write out and add: the sum of k² + 1 for k from 1 to 4. Then: Sₙ = n² + n. Find a₅.
lines: 3
answer: 2 + 5 + 10 + 17 = 34. And a₅ = S₅ − S₄ = 30 − 20 = 10.
```

**In one breath:** Sequence is the list, series the addition, Sₙ the total so far.

## Add or multiply

*NCERT 8.1 and 8.4*

Both rows start with 3. In the upper one you always add, in the lower one you always multiply.

<figure class="fig" id="twosteps">
<svg viewBox="0 0 340 190" role="img" aria-label="Adding 3 gives 3, 6, 9, 12, 15. Multiplying by 2 gives 3, 6, 12, 24, 48" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="4" y="75" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none">add 3</text><rect x="71" y="54" width="38" height="32" rx="5" class="uf" fill-opacity="0.14" stroke="none"/><rect x="71" y="54" width="38" height="32" rx="5"/><text x="90" y="76" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><path d="M94,50 Q118,28 142,50" class="u" stroke-width="2.2"/><path d="M142,50 L133.4,47.4" class="u" stroke-width="2.2"/><path d="M142,50 L138.7,41.6" class="u" stroke-width="2.2"/><text x="118" y="32" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">+3</text><rect x="127" y="54" width="38" height="32" rx="5" class="uf" fill-opacity="0.14" stroke="none"/><rect x="127" y="54" width="38" height="32" rx="5"/><text x="146" y="76" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">6</text><path d="M150,50 Q174,28 198,50" class="u" stroke-width="2.2"/><path d="M198,50 L189.4,47.4" class="u" stroke-width="2.2"/><path d="M198,50 L194.7,41.6" class="u" stroke-width="2.2"/><text x="174" y="32" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">+3</text><rect x="183" y="54" width="38" height="32" rx="5" class="uf" fill-opacity="0.14" stroke="none"/><rect x="183" y="54" width="38" height="32" rx="5"/><text x="202" y="76" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">9</text><path d="M206,50 Q230,28 254,50" class="u" stroke-width="2.2"/><path d="M254,50 L245.4,47.4" class="u" stroke-width="2.2"/><path d="M254,50 L250.7,41.6" class="u" stroke-width="2.2"/><text x="230" y="32" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">+3</text><rect x="239" y="54" width="38" height="32" rx="5" class="uf" fill-opacity="0.14" stroke="none"/><rect x="239" y="54" width="38" height="32" rx="5"/><text x="258" y="76" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">12</text><path d="M262,50 Q286,28 310,50" class="u" stroke-width="2.2"/><path d="M310,50 L301.4,47.4" class="u" stroke-width="2.2"/><path d="M310,50 L306.7,41.6" class="u" stroke-width="2.2"/><text x="286" y="32" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">+3</text><rect x="295" y="54" width="38" height="32" rx="5" class="uf" fill-opacity="0.14" stroke="none"/><rect x="295" y="54" width="38" height="32" rx="5"/><text x="314" y="76" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">15</text><text x="4" y="167" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none">times 2</text><rect x="71" y="146" width="38" height="32" rx="5" class="uf" fill-opacity="0.14" stroke="none"/><rect x="71" y="146" width="38" height="32" rx="5"/><text x="90" y="168" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><path d="M94,142 Q118,120 142,142" stroke="#E0B400" stroke-width="2.2"/><path d="M142,142 L133.4,139.4" stroke="#E0B400" stroke-width="2.2"/><path d="M142,142 L138.7,133.6" stroke="#E0B400" stroke-width="2.2"/><text x="118" y="124" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">× 2</text><rect x="127" y="146" width="38" height="32" rx="5" class="uf" fill-opacity="0.14" stroke="none"/><rect x="127" y="146" width="38" height="32" rx="5"/><text x="146" y="168" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">6</text><path d="M150,142 Q174,120 198,142" stroke="#E0B400" stroke-width="2.2"/><path d="M198,142 L189.4,139.4" stroke="#E0B400" stroke-width="2.2"/><path d="M198,142 L194.7,133.6" stroke="#E0B400" stroke-width="2.2"/><text x="174" y="124" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">× 2</text><rect x="183" y="146" width="38" height="32" rx="5" class="uf" fill-opacity="0.14" stroke="none"/><rect x="183" y="146" width="38" height="32" rx="5"/><text x="202" y="168" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">12</text><path d="M206,142 Q230,120 254,142" stroke="#E0B400" stroke-width="2.2"/><path d="M254,142 L245.4,139.4" stroke="#E0B400" stroke-width="2.2"/><path d="M254,142 L250.7,133.6" stroke="#E0B400" stroke-width="2.2"/><text x="230" y="124" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">× 2</text><rect x="239" y="146" width="38" height="32" rx="5" class="uf" fill-opacity="0.14" stroke="none"/><rect x="239" y="146" width="38" height="32" rx="5"/><text x="258" y="168" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">24</text><path d="M262,142 Q286,120 310,142" stroke="#E0B400" stroke-width="2.2"/><path d="M310,142 L301.4,139.4" stroke="#E0B400" stroke-width="2.2"/><path d="M310,142 L306.7,133.6" stroke="#E0B400" stroke-width="2.2"/><text x="286" y="124" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">× 2</text><rect x="295" y="146" width="38" height="32" rx="5" class="uf" fill-opacity="0.14" stroke="none"/><rect x="295" y="146" width="38" height="32" rx="5"/><text x="314" y="168" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">48</text></svg>
<figcaption>Four equal steps. Adding gains 12, multiplying gains 45.</figcaption>
</figure>

The upper row is an [[arithmetic progression|arithmetic-progression]] (A.P.) with [[common difference|common-difference]] 3. The lower row is a [[geometric progression|geometric-progression]] (G.P.) with [[common ratio|common-ratio]] 2.

```ng-graph
id: ap-gp-graph
title: Same start, two kinds of step
x: place n | 1 | 10
y: term | 0 | 60
curve: adds d | 3+d*(x-1)
curve: times r | 3*r^(x-1)
slider: d | add d | 0 | 6 | 0.5 | 3
slider: r | times r | 0.5 | 2 | 0.05 | 1.3
preset: double | r=2, d=3
preset: 10 % more | r=1.1, d=3
preset: halve | r=0.5, d=0
note: With r above 1 the curve passes every straight line in the end. Find the place where it does.
```

```ng-explain
id: check-addmul
prompt: The third term of a progression is 20, the fourth 30. What is the fifth if it is (a) an A.P., (b) a G.P.?
lines: 2
answer: (a) add 10: 40. (b) times 1.5: 45.
```

**In one breath:** A.P.: always add the same. G.P.: always multiply by the same.

## The common ratio

*NCERT 8.4*

Divide any term by the one before it. In a G.P. you always get the same number, r.

:::formula Common ratio
$$r=\frac{a_{n+1}}{a_n}$$
any term over **the one before it**; no term is 0
:::

```ng-figure
id: faces
title: Four faces of a G.P.
svg:
<svg viewBox="0 0 340 276" role="img" aria-label="Bars of four progressions with ratio 2, one half, minus 2 and minus one half" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="8" y="8" width="154" height="104" rx="8" stroke-opacity="0.4"/><text x="18" y="28" font-size="13.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">r = 2</text><text x="154" y="28" font-size="11.5" text-anchor="end" fill="currentColor" stroke="none">grows</text><path d="M20,100 H150"  stroke-opacity="0.6"/><rect x="30" y="92" width="20" height="8" rx="0" class="uf" fill-opacity="0.35" stroke="none"/><rect x="30" y="92" width="20" height="8" rx="0"/><rect x="60" y="84" width="20" height="16" rx="0" class="uf" fill-opacity="0.35" stroke="none"/><rect x="60" y="84" width="20" height="16" rx="0"/><rect x="90" y="68" width="20" height="32" rx="0" class="uf" fill-opacity="0.35" stroke="none"/><rect x="90" y="68" width="20" height="32" rx="0"/><rect x="120" y="36" width="20" height="64" rx="0" class="uf" fill-opacity="0.35" stroke="none"/><rect x="120" y="36" width="20" height="64" rx="0"/><rect x="178" y="8" width="154" height="104" rx="8" stroke-opacity="0.4"/><text x="188" y="28" font-size="13.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">r = ½</text><text x="324" y="28" font-size="11.5" text-anchor="end" fill="currentColor" stroke="none">shrinks</text><path d="M190,100 H320"  stroke-opacity="0.6"/><rect x="200" y="36" width="20" height="64" rx="0" class="uf" fill-opacity="0.35" stroke="none"/><rect x="200" y="36" width="20" height="64" rx="0"/><rect x="230" y="68" width="20" height="32" rx="0" class="uf" fill-opacity="0.35" stroke="none"/><rect x="230" y="68" width="20" height="32" rx="0"/><rect x="260" y="84" width="20" height="16" rx="0" class="uf" fill-opacity="0.35" stroke="none"/><rect x="260" y="84" width="20" height="16" rx="0"/><rect x="290" y="92" width="20" height="8" rx="0" class="uf" fill-opacity="0.35" stroke="none"/><rect x="290" y="92" width="20" height="8" rx="0"/><rect x="8" y="126" width="154" height="142" rx="8" stroke-opacity="0.4"/><text x="18" y="146" font-size="13.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">r = −2</text><text x="154" y="146" font-size="11.5" text-anchor="end" fill="currentColor" stroke="none">swings, grows</text><path d="M20,212 H150"  stroke-opacity="0.6"/><rect x="30" y="205.9" width="20" height="6.1" rx="0" class="uf" fill-opacity="0.35" stroke="none"/><rect x="30" y="205.9" width="20" height="6.1" rx="0"/><rect x="60" y="212" width="20" height="12.2" rx="0" class="uf" fill-opacity="0.35" stroke="none"/><rect x="60" y="212" width="20" height="12.2" rx="0"/><rect x="90" y="187.6" width="20" height="24.4" rx="0" class="uf" fill-opacity="0.35" stroke="none"/><rect x="90" y="187.6" width="20" height="24.4" rx="0"/><rect x="120" y="212" width="20" height="48.8" rx="0" class="uf" fill-opacity="0.35" stroke="none"/><rect x="120" y="212" width="20" height="48.8" rx="0"/><rect x="178" y="126" width="154" height="142" rx="8" stroke-opacity="0.4"/><text x="188" y="146" font-size="13.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">r = −½</text><text x="324" y="146" font-size="11.5" text-anchor="end" fill="currentColor" stroke="none">swings, shrinks</text><path d="M190,212 H320"  stroke-opacity="0.6"/><rect x="200" y="163.2" width="20" height="48.8" rx="0" class="uf" fill-opacity="0.35" stroke="none"/><rect x="200" y="163.2" width="20" height="48.8" rx="0"/><rect x="230" y="212" width="20" height="24.4" rx="0" class="uf" fill-opacity="0.35" stroke="none"/><rect x="230" y="212" width="20" height="24.4" rx="0"/><rect x="260" y="199.8" width="20" height="12.2" rx="0" class="uf" fill-opacity="0.35" stroke="none"/><rect x="260" y="199.8" width="20" height="12.2" rx="0"/><rect x="290" y="212" width="20" height="6.1" rx="0" class="uf" fill-opacity="0.35" stroke="none"/><rect x="290" y="212" width="20" height="6.1" rx="0"/></svg>
caption: The size of r decides between growing and shrinking, its sign between steady and swinging.
part: 50, 62 | r above 1 | 1, 2, 4, 8: each term is larger than the last.
part: 292, 62 | r between 0 and 1 | 8, 4, 2, 1: it shrinks, but it never reaches 0.
part: 50, 250 | r below −1 | 1, −2, 4, −8: the sign changes at every step and the size grows.
part: 292, 250 | r between −1 and 0 | 8, −4, 2, −1: it swings and dies away.
```

```ng-video
id: video-intro
title: Introduction to geometric sequences | Sequences, series and induction | Precalculus | Khan Academy
youtube: https://www.youtube.com/watch?v=pXo0bG4iAyg
channel: Khan Academy
note: Then write four terms of a G.P. with a = 5 and r = −2 on paper.
```

:::tip Check more than one pair
In 2, 4, 6 the first ratio is 2, the next only 1.5. Two terms never prove a G.P.
:::

```ng-fill
id: ratio-fill
title: Is it a G.P.? Then what is r?
cols: List | r or “no”
row: 81, 27, 9, 3 | [[${\frac13}$]]
row: 1, 4, 9, 16 | [[no: 4, then 2.25]]
row: 5, −5, 5, −5 | [[$-1$]]
row: 0.3, 0.03, 0.003 | [[0.1]]
row: 7, 7, 7, 7 | [[1 (and an A.P. with d = 0)]]
```

**In one breath:** r is “this term over the one before”, and it must be the same everywhere.

## Any term at once

*NCERT 8.4.1, Example 4 · Exercise 8.2, Q 1, 2*

<figure class="fig" id="jumps">
<svg viewBox="0 0 340 162" role="img" aria-label="Five terms a, ar, ar squared, ar cubed, ar to the fourth, joined by four steps times r" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="10" y="70" width="48" height="36" rx="6" class="uf" fill-opacity="0.22" stroke="none"/><rect x="10" y="70" width="48" height="36" rx="6"/><text x="34" y="94" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a</text><text x="34" y="128" font-size="13" text-anchor="middle" class="uf" stroke="none" font-weight="700">1.</text><path d="M38,64 Q68,34 98,64" stroke="#E0B400" stroke-width="2.2"/><path d="M98,64 L89.5,61.0" stroke="#E0B400" stroke-width="2.2"/><path d="M98,64 L95.0,55.5" stroke="#E0B400" stroke-width="2.2"/><text x="68" y="38" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">× r</text><rect x="78" y="70" width="48" height="36" rx="6" class="uf" fill-opacity="0.22" stroke="none"/><rect x="78" y="70" width="48" height="36" rx="6"/><text x="102" y="94" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">ar</text><text x="102" y="128" font-size="13" text-anchor="middle" class="uf" stroke="none" font-weight="700">2.</text><path d="M106,64 Q136,34 166,64" stroke="#E0B400" stroke-width="2.2"/><path d="M166,64 L157.5,61.0" stroke="#E0B400" stroke-width="2.2"/><path d="M166,64 L163.0,55.5" stroke="#E0B400" stroke-width="2.2"/><text x="136" y="38" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">× r</text><rect x="146" y="70" width="48" height="36" rx="6" class="uf" fill-opacity="0.22" stroke="none"/><rect x="146" y="70" width="48" height="36" rx="6"/><text x="170" y="94" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">ar²</text><text x="170" y="128" font-size="13" text-anchor="middle" class="uf" stroke="none" font-weight="700">3.</text><path d="M174,64 Q204,34 234,64" stroke="#E0B400" stroke-width="2.2"/><path d="M234,64 L225.5,61.0" stroke="#E0B400" stroke-width="2.2"/><path d="M234,64 L231.0,55.5" stroke="#E0B400" stroke-width="2.2"/><text x="204" y="38" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">× r</text><rect x="214" y="70" width="48" height="36" rx="6" class="uf" fill-opacity="0.22" stroke="none"/><rect x="214" y="70" width="48" height="36" rx="6"/><text x="238" y="94" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">ar³</text><text x="238" y="128" font-size="13" text-anchor="middle" class="uf" stroke="none" font-weight="700">4.</text><path d="M242,64 Q272,34 302,64" stroke="#E0B400" stroke-width="2.2"/><path d="M302,64 L293.5,61.0" stroke="#E0B400" stroke-width="2.2"/><path d="M302,64 L299.0,55.5" stroke="#E0B400" stroke-width="2.2"/><text x="272" y="38" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">× r</text><rect x="282" y="70" width="48" height="36" rx="6" class="uf" fill-opacity="0.22" stroke="none"/><rect x="282" y="70" width="48" height="36" rx="6"/><text x="306" y="94" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">ar⁴</text><text x="306" y="128" font-size="13" text-anchor="middle" class="uf" stroke="none" font-weight="700">5.</text><text x="170" y="152" font-size="13.5" text-anchor="middle" fill="currentColor" stroke="none">5 terms, 4 steps</text></svg>
<figcaption>The fifth term needs only four steps.</figcaption>
</figure>

To the fifth term you take four steps. To the nth you take ${n-1}.$

:::formula General term of a G.P.
$$a_n=a\,r^{\,n-1}$$
a first term, r common ratio, n place
:::

For 3, 6, 12, … the tenth term is ${3\cdot2^9=1536}.$

```ng-mnemonic
id: mn-fence
title: n or n − 1?
trick: **Five posts, four gaps.**
meaning: The terms are the posts of a fence, the steps “times r” are the gaps between them.
prompt: How many factors r are in the nth term of a G.P.?
```

```ng-numerical
id: num-term
title: One far term
question: A G.P. starts with {{a}} and has the common ratio {{r}}. Find the term at place {{n}}.
var: a | 2 | 9 | 1
var: r | 2 | 4 | 1
var: n | 5 | 8 | 1
answer: a*r^(n-1)
unit:
dp: 0
tol: 0.01
step: {{n}} terms, so {{n-1}} steps
step: {{a}} × {{r}} to the power {{n-1}} = {{a}} × {{r^(n-1):0}} = **{{a*r^(n-1):0}}**
```

**In one breath:** n terms, n − 1 steps, so aₙ = arⁿ⁻¹.

## Which place?

*NCERT Example 5 · Exercise 8.2, Q 5*

Now the term is known and the place is not. Write both sides as powers of the same base.

:::skeleton Which term of 3, 6, 12, … is 3072? (2 marks)
${a=3}{,}$ ${r=2}{,}$ and ${a_n=3072}{:}$
$$3\cdot2^{\,n-1}=3072\quad[1]$$
$$2^{\,n-1}=1024=2^{10}$$
$$\boxed{n=11}\quad[1]$$
:::

If the power does not come out whole, the number is **not a term**. In the same G.P. 1000 would need ${2^{n-1}=333.3…}{,}$ which no whole n gives.

With roots, count in halves: in ${\sqrt2,\,2,\,2\sqrt2,\,…}$ the nth term is ${2^{n/2}}.$ So 64 stands at place 12.

```ng-explain
id: check-place
prompt: Which term of 4, 12, 36, … is 2916? Is 1000 a term?
lines: 3
answer: 4 · 3ⁿ⁻¹ = 2916 gives 3ⁿ⁻¹ = 729 = 3⁶, so n = 7. 1000 ÷ 4 = 250 is not a power of 3, so no.
```

**In one breath:** Divide by a, write a power of r, compare the exponents.

## Two terms tell everything

*NCERT Example 6 · Exercise 8.2, Q 4, 14, 16*

Two places known? Divide the two equations. The a cancels.

:::skeleton The 4th term is 54, the 7th is 1458. Find the G.P. (3 marks)
$$ar^3=54,\qquad ar^6=1458\quad[1]$$
Divide the second by the first:
$$r^3=27,\quad r=3\quad[1]$$
Put it back: ${27a=54}{,}$ so ${a=2}.$
$$\boxed{2,\ 6,\ 18,\ 54,\ …}\quad[1]$$
:::

From place 4 to place 7 there are **3 steps**. So the quotient is ${r^3}{,}$ whatever a is.

:::tip An even number of steps has two answers
If ${a_2=12}$ and ${a_4=108}{,}$ then ${r^2=9}$ and ${r=\pm3}.$ Both G.P.s are right: 4, 12, 36, 108 and −4, 12, −36, 108. Write both.
:::

```ng-numerical
id: num-two
title: Find the first term
question: In a G.P. the 3rd term is {{a*r^2:0}} and the 6th term is {{a*r^5:0}}. Find the first term.
var: a | 2 | 9 | 1
var: r | 2 | 5 | 1
answer: a
unit:
dp: 0
tol: 0.01
step: Three steps lie between them: {{a*r^5:0}} ÷ {{a*r^2:0}} = {{r^3:0}}, the cube of {{r}}
step: Two steps back from {{a*r^2:0}}: divide by {{r^2:0}}
step: First term **{{a}}**
```

**In one breath:** Divide the two terms: only the steps between them remain.

## The trick behind the sum

*NCERT 8.4.2*

How do you add 3 + 6 + 12 + 24 + 48 without adding? Write the sum twice, the second time multiplied by r.

```ng-steps
id: shift
title: Multiply, move, subtract
svg:
<svg viewBox="0 0 340 154" role="img" aria-label="The sum 3 plus 6 plus 12 plus 24 plus 48 written twice, the second row doubled and moved one place" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><g data-step="1"><text x="4" y="33" font-size="13.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">S =</text><rect x="59" y="13" width="38" height="30" rx="5" class="uf" fill-opacity="0.22" stroke="none"/><rect x="59" y="13" width="38" height="30" rx="5"/><text x="78" y="34" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><rect x="105" y="13" width="38" height="30" rx="5" class="uf" fill-opacity="0.22" stroke="none"/><rect x="105" y="13" width="38" height="30" rx="5"/><text x="124" y="34" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">6</text><rect x="151" y="13" width="38" height="30" rx="5" class="uf" fill-opacity="0.22" stroke="none"/><rect x="151" y="13" width="38" height="30" rx="5"/><text x="170" y="34" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">12</text><rect x="197" y="13" width="38" height="30" rx="5" class="uf" fill-opacity="0.22" stroke="none"/><rect x="197" y="13" width="38" height="30" rx="5"/><text x="216" y="34" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">24</text><rect x="243" y="13" width="38" height="30" rx="5" class="uf" fill-opacity="0.22" stroke="none"/><rect x="243" y="13" width="38" height="30" rx="5"/><text x="262" y="34" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">48</text></g><g data-step="2"><text x="4" y="79" font-size="13.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">2S =</text><rect x="105" y="59" width="38" height="30" rx="5" fill="#E0B400" fill-opacity="0.45"/><text x="124" y="80" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">6</text><rect x="151" y="59" width="38" height="30" rx="5" fill="#E0B400" fill-opacity="0.45"/><text x="170" y="80" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">12</text><rect x="197" y="59" width="38" height="30" rx="5" fill="#E0B400" fill-opacity="0.45"/><text x="216" y="80" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">24</text><rect x="243" y="59" width="38" height="30" rx="5" fill="#E0B400" fill-opacity="0.45"/><text x="262" y="80" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">48</text><rect x="289" y="59" width="38" height="30" rx="5" fill="#E0B400" fill-opacity="0.45"/><text x="308" y="80" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">96</text></g><g data-step="3"><path d="M104,92 L144,10"  stroke-width="2"/><path d="M150,92 L190,10"  stroke-width="2"/><path d="M196,92 L236,10"  stroke-width="2"/><path d="M242,92 L282,10"  stroke-width="2"/></g><g data-step="4"><path d="M4,104 H330"  stroke-opacity="0.5"/><text x="4" y="133" font-size="13.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">2S − S =</text><rect x="239" y="112" width="78" height="32" rx="5" fill="#E0B400" fill-opacity="0.22"/><text x="278" y="133" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">96 − 3</text></g></svg>
step: The sum S has five terms.
step: Multiply every term by **r = 2**. Each one turns into its neighbour, so the row moves one place on.
step: Four terms stand in both rows. In the difference they cancel.
step: Only the new end and the old start remain: 96 − 3 = **93**.
```

The same with letters, for ${r\ne1}{:}$

$$\begin{aligned}S_n&=a+ar+\cdots+ar^{n-1}\\rS_n&=ar+\cdots+ar^{n-1}+ar^n\end{aligned}$$

Subtract: ${rS_n-S_n=ar^n-a}.$

:::formula Sum of n terms of a G.P.
$$S_n=\frac{a(r^n-1)}{r-1}=\frac{a(1-r^n)}{1-r}$$
for ${r\ne1}{;}$ if ${r=1}{,}$ then ${S_n=na}$
:::

```ng-derive
id: derive-sum
title: Derive the sum of a G.P.
prompt: Find the sum of the first n terms of the G.P. ${a,\ ar,\ ar^2,\ …}$ for ${r\ne1}.$ Say what happens for ${r=1}.$
time: 6
check: ${S_n=a+ar+ar^2+\cdots+ar^{n-1}}$ written out | 1
check: Multiplied by r: ${rS_n=ar+ar^2+\cdots+ar^n}$ | 1
check: Subtracted, all middle terms cancel: ${(r-1)S_n=ar^n-a}$ | 1
check: Divided by ${r-1}{,}$ allowed because ${r\ne1}$ | 1
check: For ${r=1}$ all terms are a, so ${S_n=na}$ | 1
```

```ng-video
id: video-sum
title: Finite geometric series formula | Grade 11 | Math | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=bsLN3_Viwws
channel: Khan Academy India - English
note: Then close it and do the derivation on paper with a = 5 and r = 3, four terms.
```

```ng-explain
id: check-trick
prompt: Use the trick, not the formula, for S = 2 + 6 + 18 + 54.
lines: 3
answer: 3S = 6 + 18 + 54 + 162. Subtract: 2S = 162 − 2 = 160, so S = 80.
```

**In one breath:** Multiply by r, subtract, and only the two ends are left.

## Using the sum

*NCERT Example 7 · Exercise 8.2, Q 7 to 11*

Both forms are the same. Take ${r^n-1}$ when r is above 1 and ${1-r^n}$ when it is below. Then nothing is negative.

:::skeleton Add 64 + 48 + 36 + 27 by formula (2 marks)
${a=64}{,}$ ${r=\dfrac{48}{64}=\dfrac34}{,}$ ${n=4}{:}$ [1]
$$\begin{aligned}S_4&=\frac{64\left(1-\frac{81}{256}\right)}{1-\frac34}\\&=256\cdot\frac{175}{256}\end{aligned}$$
$$\boxed{S_4=175}\quad[1]$$
:::

A sum may hide a G.P. inside. Take it apart first:

$$\begin{aligned}\sum_{k=1}^{6}(1+2^k)&=6+(2+4+\cdots+64)\\&=6+126=132\end{aligned}$$

:::tip The exponent is n, not n − 1
The last term has ${r^{n-1}}{,}$ the sum has ${r^{n}}.$ The extra r came from the move to the right.
:::

```ng-numerical
id: num-sum
title: Add a G.P.
question: Find the sum of the first {{n}} terms of the G.P. {{a}}, {{a*r}}, {{a*r^2}}, …
var: a | 2 | 7 | 1
var: r | 2 | 4 | 1
var: n | 5 | 8 | 1
answer: a*(r^n-1)/(r-1)
unit:
dp: 0
tol: 0.01
step: Here r = {{a*r}} ÷ {{a}} = {{r}}
step: {{r}} to the power {{n}} is {{r^n:0}}
step: {{a}} × ({{r^n:0}} − 1) ÷ {{r-1}} = **{{a*(r^n-1)/(r-1):0}}**
```

**In one breath:** Find a, r and n, then choose the form without minus signs.

## How many terms?

*NCERT Example 8 · Exercise 8.2, Q 13 · Miscellaneous Exercise, Q 1, 2*

:::skeleton How many terms of 5 + 10 + 20 + … give 1275? (3 marks)
$$\frac{5(2^n-1)}{2-1}=1275\quad[1]$$
$$2^n-1=255,\quad 2^n=256=2^8\quad[1]$$
$$\boxed{n=8}\quad[1]$$
:::

Check the size: the last term is ${5\cdot2^7=640}{,}$ about half of 1275. That fits, as the next section shows.

```ng-explain
id: check-many
prompt: How many terms of 3 + 9 + 27 + … give 1092?
lines: 3
answer: 3(3ⁿ − 1)/2 = 1092 gives 3ⁿ − 1 = 728, so 3ⁿ = 729 = 3⁶ and n = 6.
```

**In one breath:** Isolate rⁿ, then write the other side as a power of r.

## The power of doubling

*NCERT 8.1 · Example 11*

<figure class="fig" id="before">
<svg viewBox="0 0 340 140" role="img" aria-label="1, 2, 4 and 8 in a row are one short of 16" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="34" y="30" width="17" height="30" rx="0" class="uf" fill-opacity="0.15" stroke="none"/><rect x="34" y="30" width="17" height="30" rx="0"/><text x="42.5" y="50" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><rect x="51" y="30" width="34" height="30" rx="0" class="uf" fill-opacity="0.2" stroke="none"/><rect x="51" y="30" width="34" height="30" rx="0"/><text x="68" y="50" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">2</text><rect x="85" y="30" width="68" height="30" rx="0" class="uf" fill-opacity="0.25" stroke="none"/><rect x="85" y="30" width="68" height="30" rx="0"/><text x="119" y="50" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">4</text><rect x="153" y="30" width="136" height="30" rx="0" class="uf" fill-opacity="0.30000000000000004" stroke="none"/><rect x="153" y="30" width="136" height="30" rx="0"/><text x="221" y="50" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">8</text><rect x="289" y="30" width="17" height="30" rx="0" /><rect x="289" y="30" width="17" height="30" fill="#E0B400" fill-opacity="0.6"/><text x="297.5" y="22" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><rect x="34" y="80" width="272" height="30" rx="0" class="uf" fill-opacity="0.4" stroke="none"/><rect x="34" y="80" width="272" height="30" rx="0"/><text x="170" y="100" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">16</text><text x="34" y="20" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none">all before</text><text x="34" y="130" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none">the next one</text></svg>
<figcaption>Every new term is one more than all the others together.</figcaption>
</figure>

Add 1 + 2 + 4 + 8: it is 15, and the next term is 16. In general

$$1+2+2^2+\cdots+2^{n-1}=2^n-1$$

That settles puzzle 2. The last square of the board holds ${2^{63}}$ grains, and all others together hold one grain less.

The same happens to your ancestors: 2 parents, 4 grandparents, 8 before them. Twenty generations back, some 500 years ago, that makes ${2^{20}}{,}$ more than a million places. Many of them must be filled by the same people.

```ng-explain
id: check-double
prompt: A piece of news reaches 1 person on day 1, 2 new ones on day 2, 4 new ones on day 3. How many know it after day 10?
lines: 2
answer: 2¹⁰ − 1 = 1023 people. On day 10 alone there were 512 new ones.
```

**In one breath:** When numbers double, the last one outweighs all before it.

## Growth and decay

*NCERT Exercise 8.2, Q 30, 31 · Miscellaneous Exercise, Q 17*

“8 % more every year” means **times 1.08**. “25 % less” means **times 0.75**. So a fixed percentage always gives a G.P.: with [[compound interest|compound-interest]], in a growing colony of bacteria, in [[depreciation]].

:::formula Growth in equal steps
$$A=P(1+i)^n$$
P start, i rate per step (negative for a loss), n steps
:::

Here the start counts as step 0. So after n years you have n factors, not ${n-1}.$

- ₹20 000 at 8 % for 5 years: ${20000\cdot1.08^5=29386.56}.$
- A phone for ₹32 000 loses 25 % a year. After 3 years: ${32000\cdot\left(\frac34\right)^3=13500}.$
- Paper folded 42 times: ${0.1\cdot2^{42}}$ mm, about 440 000 km. That is farther than the Moon.

:::tip After n years, or in the nth year?
“After 5 years” means five factors. “In the 5th year”, with year 1 at the start, means four.
:::

```ng-numerical
id: num-growth
title: Money that grows
question: You put {{P}} rupees in a bank at {{i}} % interest a year, compounded yearly. How much is it after {{n}} years?
var: P | 5000 | 20000 | 1000
var: i | 5 | 10 | 1
var: n | 2 | 5 | 1
answer: P*(1+i/100)^n
unit: rupees
dp: 2
tol: 0.05
step: Each year: times {{1+i/100:2}}
step: {{n}} factors: {{P}} × {{(1+i/100)^n:5}} = **{{P*(1+i/100)^n:2}}** rupees
```

**In one breath:** A fixed percentage per step is a fixed factor per step: a G.P.

## Three numbers in a G.P.

*NCERT Example 9 · Exercise 8.2, Q 12, 21*

Call them ${\dfrac ar,\ a,\ ar}.$ In the product r cancels, and the middle number appears at once.

:::skeleton Sum 26, product 216: find the three numbers (3 marks)
$$\frac ar\cdot a\cdot ar=a^3=216,\quad a=6\quad[1]$$
$$\frac6r+6+6r=26$$
$$3r^2-10r+3=0\quad[1]$$
${(3r-1)(r-3)=0}{,}$ so ${r=3}$ or ${r=\dfrac13}.$
$$\boxed{2,\,6,\,18\ \text{ or }\ 18,\,6,\,2}\quad[1]$$
:::

The two ratios are [[reciprocals|reciprocal]] of each other. They give the same numbers in the opposite order.

```ng-explain
id: check-three
prompt: The product of the first five terms of a G.P. is 243. Which term do you know, and what is it?
lines: 2
answer: Call the terms a/r², a/r, a, ar, ar². The product is a⁵ = 243, so the third term is 3.
```

**In one breath:** Put a in the middle, and the product hands you a.

## Almost a G.P.

*NCERT Example 10 · Exercise 8.2, Q 18 · Miscellaneous Exercise, Q 11*

4 + 44 + 444 + … is no G.P. But nines are easy: ${99=10^2-1}.$ So turn fours into nines.

:::skeleton Find 4 + 44 + 444 + … to n terms (3 marks)
$$\begin{aligned}S_n&=\frac49(9+99+999+\cdots)\\&=\frac49\left[(10-1)+(10^2-1)+\cdots\right]\end{aligned}$$
Each number is a power of ten minus 1. [1]

The tens form a G.P., the ones add up to n: [1]
$$\boxed{S_n=\frac49\left[\frac{10(10^n-1)}9-n\right]}\ [1]$$
:::

Test with ${n=2}{:}$ ${\frac49(110-2)=48=4+44}.$

For 0.4 + 0.44 + … use ${0.44=\frac49\left(1-\frac1{100}\right)}.$

```ng-explain
id: check-nines
prompt: Test the formula above with n = 3. Then write the first line for 7 + 77 + 777 + …
lines: 3
answer: 4/9 · (1110 − 3) = 492 = 4 + 44 + 444. For sevens: 7/9 · (9 + 99 + 999 + …).
```

**In one breath:** Change the digits into nines, and nines into 10ᵏ − 1.

## A sum that never ends

*In the CBSE syllabus, not in the reprint of the book*

Shade half a square. Then half of what is left, and again half of what is left.

<figure class="fig" id="halves">
<svg viewBox="0 0 340 204" role="img" aria-label="A square filled with one half, one quarter, one eighth and so on; a tiny gold corner stays empty" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="76" y="8" width="94" height="188" rx="0" class="uf" fill-opacity="0.5" stroke="none"/><rect x="76" y="8" width="94" height="188" rx="0"/><text x="123" y="108" font-size="28" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">½</text><rect x="170" y="8" width="94" height="94" rx="0" class="uf" fill-opacity="0.43" stroke="none"/><rect x="170" y="8" width="94" height="94" rx="0"/><text x="217" y="61" font-size="24" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">¼</text><rect x="170" y="102" width="47" height="94" rx="0" class="uf" fill-opacity="0.36" stroke="none"/><rect x="170" y="102" width="47" height="94" rx="0"/><text x="193.5" y="155" font-size="18" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">⅛</text><rect x="217" y="102" width="47" height="47" rx="0" class="uf" fill-opacity="0.29" stroke="none"/><rect x="217" y="102" width="47" height="47" rx="0"/><text x="240.5" y="131.5" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1/16</text><rect x="217" y="149" width="23.5" height="47" rx="0" class="uf" fill-opacity="0.21999999999999997" stroke="none"/><rect x="217" y="149" width="23.5" height="47" rx="0"/><rect x="240.5" y="149" width="23.5" height="23.5" rx="0" class="uf" fill-opacity="0.14999999999999997" stroke="none"/><rect x="240.5" y="149" width="23.5" height="23.5" rx="0"/><rect x="240.5" y="172.5" width="23.5" height="23.5" fill="#E0B400"/></svg>
<figcaption>½ + ¼ + ⅛ + … The gold corner is all that is missing, and it halves at every step.</figcaption>
</figure>

After n steps the corner has the size ${\left(\frac12\right)^n}.$ You can make it smaller than any speck of dust. So the whole endless sum fills the square:

$$\frac12+\frac14+\frac18+\cdots=1$$

This is an [[infinite series|infinite-series]]. Nobody adds for ever. We ask which number the totals **close in on**.

```ng-draw
id: draw-halves
title: Draw the square that fills up
svg: ref: notes#halves
time: 3
```

```ng-video
id: video-thirds
title: Geometric series: sum of powers of 1/3 (visual proof)
youtube: https://www.youtube.com/watch?v=vfEDDI3vfHU
channel: Mathematical Visual Proofs
note: Then draw your own picture for 1/4 + 1/16 + 1/64 + … in a square.
```

```ng-explain
id: check-halves
prompt: After how many steps is less than one thousandth of the square left?
lines: 2
answer: (1/2)ⁿ < 1/1000 needs 2ⁿ > 1000. 2¹⁰ = 1024, so after 10 steps.
```

**In one breath:** An endless sum can have a finite value, if what is missing dies away.

## The formula for the endless sum

*CBSE syllabus: infinite G.P. and its sum*

Start from ${S_n=\dfrac{a(1-r^n)}{1-r}}.$ If r lies between −1 and 1, ${r^n}$ shrinks towards 0. Then ${1-r^n}$ becomes 1.

:::formula Sum of an infinite G.P.
$$S=\frac a{1-r}\qquad\text{only if }|r|<1$$
:::

So ${12+4+\frac43+\cdots=\dfrac{12}{1-\frac13}=18}.$

```ng-graph
id: limit-graph
title: The totals close in
x: terms n | 0 | 20
y: total | 0 | 10
curve: total so far | (1-r^x)/(1-r)
curve: the border | 1/(1-r)
slider: r | ratio r | 0.1 | 0.9 | 0.05 | 0.5
preset: half | r=0.5
preset: nine tenths | r=0.9
note: a = 1. The nearer r is to 1, the higher the border and the longer the way.
```

:::tip First look at r
1 + 2 + 4 + … has no sum. The formula would give ${\frac1{1-2}=-1}{,}$ which is nonsense. Write “${|r|<1}$” before you use it: it can carry a mark.
:::

```ng-numerical
id: num-inf
title: To infinity
question: Find the sum of the infinite G.P. with first term {{a}} and common ratio {{r}}.
var: a | 3 | 30 | 3
var: r | 0.1 | 0.8 | 0.1
answer: a/(1-r)
unit:
dp: 2
tol: 0.5
step: The ratio lies between −1 and 1, so the sum exists
step: {{a}} ÷ (1 − {{r}}) = {{a}} ÷ {{1-r:1}} = **{{a/(1-r):2}}**
```

**In one breath:** If |r| < 1, the sum for ever is a over 1 − r.

## Decimals that repeat

*Bridge to Class 9 and 10*

A [[recurring decimal|recurring-decimal]] is an infinite G.P. in disguise:

$$\begin{aligned}0.272727…&=\frac{27}{100}+\frac{27}{100^2}+\cdots\\&=\frac{\frac{27}{100}}{1-\frac1{100}}=\frac{27}{99}=\frac3{11}\end{aligned}$$

Now puzzle 4:

$$0.999…=\frac{\frac9{10}}{1-\frac1{10}}=1$$

It is not “a little less”. It is another way to write 1, as ${\frac22}$ is.

```ng-numerical
id: num-dec
title: Decimal into fraction
question: Two digits repeat for ever: 0.{{d}}{{d}}{{d}}… Write it as a fraction with the denominator 99. What is the numerator?
var: d | 13 | 98 | 1
answer: d
unit:
dp: 0
tol: 0.01
step: First term {{d}}/100, ratio 1/100
step: {{d}}/100 divided by 99/100 is {{d}}/99, so the numerator is **{{d}}**
```

**In one breath:** Repeating digits are a G.P. with ratio one tenth, one hundredth, …

## The ball and the tablet

*Uses of the infinite sum*

<figure class="fig" id="ball">
<svg viewBox="0 0 340 162" role="img" aria-label="A ball falls from 10 metres and rises to 6, 3.6 and 2.16 metres" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6,150 H334"  stroke-width="2"/><circle cx="30" cy="25" r="6" class="uf" stroke="none"/><path d="M30,33.0 V150" class="u" stroke-width="2"/><path d="M30,150 Q74,0 118,150" class="u" stroke-width="2"/><path d="M74,75 V150" stroke="#E0B400" stroke-width="2" stroke-dasharray="4 4"/><text x="74" y="66" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">6 m</text><path d="M118,150 Q150,60 182,150" class="u" stroke-width="2"/><path d="M150,105 V150" stroke="#E0B400" stroke-width="2" stroke-dasharray="4 4"/><text x="150" y="96" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3.6 m</text><path d="M182,150 Q205,96 228,150" class="u" stroke-width="2"/><path d="M205,123 V150" stroke="#E0B400" stroke-width="2" stroke-dasharray="4 4"/><text x="205" y="114" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">2.16 m</text><path d="M228,150 Q245,117.5 262,150" class="u" stroke-width="2"/><path d="M262,150 Q275,130.5 288,150" class="u" stroke-width="2"/><text x="44" y="30" font-size="13.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">10 m</text><text x="298" y="142" font-size="16" text-anchor="start" fill="currentColor" stroke="none">…</text></svg>
<figcaption>Each bounce reaches 60 % of the height before.</figcaption>
</figure>

Downwards the ball falls 10 m once. Every later height is travelled **twice**, up and down:

$$\begin{aligned}&10+2(6+3.6+\cdots)\\&=10+2\cdot\frac6{1-0.6}=40\text{ m}\end{aligned}$$

:::tip The first fall is single
Never double the first height. The G.P. starts with the first bounce, 6 m.
:::

Now the tablet of 100 mg, of which a quarter is still there the next morning.

<figure class="fig" id="dose">
<svg viewBox="0 0 340 176" role="img" aria-label="Amount of medicine just after the tablet on days 1 to 5: 100, 125, 131, 133, 133 milligrams" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M44,150 H334"  stroke-opacity="0.7"/><path d="M44,30 H334" stroke="#E0B400" stroke-width="2" stroke-dasharray="6 4"/><text x="44" y="22" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">never above 133⅓ mg</text><rect x="62" y="60" width="36" height="90" rx="0" class="uf" fill-opacity="0.16" stroke="none"/><rect x="62" y="60" width="36" height="90" rx="0"/><text x="80" y="112" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">100</text><text x="80" y="168" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">day 1</text><rect x="116" y="60" width="36" height="90" rx="0" class="uf" fill-opacity="0.16" stroke="none"/><rect x="116" y="60" width="36" height="90" rx="0"/><rect x="116" y="37.5" width="36" height="22.5" rx="0" class="uf" fill-opacity="0.5" stroke="none"/><rect x="116" y="37.5" width="36" height="22.5" rx="0"/><text x="134" y="112" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">125</text><text x="134" y="168" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">day 2</text><rect x="170" y="60" width="36" height="90" rx="0" class="uf" fill-opacity="0.16" stroke="none"/><rect x="170" y="60" width="36" height="90" rx="0"/><rect x="170" y="31.875" width="36" height="28.125" rx="0" class="uf" fill-opacity="0.5" stroke="none"/><rect x="170" y="31.875" width="36" height="28.125" rx="0"/><text x="188" y="112" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">131</text><text x="188" y="168" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">day 3</text><rect x="224" y="60" width="36" height="90" rx="0" class="uf" fill-opacity="0.16" stroke="none"/><rect x="224" y="60" width="36" height="90" rx="0"/><rect x="224" y="30.4688" width="36" height="29.5312" rx="0" class="uf" fill-opacity="0.5" stroke="none"/><rect x="224" y="30.4688" width="36" height="29.5312" rx="0"/><text x="242" y="112" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">133</text><text x="242" y="168" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">day 4</text><rect x="278" y="60" width="36" height="90" rx="0" class="uf" fill-opacity="0.16" stroke="none"/><rect x="278" y="60" width="36" height="90" rx="0"/><rect x="278" y="30.1172" width="36" height="29.8828" rx="0" class="uf" fill-opacity="0.5" stroke="none"/><rect x="278" y="30.1172" width="36" height="29.8828" rx="0"/><text x="296" y="112" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">133</text><text x="296" y="168" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">day 5</text></svg>
<figcaption>The amount just after each tablet.</figcaption>
</figure>

After the third tablet there are ${100+25+6.25}$ mg, a G.P. with ${r=\frac14}.$ In the long run the amount closes in on ${\dfrac{100}{1-\frac14}=133\frac13}$ mg. Doctors call it the [[steady state|steady-state]]: each day the body removes as much as the tablet brings.

```ng-explain
id: check-dose
prompt: Of a 120 mg tablet two fifths are left after a day. To which amount just after the tablet does this lead? How much is lost per day then?
lines: 3
answer: 120 ÷ (1 − 0.4) = 200 mg. In a day 60 % of 200 mg, that is 120 mg, is lost: exactly one tablet.
```

**In one breath:** What shrinks by a fixed factor adds up to something finite.

## The geometric mean

*NCERT 8.4.3*

The [[arithmetic mean|arithmetic-mean]] of a and b lies in the middle when you **add**: a, A, b is an A.P. The [[geometric mean|geometric-mean]] lies in the middle when you **multiply**: a, G, b is a G.P. So ${\dfrac Ga=\dfrac bG}.$

:::formula The two means
$$A=\frac{a+b}2\qquad G=\sqrt{ab}$$
a and b positive
:::

```ng-figure
id: gm
title: A square as large as the rectangle
svg:
<svg viewBox="0 0 340 162" role="img" aria-label="A rectangle 9 by 4 and a square of side 6 have the same area" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="8" y="46" width="162" height="72" rx="0" class="uf" fill-opacity="0.22" stroke="none"/><rect x="8" y="46" width="162" height="72" rx="0"/><text x="89" y="88" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">area 36</text><text x="89" y="136" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">9</text><text x="182" y="87" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">4</text><path d="M204,82 h10 M209,77 l6,5 l-6,5"  stroke-width="2"/><rect x="226" y="28" width="108" height="108" rx="0" fill="#E0B400" fill-opacity="0.35"/><text x="280" y="88" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">area 36</text><text x="280" y="154" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">6</text></svg>
caption: G is the side of the square with the same area.
part: 28, 62 | Rectangle | 9 by 4, area 36.
part: 246, 44 | Square | Side 6, because 6² = 36. And 4, 6, 9 is a G.P. with r = 1.5.
```

For 4 and 9: ${A=6.5}{,}$ but ${G=6}.$

```ng-numerical
id: num-gm
title: The mean between two numbers
question: Find the geometric mean of {{x}} and {{x*k^2}}.
var: x | 2 | 12 | 1
var: k | 2 | 6 | 1
answer: x*k
unit:
dp: 0
tol: 0.01
step: {{x}} × {{x*k^2}} = {{x*x*k^2}}
step: The square root is **{{x*k}}**
```

**In one breath:** A halves the sum, G takes the root of the product.

## Numbers in between

*NCERT Example 12 · Exercise 8.2, Q 26*

Put three numbers between 1 and 256 so that all five form a G.P.

<figure class="fig" id="insert">
<svg viewBox="0 0 340 130" role="img" aria-label="1, 4, 16, 64, 256 with four steps times 4" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="10" y="62" width="48" height="34" rx="6" class="uf" fill-opacity="0.25" stroke="none"/><rect x="10" y="62" width="48" height="34" rx="6"/><text x="34" y="85" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><path d="M38,56 Q68,28 98,56" stroke="#E0B400" stroke-width="2.2"/><path d="M98,56 L89.4,53.3" stroke="#E0B400" stroke-width="2.2"/><path d="M98,56 L94.7,47.6" stroke="#E0B400" stroke-width="2.2"/><text x="68" y="32" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">× 4</text><rect x="78" y="62" width="48" height="34" rx="6" fill="#E0B400" fill-opacity="0.25"/><text x="102" y="85" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">4</text><path d="M106,56 Q136,28 166,56" stroke="#E0B400" stroke-width="2.2"/><path d="M166,56 L157.4,53.3" stroke="#E0B400" stroke-width="2.2"/><path d="M166,56 L162.7,47.6" stroke="#E0B400" stroke-width="2.2"/><text x="136" y="32" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">× 4</text><rect x="146" y="62" width="48" height="34" rx="6" fill="#E0B400" fill-opacity="0.25"/><text x="170" y="85" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">16</text><path d="M174,56 Q204,28 234,56" stroke="#E0B400" stroke-width="2.2"/><path d="M234,56 L225.4,53.3" stroke="#E0B400" stroke-width="2.2"/><path d="M234,56 L230.7,47.6" stroke="#E0B400" stroke-width="2.2"/><text x="204" y="32" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">× 4</text><rect x="214" y="62" width="48" height="34" rx="6" fill="#E0B400" fill-opacity="0.25"/><text x="238" y="85" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">64</text><path d="M242,56 Q272,28 302,56" stroke="#E0B400" stroke-width="2.2"/><path d="M302,56 L293.4,53.3" stroke="#E0B400" stroke-width="2.2"/><path d="M302,56 L298.7,47.6" stroke="#E0B400" stroke-width="2.2"/><text x="272" y="32" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">× 4</text><rect x="282" y="62" width="48" height="34" rx="6" class="uf" fill-opacity="0.25" stroke="none"/><rect x="282" y="62" width="48" height="34" rx="6"/><text x="306" y="85" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">256</text><text x="170" y="120" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">4 steps lead from 1 to 256</text></svg>
<figcaption>Three numbers in between, but four steps.</figcaption>
</figure>

Four steps lead from 1 to 256: ${r^4=256}{,}$ so ${r=4}.$

:::formula Insert n numbers between a and b
$$r=\left(\frac ba\right)^{\frac1{n+1}}$$
${n+1}$ steps
:::

Since ${(-4)^4}$ is 256 as well, −4, 16, −64 also fits. With an even number of steps, name both.

For an A.P. do the same with adding: three numbers between 4 and 20 need ${d=\frac{16}4=4}{,}$ so 8, 12, 16.

```ng-explain
id: check-insert
prompt: Insert two numbers between 5 and 40, first for a G.P., then for an A.P.
lines: 3
answer: G.P.: r³ = 8, r = 2, so 10 and 20. A.P.: d = 35 ÷ 3, so 16⅔ and 28⅓.
```

**In one breath:** n numbers in between make n + 1 steps.

## The arithmetic mean is never smaller

*NCERT 8.5*

Lay a and b end to end and draw the semicircle on them.

```ng-figure
id: semi
title: Both means in one picture
svg:
<svg viewBox="0 0 340 212" role="img" aria-label="Semicircle on a plus b: the radius is the arithmetic mean A, the height where a and b meet is the geometric mean G" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M30,170 A140,140 0 0 1 310,170 Z" /><path d="M170,170 V30" class="u" stroke-width="2.6"/><path d="M254,170 V58" stroke="#E0B400" stroke-width="3"/><path d="M170,170 L254,58" class="u" stroke-width="1.6" stroke-dasharray="5 4"/><path d="M246,170 v-8 h8"  stroke-opacity="0.6"/><circle cx="170" cy="170" r="3" fill="currentColor" stroke="none"/><circle cx="254" cy="58" r="3.5" fill="currentColor" stroke="none"/><text x="160" y="110" font-size="16" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">A</text><text x="263" y="124" font-size="16" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">G</text><path d="M30,180 v8 H252 v-8"  stroke-opacity="0.6"/><text x="142" y="204" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a</text><path d="M256,180 v8 H310 v-8"  stroke-opacity="0.6"/><text x="282" y="204" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b</text></svg>
caption: The radius is A. The height at the meeting point is G. No height beats the radius.
part: 170, 50 | A | The radius is half of a + b: the arithmetic mean.
part: 254, 84 | G | The height h splits the large right triangle into two similar ones: h/a = b/h. So h² = ab.
part: 212, 114 | Radius again | In the small right triangle it is the longest side, so it is longer than G.
```

The proof in signs takes two lines:

$$\begin{aligned}A-G&=\frac{a+b-2\sqrt{ab}}2\\&=\frac{(\sqrt a-\sqrt b)^2}2\ge0\end{aligned}$$

:::formula A.M. and G.M.
$$\frac{a+b}2\ge\sqrt{ab}$$
equal only if ${a=b}{;}$ a and b positive
:::

```ng-draw
id: draw-semi
title: Draw A and G in a semicircle
svg: ref: notes#semi
time: 4
```

```ng-video
id: video-means
title: Visual Proof of AM ≥ GM Using a Semicircle
youtube: https://www.youtube.com/watch?v=t_ZGkW_XtOk
channel: MathVisually
note: Then move the meeting point on paper: where does G become equal to A?
```

**A use:** for positive x, ${x+\dfrac9x\ge2\sqrt9=6}.$ The smallest value is 6, and it is reached at ${x=3}.$

```ng-explain
id: check-amgm
prompt: A rectangle has an area of 49 cm². What is the smallest possible perimeter, and for which shape?
lines: 3
answer: (a + b)/2 ≥ √49 = 7, so 2(a + b) ≥ 28 cm. Equality for a = b = 7: the square.
```

**In one breath:** A square is never negative, so A is never below G.

## Two numbers from two means

*NCERT Example 13 · Exercise 8.2, Q 28, 29, 32*

A gives the sum 2A, G gives the product G². And sum and product give a [[quadratic equation|quadratic-equation]]:

:::formula Equation with the means
$$x^2-2Ax+G^2=0$$
its roots: ${A\pm\sqrt{A^2-G^2}}$
:::

:::skeleton A.M. 13, G.M. 12: find the numbers (3 marks)
${a+b=26}$ and ${ab=144}$ [1]
$$(a-b)^2=26^2-4\cdot144=100\quad[1]$$
So ${a-b=\pm10}.$
$$\boxed{18\text{ and }8}\quad[1]$$
:::

Test: ${\frac{18+8}2=13}$ and ${\sqrt{18\cdot8}=12}.$

```ng-explain
id: check-means
prompt: Someone asks for two positive numbers with A.M. 6 and G.M. 8. What do you answer?
lines: 2
answer: There are none. G can never be larger than A; (a − b)² would be 144 − 256, which is negative.
```

**In one breath:** 2A is the sum, G² the product, and a quadratic does the rest.

## Average growth

*A use of the geometric mean*

<figure class="fig" id="updown">
<svg viewBox="0 0 340 160" role="img" aria-label="100 becomes 160 after plus 60 per cent, then 96 after minus 40 per cent" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M30,150.0 H320"  stroke-opacity="0.6"/><path d="M40,78 H316"  stroke-dasharray="5 4" stroke-opacity="0.5"/><rect x="28" y="78" width="44" height="72" rx="0" class="uf" fill-opacity="0.3" stroke="none"/><rect x="28" y="78" width="44" height="72" rx="0"/><text x="50" y="136" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">100</text><rect x="143" y="34.8" width="44" height="115.2" rx="0" class="uf" fill-opacity="0.3" stroke="none"/><rect x="143" y="34.8" width="44" height="115.2" rx="0"/><text x="165" y="136" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">160</text><rect x="258" y="80.88" width="44" height="69.12" rx="0" class="uf" fill-opacity="0.3" stroke="none"/><rect x="258" y="80.88" width="44" height="69.12" rx="0"/><text x="280" y="136" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">96</text><path d="M76,62 Q108,38 140,62" stroke="#E0B400" stroke-width="2.2"/><path d="M140,62 L131.2,60.3" stroke="#E0B400" stroke-width="2.2"/><path d="M140,62 L135.9,54.0" stroke="#E0B400" stroke-width="2.2"/><text x="106" y="38" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">× 1.6</text><path d="M194,62 Q225,38 256,62" stroke="#E0B400" stroke-width="2.2"/><path d="M256,62 L247.2,60.1" stroke="#E0B400" stroke-width="2.2"/><path d="M256,62 L252.0,53.9" stroke="#E0B400" stroke-width="2.2"/><text x="232" y="38" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">× 0.6</text></svg>
<figcaption>Plus 60 %, then minus 40 %: a loss.</figcaption>
</figure>

The average of +60 and −40 is +10 %. Yet ₹100 have become ₹96. Percentages in a row **multiply**: ${1.6\cdot0.6=0.96}.$

The fair average factor is the geometric mean: ${\sqrt{0.96}\approx0.98}.$ Two years of −2 % lead to the same place.

```ng-explain
id: check-average
prompt: A town grows by the factor 4 in two years. By which factor each year, if both years are alike? Why not 2.5?
lines: 2
answer: By √4 = 2. The mean of 1 and 4, 2.5, would give 2.5² = 6.25, far too much.
```

**In one breath:** For things that multiply, the honest average is G.

## Show that …

*NCERT Exercise 8.2, Q 3, 17, 20, 22 to 25 · Miscellaneous Exercise, Q 7, 8*

Nearly every proof about a G.P. begins with the same move: **write all terms with a and r**.

:::skeleton a, b, c are in G.P. Show that a² + b², ab + bc, b² + c² are too (3 marks)
Put ${b=ar}{,}$ ${c=ar^2}{:}$ [1]
$$\begin{aligned}a^2+b^2&=a^2(1+r^2)\\ab+bc&=a^2r(1+r^2)\\b^2+c^2&=a^2r^2(1+r^2)\quad[1]\end{aligned}$$
Each is r times the one before. **So they are in G.P.** with ratio r. [1]
:::

Three facts come up again and again:

- **Equal gaps:** terms 4, 10, 16 of a G.P. form a G.P. again, with ratio ${r^6}.$
- **Partners:** first times last = second times last but one.
- **Product of n terms:** ${P^2=(a_1a_n)^n}.$ Pair the terms from both ends.

```ng-explain
id: check-show
prompt: a, b, c are in G.P. Show in one line that b² = ac. Is the converse true?
lines: 3
answer: b² = a²r² = a · ar² = ac. Conversely, b² = ac with no zero gives b/a = c/b, so yes.
```

**In one breath:** Write everything with a and r, then look for the common factor.

## Interest on what is left

*NCERT Miscellaneous Exercise, Q 13, 14, 16, 18*

Not every money problem is a G.P. Someone owes ₹5000 and pays back ₹1000 a year, plus 10 % interest on **what is still unpaid**.

<figure class="fig" id="instal">
<svg viewBox="0 0 340 166" role="img" aria-label="Five yearly payments of 1000 rupees plus interest 500, 400, 300, 200, 100" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="40" y="60" width="38" height="80" rx="0" class="uf" fill-opacity="0.16" stroke="none"/><rect x="40" y="60" width="38" height="80" rx="0"/><rect x="40" y="20" width="38" height="40" rx="0" class="uf" fill-opacity="0.5" stroke="none"/><rect x="40" y="20" width="38" height="40" rx="0"/><text x="59" y="106" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1000</text><text x="59" y="12" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">500</text><text x="59" y="158" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">1</text><rect x="96" y="60" width="38" height="80" rx="0" class="uf" fill-opacity="0.16" stroke="none"/><rect x="96" y="60" width="38" height="80" rx="0"/><rect x="96" y="28" width="38" height="32" rx="0" class="uf" fill-opacity="0.5" stroke="none"/><rect x="96" y="28" width="38" height="32" rx="0"/><text x="115" y="106" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1000</text><text x="115" y="20" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">400</text><text x="115" y="158" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">2</text><rect x="152" y="60" width="38" height="80" rx="0" class="uf" fill-opacity="0.16" stroke="none"/><rect x="152" y="60" width="38" height="80" rx="0"/><rect x="152" y="36" width="38" height="24" rx="0" class="uf" fill-opacity="0.5" stroke="none"/><rect x="152" y="36" width="38" height="24" rx="0"/><text x="171" y="106" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1000</text><text x="171" y="28" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">300</text><text x="171" y="158" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">3</text><rect x="208" y="60" width="38" height="80" rx="0" class="uf" fill-opacity="0.16" stroke="none"/><rect x="208" y="60" width="38" height="80" rx="0"/><rect x="208" y="44" width="38" height="16" rx="0" class="uf" fill-opacity="0.5" stroke="none"/><rect x="208" y="44" width="38" height="16" rx="0"/><text x="227" y="106" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1000</text><text x="227" y="36" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">200</text><text x="227" y="158" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">4</text><rect x="264" y="60" width="38" height="80" rx="0" class="uf" fill-opacity="0.16" stroke="none"/><rect x="264" y="60" width="38" height="80" rx="0"/><rect x="264" y="52" width="38" height="8" rx="0" class="uf" fill-opacity="0.5" stroke="none"/><rect x="264" y="52" width="38" height="8" rx="0"/><text x="283" y="106" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1000</text><text x="283" y="44" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">100</text><text x="283" y="158" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">5</text><path d="M30,140 H316"  stroke-opacity="0.7"/></svg>
<figcaption>Interest falls by the same ₹100 each year: an A.P.</figcaption>
</figure>

The unpaid sum is 5000, 4000, 3000, 2000, 1000. So the interest is 500, 400, 300, 200, 100:

$$\frac52(500+100)=1500$$

In all, ₹6500 are paid.

:::tip Equal steps or equal factors?
Ask what stays the same from year to year: an amount (A.P.) or a percentage (G.P.). Simple interest is an A.P., compound interest a G.P.
:::

```ng-explain
id: check-loan
prompt: 8000 rupees are paid back at 2000 a year, with 5 % on the unpaid part. Find the interest in all.
lines: 3
answer: Unpaid: 8000, 6000, 4000, 2000. Interest: 400 + 300 + 200 + 100 = 1000 rupees.
```

**In one breath:** The same amount less each year: that is an A.P.

## Adding 1, 2, 3, …

*Named in NCERT 8.1; CBSE lists it as class work only*

<figure class="fig" id="stairs">
<svg viewBox="0 0 340 160" role="img" aria-label="Two staircases of 15 squares fill a rectangle 5 by 6" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="92" y="12" width="24" height="24" rx="0" class="uf" fill-opacity="0.4" stroke="none"/><rect x="92" y="12" width="24" height="24" rx="0"/><rect x="116" y="12" width="24" height="24" rx="0" class="uf" fill-opacity="0.08" stroke="none"/><rect x="116" y="12" width="24" height="24" rx="0"/><rect x="140" y="12" width="24" height="24" rx="0" class="uf" fill-opacity="0.08" stroke="none"/><rect x="140" y="12" width="24" height="24" rx="0"/><rect x="164" y="12" width="24" height="24" rx="0" class="uf" fill-opacity="0.08" stroke="none"/><rect x="164" y="12" width="24" height="24" rx="0"/><rect x="188" y="12" width="24" height="24" rx="0" class="uf" fill-opacity="0.08" stroke="none"/><rect x="188" y="12" width="24" height="24" rx="0"/><rect x="212" y="12" width="24" height="24" rx="0" class="uf" fill-opacity="0.08" stroke="none"/><rect x="212" y="12" width="24" height="24" rx="0"/><rect x="92" y="36" width="24" height="24" rx="0" class="uf" fill-opacity="0.4" stroke="none"/><rect x="92" y="36" width="24" height="24" rx="0"/><rect x="116" y="36" width="24" height="24" rx="0" class="uf" fill-opacity="0.4" stroke="none"/><rect x="116" y="36" width="24" height="24" rx="0"/><rect x="140" y="36" width="24" height="24" rx="0" class="uf" fill-opacity="0.08" stroke="none"/><rect x="140" y="36" width="24" height="24" rx="0"/><rect x="164" y="36" width="24" height="24" rx="0" class="uf" fill-opacity="0.08" stroke="none"/><rect x="164" y="36" width="24" height="24" rx="0"/><rect x="188" y="36" width="24" height="24" rx="0" class="uf" fill-opacity="0.08" stroke="none"/><rect x="188" y="36" width="24" height="24" rx="0"/><rect x="212" y="36" width="24" height="24" rx="0" class="uf" fill-opacity="0.08" stroke="none"/><rect x="212" y="36" width="24" height="24" rx="0"/><rect x="92" y="60" width="24" height="24" rx="0" class="uf" fill-opacity="0.4" stroke="none"/><rect x="92" y="60" width="24" height="24" rx="0"/><rect x="116" y="60" width="24" height="24" rx="0" class="uf" fill-opacity="0.4" stroke="none"/><rect x="116" y="60" width="24" height="24" rx="0"/><rect x="140" y="60" width="24" height="24" rx="0" class="uf" fill-opacity="0.4" stroke="none"/><rect x="140" y="60" width="24" height="24" rx="0"/><rect x="164" y="60" width="24" height="24" rx="0" class="uf" fill-opacity="0.08" stroke="none"/><rect x="164" y="60" width="24" height="24" rx="0"/><rect x="188" y="60" width="24" height="24" rx="0" class="uf" fill-opacity="0.08" stroke="none"/><rect x="188" y="60" width="24" height="24" rx="0"/><rect x="212" y="60" width="24" height="24" rx="0" class="uf" fill-opacity="0.08" stroke="none"/><rect x="212" y="60" width="24" height="24" rx="0"/><rect x="92" y="84" width="24" height="24" rx="0" class="uf" fill-opacity="0.4" stroke="none"/><rect x="92" y="84" width="24" height="24" rx="0"/><rect x="116" y="84" width="24" height="24" rx="0" class="uf" fill-opacity="0.4" stroke="none"/><rect x="116" y="84" width="24" height="24" rx="0"/><rect x="140" y="84" width="24" height="24" rx="0" class="uf" fill-opacity="0.4" stroke="none"/><rect x="140" y="84" width="24" height="24" rx="0"/><rect x="164" y="84" width="24" height="24" rx="0" class="uf" fill-opacity="0.4" stroke="none"/><rect x="164" y="84" width="24" height="24" rx="0"/><rect x="188" y="84" width="24" height="24" rx="0" class="uf" fill-opacity="0.08" stroke="none"/><rect x="188" y="84" width="24" height="24" rx="0"/><rect x="212" y="84" width="24" height="24" rx="0" class="uf" fill-opacity="0.08" stroke="none"/><rect x="212" y="84" width="24" height="24" rx="0"/><rect x="92" y="108" width="24" height="24" rx="0" class="uf" fill-opacity="0.4" stroke="none"/><rect x="92" y="108" width="24" height="24" rx="0"/><rect x="116" y="108" width="24" height="24" rx="0" class="uf" fill-opacity="0.4" stroke="none"/><rect x="116" y="108" width="24" height="24" rx="0"/><rect x="140" y="108" width="24" height="24" rx="0" class="uf" fill-opacity="0.4" stroke="none"/><rect x="140" y="108" width="24" height="24" rx="0"/><rect x="164" y="108" width="24" height="24" rx="0" class="uf" fill-opacity="0.4" stroke="none"/><rect x="164" y="108" width="24" height="24" rx="0"/><rect x="188" y="108" width="24" height="24" rx="0" class="uf" fill-opacity="0.4" stroke="none"/><rect x="188" y="108" width="24" height="24" rx="0"/><rect x="212" y="108" width="24" height="24" rx="0" class="uf" fill-opacity="0.08" stroke="none"/><rect x="212" y="108" width="24" height="24" rx="0"/><text x="78" y="77" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">n</text><text x="164" y="152" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">n + 1</text></svg>
<figcaption>Two equal staircases fill n rows of n + 1.</figcaption>
</figure>

:::formula Three sums to know by sight
$$\begin{aligned}\sum k&=\frac{n(n+1)}2\\\sum k^2&=\frac{n(n+1)(2n+1)}6\\\sum k^3&=\left[\frac{n(n+1)}2\right]^2\end{aligned}$$
k from 1 to n
:::

The third is the square of the first: ${1+8+27=36=6^2}.$ Aryabhata gave the rules for squares and cubes in 499. In Class 12 they return under the area below a curve.

```ng-explain
id: check-stairs
prompt: Find 1 + 2 + … + 20 and 1² + 2² + … + 10².
lines: 2
answer: 20 · 21 ÷ 2 = 210, and 10 · 11 · 21 ÷ 6 = 385.
```

**In one breath:** Two staircases make a rectangle; half of it is the sum.

## Which way in?

*NCERT, the whole chapter*

```ng-fill
id: way-fill
title: The question says … you start with …
cols: The question says | Your first line
row: which term is … | [[${ar^{n-1}=}$ …]]
row: two terms given | [[divide them]]
row: how many terms give … | [[${S_n=}$ …, find ${r^n}$]]
row: three numbers, product known | [[${\frac ar,\ a,\ ar}$]]
row: 5 + 55 + 555 | [[make nines]]
row: for ever, … | [[is r between −1 and 1?]]
row: insert n numbers | [[n + 1 steps]]
row: A.M. and G.M. given | [[sum 2A, product G²]]
row: show that … in G.P. | [[all in a and r]]
```

```ng-mnemonic
id: mn-sum
title: Which exponent goes where?
trick: The **term** stops **one short**; the **sum** goes the **whole way**.
meaning: Term n has the exponent **n − 1**. The sum of n terms has the exponent **n**.
prompt: Which exponent of r stands in the sum of n terms of a G.P.?
```

```ng-explain
id: check-way
prompt: A tree grows 2 m in year 1, and each year half as much as in the year before. Which first line, and how tall can it get?
lines: 2
answer: r = 1/2, and it goes on for ever: 2 ÷ (1 − 1/2) = 4 m.
```

**In one breath:** First ask: one term, a sum of n terms, or a sum for ever?

## Six answers

*Back to the first section*

1. **Farther than the Moon:** about 440 000 km. (Nobody can fold it that often.)
2. **The last square**, by exactly one grain.
3. **No.** The path closes in on 40 m.
4. **No.** 0.999… = 1.
5. **Down:** 96 of every 100 rupees are left.
6. **No.** It closes in on ${133\frac13}$ mg.

```ng-explain
id: six-final
prompt: Compare with your guesses. Which answer would you explain to a friend, and with which drawing?
lines: 2
answer: Good choices are puzzle 2 with the two bars or puzzle 4 with the square that fills up. Draw it without looking.
```

**In one breath:** What do I multiply by, how many times, and do I stop?
