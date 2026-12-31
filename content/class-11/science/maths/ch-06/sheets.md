# Ch 6 · Permutations and Combinations — sheets

## Derivation sheet: From boxes to both formulas

*About 12 lines · 9 minutes · the most useful proof of the chapter.*

**To prove:**<br>(i) ${{}^{n}P_{r}=\dfrac{n!}{(n-r)!}}$<br>(ii) ${{}^{n}C_{r}=\dfrac{n!}{r!\,(n-r)!}}$

<figure class="fig">
<svg viewBox="0 0 340 112" role="img" aria-label="7 factorial over 4 factorial, the last four factors are crossed out" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="24" y="24" width="32" height="32" rx="5" fill="#E0B400" fill-opacity="0.55"/><text x="40" y="46" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">7</text><rect x="64" y="24" width="32" height="32" rx="5" fill="#E0B400" fill-opacity="0.55"/><text x="80" y="46" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">6</text><rect x="104" y="24" width="32" height="32" rx="5" fill="#E0B400" fill-opacity="0.55"/><text x="120" y="46" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">5</text><rect x="144" y="24" width="32" height="32" rx="5" stroke-opacity="0.4"/><text x="160" y="46" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">4</text><rect x="144" y="72" width="32" height="32" rx="5" stroke-opacity="0.4"/><text x="160" y="94" font-size="16" text-anchor="middle" fill="currentColor" stroke="none">4</text><path d="M147,53L173,27" class="u" stroke-width="2"/><path d="M147,101L173,75" class="u" stroke-width="2"/><rect x="184" y="24" width="32" height="32" rx="5" stroke-opacity="0.4"/><text x="200" y="46" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><rect x="184" y="72" width="32" height="32" rx="5" stroke-opacity="0.4"/><text x="200" y="94" font-size="16" text-anchor="middle" fill="currentColor" stroke="none">3</text><path d="M187,53L213,27" class="u" stroke-width="2"/><path d="M187,101L213,75" class="u" stroke-width="2"/><rect x="224" y="24" width="32" height="32" rx="5" stroke-opacity="0.4"/><text x="240" y="46" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">2</text><rect x="224" y="72" width="32" height="32" rx="5" stroke-opacity="0.4"/><text x="240" y="94" font-size="16" text-anchor="middle" fill="currentColor" stroke="none">2</text><path d="M227,53L253,27" class="u" stroke-width="2"/><path d="M227,101L253,75" class="u" stroke-width="2"/><rect x="264" y="24" width="32" height="32" rx="5" stroke-opacity="0.4"/><text x="280" y="46" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><rect x="264" y="72" width="32" height="32" rx="5" stroke-opacity="0.4"/><text x="280" y="94" font-size="16" text-anchor="middle" fill="currentColor" stroke="none">1</text><path d="M267,53L293,27" class="u" stroke-width="2"/><path d="M267,101L293,75" class="u" stroke-width="2"/><path d="M20,64L300,64" /><text x="80" y="94" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3 boxes stay</text><text x="318" y="46" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">7!</text><text x="318" y="94" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">4!</text></svg>
<figcaption>The tail 4 · 3 · 2 · 1 cancels. What stays are the three boxes.</figcaption>
</figure>

1. Draw ${r}$ boxes for ${r}$ places. The first can be filled in ${n}$ ways.
2. One thing is used, so the second has ${n-1}$ choices, the third ${n-2}.$
3. Before box number ${r}$ there are ${r-1}$ things used. It has ${n-(r-1)=n-r+1}$ choices.
4. By the multiplication principle
$${}^{n}P_{r}=n(n-1)\cdots(n-r+1)$$
5. Multiply top and bottom by ${(n-r)!}.$ The top becomes ${n!}{:}$
$$\boxed{{}^{n}P_{r}=\frac{n!}{(n-r)!}}$$
6. Now **choose** ${r}$ things first: ${{}^{n}C_{r}}$ ways. Then **arrange** them: ${r!}$ ways. Every arrangement arises exactly once.
$${}^{n}P_{r}={}^{n}C_{r}\cdot r!$$
7. Divide by ${r!}{:}$
$$\boxed{{}^{n}C_{r}=\frac{n!}{r!\,(n-r)!}}$$

**Marks examiners look for:** the number of choices in the last box, with its reason · the multiplication principle by name · why each choice gives ${r!}$ arrangements.

**Check it:** 3 out of 5: ${{}^{5}P_{3}=60}$ and ${{}^{5}C_{3}=10}.$

