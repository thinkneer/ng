# Ch 11 · The World of Algorithms

You add 586 and 749 without drawing 1335 dots. You find the highest common factor of two numbers without thinking about how you do it. Both are **[[algorithms|algorithm]]**: lists of steps so exact that anyone, or any machine, who follows them gets the right answer. This chapter writes such steps down, checks that they always work, and asks how much work they take. One question runs through it: **can we get the same answer with less work, and be sure it is right?**

:::tip You need from earlier
- **Place value** (Class 6): in 586 the 5 means five hundreds.
- **Factors, multiples and the HCF** (Class 6–7): the factors of 12 are 1, 2, 3, 4, 6, 12; the HCF of 12 and 18 is 6.
- **Division with remainder** (Class 6): 38 ÷ 5 = 7 remainder 3, because 38 = 5 × 7 + 3.
- **Prime numbers** (Class 6): 13 has only two factors, 1 and 13.
:::

**Where this goes next:** Class 10 Chapter 1, *Real Numbers*, starts from the division you meet here ($a=bq+r$) and from prime factorisation; computer science in Class 11 builds on the same habits.

## Where the word algorithm comes from

<aside class="discovery"><span class="discovery__kicker">Discovery · Baghdad, about 825 CE</span><b class="discovery__title">A book on Indian numerals gives us a word</b><p>Muḥammad ibn Mūsā al-Khwārizmī, a scholar at the House of Wisdom in Baghdad, wrote a book explaining the Indian place-value numerals and the Indian methods for adding, subtracting, multiplying and dividing. The Arabic original is lost, but a Latin translation made in the 12th century spread the methods across Europe. Readers called the methods after the Latin form of his name, <i>Algoritmi</i>: first "algorism", later "algorithm".</p><p class="discovery__why"><b>Why it matters here:</b> the first algorithms were exactly the column methods you learned in primary school.</p></aside>

So the word first meant *an Indian way of doing arithmetic*. Today it means any exact, step-by-step method that solves a whole family of problems: not one sum, but every sum of that kind. A recipe for tea, the steps to tie a shoelace and the route a map app plans are all algorithms of a sort; in mathematics we insist that every step is exact and that the method can be shown to be right every time.

```ng-explain
id: what-is-an-algorithm
prompt: In two lines, say what an algorithm is and why "adding 586 and 749" is a problem but "adding any two numbers" calls for an algorithm.
lines: 2
answer: An algorithm is an exact list of steps that solves every problem of one kind. One sum needs one answer; a method for every sum must work whatever numbers you are given.
```

**In one breath:** "Algorithm" comes from al-Khwārizmī's name and first meant the Indian methods of arithmetic. Now it means any exact step-by-step method that solves a whole family of problems.

## Adding digit by digit: your first algorithm

Counting dots works for 5 + 7, but nobody counts out 586 + 749. Instead you write the numbers one under the other with the units lined up, and add column by column from the right, passing a **[[carry]]** to the next column when a column reaches 10 or more.

Written as exact steps:

1. Write the numbers one below the other in base ten, **lined up from the right**.
2. Add the units digits. If the sum is 10 or more, write its units digit below and set carry = 1; otherwise write the sum and set carry = 0.
3. Move one column left. Add the two digits **and the carry**, and write and set the carry as in step 2.
4. Repeat step 3 until no digits are left.
5. If the carry is 1, write 1 at the far left.

