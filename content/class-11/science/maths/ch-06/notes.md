# Ch 6 · Permutations and Combinations

This chapter counts things without listing them. Two questions do almost all the work: **how many choices at each step, and does the order matter?**

*Read beside the book:* [NCERT Mathematics Class 11, Chapter 6](https://ncert.nic.in/textbook.php?kemh1=6-14). The italic line under a heading names the place there. In the drawings gold marks **what is being counted or decided**.

:::tip You need from earlier
- **Tree diagrams** for coins and dice (Class 9, Probability).
- **Sets and subsets**: a set does not care about order (Ch 1).
- **Ordered pairs** (a, b) and the size p × q of A × B (Ch 2).
- **Cancelling** in long fractions and solving a quadratic equation.
:::

## Six questions to settle

*NCERT 6.1*

<figure class="fig" id="six">
<svg viewBox="0 0 340 206" role="img" aria-label="Six small pictures: a lock, ten guests, two codes, the word BANANA, a pack of cards, three or seven out of ten" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="6" width="106" height="94" rx="8" stroke-opacity="0.35"/><text x="17" y="22" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><rect x="118" y="6" width="106" height="94" rx="8" stroke-opacity="0.35"/><text x="129" y="22" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">2</text><rect x="230" y="6" width="106" height="94" rx="8" stroke-opacity="0.35"/><text x="241" y="22" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><rect x="6" y="108" width="106" height="94" rx="8" stroke-opacity="0.35"/><text x="17" y="124" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">4</text><rect x="118" y="108" width="106" height="94" rx="8" stroke-opacity="0.35"/><text x="129" y="124" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">5</text><rect x="230" y="108" width="106" height="94" rx="8" stroke-opacity="0.35"/><text x="241" y="124" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">6</text><rect x="29" y="30" width="18" height="24" rx="3" class="uf" fill-opacity="0.22"/><text x="38" y="47" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">?</text><rect x="50" y="30" width="18" height="24" rx="3" class="uf" fill-opacity="0.22"/><text x="59" y="47" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">?</text><rect x="71" y="30" width="18" height="24" rx="3" class="uf" fill-opacity="0.22"/><text x="80" y="47" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">?</text><text x="59" y="74" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">digits all different</text><text x="59" y="90" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">how many codes?</text><circle cx="197" cy="46" r="4" class="uf" stroke="none"/><circle cx="192.034" cy="58.9313" r="4" class="uf" stroke="none"/><circle cx="179.034" cy="66.9232" r="4" class="uf" stroke="none"/><circle cx="162.966" cy="66.9232" r="4" class="uf" stroke="none"/><circle cx="149.966" cy="58.9313" r="4" class="uf" stroke="none"/><circle cx="145" cy="46" r="4" class="uf" stroke="none"/><circle cx="149.966" cy="33.0687" r="4" class="uf" stroke="none"/><circle cx="162.966" cy="25.0768" r="4" class="uf" stroke="none"/><circle cx="179.034" cy="25.0768" r="4" class="uf" stroke="none"/><circle cx="192.034" cy="33.0687" r="4" class="uf" stroke="none"/><text x="171" y="86" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">10 guests, all greet</text><text x="283" y="42" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3 · 1 · 4</text><text x="283" y="64" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">4 · 1 · 3</text><text x="283" y="88" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">same code?</text><text x="59" y="150" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">BANANA</text><text x="59" y="172" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">how many orders</text><text x="59" y="187" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">of its letters?</text><rect x="150" y="122" width="18" height="28" rx="3" style="fill:var(--bg, #fff)"/><rect x="157" y="124" width="18" height="28" rx="3" style="fill:var(--bg, #fff)"/><rect x="164" y="126" width="18" height="28" rx="3" style="fill:var(--bg, #fff)"/><rect x="171" y="128" width="18" height="28" rx="3" style="fill:var(--bg, #fff)"/><rect x="178" y="130" width="18" height="28" rx="3" style="fill:var(--bg, #fff)"/><text x="171" y="178" font-size="10.5" text-anchor="middle" fill="currentColor" stroke="none">52 cards, shuffled</text><text x="171" y="193" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">seen before?</text><text x="283" y="142" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">pick 3 of 10</text><text x="283" y="160" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">or</text><text x="283" y="177" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">pick 7 of 10</text><text x="283" y="194" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">more ways?</text></svg>
<figcaption>Six small questions. Guess first.</figcaption>
</figure>

1. A suitcase lock has 3 wheels with the digits 0 to 9. You know only that the three digits are different. How many codes must you try at worst?
2. Ten guests meet. Everyone shakes hands once with everyone else. How many handshakes?
3. People call it a *combination lock*. Is that the right word?
4. In how many orders can you write the letters of BANANA?
5. You shuffle a pack of 52 cards well. Has anyone ever held this order before?
6. Pick 3 out of 10 people, or pick 7 out of 10. Which can be done in more ways?

```ng-explain
id: six-guess
prompt: On paper, write 1 to 6 with a guess for each. Leave a line free under every guess.
lines: 3
answer: Keep the page. The last section returns to all six.
```

**In one breath:** Counting means finding the number without writing the list.

## Step after step: multiply

*NCERT 6.2, Fig 6.1, 6.2*

A stall sells 3 dosas and 2 drinks. How many different meals of one dosa and one drink are there? Draw every decision as a fork, in a [[tree diagram|tree-diagram]].

```ng-figure
id: tree
title: Every path is one meal
svg:
<svg viewBox="0 0 340 212" role="img" aria-label="Tree with three branches for the dosas and two branches at the end of each for tea or coffee" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M28,96L124,36" class="u" stroke-width="2"/><path d="M124,36L226,21" /><circle cx="226" cy="21" r="5.5" fill="#E0B400" stroke="none"/><text x="262" y="25" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none">tea</text><path d="M124,36L226,51" /><circle cx="226" cy="51" r="5.5" fill="#E0B400" stroke="none"/><text x="262" y="55" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none">coffee</text><circle cx="124" cy="36" r="4" fill="currentColor"/><text x="120" y="24" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">plain</text><path d="M28,96L124,96" class="u" stroke-width="2"/><path d="M124,96L226,81" /><circle cx="226" cy="81" r="5.5" fill="#E0B400" stroke="none"/><text x="262" y="85" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none">tea</text><path d="M124,96L226,111" /><circle cx="226" cy="111" r="5.5" fill="#E0B400" stroke="none"/><text x="262" y="115" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none">coffee</text><circle cx="124" cy="96" r="4" fill="currentColor"/><text x="120" y="84" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">masala</text><path d="M28,96L124,156" class="u" stroke-width="2"/><path d="M124,156L226,141" /><circle cx="226" cy="141" r="5.5" fill="#E0B400" stroke="none"/><text x="262" y="145" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none">tea</text><path d="M124,156L226,171" /><circle cx="226" cy="171" r="5.5" fill="#E0B400" stroke="none"/><text x="262" y="175" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none">coffee</text><circle cx="124" cy="156" r="4" fill="currentColor"/><text x="120" y="176" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">rava</text><circle cx="28" cy="96" r="5" fill="currentColor"/><text x="124" y="204" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">3 dosas</text><text x="178" y="204" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">×</text><text x="226" y="204" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">2 drinks</text><text x="262" y="204" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">=</text><text x="292" y="204" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">6 ends</text></svg>
caption: Three forks, then two at the end of each. Six ends.
part: 28, 96 | Start | Nothing is decided yet.
part: 76, 66 | First choice | 3 branches, one for each dosa.
part: 175, 148 | Second choice | 2 branches at the end of every first branch.
part: 226, 81 | One end | One path from start to end = one meal, here masala with tea.
```

Behind each of the 3 dosas stand the same 2 drinks. So there are ${3\times2=6}$ meals.

:::formula Multiplication principle
First step in ${m}$ ways, then the next in ${n}$ ways: together ${m\times n}$ ways
:::

This is the [[fundamental principle of counting|multiplication-principle]]. It goes on for as many steps as you like. One condition: the *number* of choices in a step must not depend on what was chosen before.

```ng-draw
id: draw-tree
title: Draw a counting tree
svg: ref: notes#tree
time: 4
```

```ng-explain
id: check-tree
prompt: You have 2 bags, 3 lunch boxes and 4 bottles and take one of each. How many ways? How many ends would the tree have?
lines: 2
answer: 2 × 3 × 4 = 24 ways, so the tree has 24 ends. Nobody wants to draw it: that is why we multiply.
```

**In one breath:** One step after the other: multiply the numbers of choices.

## Boxes instead of trees

*NCERT Examples 1, 2*

Five friends A, B, C, D and E run a race. In how many ways can gold, silver and bronze be given? They will stay with us for the whole chapter.

<figure class="fig" id="podium">
<svg viewBox="0 0 340 104" role="img" aria-label="Three boxes with 5, 4 and 3 choices, product 60" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="58" y="30" width="56" height="44" rx="5" class="uf" fill-opacity="0.22"/><text x="86" y="58" font-size="20" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">5</text><text x="124" y="57" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">×</text><rect x="134" y="30" width="56" height="44" rx="5" class="uf" fill-opacity="0.22"/><text x="162" y="58" font-size="20" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">4</text><text x="200" y="57" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">×</text><rect x="210" y="30" width="56" height="44" rx="5" class="uf" fill-opacity="0.22"/><text x="238" y="58" font-size="20" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><text x="292" y="58" font-size="18" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">= 60</text><text x="86" y="20" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">gold</text><text x="162" y="20" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">silver</text><text x="238" y="20" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">bronze</text><text x="86" y="94" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">anyone</text><text x="162" y="94" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">one is gone</text><text x="238" y="94" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">two are gone</text></svg>
<figcaption>Three boxes for three medals. Write the number of choices into each.</figcaption>
</figure>

Draw one box for each place. Write into it how many choices are left. Anyone can win gold: 5. The winner is gone, so 4 for silver, then 3 for bronze. That gives ${5\times4\times3=60}.$

```ng-numerical
id: num-boxes
title: Fill three boxes
question: {{n}} runners race for gold, silver and bronze. In how many ways can the three medals be given?
var: n | 6 | 12 | 1
answer: n*(n-1)*(n-2)
unit: ways
dp: 0
tol: 0.1
step: Three boxes: **{{n}}** choices, then {{n-1}}, then {{n-2}}.
step: Multiply: **{{n*(n-1)*(n-2):0}}** ways.
```

**In one breath:** One box for each place, one number of choices in each box.

## May it repeat?

*NCERT Note after Example 1 · Exercise 6.1, Q 1, 3, 5*

Three-digit numbers from the digits 1 to 5. The answer depends on one word in the question.

<figure class="fig" id="rep">
<svg viewBox="0 0 340 120" role="img" aria-label="Boxes 5 5 5 give 125, boxes 5 4 3 give 60" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="8" y="38" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none">may repeat</text><rect x="108" y="16" width="44" height="36" rx="5" class="uf" fill-opacity="0.22"/><text x="130" y="40" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">5</text><text x="160" y="39" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">×</text><rect x="168" y="16" width="44" height="36" rx="5" class="uf" fill-opacity="0.22"/><text x="190" y="40" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">5</text><text x="220" y="39" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">×</text><rect x="228" y="16" width="44" height="36" rx="5" class="uf" fill-opacity="0.22"/><text x="250" y="40" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">5</text><text x="300" y="40" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">= 125</text><text x="8" y="94" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none">all different</text><rect x="108" y="72" width="44" height="36" rx="5" class="uf" fill-opacity="0.22"/><text x="130" y="96" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">5</text><text x="160" y="95" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">×</text><rect x="168" y="72" width="44" height="36" rx="5" class="uf" fill-opacity="0.22"/><text x="190" y="96" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">4</text><text x="220" y="95" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">×</text><rect x="228" y="72" width="44" height="36" rx="5" class="uf" fill-opacity="0.22"/><text x="250" y="96" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><text x="300" y="96" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">= 60</text></svg>
<figcaption>The same three boxes. Only the word “different” makes the numbers fall.</figcaption>
</figure>

If a digit may come again, no box loses a choice. If all digits must differ, each box has one choice less than the one before.

Look for the signal words: *no digit is repeated*, *each letter used once*, *distinct* mean falling numbers. Tossing a coin three times is the other kind: ${2\times2\times2=8}$ results.

```ng-fill
id: rep-fill
title: Do the numbers fall?
cols: Situation | Boxes
row: 4-digit PIN, any digits | [[10 · 10 · 10 · 10]]
row: 4-digit PIN, all different | [[10 · 9 · 8 · 7]]
row: a die thrown 3 times | [[6 · 6 · 6]]
row: 5 people on 5 chairs | [[5 · 4 · 3 · 2 · 1]]
row: 6 true-or-false questions | [[2 · 2 · 2 · 2 · 2 · 2]]
```

**In one breath:** Repeating allowed: same number in each box. Not allowed: one less each time.

## The strictest box first

*NCERT Example 3 · Exercise 6.1, Q 2, 4 · Exercise 6.3, Q 3, 4*

How many **even** three-digit numbers have different digits from 1, 2, 3, 4, 5?

<figure class="fig" id="strict">
<svg viewBox="0 0 340 108" role="img" aria-label="Three boxes, the units box with 2 choices is filled first" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="60" y="34" width="56" height="44" rx="5" class="uf" fill-opacity="0.22"/><text x="88" y="62" font-size="20" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">4</text><text x="126" y="61" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">×</text><rect x="136" y="34" width="56" height="44" rx="5" class="uf" fill-opacity="0.22"/><text x="164" y="62" font-size="20" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><text x="202" y="61" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">×</text><rect x="212" y="34" width="56" height="44" rx="5" fill="#E0B400" fill-opacity="0.55"/><text x="240" y="62" font-size="20" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">2</text><text x="292" y="62" font-size="18" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">= 24</text><text x="88" y="24" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">hundreds</text><text x="164" y="24" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">tens</text><text x="240" y="24" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">units</text><text x="88" y="98" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">second</text><text x="164" y="98" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">third</text><text x="240" y="98" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">first: 2 or 4</text></svg>
<figcaption>Even number: the units box has a rule, so it is filled first.</figcaption>
</figure>

An even number ends in an even digit, here 2 or 4. Fill that box first: 2 choices. One digit is used up, so 4 choices are left for the hundreds and 3 for the tens: ${2\times4\times3=24}.$

Start on the left, and the last box has 2 choices or only 1, depending on what is used already. The multiplication principle does not allow that.

```ng-explain
id: check-strict
prompt: How many 4-digit numbers with different digits from 1 to 6 are odd? And how many are multiples of 5?
lines: 3
answer: Odd: last box 3 choices (1, 3, 5), then 5 · 4 · 3, so 180. Multiples of 5: last box 1 choice (5), then 5 · 4 · 3, so 60.
```

**In one breath:** The box with a rule is filled first.

## Either or: add

*NCERT Example 4*

You have 4 flags of different colours. A signal is 2 **or** 3 flags, one below the other. How many signals?

<figure class="fig" id="andor">
<svg viewBox="0 0 340 206" role="img" aria-label="Two roads in a row multiply, two roads side by side add" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="8" y="24" font-size="15" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">and</text><path d="M60,46L300,46" class="u" stroke-width="2"/><circle cx="60" cy="46" r="5" fill="currentColor"/><circle cx="180" cy="46" r="5" fill="currentColor"/><circle cx="300" cy="46" r="5" fill="currentColor"/><text x="120" y="36" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">4 ways</text><text x="240" y="36" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">3 ways</text><text x="180" y="74" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">one after the other: 4 × 3 = 12</text><text x="8" y="112" font-size="15" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">or</text><path d="M60,140C110,104 250,104 300,140" class="u" stroke-width="2"/><path d="M60,140C110,176 250,176 300,140" class="u" stroke-width="2"/><circle cx="60" cy="140" r="5" fill="currentColor"/><circle cx="300" cy="140" r="5" fill="currentColor"/><text x="180" y="104" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">2 flags: 12 signals</text><text x="180" y="158" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">3 flags: 24 signals</text><text x="180" y="196" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">one road or the other: 12 + 24 = 36</text></svg>
<figcaption>“And” puts roads behind each other, “or” beside each other.</figcaption>
</figure>

A signal with two flags is never a signal with three. The two groups are [[disjoint sets|disjoint-sets]]: they have nothing in common, so their numbers are added: ${4\times3+4\times3\times2=36}.$

:::formula Addition principle
Either in ${m}$ ways or in ${n}$ *other* ways: together ${m+n}$ ways
:::

```ng-mnemonic
id: mn-andor
title: Multiply or add?
trick: **A**nd then → times. **O**r else → plus.
meaning: Read your plan aloud. “I choose a dosa **and then** a drink”: multiply. “It has 2 flags **or else** 3”: add.
prompt: When do you multiply and when do you add?
```

```ng-explain
id: check-andor
prompt: At least 2 of the 4 flags are used. How many signals are there now?
lines: 2
answer: 2, 3 or 4 flags: 12 + 24 + 24 = 60.
```

**In one breath:** “And then” multiplies, “or else” adds.

## The troublesome zero

*NCERT Example 11 · Exercise 6.3, Q 2*

A number must not begin with 0. So with the digits 0, 1, 2, 3, 4, 5 the first box has a rule. How many four-digit **even** numbers with different digits are there? Now two boxes have a rule, and they get in each other's way. So split into cases.

```ng-steps
id: even-steps
title: Two cases for the last digit
svg:
<svg viewBox="0 0 340 176" role="img" aria-label="Four boxes for a four-digit even number, then two cases" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><g data-step="1"><text x="117" y="16" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">1st</text><text x="161" y="16" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">2nd</text><text x="205" y="16" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">3rd</text><text x="249" y="16" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">last</text><rect x="100" y="26" width="34" height="32" rx="5" stroke-opacity="0.4"/><rect x="144" y="26" width="34" height="32" rx="5" stroke-opacity="0.4"/><rect x="188" y="26" width="34" height="32" rx="5" stroke-opacity="0.4"/><rect x="232" y="26" width="34" height="32" rx="5" stroke-opacity="0.4"/></g><g data-step="2"><text x="6" y="48" font-size="12" text-anchor="start" fill="currentColor" stroke="none">last is 0</text><rect x="232" y="26" width="34" height="32" rx="5" fill="#E0B400" fill-opacity="0.55"/><text x="249" y="48" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">0</text></g><g data-step="3"><text x="117" y="48" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">5</text><text x="161" y="48" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">4</text><text x="205" y="48" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><text x="286" y="48" font-size="15" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">60</text></g><g data-step="4"><text x="6" y="104" font-size="12" text-anchor="start" fill="currentColor" stroke="none">last 2 or 4</text><rect x="100" y="82" width="34" height="32" rx="5" class="uf" fill-opacity="0.22"/><text x="117" y="104" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">4</text><rect x="144" y="82" width="34" height="32" rx="5" class="uf" fill-opacity="0.22"/><text x="161" y="104" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">4</text><rect x="188" y="82" width="34" height="32" rx="5" class="uf" fill-opacity="0.22"/><text x="205" y="104" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><rect x="232" y="82" width="34" height="32" rx="5" fill="#E0B400" fill-opacity="0.55"/><text x="249" y="104" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">2</text><text x="286" y="104" font-size="15" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">96</text></g><g data-step="5"><text x="170" y="156" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">60 + 96 = 156</text></g></svg>
step: Four boxes. The first may not be 0, the last must be 0, 2 or 4.
step: **Case 1: the last digit is 0.** Then the first box has no trouble any more.
step: The first box has 5 choices, then 4, then 3: **60 numbers**.
step: **Case 2: the last digit is 2 or 4**, 2 choices. The first box: not 0 and not that digit, so 4. Then 4 and 3: **96 numbers**.
step: A number belongs to exactly one case, so **add**: 156.
```

Or count everything and take away what starts with 0. Three-digit numbers from 0 to 5, all different: ${6\times5\times4-5\times4=100}.$

```ng-explain
id: check-zero
prompt: Get the 100 with boxes, starting with the hundreds box.
lines: 2
answer: Hundreds: 5 choices (not 0). Tens: 5 choices (0 is allowed now, one digit is used). Units: 4. Product 5 · 5 · 4 = 100.
```

**In one breath:** Zero may not lead. Two rules in conflict call for cases.

## When order counts: permutation

*NCERT 6.3, Definition 1*

Four friends A, B, C, D elect a captain and a vice-captain.

<figure class="fig" id="grid">
<svg viewBox="0 0 340 196" role="img" aria-label="Grid of four by four without the diagonal: twelve ordered pairs" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="114" y="34" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">A</text><text x="84" y="65" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">A</text><rect x="96" y="42" width="36" height="36" rx="0" stroke-opacity="0.4"/><path d="M100,74L128,46" stroke-opacity="0.4"/><rect x="132" y="42" width="36" height="36" rx="0" fill="#E0B400" fill-opacity="0.55"/><text x="150" y="65" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">AB</text><rect x="168" y="42" width="36" height="36" rx="0" fill="#E0B400" fill-opacity="0.55"/><text x="186" y="65" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">AC</text><rect x="204" y="42" width="36" height="36" rx="0" fill="#E0B400" fill-opacity="0.55"/><text x="222" y="65" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">AD</text><text x="150" y="34" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">B</text><text x="84" y="101" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">B</text><rect x="96" y="78" width="36" height="36" rx="0" fill="#E0B400" fill-opacity="0.55"/><text x="114" y="101" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">BA</text><rect x="132" y="78" width="36" height="36" rx="0" stroke-opacity="0.4"/><path d="M136,110L164,82" stroke-opacity="0.4"/><rect x="168" y="78" width="36" height="36" rx="0" fill="#E0B400" fill-opacity="0.55"/><text x="186" y="101" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">BC</text><rect x="204" y="78" width="36" height="36" rx="0" fill="#E0B400" fill-opacity="0.55"/><text x="222" y="101" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">BD</text><text x="186" y="34" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">C</text><text x="84" y="137" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">C</text><rect x="96" y="114" width="36" height="36" rx="0" fill="#E0B400" fill-opacity="0.55"/><text x="114" y="137" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">CA</text><rect x="132" y="114" width="36" height="36" rx="0" fill="#E0B400" fill-opacity="0.55"/><text x="150" y="137" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">CB</text><rect x="168" y="114" width="36" height="36" rx="0" stroke-opacity="0.4"/><path d="M172,146L200,118" stroke-opacity="0.4"/><rect x="204" y="114" width="36" height="36" rx="0" fill="#E0B400" fill-opacity="0.55"/><text x="222" y="137" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">CD</text><text x="222" y="34" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">D</text><text x="84" y="173" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">D</text><rect x="96" y="150" width="36" height="36" rx="0" fill="#E0B400" fill-opacity="0.55"/><text x="114" y="173" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">DA</text><rect x="132" y="150" width="36" height="36" rx="0" fill="#E0B400" fill-opacity="0.55"/><text x="150" y="173" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">DB</text><rect x="168" y="150" width="36" height="36" rx="0" fill="#E0B400" fill-opacity="0.55"/><text x="186" y="173" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">DC</text><rect x="204" y="150" width="36" height="36" rx="0" stroke-opacity="0.4"/><path d="M208,182L236,154" stroke-opacity="0.4"/><text x="168" y="16" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">vice-captain</text><text x="10" y="118" font-size="12" text-anchor="start" fill="currentColor" stroke="none">captain</text><text x="294" y="110" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">4 × 3</text><text x="294" y="132" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">= 12</text></svg>
<figcaption>Every gold cell is one arrangement. AB and BA are two cells.</figcaption>
</figure>

AB means A is captain. BA is a different result. When a different order is a different result, we speak of a [[permutation]]: an **arrangement** of some or all of the things in a definite order.

The gold cells are the [[ordered pairs|ordered-pair]] with two different entries. Their number is ${4\times3=12}.$

```ng-fill
id: perm-fill
title: Does order count?
cols: Situation | Order?
row: gold, silver, bronze | [[yes]]
row: a three-letter code | [[yes]]
row: president and secretary | [[yes, two different jobs]]
row: two people for a table | [[no]]
row: 3 toppings on a pizza | [[no]]
row: seats in a row | [[yes]]
```

**In one breath:** Permutation = arrangement; a new order is a new result.

## Factorial: a short sign for a long product

*NCERT 6.3.2, Example 5*

All five friends stand in a row for a photo: ${5\times4\times3\times2\times1=120}$ ways. Such products have a sign, the [[factorial]].

:::formula Factorial
$$n!=n(n-1)(n-2)\cdots2\cdot1$$
Read “n factorial”. Always ${n!=n\cdot(n-1)!}$
:::

3! = 6, 4! = 24, 5! = 120, 6! = 720, 7! = 5040.

It grows fast: 10! is over 36 lakh, and 52!, the orders of a pack of cards, has 68 digits.

```ng-video
id: video-fact
title: Factorial and counting seat arrangements | Grade 11 | Math | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=32_F-sUxzpc
channel: Khan Academy India - English
note: Then draw 6 boxes for 6 chairs and write 6! as a product without looking.
```

```ng-explain
id: check-fact
prompt: Six books stand on a shelf. In how many orders? You add a seventh. By which factor does the number grow?
lines: 2
answer: 6! = 720. With seven books 7! = 7 · 6! = 5040, so it grows by the factor 7.
```

**In one breath:** n! counts the orders of n different things in a row.

## Calculate without large numbers

*NCERT Examples 5–8 · Exercise 6.2*

Never multiply out first. Open the **larger** factorial until the smaller one appears, then cancel.

$$\frac{9!}{7!}=\frac{9\cdot8\cdot7!}{7!}=72$$

:::skeleton An equation with factorials (2 marks)
Find ${x}$ if ${\dfrac1{6!}+\dfrac1{7!}=\dfrac x{8!}}$

Times ${8!}$ on both sides [1]

$$\begin{aligned}x&=\frac{8!}{6!}+\frac{8!}{7!}\\&=8\cdot7+8\end{aligned}$$

$$\boxed{x=64}\quad[1]$$
:::

:::tip Factorials do not add
${3!+4!=6+24=30}{,}$ but ${7!=5040}.$ In the same way ${(2n)!}$ is not ${2\cdot n!}{,}$ and ${\frac{8!}{4!}}$ is not ${2!}.$
:::

```ng-numerical
id: num-fact
title: Cancel first
question: Work out {{n}}! ÷ ({{n-2}}! × 2!).
var: n | 6 | 30 | 1
answer: n*(n-1)/2
unit:
dp: 0
tol: 0.1
step: Open the top: {{n}}! = {{n}} · {{n-1}} · {{n-2}}!
step: The factor {{n-2}}! cancels. What stays: {{n}} · {{n-1}} ÷ 2 = **{{n*(n-1)/2:0}}**.
```

**In one breath:** Open the larger factorial down to the smaller one and cancel.

## The formula for arrangements

*NCERT Theorem 1, 6.3.1, 6.3.3*

How many arrangements of ${r}$ things out of ${n}$ different ones, none repeated? Draw ${r}$ boxes: ${n}{,}$ then ${n-1}{,}$ then ${n-2}{,}$ … The last box is number ${r}.$ Before it ${r-1}$ things are used up, so it has ${n-(r-1)=n-r+1}$ choices.

$${}^{n}P_{r}=n(n-1)\cdots(n-r+1)$$

For 3 out of 7 this is ${7\cdot6\cdot5}.$ That is 7! without its tail.

<figure class="fig" id="cancel">
<svg viewBox="0 0 340 112" role="img" aria-label="7 factorial over 4 factorial, the last four factors are crossed out" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="24" y="24" width="32" height="32" rx="5" fill="#E0B400" fill-opacity="0.55"/><text x="40" y="46" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">7</text><rect x="64" y="24" width="32" height="32" rx="5" fill="#E0B400" fill-opacity="0.55"/><text x="80" y="46" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">6</text><rect x="104" y="24" width="32" height="32" rx="5" fill="#E0B400" fill-opacity="0.55"/><text x="120" y="46" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">5</text><rect x="144" y="24" width="32" height="32" rx="5" stroke-opacity="0.4"/><text x="160" y="46" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">4</text><rect x="144" y="72" width="32" height="32" rx="5" stroke-opacity="0.4"/><text x="160" y="94" font-size="16" text-anchor="middle" fill="currentColor" stroke="none">4</text><path d="M147,53L173,27" class="u" stroke-width="2"/><path d="M147,101L173,75" class="u" stroke-width="2"/><rect x="184" y="24" width="32" height="32" rx="5" stroke-opacity="0.4"/><text x="200" y="46" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><rect x="184" y="72" width="32" height="32" rx="5" stroke-opacity="0.4"/><text x="200" y="94" font-size="16" text-anchor="middle" fill="currentColor" stroke="none">3</text><path d="M187,53L213,27" class="u" stroke-width="2"/><path d="M187,101L213,75" class="u" stroke-width="2"/><rect x="224" y="24" width="32" height="32" rx="5" stroke-opacity="0.4"/><text x="240" y="46" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">2</text><rect x="224" y="72" width="32" height="32" rx="5" stroke-opacity="0.4"/><text x="240" y="94" font-size="16" text-anchor="middle" fill="currentColor" stroke="none">2</text><path d="M227,53L253,27" class="u" stroke-width="2"/><path d="M227,101L253,75" class="u" stroke-width="2"/><rect x="264" y="24" width="32" height="32" rx="5" stroke-opacity="0.4"/><text x="280" y="46" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><rect x="264" y="72" width="32" height="32" rx="5" stroke-opacity="0.4"/><text x="280" y="94" font-size="16" text-anchor="middle" fill="currentColor" stroke="none">1</text><path d="M267,53L293,27" class="u" stroke-width="2"/><path d="M267,101L293,75" class="u" stroke-width="2"/><path d="M20,64L300,64" /><text x="80" y="94" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3 boxes stay</text><text x="318" y="46" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">7!</text><text x="318" y="94" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">4!</text></svg>
<figcaption>The tail 4 · 3 · 2 · 1 cancels. What stays are the three boxes.</figcaption>
</figure>

:::formula Number of permutations
$${}^{n}P_{r}=\frac{n!}{(n-r)!}$$
${n}$ different things, ${r}$ places, no repetition, ${0\le r\le n}$
:::

```ng-derive
id: derive-npr
title: Derive the formula for ⁿPᵣ
prompt: Show that the number of arrangements of ${r}$ out of ${n}$ different things without repetition is ${\dfrac{n!}{(n-r)!}}.$
time: 6
check: There are ${r}$ places; the first can be filled in ${n}$ ways, the second in ${n-1}$ ways | 1
check: The $r$-th place can be filled in ${n-r+1}$ ways, because ${r-1}$ things are used | 1
check: By the multiplication principle the product is ${n(n-1)\cdots(n-r+1)}$ | 1
check: Multiply top and bottom by ${(n-r)!}$ to get ${\dfrac{n!}{(n-r)!}}$ | 1
```

```ng-video
id: video-npr
title: Permutation formula | Grade 11 | Math | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=whVQTTAEvMg
channel: Khan Academy India - English
note: Then write the formula for 3 out of 8 in both forms, as three factors and with factorials.
```

```ng-numerical
id: num-npr
title: Four letters out of many
question: How many 4-letter codes with different letters can be made from {{n}} letters?
var: n | 5 | 15 | 1
answer: n*(n-1)*(n-2)*(n-3)
unit: codes
dp: 0
tol: 0.1
step: Four factors, starting at {{n}}: {{n}} · {{n-1}} · {{n-2}} · {{n-3}}
step: The number of codes is **{{n*(n-1)*(n-2)*(n-3):0}}**.
```

**In one breath:** ⁿPᵣ is r factors, counting down from n.

## Why 0! is 1

*NCERT 6.3.2, 6.3.3*

Put ${r=n}$ into the formula: all ${n}$ things in a row. The boxes say ${n!}{,}$ the formula says ${\frac{n!}{0!}}.$ Both agree only if ${0!=1}.$ The chain of divisions says the same.

<figure class="fig" id="chain">
<svg viewBox="0 0 340 104" role="img" aria-label="24, 6, 2, 1 and again 1 for 0 factorial" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="10" y="36" width="48" height="38" rx="5" class="uf" fill-opacity="0.22"/><text x="34" y="61" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">24</text><text x="34" y="94" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">4!</text><path d="M60,55L75,55" class="u" stroke-width="2"/><path d="M68.9,51.6L75,55L68.9,58.4" class="u" stroke-width="2"/><text x="68" y="24" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">÷ 4</text><rect x="78" y="36" width="48" height="38" rx="5" class="uf" fill-opacity="0.22"/><text x="102" y="61" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">6</text><text x="102" y="94" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">3!</text><path d="M128,55L143,55" class="u" stroke-width="2"/><path d="M136.9,51.6L143,55L136.9,58.4" class="u" stroke-width="2"/><text x="136" y="24" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">÷ 3</text><rect x="146" y="36" width="48" height="38" rx="5" class="uf" fill-opacity="0.22"/><text x="170" y="61" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">2</text><text x="170" y="94" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">2!</text><path d="M196,55L211,55" class="u" stroke-width="2"/><path d="M204.9,51.6L211,55L204.9,58.4" class="u" stroke-width="2"/><text x="204" y="24" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">÷ 2</text><rect x="214" y="36" width="48" height="38" rx="5" class="uf" fill-opacity="0.22"/><text x="238" y="61" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><text x="238" y="94" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">1!</text><path d="M264,55L279,55" class="u" stroke-width="2"/><path d="M272.9,51.6L279,55L272.9,58.4" class="u" stroke-width="2"/><text x="272" y="24" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">÷ 1</text><rect x="282" y="36" width="48" height="38" rx="5" fill="#E0B400" fill-opacity="0.55"/><text x="306" y="61" font-size="17" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><text x="306" y="94" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">0!</text></svg>
<figcaption>Walk down: divide by 4, by 3, by 2, by 1. The last step lands on 1.</figcaption>
</figure>

So we set ${0!=1}.$ It is not zero. Think of an empty shelf: there is exactly one way to leave it empty. That also gives ${{}^{n}P_{0}=1}.$

```ng-video
id: video-zero
title: Zero factorial or 0! | Probability and combinatorics | Probability and Statistics | Khan Academy
youtube: https://www.youtube.com/watch?v=HGoZfzz6dU0
channel: Khan Academy
note: Then write both reasons, the formula and the chain, in one line each.
```

```ng-explain
id: check-zerofact
prompt: Work out ⁵P₅, ⁵P₁ and ⁵P₀.
lines: 2
answer: 5!/0! = 120, 5!/4! = 5 and 5!/5! = 1.
```

**In one breath:** 0! = 1: there is one way to arrange nothing.

## Repetition allowed

*NCERT Theorem 2*

If things may be used again, every one of the ${r}$ boxes has all ${n}$ choices.

:::formula Arrangements with repetition
$$n\cdot n\cdots n=n^r$$
${n}$ kinds of things, ${r}$ places
:::

A living cell reads its genetic message in words of three letters. There are four letters, A, C, G and U, so there are ${4^3=64}$ words, called [[codons|codon]]. That is enough for the 20 [[amino acids|amino-acid]]. With words of two letters it would be ${4^2=16}{,}$ too few.

:::tip Which number is the base?
The **places** go into the exponent, because each place is a factor. A 3-digit code from 10 digits: ${10^3}{,}$ not ${3^{10}}.$
:::

```ng-graph
id: codes-graph
title: How large is the number of codes?
x: length of the code | 0 | 12
y: power of ten | 0 | 20
curve: codes | x*log(b)
slider: b | signs to choose from | 2 | 62 | 1 | 10
preset: only 0 and 1 | b=2
preset: digits | b=10
preset: small letters | b=26
preset: letters and digits | b=62
note: Height 6 means 10⁶, a million codes. A longer code helps more than stranger signs.
```

```ng-explain
id: check-repeat
prompt: Five letters go into 3 letter boxes. In how many ways? Who chooses here?
lines: 2
answer: Each letter chooses a box: 3 · 3 · 3 · 3 · 3 = 3⁵ = 243. The five letters are the places, the boxes are the choices.
```

**In one breath:** With repetition: choices to the power of places.

## Equations with ⁿPᵣ

*NCERT Examples 12, 13 · Exercise 6.3, Q 6, 7*

Write both sides as products or factorials, cancel, and test the answer.

:::skeleton Find n (3 marks)
${{}^{n}P_{5}=20\cdot{}^{n}P_{3}}$

As products [1]
$$\begin{aligned}&n(n-1)(n-2)(n-3)(n-4)\\&\quad=20\,n(n-1)(n-2)\end{aligned}$$

Since ${n\ge5}{,}$ the factor ${n(n-1)(n-2)}$ is not 0. Divide by it: [1]
$$(n-3)(n-4)=20$$
$$n^2-7n-8=0$$

So ${n=8}$ or ${n=-1}.$ A number of things is not negative:

$$\boxed{n=8}\quad[1]$$
:::

:::tip Test every root
${{}^{n}P_{r}}$ has a meaning only for whole numbers with ${0\le r\le n}.$ The book's Example 13 gives ${r=8}$ and ${r=3}$ from ${5\cdot{}^{4}P_{r}=6\cdot{}^{5}P_{r-1}}.$ But ${{}^{4}P_{8}}$ does not exist. Only ${r=3}$ remains.
:::

```ng-explain
id: check-eq
prompt: Solve ⁿP₂ = 90.
lines: 2
answer: n(n − 1) = 90 = 10 · 9, so n = 10. The other root, −9, is not possible.
```

**In one breath:** Cancel, solve, then throw out what cannot be a number of things.

## When some look alike

*NCERT 6.3.4, Theorem 3*

How many different words can you make from the letters of SEE? If the two E had marks, there would be ${3!=6}.$ Take the marks off.

<figure class="fig" id="see">
<svg viewBox="0 0 340 152" role="img" aria-label="Six orders of S, E1, E2 become three words" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="74" y="16" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">E₁ and E₂ marked: 6</text><text x="276" y="16" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">plain: 3</text><rect x="14" y="26" width="56" height="28" rx="5" class="uf" fill-opacity="0.22"/><text x="42" y="46" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">E₁E₂S</text><rect x="80" y="26" width="56" height="28" rx="5" class="uf" fill-opacity="0.22"/><text x="108" y="46" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">E₂E₁S</text><path d="M144,40L232,40" class="u" stroke-width="2"/><path d="M225.9,36.6L232,40L225.9,43.4" class="u" stroke-width="2"/><text x="188" y="34" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">marks off</text><rect x="246" y="26" width="60" height="28" rx="5" fill="#E0B400" fill-opacity="0.55"/><text x="276" y="46" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">EES</text><rect x="14" y="70" width="56" height="28" rx="5" class="uf" fill-opacity="0.22"/><text x="42" y="90" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">E₁SE₂</text><rect x="80" y="70" width="56" height="28" rx="5" class="uf" fill-opacity="0.22"/><text x="108" y="90" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">E₂SE₁</text><path d="M144,84L232,84" class="u" stroke-width="2"/><path d="M225.9,80.6L232,84L225.9,87.4" class="u" stroke-width="2"/><text x="188" y="78" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">marks off</text><rect x="246" y="70" width="60" height="28" rx="5" fill="#E0B400" fill-opacity="0.55"/><text x="276" y="90" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">ESE</text><rect x="14" y="114" width="56" height="28" rx="5" class="uf" fill-opacity="0.22"/><text x="42" y="134" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">SE₁E₂</text><rect x="80" y="114" width="56" height="28" rx="5" class="uf" fill-opacity="0.22"/><text x="108" y="134" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">SE₂E₁</text><path d="M144,128L232,128" class="u" stroke-width="2"/><path d="M225.9,124.6L232,128L225.9,131.4" class="u" stroke-width="2"/><text x="188" y="122" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">marks off</text><rect x="246" y="114" width="60" height="28" rx="5" fill="#E0B400" fill-opacity="0.55"/><text x="276" y="134" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">SEE</text></svg>
<figcaption>Each pair on the left becomes one word on the right.</figcaption>
</figure>

Swapping the two E changes nothing you can see. So every word was counted ${2!}$ times. Divide: ${\frac{3!}{2!}=3}.$

:::formula Things that look alike
$$\frac{n!}{p!}$$
${n}$ things in a row, ${p}$ of them [[indistinguishable]]
:::

```ng-explain
id: check-alike
prompt: Write all words from the letters of NOON. How many are there, and which fraction gives this number?
lines: 3
answer: NNOO, NONO, NOON, ONNO, ONON, OONN: 6 words. 4!/(2! · 2!) = 24/4 = 6, because N and O both come twice.
```

**In one breath:** Count as if all were different, then divide by the swaps nobody can see.

## Several groups of twins

*NCERT Theorem 4, Examples 9, 15*

Each group of equal things brings its own [[factor]] below. A word made by rearranging letters is called an [[anagram]].

:::formula Several kinds
$$\frac{n!}{p_1!\;p_2!\cdots p_k!}$$
:::

**BANANA:** 6 letters, A three times, N twice, B once.

$$\frac{6!}{3!\,2!}=\frac{720}{12}=60$$

Seven beads in a row, 4 red, 2 blue, 1 white: ${\frac{7!}{4!\,2!}=105}.$

:::tip Count the letters first
Write a small table: which letter how often. The numbers must add up to ${n}.$ Most lost marks in this type are one miscounted letter.
:::

```ng-fill
id: twins-fill
title: How many different words?
cols: Letters | Number
row: LEVEL | [[5! ÷ (2! · 2!) = 30]]
row: INDIA | [[5! ÷ 2! = 60]]
row: COFFEE | [[6! ÷ (2! · 2!) = 180]]
row: ANANAS | [[6! ÷ (3! · 2!) = 60]]
row: SUCCESS | [[7! ÷ (3! · 2!) = 420]]
```

**In one breath:** n! above; below, one factorial for each group of equal letters.

## A place that is already taken

*NCERT Example 16 (i), (iv) · Exercise 6.3, Q 9, 11 (i)*

Words from the letters of BANANA that begin with B: B sits still. Arrange the rest, AANAN: ${\frac{5!}{3!\,2!}=10}.$ Words that begin with N: one N is used up, only **one** N is left, so ${\frac{5!}{3!}=20}.$

All words begin with A, B or N, so the three numbers must give 60. Beginning with A: ${\frac{5!}{2!\,2!}=30}.$ And indeed ${30+10+20=60}.$

```ng-explain
id: check-fixed
prompt: How many words from all the letters of MONDAY start with a vowel? How many start with M and end with Y?
lines: 3
answer: Vowels O and A: 2 choices, then 5! = 120, so 240. M and Y fixed: 4! = 24.
```

**In one breath:** Seat the fixed ones, then arrange the rest with what is left.

## Always together: tie a parcel

*NCERT Examples 14 (i), 16 (ii) · Exercise 6.3, Q 11 (ii)*

In how many orders of the letters of PICTURE do the three vowels stand together?

<figure class="fig" id="glue">
<svg viewBox="0 0 340 106" role="img" aria-label="Vowels I U E in one frame, followed by P, C, T, R" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="18" y="30" width="114" height="46" rx="10" stroke="#E0B400" stroke-width="3"/><rect x="24" y="36" width="32" height="34" rx="5" class="uf" fill-opacity="0.22"/><text x="40" y="59" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">I</text><rect x="58" y="36" width="32" height="34" rx="5" class="uf" fill-opacity="0.22"/><text x="74" y="59" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">U</text><rect x="92" y="36" width="32" height="34" rx="5" class="uf" fill-opacity="0.22"/><text x="108" y="59" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">E</text><rect x="142" y="36" width="32" height="34" rx="5" class="uf" fill-opacity="0.22"/><text x="158" y="59" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">P</text><text x="158" y="24" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">2</text><rect x="176" y="36" width="32" height="34" rx="5" class="uf" fill-opacity="0.22"/><text x="192" y="59" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">C</text><text x="192" y="24" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3</text><rect x="210" y="36" width="32" height="34" rx="5" class="uf" fill-opacity="0.22"/><text x="226" y="59" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">T</text><text x="226" y="24" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">4</text><rect x="244" y="36" width="32" height="34" rx="5" class="uf" fill-opacity="0.22"/><text x="260" y="59" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">R</text><text x="260" y="24" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">5</text><text x="75" y="20" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="75" y="96" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">inside: 3!</text><text x="200" y="96" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">5 objects in a row: 5!</text></svg>
<figcaption>The three vowels are tied into one parcel. Five objects are left.</figcaption>
</figure>

Tie the vowels into one parcel. Now there are 5 objects: ${5!}$ orders. Inside the parcel the vowels can still change places: ${3!}.$ Together ${5!\times3!=720}.$

:::tip Open the parcel again
The factor ${3!}$ is forgotten most often. If the things inside look alike, as in AAA, the inside has only one order and the factor is 1.
:::

```ng-explain
id: check-glue
prompt: Eight people stand in a row, Asha and Bala next to each other. How many ways?
lines: 2
answer: Parcel (Asha, Bala) and 6 others = 7 objects: 7! · 2! = 10 080.
```

**In one breath:** Tie together, arrange the objects, then arrange inside.

## Apart: two different questions

*NCERT Examples 14 (ii), 16 (iii), 24*

“Not all vowels together” and “no two vowels together” are not the same.

**Not all together:** take the parcel cases away from all orders: ${7!-5!\cdot3!=5040-720=4320}.$ Here IU may still be neighbours.

**No two together:** first set the four consonants, ${4!=24}$ ways. Around them are 5 gaps.

<figure class="fig" id="gaps">
<svg viewBox="0 0 340 106" role="img" aria-label="P, C, T, R in a row with five gaps" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="34" cy="52" r="13" stroke="#E0B400" stroke-width="3" stroke-dasharray="5 4"/><text x="34" y="24" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><rect x="52" y="35" width="30" height="34" rx="5" class="uf" fill-opacity="0.22"/><text x="67" y="58" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">P</text><circle cx="100" cy="52" r="13" stroke="#E0B400" stroke-width="3" stroke-dasharray="5 4"/><text x="100" y="24" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">2</text><rect x="118" y="35" width="30" height="34" rx="5" class="uf" fill-opacity="0.22"/><text x="133" y="58" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">C</text><circle cx="166" cy="52" r="13" stroke="#E0B400" stroke-width="3" stroke-dasharray="5 4"/><text x="166" y="24" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3</text><rect x="184" y="35" width="30" height="34" rx="5" class="uf" fill-opacity="0.22"/><text x="199" y="58" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">T</text><circle cx="232" cy="52" r="13" stroke="#E0B400" stroke-width="3" stroke-dasharray="5 4"/><text x="232" y="24" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">4</text><rect x="250" y="35" width="30" height="34" rx="5" class="uf" fill-opacity="0.22"/><text x="265" y="58" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">R</text><circle cx="298" cy="52" r="13" stroke="#E0B400" stroke-width="3" stroke-dasharray="5 4"/><text x="298" y="24" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">5</text><text x="168" y="96" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">5 gaps for 3 vowels: 5 × 4 × 3 = 60</text></svg>
<figcaption>First the consonants. Each gold gap may take one vowel.</figcaption>
</figure>

I has 5 gaps, U then 4, E then 3: ${{}^{5}P_{3}=60}.$ Together ${24\times60=1440}.$

```ng-numerical
id: num-gaps
title: No two next to each other
question: {{g}} girls are already seated in a row. Two boys join them so that they do not sit side by side. In how many ways can the boys take their places?
var: g | 3 | 12 | 1
answer: (g+1)*g
unit: ways
dp: 0
tol: 0.1
step: {{g}} girls make {{g+1}} gaps, both ends included.
step: First boy {{g+1}} gaps, second boy {{g}}: **{{(g+1)*g:0}}** ways.
```

**In one breath:** Not all together: subtract. No two together: use the gaps.

## A fixed distance between two

*NCERT Exercise 6.3, Q 11 (iii)*

Letters of PICTURE: exactly two letters stand between P and E. Look only at the places first.

The pair can sit on places 1 and 4, 2 and 5, 3 and 6, 4 and 7: **4** ways. P first or E first: **2** ways. The other five letters fill the rest: ${5!=120}$ ways. Together ${4\times2\times120=960}.$

```ng-explain
id: check-distance
prompt: Exactly three letters between P and E in the letters of PICTURE: how many orders?
lines: 2
answer: Places 1–5, 2–6, 3–7: 3 ways. Times 2 times 120 = 720.
```

**In one breath:** Places for the pair, order of the pair, then all the others.

## When order does not count: combination

*NCERT 6.4, Fig 6.3*

Now A, B, C, D choose two people to fetch tea. AB and BA are the same two people. Take the grid again and fold it.

<figure class="fig" id="fold">
<svg viewBox="0 0 340 196" role="img" aria-label="The same grid with only the upper half gold: six pairs" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="114" y="34" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">A</text><text x="84" y="65" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">A</text><rect x="96" y="42" width="36" height="36" rx="0" stroke-opacity="0.4"/><path d="M100,74L128,46" stroke-opacity="0.4"/><rect x="132" y="42" width="36" height="36" rx="0" fill="#E0B400" fill-opacity="0.55"/><text x="150" y="65" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">AB</text><rect x="168" y="42" width="36" height="36" rx="0" fill="#E0B400" fill-opacity="0.55"/><text x="186" y="65" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">AC</text><rect x="204" y="42" width="36" height="36" rx="0" fill="#E0B400" fill-opacity="0.55"/><text x="222" y="65" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">AD</text><text x="150" y="34" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">B</text><text x="84" y="101" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">B</text><rect x="96" y="78" width="36" height="36" rx="0" stroke-opacity="0.4" stroke-dasharray="3 3"/><text x="114" y="101" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" fill-opacity="0.45">BA</text><rect x="132" y="78" width="36" height="36" rx="0" stroke-opacity="0.4"/><path d="M136,110L164,82" stroke-opacity="0.4"/><rect x="168" y="78" width="36" height="36" rx="0" fill="#E0B400" fill-opacity="0.55"/><text x="186" y="101" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">BC</text><rect x="204" y="78" width="36" height="36" rx="0" fill="#E0B400" fill-opacity="0.55"/><text x="222" y="101" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">BD</text><text x="186" y="34" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">C</text><text x="84" y="137" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">C</text><rect x="96" y="114" width="36" height="36" rx="0" stroke-opacity="0.4" stroke-dasharray="3 3"/><text x="114" y="137" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" fill-opacity="0.45">CA</text><rect x="132" y="114" width="36" height="36" rx="0" stroke-opacity="0.4" stroke-dasharray="3 3"/><text x="150" y="137" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" fill-opacity="0.45">CB</text><rect x="168" y="114" width="36" height="36" rx="0" stroke-opacity="0.4"/><path d="M172,146L200,118" stroke-opacity="0.4"/><rect x="204" y="114" width="36" height="36" rx="0" fill="#E0B400" fill-opacity="0.55"/><text x="222" y="137" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">CD</text><text x="222" y="34" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">D</text><text x="84" y="173" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">D</text><rect x="96" y="150" width="36" height="36" rx="0" stroke-opacity="0.4" stroke-dasharray="3 3"/><text x="114" y="173" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" fill-opacity="0.45">DA</text><rect x="132" y="150" width="36" height="36" rx="0" stroke-opacity="0.4" stroke-dasharray="3 3"/><text x="150" y="173" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" fill-opacity="0.45">DB</text><rect x="168" y="150" width="36" height="36" rx="0" stroke-opacity="0.4" stroke-dasharray="3 3"/><text x="186" y="173" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" fill-opacity="0.45">DC</text><rect x="204" y="150" width="36" height="36" rx="0" stroke-opacity="0.4"/><path d="M208,182L236,154" stroke-opacity="0.4"/><text x="168" y="16" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">pairs, order forgotten</text><text x="294" y="110" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">12 ÷ 2</text><text x="294" y="132" font-size="16" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">= 6</text></svg>
<figcaption>The same grid. BA is now the same pair as AB, so only half of it counts.</figcaption>
</figure>

Only 6 of the 12 cells remain: AB, AC, AD, BC, BD, CD. A selection in which order does not count is a [[combination]]. Its result is a [[subset]], not a row.

One test decides every question: **swap two of the chosen things. Is it a new result?** Yes: permutation. No: combination.

```ng-video
id: video-comb
title: Intro to Combinations | Permutations and Combinations | Grade 11 | Math | Khan Academy
youtube: https://www.youtube.com/watch?v=Zryrco_IrsA
channel: Khan Academy India - English
note: Then list all teams of 3 out of A, B, C, D, E on paper. You should find ten.
```

```ng-mnemonic
id: mn-pc
title: Permutation or combination?
trick: **P** for **P**lace, **C** for **C**ommittee.
meaning: If the places differ (first, second, captain), it is **P**. In a **c**ommittee all seats are equal: **C**.
prompt: Which word belongs to places, and which to committees?
```

```ng-fill
id: pc-fill
title: P or C?
cols: Situation | Which
row: 3 of 8 books to take on a trip | [[C]]
row: 3 of 8 books side by side on a shelf | [[P]]
row: a chord through 2 of 9 points | [[C]]
row: an arrow from one of 9 points to another | [[P]]
row: 11 players out of 15 | [[C]]
```

**In one breath:** Swap two of them: nothing new means combination.

## From arranging to choosing

*NCERT Theorem 5, Remarks 1–3*

Three of the five friends can take medals in 60 ways. How many *teams* of three are there?

<figure class="fig" id="sixone">
<svg viewBox="0 0 340 154" role="img" aria-label="Six orders of A, B, C belong to one set" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="14" y="18" width="56" height="28" rx="5" class="uf" fill-opacity="0.22"/><text x="42" y="37" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">ABC</text><rect x="80" y="18" width="56" height="28" rx="5" class="uf" fill-opacity="0.22"/><text x="108" y="37" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">ACB</text><rect x="14" y="56" width="56" height="28" rx="5" class="uf" fill-opacity="0.22"/><text x="42" y="75" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">BAC</text><rect x="80" y="56" width="56" height="28" rx="5" class="uf" fill-opacity="0.22"/><text x="108" y="75" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">BCA</text><rect x="14" y="94" width="56" height="28" rx="5" class="uf" fill-opacity="0.22"/><text x="42" y="113" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">CAB</text><rect x="80" y="94" width="56" height="28" rx="5" class="uf" fill-opacity="0.22"/><text x="108" y="113" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">CBA</text><path d="M148,70L216,70" class="u" stroke-width="2"/><path d="M209.9,66.6L216,70L209.9,73.4" class="u" stroke-width="2"/><text x="182" y="60" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">÷ 3!</text><path d="M228,70a48,34 0 1 0 96,0a48,34 0 1 0 -96,0" fill="#E0B400" fill-opacity="0.55"/><text x="258" y="64" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">A</text><text x="292" y="64" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">B</text><text x="276" y="90" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">C</text><text x="74" y="146" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">6 line-ups</text><text x="276" y="146" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1 team</text></svg>
<figcaption>Three people can line up in 3! = 6 ways. As a team they are one.</figcaption>
</figure>

Each team gives ${3!=6}$ line-ups. So the 60 line-ups are the teams, each counted six times: ${60\div6=10}$ teams.

In signs: first choose ${r}$ things, then put them in order. That gives all arrangements.

$${}^{n}P_{r}={}^{n}C_{r}\times r!$$

:::formula Number of combinations
$${}^{n}C_{r}=\frac{{}^{n}P_{r}}{r!}=\frac{n!}{r!\,(n-r)!}$$
${n}$ different things, choose ${r}{,}$ order does not count
:::

```ng-derive
id: derive-ncr
title: Derive the formula for ⁿCᵣ
prompt: Prove ${{}^{n}P_{r}={}^{n}C_{r}\cdot r!}$ and use it to find the formula for ${{}^{n}C_{r}}.$
time: 6
check: One combination of ${r}$ things can be arranged in ${r!}$ ways | 1
check: Different combinations give different arrangements, and every arrangement comes from one combination | 1
check: So ${{}^{n}P_{r}={}^{n}C_{r}\times r!}$ | 1
check: With ${{}^{n}P_{r}=\dfrac{n!}{(n-r)!}}$ it follows that ${{}^{n}C_{r}=\dfrac{n!}{r!\,(n-r)!}}$ | 1
```

```ng-explain
id: check-pc
prompt: How many teams of 4 are there among 9 people, if 4 of 9 can be arranged in 3024 ways?
lines: 2
answer: 3024 ÷ 4! = 3024 ÷ 24 = 126 teams.
```

**In one breath:** Every choice of r things was counted r! times, so divide.

## Work it out quickly

*NCERT Remarks 1–3*

${{}^{n}C_{r}}$ is a fraction with ${r}$ factors above and ${r}$ factors below.

$${}^{8}C_{3}=\frac{8\cdot7\cdot6}{3\cdot2\cdot1}=56$$

The result counts something, so it is always a whole number.

Worth knowing: ${{}^{n}C_{1}=n}{,}$ ${{}^{n}C_{n}=1}{,}$ ${{}^{n}C_{0}=1}$ (there is one way to take nothing), and

$${}^{n}C_{2}=\frac{n(n-1)}2$$

```ng-video
id: video-ncr
title: Finding number of combinations | Permutations and Combinations | Grade 11 | Math | Khan Academy
youtube: https://www.youtube.com/watch?v=vFp0BkWQUlY
channel: Khan Academy India - English
note: Then work out 3 out of 9 and 2 out of 12 with the short fraction.
```

```ng-numerical
id: num-ncr
title: Choose three
question: In how many ways can 3 students be chosen from a group of {{n}}?
var: n | 5 | 20 | 1
answer: n*(n-1)*(n-2)/6
unit: ways
dp: 0
tol: 0.1
step: Three factors above, 3 · 2 · 1 below: {{n}} · {{n-1}} · {{n-2}} ÷ 6
step: That is **{{n*(n-1)*(n-2)/6:0}}** ways.
```

**In one breath:** r factors down from n, divided by r!.

## Taking is also leaving

*NCERT Remarks 4, 5, Example 17 · Exercise 6.4, Q 1*

<figure class="fig" id="take">
<svg viewBox="0 0 340 104" role="img" aria-label="Five people, two in a gold frame, three in another" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="12" y="14" width="122" height="64" rx="10" stroke="#E0B400" stroke-width="3"/><rect x="150" y="14" width="178" height="64" rx="10" stroke-opacity="0.4"/><circle cx="46" cy="46" r="17" fill="#E0B400" fill-opacity="0.55"/><text x="46" y="52" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">A</text><circle cx="100" cy="46" r="17" fill="#E0B400" fill-opacity="0.55"/><text x="100" y="52" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">B</text><circle cx="184" cy="46" r="17" class="uf" fill-opacity="0.22"/><text x="184" y="52" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">C</text><circle cx="239" cy="46" r="17" class="uf" fill-opacity="0.22"/><text x="239" y="52" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">D</text><circle cx="294" cy="46" r="17" class="uf" fill-opacity="0.22"/><text x="294" y="52" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">E</text><text x="73" y="96" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">2 go</text><text x="239" y="96" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">3 stay</text></svg>
<figcaption>Naming the two who go also names the three who stay.</figcaption>
</figure>

Whoever names the 2 who go has also named the 3 who stay. That is the [[symmetry]] of the numbers. So both can be chosen in equally many ways.

:::formula Symmetry
$${}^{n}C_{r}={}^{n}C_{n-r}$$
From ${{}^{n}C_{a}={}^{n}C_{b}}$ follows ${a=b}$ or ${a+b=n}$
:::

It saves work: ${{}^{20}C_{18}={}^{20}C_{2}=190}.$ And it solves equations: ${{}^{n}C_{7}={}^{n}C_{5}}$ with ${7\ne5}$ means ${n=12}.$

```ng-explain
id: check-sym
prompt: ⁿC₄ = ⁿC₆. Find n and ⁿC₂.
lines: 2
answer: n = 4 + 6 = 10, and ¹⁰C₂ = 10 · 9 ÷ 2 = 45.
```

**In one breath:** Choosing r is the same work as leaving n − r.

## One person's view

*NCERT Theorem 6*

Look at the ten teams of three with the eyes of E.

<figure class="fig" id="inout">
<svg viewBox="0 0 340 160" role="img" aria-label="Teams of three from five split by whether E belongs: six and four" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="40" cy="86" r="5" fill="currentColor"/><path d="M40,86L120,44" class="u" stroke-width="2"/><path d="M40,86L120,128" class="u" stroke-width="2"/><text x="66" y="48" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">E in</text><text x="62" y="136" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">E out</text><text x="126" y="40" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none">2 more from A, B, C, D</text><text x="126" y="58" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">6 teams</text><text x="126" y="126" font-size="12.5" text-anchor="start" fill="currentColor" stroke="none">all 3 from A, B, C, D</text><text x="126" y="144" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">4 teams</text><rect x="278" y="66" width="54" height="40" rx="5" fill="#E0B400" fill-opacity="0.55"/><text x="305" y="92" font-size="18" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">10</text><text x="222" y="92" font-size="14" text-anchor="middle" fill="currentColor" stroke="none">6 + 4 =</text></svg>
<figcaption>Every team of 3 has E in it or not. There is no third kind.</figcaption>
</figure>

:::formula Pascal's rule
$${}^{n}C_{r}+{}^{n}C_{r-1}={}^{n+1}C_{r}$$
New person out, or new person in
:::

So each number comes from two smaller ones. These numbers are also called [[binomial coefficients|binomial-coefficient]]. Written in rows they form [[Pascal's triangle|pascals-triangle]].

```ng-figure
id: triangle
title: The numbers ⁿCᵣ in rows
svg:
<svg viewBox="0 0 340 212" role="img" aria-label="Pascal triangle, rows 0 to 5, with 6 plus 4 equals 10 marked" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M208,58L312,58" stroke-dasharray="3 4" stroke-opacity="0.5"/><path d="M277,160L312,160" stroke-dasharray="3 4" stroke-opacity="0.5"/><path d="M300,194L312,194" stroke-dasharray="3 4" stroke-opacity="0.5"/><text x="4" y="29" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none" fill-opacity="0.75">n = 0</text><text x="172" y="29" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><text x="4" y="63" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none" fill-opacity="0.75">n = 1</text><text x="149" y="63" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><text x="195" y="63" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><text x="4" y="97" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none" fill-opacity="0.75">n = 2</text><text x="126" y="97" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><text x="172" y="97" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">2</text><text x="218" y="97" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><text x="4" y="131" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none" fill-opacity="0.75">n = 3</text><text x="103" y="131" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><text x="149" y="131" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><text x="195" y="131" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><text x="241" y="131" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><text x="4" y="165" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none" fill-opacity="0.75">n = 4</text><text x="80" y="165" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><text x="126" y="165" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">4</text><circle cx="172" cy="160" r="14" class="uf" fill-opacity="0.22"/><text x="172" y="165" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">6</text><circle cx="218" cy="160" r="14" class="uf" fill-opacity="0.22"/><text x="218" y="165" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">4</text><text x="264" y="165" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><text x="4" y="199" font-size="11.5" text-anchor="start" fill="currentColor" stroke="none" fill-opacity="0.75">n = 5</text><text x="57" y="199" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><text x="103" y="199" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">5</text><text x="149" y="199" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">10</text><circle cx="195" cy="194" r="14" fill="#E0B400" fill-opacity="0.55"/><text x="195" y="199" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">10</text><text x="241" y="199" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">5</text><text x="287" y="199" font-size="15" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><path d="M178,173L186,182" class="u" stroke-width="2"/><path d="M210,173L202,182" class="u" stroke-width="2"/></svg>
caption: Row n holds ⁿC₀, ⁿC₁, … Two neighbours give the number below them.
part: 326, 58 | The ends | Always 1: one way to take nothing, one way to take all.
part: 326, 160 | Row 4 | ⁴C₀ to ⁴C₄. The row reads the same from both sides.
part: 326, 194 | Row 5 | 10 = ⁵C₃ stands below its two neighbours: 6 + 4.
```

```ng-draw
id: draw-triangle
title: Pascal's triangle to row 6
svg: ref: notes#triangle
time: 4
```

```ng-explain
id: check-pascal
prompt: Write row 6 of the triangle from row 5. What is the sum of the row?
lines: 2
answer: 1, 6, 15, 20, 15, 6, 1. The sum is 64 = 2⁶, the number of all subsets of 6 things.
```

**In one breath:** In or out: the two cases add up to the next row.

## All selections at once

*Bridge to Ch 1 and Ch 7*

Take any number of ${n}$ things, from none to all. Each thing is asked once: in or out? That is ${2\cdot2\cdots2=2^n}$ selections. Sorted by size they are the row of the triangle, so

$${}^{n}C_{0}+{}^{n}C_{1}+\dots+{}^{n}C_{n}=2^n$$

The old physicians of India asked how many mixtures six tastes allow: sweet, sour, salty, bitter, pungent, astringent. Six alone, 15 pairs, 20 triples, then 15, 6 and 1: together ${63=2^6-1}{,}$ everything except “no taste”.

```ng-explain
id: check-all
prompt: A pizza place offers 8 toppings. How many different pizzas, the plain one included? How many with at least one topping?
lines: 2
answer: 2⁸ = 256, and 255 with at least one topping.
```

**In one breath:** In or out for each of n things: 2ⁿ selections.

## Handshakes, chords and diagonals

*NCERT 6.4 · Exercise 6.4, Q 3*

A handshake needs two people, a [[chord]] two points on a circle. Neither has a first and a second. So both are counted by ${{}^{n}C_{2}}.$

<figure class="fig" id="chords">
<svg viewBox="0 0 340 184" role="img" aria-label="Hexagon with all its diagonals" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M100,20L162.4,56" class="u" stroke-width="2"/><path d="M100,20L162.4,128" stroke="#E0B400" stroke-width="2.4"/><path d="M100,20L100,164" stroke="#E0B400" stroke-width="2.4"/><path d="M100,20L37.6,128" stroke="#E0B400" stroke-width="2.4"/><path d="M100,20L37.6,56" class="u" stroke-width="2"/><path d="M162.4,56L162.4,128" class="u" stroke-width="2"/><path d="M162.4,56L100,164" stroke="#E0B400" stroke-width="2.4"/><path d="M162.4,56L37.6,128" stroke="#E0B400" stroke-width="2.4"/><path d="M162.4,56L37.6,56" stroke="#E0B400" stroke-width="2.4"/><path d="M162.4,128L100,164" class="u" stroke-width="2"/><path d="M162.4,128L37.6,128" stroke="#E0B400" stroke-width="2.4"/><path d="M162.4,128L37.6,56" stroke="#E0B400" stroke-width="2.4"/><path d="M100,164L37.6,128" class="u" stroke-width="2"/><path d="M100,164L37.6,56" stroke="#E0B400" stroke-width="2.4"/><path d="M37.6,128L37.6,56" class="u" stroke-width="2"/><circle cx="100" cy="20" r="5" fill="currentColor"/><circle cx="162.4" cy="56" r="5" fill="currentColor"/><circle cx="162.4" cy="128" r="5" fill="currentColor"/><circle cx="100" cy="164" r="5" fill="currentColor"/><circle cx="37.6" cy="128" r="5" fill="currentColor"/><circle cx="37.6" cy="56" r="5" fill="currentColor"/><text x="200" y="50" font-size="13" text-anchor="start" fill="currentColor" stroke="none">all segments: 15</text><text x="200" y="78" font-size="13" text-anchor="start" fill="currentColor" stroke="none">sides: 6</text><text x="200" y="106" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">diagonals: 9</text></svg>
<figcaption>Six points, every two joined. Gold = the diagonals.</figcaption>
</figure>

Six points give ${{}^{6}C_{2}=15}$ segments. Six of them are sides. The others are [[diagonals|diagonal]]: ${15-6=9}.$

:::formula Diagonals of a polygon
$${}^{n}C_{2}-n=\frac{n(n-3)}2$$
:::

With no three points on a line, three points are the [[vertices|vertex]] of a triangle: ${{}^{6}C_{3}=20}$ triangles.

```ng-draw
id: draw-chords
title: Six points, all joined
svg: ref: notes#chords
time: 4
```

```ng-graph
id: shake-graph
title: From handshakes back to guests
x: guests | 0 | 20
y: handshakes | 0 | 200
curve: handshakes | max(0, x*(x-1)/2)
curve: counted | h
slider: h | counted handshakes | 1 | 190 | 1 | 66
preset: 45 handshakes | h=45
preset: 66 handshakes | h=66
preset: 190 handshakes | h=190
note: The crossing shows the number of guests. If it is not a whole number, someone counted wrongly.
```

```ng-numerical
id: num-diag
title: Count the diagonals
question: How many diagonals does a polygon with {{n}} sides have?
var: n | 5 | 20 | 1
answer: n*(n-3)/2
unit: diagonals
dp: 0
tol: 0.1
step: All segments between {{n}} corners: {{n}} · {{n-1}} ÷ 2 = {{n*(n-1)/2:0}}
step: Take away the {{n}} sides: **{{n*(n-3)/2:0}}** diagonals.
```

**In one breath:** Two points without order: ⁿC₂.

## Teams with conditions

*NCERT Example 18 · Exercise 6.4, Q 4–9*

From 5 boys and 4 girls a team of 2 boys and 2 girls is formed.

<figure class="fig" id="bags">
<svg viewBox="0 0 340 144" role="img" aria-label="Two bags with five and four dots, two picked from each" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="14" y="20" width="136" height="70" rx="14" stroke-opacity="0.4"/><rect x="190" y="20" width="136" height="70" rx="14" stroke-opacity="0.4"/><circle cx="34" cy="55" r="9" class="uf" fill-opacity="0.22"/><circle cx="58" cy="55" r="9" fill="#E0B400" fill-opacity="0.55"/><circle cx="82" cy="55" r="9" class="uf" fill-opacity="0.22"/><circle cx="106" cy="55" r="9" fill="#E0B400" fill-opacity="0.55"/><circle cx="130" cy="55" r="9" class="uf" fill-opacity="0.22"/><circle cx="222" cy="55" r="9" fill="#E0B400" fill-opacity="0.55"/><circle cx="246" cy="55" r="9" class="uf" fill-opacity="0.22"/><circle cx="270" cy="55" r="9" fill="#E0B400" fill-opacity="0.55"/><circle cx="294" cy="55" r="9" class="uf" fill-opacity="0.22"/><text x="82" y="14" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">5 boys</text><text x="258" y="14" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">4 girls</text><text x="170" y="60" font-size="18" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">×</text><text x="82" y="112" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">choose 2: 10</text><text x="258" y="112" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">choose 2: 6</text><text x="170" y="136" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">10 × 6 = 60 teams</text></svg>
<figcaption>Two choices, one after the other: multiply.</figcaption>
</figure>

Choose from each group on its own, then multiply. The lower numbers must add up to the team: ${2+2=4}.$ The upper numbers must add up to the group: ${5+4=9}.$

**Someone must be in:** seat them, then choose the rest. 5 subjects out of 9, two of them compulsory: ${{}^{7}C_{3}=35}.$ **Someone must be out:** take them away first. 5 out of 9 without one certain subject: ${{}^{8}C_{5}=56}.$

```ng-numerical
id: num-team
title: Two and two
question: A group has {{b}} boys and {{g}} girls. How many teams of 2 boys and 2 girls are possible?
var: b | 4 | 9 | 1
var: g | 3 | 8 | 1
answer: b*(b-1)*g*(g-1)/4
unit: teams
dp: 0
tol: 0.1
step: Boys: {{b}} · {{b-1}} ÷ 2 = {{b*(b-1)/2:0}}. Girls: {{g}} · {{g-1}} ÷ 2 = {{g*(g-1)/2:0}}.
step: One after the other, so multiply: **{{b*(b-1)*g*(g-1)/4:0}}** teams.
```

**In one breath:** Choose from each group, then multiply.

## At least, at most

*NCERT Example 21 · Miscellaneous Exercise, Q 3, 7*

Teams of 4 from 5 boys and 4 girls, with **at least 2 girls**. That means 2 or 3 or 4 girls: three cases, add.

<figure class="fig" id="least">
<svg viewBox="0 0 340 174" role="img" aria-label="Bars 5, 40, 60, 20 and 1 for 0 to 4 girls" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="34" y="121.5" width="38" height="8.5" rx="2" class="uf" fill-opacity="0.22"/><text x="53" y="115.5" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">5</text><text x="53" y="147" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">0</text><rect x="92" y="62" width="38" height="68" rx="2" class="uf" fill-opacity="0.22"/><text x="111" y="56" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">40</text><text x="111" y="147" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">1</text><rect x="150" y="28" width="38" height="102" rx="2" fill="#E0B400" fill-opacity="0.55"/><text x="169" y="22" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">60</text><text x="169" y="147" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">2</text><rect x="208" y="96" width="38" height="34" rx="2" fill="#E0B400" fill-opacity="0.55"/><text x="227" y="90" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">20</text><text x="227" y="147" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">3</text><rect x="266" y="128.3" width="38" height="1.7" rx="2" fill="#E0B400" fill-opacity="0.55"/><text x="285" y="122.3" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1</text><text x="285" y="147" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">4</text><path d="M24,130L320,130" /><text x="170" y="166" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">number of girls in the team</text><text x="268" y="30" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">60 + 20 + 1 = 81</text></svg>
<figcaption>All 126 teams, sorted by the number of girls. Gold: at least two.</figcaption>
</figure>

$$\begin{aligned}&{}^{4}C_{2}\cdot{}^{5}C_{2}+{}^{4}C_{3}\cdot{}^{5}C_{1}+{}^{4}C_{4}\cdot{}^{5}C_{0}\\&=60+20+1=81\end{aligned}$$

If only one or two cases are forbidden, count those and subtract: ${126-5-40=81}.$

:::tip The famous wrong way
“First take 2 girls to be safe, then any 2 of the other 7”: ${6\times21=126}.$ That is as many as there are teams at all! A team with girls K, L and M was counted with K, L as the safe pair, again with K, M and again with L, M. Use cases.
:::

```ng-explain
id: check-least
prompt: Same group. How many teams of 4 have at least one boy? Use the short way.
lines: 2
answer: All teams minus the teams without a boy: 126 − 1 = 125.
```

**In one breath:** At least means cases and a plus, or all minus the forbidden ones.

## A pack of cards

*NCERT Example 19 · Exercise 6.4, Q 6*

```ng-figure
id: deck
title: 52 cards in four rows
svg:
<svg viewBox="0 0 340 142" role="img" aria-label="A pack of cards as four rows of thirteen; the last three columns are gold" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="66" y="18" font-size="11" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">A</text><text x="87" y="18" font-size="11" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">2</text><text x="108" y="18" font-size="11" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3</text><text x="129" y="18" font-size="11" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">4</text><text x="150" y="18" font-size="11" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">5</text><text x="171" y="18" font-size="11" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">6</text><text x="192" y="18" font-size="11" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">7</text><text x="213" y="18" font-size="11" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">8</text><text x="234" y="18" font-size="11" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">9</text><text x="255" y="18" font-size="11" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">10</text><text x="276" y="18" font-size="11" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">J</text><text x="297" y="18" font-size="11" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">Q</text><text x="318" y="18" font-size="11" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">K</text><text x="47" y="42" font-size="10" text-anchor="end" fill="currentColor" stroke="none">spades</text><rect x="57" y="26" width="18" height="24" rx="2" stroke-opacity="0.7"/><rect x="78" y="26" width="18" height="24" rx="2" stroke-opacity="0.7"/><rect x="99" y="26" width="18" height="24" rx="2" stroke-opacity="0.7"/><rect x="120" y="26" width="18" height="24" rx="2" stroke-opacity="0.7"/><rect x="141" y="26" width="18" height="24" rx="2" stroke-opacity="0.7"/><rect x="162" y="26" width="18" height="24" rx="2" stroke-opacity="0.7"/><rect x="183" y="26" width="18" height="24" rx="2" stroke-opacity="0.7"/><rect x="204" y="26" width="18" height="24" rx="2" stroke-opacity="0.7"/><rect x="225" y="26" width="18" height="24" rx="2" stroke-opacity="0.7"/><rect x="246" y="26" width="18" height="24" rx="2" stroke-opacity="0.7"/><rect x="267" y="26" width="18" height="24" rx="2" fill="#E0B400" fill-opacity="0.55"/><rect x="288" y="26" width="18" height="24" rx="2" fill="#E0B400" fill-opacity="0.55"/><rect x="309" y="26" width="18" height="24" rx="2" fill="#E0B400" fill-opacity="0.55"/><text x="47" y="70" font-size="10" text-anchor="end" fill="currentColor" stroke="none">hearts</text><rect x="57" y="54" width="18" height="24" rx="2" class="uf" fill-opacity="0.22"/><rect x="78" y="54" width="18" height="24" rx="2" class="uf" fill-opacity="0.22"/><rect x="99" y="54" width="18" height="24" rx="2" class="uf" fill-opacity="0.22"/><rect x="120" y="54" width="18" height="24" rx="2" class="uf" fill-opacity="0.22"/><rect x="141" y="54" width="18" height="24" rx="2" class="uf" fill-opacity="0.22"/><rect x="162" y="54" width="18" height="24" rx="2" class="uf" fill-opacity="0.22"/><rect x="183" y="54" width="18" height="24" rx="2" class="uf" fill-opacity="0.22"/><rect x="204" y="54" width="18" height="24" rx="2" class="uf" fill-opacity="0.22"/><rect x="225" y="54" width="18" height="24" rx="2" class="uf" fill-opacity="0.22"/><rect x="246" y="54" width="18" height="24" rx="2" class="uf" fill-opacity="0.22"/><rect x="267" y="54" width="18" height="24" rx="2" fill="#E0B400" fill-opacity="0.55"/><rect x="288" y="54" width="18" height="24" rx="2" fill="#E0B400" fill-opacity="0.55"/><rect x="309" y="54" width="18" height="24" rx="2" fill="#E0B400" fill-opacity="0.55"/><text x="47" y="98" font-size="10" text-anchor="end" fill="currentColor" stroke="none">diamonds</text><rect x="57" y="82" width="18" height="24" rx="2" class="uf" fill-opacity="0.22"/><rect x="78" y="82" width="18" height="24" rx="2" class="uf" fill-opacity="0.22"/><rect x="99" y="82" width="18" height="24" rx="2" class="uf" fill-opacity="0.22"/><rect x="120" y="82" width="18" height="24" rx="2" class="uf" fill-opacity="0.22"/><rect x="141" y="82" width="18" height="24" rx="2" class="uf" fill-opacity="0.22"/><rect x="162" y="82" width="18" height="24" rx="2" class="uf" fill-opacity="0.22"/><rect x="183" y="82" width="18" height="24" rx="2" class="uf" fill-opacity="0.22"/><rect x="204" y="82" width="18" height="24" rx="2" class="uf" fill-opacity="0.22"/><rect x="225" y="82" width="18" height="24" rx="2" class="uf" fill-opacity="0.22"/><rect x="246" y="82" width="18" height="24" rx="2" class="uf" fill-opacity="0.22"/><rect x="267" y="82" width="18" height="24" rx="2" fill="#E0B400" fill-opacity="0.55"/><rect x="288" y="82" width="18" height="24" rx="2" fill="#E0B400" fill-opacity="0.55"/><rect x="309" y="82" width="18" height="24" rx="2" fill="#E0B400" fill-opacity="0.55"/><text x="47" y="126" font-size="10" text-anchor="end" fill="currentColor" stroke="none">clubs</text><rect x="57" y="110" width="18" height="24" rx="2" stroke-opacity="0.7"/><rect x="78" y="110" width="18" height="24" rx="2" stroke-opacity="0.7"/><rect x="99" y="110" width="18" height="24" rx="2" stroke-opacity="0.7"/><rect x="120" y="110" width="18" height="24" rx="2" stroke-opacity="0.7"/><rect x="141" y="110" width="18" height="24" rx="2" stroke-opacity="0.7"/><rect x="162" y="110" width="18" height="24" rx="2" stroke-opacity="0.7"/><rect x="183" y="110" width="18" height="24" rx="2" stroke-opacity="0.7"/><rect x="204" y="110" width="18" height="24" rx="2" stroke-opacity="0.7"/><rect x="225" y="110" width="18" height="24" rx="2" stroke-opacity="0.7"/><rect x="246" y="110" width="18" height="24" rx="2" stroke-opacity="0.7"/><rect x="267" y="110" width="18" height="24" rx="2" fill="#E0B400" fill-opacity="0.55"/><rect x="288" y="110" width="18" height="24" rx="2" fill="#E0B400" fill-opacity="0.55"/><rect x="309" y="110" width="18" height="24" rx="2" fill="#E0B400" fill-opacity="0.55"/></svg>
caption: 4 suits of 13 cards. 26 are red. Gold: the 12 face cards.
part: 122, 54 | One suit | 13 cards of the same sign; hearts and diamonds are red.
part: 317, 94 | Face cards | Jack, queen and king of each suit: 3 × 4 = 12.
part: 66, 94 | Aces | One in each suit: 4 in the pack. They are not face cards.
```

Choose 3 cards. All ways: ${{}^{52}C_{3}=22100}.$

- All of one suit: choose the suit, then the cards: ${4\cdot{}^{13}C_{3}=1144}.$
- Three different suits: ${{}^{4}C_{3}\cdot13^3=8788}.$
- Exactly one ace: ${{}^{4}C_{1}\cdot{}^{48}C_{2}=4512}.$ The other two come from the 48 cards **without** aces.
- All of one colour: ${2\cdot{}^{26}C_{3}=5200}.$

```ng-video
id: video-deck
title: How many ways can you arrange a deck of cards? - Yannay Khaikin
youtube: https://www.youtube.com/watch?v=uNS1QvDzCVw
channel: TED-Ed
note: Then say in one line why 52! is a permutation, while a hand of 3 cards is a combination.
```

```ng-explain
id: check-cards
prompt: How many hands of 3 cards consist of face cards only? How many of two red cards and one black card?
lines: 3
answer: Face cards: ¹²C₃ = 220. Two red, one black: ²⁶C₂ · 26 = 325 · 26 = 8450.
```

**In one breath:** A hand is a set: choose by suit, colour or kind, and multiply.

## First choose, then arrange

*NCERT Example 20 · Miscellaneous Exercise, Q 1, 2, 6*

How many words with 2 different vowels and 2 different consonants can be made from the letters of PICTURE?

1. **Choose** the vowels: 2 of 3, ${{}^{3}C_{2}=3}.$
2. **Choose** the consonants: 2 of 4, ${{}^{4}C_{2}=6}.$
3. **Arrange** the four chosen letters: ${4!=24}.$

Together ${3\times6\times24=432}.$

:::tip The last step is easy to forget
18 is only the number of *letter sets*. In a word, order counts.
:::

```ng-explain
id: check-choose
prompt: Three of 6 songs are chosen and played one after the other. Count in two ways.
lines: 2
answer: Choose, then arrange: ⁶C₃ · 3! = 20 · 6 = 120. Straight: ⁶P₃ = 6 · 5 · 4 = 120.
```

**In one breath:** Selection first, order second, multiply.

## Which place in the dictionary?

*NCERT Example 22 · Miscellaneous Exercise, Q 4*

All words from the letters of RAIN are written in the order of a dictionary. Which place has RAIN? Sort the letters: A, I, N, R.

<figure class="fig" id="shelf">
<svg viewBox="0 0 340 118" role="img" aria-label="Four groups of six words by first letter; the nineteenth is gold" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="10" y="24" width="10" height="50" rx="1" class="uf" fill-opacity="0.22"/><rect x="22" y="24" width="10" height="50" rx="1" class="uf" fill-opacity="0.22"/><rect x="34" y="24" width="10" height="50" rx="1" class="uf" fill-opacity="0.22"/><rect x="46" y="24" width="10" height="50" rx="1" class="uf" fill-opacity="0.22"/><rect x="58" y="24" width="10" height="50" rx="1" class="uf" fill-opacity="0.22"/><rect x="70" y="24" width="10" height="50" rx="1" class="uf" fill-opacity="0.22"/><text x="45" y="92" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">A …</text><text x="45" y="110" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">1 to 6</text><rect x="92" y="24" width="10" height="50" rx="1" class="uf" fill-opacity="0.22"/><rect x="104" y="24" width="10" height="50" rx="1" class="uf" fill-opacity="0.22"/><rect x="116" y="24" width="10" height="50" rx="1" class="uf" fill-opacity="0.22"/><rect x="128" y="24" width="10" height="50" rx="1" class="uf" fill-opacity="0.22"/><rect x="140" y="24" width="10" height="50" rx="1" class="uf" fill-opacity="0.22"/><rect x="152" y="24" width="10" height="50" rx="1" class="uf" fill-opacity="0.22"/><text x="127" y="92" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">I …</text><text x="127" y="110" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">7 to 12</text><rect x="174" y="24" width="10" height="50" rx="1" class="uf" fill-opacity="0.22"/><rect x="186" y="24" width="10" height="50" rx="1" class="uf" fill-opacity="0.22"/><rect x="198" y="24" width="10" height="50" rx="1" class="uf" fill-opacity="0.22"/><rect x="210" y="24" width="10" height="50" rx="1" class="uf" fill-opacity="0.22"/><rect x="222" y="24" width="10" height="50" rx="1" class="uf" fill-opacity="0.22"/><rect x="234" y="24" width="10" height="50" rx="1" class="uf" fill-opacity="0.22"/><text x="209" y="92" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">N …</text><text x="209" y="110" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">13 to 18</text><rect x="256" y="24" width="10" height="50" rx="1" fill="#E0B400" fill-opacity="0.55"/><rect x="268" y="24" width="10" height="50" rx="1" stroke-opacity="0.4"/><rect x="280" y="24" width="10" height="50" rx="1" stroke-opacity="0.4"/><rect x="292" y="24" width="10" height="50" rx="1" stroke-opacity="0.4"/><rect x="304" y="24" width="10" height="50" rx="1" stroke-opacity="0.4"/><rect x="316" y="24" width="10" height="50" rx="1" stroke-opacity="0.4"/><text x="291" y="92" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">R …</text><text x="291" y="110" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">19 to 24</text><text x="261" y="16" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">RAIN</text></svg>
<figcaption>Four shelves of six words. RAIN opens the last one.</figcaption>
</figure>

Before R come three shelves of ${3!=6}$ words, 18 in all. After R the smallest order of the rest is AIN. So RAIN is number **19**.

With equal letters the shelves have different sizes. INDIA, letters A, D, I, I, N: beginning with A there are ${\frac{4!}{2!}=12}$ words, with D also 12, with I (one I left) ${4!=24}.$

```ng-explain
id: check-dictionary
prompt: In the list for INDIA, what is the 49th word?
lines: 2
answer: A 12, D 12, I 24: together 48. The 49th is the first with N: NADII.
```

**In one breath:** Count whole shelves first, then go into the right one.

## Which tool?

*NCERT, the whole chapter*

<figure class="fig" id="tool">
<svg viewBox="0 0 340 202" role="img" aria-label="Decision chart: order, then repetition" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="92" y="8" width="156" height="34" rx="8" class="uf" fill-opacity="0.22"/><text x="170" y="30" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">Does order matter?</text><path d="M130,42L84,74" class="u" stroke-width="2"/><path d="M214,42L280,74" class="u" stroke-width="2"/><text x="82" y="58" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">yes</text><text x="268" y="58" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">no</text><rect x="12" y="76" width="140" height="36" rx="8" class="uf" fill-opacity="0.22"/><text x="82" y="99" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">May things repeat?</text><rect x="222" y="76" width="108" height="36" rx="8" fill="#E0B400" fill-opacity="0.55"/><text x="276" y="99" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">choose: ⁿCᵣ</text><path d="M50,112L42,150" class="u" stroke-width="2"/><path d="M116,112L130,150" class="u" stroke-width="2"/><text x="26" y="134" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">yes</text><text x="142" y="134" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">no</text><rect x="6" y="152" width="76" height="36" rx="8" fill="#E0B400" fill-opacity="0.55"/><text x="44" y="175" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">nʳ</text><rect x="92" y="152" width="82" height="36" rx="8" fill="#E0B400" fill-opacity="0.55"/><text x="133" y="175" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">ⁿPᵣ</text><rect x="186" y="146" width="148" height="48" rx="8" fill="#E0B400" fill-opacity="0.55"/><text x="260" y="167" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">some look alike:</text><text x="260" y="183" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">n! ÷ p! ÷ q!</text></svg>
<figcaption>Two questions lead to the tool.</figcaption>
</figure>

```ng-fill
id: tool-fill
title: The question says … you write …
cols: The question says | You write
row: codes, digits may repeat | [[${n^r}$]]
row: medals, offices, seats | [[${{}^{n}P_{r}}$]]
row: all in a row | [[${n!}$]]
row: letters, some equal | [[${\dfrac{n!}{p!\,q!}}$]]
row: team, hand, subset | [[${{}^{n}C_{r}}$]]
row: always together | [[parcel, then open it]]
row: no two together | [[gaps]]
row: at least, at most | [[cases, or all − rest]]
```

:::tip Check yourself with small numbers
Not sure of your plan? Try it with 3 or 4 things and write the list.
:::

```ng-explain
id: check-tool
prompt: 10 people. Count (i) three medals, (ii) three helpers, (iii) three prizes that may all go to the same person.
lines: 3
answer: (i) 10 · 9 · 8 = 720, (ii) 720 ÷ 6 = 120, (iii) 10³ = 1000.
```

**In one breath:** Order? Repetition? Equal things? Then the formula chooses itself.

## Six answers

*Back to the first section*

1. ${10\cdot9\cdot8=720}$ codes. With repeated digits allowed there would be 1000.
2. ${{}^{10}C_{2}=45}$ handshakes, not 90.
3. No. In a lock 3-1-4 and 4-1-3 are different, so order counts. It should be a *permutation lock*, and since digits may repeat, not even that.
4. ${\frac{6!}{3!\,2!}=60}.$
5. Almost certainly not. There are ${52!\approx8\times10^{67}}$ orders. See the first famous problem on the Sheets page.
6. Equally many: ${{}^{10}C_{3}={}^{10}C_{7}=120}.$

```ng-explain
id: six-final
prompt: Compare with your guesses. Which one surprised you most? Write the reason in one sentence.
lines: 2
answer: Many people guess 90 for the handshakes, because each of the ten shakes 9 hands. But every handshake has two hands in it, so it was counted twice.
```

**In one breath:** How many choices at each step, and does the order matter?