## Derivation sheet: Pascal's rule, by story and by signs

*About 12 lines · 9 minutes.*

**To prove:** ${{}^{n}C_{r}+{}^{n}C_{r-1}={}^{n+1}C_{r}}$ for ${1\le r\le n}$

<figure class="fig">
<svg viewBox="0 0 340 160" role="img" aria-label="Teams of three from five split by whether E belongs: six and four" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="40" cy="86" r="5" fill="currentColor"/><path d="M40,86L120,44" class="u" stroke-width="2"/><path d="M40,86L120,128" class="u" stroke-width="2"/><text x="66" y="48" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">E in</text><text x="62" y="136" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">E out</text><text x="126" y="40" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none">2 more from A, B, C, D</text><text x="126" y="58" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">6 teams</text><text x="126" y="126" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none">all 3 from A, B, C, D</text><text x="126" y="144" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">4 teams</text><rect x="278" y="66" width="54" height="40" rx="5" fill="#E0B400" fill-opacity="0.55"/><text x="305" y="92" font-size="18" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">10</text><text x="222" y="92" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">6 + 4 =</text></svg>
<figcaption>Every team of 3 has E in it or not. There is no third kind.</figcaption>
</figure>

**By story**

1. Take ${n+1}$ people and look at one of them, E. We choose ${r}$ people.
2. E is **out**: all ${r}$ come from the other ${n}.$ That is ${{}^{n}C_{r}}$ ways.
3. E is **in**: only ${r-1}$ more are needed. That is ${{}^{n}C_{r-1}}$ ways.
4. Every choice is in exactly one of the two groups. So add.

**By signs**

5. Write both with factorials and take out what they share:
$$\begin{aligned}&\frac{n!}{r!\,(n-r)!}+\frac{n!}{(r-1)!\,(n-r+1)!}\\&=\frac{n!}{(r-1)!\,(n-r)!}\left[\frac1r+\frac1{n-r+1}\right]\end{aligned}$$
6. The bracket has the common denominator ${r(n-r+1)}{:}$
$$\frac1r+\frac1{n-r+1}=\frac{n+1}{r(n-r+1)}$$
7. Put it back:
$$\boxed{\frac{(n+1)!}{r!\,(n+1-r)!}={}^{n+1}C_{r}}$$

**Marks examiners look for:** ${r!=r\,(r-1)!}$ and ${(n-r+1)!=(n-r+1)(n-r)!}$ · the sum of the two fractions · the final form.

## Famous problem: An order nobody has ever seen

Shuffle 52 cards well and lay them in a row. How likely is it that some shuffle in history has given the same row?

**Try on paper:** how many orders are there? Suppose 1000 crore people had each made one shuffle every second since the beginning of the universe, about ${4\times10^{17}}$ seconds ago. How many shuffles would that be?

<details><summary>Our worked solution</summary>

**All orders.** 52 cards in a row, all different:

$$52!\approx8.07\times10^{67}$$

**All shuffles, wildly overestimated.** 1000 crore is ${10^{10}}$ people:

$$10^{10}\cdot4\times10^{17}=4\times10^{27}$$

**Compare.**

$$\frac{4\times10^{27}}{8\times10^{67}}=5\times10^{-41}$$

Even all these shuffles together would have shown only this tiny part of all orders. ${\boxed{\text{Your order is new.}}}$

**One condition:** the shuffle must be good. A new pack comes sorted, and one careless shuffle of a sorted pack leads to far fewer orders. Those have been seen before.

**What it shows.** Fifty-two things are few. Their orders are more than anybody will ever try. That is why a search through all orders fails, for keys as well as for cards.

</details>

## Famous problem: Two birthdays in one class

Thirty students sit in a class. Is it likely that two of them have the same birthday? Take 365 days, all equally common.

**Try on paper:** count the opposite. In how many ways can the birthdays of 3 people be *all different*? Which part of all ways is that? Go on to 23 people with a calculator.

<details><summary>Our worked solution</summary>

**All ways.** Each person has 365 possible days: ${365^r}$ ways for ${r}$ people. Repetition is allowed.

**All different.** That is an arrangement without repetition: ${{}^{365}P_{r}}.$

**The part with no shared day:**

$$\frac{{}^{365}P_{r}}{365^r}$$

| People | All different | At least two equal |
|---|---|---|
| 3 | 99.2 % | 0.8 % |
| 10 | 88.3 % | 11.7 % |
| 23 | 49.3 % | 50.7 % |
| 30 | 29.4 % | 70.6 % |