```ng-steps
id: column-addition
title: 586 + 749, one column at a time
svg:
<svg viewBox="0 0 280 160" role="img" aria-label="586 plus 749 added column by column with carries" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M70,104 H210"/><g fill="currentColor" stroke="none" font-size="18" text-anchor="middle" font-family="monospace"><text x="126" y="62">5</text><text x="156" y="62">8</text><text x="186" y="62">6</text><text x="76" y="92">+</text><text x="126" y="92">7</text><text x="156" y="92">4</text><text x="186" y="92">9</text></g><g fill="currentColor" stroke="none" font-size="11" text-anchor="middle"><text x="96" y="152">th</text><text x="126" y="152">h</text><text x="156" y="152">t</text><text x="186" y="152">u</text></g><g data-step="1"><rect x="174" y="44" width="24" height="88" class="u" stroke-dasharray="4 3"/><g fill="currentColor" stroke="none" font-size="18" text-anchor="middle" font-family="monospace"><text x="186" y="128">5</text></g><text x="156" y="30" fill="#E0B400" stroke="none" font-size="14" text-anchor="middle">1</text><text x="240" y="70" fill="currentColor" stroke="none" font-size="11" text-anchor="middle">6 + 9 = 15</text></g><g data-step="2"><rect x="144" y="44" width="24" height="88" class="u" stroke-dasharray="4 3"/><g fill="currentColor" stroke="none" font-size="18" text-anchor="middle" font-family="monospace"><text x="156" y="128">3</text></g><text x="126" y="30" fill="#E0B400" stroke="none" font-size="14" text-anchor="middle">1</text><text x="240" y="88" fill="currentColor" stroke="none" font-size="11" text-anchor="middle">8 + 4 + 1 = 13</text></g><g data-step="3"><rect x="114" y="44" width="24" height="88" class="u" stroke-dasharray="4 3"/><g fill="currentColor" stroke="none" font-size="18" text-anchor="middle" font-family="monospace"><text x="126" y="128">3</text></g><text x="96" y="30" fill="#E0B400" stroke="none" font-size="14" text-anchor="middle">1</text><text x="240" y="106" fill="currentColor" stroke="none" font-size="11" text-anchor="middle">5 + 7 + 1 = 13</text></g><g data-step="4"><g fill="#E0B400" stroke="none" font-size="18" text-anchor="middle" font-family="monospace"><text x="96" y="128">1</text></g><text x="240" y="124" fill="currentColor" stroke="none" font-size="11" text-anchor="middle">carry 1 down</text></g></svg>
step: **Units:** 6 + 9 = 15. Write 5, carry 1 to the tens.
step: **Tens:** 8 + 4 + the carry 1 = 13. Write 3, carry 1.
step: **Hundreds:** 5 + 7 + 1 = 13. Write 3, carry 1.
step: **No digits left, carry is 1:** write it at the far left. The sum is **1335**.
```

:::tip "10 or more", not "more than 10"
A column that makes exactly 10 (4 + 6) must write 0 and carry 1. A rule that says "more than 10" would write 10 in one column and break the sum.
:::

The carry can never be more than 1: the biggest column is 9 + 9 + 1 = 19. And without step 5, 586 + 749 would come out as 335: the steps must cover the last carry too. When one number is shorter (52 341 + 678), lining up from the right puts units under units; the empty places count as 0.

```ng-fill
id: addition-steps-check
title: Follow the steps exactly
cols: Question | Answer
row: 3859 + 6274 | [[10 133]]
row: Biggest possible carry | [[1 (9 + 9 + 1 = 19)]]
row: 586 + 749 with step 5 left out | [[335: the last carry is lost]]
row: Why line up from the right? | [[so units add to units, tens to tens]]
```

**In one breath:** Column addition is an algorithm: line up from the right, add each column with the carry, carry 1 when a column reaches 10 or more, and write the last carry. The carry is never more than 1.

## Why it works, and why it is fast

Every algorithm needs a reason why it gives the right answer. Here the reason is **[[place value]]**. 586 is 5 hundreds, 8 tens and 6 units, and 749 is 7 hundreds, 4 tens and 9 units. Adding the units gives 15 units: that is 1 ten and 5 units, so the ten moves to the tens column. Adding all the tens (8 + 4 + 1 = 13 tens) makes 1 hundred and 3 tens, and so on. The carry is just a group of ten moving up to the next place. Decimals work the same way once the decimal points are lined up: tenths add to tenths.

The method is also **fast**. Counting one dot a second, 336 + 272 takes about 600 seconds, ten minutes. Adding columns at a slow, careful 15 seconds each takes 45 seconds. Each extra digit makes the counting **ten times** longer but adds only **one** more column. That is the real reason the Indian place-value methods spread: their work grows with the *number of digits*, not with the *size* of the number.

```ng-graph
id: count-vs-columns
title: Counting dots against adding columns
x: number of digits | 1 | 8
y: log10 of time in seconds | 0 | 9
curve: counting dots | log(d*6*10^(x-1))
curve: adding columns | log(c*x)
slider: d | seconds per dot | 0.5 | 3 | 0.5 | 1
slider: c | seconds per column | 5 | 30 | 5 | 15
preset: Careful adder | d=1, c=15
preset: Fast counter, slow adder | d=0.5, c=30
note: The height is the power of ten: 2 means 100 seconds, 4 means 10 000 seconds. Counting climbs one whole step for every extra digit; columns barely rise. Even the fastest counter loses from about 3 digits on.
```

```ng-explain
id: why-carry-works
prompt: In three lines, explain why "carry 1" in column addition is not a trick but follows from place value.
lines: 3
answer: Each column holds one place: units, tens, hundreds. When a column adds up to 10 or more, ten of that place make one of the next place, so one is passed left as the carry. The sum is regrouped, not changed.
```

**In one breath:** Column addition is right because it adds units to units, tens to tens and regroups each ten as one of the next place. It is fast because its work grows with the number of digits, not the size of the number.

## What makes a list of steps an algorithm

Look back at the addition steps. They show what every algorithm needs:

