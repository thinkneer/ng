# Ch 13 · Statistics

An average is one number for many. It tells you where the middle is. It does not tell you whether anybody is near it. This chapter asks one question of every list of numbers: **how far from the middle?**

*Read beside the book:* [NCERT Mathematics Class 11, Chapter 13](https://ncert.nic.in/textbook.php?kemh1=13-14). The italic line under a heading names the place there. In the drawings **gold shows the distance from the middle**.

:::tip You need from earlier
- **Mean, median and mode**, also for classes (Class 10, Ch 13).
- **Modulus** as a distance (Ch 2, Ch 5).
- **The sign ∑** for a sum (Ch 8).
- **Squares and roots**, and how to open (a − b)².
:::

## Six puzzles to settle

*NCERT 13.1*

<figure class="fig" id="six">
<svg viewBox="0 0 340 172" role="img" aria-label="Six small question cards" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="6" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="16" y="23" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">1</text><text x="58" y="48" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">two bus lines</text><text x="58" y="68" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">both 10 minutes</text><rect x="118" y="6" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="128" y="23" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">2</text><text x="170" y="48" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a river</text><text x="170" y="68" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">average 1 m</text><rect x="230" y="6" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="240" y="23" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">3</text><text x="282" y="48" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">5 marks for all</text><text x="282" y="68" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">what changes?</text><rect x="6" y="90" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="16" y="107" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">4</text><text x="58" y="132" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">plus and minus</text><text x="58" y="152" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">add them: total?</text><rect x="118" y="90" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="128" y="107" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">5</text><text x="170" y="132" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">₹58,000</text><text x="170" y="152" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">nobody earns it</text><rect x="230" y="90" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="240" y="107" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">6</text><text x="282" y="132" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">72 or 65?</text><text x="282" y="152" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">which is better?</text></svg>
<figcaption>Six small questions. Guess first.</figcaption>
</figure>

1. On two bus lines you wait 10 minutes on average. Does it matter which one you take?
2. A river is 1 m deep on average. You are 1.5 m tall and cannot swim. Do you walk through?
3. A teacher gives everybody 5 extra marks. What happens to the average, and what to the spread?
4. Write each value as “so much above or below the mean” and add. What do you get?
5. Ten people earn ₹58,000 a month on average. Nobody earns anything like that. How?
6. You have 72 in Physics and 65 in Maths. In which subject did you do better?

```ng-explain
id: six-guess
prompt: On paper, write 1 to 6 with a guess for each. Leave a line free under every guess.
lines: 3
answer: Keep the page. The last section returns to all six.
```

**In one breath:** Six guesses on paper, six answers at the end.

## Two lists with one average

*NCERT 13.1, Figs 13.1, 13.2*

Eight mornings, two bus lines, your waiting time in minutes:

**Line A:** 8, 9, 9, 10, 10, 11, 11, 12\
**Line B:** 4, 5, 7, 8, 8, 13, 17, 18

Both lists add up to 80, so both means are 10.

```ng-figure
id: lines
title: The same mean, another crowd
svg:
<svg viewBox="0 0 340 186" role="img" aria-label="Waiting times of two bus lines as dots on a number line, both with mean 10" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M193,22 L193,148" stroke="#E0B400" stroke-width="2" stroke-dasharray="5 4"/><path d="M60,70 L326,70"  stroke-width="1.3" stroke-opacity=".7"/><path d="M60,148 L326,148"  stroke-width="1.3" stroke-opacity=".7"/><path d="M66,148 L66,152"  stroke-width="1.5"/><text x="66" y="165" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">0</text><path d="M129.5,148 L129.5,152"  stroke-width="1.5"/><text x="129.5" y="165" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">5</text><path d="M193,148 L193,152"  stroke-width="1.5"/><text x="193" y="165" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">10</text><path d="M256.5,148 L256.5,152"  stroke-width="1.5"/><text x="256.5" y="165" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">15</text><path d="M320,148 L320,152"  stroke-width="1.5"/><text x="320" y="165" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">20</text><circle cx="167.6" cy="62" r="5" class="uf" stroke="none"/><circle cx="180.3" cy="62" r="5" class="uf" stroke="none"/><circle cx="180.3" cy="50" r="5" class="uf" stroke="none"/><circle cx="193" cy="62" r="5" class="uf" stroke="none"/><circle cx="193" cy="50" r="5" class="uf" stroke="none"/><circle cx="205.7" cy="62" r="5" class="uf" stroke="none"/><circle cx="205.7" cy="50" r="5" class="uf" stroke="none"/><circle cx="218.4" cy="62" r="5" class="uf" stroke="none"/><circle cx="116.8" cy="140" r="5" class="uf" stroke="none"/><circle cx="129.5" cy="140" r="5" class="uf" stroke="none"/><circle cx="154.9" cy="140" r="5" class="uf" stroke="none"/><circle cx="167.6" cy="140" r="5" class="uf" stroke="none"/><circle cx="167.6" cy="128" r="5" class="uf" stroke="none"/><circle cx="231.1" cy="140" r="5" class="uf" stroke="none"/><circle cx="281.9" cy="140" r="5" class="uf" stroke="none"/><circle cx="294.6" cy="140" r="5" class="uf" stroke="none"/><text x="30" y="66" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">line A</text><text x="30" y="144" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">line B</text><text x="193" y="14" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">mean 10</text><text x="193" y="182" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">minutes</text></svg>
caption: Every dot is one morning. The gold line is the mean of both.
part: 246, 54 | Line A | All dots stay within 2 minutes of the mean.
part: 289, 122 | Line B | Some mornings are 7 or 8 minutes worse than the mean.
part: 193, 108 | The mean | It is the same for both, so it cannot tell them apart.
```

With line A you can plan. With line B you can only hope. The mean is a [[measure of the centre|central-tendency]]. We also need a number for the **scatter**, a [[measure of dispersion|dispersion]].

Line B will stay with us through the whole chapter.

```ng-explain
id: check-two
prompt: A glucose meter shows 98, 100, 102 for one drop of blood. Another shows 80, 100, 120. Compare the means. Which meter would you trust?
lines: 2
answer: Both means are 100. The first one: its values stay close together, so a single reading is worth something.
```

**In one breath:** The mean says where, the scatter says how reliable.

## Mean and median, once more

*NCERT 13.1 · Class 10, Ch 13*

- **[[Mean|arithmetic-mean]]**, ${\bar x}{:}$ the sum divided by the number of values. It is the **balance point**.
- **[[Median]]**, M: the middle value of the list **in order**.

<figure class="fig" id="seesaw">
<svg viewBox="0 0 340 158" role="img" aria-label="The waiting times of line B balance at the mean 10; the median is 8" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M24,92 L316,92"  stroke-width="1.3" stroke-opacity=".7"/><path d="M30,92 L30,96"  stroke-width="1.5"/><path d="M100,92 L100,96"  stroke-width="1.5"/><path d="M170,92 L170,96"  stroke-width="1.5"/><path d="M240,92 L240,96"  stroke-width="1.5"/><path d="M310,92 L310,96"  stroke-width="1.5"/><circle cx="86" cy="84" r="5" class="uf" stroke="none"/><circle cx="100" cy="84" r="5" class="uf" stroke="none"/><circle cx="128" cy="84" r="5" class="uf" stroke="none"/><circle cx="142" cy="84" r="5" class="uf" stroke="none"/><circle cx="142" cy="72" r="5" class="uf" stroke="none"/><circle cx="212" cy="84" r="5" class="uf" stroke="none"/><circle cx="268" cy="84" r="5" class="uf" stroke="none"/><circle cx="282" cy="84" r="5" class="uf" stroke="none"/><path d="M170,94 l9,13.5 h-18 Z" fill="#E0B400" stroke="none"/><text x="170" y="126" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">mean 10</text><text x="170" y="141" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">balance point</text><path d="M142,100 L142,108"  stroke-width="1.5"/><path d="M142,108 L108,120"  stroke-width="1.2"/><text x="104" y="126" font-size="12" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">median 8</text><text x="104" y="141" font-size="11.5" text-anchor="end" fill="currentColor" stroke="none">four dots each side</text><text x="86" y="76" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">4</text><text x="282" y="76" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">18</text><text x="212" y="76" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">13</text><text x="102" y="62" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">5</text><path d="M101,65 L100,76"  stroke-width="1" stroke-opacity=".5"/></svg>
<figcaption>Line B as weights on a plank. It balances at 10, but half the dots lie at 8 or below.</figcaption>
</figure>

:::formula Place of the median
n odd: value number ${\dfrac{n+1}2}$

n even: mean of the values number ${\dfrac n2}$ and ${\dfrac n2+1}$
:::

In line B the values number 4 and 5 are 8 and 8, so M = 8. Two long waits pull the mean to the right, not the median.

**Ten salaries:** nine people earn ₹20,000 and one earns ₹4,00,000. The mean is ₹58,000, the median ₹20,000. One [[outlier]] is enough to move the mean.

```ng-explain
id: check-median
prompt: Find the mean and the median of 3, 21, 5, 4, 7.
lines: 2
answer: Mean 40/5 = 8. In order: 3, 4, 5, 7, 21, so the median is 5. The 21 pulls only the mean.
```

**In one breath:** The mean balances, the median counts.

## The quickest measure: the range

*NCERT 13.3*

:::formula Range
largest value − smallest value
:::

Line A: 12 − 8 = **4**. Line B: 18 − 4 = **14**. One subtraction, and you see that B is wilder.

<figure class="fig" id="river">
<svg viewBox="0 0 340 172" role="img" aria-label="Cross-section of a river: shallow at the sides, deep in the middle" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M20,40 L60,58 L100,66 L140,72 L170,120 L196,148 L222,140 L246,88 L280,62 L320,40 Z" class="uf" fill-opacity=".14" stroke="none"/><path d="M20,40 L320,40" class="u" stroke-width="1.6"/><path d="M20,40 L60,58 L100,66 L140,72 L170,120 L196,148 L222,140 L246,88 L280,62 L320,40"  stroke-width="2"/><path d="M20,82 L320,82"  stroke-width="1.4" stroke-dasharray="5 4"/><text x="26" y="98" font-size="12" text-anchor="start" fill="currentColor" stroke="none">average 1 m</text><path d="M196,42 L196,146" stroke="#E0B400" stroke-width="2.4"/><text x="204" y="66" font-size="12" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">2.6 m</text><circle cx="112" cy="10" r="5" fill="currentColor" stroke="none"/><path d="M112,15 L112,46"  stroke-width="2"/><path d="M112,46 L106,67"  stroke-width="2"/><path d="M112,46 L118,68"  stroke-width="2"/><path d="M103,25 L121,25"  stroke-width="2"/><text x="128" y="16" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">1.5 m tall</text></svg>
<figcaption>The average hides the deep part. The largest value shows it.</figcaption>
</figure>

But the [[range|range-of-data]] asks only two values, the two most extreme ones. All the others may lie where they like:

<figure class="fig" id="samerange">
<svg viewBox="0 0 340 170" role="img" aria-label="Two sets of dots with the same range 16 and a very different crowd" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M60,70 L326,70"  stroke-width="1.3" stroke-opacity=".7"/><path d="M60,148 L326,148"  stroke-width="1.3" stroke-opacity=".7"/><path d="M66,148 L66,152"  stroke-width="1.5"/><text x="66" y="165" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">2</text><path d="M129.5,148 L129.5,152"  stroke-width="1.5"/><text x="129.5" y="165" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">6</text><path d="M193,148 L193,152"  stroke-width="1.5"/><text x="193" y="165" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">10</text><path d="M256.5,148 L256.5,152"  stroke-width="1.5"/><text x="256.5" y="165" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">14</text><path d="M320,148 L320,152"  stroke-width="1.5"/><text x="320" y="165" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">18</text><circle cx="66" cy="62" r="5" class="uf" stroke="none"/><circle cx="177.1" cy="62" r="5" class="uf" stroke="none"/><circle cx="193" cy="62" r="5" class="uf" stroke="none"/><circle cx="193" cy="50" r="5" class="uf" stroke="none"/><circle cx="193" cy="38" r="5" class="uf" stroke="none"/><circle cx="208.9" cy="62" r="5" class="uf" stroke="none"/><circle cx="320" cy="62" r="5" class="uf" stroke="none"/><circle cx="66" cy="140" r="5" class="uf" stroke="none"/><circle cx="66" cy="128" r="5" class="uf" stroke="none"/><circle cx="81.9" cy="140" r="5" class="uf" stroke="none"/><circle cx="193" cy="140" r="5" class="uf" stroke="none"/><circle cx="304.1" cy="140" r="5" class="uf" stroke="none"/><circle cx="320" cy="140" r="5" class="uf" stroke="none"/><circle cx="320" cy="128" r="5" class="uf" stroke="none"/><path d="M66,92 L320,92" stroke="#E0B400" stroke-width="2"/><path d="M66,87 L66,97" stroke="#E0B400" stroke-width="2"/><path d="M320,87 L320,97" stroke="#E0B400" stroke-width="2"/><text x="193" y="109" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">range 16 for both</text><text x="30" y="66" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">set 1</text><text x="30" y="144" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">set 2</text></svg>
<figcaption>The same range. In set 1 most values sit in the middle, in set 2 at the ends.</figcaption>
</figure>

```ng-explain
id: check-range
prompt: Waiting times were 6, 7, 8, 9 minutes. On the fifth day the bus broke down: 55 minutes. What is the range before and after?
lines: 2
answer: Before: 3. After: 49. One day changed it completely.
```

**In one breath:** The range is quick, but it listens to two values only.

## Plus and minus kill each other

*NCERT 13.4*

Better: ask **every** value how far it is from the mean. The difference ${x_i-\bar x}$ is its [[deviation]].

```ng-figure
id: cancel
title: The eight deviations of line B
svg:
<svg viewBox="0 0 340 194" role="img" aria-label="Distances of eight values from the mean 10: 18 to the left, 18 to the right" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M175,12 L175,170"  stroke-width="1.6"/><path d="M175,24 L94,24" stroke="#E0B400" stroke-width="4"/><circle cx="94" cy="24" r="5" class="uf" stroke="none"/><text x="84" y="28" font-size="12" text-anchor="end" fill="currentColor" stroke="none">−6</text><path d="M175,42 L107.5,42" stroke="#E0B400" stroke-width="4"/><circle cx="107.5" cy="42" r="5" class="uf" stroke="none"/><text x="97.5" y="46" font-size="12" text-anchor="end" fill="currentColor" stroke="none">−5</text><path d="M175,60 L134.5,60" stroke="#E0B400" stroke-width="4"/><circle cx="134.5" cy="60" r="5" class="uf" stroke="none"/><text x="124.5" y="64" font-size="12" text-anchor="end" fill="currentColor" stroke="none">−3</text><path d="M175,78 L148,78" stroke="#E0B400" stroke-width="4"/><circle cx="148" cy="78" r="5" class="uf" stroke="none"/><text x="138" y="82" font-size="12" text-anchor="end" fill="currentColor" stroke="none">−2</text><path d="M175,96 L148,96" stroke="#E0B400" stroke-width="4"/><circle cx="148" cy="96" r="5" class="uf" stroke="none"/><text x="138" y="100" font-size="12" text-anchor="end" fill="currentColor" stroke="none">−2</text><path d="M175,114 L215.5,114" stroke="#E0B400" stroke-width="4"/><circle cx="215.5" cy="114" r="5" class="uf" stroke="none"/><text x="225.5" y="118" font-size="12" text-anchor="start" fill="currentColor" stroke="none">+3</text><path d="M175,132 L269.5,132" stroke="#E0B400" stroke-width="4"/><circle cx="269.5" cy="132" r="5" class="uf" stroke="none"/><text x="279.5" y="136" font-size="12" text-anchor="start" fill="currentColor" stroke="none">+7</text><path d="M175,150 L283,150" stroke="#E0B400" stroke-width="4"/><circle cx="283" cy="150" r="5" class="uf" stroke="none"/><text x="293" y="154" font-size="12" text-anchor="start" fill="currentColor" stroke="none">+8</text><text x="175" y="186" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">mean 10</text><text x="94" y="186" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">together −18</text><text x="256" y="186" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">together +18</text></svg>
caption: Each gold bar is one distance from the mean 10.
part: 88, 128 | Below the mean | 6 + 5 + 3 + 2 + 2 = 18, all with a minus sign.
part: 278, 60 | Above the mean | 3 + 7 + 8 = 18, with a plus sign.
```

Left and right are equal, so the sum is 0. That is no accident:

$$\sum(x_i-\bar x)=\sum x_i-n\bar x=0$$

because ${n\bar x}$ **is** the sum of all values. That is what “balance point” means. So the mean of the deviations is useless: it is 0 for every list in the world.

```ng-explain
id: check-zero
prompt: Five values have a mean of 12. Four of the deviations are −3, −1, 2 and 4. Find the fifth value.
lines: 2
answer: All five add up to 0, so the fifth deviation is −2 and the value is 10.
```

**In one breath:** Deviations from the mean always add up to 0.

## First cure: drop the sign

*NCERT 13.4, 13.4.1 · Examples 1, 2 · Exercise 13.1, Q 1, 2*

A distance has no minus sign. Take the [[modulus|absolute-value]] of each deviation and then the mean.

<figure class="fig" id="share">
<svg viewBox="0 0 340 126" role="img" aria-label="Eight distances with total 36, and the same total shared into eight equal parts of 4 and a half" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="20" y="14" font-size="12" text-anchor="start" fill="currentColor" stroke="none">eight distances, total 36</text><rect x="20" y="22" width="60.8" height="20" rx="0" fill="#E0B400" fill-opacity="0.35" stroke="none"/><rect x="20" y="22" width="60.8" height="20" rx="0" stroke="#E0B400" stroke-width="1.4"/><text x="50.4" y="36.5" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">8</text><rect x="80.8" y="22" width="53.2" height="20" rx="0" fill="#E0B400" fill-opacity="0.35" stroke="none"/><rect x="80.8" y="22" width="53.2" height="20" rx="0" stroke="#E0B400" stroke-width="1.4"/><text x="107.4" y="36.5" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">7</text><rect x="134" y="22" width="45.6" height="20" rx="0" fill="#E0B400" fill-opacity="0.35" stroke="none"/><rect x="134" y="22" width="45.6" height="20" rx="0" stroke="#E0B400" stroke-width="1.4"/><text x="156.8" y="36.5" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">6</text><rect x="179.6" y="22" width="38" height="20" rx="0" fill="#E0B400" fill-opacity="0.35" stroke="none"/><rect x="179.6" y="22" width="38" height="20" rx="0" stroke="#E0B400" stroke-width="1.4"/><text x="198.6" y="36.5" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">5</text><rect x="217.6" y="22" width="22.8" height="20" rx="0" fill="#E0B400" fill-opacity="0.35" stroke="none"/><rect x="217.6" y="22" width="22.8" height="20" rx="0" stroke="#E0B400" stroke-width="1.4"/><text x="229" y="36.5" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3</text><rect x="240.4" y="22" width="22.8" height="20" rx="0" fill="#E0B400" fill-opacity="0.35" stroke="none"/><rect x="240.4" y="22" width="22.8" height="20" rx="0" stroke="#E0B400" stroke-width="1.4"/><text x="251.8" y="36.5" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3</text><rect x="263.2" y="22" width="15.2" height="20" rx="0" fill="#E0B400" fill-opacity="0.35" stroke="none"/><rect x="263.2" y="22" width="15.2" height="20" rx="0" stroke="#E0B400" stroke-width="1.4"/><text x="270.8" y="36.5" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">2</text><rect x="278.4" y="22" width="15.2" height="20" rx="0" fill="#E0B400" fill-opacity="0.35" stroke="none"/><rect x="278.4" y="22" width="15.2" height="20" rx="0" stroke="#E0B400" stroke-width="1.4"/><text x="286" y="36.5" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">2</text><rect x="20" y="86" width="34.2" height="20" rx="0" fill="#E0B400" fill-opacity="0.35" stroke="none"/><rect x="20" y="86" width="34.2" height="20" rx="0" stroke="#E0B400" stroke-width="1.4"/><text x="37.1" y="100.5" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">4½</text><rect x="54.2" y="86" width="34.2" height="20" rx="0" fill="#E0B400" fill-opacity="0.35" stroke="none"/><rect x="54.2" y="86" width="34.2" height="20" rx="0" stroke="#E0B400" stroke-width="1.4"/><text x="71.3" y="100.5" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">4½</text><rect x="88.4" y="86" width="34.2" height="20" rx="0" fill="#E0B400" fill-opacity="0.35" stroke="none"/><rect x="88.4" y="86" width="34.2" height="20" rx="0" stroke="#E0B400" stroke-width="1.4"/><text x="105.5" y="100.5" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">4½</text><rect x="122.6" y="86" width="34.2" height="20" rx="0" fill="#E0B400" fill-opacity="0.35" stroke="none"/><rect x="122.6" y="86" width="34.2" height="20" rx="0" stroke="#E0B400" stroke-width="1.4"/><text x="139.7" y="100.5" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">4½</text><rect x="156.8" y="86" width="34.2" height="20" rx="0" fill="#E0B400" fill-opacity="0.35" stroke="none"/><rect x="156.8" y="86" width="34.2" height="20" rx="0" stroke="#E0B400" stroke-width="1.4"/><text x="173.9" y="100.5" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">4½</text><rect x="191" y="86" width="34.2" height="20" rx="0" fill="#E0B400" fill-opacity="0.35" stroke="none"/><rect x="191" y="86" width="34.2" height="20" rx="0" stroke="#E0B400" stroke-width="1.4"/><text x="208.1" y="100.5" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">4½</text><rect x="225.2" y="86" width="34.2" height="20" rx="0" fill="#E0B400" fill-opacity="0.35" stroke="none"/><rect x="225.2" y="86" width="34.2" height="20" rx="0" stroke="#E0B400" stroke-width="1.4"/><text x="242.3" y="100.5" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">4½</text><rect x="259.4" y="86" width="34.2" height="20" rx="0" fill="#E0B400" fill-opacity="0.35" stroke="none"/><rect x="259.4" y="86" width="34.2" height="20" rx="0" stroke="#E0B400" stroke-width="1.4"/><text x="276.5" y="100.5" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">4½</text><text x="20" y="78" font-size="12" text-anchor="start" fill="currentColor" stroke="none">the same total, shared fairly</text><text x="20" y="121" font-size="12" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">mean deviation 4.5</text></svg>
<figcaption>The gold bars of line B, longest first. The mean deviation is the fair share.</figcaption>
</figure>

:::formula Mean deviation about the mean
$$\text{M.D.}(\bar x)=\frac1n\sum|x_i-\bar x|$$
:::

For line B the [[mean deviation|mean-deviation]] is ${\frac{36}8=4.5}$ minutes, for line A only ${\frac88=1}$ minute. Now the two lines have two different numbers.

:::skeleton Mean deviation about the mean of 5, 7, 11, 12, 15 (2 marks)
$$\bar x=\frac{50}5=10\quad[1]$$
Distances: 5, 3, 1, 2, 5, together 16
$$\text{M.D.}(\bar x)=\frac{16}5=\boxed{3.2}\quad[1]$$
:::

```ng-numerical
id: num-md
title: Mean deviation with fresh numbers
question: Find the mean deviation about the mean for {{a}}, {{a+k}}, {{a+3*k}}, {{a+4*k}}.
var: a | 2 | 20 | 1
var: k | 2 | 8 | 2
answer: 1.5*k
step: Mean: {{4*a+8*k}} ÷ 4 = {{a+2*k}}
step: Distances: {{2*k}}, {{k}}, {{k}}, {{2*k}}, together {{6*k}}
step: {{6*k}} ÷ 4 = **{{1.5*k}}**
```

**In one breath:** Mean, distances without sign, mean of the distances.

## The same about the median

*NCERT Example 3 · Exercise 13.1, Q 3, 4*

You may measure from any centre a. Exams ask for two: the mean and the median.

:::formula Mean deviation about the median
$$\text{M.D.}(M)=\frac1n\sum|x_i-M|$$
:::

Line B from M = 8: the distances are 4, 3, 1, 0, 0, 5, 9, 10, together 32. So ${\text{M.D.}(M)=4}{,}$ less than 4.5.

It is never more. Walk from the median one step to the right: you leave at least half of the values behind and come closer to at most half. So the total distance cannot fall. **The sum of distances is smallest at the median.**

:::tip Put the list in order first
The middle value of an unordered list is not the median. Write the sorted list as your first line.
:::

```ng-explain
id: check-mdm
prompt: Find the mean deviation about the median for 9, 2, 14, 6, 4.
lines: 2
answer: In order: 2, 4, 6, 9, 14, so M = 6. Distances 4, 2, 0, 3, 8, together 17. M.D. = 17/5 = 3.4.
```

**In one breath:** Sort, take the middle, then distances as before.

## When values repeat

*NCERT 13.4.2 (a) · Example 4 · Exercise 13.1, Q 5, 6*

Twenty students say how many hours they sleep. Nobody writes 7 nine times. A [[frequency distribution|frequency-distribution]] says: value 7, [[frequency]] 9. Each distance now counts f times.

:::formula With frequencies
$$N=\sum f_i,\qquad\bar x=\frac{\sum f_ix_i}N$$
$$\text{M.D.}(\bar x)=\frac{\sum f_i\,|x_i-\bar x|}N$$
:::

```ng-fill
id: sleep-fill
title: Sleep of 20 students
cols: Hours × students | f · x | f × distance from 7
row: 5 × 1 | [[5]] | [[2]]
row: 6 × 5 | [[30]] | [[5]]
row: 7 × 9 | [[63]] | [[0]]
row: 8 × 3 | [[24]] | [[3]]
row: 9 × 2 | [[18]] | [[4]]
row: N = 20 | [[140, so the mean is 7]] | [[14, so M.D. = 0.7]]
```

:::tip Divide by N, not by the number of rows
There are 5 rows but 20 students. Dividing by 5 is the most common slip here.
:::

```ng-video
id: video-discrete
title: Mean deviation about mean (grouped data - discrete) | Statistics | Grade 11 | Math | Khan Academy
youtube: https://www.youtube.com/watch?v=TxdeDNcUO1M
channel: Khan Academy India - English
note: Then ask ten people at home or in class how many hours they slept and do the same table with your own numbers.
```

**In one breath:** f times every distance, divided by N.

## Count up to the middle

*NCERT Example 5 · Exercise 13.1, Q 7, 8*

For the median of such a table, add up the frequencies from the top. This running total is the [[cumulative frequency|cumulative-frequency]], c.f. Take the first row where it reaches ${\dfrac N2}.$

```ng-fill
id: home-fill
title: People in 25 homes
cols: People × homes | c.f. | f × distance from M
row: 2 × 3 | [[3]] | [[6]]
row: 3 × 6 | [[9]] | [[6]]
row: 4 × 7 | [[16]] | [[0]]
row: 5 × 5 | [[21]] | [[5]]
row: 8 × 4 | [[25]] | [[16]]
```

The middle home is number 13. It is in the row with c.f. 16, so **M = 4** people. The distances add up to 33:

$$\text{M.D.}(M)=\frac{33}{25}=\boxed{1.32}$$

:::tip M is a value, not a count
The answer is 4 people, from the first column. It is neither the 16 nor the 7.
:::

```ng-explain
id: check-cf
prompt: The values 10, 20, 30, 40 have the frequencies 6, 4, 5, 5. Find the median.
lines: 2
answer: N = 20, c.f. 6, 10, 15, 20. Values number 10 and 11 are 20 and 30, so M = 25.
```

**In one breath:** Add up the frequencies, stop at the middle, read the value.

## A class is represented by its middle

*NCERT 13.4.2 (b) · Example 6 · Exercise 13.1, Q 9, 10*

The resting pulse of 50 adults, in classes:

<figure class="fig" id="pulse">
<svg viewBox="0 0 340 204" role="img" aria-label="Histogram of the resting pulse of fifty people with the class mid-points marked" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="46" y="113" width="52" height="37" rx="0" class="uf" fill-opacity="0.14" stroke="none"/><rect x="46" y="113" width="52" height="37" rx="0" class="u" stroke-width="1.5"/><text x="72" y="107" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">5</text><circle cx="72" cy="150" r="4.5" fill="#E0B400" stroke="none"/><text x="72" y="182" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">55</text><rect x="98" y="46.4" width="52" height="103.6" rx="0" class="uf" fill-opacity="0.14" stroke="none"/><rect x="98" y="46.4" width="52" height="103.6" rx="0" class="u" stroke-width="1.5"/><text x="124" y="40.4" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">14</text><circle cx="124" cy="150" r="4.5" fill="#E0B400" stroke="none"/><text x="124" y="182" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">65</text><rect x="150" y="31.6" width="52" height="118.4" rx="0" class="uf" fill-opacity="0.14" stroke="none"/><rect x="150" y="31.6" width="52" height="118.4" rx="0" class="u" stroke-width="1.5"/><text x="176" y="25.6" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">16</text><circle cx="176" cy="150" r="4.5" fill="#E0B400" stroke="none"/><text x="176" y="182" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">75</text><rect x="202" y="68.6" width="52" height="81.4" rx="0" class="uf" fill-opacity="0.14" stroke="none"/><rect x="202" y="68.6" width="52" height="81.4" rx="0" class="u" stroke-width="1.5"/><text x="228" y="62.6" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">11</text><circle cx="228" cy="150" r="4.5" fill="#E0B400" stroke="none"/><text x="228" y="182" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">85</text><rect x="254" y="120.4" width="52" height="29.6" rx="0" class="uf" fill-opacity="0.14" stroke="none"/><rect x="254" y="120.4" width="52" height="29.6" rx="0" class="u" stroke-width="1.5"/><text x="280" y="114.4" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">4</text><circle cx="280" cy="150" r="4.5" fill="#E0B400" stroke="none"/><text x="280" y="182" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">95</text><text x="46" y="166" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none" fill-opacity=".75">50</text><text x="98" y="166" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none" fill-opacity=".75">60</text><text x="150" y="166" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none" fill-opacity=".75">70</text><text x="202" y="166" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none" fill-opacity=".75">80</text><text x="254" y="166" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none" fill-opacity=".75">90</text><text x="306" y="166" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none" fill-opacity=".75">100</text><path d="M40,150 L314,150"  stroke-width="1.5"/><text x="176" y="200" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">beats per minute</text></svg>
<figcaption>Above: how many people. Gold: the mid-points, which stand for everybody in the class.</figcaption>
</figure>

We do not know the single values any more. So we let everybody in 50–60 have 55, the [[class mark|class-mark]]. From here on it is the same work as with the sleep table.

```ng-fill
id: pulse-fill
title: Mean deviation of the pulse
cols: Mid-point × people | f · x | f × distance from 74
row: 55 × 5 | [[275]] | [[95]]
row: 65 × 14 | [[910]] | [[126]]
row: 75 × 16 | [[1200]] | [[16]]
row: 85 × 11 | [[935]] | [[121]]
row: 95 × 4 | [[380]] | [[84]]
row: N = 50 | [[3700, mean 74]] | [[442, M.D. = 8.84]]
```

```ng-explain
id: check-mid
prompt: Ten people are in the class 50–60. Their true values could all be 51. How wrong is the mid-point then, and why do we use it all the same?
lines: 2
answer: 4 for each of them. Usually some lie above and some below 55, so the errors nearly cancel.
```

**In one breath:** Classes become mid-points, mid-points become a table.

## Make the numbers small

*NCERT 13.4.2, shortcut method · Figs 13.3, 13.4*

<figure class="fig" id="scales">
<svg viewBox="0 0 340 178" role="img" aria-label="The same five mid-points on three scales: original, shifted by 75, divided by 10" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M40,40 L312,40"  stroke-width="1.5"/><text x="40" y="24" font-size="12" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">x</text><path d="M52,36 L52,44"  stroke-width="1.5"/><text x="52" y="58" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">55</text><path d="M114,36 L114,44"  stroke-width="1.5"/><text x="114" y="58" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">65</text><path d="M176,36 L176,44"  stroke-width="1.5"/><text x="176" y="58" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">75</text><path d="M238,36 L238,44"  stroke-width="1.5"/><text x="238" y="58" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">85</text><path d="M300,36 L300,44"  stroke-width="1.5"/><text x="300" y="58" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">95</text><circle cx="176" cy="40" r="4.5" fill="#E0B400" stroke="none"/><path d="M40,96 L312,96"  stroke-width="1.5"/><text x="40" y="80" font-size="12" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">x − 75</text><path d="M52,92 L52,100"  stroke-width="1.5"/><text x="52" y="114" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">−20</text><path d="M114,92 L114,100"  stroke-width="1.5"/><text x="114" y="114" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">−10</text><path d="M176,92 L176,100"  stroke-width="1.5"/><text x="176" y="114" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">0</text><path d="M238,92 L238,100"  stroke-width="1.5"/><text x="238" y="114" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">10</text><path d="M300,92 L300,100"  stroke-width="1.5"/><text x="300" y="114" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">20</text><circle cx="176" cy="96" r="4.5" fill="#E0B400" stroke="none"/><path d="M40,152 L312,152"  stroke-width="1.5"/><text x="40" y="136" font-size="12" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">y = (x − 75) ÷ 10</text><path d="M52,148 L52,156"  stroke-width="1.5"/><text x="52" y="170" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">−2</text><path d="M114,148 L114,156"  stroke-width="1.5"/><text x="114" y="170" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">−1</text><path d="M176,148 L176,156"  stroke-width="1.5"/><text x="176" y="170" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">0</text><path d="M238,148 L238,156"  stroke-width="1.5"/><text x="238" y="170" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><path d="M300,148 L300,156"  stroke-width="1.5"/><text x="300" y="170" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">2</text><circle cx="176" cy="152" r="4.5" fill="#E0B400" stroke="none"/></svg>
<figcaption>The same five points. First the zero moves to 75, then the steps become 1.</figcaption>
</figure>

Choose an **assumed mean** A near the middle and let h be the class width. Work with ${y_i=\dfrac{x_i-A}h}.$

:::formula Mean by step-deviation
$$\bar x=A+h\cdot\frac{\sum f_iy_i}N$$
:::

For the pulse, A = 75 and h = 10. The y are −2, −1, 0, 1, 2 and

$$\sum f_iy_i=-10-14+0+11+8=-5$$

$$\bar x=75+10\cdot\frac{-5}{50}=\boxed{74}$$

For the mean deviation this helps only with the mean. The distances must be taken from 74, **not** from 75.

```ng-explain
id: check-step
prompt: Mid-points 105, 115, 125 with frequencies 3, 5, 2. Find the mean with A = 115, h = 10.
lines: 2
answer: y = −1, 0, 1 and ∑fy = −3 + 2 = −1. Mean = 115 + 10 · (−1/10) = 114.
```

**In one breath:** Shift by A, shrink by h, and undo both at the end.

## Where in the class is the median?

*NCERT Example 7 · Exercise 13.1, Q 11*

Forty people wait in a clinic:

| Minutes | People | c.f. |
|---|---|---|
| 0–10 | 4 | 4 |
| 10–20 | 10 | 14 |
| 20–30 | 10 | 24 |
| 30–40 | 12 | 36 |
| 40–50 | 4 | 40 |

Half of 40 is 20. After 20 minutes 14 people are through, after 30 minutes 24. So the median is in the class 20–30, and 6 of its 10 people are still needed: 6 tenths of the way.

<figure class="fig" id="inside">
<svg viewBox="0 0 340 208" role="img" aria-label="Running total of people against waiting time; half of 40 people is reached at 26 minutes" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M48,172 L316,172"  stroke-width="1.3" stroke-opacity=".7"/><path d="M48,172 L48,14"  stroke-width="1.3" stroke-opacity=".7"/><path d="M48,172 L100,157.2 L152,120.2 L204,83.2 L256,38.8 L308,24" class="u" stroke-width="2.4"/><circle cx="48" cy="172" r="4" class="uf" stroke="none"/><text x="48" y="188" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">0</text><circle cx="100" cy="157.2" r="4" class="uf" stroke="none"/><text x="100" y="188" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">10</text><circle cx="152" cy="120.2" r="4" class="uf" stroke="none"/><text x="152" y="188" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">20</text><circle cx="204" cy="83.2" r="4" class="uf" stroke="none"/><text x="204" y="188" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">30</text><circle cx="256" cy="38.8" r="4" class="uf" stroke="none"/><text x="256" y="188" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">40</text><circle cx="308" cy="24" r="4" class="uf" stroke="none"/><text x="308" y="188" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">50</text><text x="40" y="124.2" font-size="12" text-anchor="end" fill="currentColor" stroke="none">14</text><path d="M48,120.2 L53,120.2"  stroke-width="1.5"/><text x="40" y="87.2" font-size="12" text-anchor="end" fill="currentColor" stroke="none">24</text><path d="M48,83.2 L53,83.2"  stroke-width="1.5"/><text x="40" y="28" font-size="12" text-anchor="end" fill="currentColor" stroke="none">40</text><path d="M48,24 L53,24"  stroke-width="1.5"/><path d="M48,98 L183.2,98" stroke="#E0B400" stroke-width="2" stroke-dasharray="5 4"/><path d="M183.2,98 L183.2,172" stroke="#E0B400" stroke-width="2" stroke-dasharray="5 4"/><circle cx="183.2" cy="98" r="5" fill="#E0B400" stroke="none"/><text x="40" y="102" font-size="12" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">20</text><text x="191.2" y="166" font-size="12" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">26</text><text x="56" y="20" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none">people so far</text><text x="182" y="203" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">waiting time (minutes)</text></svg>
<figcaption>Go across at 20 people, then down. The median is 26 minutes.</figcaption>
</figure>

:::formula Median of a continuous distribution
$$M=l+\frac{\frac N2-C}f\cdot h$$
l, f, h: lower limit, frequency and width of the median class; C: c.f. of the class **before** it
:::

$$M=20+\frac{20-14}{10}\cdot10=\boxed{26}$$

Now the distances of 5, 15, 25, 35, 45 from 26 are 21, 11, 1, 9, 19. With the frequencies: 84 + 110 + 10 + 108 + 76 = 388, so

$$\text{M.D.}(M)=\frac{388}{40}=\boxed{9.7}$$

```ng-numerical
id: num-median
title: Median inside a class
question: N = {{2*C+2*g}}. The class 20–30 has the frequency {{f}}, and {{C}} values lie below 20. Find the median.
var: C | 8 | 15 | 1
var: g | 2 | 8 | 1
var: f | 10 | 20 | 2
answer: 20+g/f*10
dp: 2
step: Half of N is {{C+g}}, and {{C}} are already counted: {{g}} more are needed.
step: 20 + {{g}}/{{f}} · 10 = **{{20+g/f*10:2}}**
```

**In one breath:** Find the class, then walk the missing part of it.

## Classes with gaps

*NCERT Exercise 13.1, Q 12 · Exercise 13.2, Q 10*

Ages are often printed as 20–24, 25–29, 30–34. Between 24 and 25 there is a gap. Close it: take ½ from every lower limit and add ½ to every upper one.

$$19.5\text{–}24.5,\quad24.5\text{–}29.5,\quad29.5\text{–}34.5$$

Now the width is **5**, not 4, and l in the median formula is 24.5, not 25. The mid-points do not change: 22, 27, 32.

```ng-explain
id: check-gap
prompt: Diameters in mm: 41–44, 45–48, 49–52. Write the continuous classes, the width and the mid-points.
lines: 2
answer: 40.5–44.5, 44.5–48.5, 48.5–52.5. Width 4. Mid-points 42.5, 46.5, 50.5.
```

**In one breath:** Half a unit down, half a unit up, and the gaps are gone.

## Second cure: square it

*NCERT 13.4.3, 13.5*

The modulus has a price. You cannot multiply it out, so there is no algebra for the mean deviation. There is another way to lose a minus sign: **squaring**.

<figure class="fig" id="squares">
<svg viewBox="0 0 340 168" role="img" aria-label="Squares drawn on the eight distances, and the mean square with side 5" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="14" y="42.4" width="49.6" height="49.6" rx="0" class="uf" fill-opacity="0.14" stroke="none"/><rect x="14" y="42.4" width="49.6" height="49.6" rx="0" class="u" stroke-width="1.5"/><text x="38.8" y="71.2" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">64</text><rect x="70.6" y="48.6" width="43.4" height="43.4" rx="0" class="uf" fill-opacity="0.14" stroke="none"/><rect x="70.6" y="48.6" width="43.4" height="43.4" rx="0" class="u" stroke-width="1.5"/><text x="92.3" y="74.3" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">49</text><rect x="121" y="54.8" width="37.2" height="37.2" rx="0" class="uf" fill-opacity="0.14" stroke="none"/><rect x="121" y="54.8" width="37.2" height="37.2" rx="0" class="u" stroke-width="1.5"/><text x="139.6" y="77.4" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">36</text><rect x="165.2" y="61" width="31" height="31" rx="0" class="uf" fill-opacity="0.14" stroke="none"/><rect x="165.2" y="61" width="31" height="31" rx="0" class="u" stroke-width="1.5"/><text x="180.7" y="80.5" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">25</text><rect x="203.2" y="73.4" width="18.6" height="18.6" rx="0" class="uf" fill-opacity="0.14" stroke="none"/><rect x="203.2" y="73.4" width="18.6" height="18.6" rx="0" class="u" stroke-width="1.5"/><text x="212.5" y="86.7" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">9</text><rect x="228.8" y="73.4" width="18.6" height="18.6" rx="0" class="uf" fill-opacity="0.14" stroke="none"/><rect x="228.8" y="73.4" width="18.6" height="18.6" rx="0" class="u" stroke-width="1.5"/><text x="238.1" y="86.7" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">9</text><rect x="254.4" y="79.6" width="12.4" height="12.4" rx="0" class="uf" fill-opacity="0.14" stroke="none"/><rect x="254.4" y="79.6" width="12.4" height="12.4" rx="0" class="u" stroke-width="1.5"/><text x="260.6" y="74.6" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">4</text><rect x="273.8" y="79.6" width="12.4" height="12.4" rx="0" class="uf" fill-opacity="0.14" stroke="none"/><rect x="273.8" y="79.6" width="12.4" height="12.4" rx="0" class="u" stroke-width="1.5"/><text x="280" y="74.6" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">4</text><path d="M10,92 L334,92"  stroke-width="1.3" stroke-opacity=".7"/><text x="14" y="110" font-size="12" text-anchor="start" fill="currentColor" stroke="none">eight squares on the distances, total 200</text><rect x="14" y="126" width="31" height="31" rx="0" fill="#E0B400" fill-opacity="0.35" stroke="none"/><rect x="14" y="126" width="31" height="31" rx="0" stroke="#E0B400" stroke-width="2"/><text x="29.5" y="145.5" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">25</text><text x="60" y="138" font-size="12" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">their mean: variance 25</text><text x="60" y="155" font-size="12" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">its side: standard deviation 5</text></svg>
<figcaption>The distances of line B as squares. Gold: one square with the mean area, and its side.</figcaption>
</figure>

:::formula Variance
$$\sigma^2=\frac1n\sum(x_i-\bar x)^2$$
read “sigma square”: the mean of the squares of the deviations
:::

The squares of line B add up to 200, so the [[variance]] is ${\frac{200}8=25}.$ Line A: ${\frac{12}8=1.5}.$

Look at the squares: the two longest distances bring 113 of the 200. Squaring makes far values **loud**.

If the variance is 0, every square is 0. Then all values are equal.

```ng-explain
id: check-var
prompt: Find the variance of 2, 4, 6, 8, 10.
lines: 2
answer: Mean 6. Squares 16, 4, 0, 4, 16, together 40. Variance 40/5 = 8.
```

**In one breath:** Variance is the mean of the squared distances.

## Why divide by n?

*NCERT 13.5, sets A and B · Figs 13.5, 13.6*

Why not just take the **sum** of the squares? Compare two lists, both with the mean 10:

- **P:** 4, 8, 12, 16. Sum of squares: 36 + 4 + 4 + 36 = **80**.
- **Q:** forty times 9 and forty times 11. Sum of squares: 80 · 1 = **80**.

The same sum, but Q is always 1 away from the mean. It only has more values. Dividing tells the truth: ${\frac{80}4=20}$ against ${\frac{80}{80}=1}.$

```ng-explain
id: check-n
prompt: List R repeats line B ten times, so it has 80 values. What are its sum of squares and its variance?
lines: 2
answer: The sum is 2000, ten times as large. The variance is 2000/80 = 25, as before.
```

**In one breath:** More values are not more scatter, so take the mean.

## Back to minutes

*NCERT 13.5.1 · Example 8 · Exercise 13.2, Q 1*

The variance of line B is 25 **square minutes**. Nobody waits square minutes. Take the root.

:::formula Standard deviation
$$\sigma=\sqrt{\frac1n\sum(x_i-\bar x)^2}$$
always the positive root; same unit as the data
:::

Line B has the [[standard deviation|standard-deviation]] ${\sigma=5}$ minutes, line A ${\sigma=\sqrt{1.5}\approx1.22}$ minutes.

```ng-figure
id: bands
title: One standard deviation to each side
svg:
<svg viewBox="0 0 340 186" role="img" aria-label="Both bus lines with a gold band from one standard deviation below to one above the mean" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="177.4" y="20" width="31.1" height="50" rx="0" fill="#E0B400" fill-opacity="0.28" stroke="none"/><rect x="177.4" y="20" width="31.1" height="50" rx="0" stroke="#E0B400" stroke-width="1.5"/><rect x="129.5" y="98" width="127" height="50" rx="0" fill="#E0B400" fill-opacity="0.28" stroke="none"/><rect x="129.5" y="98" width="127" height="50" rx="0" stroke="#E0B400" stroke-width="1.5"/><path d="M60,70 L326,70"  stroke-width="1.3" stroke-opacity=".7"/><path d="M60,148 L326,148"  stroke-width="1.3" stroke-opacity=".7"/><path d="M66,148 L66,152"  stroke-width="1.5"/><text x="66" y="165" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">0</text><path d="M129.5,148 L129.5,152"  stroke-width="1.5"/><text x="129.5" y="165" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">5</text><path d="M193,148 L193,152"  stroke-width="1.5"/><text x="193" y="165" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">10</text><path d="M256.5,148 L256.5,152"  stroke-width="1.5"/><text x="256.5" y="165" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">15</text><path d="M320,148 L320,152"  stroke-width="1.5"/><text x="320" y="165" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">20</text><circle cx="167.6" cy="62" r="5" class="uf" stroke="none"/><circle cx="180.3" cy="62" r="5" class="uf" stroke="none"/><circle cx="180.3" cy="50" r="5" class="uf" stroke="none"/><circle cx="193" cy="62" r="5" class="uf" stroke="none"/><circle cx="193" cy="50" r="5" class="uf" stroke="none"/><circle cx="205.7" cy="62" r="5" class="uf" stroke="none"/><circle cx="205.7" cy="50" r="5" class="uf" stroke="none"/><circle cx="218.4" cy="62" r="5" class="uf" stroke="none"/><circle cx="116.8" cy="140" r="5" class="uf" stroke="none"/><circle cx="129.5" cy="140" r="5" class="uf" stroke="none"/><circle cx="154.9" cy="140" r="5" class="uf" stroke="none"/><circle cx="167.6" cy="140" r="5" class="uf" stroke="none"/><circle cx="167.6" cy="128" r="5" class="uf" stroke="none"/><circle cx="231.1" cy="140" r="5" class="uf" stroke="none"/><circle cx="281.9" cy="140" r="5" class="uf" stroke="none"/><circle cx="294.6" cy="140" r="5" class="uf" stroke="none"/><text x="30" y="66" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">line A</text><text x="30" y="144" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">line B</text><text x="193" y="14" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">σ = 1.2</text><text x="193" y="93" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">σ = 5</text><text x="193" y="182" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">minutes</text></svg>
caption: Gold: from mean − σ to mean + σ.
part: 222, 34 | Line A | A narrow band. 6 of the 8 mornings are in it.
part: 240, 110 | Line B | From 5 to 15 minutes, with 5 of the 8 mornings.
part: 294, 120 | Outside | 17 and 18 are more than one σ away from the mean.
```

σ is never smaller than the mean deviation about the mean (here 5 against 4.5), because squaring gives the far values more weight.

```ng-video
id: video-spread
title: Measures of spread: range, variance & standard deviation | Math | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=8YA1dKpACAM
channel: Khan Academy India - English
note: Then write down five numbers with mean 20 and a small σ, and five with mean 20 and a large σ. Compute both.
```

```ng-draw
id: draw-squares
title: Draw distances, squares and the mean square
svg: ref: notes#squares
time: 5
```

**In one breath:** σ is the root of the variance, in the unit of the data.

## Two centres, two ways to be closest

*Beyond the book: why the mean goes with squares*

```ng-graph
id: centre-graph
title: Which point is closest to all?
x: you measure from a | 4 | 20
y: typical distance | 0 | 14
curve: mean distance | (abs(4-x)+abs(5-x)+abs(7-x)+2*abs(8-x)+abs(13-x)+abs(17-x)+abs(s-x))/8
curve: root of mean square | sqrt(((4-x)^2+(5-x)^2+(7-x)^2+2*(8-x)^2+(13-x)^2+(17-x)^2+(s-x)^2)/8)
slider: s | worst morning | 18 | 34 | 2 | 18
preset: line B | s=18
preset: one terrible day | s=34
note: One curve is lowest at the median 8, the other at the mean 10. Now make the worst morning worse: the first stays at 8, the second runs to the right.
```

The median makes the **distances** smallest, the mean makes the **squares** smallest. So measure σ always from the mean.

```ng-explain
id: check-centre
prompt: A few patients in a list stay in hospital for very long. Which centre describes the usual patient better, and why?
lines: 2
answer: The median. It counts people. The few long stays pull the mean away from everybody else.
```

**In one breath:** Median for distances, mean for squares.

## A shorter way to the variance

*NCERT 13.5.3, “another formula” · Example 11*

Open the square and use ${\sum x_i=n\bar x}{:}$

$$\begin{aligned}\sum(x_i-\bar x)^2&=\sum x_i^2-2\bar x\sum x_i+n\bar x^2\\&=\sum x_i^2-n\bar x^2\end{aligned}$$

:::formula Short formula for the variance
$$\sigma^2=\frac{\sum x_i^2}n-\bar x^2$$
mean of the squares − square of the mean
:::

Line B: the squares 16, 25, 49, 64, 64, 169, 289, 324 add up to 1000. So ${\sigma^2=125-100=25}.$ You never had to compute a deviation.

<figure class="fig" id="pythag">
<svg viewBox="0 0 340 150" role="img" aria-label="Right triangle with legs mean 10 and standard deviation 5; the square on the long side is 125" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M50,110 L210,110 L210,30 Z" class="uf" fill-opacity=".1" stroke="none"/><path d="M50,110 L210,110" class="u" stroke-width="2.4"/><path d="M210,110 L210,30" stroke="#E0B400" stroke-width="3.4"/><path d="M50,110 L210,30"  stroke-width="2.2"/><path d="M200,110 v-10 h10" stroke-width="1.2"/><text x="130" y="128" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">mean 10: square 100</text><text x="220" y="68" font-size="12" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">σ = 5:</text><text x="220" y="84" font-size="12" text-anchor="start" fill="currentColor" stroke="none">square 25</text><text x="112" y="62" font-size="12" text-anchor="end" fill="currentColor" stroke="none">square 125</text></svg>
<figcaption>Mean, σ and the root of the mean square always fit a right triangle.</figcaption>
</figure>

```ng-derive
id: derive-short
title: Derive the short formula
prompt: Show that the variance equals the mean of the squares minus the square of the mean.
time: 6
check: Definition of the variance written down | 1
check: Square opened: three sums | 1
check: The sum of x replaced by n times the mean | 1
check: Two terms joined, result | 1
```

```ng-numerical
id: num-short
title: Standard deviation from two sums
question: For {{n}} values, ∑x = {{n*m}} and ∑x² = {{n*(s*s+m*m)}}. Find the standard deviation.
var: n | 5 | 20 | 5
var: m | 4 | 12 | 1
var: s | 2 | 6 | 1
answer: s
step: Mean {{m}}; mean of the squares {{s*s+m*m}}
step: Variance {{s*s+m*m}} − {{m*m}} = {{s*s}}
step: Root: **{{s}}**
```

:::tip The order matters
Mean of the squares first, and it is always the larger one. If your variance is negative, there is a slip.
:::

**In one breath:** Square then average, minus average then square.

## Variance from a table

*NCERT 13.5.2, 13.5.3 · Examples 9 to 11 · Exercise 13.2, Q 4, 5, 7, 8*

:::formula With frequencies or mid-points
$$\sigma^2=\frac{\sum f_i(x_i-\bar x)^2}N=\frac{\sum f_ix_i^2}N-\bar x^2$$
:::

The first form is good when the mean is a whole number. The sleep table again, mean 7:

```ng-fill
id: sleepvar-fill
title: Variance of the sleep table
cols: Hours × students | Distance² | f × distance²
row: 5 × 1 | [[4]] | [[4]]
row: 6 × 5 | [[1]] | [[5]]
row: 7 × 9 | [[0]] | [[0]]
row: 8 × 3 | [[1]] | [[3]]
row: 9 × 2 | [[4]] | [[8]]
```

The sum is 20, so ${\sigma^2=\frac{20}{20}=1}$ and ${\sigma=1}$ hour.

:::tip Square x, not the frequency
In ∑fx² only x is squared. Write the column x² first, then multiply by f.
:::

```ng-explain
id: check-table
prompt: The values 1, 2, 3 have the frequencies 2, 1, 2. Find the variance with both forms.
lines: 2
answer: Mean 2. First form: (2 + 0 + 2)/5 = 0.8. Second: (2 + 4 + 18)/5 − 4 = 4.8 − 4 = 0.8.
```

**In one breath:** The same formulas, with f in front and N below.

## Move and stretch

*NCERT Examples 13, 15 · Miscellaneous Exercise, Q 3, 4*

```ng-steps
id: shift
title: What happens to mean and σ?
svg:
<svg viewBox="0 0 340 216" role="img" aria-label="Four numbers, then shifted by 6, then doubled" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><g data-step="1"><path d="M18,50 L328,50"  stroke-width="1.3" stroke-opacity=".7"/><path d="M24,50 L24,54"  stroke-width="1.5"/><text x="24" y="66" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">0</text><path d="M37.3,50 L37.3,54"  stroke-width="1.5"/><path d="M50.6,50 L50.6,54"  stroke-width="1.5"/><text x="50.6" y="66" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2</text><path d="M63.9,50 L63.9,54"  stroke-width="1.5"/><path d="M77.2,50 L77.2,54"  stroke-width="1.5"/><text x="77.2" y="66" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">4</text><path d="M90.5,50 L90.5,54"  stroke-width="1.5"/><path d="M103.8,50 L103.8,54"  stroke-width="1.5"/><text x="103.8" y="66" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">6</text><path d="M117.1,50 L117.1,54"  stroke-width="1.5"/><path d="M130.4,50 L130.4,54"  stroke-width="1.5"/><text x="130.4" y="66" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">8</text><path d="M143.7,50 L143.7,54"  stroke-width="1.5"/><path d="M157,50 L157,54"  stroke-width="1.5"/><text x="157" y="66" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">10</text><path d="M170.3,50 L170.3,54"  stroke-width="1.5"/><path d="M183.6,50 L183.6,54"  stroke-width="1.5"/><text x="183.6" y="66" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">12</text><path d="M196.9,50 L196.9,54"  stroke-width="1.5"/><path d="M210.2,50 L210.2,54"  stroke-width="1.5"/><text x="210.2" y="66" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">14</text><path d="M223.5,50 L223.5,54"  stroke-width="1.5"/><path d="M236.8,50 L236.8,54"  stroke-width="1.5"/><text x="236.8" y="66" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">16</text><path d="M250.1,50 L250.1,54"  stroke-width="1.5"/><path d="M263.4,50 L263.4,54"  stroke-width="1.5"/><text x="263.4" y="66" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">18</text><path d="M276.7,50 L276.7,54"  stroke-width="1.5"/><path d="M290,50 L290,54"  stroke-width="1.5"/><text x="290" y="66" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">20</text><path d="M303.3,50 L303.3,54"  stroke-width="1.5"/><path d="M316.6,50 L316.6,54"  stroke-width="1.5"/><text x="316.6" y="66" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">22</text><circle cx="37.3" cy="42" r="5" class="uf" stroke="none"/><circle cx="77.2" cy="42" r="5" class="uf" stroke="none"/><circle cx="117.1" cy="42" r="5" class="uf" stroke="none"/><circle cx="130.4" cy="42" r="5" class="uf" stroke="none"/><path d="M54.1,26 L126.9,26" stroke="#E0B400" stroke-width="3"/><path d="M90.5,19 L90.5,31"  stroke-width="2.4"/><text x="134.9" y="30" font-size="12" text-anchor="start" fill="currentColor" stroke="none">mean 5, σ = 2.7</text></g><g data-step="2"><path d="M18,122 L328,122"  stroke-width="1.3" stroke-opacity=".7"/><path d="M24,122 L24,126"  stroke-width="1.5"/><text x="24" y="138" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">0</text><path d="M37.3,122 L37.3,126"  stroke-width="1.5"/><path d="M50.6,122 L50.6,126"  stroke-width="1.5"/><text x="50.6" y="138" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2</text><path d="M63.9,122 L63.9,126"  stroke-width="1.5"/><path d="M77.2,122 L77.2,126"  stroke-width="1.5"/><text x="77.2" y="138" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">4</text><path d="M90.5,122 L90.5,126"  stroke-width="1.5"/><path d="M103.8,122 L103.8,126"  stroke-width="1.5"/><text x="103.8" y="138" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">6</text><path d="M117.1,122 L117.1,126"  stroke-width="1.5"/><path d="M130.4,122 L130.4,126"  stroke-width="1.5"/><text x="130.4" y="138" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">8</text><path d="M143.7,122 L143.7,126"  stroke-width="1.5"/><path d="M157,122 L157,126"  stroke-width="1.5"/><text x="157" y="138" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">10</text><path d="M170.3,122 L170.3,126"  stroke-width="1.5"/><path d="M183.6,122 L183.6,126"  stroke-width="1.5"/><text x="183.6" y="138" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">12</text><path d="M196.9,122 L196.9,126"  stroke-width="1.5"/><path d="M210.2,122 L210.2,126"  stroke-width="1.5"/><text x="210.2" y="138" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">14</text><path d="M223.5,122 L223.5,126"  stroke-width="1.5"/><path d="M236.8,122 L236.8,126"  stroke-width="1.5"/><text x="236.8" y="138" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">16</text><path d="M250.1,122 L250.1,126"  stroke-width="1.5"/><path d="M263.4,122 L263.4,126"  stroke-width="1.5"/><text x="263.4" y="138" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">18</text><path d="M276.7,122 L276.7,126"  stroke-width="1.5"/><path d="M290,122 L290,126"  stroke-width="1.5"/><text x="290" y="138" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">20</text><path d="M303.3,122 L303.3,126"  stroke-width="1.5"/><path d="M316.6,122 L316.6,126"  stroke-width="1.5"/><text x="316.6" y="138" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">22</text><circle cx="117.1" cy="114" r="5" class="uf" stroke="none"/><circle cx="157" cy="114" r="5" class="uf" stroke="none"/><circle cx="196.9" cy="114" r="5" class="uf" stroke="none"/><circle cx="210.2" cy="114" r="5" class="uf" stroke="none"/><path d="M133.9,98 L206.7,98" stroke="#E0B400" stroke-width="3"/><path d="M170.3,91 L170.3,103"  stroke-width="2.4"/><text x="214.7" y="102" font-size="12" text-anchor="start" fill="currentColor" stroke="none"></text><text x="125.9" y="102" font-size="12" text-anchor="end" fill="currentColor" stroke="none">mean 11, σ = 2.7</text></g><g data-step="3"><path d="M18,194 L328,194"  stroke-width="1.3" stroke-opacity=".7"/><path d="M24,194 L24,198"  stroke-width="1.5"/><text x="24" y="210" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">0</text><path d="M37.3,194 L37.3,198"  stroke-width="1.5"/><path d="M50.6,194 L50.6,198"  stroke-width="1.5"/><text x="50.6" y="210" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2</text><path d="M63.9,194 L63.9,198"  stroke-width="1.5"/><path d="M77.2,194 L77.2,198"  stroke-width="1.5"/><text x="77.2" y="210" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">4</text><path d="M90.5,194 L90.5,198"  stroke-width="1.5"/><path d="M103.8,194 L103.8,198"  stroke-width="1.5"/><text x="103.8" y="210" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">6</text><path d="M117.1,194 L117.1,198"  stroke-width="1.5"/><path d="M130.4,194 L130.4,198"  stroke-width="1.5"/><text x="130.4" y="210" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">8</text><path d="M143.7,194 L143.7,198"  stroke-width="1.5"/><path d="M157,194 L157,198"  stroke-width="1.5"/><text x="157" y="210" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">10</text><path d="M170.3,194 L170.3,198"  stroke-width="1.5"/><path d="M183.6,194 L183.6,198"  stroke-width="1.5"/><text x="183.6" y="210" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">12</text><path d="M196.9,194 L196.9,198"  stroke-width="1.5"/><path d="M210.2,194 L210.2,198"  stroke-width="1.5"/><text x="210.2" y="210" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">14</text><path d="M223.5,194 L223.5,198"  stroke-width="1.5"/><path d="M236.8,194 L236.8,198"  stroke-width="1.5"/><text x="236.8" y="210" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">16</text><path d="M250.1,194 L250.1,198"  stroke-width="1.5"/><path d="M263.4,194 L263.4,198"  stroke-width="1.5"/><text x="263.4" y="210" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">18</text><path d="M276.7,194 L276.7,198"  stroke-width="1.5"/><path d="M290,194 L290,198"  stroke-width="1.5"/><text x="290" y="210" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">20</text><path d="M303.3,194 L303.3,198"  stroke-width="1.5"/><path d="M316.6,194 L316.6,198"  stroke-width="1.5"/><text x="316.6" y="210" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">22</text><circle cx="50.6" cy="186" r="5" class="uf" stroke="none"/><circle cx="130.4" cy="186" r="5" class="uf" stroke="none"/><circle cx="210.2" cy="186" r="5" class="uf" stroke="none"/><circle cx="236.8" cy="186" r="5" class="uf" stroke="none"/><path d="M84.1,170 L229.9,170" stroke="#E0B400" stroke-width="3"/><path d="M157,163 L157,175"  stroke-width="2.4"/><text x="237.9" y="174" font-size="12" text-anchor="start" fill="currentColor" stroke="none"></text><text x="235.9" y="174" font-size="12" text-anchor="start" fill="currentColor" stroke="none">σ = 5.5</text><text x="78.1" y="174" font-size="12" text-anchor="end" fill="currentColor" stroke="none">mean 10</text></g></svg>
step: Four numbers: 1, 4, 7, 8. The mean is 5. The gold bar reaches one σ to each side.
step: **Add 6 to each.** The whole group walks to the right. The mean grows by 6, the gold bar keeps its length.
step: **Double each** of the first four. The mean doubles, and so does every distance: σ is twice as large.
```

:::formula Shift and stretch
If every value becomes y = ax + b:

$$\bar y=a\bar x+b$$
$$\sigma_y=|a|\,\sigma_x,\qquad\sigma_y^2=a^2\sigma_x^2$$
:::

The proof is one line: ${y_i-\bar y=a(x_i-\bar x)}.$ The b cancels, and the square makes a² out of a.

```ng-video
id: video-shift
title: SD and Variance of a shifted data set | Statistics | Grade 11 | Math | Khan Academy
youtube: https://www.youtube.com/watch?v=i8yZ2DrhTZc
channel: Khan Academy India - English
note: Then prove on paper that the variance does not change when 7 is subtracted from every value.
```

```ng-mnemonic
id: mn-shift
title: What does + b do, what does × a do?
trick: **Walk together, stay together. Zoom in, spread out.**
meaning: Adding b: the group **walks**, the distances stay. Multiplying by a: the picture is **zoomed**, every distance becomes |a| times as long.
prompt: Every value is first tripled and then reduced by 5. What happens to the standard deviation?
```

```ng-numerical
id: num-shift
title: New mean, new σ
question: The values x have the standard deviation {{s}}. Find the variance of {{a}}x − {{b}}.
var: s | 2 | 9 | 1
var: a | 2 | 6 | 1
var: b | 1 | 20 | 1
answer: a*a*s*s
step: The −{{b}} moves everything together and changes nothing.
step: New σ: {{a}} · {{s}} = {{a*s}}
step: Squared: **{{a*a*s*s}}**
```

**In one breath:** Adding moves only the mean; multiplying stretches σ.

## The shortcut for classes

*NCERT 13.5.4 · Example 12 · Exercise 13.2, Q 6, 9, 10*

Step-deviations are nothing but a shift by A and a stretch by h. So σ has to be stretched back by h, and A disappears.

:::formula Variance by step-deviation
$$\sigma^2=h^2\left[\frac{\sum f_iy_i^2}N-\left(\frac{\sum f_iy_i}N\right)^2\right]$$
with ${y_i=\dfrac{x_i-A}h}$
:::

```ng-fill
id: pulsevar-fill
title: The pulse once more, A = 75, h = 10
cols: y × people | f · y | f · y²
row: −2 × 5 | [[−10]] | [[20]]
row: −1 × 14 | [[−14]] | [[14]]
row: 0 × 16 | [[0]] | [[0]]
row: 1 × 11 | [[11]] | [[11]]
row: 2 × 4 | [[8]] | [[16]]
row: N = 50 | [[−5]] | [[61]]
```

:::skeleton Mean, variance and standard deviation of the pulse (5 marks)
Table with y, fy, fy² [2]
$$\bar x=75+10\cdot\frac{-5}{50}=\boxed{74}\quad[1]$$
$$\begin{aligned}\sigma^2&=100\left[\frac{61}{50}-\left(\frac{-5}{50}\right)^2\right]\\&=100\,(1.22-0.01)=\boxed{121}\quad[1]\end{aligned}$$
$$\sigma=\boxed{11}\text{ beats per minute}\quad[1]$$
:::

```ng-video
id: video-shortcut
title: SD and Variance - Shortcut method (Application) | Statistics | Grade 11 | Math | Khan Academy
youtube: https://www.youtube.com/watch?v=-oZWB33PnEM
channel: Khan Academy India - English
note: Then repeat the pulse table with A = 65. The mean and σ must come out the same.
```

```ng-explain
id: check-short
prompt: Somebody forgets h² and answers σ² = 1.21 for the pulse. How do you see at once that this cannot be right?
lines: 2
answer: Then σ would be 1.1 beats. But the values run from 50 to 100, and many lie 10 or 20 away from the mean.
```

**In one breath:** Work with y, then multiply σ by h and forget A.

## The first n numbers

*NCERT Exercise 13.2, Q 2, 3*

<figure class="fig" id="natural">
<svg viewBox="0 0 340 112" role="img" aria-label="The numbers 1 to 7 with mean 4 and distances 3, 2, 1, 0, 1, 2, 3" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M34,70 L306,70"  stroke-width="1.3" stroke-opacity=".7"/><path d="M40,70 L40,74"  stroke-width="1.5"/><text x="40" y="87" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">1</text><path d="M83.3,70 L83.3,74"  stroke-width="1.5"/><text x="83.3" y="87" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">2</text><path d="M126.7,70 L126.7,74"  stroke-width="1.5"/><text x="126.7" y="87" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">3</text><path d="M170,70 L170,74"  stroke-width="1.5"/><text x="170" y="87" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">4</text><path d="M213.3,70 L213.3,74"  stroke-width="1.5"/><text x="213.3" y="87" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">5</text><path d="M256.7,70 L256.7,74"  stroke-width="1.5"/><text x="256.7" y="87" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">6</text><path d="M300,70 L300,74"  stroke-width="1.5"/><text x="300" y="87" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">7</text><circle cx="40" cy="62" r="5" class="uf" stroke="none"/><circle cx="83.3" cy="62" r="5" class="uf" stroke="none"/><circle cx="126.7" cy="62" r="5" class="uf" stroke="none"/><circle cx="170" cy="62" r="5" class="uf" stroke="none"/><circle cx="213.3" cy="62" r="5" class="uf" stroke="none"/><circle cx="256.7" cy="62" r="5" class="uf" stroke="none"/><circle cx="300" cy="62" r="5" class="uf" stroke="none"/><text x="40" y="42" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><text x="83.3" y="42" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">2</text><text x="126.7" y="42" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><text x="170" y="42" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">0</text><text x="213.3" y="42" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><text x="256.7" y="42" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">2</text><text x="300" y="42" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><text x="170" y="20" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">distance from the middle</text><path d="M170,90 l6,9.0 h-12 Z" fill="#E0B400" stroke="none"/></svg>
<figcaption>For n = 7: the squares 9, 4, 1, 0, 1, 4, 9 add up to 28, and 28 ÷ 7 = 4.</figcaption>
</figure>

The mean of 1, 2, …, n is ${\dfrac{n+1}2}.$ With the sum of the first n squares, ${\dfrac{n(n+1)(2n+1)}6}{,}$ the short formula gives

$$\sigma^2=\frac{(n+1)(2n+1)}6-\frac{(n+1)^2}4$$

:::formula First n natural numbers
$$\bar x=\frac{n+1}2,\qquad\sigma^2=\frac{n^2-1}{12}$$
:::

Test it: n = 7 gives ${\frac{48}{12}=4}.$ And now every [[A.P.|arithmetic-progression]] is done too. The multiples 5, 10, 15, … are the numbers 1, 2, 3, … stretched by 5, so the variance is 25 times as large.

```ng-numerical
id: num-natural
title: Equal steps
question: Find the variance of the first {{n}} multiples of {{k}}.
var: n | 5 | 13 | 2
var: k | 2 | 6 | 1
answer: k*k*(n*n-1)/12
step: First {{n}} natural numbers: ({{n*n}} − 1) ÷ 12 = {{(n*n-1)/12}}
step: Stretched by {{k}}: times {{k*k}}
step: **{{k*k*(n*n-1)/12}}**
```

**In one breath:** n² − 1 over 12, and the step squared in front.

## Two numbers are missing

*NCERT Example 14 · Miscellaneous Exercise, Q 1, 2*

Mean and variance are two facts, so they can tell you two unknown values.

:::skeleton Five values: mean 6, variance 10. Three are 1, 4, 7. Find the others (3 marks)
Sum: ${1+4+7+x+y=30}{,}$ so ${x+y=18}$ [1]

Squares: ${\frac{\sum x_i^2}5=10+36}{,}$ so ${\sum x_i^2=230}$ and ${x^2+y^2=230-66=164}$ [1]

$$2xy=18^2-164=160$$
so ${xy=80}$ and the numbers are $\boxed{8\text{ and }10}$ [1]
:::

Two numbers with the sum 18 and the product 80 solve ${t^2-18t+80=0}.$

```ng-explain
id: check-missing
prompt: Four values have the mean 5 and the variance 5. Two of them are 2 and 4. Find the other two.
lines: 3
answer: Sum 20, so x + y = 14. Squares: 4 · (5 + 25) = 120, so x² + y² = 100. Then 2xy = 96, xy = 48: 6 and 8.
```

**In one breath:** Mean gives the sum, variance gives the squares, then a quadratic.

## A wrong number in the list

*NCERT Example 16 · Miscellaneous Exercise, Q 5, 6*

You know only n, mean and σ. Then somebody finds a mistake. Go back to the **two sums**, repair them, and come forward again.

:::skeleton Correct the mean and standard deviation (4 marks)
Ten values: mean 50, σ = 5. A value 49 was copied as 59.

${\sum x=10\cdot50=500}$ and ${\sum x^2=10\,(25+2500)=25250}$ [1]

Repaired: ${\sum x=500-59+49=490}$ [½]

${\sum x^2=25250-3481+2401=24170}$ [½]

$$\bar x=\frac{490}{10}=\boxed{49}\quad[1]$$
$$\sigma=\sqrt{2417-2401}=\boxed{4}\quad[1]$$
:::

If the value is **left out** instead, subtract only, and divide by 9.

```ng-video
id: video-correct
title: SD and Variance - fixing corrections | Statistics | Grade 11 | Math | Khan Academy
youtube: https://www.youtube.com/watch?v=F6r2a1j-zL0
channel: Khan Academy India - English
note: Then invent your own question: take five numbers, compute mean and σ, copy one wrongly, and repair it from the two sums.
```

:::tip Repair the sums, not the answer
There is no rule “10 too much, so σ changes by …”. Only the sums can be repaired.
:::

```ng-explain
id: check-wrong
prompt: Twenty values have the mean 10 and σ = 2. What are ∑x and ∑x²?
lines: 2
answer: 200 and 20 · (4 + 100) = 2080.
```

**In one breath:** Back to ∑x and ∑x², repair, forward again.

## What σ tells you

*A look ahead: how σ is used*

Many things in nature pile up in the same shape: heights, blood values, errors of measurement. For such a [[bell curve|normal-distribution]] about **68 %** of the values lie within one σ of the mean and about **95 %** within two.

<figure class="fig" id="bell">
<svg viewBox="0 0 340 190" role="img" aria-label="Bell-shaped curve: about 68 percent within one standard deviation, 95 percent within two" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M76.2,136 L76.2,121.1 L80.9,117.9 L85.6,114.2 L90.3,110.1 L95,105.4 L99.7,100.3 L104.4,94.7 L109.1,88.7 L113.8,82.5 L118.4,75.9 L123.1,69.3 L127.8,62.6 L132.5,56.1 L137.2,49.9 L141.9,44.1 L146.6,38.9 L151.2,34.5 L155.9,30.8 L160.6,28.2 L165.3,26.5 L170,26 L174.7,26.5 L179.4,28.2 L184.1,30.8 L188.8,34.5 L193.4,38.9 L198.1,44.1 L202.8,49.9 L207.5,56.1 L212.2,62.6 L216.9,69.3 L221.6,75.9 L226.2,82.5 L230.9,88.7 L235.6,94.7 L240.3,100.3 L245,105.4 L249.7,110.1 L254.4,114.2 L259.1,117.9 L263.8,121.1 L263.8,136 Z" fill="#E0B400" fill-opacity="0.18" stroke="none"/><path d="M123.1,136 L123.1,69.3 L125.5,65.9 L127.8,62.6 L130.2,59.4 L132.5,56.1 L134.8,53 L137.2,49.9 L139.5,46.9 L141.9,44.1 L144.2,41.4 L146.6,38.9 L148.9,36.6 L151.2,34.5 L153.6,32.5 L155.9,30.8 L158.3,29.4 L160.6,28.2 L163,27.2 L165.3,26.5 L167.7,26.1 L170,26 L172.3,26.1 L174.7,26.5 L177,27.2 L179.4,28.2 L181.7,29.4 L184.1,30.8 L186.4,32.5 L188.8,34.5 L191.1,36.6 L193.4,38.9 L195.8,41.4 L198.1,44.1 L200.5,46.9 L202.8,49.9 L205.2,53 L207.5,56.1 L209.8,59.4 L212.2,62.6 L214.5,65.9 L216.9,69.3 L216.9,136 Z" fill="#E0B400" fill-opacity="0.3" stroke="none"/><path d="M20,135.3 L24.3,135.1 L28.6,134.8 L32.9,134.5 L37.1,134 L41.4,133.4 L45.7,132.7 L50,131.8 L54.3,130.8 L58.6,129.5 L62.9,127.9 L67.1,126.1 L71.4,123.9 L75.7,121.5 L80,118.6 L84.3,115.3 L88.6,111.7 L92.9,107.6 L97.1,103.1 L101.4,98.3 L105.7,93 L110,87.5 L114.3,81.7 L118.6,75.7 L122.9,69.7 L127.1,63.6 L131.4,57.6 L135.7,51.8 L140,46.4 L144.3,41.4 L148.6,36.9 L152.9,33.1 L157.1,30.1 L161.4,27.8 L165.7,26.5 L170,26 L174.3,26.5 L178.6,27.8 L182.9,30.1 L187.1,33.1 L191.4,36.9 L195.7,41.4 L200,46.4 L204.3,51.8 L208.6,57.6 L212.9,63.6 L217.1,69.7 L221.4,75.7 L225.7,81.7 L230,87.5 L234.3,93 L238.6,98.3 L242.9,103.1 L247.1,107.6 L251.4,111.7 L255.7,115.3 L260,118.6 L264.3,121.5 L268.6,123.9 L272.9,126.1 L277.1,127.9 L281.4,129.5 L285.7,130.8 L290,131.8 L294.3,132.7 L298.6,133.4 L302.9,134 L307.1,134.5 L311.4,134.8 L315.7,135.1 L320,135.3" class="u" stroke-width="2.4"/><path d="M14,136 L326,136"  stroke-width="1.5"/><path d="M76.2,136 L76.2,141"  stroke-width="1.5"/><text x="76.2" y="155" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">−2σ</text><path d="M123.1,136 L123.1,141"  stroke-width="1.5"/><text x="123.1" y="155" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">−σ</text><path d="M170,136 L170,141"  stroke-width="1.5"/><text x="170" y="155" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">mean</text><path d="M216.9,136 L216.9,141"  stroke-width="1.5"/><text x="216.9" y="155" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">+σ</text><path d="M263.8,136 L263.8,141"  stroke-width="1.5"/><text x="263.8" y="155" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">+2σ</text><text x="170" y="100" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">68 %</text><path d="M123.1,170 L216.9,170"  stroke-width="1.5"/><text x="170" y="185" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">two in three</text><text x="240.3" y="128" font-size="10" text-anchor="middle" fill="currentColor" stroke="none"></text><text x="275.8" y="92" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">95 %</text><path d="M265.8,96 L242.7,122"  stroke-width="1.1"/><text x="275.8" y="77" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">up to 2σ</text></svg>
<figcaption>About two in three within one σ, nineteen in twenty within two.</figcaption>
</figure>

```ng-graph
id: bell-graph
title: Move the mean, stretch σ
x: value | 40 | 120
y: share (%) | 0 | 9
curve: how the values pile up | 39.9/s*exp(-((x-m)/s)^2/2)
slider: m | mean | 60 | 100 | 1 | 74
slider: s | σ | 5 | 20 | 1 | 11
preset: the pulse | m=74, s=11
preset: a narrow group | m=74, s=5
note: The mean shifts the hill. σ makes it wide and low or narrow and high. The area stays the same: 100 %.
```

The “normal range” on a blood report is made like this: for many tests it is the stretch that holds the middle 95 % of healthy people. So about **one healthy person in twenty** lies outside it. One value outside is a reason to look again, not yet an illness.

The rule is for bells only. For line B, 5 of 8 mornings are within one σ.

```ng-explain
id: check-bell
prompt: Birth weights in a hospital follow a bell curve with mean 3.0 kg and σ = 0.4 kg. Between which weights do about 95 % of the babies lie?
lines: 2
answer: Two σ to each side: from 3.0 − 0.8 = 2.2 kg to 3.0 + 0.8 = 3.8 kg.
```

**In one breath:** In a bell, two of three within σ, nineteen of twenty within 2σ.

## 72 or 65?

*A look ahead: σ as a ruler*

<figure class="fig" id="marks">
<svg viewBox="0 0 340 150" role="img" aria-label="Physics: 72 is one standard deviation above the mean. Maths: 65 is three above" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M40,46 L312,46"  stroke-width="1.3" stroke-opacity=".7"/><text x="20" y="22" font-size="12" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">Physics</text><path d="M50,46 L50,50"  stroke-width="1.5"/><text x="50" y="63" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">24</text><path d="M90,46 L90,50"  stroke-width="1.5"/><text x="90" y="63" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">36</text><path d="M130,46 L130,50"  stroke-width="1.5"/><text x="130" y="63" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">48</text><path d="M170,46 L170,50"  stroke-width="1.5"/><text x="170" y="63" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">60</text><path d="M210,46 L210,50"  stroke-width="1.5"/><text x="210" y="63" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">72</text><path d="M250,46 L250,50"  stroke-width="1.5"/><text x="250" y="63" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">84</text><path d="M290,46 L290,50"  stroke-width="1.5"/><text x="290" y="63" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">96</text><path d="M170,37 L210,37" stroke="#E0B400" stroke-width="4"/><circle cx="210" cy="37" r="5.5" class="uf" stroke="none"/><path d="M170,31 L170,46"  stroke-width="1.6"/><text x="170" y="26" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">mean</text><text x="220" y="41" font-size="12" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">72</text><path d="M40,122 L312,122"  stroke-width="1.3" stroke-opacity=".7"/><text x="20" y="98" font-size="12" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">Maths</text><path d="M50,122 L50,126"  stroke-width="1.5"/><text x="50" y="139" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">35</text><path d="M90,122 L90,126"  stroke-width="1.5"/><text x="90" y="139" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">40</text><path d="M130,122 L130,126"  stroke-width="1.5"/><text x="130" y="139" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">45</text><path d="M170,122 L170,126"  stroke-width="1.5"/><text x="170" y="139" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">50</text><path d="M210,122 L210,126"  stroke-width="1.5"/><text x="210" y="139" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">55</text><path d="M250,122 L250,126"  stroke-width="1.5"/><text x="250" y="139" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">60</text><path d="M290,122 L290,126"  stroke-width="1.5"/><text x="290" y="139" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">65</text><path d="M170,113 L290,113" stroke="#E0B400" stroke-width="4"/><circle cx="290" cy="113" r="5.5" class="uf" stroke="none"/><path d="M170,107 L170,122"  stroke-width="1.6"/><text x="170" y="102" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">mean</text><text x="290" y="102" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">65</text></svg>
<figcaption>Gold: how far above the class mean, measured in steps of σ.</figcaption>
</figure>

Physics: class mean 60, σ = 12. You have 72, that is **1 σ** above. Maths: mean 50, σ = 5. You have 65, that is **3 σ** above. In Maths nearly everybody is behind you.

So σ is a ruler that fits every list: ${\dfrac{x-\bar x}\sigma}$ says how unusual a value is, whatever the unit.

```ng-explain
id: check-ruler
prompt: A child is 128 cm tall (mean 120, σ 5) and weighs 30 kg (mean 25, σ 4). Which is more unusual for the age?
lines: 2
answer: Height: 8/5 = 1.6 σ. Weight: 5/4 = 1.25 σ. The height.
```

**In one breath:** Distance from the mean, counted in σ.

## Which way in?

*NCERT, the whole chapter*

```ng-fill
id: way-fill
title: You see … you do …
cols: You see | Your first move
row: “about the median” | [[sort, or c.f.]]
row: a table with f | [[N = ∑f, never the number of rows]]
row: classes | [[mid-points]]
row: 16–20, 21–25 | [[close the gaps by ½]]
row: large mid-points | [[y = (x − A)/h]]
row: mean is a fraction | [[short formula with ∑x²]]
row: every value + b or × a | [[no new table: shift and stretch]]
row: wrong or missing value | [[go back to ∑x and ∑x²]]
```

```ng-mnemonic
id: mn-order
title: The five steps to σ
trick: **M**y **D**og **S**leeps **A**ll day, then **R**uns.
meaning: **M**ean, **D**eviations, **S**quares, **A**verage of the squares, **R**oot. Stop after A and you have the variance.
prompt: Which five steps lead to the standard deviation, in order?
```

```ng-explain
id: check-way
prompt: Without computing: which list has the largest σ? (a) 7, 7, 7, 7 (b) 101, 102, 103, 104 (c) 1, 1, 9, 9
lines: 2
answer: (c). In (a) σ is 0. In (b) the numbers are large but close together.
```

**In one breath:** Look at the form of the data, then choose the road.

## Six answers

*Back to the first section*

1. **Yes.** Line A has σ ≈ 1.2 minutes, line B 5 minutes.
2. **No.** The average says nothing about the deepest place.
3. The average goes up by **5**, the spread does **not** change.
4. Always **0**.
5. Nine people earn ₹20,000 and one ₹4,00,000. The median tells it better.
6. In **Maths**: 3 σ above the mean, in Physics only 1 σ.

```ng-explain
id: six-final
prompt: Compare with your guesses. Then write, without looking, the formulas for M.D. about the mean, the variance, the short formula and y = ax + b.
lines: 4
answer: Check with the boxes above. A line you missed goes on your formula sheet today.
```

**In one breath:** First the middle, then always: how far from it?
