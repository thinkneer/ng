# Ch 7 · Binomial Theorem

A power such as ${(a+b)^7}$ is seven equal brackets, multiplied. One question opens them all: **from how many brackets do I take the b, and in how many ways?**

*Read beside the book:* [NCERT Mathematics Class 11, Chapter 7](https://ncert.nic.in/textbook.php?kemh1=7-14). The italic line under a heading names the place there. In the drawings gold belongs to **b, the second part of the bracket**.

:::tip You need from earlier
- **Identities** for ${(a+b)^2}$ and ${(a+b)^3}$ (Class 9).
- **Laws of powers**: ${(3x)^4=81x^4}{,}$ ${x^{-1}=\frac1x}.$
- **Combinations** ${{}^{n}C_{r}}$ and Pascal's rule (Ch 6).
- **Factorials** and cancelling them (Ch 6).
:::

## Six puzzles to settle

*NCERT 7.1*

<figure class="fig" id="six">
<svg viewBox="0 0 340 172" role="img" aria-label="Six small question cards" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="6" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="16" y="23" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">1</text><text x="58" y="48" font-size="13.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">11⁴ = 14641</text><text x="58" y="68" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">whose digits?</text><rect x="118" y="6" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="128" y="23" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">2</text><text x="170" y="48" font-size="13.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">(a + b)⁷</text><text x="170" y="68" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">how many terms?</text><rect x="230" y="6" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="240" y="23" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">3</text><text x="282" y="48" font-size="13.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">+1 % a day</text><text x="282" y="68" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">after 365 days?</text><rect x="6" y="90" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="16" y="107" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">4</text><text x="58" y="132" font-size="13.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">8¹⁰⁰ days</text><text x="58" y="152" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">which weekday?</text><rect x="118" y="90" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="128" y="107" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">5</text><text x="170" y="132" font-size="13.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">(√5 + 2)⁴</text><text x="170" y="152" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">almost whole?</text><rect x="230" y="90" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="240" y="107" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">6</text><text x="282" y="132" font-size="13.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">10 coin tosses</text><text x="282" y="152" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">5 heads?</text></svg>
<figcaption>Six small questions. Guess first.</figcaption>
</figure>

1. 11² = 121, 11³ = 1331, 11⁴ = 14641. Where have you seen these digits? And why does 11⁵ break the pattern?
2. Seven equal brackets ${(a+b)}$ are multiplied out and tidied up. How many terms are left?
3. You get 1 % better every day. After 365 days, are you about 4, 5 or 38 times as good?
4. Today is Friday. Which weekday is it in 8¹⁰⁰ days?
5. A calculator says ${(\sqrt5+2)^4=321.9969}$ (rounded). Why so close to a whole number?
6. You toss a coin 10 times. How likely are exactly 5 heads: about 50 %, 25 % or 10 %?

```ng-explain
id: six-guess
prompt: On paper, write 1 to 6 with a guess for each. Leave a line free under every guess.
lines: 3
answer: Keep the page. The last section returns to all six.
```

**In one breath:** A power of a sum hides a pattern, and the pattern answers all six.

## The square and the cube

*NCERT 7.1*

An expression with two terms is a [[binomial]]. You know its square. Here it is as an area.

```ng-figure
id: square
title: A square of side a + b
svg:
<svg viewBox="0 0 340 214" role="img" aria-label="Square of side a plus b cut into a squared, two rectangles ab and b squared" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="90" y="30" width="100" height="100" rx="0" class="uf" fill-opacity="0.22" stroke="none"/><rect x="90" y="30" width="100" height="100" rx="0"/><rect x="190" y="30" width="60" height="100" rx="0" fill="#E0B400" fill-opacity="0.22"/><rect x="90" y="130" width="100" height="60" rx="0" fill="#E0B400" fill-opacity="0.22"/><rect x="190" y="130" width="60" height="60" rx="0" fill="#E0B400" fill-opacity="0.55"/><text x="140" y="60" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a²</text><text x="220" y="60" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">ab</text><text x="116" y="166" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">ab</text><text x="210" y="166" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b²</text><text x="140" y="20" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a</text><text x="220" y="20" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b</text><text x="74" y="85" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a</text><text x="74" y="165" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b</text></svg>
caption: Four pieces: one a², two equal rectangles ab, one b².
part: 175, 100 | a² | From both sides take a.
part: 238, 100 | ab | Take a from one side and b from the other. This happens twice.
part: 238, 172 | b² | From both sides take b.
```

So ${(a+b)^2=a^2+2ab+b^2}.$ With ${a=5}$ and ${b=3}{:}$ ${25+30+9=64}.$ Whoever forgets the 2ab loses 30.

A cube of side ${a+b}{,}$ cut the same way, falls into eight blocks.

<figure class="fig" id="cube">
<svg viewBox="0 0 340 204" role="img" aria-label="A cube of side a plus b taken apart into eight blocks" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M8,130h48v-48h-48z" class="uf" fill-opacity="0.22" stroke="none"/><path d="M8,130h48v-48h-48z"/><path d="M8,82l24.0,-24.0h48l-24.0,24.0z" class="uf" fill-opacity="0.22" stroke="none"/><path d="M8,82l24.0,-24.0h48l-24.0,24.0z"/><path d="M56,130l24.0,-24.0v-48l-24.0,24.0z" class="uf" fill-opacity="0.22" stroke="none"/><path d="M56,130l24.0,-24.0v-48l-24.0,24.0z"/><path d="M98,52h48v-16h-48z" fill="#E0B400" fill-opacity="0.22"/><path d="M98,36l24.0,-24.0h48l-24.0,24.0z" fill="#E0B400" fill-opacity="0.22"/><path d="M146,52l24.0,-24.0v-16l-24.0,24.0z" fill="#E0B400" fill-opacity="0.22"/><path d="M98,100h48v-16h-48z" fill="#E0B400" fill-opacity="0.22"/><path d="M98,84l24.0,-24.0h48l-24.0,24.0z" fill="#E0B400" fill-opacity="0.22"/><path d="M146,100l24.0,-24.0v-16l-24.0,24.0z" fill="#E0B400" fill-opacity="0.22"/><path d="M98,148h48v-16h-48z" fill="#E0B400" fill-opacity="0.22"/><path d="M98,132l24.0,-24.0h48l-24.0,24.0z" fill="#E0B400" fill-opacity="0.22"/><path d="M146,148l24.0,-24.0v-16l-24.0,24.0z" fill="#E0B400" fill-opacity="0.22"/><path d="M204,52h48v-16h-48z" fill="#E0B400" fill-opacity="0.4"/><path d="M204,36l8.0,-8.0h48l-8.0,8.0z" fill="#E0B400" fill-opacity="0.4"/><path d="M252,52l8.0,-8.0v-16l-8.0,8.0z" fill="#E0B400" fill-opacity="0.4"/><path d="M204,100h48v-16h-48z" fill="#E0B400" fill-opacity="0.4"/><path d="M204,84l8.0,-8.0h48l-8.0,8.0z" fill="#E0B400" fill-opacity="0.4"/><path d="M252,100l8.0,-8.0v-16l-8.0,8.0z" fill="#E0B400" fill-opacity="0.4"/><path d="M204,148h48v-16h-48z" fill="#E0B400" fill-opacity="0.4"/><path d="M204,132l8.0,-8.0h48l-8.0,8.0z" fill="#E0B400" fill-opacity="0.4"/><path d="M252,148l8.0,-8.0v-16l-8.0,8.0z" fill="#E0B400" fill-opacity="0.4"/><path d="M296,108h16v-16h-16z" fill="#E0B400" fill-opacity="0.7"/><path d="M296,92l8.0,-8.0h16l-8.0,8.0z" fill="#E0B400" fill-opacity="0.7"/><path d="M312,108l8.0,-8.0v-16l-8.0,8.0z" fill="#E0B400" fill-opacity="0.7"/><text x="44" y="176" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">1 ×</text><text x="44" y="196" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a³</text><text x="134" y="176" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">3 ×</text><text x="134" y="196" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a²b</text><text x="232" y="176" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">3 ×</text><text x="232" y="196" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">ab²</text><text x="308" y="176" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">1 ×</text><text x="308" y="196" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b³</text></svg>
<figcaption>Taken apart: 1 + 3 + 3 + 1 = 8 blocks.</figcaption>
</figure>

$$(a+b)^3=a^3+3a^2b+3ab^2+b^3$$

For a fourth power there is no such solid to cut. We need another idea.

```ng-explain
id: check-cube
prompt: Take a = 4 and b = 1. Write the volumes of all eight blocks and add them.
lines: 2
answer: 64 + 3 · 16 + 3 · 4 + 1 = 64 + 48 + 12 + 1 = 125 = 5³.
```

**In one breath:** The pieces of a square and a cube already show the numbers 1, 2, 1 and 1, 3, 3, 1.

## One letter from each bracket

*The idea behind NCERT 7.2*

How do you multiply three brackets? By the [[distributive law|distributive-law]] every product takes **one letter from each bracket**.

```ng-steps
id: pick
title: Where does 3a²b come from?
svg:
<svg viewBox="0 0 340 186" role="img" aria-label="Three brackets, one letter taken from each" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><g data-step="1"><rect x="38" y="30" width="44" height="96" rx="8" stroke-opacity="0.4"/><text x="60" y="60" font-size="20" text-anchor="middle" class="uf" stroke="none" font-weight="700">a</text><text x="60" y="112" font-size="20" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b</text><rect x="128" y="30" width="44" height="96" rx="8" stroke-opacity="0.4"/><text x="150" y="60" font-size="20" text-anchor="middle" class="uf" stroke="none" font-weight="700">a</text><text x="150" y="112" font-size="20" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b</text><rect x="218" y="30" width="44" height="96" rx="8" stroke-opacity="0.4"/><text x="240" y="60" font-size="20" text-anchor="middle" class="uf" stroke="none" font-weight="700">a</text><text x="240" y="112" font-size="20" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b</text><text x="60" y="86" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">+</text><text x="150" y="86" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">+</text><text x="240" y="86" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">+</text><text x="150" y="20" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">(a + b)(a + b)(a + b)</text></g><g data-step="2"><path d="M60,54 L150,106 L240,54" stroke="#E0B400" stroke-width="2.5"/><circle cx="60" cy="54" r="15" class="u" stroke-width="2.5"/><circle cx="150" cy="106" r="15" stroke="#E0B400" stroke-width="2.5"/><circle cx="240" cy="54" r="15" class="u" stroke-width="2.5"/><text x="296" y="56" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a·b·a</text></g><g data-step="3"><text x="296" y="80" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a·a·b</text><text x="296" y="104" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b·a·a</text></g><g data-step="4"><rect x="76" y="142" width="148" height="34" rx="8" fill="#E0B400" fill-opacity="0.22"/><text x="150" y="165" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3 ways, so 3a²b</text></g></svg>
step: Three brackets. Go through them from left to right and take one letter each time.
step: Take a, then **b**, then a. The product is a·b·a, that is a²b.
step: The b could also come from the third bracket or from the first. That is a²b again.
step: One b out of three brackets: **3 ways**. So the number in front of a²b is 3.
```

Two choices in each of three brackets make ${2^3=8}$ products. Nothing is lost and nothing comes twice.

```ng-explain
id: check-pick
prompt: Four brackets (a + b). How many products are there before you tidy up? Write all that contain exactly one b.
lines: 2
answer: 2⁴ = 16 products. With one b: baaa, abaa, aaba, aaab. So the term is 4a³b.
```

**In one breath:** Multiplying out means: take one letter from each bracket, in every possible way.

## Sort the words

*Bridge to Ch 6*

Write the eight products as words and sort them by the number of b.

<figure class="fig" id="words">
<svg viewBox="0 0 340 166" role="img" aria-label="Eight words of three letters sorted by the number of b" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="44" y="18" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">no b</text><rect x="11" y="28" width="22" height="22" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="11" y="28" width="22" height="22" rx="3"/><text x="22" y="44" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a</text><rect x="33" y="28" width="22" height="22" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="33" y="28" width="22" height="22" rx="3"/><text x="44" y="44" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a</text><rect x="55" y="28" width="22" height="22" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="55" y="28" width="22" height="22" rx="3"/><text x="66" y="44" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a</text><text x="44" y="134" font-size="20" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><text x="44" y="156" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">a³</text><text x="128" y="18" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">one b</text><rect x="95" y="28" width="22" height="22" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="95" y="28" width="22" height="22" rx="3"/><text x="106" y="44" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a</text><rect x="117" y="28" width="22" height="22" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="117" y="28" width="22" height="22" rx="3"/><text x="128" y="44" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a</text><rect x="139" y="28" width="22" height="22" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="150" y="44" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b</text><rect x="95" y="56" width="22" height="22" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="95" y="56" width="22" height="22" rx="3"/><text x="106" y="72" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a</text><rect x="117" y="56" width="22" height="22" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="128" y="72" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b</text><rect x="139" y="56" width="22" height="22" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="139" y="56" width="22" height="22" rx="3"/><text x="150" y="72" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a</text><rect x="95" y="84" width="22" height="22" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="106" y="100" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b</text><rect x="117" y="84" width="22" height="22" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="117" y="84" width="22" height="22" rx="3"/><text x="128" y="100" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a</text><rect x="139" y="84" width="22" height="22" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="139" y="84" width="22" height="22" rx="3"/><text x="150" y="100" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a</text><text x="128" y="134" font-size="20" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><text x="128" y="156" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">a²b</text><text x="212" y="18" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">two b</text><rect x="179" y="28" width="22" height="22" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="179" y="28" width="22" height="22" rx="3"/><text x="190" y="44" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a</text><rect x="201" y="28" width="22" height="22" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="212" y="44" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b</text><rect x="223" y="28" width="22" height="22" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="234" y="44" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b</text><rect x="179" y="56" width="22" height="22" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="190" y="72" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b</text><rect x="201" y="56" width="22" height="22" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="201" y="56" width="22" height="22" rx="3"/><text x="212" y="72" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a</text><rect x="223" y="56" width="22" height="22" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="234" y="72" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b</text><rect x="179" y="84" width="22" height="22" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="190" y="100" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b</text><rect x="201" y="84" width="22" height="22" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="212" y="100" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b</text><rect x="223" y="84" width="22" height="22" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="223" y="84" width="22" height="22" rx="3"/><text x="234" y="100" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a</text><text x="212" y="134" font-size="20" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><text x="212" y="156" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">ab²</text><text x="296" y="18" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">three b</text><rect x="263" y="28" width="22" height="22" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="274" y="44" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b</text><rect x="285" y="28" width="22" height="22" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="296" y="44" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b</text><rect x="307" y="28" width="22" height="22" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="318" y="44" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b</text><text x="296" y="134" font-size="20" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><text x="296" y="156" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">b³</text></svg>
<figcaption>All words from three brackets. The heights of the piles are 1, 3, 3, 1.</figcaption>
</figure>

All words in one pile are [[like terms|like-terms]], so they are added. How high is the pile with ${r}$ letters b? Choose the ${r}$ brackets that give the b. The order does not matter, so it is a [[combination]]: ${{}^{n}C_{r}}.$

:::formula What the number in front counts
$$\text{number of }a^{n-r}b^{r}={}^{n}C_{r}$$
choose the ${r}$ brackets that give ${b}$
:::

That is why these numbers are called [[binomial coefficients|binomial-coefficient]].

```ng-mnemonic
id: mn-r
title: What does r count?
trick: **r** = the b**r**ackets that gave **b**.
meaning: ${{}^{n}C_{r}}$ stands with ${b^{r}}{:}$ the lower number and the exponent of b are always the same.
prompt: In the term with b³, what is the lower number of ⁿCᵣ?
```

```ng-explain
id: check-words
prompt: What is the number in front of a³b² in (a + b)⁵? Say which brackets you are choosing.
lines: 2
answer: Choose the 2 brackets out of 5 that give b: ⁵C₂ = 10. The other 3 give a.
```

**In one breath:** The coefficient counts the ways to choose the brackets that give b.

## Pascal's triangle

*NCERT 7.2, Fig 7.1 to 7.3*

Write the numbers row by row: [[Pascal's triangle|pascals-triangle]]. You built it in Chapter 6 from teams. Now each row opens a bracket.

```ng-figure
id: triangle
title: Row n belongs to (a + b)ⁿ
svg:
<svg viewBox="0 0 340 204" role="img" aria-label="Pascal triangle from row 0 to row 6" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M138.0,137L151.65,147" class="u" stroke-width="2"/><path d="M180.0,137L166.35,147" class="u" stroke-width="2"/><circle cx="159.0" cy="157" r="14" class="uf" fill-opacity="0.22" stroke="none"/><text x="180" y="22" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="4" y="22" font-size="12" text-anchor="start" fill="currentColor" stroke="none" fill-opacity="0.8">n = 0</text><text x="159" y="50" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="201" y="50" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="4" y="50" font-size="12" text-anchor="start" fill="currentColor" stroke="none" fill-opacity="0.8">n = 1</text><text x="138" y="78" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="180" y="78" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">2</text><text x="222" y="78" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="4" y="78" font-size="12" text-anchor="start" fill="currentColor" stroke="none" fill-opacity="0.8">n = 2</text><text x="117" y="106" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="159" y="106" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">3</text><text x="201" y="106" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">3</text><text x="243" y="106" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="4" y="106" font-size="12" text-anchor="start" fill="currentColor" stroke="none" fill-opacity="0.8">n = 3</text><text x="96" y="134" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="138" y="134" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">4</text><text x="180" y="134" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">6</text><text x="222" y="134" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">4</text><text x="264" y="134" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="4" y="134" font-size="12" text-anchor="start" fill="currentColor" stroke="none" fill-opacity="0.8">n = 4</text><text x="75" y="162" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="117" y="162" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">5</text><text x="159" y="162" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">10</text><text x="201" y="162" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">10</text><text x="243" y="162" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">5</text><text x="285" y="162" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="4" y="162" font-size="12" text-anchor="start" fill="currentColor" stroke="none" fill-opacity="0.8">n = 5</text><text x="54" y="190" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="96" y="190" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">6</text><text x="138" y="190" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">15</text><text x="180" y="190" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">20</text><text x="222" y="190" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">15</text><text x="264" y="190" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">6</text><text x="306" y="190" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="4" y="190" font-size="12" text-anchor="start" fill="currentColor" stroke="none" fill-opacity="0.8">n = 6</text></svg>
caption: Each inner number is the sum of the two above it.
part: 262, 50 | Row 1 | 1, 1: that is a + b itself.
part: 300, 78 | Row 2 | 1, 2, 1: a² + 2ab + b².
part: 296, 134 | Row 4 | 1, 4, 6, 4, 1. Its neighbours 4 and 6 give the 10 below.
part: 326, 162 | Row 5 | 1, 5, 10, 10, 5, 1: the sum is 32.
```

The row number is the second number in the row: row 6 begins 1, 6. In India the same figure is known as [[Meru Prastara|meru-prastara]], the staircase of Mount Meru.

```ng-draw
id: draw-triangle
title: Pascal's triangle to row 6
svg: ref: notes#triangle
time: 3
```

```ng-video
id: video-pascal
title: The mathematical secrets of Pascal’s triangle - Wajdi Mohamed Ratemi
youtube: https://www.youtube.com/watch?v=XMriWTvPXHI
channel: TED-Ed
note: Then write rows 7 and 8 on paper and check that their sums are 128 and 256.
```

```ng-fill
id: tri-fill
title: Which row, which number?
cols: Power | Look at | Number
row: ${(a+b)^5}$ | a²b³ | [[10]]
row: ${(a+b)^6}$ | a³b³ | [[20]]
row: ${(a+b)^6}$ | ab⁵ | [[6]]
row: ${(a+b)^7}$ | a⁵b² | [[21]]
```

**In one breath:** Row n of Pascal's triangle holds the coefficients of (a + b)ⁿ.

## Why do neighbours add up?

*NCERT 7.2, after Fig 7.1*

From ${(a+b)^3}$ to ${(a+b)^4}$ you multiply once more by ${a+b}{:}$ once by a, once by b. The second copy moves one place to the right.

<figure class="fig" id="shift">
<svg viewBox="0 0 340 162" role="img" aria-label="Row 1 3 3 1 written twice, the second time moved by one place, added to 1 4 6 4 1" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="62" y="30" width="44" height="30" rx="5" class="uf" fill-opacity="0.22" stroke="none"/><rect x="62" y="30" width="44" height="30" rx="5"/><text x="84" y="51" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><rect x="118" y="68" width="44" height="30" rx="5" fill="#E0B400" fill-opacity="0.55"/><text x="140" y="89" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><rect x="118" y="30" width="44" height="30" rx="5" class="uf" fill-opacity="0.22" stroke="none"/><rect x="118" y="30" width="44" height="30" rx="5"/><text x="140" y="51" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><rect x="174" y="68" width="44" height="30" rx="5" fill="#E0B400" fill-opacity="0.55"/><text x="196" y="89" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><rect x="174" y="30" width="44" height="30" rx="5" class="uf" fill-opacity="0.22" stroke="none"/><rect x="174" y="30" width="44" height="30" rx="5"/><text x="196" y="51" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><rect x="230" y="68" width="44" height="30" rx="5" fill="#E0B400" fill-opacity="0.55"/><text x="252" y="89" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><rect x="230" y="30" width="44" height="30" rx="5" class="uf" fill-opacity="0.22" stroke="none"/><rect x="230" y="30" width="44" height="30" rx="5"/><text x="252" y="51" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><rect x="286" y="68" width="44" height="30" rx="5" fill="#E0B400" fill-opacity="0.55"/><text x="308" y="89" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><text x="28" y="51" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">× a</text><text x="28" y="89" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">× b</text><path d="M56,108H332"/><text x="84" y="130" font-size="18" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><text x="84" y="152" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">a⁴</text><text x="140" y="130" font-size="18" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">4</text><text x="140" y="152" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">a³b</text><text x="196" y="130" font-size="18" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">6</text><text x="196" y="152" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">a²b²</text><text x="252" y="130" font-size="18" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">4</text><text x="252" y="152" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">ab³</text><text x="308" y="130" font-size="18" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><text x="308" y="152" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">b⁴</text><text x="28" y="130" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">sum</text></svg>
<figcaption>Two copies of row 3, the second one step further. Add downwards.</figcaption>
</figure>

:::formula Pascal's rule
$${}^{n}C_{r}+{}^{n}C_{r-1}={}^{n+1}C_{r}$$
:::

Now puzzle 1 opens. Multiplying by 11 = 10 + 1 does the same with digits: 1331 and 1331, one place apart, give 14641.

:::tip Row 5 has two-digit numbers
1, 5, 10, 10, 5, 1 cannot stand side by side as digits. A 10 has to be [[carried|carry]]: ${11^5=161051}.$
:::

```ng-explain
id: check-shift
prompt: Get row 6 from row 5 by writing it twice, one place apart.
lines: 3
answer: 1 5 10 10 5 1 and, shifted, 1 5 10 10 5 1. The sums are 1, 6, 15, 20, 15, 6, 1.
```

**In one breath:** One more bracket: copy the row, shift it, add.

## The shape of every expansion

*NCERT 7.2, observations (i) to (iii)*

<figure class="fig" id="stairs">
<svg viewBox="0 0 340 170" role="img" aria-label="Six columns of five boxes, one more b in each" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="42" y="18" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><rect x="26" y="28" width="32" height="20" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="26" y="28" width="32" height="20" rx="3"/><text x="42" y="43" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">a</text><rect x="26" y="50" width="32" height="20" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="26" y="50" width="32" height="20" rx="3"/><text x="42" y="65" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">a</text><rect x="26" y="72" width="32" height="20" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="26" y="72" width="32" height="20" rx="3"/><text x="42" y="87" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">a</text><rect x="26" y="94" width="32" height="20" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="26" y="94" width="32" height="20" rx="3"/><text x="42" y="109" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">a</text><rect x="26" y="116" width="32" height="20" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="26" y="116" width="32" height="20" rx="3"/><text x="42" y="131" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">a</text><text x="42" y="160" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a⁵</text><text x="94" y="18" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">5</text><rect x="78" y="28" width="32" height="20" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="78" y="28" width="32" height="20" rx="3"/><text x="94" y="43" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">a</text><rect x="78" y="50" width="32" height="20" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="78" y="50" width="32" height="20" rx="3"/><text x="94" y="65" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">a</text><rect x="78" y="72" width="32" height="20" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="78" y="72" width="32" height="20" rx="3"/><text x="94" y="87" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">a</text><rect x="78" y="94" width="32" height="20" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="78" y="94" width="32" height="20" rx="3"/><text x="94" y="109" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">a</text><rect x="78" y="116" width="32" height="20" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="94" y="131" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">b</text><text x="94" y="160" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a⁴b</text><text x="146" y="18" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">10</text><rect x="130" y="28" width="32" height="20" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="130" y="28" width="32" height="20" rx="3"/><text x="146" y="43" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">a</text><rect x="130" y="50" width="32" height="20" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="130" y="50" width="32" height="20" rx="3"/><text x="146" y="65" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">a</text><rect x="130" y="72" width="32" height="20" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="130" y="72" width="32" height="20" rx="3"/><text x="146" y="87" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">a</text><rect x="130" y="94" width="32" height="20" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="146" y="109" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">b</text><rect x="130" y="116" width="32" height="20" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="146" y="131" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">b</text><text x="146" y="160" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a³b²</text><text x="198" y="18" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">10</text><rect x="182" y="28" width="32" height="20" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="182" y="28" width="32" height="20" rx="3"/><text x="198" y="43" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">a</text><rect x="182" y="50" width="32" height="20" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="182" y="50" width="32" height="20" rx="3"/><text x="198" y="65" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">a</text><rect x="182" y="72" width="32" height="20" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="198" y="87" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">b</text><rect x="182" y="94" width="32" height="20" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="198" y="109" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">b</text><rect x="182" y="116" width="32" height="20" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="198" y="131" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">b</text><text x="198" y="160" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a²b³</text><text x="250" y="18" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">5</text><rect x="234" y="28" width="32" height="20" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="234" y="28" width="32" height="20" rx="3"/><text x="250" y="43" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">a</text><rect x="234" y="50" width="32" height="20" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="250" y="65" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">b</text><rect x="234" y="72" width="32" height="20" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="250" y="87" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">b</text><rect x="234" y="94" width="32" height="20" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="250" y="109" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">b</text><rect x="234" y="116" width="32" height="20" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="250" y="131" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">b</text><text x="250" y="160" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">ab⁴</text><text x="302" y="18" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><rect x="286" y="28" width="32" height="20" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="302" y="43" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">b</text><rect x="286" y="50" width="32" height="20" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="302" y="65" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">b</text><rect x="286" y="72" width="32" height="20" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="302" y="87" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">b</text><rect x="286" y="94" width="32" height="20" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="302" y="109" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">b</text><rect x="286" y="116" width="32" height="20" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="302" y="131" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">b</text><text x="302" y="160" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b⁵</text></svg>
<figcaption>From left to right one a turns into a b. Each column has five boxes.</figcaption>
</figure>

Look along the columns of ${(a+b)^5}.$ Such a written-out sum is the [[expansion]] of the power.

- The number of [[terms|term]] is **one more** than the [[index]]: 6 terms for the fifth power.
- The power of a falls, 5, 4, 3, 2, 1, 0. The power of b rises, 0, 1, 2, 3, 4, 5.
- In every term the two powers add up to 5.
- The numbers read the same from both ends.

:::tip One more than you think
${(a+b)^7}$ has **8** terms, because the power of b starts at 0, not at 1.
:::

```ng-fill
id: shape-fill
title: Complete (a + b)⁶
cols: Term | Number | Letters
row: 1st | [[1]] | [[a⁶]]
row: 2nd | [[6]] | [[a⁵b]]
row: 3rd | [[15]] | [[a⁴b²]]
row: 4th | [[20]] | [[a³b³]]
row: last | [[1]] | [[b⁶]]
```

**In one breath:** n + 1 terms; a goes down, b goes up, the sum of the powers stays n.

## Expand with three rows

*NCERT 7.2, example with (2x + 3y)⁵ · Exercise 7.1, Q 1–5*

Expand ${(3x+2)^4}.$ Here a is **3x**, the whole of it, and b is 2. Write three rows and multiply downwards.

<figure class="fig" id="rows">
<svg viewBox="0 0 340 166" role="img" aria-label="Three rows multiplied downwards for the fourth power of 3x plus 2" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="30" y="41" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">row 4</text><rect x="60" y="20" width="52" height="30" rx="4" stroke-opacity="0.4"/><text x="86" y="40" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">1</text><rect x="116" y="20" width="52" height="30" rx="4" stroke-opacity="0.4"/><text x="142" y="40" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">4</text><rect x="172" y="20" width="52" height="30" rx="4" stroke-opacity="0.4"/><text x="198" y="40" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">6</text><rect x="228" y="20" width="52" height="30" rx="4" stroke-opacity="0.4"/><text x="254" y="40" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">4</text><rect x="284" y="20" width="52" height="30" rx="4" stroke-opacity="0.4"/><text x="310" y="40" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="30" y="77" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3x</text><rect x="60" y="56" width="52" height="30" rx="4" class="uf" fill-opacity="0.22" stroke="none"/><rect x="60" y="56" width="52" height="30" rx="4"/><text x="86" y="76" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">81x⁴</text><rect x="116" y="56" width="52" height="30" rx="4" class="uf" fill-opacity="0.22" stroke="none"/><rect x="116" y="56" width="52" height="30" rx="4"/><text x="142" y="76" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">27x³</text><rect x="172" y="56" width="52" height="30" rx="4" class="uf" fill-opacity="0.22" stroke="none"/><rect x="172" y="56" width="52" height="30" rx="4"/><text x="198" y="76" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">9x²</text><rect x="228" y="56" width="52" height="30" rx="4" class="uf" fill-opacity="0.22" stroke="none"/><rect x="228" y="56" width="52" height="30" rx="4"/><text x="254" y="76" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">3x</text><rect x="284" y="56" width="52" height="30" rx="4" class="uf" fill-opacity="0.22" stroke="none"/><rect x="284" y="56" width="52" height="30" rx="4"/><text x="310" y="76" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="30" y="113" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">2</text><rect x="60" y="92" width="52" height="30" rx="4" fill="#E0B400" fill-opacity="0.22"/><text x="86" y="112" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">1</text><rect x="116" y="92" width="52" height="30" rx="4" fill="#E0B400" fill-opacity="0.22"/><text x="142" y="112" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">2</text><rect x="172" y="92" width="52" height="30" rx="4" fill="#E0B400" fill-opacity="0.22"/><text x="198" y="112" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">4</text><rect x="228" y="92" width="52" height="30" rx="4" fill="#E0B400" fill-opacity="0.22"/><text x="254" y="112" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">8</text><rect x="284" y="92" width="52" height="30" rx="4" fill="#E0B400" fill-opacity="0.22"/><text x="310" y="112" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none">16</text><path d="M64,134H336"/><text x="86" y="156" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">81x⁴</text><text x="142" y="156" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">216x³</text><text x="198" y="156" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">216x²</text><text x="254" y="156" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">96x</text><text x="310" y="156" font-size="14.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">16</text><text x="30" y="156" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">times</text></svg>
<figcaption>Row 4, falling powers of 3x, rising powers of 2.</figcaption>
</figure>

:::skeleton Expand (3x + 2)⁴ (2 marks)
$$\begin{aligned}&(3x)^4+4(3x)^3\cdot2+6(3x)^2\cdot2^2\\&\quad+4(3x)\cdot2^3+2^4\quad[1]\end{aligned}$$
$$\boxed{\begin{aligned}&81x^4+216x^3+216x^2\\&\quad+96x+16\end{aligned}}\quad[1]$$
:::

:::tip Keep the brackets
${(3x)^4}$ is ${81x^4}{,}$ not ${3x^4}.$ The number has a power too. Most marks in this chapter are lost here.
:::

**A quick test:** put ${x=1}.$ Left ${5^4=625}{,}$ right ${81+216+216+96+16=625}.$ It takes ten seconds and finds most slips.

```ng-numerical
id: num-coef
title: One coefficient
question: What is the coefficient of ${x^3}$ in the expansion of ${({{p}}x+{{q}})^5}$?
var: p | 2 | 4 | 1
var: q | 1 | 5 | 1
answer: 10*p^3*q^2
unit:
dp: 0
tol: 0.1
step: ${x^3}$ needs three brackets with {{p}}x and two with {{q}}. That is 5 · 4 ÷ 2 = 10 ways.
step: ${10\cdot{{p}}^3\cdot{{q}}^2=}$ **{{10*p^3*q^2:0}}**
```

**In one breath:** Row, falling powers, rising powers: multiply downwards, then test with x = 1.

## The binomial theorem

*NCERT 7.2.1, Observations 1–5*

For the 12th power nobody wants to write twelve rows. With ${{}^{n}C_{r}}$ you get any row at once. This is the [[binomial theorem|binomial-theorem]].

:::formula Binomial theorem
$$\begin{aligned}(a+b)^n={}&{}^{n}C_{0}\,a^n+{}^{n}C_{1}\,a^{n-1}b\\&+{}^{n}C_{2}\,a^{n-2}b^2+\cdots\\&+{}^{n}C_{n}\,b^n\end{aligned}$$
${n}$ = 1, 2, 3, …; a and b any numbers or expressions
:::

There is a short form. The sign Σ (sigma) says “add up”, here for ${r}$ from 0 to ${n}{:}$

$$(a+b)^n=\sum_{r=0}^{n}{}^{n}C_{r}\,a^{n-r}b^{r}$$

The first terms of ${(1+x)^{12}}$ now cost one line: ${1+12x+66x^2+220x^3+\cdots}$

```ng-video
id: video-cases
title: Some special cases of (a+b)^n | Binomial Theorem | Grade 11 | Math | Khan Academy
youtube: https://www.youtube.com/watch?v=5g_koVnNvIQ
channel: Khan Academy India - English
note: Then write the expansion of (1 + x)⁶ from memory and put x = 1.
```

```ng-explain
id: check-theorem
prompt: Write the first three terms of (a + b)¹⁰. How many terms follow?
lines: 2
answer: a¹⁰ + 10a⁹b + 45a⁸b². There are 11 terms in all, so 8 follow.
```

**In one breath:** (a + b)ⁿ is the sum of all ⁿCᵣ aⁿ⁻ʳbʳ for r from 0 to n.

## Proof one: choose

*Beside NCERT 7.2.1*

You have seen the proof already. It needs four sentences.

```ng-derive
id: derive-choose
title: Prove the theorem by counting
prompt: Explain why ${(a+b)^n}$ contains the term ${{}^{n}C_{r}\,a^{n-r}b^{r}}$ for each ${r}$ from 0 to ${n}{,}$ and nothing else.
time: 5
check: ${(a+b)^n}$ is a product of ${n}$ equal brackets; every product takes one letter from each | 1
check: If ${r}$ brackets give b, the other ${n-r}$ give a: the product is ${a^{n-r}b^{r}}$ | 1
check: The ${r}$ brackets can be chosen in ${{}^{n}C_{r}}$ ways, so this product occurs ${{}^{n}C_{r}}$ times | 1
check: ${r}$ can be 0, 1, …, ${n}{;}$ add all these terms | 1
```

```ng-explain
id: check-proof
prompt: Why can (a + b)⁵ not contain a term a²b²?
lines: 2
answer: Each of the five brackets gives one letter, so every product has five letters. a²b² has only four.
```

**In one breath:** Choose r brackets for b, the others give a: that is the whole proof.

## Proof two: step by step

*NCERT 7.2.1, Proof*

The book uses [[mathematical induction|mathematical-induction]]. Think of a ladder. Show that you can stand on the first rung. Show that from any rung you reach the next. Then you reach them all.

1. **First rung:** ${n=1}$ gives ${{}^{1}C_{0}a+{}^{1}C_{1}b=a+b}.$ True.
2. **Suppose** the theorem holds for ${n=k}.$
3. **Next rung:** multiply by ${a+b}.$ Row ${k}$ appears twice, one place apart, as in the drawing with the shifted rows. The term ${a^{k+1-r}b^{r}}$ gets
$${}^{k}C_{r}+{}^{k}C_{r-1}={}^{k+1}C_{r}$$
4. That is the theorem for ${k+1}.$ So it holds for every ${n}.$

The full version in signs is on the Sheets page of this chapter.

```ng-explain
id: check-induction
prompt: Someone tests the theorem for n = 1, 2, 3, 4 and says it is proved. What is missing?
lines: 2
answer: The step from any k to k + 1. Four examples say nothing about n = 5.
```

**In one breath:** True for 1; and if true for k, then by Pascal's rule for k + 1.

## A minus sign

*NCERT 7.2.2 (i) · Exercise 7.1, Q 1–3*

Read ${a-b}$ as ${a+(-b)}.$ An even power of ${-b}$ is positive, an odd power negative. So the signs **alternate**, starting with plus.

:::formula Power of a difference
$$\begin{aligned}(a-b)^n={}&{}^{n}C_{0}\,a^n-{}^{n}C_{1}\,a^{n-1}b\\&+{}^{n}C_{2}\,a^{n-2}b^2-\cdots\\&+(-1)^n\,{}^{n}C_{n}\,b^n\end{aligned}$$
:::

$$\begin{aligned}(x-3)^4={}&x^4-12x^3+54x^2\\&-108x+81\end{aligned}$$

Test with ${x=1}{:}$ ${(-2)^4=16}$ and ${1-12+54-108+81=16}.$

:::tip Where does the last sign point?
If n is even, the last term is plus: ${+81}.$ If n is odd, it is minus. The sign belongs to b, never to the coefficient ${{}^{n}C_{r}}.$
:::

```ng-fill
id: minus-fill
title: Signs only
cols: Power | Signs
row: ${(x-y)^3}$ | [[$+\;-\;+\;-$]]
row: ${(x-y)^4}$ | [[$+\;-\;+\;-\;+$]]
row: 3rd term of ${(x-y)^9}$ | [[plus]]
row: last term of ${(1-2x)^5}$ | [[minus]]
```

**In one breath:** With a minus the signs change in turn: plus, minus, plus, …

## When x is also below

*NCERT Example 1 · Exercise 7.1, Q 2, 4, 5*

:::skeleton Expand (x + 2/x)⁴, x ≠ 0 (3 marks)
$$\begin{aligned}&x^4+4x^3\cdot\frac2x+6x^2\cdot\frac4{x^2}\\&\quad+4x\cdot\frac8{x^3}+\frac{16}{x^4}\quad[2]\end{aligned}$$
$$\boxed{x^4+8x^2+24+\frac{32}{x^2}+\frac{16}{x^4}}\ [1]$$
:::

The powers of x go 4, 2, 0, −2, −4. Each step takes one x away above and puts one below, so the power falls by **2**. In the middle x cancels completely: 24 is the [[constant term|constant-term]].

```ng-numerical
id: num-const
title: The term without x
question: Find the term without ${x}$ in ${\left(x+\dfrac{ {{c}} }{x}\right)^4}{,}$ ${x\ne0}.$
var: c | 2 | 9 | 1
answer: 6*c^2
unit:
dp: 0
tol: 0.1
step: As many x above as below: two brackets give x, two give {{c}}/x
step: There are 6 ways, so ${6\cdot{{c}}^2=6\cdot{{c^2}}=}$ **{{6*c^2:0}}**
```

**In one breath:** Watch the power of x from term to term; where it is 0 stands the constant term.

## One plus x

*NCERT 7.2.2 (ii), (iii)*

The simplest case has ${a=1}.$ All powers of 1 vanish and the bare numbers remain.

:::formula The expansion you use most
$$\begin{aligned}(1+x)^n={}&1+nx+\frac{n(n-1)}2x^2\\&+\cdots+x^n\end{aligned}$$
:::

Read it backwards as well: the numbers in front of x, x², x³ tell you n. If a power ${(1+x)^n}$ begins ${1+9x+\cdots}{,}$ then ${n=9}$ and the next term is ${36x^2}.$

:::skeleton Find a and n (3 marks)
${(1+ax)^n=1+10x+40x^2+\cdots}$

$$na=10,\quad\frac{n(n-1)}2a^2=40\quad[1]$$
From the first ${n^2a^2=100}.$ The second says ${n^2a^2-na^2=80}{,}$ so ${na^2=20}\ [1]$

Divide by ${na=10}{:}$
$$\boxed{a=2,\ n=5}\quad[1]$$
:::

```ng-numerical
id: num-third
title: The number in front of x²
question: What is the coefficient of ${x^2}$ in ${(1+{{k}}x)^{ {{n}} }}$?
var: n | 5 | 12 | 1
var: k | 2 | 5 | 1
answer: n*(n-1)/2*k^2
unit:
dp: 0
tol: 0.1
step: Choose 2 of {{n}} brackets: {{n}} · {{n-1}} ÷ 2 = {{n*(n-1)/2:0}}
step: Times ${ {{k}}^2={{k^2}} }{:}$ **{{n*(n-1)/2*k^2:0}}**
```

**In one breath:** (1 + x)ⁿ shows the bare binomial coefficients, starting 1, n, n(n − 1)/2.

## Put a number in for x

*NCERT 7.2.2 · Exercise 7.1, Q 14*

An [[identity]] holds for every x. So choose an x that makes one side easy.

- ${x=1}{:}$ ${{}^{n}C_{0}+{}^{n}C_{1}+\cdots+{}^{n}C_{n}=2^n}.$
- ${x=-1}{:}$ ${{}^{n}C_{0}-{}^{n}C_{1}+{}^{n}C_{2}-\cdots=0}.$
- ${x=3}{:}$ ${\sum 3^r\,{}^{n}C_{r}=4^n}.$

<figure class="fig" id="half">
<svg viewBox="0 0 340 200" role="img" aria-label="Row six drawn alternately up and down, both sums are 32" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M24,104H330"/><rect x="34" y="100.4" width="30" height="3.6" rx="0" class="uf" fill-opacity="0.22" stroke="none"/><rect x="34" y="100.4" width="30" height="3.6" rx="0"/><text x="49" y="94.4" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">+1</text><rect x="76" y="104" width="30" height="21.6" rx="0" fill="#E0B400" fill-opacity="0.55"/><text x="91" y="141.6" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">−6</text><rect x="118" y="50" width="30" height="54" rx="0" class="uf" fill-opacity="0.22" stroke="none"/><rect x="118" y="50" width="30" height="54" rx="0"/><text x="133" y="44" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">+15</text><rect x="160" y="104" width="30" height="72" rx="0" fill="#E0B400" fill-opacity="0.55"/><text x="175" y="192" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">−20</text><rect x="202" y="50" width="30" height="54" rx="0" class="uf" fill-opacity="0.22" stroke="none"/><rect x="202" y="50" width="30" height="54" rx="0"/><text x="217" y="44" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">+15</text><rect x="244" y="104" width="30" height="21.6" rx="0" fill="#E0B400" fill-opacity="0.55"/><text x="259" y="141.6" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">−6</text><rect x="286" y="100.4" width="30" height="3.6" rx="0" class="uf" fill-opacity="0.22" stroke="none"/><rect x="286" y="100.4" width="30" height="3.6" rx="0"/><text x="301" y="94.4" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">+1</text><text x="300" y="30" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">sum 32</text><text x="300" y="190" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">sum 32</text></svg>
<figcaption>Row 6 with changing signs. Up and down are equally long.</figcaption>
</figure>

The second line says: the numbers at even places add up to the same as those at odd places. Together they are ${2^n}{,}$ so each half is ${2^{n-1}}.$ For row 6 that is 32 and 32.

:::formula Sums of a row
all: ${2^n}$

even places: ${2^{n-1}}{,}$ odd places: ${2^{n-1}}$
:::

:::tip Sum of the coefficients
For ${(2x-3y)^5}$ put ${x=y=1}{:}$ ${(-1)^5=-1}.$ No expansion needed.
:::

```ng-explain
id: check-sum
prompt: What is ⁸C₀ + ⁸C₁ + … + ⁸C₈? And ∑ 5ʳ ·ⁿCᵣ for r from 0 to n?
lines: 2
answer: 2⁸ = 256. In the second sum x = 5, so it is (1 + 5)ⁿ = 6ⁿ.
```

**In one breath:** x = 1 adds up a row, x = −1 balances it.

## Powers without a calculator

*NCERT Example 2 · Exercise 7.1, Q 6–9*

Split the number so that one part is 10, 100 or 1000.

:::skeleton Work out 103⁴ (2 marks)
$$\begin{aligned}&(100+3)^4\\&=100^4+4\cdot100^3\cdot3+6\cdot100^2\cdot9\\&\quad+4\cdot100\cdot27+81\quad[1]\end{aligned}$$
$$\begin{aligned}&=100000000+12000000\\&\quad+540000+10800+81\end{aligned}$$
$$\boxed{112550881}\quad[1]$$
:::

For 97 take ${100-3}$ and mind the signs:

$$\begin{aligned}97^3&=1000000-90000\\&\quad+2700-27\\&=912673\end{aligned}$$

```ng-video
id: video-powers
title: Compute powers of integers | Binomial Theorem | Grade 11 | Math | Khan Academy
youtube: https://www.youtube.com/watch?v=6pj3Cxx5V7o
channel: Khan Academy India - English
note: Then work out 98⁴ on paper. The result should be 92236816.
```

```ng-numerical
id: num-cube
title: Cube in the head
question: Work out ${(100+{{d}})^3}.$
var: d | 1 | 9 | 1
answer: (100+d)^3
unit:
dp: 0
tol: 0.0000001
step: ${100^3+3\cdot100^2\cdot{{d}}+3\cdot100\cdot{{d}}^2+{{d}}^3}$
step: 1000000 + {{30000*d:0}} + {{300*d^2:0}} + {{d^3:0}} = **{{(100+d)^3:0}}**
```

**In one breath:** Split off a round number, then only small multiplications are left.

## Nearly right with three terms

*NCERT Miscellaneous Exercise, Q 4*

If the second part is small, its powers die quickly.

<figure class="fig" id="thin">
<svg viewBox="0 0 340 196" role="img" aria-label="Square of side one with two thin strips and a tiny corner" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="96" y="34" width="120" height="120" rx="0" class="uf" fill-opacity="0.22" stroke="none"/><rect x="96" y="34" width="120" height="120" rx="0"/><rect x="216" y="34" width="14" height="120" rx="0" fill="#E0B400" fill-opacity="0.22"/><rect x="96" y="154" width="120" height="14" rx="0" fill="#E0B400" fill-opacity="0.22"/><rect x="216" y="154" width="14" height="14" rx="0" fill="#E0B400" fill-opacity="0.55"/><text x="156" y="100" font-size="20" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><text x="156" y="24" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="223" y="24" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">h</text><path d="M226,84L262,74" stroke-opacity="0.6" stroke-dasharray="3 4"/><text x="266" y="78" font-size="15" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">h</text><path d="M223.0,161.0L262,176" stroke-opacity="0.6" stroke-dasharray="3 4"/><text x="266" y="181" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">h²: tiny</text><text x="146" y="188" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">h</text><path d="M146,174L146,161.0" stroke-opacity="0.6" stroke-dasharray="3 4"/></svg>
<figcaption>A square of side 1 + h. The corner h² can hardly be seen.</figcaption>
</figure>

For ${h=0.02}{:}$

$$\begin{aligned}(1.02)^5&=1+0.1+0.004\\&\quad+0.00008+\cdots\end{aligned}$$

Three terms give 1.104. The exact value is 1.10408…, so the [[approximation]] is off by less than one part in ten thousand.

```ng-graph
id: approx-graph
title: How good are two and three terms?
x: x | -0.5 | 1
y: value | 0 | 6
curve: (1 + x)ⁿ | (1+x)^n
curve: two terms | 1+n*x
curve: three terms | 1+n*x+n*(n-1)/2*x^2
slider: n | power n | 1 | 6 | 1 | 5
preset: square | n=2
preset: cube | n=3
preset: fifth power | n=5
note: Near x = 0 the three curves are one. The straight line is the first step into calculus.
```

**A look ahead.** The same idea works beside any x:

$$(x+h)^n=x^n+n\,x^{n-1}h+\cdots$$

All further terms contain h² or more. In Chapter 12 this gives the slope of the curve ${y=x^n}$ in one line.

```ng-numerical
id: num-approx
title: Three terms
question: Find ${(1+{{h}})^{ {{n}} }}$ approximately with the first three terms.
var: n | 4 | 10 | 1
var: h | 0.01 | 0.03 | 0.01
answer: 1+n*h+n*(n-1)/2*h^2
unit:
dp: 4
tol: 0.02
step: Second term: {{n}} · {{h}} = {{n*h:2}}
step: Third term: {{n*(n-1)/2:0}} · {{h}}² = {{n*(n-1)/2*h^2:4}}
step: Together **{{1+n*h+n*(n-1)/2*h^2:4}}**
```

**In one breath:** For a small second part the first two or three terms are enough.

## Which is larger?

*NCERT Example 3 · Exercise 7.1, Q 10*

Is ${(1.2)^{2000}}$ larger than 400? Never try to work it out. If both parts are positive, every term is positive. So leave out all but two:

$$(1+0.2)^{2000}>1+2000\cdot0.2=401$$

:::formula Bernoulli's inequality
$$(1+x)^n\ge1+nx$$
for ${x>0}$ and ${n}$ = 1, 2, 3, …
:::

```ng-video
id: video-compare
title: Using Binomial theorem to compare numbers | Binomial Theorem | Grade 11 | Math | Khan Academy
youtube: https://www.youtube.com/watch?v=G2270V8gOwA
channel: Khan Academy India - English
note: Then decide on paper which is larger, (1.1)⁵⁰⁰⁰ or 500.
```

The left side is [[compound interest|compound-interest]], the right side simple interest. In the long run they are worlds apart.

```ng-graph
id: growth-graph
title: Compound against simple
x: steps | 0 | 365
y: times the start | 0 | 40
curve: compound | (1+p/100)^x
curve: simple | 1+p/100*x
slider: p | percent per step | 0.1 | 1.5 | 0.1 | 1
preset: 1 % a step | p=1
preset: half a percent | p=0.5
note: The simple line grows by the same amount. The compound curve grows on what is already there.
```

```ng-explain
id: check-larger
prompt: Which is larger, (1.05)¹⁰⁰⁰ or 50? Show it in one line.
lines: 2
answer: (1 + 0.05)¹⁰⁰⁰ > 1 + 1000 · 0.05 = 51 > 50. The other terms are all positive.
```

**In one breath:** All terms positive? Then two of them already give a lower bound.

## Remainders of giants

*NCERT Example 4 · Exercise 7.1, Q 13*

Write the base as *a multiple plus 1*. Here is ${8^2=(7+1)^2}{:}$

<figure class="fig" id="weeks">
<svg viewBox="0 0 340 208" role="img" aria-label="Eight times eight squares split into seven and one" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="90" y="14" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="90" y="14" width="17" height="17" rx="3"/><rect x="110" y="14" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="110" y="14" width="17" height="17" rx="3"/><rect x="130" y="14" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="130" y="14" width="17" height="17" rx="3"/><rect x="150" y="14" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="150" y="14" width="17" height="17" rx="3"/><rect x="170" y="14" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="170" y="14" width="17" height="17" rx="3"/><rect x="190" y="14" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="190" y="14" width="17" height="17" rx="3"/><rect x="210" y="14" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="210" y="14" width="17" height="17" rx="3"/><rect x="238" y="14" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="238" y="14" width="17" height="17" rx="3"/><rect x="90" y="34" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="90" y="34" width="17" height="17" rx="3"/><rect x="110" y="34" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="110" y="34" width="17" height="17" rx="3"/><rect x="130" y="34" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="130" y="34" width="17" height="17" rx="3"/><rect x="150" y="34" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="150" y="34" width="17" height="17" rx="3"/><rect x="170" y="34" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="170" y="34" width="17" height="17" rx="3"/><rect x="190" y="34" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="190" y="34" width="17" height="17" rx="3"/><rect x="210" y="34" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="210" y="34" width="17" height="17" rx="3"/><rect x="238" y="34" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="238" y="34" width="17" height="17" rx="3"/><rect x="90" y="54" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="90" y="54" width="17" height="17" rx="3"/><rect x="110" y="54" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="110" y="54" width="17" height="17" rx="3"/><rect x="130" y="54" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="130" y="54" width="17" height="17" rx="3"/><rect x="150" y="54" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="150" y="54" width="17" height="17" rx="3"/><rect x="170" y="54" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="170" y="54" width="17" height="17" rx="3"/><rect x="190" y="54" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="190" y="54" width="17" height="17" rx="3"/><rect x="210" y="54" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="210" y="54" width="17" height="17" rx="3"/><rect x="238" y="54" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="238" y="54" width="17" height="17" rx="3"/><rect x="90" y="74" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="90" y="74" width="17" height="17" rx="3"/><rect x="110" y="74" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="110" y="74" width="17" height="17" rx="3"/><rect x="130" y="74" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="130" y="74" width="17" height="17" rx="3"/><rect x="150" y="74" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="150" y="74" width="17" height="17" rx="3"/><rect x="170" y="74" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="170" y="74" width="17" height="17" rx="3"/><rect x="190" y="74" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="190" y="74" width="17" height="17" rx="3"/><rect x="210" y="74" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="210" y="74" width="17" height="17" rx="3"/><rect x="238" y="74" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="238" y="74" width="17" height="17" rx="3"/><rect x="90" y="94" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="90" y="94" width="17" height="17" rx="3"/><rect x="110" y="94" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="110" y="94" width="17" height="17" rx="3"/><rect x="130" y="94" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="130" y="94" width="17" height="17" rx="3"/><rect x="150" y="94" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="150" y="94" width="17" height="17" rx="3"/><rect x="170" y="94" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="170" y="94" width="17" height="17" rx="3"/><rect x="190" y="94" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="190" y="94" width="17" height="17" rx="3"/><rect x="210" y="94" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="210" y="94" width="17" height="17" rx="3"/><rect x="238" y="94" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="238" y="94" width="17" height="17" rx="3"/><rect x="90" y="114" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="90" y="114" width="17" height="17" rx="3"/><rect x="110" y="114" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="110" y="114" width="17" height="17" rx="3"/><rect x="130" y="114" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="130" y="114" width="17" height="17" rx="3"/><rect x="150" y="114" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="150" y="114" width="17" height="17" rx="3"/><rect x="170" y="114" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="170" y="114" width="17" height="17" rx="3"/><rect x="190" y="114" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="190" y="114" width="17" height="17" rx="3"/><rect x="210" y="114" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="210" y="114" width="17" height="17" rx="3"/><rect x="238" y="114" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="238" y="114" width="17" height="17" rx="3"/><rect x="90" y="134" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="90" y="134" width="17" height="17" rx="3"/><rect x="110" y="134" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="110" y="134" width="17" height="17" rx="3"/><rect x="130" y="134" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="130" y="134" width="17" height="17" rx="3"/><rect x="150" y="134" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="150" y="134" width="17" height="17" rx="3"/><rect x="170" y="134" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="170" y="134" width="17" height="17" rx="3"/><rect x="190" y="134" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="190" y="134" width="17" height="17" rx="3"/><rect x="210" y="134" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="210" y="134" width="17" height="17" rx="3"/><rect x="238" y="134" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="238" y="134" width="17" height="17" rx="3"/><rect x="90" y="162" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="90" y="162" width="17" height="17" rx="3"/><rect x="110" y="162" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="110" y="162" width="17" height="17" rx="3"/><rect x="130" y="162" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="130" y="162" width="17" height="17" rx="3"/><rect x="150" y="162" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="150" y="162" width="17" height="17" rx="3"/><rect x="170" y="162" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="170" y="162" width="17" height="17" rx="3"/><rect x="190" y="162" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="190" y="162" width="17" height="17" rx="3"/><rect x="210" y="162" width="17" height="17" rx="3" class="uf" fill-opacity="0.22" stroke="none"/><rect x="210" y="162" width="17" height="17" rx="3"/><rect x="238" y="162" width="17" height="17" rx="3" fill="#E0B400" fill-opacity="0.55"/><text x="76" y="89" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">7</text><text x="76" y="176" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><text x="158" y="200" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">7</text><text x="247" y="200" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><text x="290" y="89" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">7 · 7</text><text x="290" y="186" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1 left</text></svg>
<figcaption>64 days: everything fits into weeks of 7, except one day.</figcaption>
</figure>

In ${(7+1)^{n}}$ every term except the last contains a 7. The last one is 1. So ${8^{100}}$ leaves the [[remainder]] 1 when divided by 7.

:::skeleton Show that 7ⁿ − 6n leaves remainder 1 when divided by 36 (3 marks)
$$\begin{aligned}7^n&=(1+6)^n\\&=1+6n+{}^{n}C_{2}\,6^2+\cdots+6^n\quad[1]\end{aligned}$$
From the third term on every term contains ${6^2=36}{:}$
$$7^n-6n=1+36k\quad[1]$$
with a whole number ${k={}^{n}C_{2}+{}^{n}C_{3}\,6+\cdots+6^{n-2}}.$ For ${n=1}$ the value is 1 and ${k=0}.$

**So the remainder is 1.** [1]
:::

```ng-video
id: video-prove
title: Using Binomial theorem to prove statements | Binomial Theorem | Grade 11 | Math | Khan Academy
youtube: https://www.youtube.com/watch?v=aH7oIpFPUuQ
channel: Khan Academy India - English
note: Then show on paper that 4ⁿ − 3n − 1 is divisible by 9.
```

:::tip Say that k is whole
“${1+36k}$” proves nothing unless you say that ${k}$ is a whole number. That half sentence carries a mark.
:::

```ng-explain
id: check-remainder
prompt: What remainder does 13²⁰ leave when divided by 12? And 11²⁰ when divided by 12?
lines: 2
answer: 13 = 12 + 1, so remainder 1. 11 = 12 − 1, and (−1)²⁰ = 1, so again remainder 1.
```

**In one breath:** Base = multiple + 1: all terms but the last contain the multiple.

## A factor that is always there

*NCERT Miscellaneous Exercise, Q 1*

Why is ${a^n-b^n}$ always [[divisible]] by ${a-b}$? Write a as ${(a-b)+b}{:}$

$$\begin{aligned}a^n&=[(a-b)+b]^n\\&=(a-b)\cdot k+b^n\end{aligned}$$

Every term except the last contains the [[factor]] ${a-b}{,}$ and for whole numbers a and b the rest, ${k}{,}$ is whole. Take ${b^n}$ to the other side: ${a^n-b^n=(a-b)\,k}.$

So ${8^n-3^n}$ is always a multiple of 5. Test: ${64-9=55}.$

```ng-explain
id: check-factor
prompt: By which number is 17ⁿ − 4ⁿ divisible for every n? Test it with n = 2.
lines: 2
answer: By 17 − 4 = 13. For n = 2: 289 − 16 = 273 = 13 · 21.
```

**In one breath:** Write a as (a − b) + b, and the factor a − b shows itself.

## Plus and minus together

*NCERT Exercise 7.1, Q 11, 12 · Miscellaneous Exercise, Q 2, 3*

Expand ${(a+b)^4}$ and ${(a-b)^4}{.}$ They differ only in the signs of the odd powers of b.

<figure class="fig" id="cancel">
<svg viewBox="0 0 340 162" role="img" aria-label="Coefficients of the two fourth powers, their sum and difference" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="98" y="16" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a⁴</text><text x="152" y="16" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a³b</text><text x="206" y="16" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a²b²</text><text x="260" y="16" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">ab³</text><text x="314" y="16" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b⁴</text><text x="36" y="44" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">(a + b)⁴</text><rect x="75" y="26" width="46" height="28" rx="4" class="uf" fill-opacity="0.22" stroke="none"/><rect x="75" y="26" width="46" height="28" rx="4"/><text x="98" y="45" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">+1</text><rect x="129" y="26" width="46" height="28" rx="4" class="uf" fill-opacity="0.22" stroke="none"/><rect x="129" y="26" width="46" height="28" rx="4"/><text x="152" y="45" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">+4</text><rect x="183" y="26" width="46" height="28" rx="4" class="uf" fill-opacity="0.22" stroke="none"/><rect x="183" y="26" width="46" height="28" rx="4"/><text x="206" y="45" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">+6</text><rect x="237" y="26" width="46" height="28" rx="4" class="uf" fill-opacity="0.22" stroke="none"/><rect x="237" y="26" width="46" height="28" rx="4"/><text x="260" y="45" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">+4</text><rect x="291" y="26" width="46" height="28" rx="4" class="uf" fill-opacity="0.22" stroke="none"/><rect x="291" y="26" width="46" height="28" rx="4"/><text x="314" y="45" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">+1</text><text x="36" y="78" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">(a − b)⁴</text><rect x="75" y="60" width="46" height="28" rx="4" class="uf" fill-opacity="0.22" stroke="none"/><rect x="75" y="60" width="46" height="28" rx="4"/><text x="98" y="79" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">+1</text><rect x="129" y="60" width="46" height="28" rx="4" fill="#E0B400" fill-opacity="0.55"/><text x="152" y="79" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">−4</text><rect x="183" y="60" width="46" height="28" rx="4" class="uf" fill-opacity="0.22" stroke="none"/><rect x="183" y="60" width="46" height="28" rx="4"/><text x="206" y="79" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">+6</text><rect x="237" y="60" width="46" height="28" rx="4" fill="#E0B400" fill-opacity="0.55"/><text x="260" y="79" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">−4</text><rect x="291" y="60" width="46" height="28" rx="4" class="uf" fill-opacity="0.22" stroke="none"/><rect x="291" y="60" width="46" height="28" rx="4"/><text x="314" y="79" font-size="15" text-anchor="middle" fill="currentColor" stroke="none">+1</text><path d="M8,98H338"/><text x="36" y="122" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">sum</text><text x="98" y="122" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">2</text><text x="152" y="122" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" fill-opacity="0.5">0</text><text x="206" y="122" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">12</text><text x="260" y="122" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" fill-opacity="0.5">0</text><text x="314" y="122" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">2</text><text x="36" y="150" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">difference</text><text x="98" y="150" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" fill-opacity="0.5">0</text><text x="152" y="150" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">8</text><text x="206" y="150" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" fill-opacity="0.5">0</text><text x="260" y="150" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">8</text><text x="314" y="150" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" fill-opacity="0.5">0</text></svg>
<figcaption>Add: the odd ones vanish. Subtract: the even ones vanish.</figcaption>
</figure>

$$\begin{aligned}(a+b)^4+(a-b)^4&=2(a^4+6a^2b^2+b^4)\\(a+b)^4-(a-b)^4&=8ab(a^2+b^2)\end{aligned}$$

:::skeleton Evaluate (√5 + 2)⁴ + (√5 − 2)⁴ (3 marks)
With ${a=\sqrt5,\ b=2}$ the odd powers of b cancel: [1]
$$2\left(a^4+6a^2b^2+b^4\right)$$
$$=2(25+6\cdot5\cdot4+16)\quad[1]$$
$$\boxed{322}\quad[1]$$
:::

Puzzle 5 is solved: ${\sqrt5-2}$ is about 0.236, and its fourth power only 0.0031. So ${(\sqrt5+2)^4}$ is 322 minus almost nothing.

```ng-explain
id: check-cancel
prompt: How many terms remain in (x + 1)⁵ + (x − 1)⁵? Write them.
lines: 2
answer: Three: 2(x⁵ + 10x³ + 5x). The terms with 1, 1³ and 1⁵ cancel.
```

**In one breath:** Sum: twice the even places. Difference: twice the odd places.

## Three terms in the bracket

*NCERT Miscellaneous Exercise, Q 5, 6*

The theorem wants two parts. So tie two of the three together. For ${(1+x-x^2)^3}$ let ${a=1}$ and ${b=x-x^2}{:}$

$$1+3(x-x^2)+3(x-x^2)^2+(x-x^2)^3$$

Expand the small brackets:

- ${3(x-x^2)=3x-3x^2}$
- ${3(x-x^2)^2=3x^2-6x^3+3x^4}$
- ${(x-x^2)^3=x^3-3x^4+3x^5-x^6}$

Collect equal powers:

$$\boxed{1+3x-5x^3+3x^5-x^6}$$

Test with ${x=1}{:}$ ${1^3=1}$ and ${1+3-5+3-1=1}.$

:::tip Tie the easy pair
Choose the two parts that are easiest to square. A lone 1 or x is best left alone.
:::

```ng-explain
id: check-three
prompt: Expand (x² + x + 1)² by taking a = x² and b = x + 1.
lines: 3
answer: x⁴ + 2x²(x + 1) + (x + 1)² = x⁴ + 2x³ + 3x² + 2x + 1. Test with x = 1: 9 = 9.
```

**In one breath:** Tie two terms together, use the theorem twice, test with x = 1.

## One term alone

*Not in the book any more; CBSE lists it as class work only*

Sometimes you want one term without all the others. The [[general term|general-term]] is

$$T_{r+1}={}^{n}C_{r}\,a^{n-r}b^{r}$$

```ng-figure
id: count
title: Term number and r
svg:
<svg viewBox="0 0 340 142" role="img" aria-label="Six terms with their number above and the number r of letters b below" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="46" y="60" width="40" height="34" rx="4" class="uf" fill-opacity="0.22" stroke="none"/><rect x="46" y="60" width="40" height="34" rx="4"/><text x="66" y="82" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a⁵</text><text x="66" y="34" font-size="16" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="66" y="124" font-size="16" text-anchor="middle" fill="currentColor" stroke="none">0</text><rect x="92" y="60" width="40" height="34" rx="4" class="uf" fill-opacity="0.22" stroke="none"/><rect x="92" y="60" width="40" height="34" rx="4"/><text x="112" y="82" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">5a⁴b</text><text x="112" y="34" font-size="16" text-anchor="middle" fill="currentColor" stroke="none">2</text><text x="112" y="124" font-size="16" text-anchor="middle" fill="currentColor" stroke="none">1</text><rect x="138" y="60" width="40" height="34" rx="4" class="uf" fill-opacity="0.22" stroke="none"/><rect x="138" y="60" width="40" height="34" rx="4"/><text x="158" y="82" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">10a³b²</text><text x="158" y="34" font-size="16" text-anchor="middle" fill="currentColor" stroke="none">3</text><text x="158" y="124" font-size="16" text-anchor="middle" fill="currentColor" stroke="none">2</text><rect x="184" y="60" width="40" height="34" rx="4" fill="#E0B400" fill-opacity="0.55"/><text x="204" y="82" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">10a²b³</text><text x="204" y="34" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">4</text><text x="204" y="124" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><rect x="230" y="60" width="40" height="34" rx="4" class="uf" fill-opacity="0.22" stroke="none"/><rect x="230" y="60" width="40" height="34" rx="4"/><text x="250" y="82" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">5ab⁴</text><text x="250" y="34" font-size="16" text-anchor="middle" fill="currentColor" stroke="none">5</text><text x="250" y="124" font-size="16" text-anchor="middle" fill="currentColor" stroke="none">4</text><rect x="276" y="60" width="40" height="34" rx="4" class="uf" fill-opacity="0.22" stroke="none"/><rect x="276" y="60" width="40" height="34" rx="4"/><text x="296" y="82" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b⁵</text><text x="296" y="34" font-size="16" text-anchor="middle" fill="currentColor" stroke="none">6</text><text x="296" y="124" font-size="16" text-anchor="middle" fill="currentColor" stroke="none">5</text><text x="6" y="34" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none">term</text><text x="6" y="124" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">r</text></svg>
caption: (a + b)⁵. The fourth term has r = 3.
part: 322, 29 | Term number | Counted from 1.
part: 322, 119 | r | The number of letters b, counted from 0. So it is always one less.
```

:::tip The fourth term has r = 3
${T_4={}^{5}C_{3}\,a^2b^3}.$ Whoever puts ${r=4}$ lands one term too far.
:::

If n is even, there is one middle term. For ${n=6}$ it is the fourth of seven. Its number is the largest in the row.

```ng-explain
id: check-term
prompt: Find the third term of (2x + 1)⁶.
lines: 2
answer: r = 2: ⁶C₂ (2x)⁴ · 1² = 15 · 16x⁴ = 240x⁴.
```

**In one breath:** Term number r + 1 has r letters b.

## The middle of the row

*Beyond the book: a bridge to Ch 14*

Toss a coin 10 times. Each toss is a bracket ${(H+T)}.$ So ${(H+T)^{10}}$ lists all 1024 results, sorted by the number of heads.

<figure class="fig" id="coins">
<svg viewBox="0 0 340 206" role="img" aria-label="Bars for row ten of Pascal triangle, highest in the middle" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M14,162H332"/><rect x="18" y="161.48" width="23" height="0.52" rx="0" class="uf" fill-opacity="0.22" stroke="none"/><rect x="18" y="161.48" width="23" height="0.52" rx="0"/><text x="29.5" y="156.48" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="29.5" y="178" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">0</text><rect x="46.5" y="156.8" width="23" height="5.2" rx="0" class="uf" fill-opacity="0.22" stroke="none"/><rect x="46.5" y="156.8" width="23" height="5.2" rx="0"/><text x="58" y="151.8" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">10</text><text x="58" y="178" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">1</text><rect x="75" y="138.6" width="23" height="23.4" rx="0" class="uf" fill-opacity="0.22" stroke="none"/><rect x="75" y="138.6" width="23" height="23.4" rx="0"/><text x="86.5" y="133.6" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">45</text><text x="86.5" y="178" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">2</text><rect x="103.5" y="99.6" width="23" height="62.4" rx="0" class="uf" fill-opacity="0.22" stroke="none"/><rect x="103.5" y="99.6" width="23" height="62.4" rx="0"/><text x="115" y="94.6" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">120</text><text x="115" y="178" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">3</text><rect x="132" y="52.8" width="23" height="109.2" rx="0" class="uf" fill-opacity="0.22" stroke="none"/><rect x="132" y="52.8" width="23" height="109.2" rx="0"/><text x="143.5" y="47.8" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">210</text><text x="143.5" y="178" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">4</text><rect x="160.5" y="30.96" width="23" height="131.04" rx="0" fill="#E0B400" fill-opacity="0.55"/><text x="172" y="25.96" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">252</text><text x="172" y="178" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">5</text><rect x="189" y="52.8" width="23" height="109.2" rx="0" class="uf" fill-opacity="0.22" stroke="none"/><rect x="189" y="52.8" width="23" height="109.2" rx="0"/><text x="200.5" y="47.8" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">210</text><text x="200.5" y="178" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">6</text><rect x="217.5" y="99.6" width="23" height="62.4" rx="0" class="uf" fill-opacity="0.22" stroke="none"/><rect x="217.5" y="99.6" width="23" height="62.4" rx="0"/><text x="229" y="94.6" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">120</text><text x="229" y="178" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">7</text><rect x="246" y="138.6" width="23" height="23.4" rx="0" class="uf" fill-opacity="0.22" stroke="none"/><rect x="246" y="138.6" width="23" height="23.4" rx="0"/><text x="257.5" y="133.6" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">45</text><text x="257.5" y="178" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">8</text><rect x="274.5" y="156.8" width="23" height="5.2" rx="0" class="uf" fill-opacity="0.22" stroke="none"/><rect x="274.5" y="156.8" width="23" height="5.2" rx="0"/><text x="286" y="151.8" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">10</text><text x="286" y="178" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">9</text><rect x="303" y="161.48" width="23" height="0.52" rx="0" class="uf" fill-opacity="0.22" stroke="none"/><rect x="303" y="161.48" width="23" height="0.52" rx="0"/><text x="314.5" y="156.48" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="314.5" y="178" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">10</text><text x="172" y="198" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">number of heads</text></svg>
<figcaption>Row 10 as bars. The middle is highest, the ends almost vanish.</figcaption>
</figure>

Exactly 5 heads: ${{}^{10}C_{5}=252}$ of 1024 results, that is 24.6 %. The [[symmetry]] of the row says that 3 heads are as likely as 7.

```ng-draw
id: draw-coins
title: Row 6 as bars
svg: ref: notes#half
time: 4
```

```ng-explain
id: check-coins
prompt: Six tosses. How many results have at least 5 heads?
lines: 2
answer: ⁶C₅ + ⁶C₆ = 6 + 1 = 7 of 64 results.
```

**In one breath:** A row of the triangle is also the list of all results of n tosses.

## Which way in?

*NCERT, the whole chapter*

```ng-fill
id: way-fill
title: The question says … you start with …
cols: The question says | Your first line
row: expand, small power | [[row of the triangle]]
row: 98⁵ | [[${(100-2)^5}$]]
row: approximately | [[first three terms]]
row: which is larger | [[${1+nx}$ and “all positive”]]
row: divisible, remainder | [[base = multiple + 1]]
row: sum of coefficients | [[put ${x=1}$]]
row: two powers, plus and minus | [[what cancels?]]
row: three terms | [[tie two together]]
```

```ng-mnemonic
id: mn-abc
title: Three rows for every expansion
trick: **N**umbers, **A** falls, **B** rises.
meaning: First the row of **n**umbers, below it the powers of **a** going down, below them the powers of **b** going up. Then multiply each column.
prompt: Which three rows do you write for an expansion?
```

```ng-explain
id: check-way
prompt: Which first line would you write for: show that 9ⁿ − 8n − 1 is divisible by 64?
lines: 1
answer: 9ⁿ = (1 + 8)ⁿ. The first two terms are 1 + 8n, and all others contain 8² = 64.
```

**In one breath:** Look for the two parts first. Then the theorem does the rest.

## Six answers

*Back to the first section*

1. They are rows of Pascal's triangle, because 11 = 10 + 1. In row 5 the 10s must be carried: 161051.
2. **8** terms, tidied up from ${2^7=128}$ products.
3. About **38** times: ${1.01^{365}\approx37.8}.$ Simple addition would give 4.65.
4. ${8^{100}=(7+1)^{100}}$ leaves remainder 1: **Saturday**.
5. Together with the tiny ${(\sqrt5-2)^4}$ it makes exactly 322.
6. ${\frac{252}{1024}}{,}$ about **25 %**.

```ng-explain
id: six-final
prompt: Compare with your guesses. Which answer would you explain to a friend, and with which drawing?
lines: 2
answer: Good choices are puzzle 4 with the square of 64 days or puzzle 1 with the shifted rows. Draw it without looking.
```

**In one breath:** From how many brackets do I take the b, and in how many ways?