- **Basic steps** we already know how to do. Column addition assumes you can add two digits without counting dots.
- **Exact wording.** "Line up from the right" leaves nothing to guess; "put the numbers neatly" would not.
- **Steps that repeat.** Step 4 says "repeat step 3": one instruction used again and again, called a **[[loop]]**.
- **Steps with a condition.** "If the sum is 10 or more…" is a **[[conditional step]]**: what you do depends on what you find.
- **Names for things that change.** "Carry" is a name for a value that changes as you go, like a **[[variable]]** in algebra.

Following the steps one by one is called **[[executing|execute]]** the algorithm. A good algorithm is also **correct** (it always gives the right answer, and we can say why) and **efficient** (it does not take more work than it needs).

```ng-fill
id: parts-of-an-algorithm
title: Name the part
cols: Line from an algorithm | What kind of step?
row: Repeat step 3 until no digits are left. | [[a loop: repeat]]
row: If the sum is 10 or more, carry 1. | [[conditional]]
row: Add the two digits. | [[basic step]]
row: Set carry to 0. | [[a named value that changes]]
```

```ng-mnemonic
id: basic-exact-repeat-if
title: What every algorithm is built from
trick: **B-E-R-I-N:** Basic steps, Exact words, Repeat, If, Names.
meaning: **B**asic steps you can already do · **E**xact words · **R**epeat (loops) · **I**f (conditions) · **N**ames for changing values.
prompt: Name the five things every algorithm is built from.
```

**In one breath:** An algorithm is built from basic steps, written exactly, with loops that repeat, conditions that choose, and names for values that change. Executing it means following it step by step; a good one is correct and efficient.

## Finding all the divisors of a number

Now a problem you met as the HCF: the **[[greatest common divisor]]** (gcd) of two numbers, the largest number that divides both. Before writing a method we break the problem into smaller pieces: first find all the **[[divisor]]s** of each number, then find the largest one both lists share.

A divisor of $n$ is a **[[factor]]** of $n$, so it lies between 1 and $n$. The plainest method checks every number in turn:

1. Start with an empty list of divisors.
2. For each number $j$ from 1 to $n$: if $j$ divides $n$, add $j$ to the end of the list.

The name $j$ is the number being tested at each turn. Executing it for $n=20$:

```ng-fill
id: divisors-of-20-trace
title: Execute the divisor algorithm for 20
cols: j | Does j divide 20? | List so far
row: 1, 2 | yes, yes | 1, 2
row: 3 | [[no]] | [[1, 2]]
row: 4, 5 | [[yes, yes]] | [[1, 2, 4, 5]]
row: 6 to 9 | no | 1, 2, 4, 5
row: 10 | [[yes]] | [[1, 2, 4, 5, 10]]
row: 11 to 20 | [[only 20]] | [[1, 2, 4, 5, 10, 20]]
```

Because $j$ runs upwards, the list comes out in **increasing order** for free. The basic step assumed is "does $j$ divide $n$?" For 20 we test 20 numbers; for 20 000 we would test 20 000. The work grows with the size of the number.

**In one breath:** To find all divisors of $n$, test every $j$ from 1 to $n$ and add the ones that divide $n$ to a list. The list comes out in increasing order, but the work grows with $n$ itself.

## The gcd from its definition

Take 84 and 120. Running the divisor algorithm on both:

- divisors(84) = [1, 2, 3, 4, 6, 7, 12, 14, 21, 28, 42, 84]
- divisors(120) = [1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 24, 30, 40, 60, 120]

```ng-figure
id: common-divisors-84-120
title: Divisors of 84 and 120
svg:
<svg viewBox="0 0 340 205" role="img" aria-label="Two overlapping circles: divisors of 84 and divisors of 120; the overlap holds 1, 2, 3, 4, 6 and 12, the largest being 12" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="130" cy="112" r="82" class="u" stroke-width="2"/><circle cx="210" cy="112" r="82" stroke-width="2"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="86" y="18">divisors of 84</text><text x="254" y="18">divisors of 120</text><text x="86" y="92">7, 14</text><text x="86" y="112">21, 28</text><text x="86" y="132">42, 84</text><text x="170" y="100">1, 2, 3</text><text x="170" y="118">4, 6</text><text x="256" y="82">5, 8, 10</text><text x="256" y="102">15, 20, 24</text><text x="256" y="122">30, 40</text><text x="256" y="142">60, 120</text></g><text x="170" y="142" fill="#E0B400" stroke="none" font-size="17" font-weight="bold" text-anchor="middle">12</text></svg>
caption: The overlap holds the common divisors of 84 and 120; the largest of them, 12, is the gcd.
part: 86, 160 | Divisors of 84 only | 7, 14, 21, 28, 42, 84 do not divide 120.
part: 170, 70 | Common divisors | 1, 2, 3, 4, 6 and 12 divide both numbers.
part: 170, 166 | The gcd | 12, the largest common divisor.
part: 256, 166 | Divisors of 120 only | 5, 8, 10, 15, … do not divide 84.
```