$$\boxed{\text{From 23 people on: more likely than not}}$$

**Why so few?** Not the 23 people count, but their pairs: ${{}^{23}C_{2}=253}$ chances for a match.

**What it shows.** “At least two equal” has many awkward cases. “All different” has one. Counting the opposite is often the whole trick.

</details>

## Famous problem: How many shortest ways to school?

The school lies 4 blocks east and 3 blocks north. You walk only east or north. How many ways are there?

<figure class="fig">
<svg viewBox="0 0 340 192" role="img" aria-label="Street grid four blocks wide and three high, with one route in gold" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M40,20L40,164" stroke-opacity="0.4"/><path d="M96,20L96,164" stroke-opacity="0.4"/><path d="M152,20L152,164" stroke-opacity="0.4"/><path d="M208,20L208,164" stroke-opacity="0.4"/><path d="M264,20L264,164" stroke-opacity="0.4"/><path d="M40,20L264,20" stroke-opacity="0.4"/><path d="M40,68L264,68" stroke-opacity="0.4"/><path d="M40,116L264,116" stroke-opacity="0.4"/><path d="M40,164L264,164" stroke-opacity="0.4"/><text x="45" y="158" font-size="12" text-anchor="start" fill="currentColor" stroke="none">1</text><text x="45" y="110" font-size="12" text-anchor="start" fill="currentColor" stroke="none">1</text><text x="45" y="62" font-size="12" text-anchor="start" fill="currentColor" stroke="none">1</text><text x="45" y="14" font-size="12" text-anchor="start" fill="currentColor" stroke="none">1</text><text x="101" y="158" font-size="12" text-anchor="start" fill="currentColor" stroke="none">1</text><text x="101" y="110" font-size="12" text-anchor="start" fill="currentColor" stroke="none">2</text><text x="101" y="62" font-size="12" text-anchor="start" fill="currentColor" stroke="none">3</text><text x="101" y="14" font-size="12" text-anchor="start" fill="currentColor" stroke="none">4</text><text x="157" y="158" font-size="12" text-anchor="start" fill="currentColor" stroke="none">1</text><text x="157" y="110" font-size="12" text-anchor="start" fill="currentColor" stroke="none">3</text><text x="157" y="62" font-size="12" text-anchor="start" fill="currentColor" stroke="none">6</text><text x="157" y="14" font-size="12" text-anchor="start" fill="currentColor" stroke="none">10</text><text x="213" y="158" font-size="12" text-anchor="start" fill="currentColor" stroke="none">1</text><text x="213" y="110" font-size="12" text-anchor="start" fill="currentColor" stroke="none">4</text><text x="213" y="62" font-size="12" text-anchor="start" fill="currentColor" stroke="none">10</text><text x="213" y="14" font-size="12" text-anchor="start" fill="currentColor" stroke="none">20</text><text x="269" y="158" font-size="12" text-anchor="start" fill="currentColor" stroke="none">1</text><text x="269" y="110" font-size="12" text-anchor="start" fill="currentColor" stroke="none">5</text><text x="269" y="62" font-size="12" text-anchor="start" fill="currentColor" stroke="none">15</text><text x="269" y="14" font-size="12" text-anchor="start" fill="currentColor" stroke="none">35</text><path d="M40,164H96V116H208V68V20H264" stroke="#E0B400" stroke-width="3"/><circle cx="40" cy="164" r="5" fill="currentColor"/><circle cx="264" cy="20" r="5" fill="currentColor"/><text x="40" y="184" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">home</text><text x="292" y="24" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">school</text></svg>
<figcaption>One way: right, up, right, right, up, up, right. Each number counts the ways to its crossing.</figcaption>
</figure>

**Try on paper:** write at each crossing how many ways lead to it. What do you notice? Then find the number without the drawing.

<details><summary>Our worked solution</summary>

**With the drawing.** You reach a crossing from the left or from below. So its number is the sum of the two before it. That is Pascal's rule: the grid is Pascal's triangle lying on its side. At the school stands 35.

**As a word.** A way is a row of 7 steps, 4 times E and 3 times N, for example ENEENNE. The number of such words is

$$\frac{7!}{4!\,3!}=35$$

**As a choice.** Out of 7 steps choose the 3 that go north:

$$\boxed{{}^{7}C_{3}=35}$$

**What it shows.** Equal letters in a word, a choice of places and the triangle are three pictures of one number. It returns in Chapter 7, when you open ${(a+b)^7}.$

</details>