To find the overlap without staring, build a third list, the **[[common divisor]]s**: for each divisor of 84, check whether it is in the list for 120, and if so, add it. Both lists are in increasing order, so the common list is too, and **the gcd is its last entry**. The list always holds at least 1, since 1 divides every number.

The first gcd algorithm, for any $m$ and $n$:

1. Compute divisors($m$) and divisors($n$).
2. Start an empty list of common divisors.
3. For each $x$ in divisors($m$): if $x$ is also in divisors($n$), add $x$.
4. Report the last entry of the common list as gcd($m$, $n$).

For 84 and 120 the common list is [1, 2, 3, 4, 6, 12], so **gcd(84, 120) = 12**.

```ng-fill
id: gcd-from-lists
title: gcd from the lists
cols: Numbers | Common divisors | gcd
row: 18 and 30 | [[1, 2, 3, 6]] | [[6]]
row: 45 and 60 | [[1, 3, 5, 15]] | [[15]]
row: 14 and 25 | [[1]] | [[1]]
```

**In one breath:** List the divisors of both numbers, keep the ones in both lists, and report the largest, which is the last entry because the lists are in increasing order. For 84 and 120 that is 12.

## Lists and data structures

The gcd algorithm keeps track of more than single numbers: it keeps whole **[[list]]s**, and lists in **increasing order**. Giving each list a name (divisors-of-m, common-divisors) lets a later step say exactly which one to use. A way of storing information so that an algorithm can use it well is called a **[[data structure]]**; a list is the simplest one. Keeping it in order paid off twice: the common list came out in order, and its largest entry was simply the last one.

The same lists answer other questions. Items of List 1 that are **not** in List 2 come from flipping the check: for each $x$ in List 1, if $x$ is *not* in List 2, keep it. And the **[[least common multiple]]** (lcm) has an algorithm of the same shape: list the multiples of the larger number, $n, 2n, 3n, \dots$, and stop at the first one the smaller number divides. For 6 and 10: 10 no, 20 no, **30** yes, so lcm(6, 10) = 30.

```ng-fill
id: list-questions
title: Lists at work
cols: Question | Answer
row: Divisors of 84 that do not divide 120 | [[7, 14, 21, 28, 42, 84]]
row: Divisors of 120 that do not divide 84 | [[5, 8, 10, 15, 20, 24, 30, 40, 60, 120]]
row: lcm(8, 12): first multiple of 12 that 8 divides | [[24]]
```

**In one breath:** A list with a name is the simplest data structure; keeping it in order made the gcd the last entry. Change the check and the same lists give "in one list but not the other", or the lcm.

## Making the gcd algorithm faster

The first algorithm scans 1 to 84 and then starts again and scans 1 to 120: $84+120=204$ checks. Four improvements, one at a time:

1. **One scan, two lists.** Run $j$ from 1 to the larger number once, adding $j$ to each list it divides: 120 checks.
2. **Keep only the common ones.** If $j$ divides both numbers, add it to the common list directly.
3. **Stop at the smaller number.** A common divisor cannot be bigger than the smaller number, so scan only to min(84, 120) = 84.
4. **Throw the list away.** Each time we find a bigger common divisor, the old ones are useless. Keep one named value, the **most recent common divisor**: start it at 1, and for each $k$ from 2 to the smaller number, if $k$ divides both, set it to $k$. At the end it *is* the gcd.

Better still, count **down** from the smaller number: the first $k$ that divides both is the gcd, and you can stop there. For 84 and 120 you would test 84, 83, …, down to 12.

```ng-fill
id: most-recent-trace
title: Trace "most recent common divisor" for 12 and 18
cols: k | Divides 12 and 18? | Most recent common divisor
row: start | — | 1
row: 2 | [[yes]] | [[2]]
row: 3 | [[yes]] | [[3]]
row: 4, 5 | [[no, no]] | [[3]]
row: 6 | [[yes]] | [[6]]
row: 7 to 12 | [[no]] | [[6: so gcd(12, 18) = 6]]
```

**In one breath:** Scan once, keep only common divisors, stop at the smaller number and keep just the latest common divisor: the answer stays the same, the work shrinks. Counting down lets you stop at the first common divisor.

## Correct and efficient: two questions for every algorithm

Every version so far comes straight from the definition, "the largest number dividing both", so each one is **correct**: the improvements changed how much we check, not what we compute.

Are they **efficient**? Even the best of them tests every number up to the smaller one. That is like adding by counting dots: when the smaller number grows from 3 digits to 4, the work grows ten times; from 3 digits to 5, a hundred times. For gcd(54 000, 81 000) we would make 54 000 checks. Column addition escaped this trap because its work grew with the *digits*. Can a gcd method do the same?

Thinking about **[[efficiency]]** this way, counting how the work grows with the size of the input, is what computer scientists do before they write a program.

```ng-explain
id: scan-is-slow
prompt: In two lines, explain why "check every number up to the smaller one" becomes slow for large numbers, using the example of 6-digit numbers.
lines: 2
answer: The number of checks equals the smaller number itself, so a 6-digit number needs hundreds of thousands of checks. Each extra digit multiplies the work by ten, just like counting dots.
```

**In one breath:** An algorithm must be correct (it always gives the right answer) and efficient (its work does not explode). Scanning divisors is correct but its work grows with the size of the numbers.

## Euclid's subtraction algorithm

Around 300 BCE Euclid wrote down a far smarter method in Book VII of the *Elements*; other Greek mathematicians probably knew it before him. It rests on one fact. For $m\ge n$:

$$\gcd(m,n)=\gcd(n,\ m-n)$$

**Why.** If $d$ divides $m$ and $n$, write $m=ad$ and $n=bd$; then $m-n=(a-b)d$, so $d$ divides $m-n$. Going back, if $d$ divides $n$ and $m-n$, write $n=xd$ and $m-n=yd$; then $m=(x+y)d$. So both pairs have exactly the **same common divisors**, and the same largest one. In pictures: if blocks of size $d$ tile both $m$ and $n$, they tile what is left of $m$ after $n$ is taken away.

```ng-figure
id: euclid-tiles
title: Blocks that tile m and n also tile m − n
svg:
<svg viewBox="0 0 330 124" role="img" aria-label="A bar of length m tiled by 12 blocks of size d; below it a bar of length n made of 7 blocks followed by m minus n made of 5 blocks" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M20,24 h24 v20 h-24 z M44,24 h24 v20 h-24 z M68,24 h24 v20 h-24 z M92,24 h24 v20 h-24 z M116,24 h24 v20 h-24 z M140,24 h24 v20 h-24 z M164,24 h24 v20 h-24 z M188,24 h24 v20 h-24 z M212,24 h24 v20 h-24 z M236,24 h24 v20 h-24 z M260,24 h24 v20 h-24 z M284,24 h24 v20 h-24 z" class="u"/><path d="M20,74 h24 v20 h-24 z M44,74 h24 v20 h-24 z M68,74 h24 v20 h-24 z M92,74 h24 v20 h-24 z M116,74 h24 v20 h-24 z M140,74 h24 v20 h-24 z M164,74 h24 v20 h-24 z"/><path d="M188,74 h24 v20 h-24 z M212,74 h24 v20 h-24 z M236,74 h24 v20 h-24 z M260,74 h24 v20 h-24 z M284,74 h24 v20 h-24 z" stroke="#E0B400" stroke-width="2"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="164" y="16">m</text><text x="32" y="38">d</text><text x="32" y="88">d</text><text x="104" y="112">n</text><text x="248" y="112">m − n</text></g></svg>
caption: Blocks of size d tile m. Take n away and the rest, m − n, is tiled by the same blocks.
part: 200, 34 | m | 12 blocks of size d, so d divides m.
part: 60, 84 | n | 7 blocks of size d, so d divides n.
part: 290, 84 | m − n | The 5 blocks left over: d divides m − n too.
```

```ng-derive
id: derive-gcd-subtract
title: Prove that gcd(m, n) = gcd(n, m − n)
prompt: For natural numbers $m\ge n$, prove that every common divisor of $m$ and $n$ divides $m-n$, and that every common divisor of $n$ and $m-n$ divides $m$. Conclude that $\gcd(m,n)=\gcd(n,m-n)$.
time: 6
check: Let $d$ divide $m$ and $n$: $m=ad$, $n=bd$ | 1
check: $m-n=(a-b)d$, so $d$ divides $m-n$ | 1
check: Conversely $n=xd$, $m-n=yd$ give $m=(x+y)d$ | 1
check: Same common divisors, so the same greatest one | 1
```

Euclid's steps:

1. If $m<n$, swap them.
2. If $n=0$, the answer is $m$.
3. Otherwise replace $(m, n)$ by $(n,\ m-n)$ and go back to step 1.

Why stop at $n=0$? Because $\gcd(12,12)$ is clearly 12, and one more step turns it into $\gcd(12,0)$: so $\gcd(m,0)=m$.

```ng-fill
id: euclid-subtract-trace
title: Euclid by subtraction: gcd(120, 84)
cols: Pair | What happens | Next pair
row: (120, 84) | subtract | [[(84, 36)]]
row: (84, 36) | subtract | [[(36, 48)]]
row: (36, 48) | [[swap]] | (48, 36)
row: (48, 36) | subtract | [[(36, 12)]]
row: (36, 12) | subtract, swap | [[(24, 12)]]
row: (24, 12) | subtract | [[(12, 12)]] then (12, 0): gcd = 12
```

The catch: for gcd(99, 2) it subtracts 2 again and again: (97, 2), (95, 2), …, (1, 2). That is about 50 steps, and gcd($2k+1$, 2) takes about $k$. The work still grows with the size of the number.

<aside class="side-note admin-link"><b>Watch on YouTube:</b> <a href="https://www.youtube.com/watch?v=6Y3jHHE_hbA">Euclid's Algorithm</a> · Numberphile. Euclid's method for the gcd, shown step by step. Then run it on paper for 1071 and 462 and check your answer, 21. <i>Opens YouTube in a new tab.</i></aside>

**In one breath:** gcd(m, n) = gcd(n, m − n), because both pairs have exactly the same common divisors. Euclid swaps, stops at 0, and subtracts; but a big number and a small one make him subtract very many times.

## Āryabhaṭa's division: remainders do the subtracting

Subtracting 2 from 99 until you can't is just finding the **[[remainder]]** of 99 ÷ 2, which is 1. So replace many subtractions by one division. Write $m \bmod n$ for the remainder when $m$ is divided by $n$: $17 \bmod 5=2$, $40 \bmod 8=0$. The step becomes

$$\gcd(m,n)=\gcd(n,\ m \bmod n)$$

It is right for the same reason as before: $m=qn+r$, and blocks that tile $m$ and $n$ also tile $r=m-qn$, and back again. This **[[modulo]]** form of **[[Euclid's algorithm|euclids-algorithm]]** is the "long division" method in Indian texts from at least Āryabhaṭa's *Āryabhaṭīya* (499 CE).

```ng-numerical
id: mod-remainder
title: Find a remainder
question: Find ${{q*n+r}} \bmod {{n}}$, the remainder when {{q*n+r}} is divided by {{n}}.
var: n | 7 | 15 | 1
var: q | 3 | 20 | 1
var: r | 1 | 6 | 1
answer: r
dp: 0
tol: 1
step: ${{n}}\times{{q}}={{n*q}}$, the largest multiple of {{n}} not above {{q*n+r}}
step: ${{q*n+r}}-{{n*q}}=$ **{{r}}**
```

The new steps change only step 3:

1. If $m<n$, swap them.
2. If $n=0$, the answer is $m$.
3. Otherwise replace $(m, n)$ by $(n,\ m \bmod n)$ and go back to step 1.

Now gcd(99, 2) becomes gcd(2, 1), then gcd(1, 0): answer 1 in **two** steps instead of about fifty. And gcd(120, 84) takes three: $120=1\times84+36$, $84=2\times36+12$, $36=3\times12+0$. The quotients 1, 2, 3 say how many times you subtracted in one go.

```ng-steps
id: euclid-squares-steps
title: Euclid's algorithm as cutting squares
svg:
<svg viewBox="0 0 300 210" role="img" aria-label="Cutting a 120 by 84 rectangle into one 84 square, two 36 squares and three 12 squares" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="30" y="20" width="240" height="168" stroke-width="2"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="150" y="13">120</text><text x="16" y="108">84</text><text x="285" y="181">12</text></g><g data-step="1"><path d="M198,20 V188" class="u" stroke-width="2"/><text x="114" y="108" fill="currentColor" stroke="none" font-size="13" text-anchor="middle">84 × 84</text></g><g data-step="2"><path d="M198,92 H270 M198,164 H270" class="u" stroke-width="2"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="222" y="62">36</text><text x="234" y="124">36</text></g></g><g data-step="3"><path d="M198,164 h72 v24 h-72 z M222,164 V188 M246,164 V188" stroke="#E0B400" stroke-width="2.5"/></g></svg>
step: **120 = 1 × 84 + 36:** cut one 84 × 84 square; a 36 × 84 strip is left.
step: **84 = 2 × 36 + 12:** cut two 36 × 36 squares from the strip; a 36 × 12 strip is left.
step: **36 = 3 × 12 + 0:** three 12 × 12 squares fill it exactly. The largest square tile for the whole floor is **12 × 12**: gcd(120, 84) = 12.
```

```ng-mnemonic
id: swap-stop-shrink
title: Euclid's three steps
trick: **Swap, Stop, Shrink.**
meaning: **Swap** if the first number is smaller · **Stop** when the second is 0 · **Shrink** $(m, n)$ to $(n,\ m \bmod n)$.
prompt: What are the three steps of Euclid's algorithm with remainders?
```

**In one breath:** Replace many subtractions by one division: gcd(m, n) = gcd(n, m mod n). The pairs shrink fast; gcd(120, 84) needs three divisions, like cutting a 120 × 84 floor into ever smaller squares.

## The long-division ladder

Indian mathematicians wrote the whole calculation as one ladder of divisions: each divisor moves down to become the next number divided, and each remainder becomes the next divisor. This is the **[[long division]]** layout you can use in exams.

<figure class="fig">
<svg viewBox="0 0 170 160" role="img" aria-label="The long-division ladder for 120 and 84: 84 into 120 goes once remainder 36, 36 into 84 twice remainder 12, 12 into 36 three times remainder 0" fill="none" stroke="currentColor" stroke-width="1.2"><g stroke="none" font-size="14"><text x="20" y="22" fill="currentColor" text-anchor="middle">8</text><text x="30" y="22" fill="currentColor" text-anchor="middle">4</text><text x="40" y="22" fill="currentColor" text-anchor="middle">)</text><text x="50" y="22" fill="currentColor" text-anchor="middle">1</text><text x="60" y="22" fill="currentColor" text-anchor="middle">2</text><text x="70" y="22" fill="currentColor" text-anchor="middle">0</text><text x="80" y="22" fill="currentColor" text-anchor="middle">(</text><text x="90" y="22" fill="currentColor" text-anchor="middle">1</text><text x="60" y="42" fill="currentColor" text-anchor="middle">8</text><text x="70" y="42" fill="currentColor" text-anchor="middle">4</text><text x="60" y="62" fill="currentColor" text-anchor="middle">3</text><text x="70" y="62" fill="currentColor" text-anchor="middle">6</text><text x="80" y="62" fill="currentColor" text-anchor="middle">)</text><text x="90" y="62" fill="currentColor" text-anchor="middle">8</text><text x="100" y="62" fill="currentColor" text-anchor="middle">4</text><text x="110" y="62" fill="currentColor" text-anchor="middle">(</text><text x="120" y="62" fill="currentColor" text-anchor="middle">2</text><text x="90" y="82" fill="currentColor" text-anchor="middle">7</text><text x="100" y="82" fill="currentColor" text-anchor="middle">2</text><text x="90" y="102" fill="#E0B400" text-anchor="middle">1</text><text x="100" y="102" fill="#E0B400" text-anchor="middle">2</text><text x="110" y="102" fill="#E0B400" text-anchor="middle">)</text><text x="120" y="102" fill="#E0B400" text-anchor="middle">3</text><text x="130" y="102" fill="#E0B400" text-anchor="middle">6</text><text x="140" y="102" fill="#E0B400" text-anchor="middle">(</text><text x="150" y="102" fill="#E0B400" text-anchor="middle">3</text><text x="120" y="122" fill="currentColor" text-anchor="middle">3</text><text x="130" y="122" fill="currentColor" text-anchor="middle">6</text><text x="130" y="142" fill="currentColor" text-anchor="middle">0</text></g><path d="M55,47 H75 M85,87 H105 M115,127 H135"/></svg>
<figcaption>gcd(120, 84): 84 into 120 once leaves 36; 36 into 84 twice leaves 12; 12 into 36 three times leaves 0. The last divisor, 12, is the gcd.</figcaption>
</figure>

```ng-figure
id: euclid-squares
title: Squares cut from a 120 × 84 floor
svg:
<svg viewBox="0 0 300 210" role="img" aria-label="A 120 by 84 rectangle cut into one 84 square, two 36 squares and three 12 squares" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="30" y="20" width="240" height="168" stroke-width="2"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="150" y="13">120</text><text x="16" y="108">84</text><text x="285" y="181">12</text></g><path d="M198,20 V188" class="u" stroke-width="2"/><text x="114" y="108" fill="currentColor" stroke="none" font-size="13" text-anchor="middle">84 × 84</text><path d="M198,92 H270 M198,164 H270" class="u" stroke-width="2"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="222" y="62">36</text><text x="234" y="124">36</text></g><path d="M198,164 h72 v24 h-72 z M222,164 V188 M246,164 V188" stroke="#E0B400" stroke-width="2.5"/></svg>
caption: One 84 square, two 36 squares and three 12 squares fill the 120 × 84 rectangle: gcd(120, 84) = 12.
part: 114, 150 | One 84 × 84 square | 120 = 1 × 84 + 36.
part: 252, 74 | Two 36 × 36 squares | 84 = 2 × 36 + 12.
part: 234, 176 | Three 12 × 12 squares | 36 = 3 × 12 + 0: the last square size is the gcd.
```

```ng-draw
id: draw-euclid-squares
title: Draw Euclid's squares for 120 and 84
svg: ref: notes#euclid-squares
time: 4
```

:::skeleton gcd by Euclid's division (3 marks)
Larger number first [½] → each line $m=qn+r$, with the divisor moving to the left and the remainder becoming the divisor [1½] → stop at remainder 0 [½] → **gcd = the last non-zero remainder** (the last divisor) [½].
:::

A bigger example: gcd(3059, 2147). $3059=1\times2147+912$, $2147=2\times912+323$, $912=2\times323+266$, $323=1\times266+57$, $266=4\times57+38$, $57=1\times38+19$, $38=2\times19+0$. So **gcd = 19**, in seven divisions; scanning divisors would have taken 2147 checks.

```ng-mnemonic
id: divisor-moves-left
title: Moving down the ladder
trick: **"The divisor becomes the dividend; the remainder becomes the divisor."**
meaning: Each new line divides the old divisor by the old remainder, until a remainder is 0.
prompt: In the long-division ladder, what becomes the next dividend and what the next divisor?
```

```ng-numerical
id: gcd-ladder
title: gcd by the ladder
question: Use Euclid's division method to find gcd({{15*g}}, {{8*g}}).
var: g | 2 | 12 | 1
answer: g
dp: 0
tol: 1
step: ${{15*g}}=1\times{{8*g}}+{{7*g}}$
step: ${{8*g}}=1\times{{7*g}}+{{g}}$
step: ${{7*g}}=7\times{{g}}+0$, so the gcd is **{{g}}**
```

**In one breath:** Write Euclid's division as a ladder: divide, move the divisor down as the new dividend, the remainder as the new divisor, and stop at 0. The last divisor is the gcd.

## Algorithms at work: lcm and primes

Once the gcd is fast, other answers come cheaply. Since $\gcd(m,n)\times\operatorname{lcm}(m,n)=m\times n$,

$$\operatorname{lcm}(m,n)=\frac{m\times n}{\gcd(m,n)}$$

For 84 and 120: $\dfrac{84\times120}{12}=840$. Two tablets taken every 6 hours and every 8 hours fall at the same time again after lcm(6, 8) = 24 hours.

```ng-numerical
id: lcm-from-gcd
title: lcm from the gcd
question: gcd({{4*g}}, {{6*g}}) is {{2*g}}. Find lcm({{4*g}}, {{6*g}}).
var: g | 2 | 9 | 1
answer: 12*g
dp: 0
tol: 1
step: $\text{lcm}=\dfrac{ {{4*g}}\times{{6*g}} }{ {{2*g}} }$
step: $=\dfrac{ {{24*g*g}} }{ {{2*g}} }=$ **{{12*g}}**
```

A **[[prime number]]** has exactly two divisors, 1 and itself. So an algorithm prime($n$) can reuse divisors($n$): compute the list, and report "prime" if it has exactly two entries. For 91 the list is [1, 7, 13, 91]: four entries, not prime. Notice that 1 is not prime: its list [1] has one entry.

```ng-fill
id: prime-test
title: Run prime(n)
cols: n | divisors(n) | Prime?
row: 29 | [[1, 29]] | [[yes]]
row: 51 | [[1, 3, 17, 51]] | [[no]]
row: 1 | [[1]] | [[no: one divisor only]]
```

**In one breath:** lcm(m, n) = m × n ÷ gcd(m, n), so a fast gcd gives a fast lcm. A number is prime exactly when its list of divisors has two entries.

## Going further (enrichment, not assessed)

**Divisors come in pairs.** $18=1\times18=2\times9=3\times6$. Every divisor below $\sqrt{n}$ has a partner above it, so checking up to $\sqrt{n}$ finds them all: for 10 000, only 100 checks instead of 10 000.

**Prime divisors and prime factorisation.** primedivisors($n$) can run prime() on every entry of divisors($n$). A **[[prime factorisation]]** like $180=2^2\times3^2\times5$ can be stored as pairs (2, 2), (3, 2), (5, 1); comparing two such lists gives the gcd (smaller powers) and lcm (larger powers), as Class 10 will show.

**How fast is Euclid?** The number of division steps grows with the number of digits, not the size: never more than about five steps for each digit of the smaller number (Gabriel Lamé, 1844). The slowest pairs are neighbours in 1, 1, 2, 3, 5, 8, 13, …, the sequence from Chapter 8. The Sheets page has the story.

```ng-explain
id: pairs-to-root
prompt: In two lines, explain why checking up to √n is enough to find every divisor of n.
lines: 2
answer: If d divides n, so does n ÷ d, and one of the two is at most √n. So every pair is found from its smaller member.
```

**In one breath:** Divisors pair up, so testing up to √n is enough. Prime factorisations stored as lists give the gcd and lcm, and Euclid's steps grow only with the digits.
