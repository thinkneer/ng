# Ch 13 · Probability

You wake behind closed curtains. Your phone buzzes: *the school bus is late.* Did it rain in the night? You have not looked outside, and yet you now know something about the sky. This chapter puts a number on that. One question runs through all of it: ***of what is still possible, what share is mine?***

*Read beside the book:* [NCERT Mathematics Part II, Chapter 13](https://ncert.nic.in/textbook.php?lemh2=7-7).

:::tip You need from earlier
- **[[Sample space|sample-space]] and events:** list every [[outcome]], then count the ones you want (Class 11, Probability).
- **"Or" and "not":** $P(A\cup B)=P(A)+P(B)-P(A\cap B)$ and $P(A')=1-P(A)$ (Class 11).
- **Choosing together:** ${}^nC_r$ ways (Class 11, Permutations and Combinations).
- **Sum of an endless G.P.:** $\dfrac{a}{1-r}$ for $|r|<1$ (Class 11, Sequences and Series). Used once.
:::

This is Unit VI on its own, 8 marks. A Bayes' theorem question, often as a case study, comes almost every year.

## A hundred mornings

*NCERT 13.1, 13.2 · the idea before the formula*

Here are 100 school mornings from a made-up diary. It rained on 30. On rainy mornings the bus was late 4 times in 10; on dry ones, 1 time in 10.

```ng-figure
id: ch13-mornings
title: A hundred mornings
svg: <svg viewBox="0 0 300 226" role="img" aria-label="One hundred mornings as squares: 30 rainy, 12 of them late; 70 dry, 7 of them late" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="63.5" y="180.5" width="14" height="14" rx="3" fill="#E0B400" stroke="none"/><rect x="63.5" y="163.5" width="14" height="14" rx="3" fill="#E0B400" stroke="none"/><rect x="63.5" y="146.5" width="14" height="14" rx="3" fill="#E0B400" stroke="none"/><rect x="63.5" y="129.5" width="14" height="14" rx="3" fill="#E0B400" stroke="none"/><rect x="63.5" y="112.5" width="14" height="14" class="uf" rx="3" fill-opacity="0.35" stroke="none"/><rect x="63.5" y="95.5" width="14" height="14" class="uf" rx="3" fill-opacity="0.35" stroke="none"/><rect x="63.5" y="78.5" width="14" height="14" class="uf" rx="3" fill-opacity="0.35" stroke="none"/><rect x="63.5" y="61.5" width="14" height="14" class="uf" rx="3" fill-opacity="0.35" stroke="none"/><rect x="63.5" y="44.5" width="14" height="14" class="uf" rx="3" fill-opacity="0.35" stroke="none"/><rect x="63.5" y="27.5" width="14" height="14" class="uf" rx="3" fill-opacity="0.35" stroke="none"/><rect x="80.5" y="180.5" width="14" height="14" rx="3" fill="#E0B400" stroke="none"/><rect x="80.5" y="163.5" width="14" height="14" rx="3" fill="#E0B400" stroke="none"/><rect x="80.5" y="146.5" width="14" height="14" rx="3" fill="#E0B400" stroke="none"/><rect x="80.5" y="129.5" width="14" height="14" rx="3" fill="#E0B400" stroke="none"/><rect x="80.5" y="112.5" width="14" height="14" class="uf" rx="3" fill-opacity="0.35" stroke="none"/><rect x="80.5" y="95.5" width="14" height="14" class="uf" rx="3" fill-opacity="0.35" stroke="none"/><rect x="80.5" y="78.5" width="14" height="14" class="uf" rx="3" fill-opacity="0.35" stroke="none"/><rect x="80.5" y="61.5" width="14" height="14" class="uf" rx="3" fill-opacity="0.35" stroke="none"/><rect x="80.5" y="44.5" width="14" height="14" class="uf" rx="3" fill-opacity="0.35" stroke="none"/><rect x="80.5" y="27.5" width="14" height="14" class="uf" rx="3" fill-opacity="0.35" stroke="none"/><rect x="97.5" y="180.5" width="14" height="14" rx="3" fill="#E0B400" stroke="none"/><rect x="97.5" y="163.5" width="14" height="14" rx="3" fill="#E0B400" stroke="none"/><rect x="97.5" y="146.5" width="14" height="14" rx="3" fill="#E0B400" stroke="none"/><rect x="97.5" y="129.5" width="14" height="14" rx="3" fill="#E0B400" stroke="none"/><rect x="97.5" y="112.5" width="14" height="14" class="uf" rx="3" fill-opacity="0.35" stroke="none"/><rect x="97.5" y="95.5" width="14" height="14" class="uf" rx="3" fill-opacity="0.35" stroke="none"/><rect x="97.5" y="78.5" width="14" height="14" class="uf" rx="3" fill-opacity="0.35" stroke="none"/><rect x="97.5" y="61.5" width="14" height="14" class="uf" rx="3" fill-opacity="0.35" stroke="none"/><rect x="97.5" y="44.5" width="14" height="14" class="uf" rx="3" fill-opacity="0.35" stroke="none"/><rect x="97.5" y="27.5" width="14" height="14" class="uf" rx="3" fill-opacity="0.35" stroke="none"/><rect x="120.5" y="180.5" width="14" height="14" rx="3" fill="#E0B400" stroke="none"/><rect x="120.5" y="163.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="120.5" y="146.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="120.5" y="129.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="120.5" y="112.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="120.5" y="95.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="120.5" y="78.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="120.5" y="61.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="120.5" y="44.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="120.5" y="27.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="137.5" y="180.5" width="14" height="14" rx="3" fill="#E0B400" stroke="none"/><rect x="137.5" y="163.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="137.5" y="146.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="137.5" y="129.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="137.5" y="112.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="137.5" y="95.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="137.5" y="78.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="137.5" y="61.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="137.5" y="44.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="137.5" y="27.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="154.5" y="180.5" width="14" height="14" rx="3" fill="#E0B400" stroke="none"/><rect x="154.5" y="163.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="154.5" y="146.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="154.5" y="129.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="154.5" y="112.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="154.5" y="95.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="154.5" y="78.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="154.5" y="61.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="154.5" y="44.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="154.5" y="27.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="171.5" y="180.5" width="14" height="14" rx="3" fill="#E0B400" stroke="none"/><rect x="171.5" y="163.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="171.5" y="146.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="171.5" y="129.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="171.5" y="112.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="171.5" y="95.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="171.5" y="78.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="171.5" y="61.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="171.5" y="44.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="171.5" y="27.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="188.5" y="180.5" width="14" height="14" rx="3" fill="#E0B400" stroke="none"/><rect x="188.5" y="163.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="188.5" y="146.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="188.5" y="129.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="188.5" y="112.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="188.5" y="95.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="188.5" y="78.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="188.5" y="61.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="188.5" y="44.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="188.5" y="27.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="205.5" y="180.5" width="14" height="14" rx="3" fill="#E0B400" stroke="none"/><rect x="205.5" y="163.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="205.5" y="146.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="205.5" y="129.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="205.5" y="112.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="205.5" y="95.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="205.5" y="78.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="205.5" y="61.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="205.5" y="44.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="205.5" y="27.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="222.5" y="180.5" width="14" height="14" rx="3" fill="#E0B400" stroke="none"/><rect x="222.5" y="163.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="222.5" y="146.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="222.5" y="129.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="222.5" y="112.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="222.5" y="95.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="222.5" y="78.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="222.5" y="61.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="222.5" y="44.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><rect x="222.5" y="27.5" width="14" height="14" rx="3" stroke-width="0.8" opacity="0.6"/><text x="87.5" y="17" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">30 rainy</text><text x="178.5" y="17" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">70 dry</text><text x="56" y="166" text-anchor="end" font-size="12" fill="currentColor" stroke="none">12 late</text><text x="244" y="191.5" text-anchor="start" font-size="12" fill="currentColor" stroke="none">7 late</text><rect x="82" y="207" width="12" height="12" rx="3" fill="#E0B400" stroke="none"/><text x="100" y="217" text-anchor="start" font-size="12" fill="currentColor" stroke="none">gold: the bus was late</text></svg>
caption: Each square is one morning. Gold: the bus was late.
part: 76, 78 | Rain, bus on time | 18 mornings.
part: 88, 162 | Rain and late | 12 mornings: 4 in 10 of the rainy ones.
part: 178, 86 | Dry, bus on time | 63 mornings.
part: 178, 187 | Dry and late | 7 mornings: 1 in 10 of the dry ones.
```

Before the phone buzzes, the [[probability]] of rain is $\frac{30}{100}$. After it buzzes, 81 of the 100 mornings are no longer possible. Only the 19 gold ones are left, and 12 of those are rainy.

$$P(\text{rain, if late})=\frac{12}{19}\approx0.63$$

Nothing happened to the weather. Your *knowledge* changed, so the whole you compare with became smaller.

```ng-fill
id: fill-mornings
title: Count the mornings
cols: Told that | Chance of | Count
row: nothing | a late bus | [[$\dfrac{19}{100}$]]
row: it rained | a late bus | [[$\dfrac{12}{30}$]]
row: the bus is late | rain | [[$\dfrac{12}{19}$]]
row: the bus is on time | rain | [[$\dfrac{18}{81}$]]
```

**In one breath:** A clue throws away part of the sample space. Probability after a clue is your share of the part that is left.

## The clue becomes the new whole

*NCERT 13.2, Definition 1 · Exercise 13.1*

Let $F$ be the [[event]] you were told, $E$ the event you ask about. Inside $F$, the only way $E$ can happen is $E\cap F$. This share is the [[conditional probability|conditional-probability]] of $E$ given $F$, written $P(E|F)$.

:::formula Conditional probability
$$P(E|F)=\frac{P(E\cap F)}{P(F)},\qquad P(F)\ne0$$
For [[equally likely|equally-likely]] outcomes: $P(E|F)=\dfrac{n(E\cap F)}{n(F)}$
:::

If $P(F)=0$ there is nothing left to take a share of, and $P(E|F)$ is *not defined*.

:::skeleton Worked example: a smaller sample space (2 marks)
*A die is thrown twice and the sum is 9 or more. Find the probability that a 5 has appeared at least once.*

$F$ (sum is 9 or more) has the outcomes $(3,6),(4,5),(5,4),(6,3),$ $(4,6),(5,5),(6,4),$ $(5,6),(6,5),(6,6)$. So $n(F)=10$ [1]

$E\cap F$ (a 5 as well): $(4,5),(5,4),(5,5),(5,6),(6,5)$. So $n(E\cap F)=5$

$$P(E|F)=\frac{5}{10}=\boxed{\frac12}$$

Formula and answer [1]
:::

<figure class="fig" id="ch13-reduced-space">
<svg viewBox="0 0 326 218" role="img" aria-label="36 outcomes of two throws; the ten with sum 9 or more are ringed, five of them, those showing a 5, are gold" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><text x="40" y="194" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">1</text><text x="20" y="176" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">1</text><circle cx="40" cy="172" r="2.6" fill="currentColor" stroke="none" opacity="0.4"/><circle cx="40" cy="146" r="2.6" fill="currentColor" stroke="none" opacity="0.4"/><circle cx="40" cy="120" r="2.6" fill="currentColor" stroke="none" opacity="0.4"/><circle cx="40" cy="94" r="2.6" fill="currentColor" stroke="none" opacity="0.4"/><circle cx="40" cy="68" r="2.6" fill="currentColor" stroke="none" opacity="0.4"/><circle cx="40" cy="42" r="2.6" fill="currentColor" stroke="none" opacity="0.4"/><text x="66" y="194" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">2</text><text x="20" y="150" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">2</text><circle cx="66" cy="172" r="2.6" fill="currentColor" stroke="none" opacity="0.4"/><circle cx="66" cy="146" r="2.6" fill="currentColor" stroke="none" opacity="0.4"/><circle cx="66" cy="120" r="2.6" fill="currentColor" stroke="none" opacity="0.4"/><circle cx="66" cy="94" r="2.6" fill="currentColor" stroke="none" opacity="0.4"/><circle cx="66" cy="68" r="2.6" fill="currentColor" stroke="none" opacity="0.4"/><circle cx="66" cy="42" r="2.6" fill="currentColor" stroke="none" opacity="0.4"/><text x="92" y="194" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">3</text><text x="20" y="124" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">3</text><circle cx="92" cy="172" r="2.6" fill="currentColor" stroke="none" opacity="0.4"/><circle cx="92" cy="146" r="2.6" fill="currentColor" stroke="none" opacity="0.4"/><circle cx="92" cy="120" r="2.6" fill="currentColor" stroke="none" opacity="0.4"/><circle cx="92" cy="94" r="2.6" fill="currentColor" stroke="none" opacity="0.4"/><circle cx="92" cy="68" r="2.6" fill="currentColor" stroke="none" opacity="0.4"/><circle cx="92" cy="42" r="8" class="u" stroke-width="1.8" fill="none"/><text x="118" y="194" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">4</text><text x="20" y="98" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">4</text><circle cx="118" cy="172" r="2.6" fill="currentColor" stroke="none" opacity="0.4"/><circle cx="118" cy="146" r="2.6" fill="currentColor" stroke="none" opacity="0.4"/><circle cx="118" cy="120" r="2.6" fill="currentColor" stroke="none" opacity="0.4"/><circle cx="118" cy="94" r="2.6" fill="currentColor" stroke="none" opacity="0.4"/><circle cx="118" cy="68" r="8" class="u" stroke-width="1.8" fill="#E0B400"/><circle cx="118" cy="42" r="8" class="u" stroke-width="1.8" fill="none"/><text x="144" y="194" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">5</text><text x="20" y="72" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">5</text><circle cx="144" cy="172" r="2.6" fill="currentColor" stroke="none" opacity="0.4"/><circle cx="144" cy="146" r="2.6" fill="currentColor" stroke="none" opacity="0.4"/><circle cx="144" cy="120" r="2.6" fill="currentColor" stroke="none" opacity="0.4"/><circle cx="144" cy="94" r="8" class="u" stroke-width="1.8" fill="#E0B400"/><circle cx="144" cy="68" r="8" class="u" stroke-width="1.8" fill="#E0B400"/><circle cx="144" cy="42" r="8" class="u" stroke-width="1.8" fill="#E0B400"/><text x="170" y="194" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">6</text><text x="20" y="46" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">6</text><circle cx="170" cy="172" r="2.6" fill="currentColor" stroke="none" opacity="0.4"/><circle cx="170" cy="146" r="2.6" fill="currentColor" stroke="none" opacity="0.4"/><circle cx="170" cy="120" r="8" class="u" stroke-width="1.8" fill="none"/><circle cx="170" cy="94" r="8" class="u" stroke-width="1.8" fill="none"/><circle cx="170" cy="68" r="8" class="u" stroke-width="1.8" fill="#E0B400"/><circle cx="170" cy="42" r="8" class="u" stroke-width="1.8" fill="none"/><text x="105" y="212" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">first throw</text><circle cx="212" cy="60" r="8" class="u" stroke-width="1.8"/><text x="226" y="64" text-anchor="start" font-size="11" fill="currentColor" stroke="none">sum is 9 or more</text><text x="226" y="79" text-anchor="start" font-size="11" fill="currentColor" stroke="none">10 outcomes</text><circle cx="212" cy="112" r="8" class="u" stroke-width="1.8" fill="#E0B400"/><text x="226" y="116" text-anchor="start" font-size="11" fill="currentColor" stroke="none">and shows a 5</text><text x="226" y="131" text-anchor="start" font-size="11" fill="currentColor" stroke="none">5 outcomes</text><text x="8" y="107" font-size="11" text-anchor="middle" fill="currentColor" stroke="none" transform="rotate(-90 8 107)">second</text></svg>
<figcaption>The clue throws away every small dot. Of the ten ringed outcomes left, five (gold) show a 5.</figcaption>
</figure>

Before the clue, the chance of at least one 5 was $\dfrac{11}{36}\approx0.31.$ The dice are the same. The clue raised it.

```ng-mnemonic
id: given-goes-down
title: Which event goes in the denominator?
trick: **Given goes down**
meaning: In $P(E\mid F)$ the event after the bar is the one that is known; it goes **down** into the denominator: $\dfrac{P(E\cap F)}{P(F)}$.
meaning: So $P(E\mid F)$ and $P(F\mid E)$ have different denominators and are different numbers in general.
prompt: In P(E | F), which probability is in the denominator?
```

:::tip Two directions, two numbers
On the 100 mornings $P(\text{late}|\text{rain})=\dfrac{12}{30}$ but $P(\text{rain}|\text{late})=\dfrac{12}{19}$. Same 12 on top, different wholes below. Say in words which event is *known* before you write a fraction.
:::

```ng-fill
id: fill-given-one-die
title: One throw of a die: count inside F
cols: Told that (F) | Chance of (E) | $P(E\mid F)$
row: more than 2 | even | [[$\dfrac24=\dfrac12$]]
row: even | more than 2 | [[$\dfrac23$]]
row: prime | odd | [[$\dfrac23$]]
row: odd | a six | [[$0$]]
```

**In one breath:** The known event goes in the denominator; the overlap goes on top.

## Read the clue word by word

*NCERT Example 2 · Exercise 13.1, Question 12*

A family has three children, and each is equally likely to be a girl or a boy. What is the chance that all three are girls? It depends on exactly what you were told.

<figure class="fig" id="ch13-three-children">
<svg viewBox="0 0 320 130" role="img" aria-label="Eight families of three children. Told at least one girl, seven remain and one is GGG. Told the eldest is a girl, four remain and one is GGG" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><text x="8" y="20" text-anchor="start" font-size="12" fill="currentColor" stroke="none">told: at least one girl</text><rect x="8" y="30" width="33" height="26" rx="5" fill="#E0B400" fill-opacity="1" stroke-width="1.6"/><text x="24.5" y="48" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">GGG</text><rect x="47" y="30" width="33" height="26" rx="5" fill="#E0B400" fill-opacity="0" stroke-width="1.6"/><text x="63.5" y="48" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">GGB</text><rect x="86" y="30" width="33" height="26" rx="5" fill="#E0B400" fill-opacity="0" stroke-width="1.6"/><text x="102.5" y="48" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">GBG</text><rect x="125" y="30" width="33" height="26" rx="5" fill="#E0B400" fill-opacity="0" stroke-width="1.6"/><text x="141.5" y="48" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">BGG</text><rect x="164" y="30" width="33" height="26" rx="5" fill="#E0B400" fill-opacity="0" stroke-width="1.6"/><text x="180.5" y="48" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">GBB</text><rect x="203" y="30" width="33" height="26" rx="5" fill="#E0B400" fill-opacity="0" stroke-width="1.6"/><text x="219.5" y="48" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">BGB</text><rect x="242" y="30" width="33" height="26" rx="5" fill="#E0B400" fill-opacity="0" stroke-width="1.6"/><text x="258.5" y="48" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">BBG</text><rect x="281" y="30" width="33" height="26" rx="5" stroke-dasharray="3 3" opacity="0.4"/><text x="297.5" y="48" text-anchor="middle" font-size="12" opacity="0.4" fill="currentColor" stroke="none">BBB</text><text x="8" y="86" text-anchor="start" font-size="12" fill="currentColor" stroke="none">told: the eldest is a girl</text><rect x="8" y="96" width="33" height="26" rx="5" fill="#E0B400" fill-opacity="1" stroke-width="1.6"/><text x="24.5" y="114" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">GGG</text><rect x="47" y="96" width="33" height="26" rx="5" fill="#E0B400" fill-opacity="0" stroke-width="1.6"/><text x="63.5" y="114" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">GGB</text><rect x="86" y="96" width="33" height="26" rx="5" fill="#E0B400" fill-opacity="0" stroke-width="1.6"/><text x="102.5" y="114" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">GBG</text><rect x="125" y="96" width="33" height="26" rx="5" stroke-dasharray="3 3" opacity="0.4"/><text x="141.5" y="114" text-anchor="middle" font-size="12" opacity="0.4" fill="currentColor" stroke="none">BGG</text><rect x="164" y="96" width="33" height="26" rx="5" fill="#E0B400" fill-opacity="0" stroke-width="1.6"/><text x="180.5" y="114" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">GBB</text><rect x="203" y="96" width="33" height="26" rx="5" stroke-dasharray="3 3" opacity="0.4"/><text x="219.5" y="114" text-anchor="middle" font-size="12" opacity="0.4" fill="currentColor" stroke="none">BGB</text><rect x="242" y="96" width="33" height="26" rx="5" stroke-dasharray="3 3" opacity="0.4"/><text x="258.5" y="114" text-anchor="middle" font-size="12" opacity="0.4" fill="currentColor" stroke="none">BBG</text><rect x="281" y="96" width="33" height="26" rx="5" stroke-dasharray="3 3" opacity="0.4"/><text x="297.5" y="114" text-anchor="middle" font-size="12" opacity="0.4" fill="currentColor" stroke="none">BBB</text><text x="312" y="20" text-anchor="end" font-size="12" font-weight="700" fill="currentColor" stroke="none">1 of 7</text><text x="312" y="86" text-anchor="end" font-size="12" font-weight="700" fill="currentColor" stroke="none">1 of 4</text></svg>
<figcaption>Letters in order of age, eldest first. Dashed families are ruled out by the clue.</figcaption>
</figure>

"At least one is a girl" removes only $BBB$: the answer is $\dfrac17$. "The *eldest* is a girl" removes four families: the answer is $\dfrac14$. The second clue points at one particular child, so it says more.

```ng-fill
id: fill-two-coins
title: Two coins: both heads, given…
cols: The clue | What is left | Chance of HH
row: at least one head | [[HH, HT, TH]] | [[$\dfrac13$]]
row: the first is a head | [[HH, HT]] | [[$\dfrac12$]]
row: at least one tail | [[HT, TH, TT]] | [[$0$]]
```

**In one breath:** Write down the outcomes the clue leaves alive. "At least one" and "the first one" leave different lists.

## Inside the clue, the old rules hold

*NCERT 13.2.1, Properties 1 to 3*

$F$ is now the whole, so everything you know about probability works inside it, with "given $F$" written after every event.

:::formula Rules given F
$P(S|F)=P(F|F)=1$

$P(E'|F)=1-P(E|F)$

$$\begin{aligned}P((A\cup B)|F)&=P(A|F)+P(B|F)\\&\quad-P((A\cap B)|F)\end{aligned}$$
:::

A card is drawn from cards numbered 1 to 20, and you are told that the number is more than 10. Let $A$: a multiple of 3 (12, 15, 18) and $B$: a multiple of 4 (12, 16, 20). Among the ten cards left,

$$P((A\cup B)|F)=\frac{3}{10}+\frac{3}{10}-\frac{1}{10}=\frac12$$

:::tip Only the first event turns over
$P(E'|F)=1-P(E|F)$ is a law. $P(E|F')=1-P(E|F)$ is not. On our mornings $P(\text{late}|\text{rain})=0.4$, yet $P(\text{late}|\text{dry})$ is $0.1$, not $0.6.$
:::

```ng-numerical
id: num-union-given
title: A union, given F
question: $P(A\mid F)={{a}}$, $P(B\mid F)={{b}}$ and $P((A\cap B)\mid F)={{c}}$. Find the probability of neither $A$ nor $B$, given $F$.
var: a | 0.3 | 0.5 | 0.1
var: b | 0.2 | 0.4 | 0.1
var: c | 0.05 | 0.15 | 0.05
answer: 1-a-b+c
dp: 2
tol: 0.5
step: $P((A\cup B)\mid F)={{a}}+{{b}}-{{c}}={{a+b-c:2}}$
step: Neither is the complement, still given $F$: $1-{{a+b-c:2}}=$ **{{1-a-b+c:2}}**
```

**In one breath:** Condition everything on the same $F$ and the old addition and complement rules work unchanged.

## When outcomes are not equally likely

*NCERT Example 7 · Exercise 13.1, Question 15*

A die is thrown. If it shows 1 or 2, you draw one of five cards numbered 1 to 5. Otherwise you toss a coin. There are seven endings, but they do not have equal chances, so you may not count them. [[Multiply along each branch|tree-diagram]] first.

<figure class="fig" id="ch13-unequal-tree">
<svg viewBox="0 0 320 190" role="img" aria-label="Tree: a die shows 1 or 2 with chance one third, then one of five cards, one fifteenth each; otherwise a coin, head one third, tail one third" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="16" cy="100" r="3.4" fill="currentColor" stroke="none"/><path d="M20,98L92,48M20,102L92,152" class="u" stroke-width="1.8"/><text x="44" y="62" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">1/3</text><text x="44" y="148" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">2/3</text><text x="98" y="47" text-anchor="start" font-size="12" fill="currentColor" stroke="none">1 or 2</text><text x="98" y="157" text-anchor="start" font-size="12" fill="currentColor" stroke="none">3 to 6</text><path d="M136,43L206,16" stroke-width="1" opacity="0.6"/><text x="212" y="20" text-anchor="start" font-size="12" fill="currentColor" stroke="none">card 1</text><text x="312" y="20" text-anchor="end" font-size="12" fill="currentColor" stroke="none">1/15</text><path d="M136,43L206,33" stroke-width="1" opacity="0.6"/><text x="212" y="37" text-anchor="start" font-size="12" fill="currentColor" stroke="none">card 2</text><text x="312" y="37" text-anchor="end" font-size="12" fill="currentColor" stroke="none">1/15</text><path d="M136,43L206,50" stroke-width="1" opacity="0.6"/><text x="212" y="54" text-anchor="start" font-size="12" fill="currentColor" stroke="none">card 3</text><text x="312" y="54" text-anchor="end" font-size="12" fill="currentColor" stroke="none">1/15</text><path d="M136,43L206,67" stroke-width="1" opacity="0.6"/><text x="212" y="71" text-anchor="start" font-size="12" fill="currentColor" stroke="none">card 4</text><text x="312" y="71" text-anchor="end" font-size="12" fill="currentColor" stroke="none">1/15</text><path d="M136,43L206,84" stroke="#E0B400" stroke-width="2.6"/><text x="212" y="88" text-anchor="start" font-size="12" fill="currentColor" stroke="none">card 5</text><text x="312" y="88" text-anchor="end" font-size="12" font-weight="700" fill="currentColor" stroke="none">1/15</text><text x="166" y="22" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">1/5 each</text><path d="M136,153L206,132" stroke-width="1.4"/><text x="212" y="136" text-anchor="start" font-size="12" fill="currentColor" stroke="none">head</text><text x="312" y="136" text-anchor="end" font-size="12" fill="currentColor" stroke="none">1/3</text><path d="M136,153L206,172" stroke-width="1.4"/><text x="212" y="176" text-anchor="start" font-size="12" fill="currentColor" stroke="none">tail</text><text x="312" y="176" text-anchor="end" font-size="12" fill="currentColor" stroke="none">1/3</text><text x="166" y="130" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">1/2 each</text></svg>
<figcaption>Multiply along each branch. The seven endings add up to 1.</figcaption>
</figure>

*Given that no head appeared, what is the chance that card 5 was drawn?*

$$\begin{gathered}P(F)=5\times\frac{1}{15}+\frac13=\frac23\\[4pt]P(E\cap F)=\frac{1}{15}\\[4pt]P(E|F)=\frac{1/15}{2/3}=\boxed{\frac{1}{10}}\end{gathered}$$

Counting endings would have said "1 out of 6", which is wrong: the tail alone is five times as likely as any one card.

```ng-video
id: video-unequal
title: When outcomes are not equally likely
youtube: https://www.youtube.com/watch?v=RI874OSJp1U
channel: Khan Academy
note: Then draw the tree above from memory and write the probability at the end of every branch. Check that the seven numbers add to 1.
```

```ng-fill
id: fill-unequal-tree
title: Same tree, other clues
cols: Given that | Chance of | Answer
row: a card was drawn | card 5 | [[$\dfrac15$]]
row: no head appeared | a tail | [[$\dfrac12$]]
row: nothing | a tail | [[$\dfrac13$]]
```

**In one breath:** Count outcomes only when they are equally likely. Otherwise add their probabilities, above and below.

## A share of a share

*NCERT 13.3, Examples 8 and 9 · Exercise 13.2, Questions 2, 3*

Turn the definition round and you get the rule for *both*, the [[multiplication theorem|multiplication-theorem]]. On our mornings: rain took $0.3$ of the whole, and lateness took $0.4$ *of that*. So rain and late together: $0.3\times0.4=0.12.$

:::formula Multiplication theorem
$P(E\cap F)=P(E)\,P(F|E)=P(F)\,P(E|F)$

Three events: $P(E\cap F\cap G)=P(E)\,P(F|E)\,P(G|E\cap F)$
:::

:::skeleton Worked example: drawing without replacement (2 marks)
*A basket has 12 mangoes, 9 of them ripe. Two are taken one after the other [[without replacement|without-replacement]]. Find the probability that both are ripe.*

$R_1$, $R_2$: the first, second mango is ripe. $P(R_1)=\dfrac{9}{12}$, $P(R_2|R_1)=\dfrac{8}{11}$ [1]

$$P(R_1\cap R_2)=\frac{9}{12}\times\frac{8}{11}=\boxed{\frac{6}{11}}$$

Product and answer [1]
:::

A third ripe mango brings one more factor: $\dfrac{6}{11}\times\dfrac{7}{10}=\dfrac{21}{55}$. If each mango were put back, every factor would stay at $\dfrac{9}{12}$.

```ng-video
id: video-multiplication-both-ways
title: One "both happen", written two ways
youtube: https://www.youtube.com/watch?v=6xPkG2pA-TU
channel: Khan Academy
note: Pause when $P(A\mid B)$, $P(A)$ and $P(B)$ are on the screen. On paper write $P(A\cap B)$ in both ways, put them equal and find $P(B\mid A)$ before the video does.
```

```ng-numerical
id: num-both-ripe
title: Both ripe, fresh basket
question: A basket has {{r}} ripe and {{g}} unripe mangoes. Two are taken without replacement. Find the probability that both are ripe.
var: r | 4 | 9 | 1
var: g | 2 | 5 | 1
let: t = r+g
answer: r*(r-1)/((r+g)*(r+g-1))
dp: 3
tol: 1
step: First ripe: ${{r}}$ out of ${{t:0}}$. Then ${{r-1:0}}$ ripe are left among ${{t-1:0}}$.
step: Both: $\dfrac{ {{r}}\times{{r-1:0}} }{ {{t:0}}\times{{t-1:0}} }=$ **{{r*(r-1)/(t*(t-1)):3}}** (leave a fraction in the exam)
```

**In one breath:** *Both* means multiply, with the second chance taken after the first has happened.

## When the clue is useless

*NCERT 13.4, Definitions 2 and 3*

Sometimes a clue changes nothing: $P(E|F)=P(E)$. Then $E$ and $F$ are [[**independent**|independent-events]]. In the unit square this has a shape.

<figure class="fig" id="ch13-independent-cut">
<svg viewBox="0 0 320 170" role="img" aria-label="Two squares split into F and not F. Left: E fills different heights in the two strips. Right: E fills the same height in both, one straight line" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="14" y="54" width="48" height="90" fill="#E0B400" stroke="none"/><rect x="62" y="108" width="72" height="36" class="uf" fill-opacity="0.35" stroke="none"/><rect x="14" y="24" width="120" height="120" stroke-width="1.6"/><path d="M62.0,24V144" stroke-width="1.6"/><text x="38" y="17" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">F</text><text x="98" y="17" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">F′</text><text x="74" y="162" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">the clue matters</text><path d="M14,54H62M62,108H134" class="u" stroke-width="2.4"/><rect x="184" y="96" width="48" height="48" fill="#E0B400" stroke="none"/><rect x="232" y="96" width="72" height="48" class="uf" fill-opacity="0.35" stroke="none"/><rect x="184" y="24" width="120" height="120" stroke-width="1.6"/><path d="M232.0,24V144" stroke-width="1.6"/><text x="208" y="17" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">F</text><text x="268" y="17" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">F′</text><text x="244" y="162" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">the clue is useless</text><path d="M184,96H232M232,96H304" class="u" stroke-width="2.4"/></svg>
<figcaption>Coloured height: the chance of E. Width: the chance of F and of F′.</figcaption>
</figure>

On the left $E$ fills different heights over $F$ and $F'$, so knowing $F$ matters. On the right the height is the same, one straight line across. Put $P(F|E)=P(F)$ into the multiplication theorem:

:::formula Independent events
$E$ and $F$ are independent when

$P(E\cap F)=P(E)\,P(F)$
:::

Was our bus independent of the rain? $P(\text{rain}\cap\text{late})=0.12$, but $0.3\times0.19=0.057.$ No. Such events are [[dependent|dependent-events]].

```ng-explain
id: explain-straight-line
prompt: In two lines, explain why one straight horizontal line across the unit square means that E is independent of F.
lines: 2
answer: The height of E over the strip F is P(E | F), and over F′ it is P(E | F′). If the line is straight, both are equal to P(E), so knowing F changes nothing.
```

**In one breath:** Independent: the clue leaves the share as it was, so *both* is a plain product.

## Test it, never feel it

*NCERT Examples 10 to 12 · Exercise 13.2, Questions 4 to 10, 15*

Independence is about numbers, not about how things look. One token is drawn from tokens numbered 1 to 12. $A$: the number is even. $B$: it is a multiple of 3.

$$\begin{gathered}P(A)P(B)=\frac{6}{12}\times\frac{4}{12}=\frac16\\[4pt]P(A\cap B)=P\{6,12\}=\frac{2}{12}=\frac16\end{gathered}$$

Independent. Now remove tokens 11 and 12 and ask again:

$$\begin{gathered}P(A)P(B)=\frac{5}{10}\times\frac{3}{10}=\frac{3}{20}\\[4pt]P(A\cap B)=P\{6\}=\frac{1}{10}\end{gathered}$$

Not independent, although the two sentences did not change. So always compute *both sides* and compare.

:::tip Independent is not mutually exclusive
[[Mutually exclusive|mutually-exclusive]] events never happen together. If one happens, the other certainly has not: the strongest clue there is. Two events with non-zero probabilities can never be both exclusive and independent.
:::

```ng-compare
id: independent-vs-exclusive
title: Independent vs mutually exclusive
cols: Independent | Mutually exclusive
row: Meaning | one does not affect the chance of the other | they cannot happen together
row: $P(A\cap B)$ | $P(A)\,P(B)$ | $0$
row: $P(A\cup B)$ | $1-P(A')P(B')$ | $P(A)+P(B)$
row: $P(A\mid B)$ | $P(A)$ | $0$
row: Both at once? | possible | impossible
```

<aside class="side-note"><b>Three events:</b> A, B and C are independent only if every pair passes the test <em>and</em> P(A ∩ B ∩ C) = P(A)P(B)P(C). Toss two coins. Let A: the first is a head, B: the second is a head, C: the two match. Every pair passes. But all three together have probability 1/4, not 1/8.</aside>

```ng-video
id: video-test-independence
title: Independent or not? Use the numbers
youtube: https://www.youtube.com/watch?v=R-NeYKSEqns
channel: Khan Academy
note: Then test on paper: tokens 1 to 15, even against multiple of 5. Are they independent?
```

```ng-fill
id: fill-test-independence
title: One card from a pack of 52
cols: The two events | Product, overlap | Independent?
row: spade; ace | [[$\frac14\cdot\frac{1}{13}$, $\frac{1}{52}$]] | [[yes]]
row: red; heart | [[$\frac12\cdot\frac14$, $\frac14$]] | [[no]]
row: king; queen | [[$\frac{1}{13}\cdot\frac{1}{13}$, $0$]] | [[no, exclusive]]
```

**In one breath:** Find $P(A)P(B)$. Find $P(A\cap B)$. Equal means independent. Nothing else does.

## The opposites are independent too

*NCERT Example 13 and the Note after it*

If a clue is useless, its opposite is useless as well. The picture shows it at once: two straight cuts make four rectangles, and each has area width × height.

```ng-figure
id: ch13-four-parts
title: Four products
svg: <svg viewBox="0 0 300 200" role="img" aria-label="Unit square cut by one vertical and one horizontal line into E and F, E and not F, not E and F, not E and not F" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="70" y="116" width="90" height="60" fill="#E0B400" fill-opacity="0.75" stroke="none"/><rect x="160" y="116" width="60" height="60" class="uf" fill-opacity="0.35" stroke="none"/><rect x="70" y="26" width="90" height="90" class="uf" fill-opacity="0.12" stroke="none"/><rect x="70" y="26" width="150" height="150" stroke-width="1.6"/><path d="M160.0,26V176M70,116.0H220" class="u" stroke-width="2.2"/><text x="115" y="18" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">F</text><text x="190" y="18" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">F′</text><text x="60" y="150" text-anchor="end" font-size="12" fill="currentColor" stroke="none">E</text><text x="60" y="75" text-anchor="end" font-size="12" fill="currentColor" stroke="none">E′</text><text x="115" y="193" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">0.6</text><text x="190" y="193" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">0.4</text><text x="230" y="150" text-anchor="start" font-size="12" fill="currentColor" stroke="none">0.4</text><text x="230" y="75" text-anchor="start" font-size="12" fill="currentColor" stroke="none">0.6</text></svg>
caption: E and F independent, with P(E) = 0.4 and P(F) = 0.6.
part: 115, 146 | E and F | 0.6 × 0.4 = 0.24
part: 190, 146 | E and not F | 0.4 × 0.4 = 0.16
part: 115, 70 | F and not E | 0.6 × 0.6 = 0.36
part: 190, 70 | Neither | 0.4 × 0.6 = 0.24. The four add up to 1.
```

:::formula Complements stay independent
If $E$ and $F$ are independent, so are

$E$ and $F'$, $\ E'$ and $F$, $\ E'$ and $F'$
:::

```ng-derive
id: derive-complement-independent
title: E and F′ are independent
prompt: $E$ and $F$ are independent events. Prove that $E$ and $F'$ are independent.
time: 5
check: $E\cap F$ and $E\cap F'$ do not overlap and together make $E$ | 1
check: So $P(E\cap F')=P(E)-P(E\cap F)$ | 0.5
check: Independent: $=P(E)-P(E)P(F)$ | 0.5
check: $=P(E)\,[1-P(F)]=P(E)\,P(F')$, hence independent | 1
```

**In one breath:** Two straight cuts, four rectangles: every corner of the square is a product.

## At least one, exactly one

*NCERT Example 14 · Exercise 13.2, Questions 11 to 14*

Two people work on the same problem without talking. *Solved* means *at least one* solves it, and that is the opposite of *nobody does*.

:::formula At least one, exactly one (independent events)
At least one: $1-P(A')P(B')$

Exactly one: $P(A)P(B')+P(A')P(B)$
:::

:::skeleton Worked example: is the problem solved? (3 marks)
*Asha solves a problem with probability $\frac25$ and Bilal with $\frac14$, independently. Find the probability that (i) the problem is solved, (ii) exactly one of them solves it.*

$P(A')=\dfrac35$, $P(B')=\dfrac34$ [½]

(i) $P(\text{solved})=1-\dfrac35\times\dfrac34=\boxed{\dfrac{11}{20}}$ [1½]

(ii) $P(\text{exactly one})=\dfrac25\times\dfrac34+\dfrac35\times\dfrac14=\boxed{\dfrac{9}{20}}$ [1]
:::

A check: *at least one* minus *exactly one* must be *both*. Here $\dfrac{11}{20}-\dfrac{9}{20}=\dfrac{1}{10}$, and $\dfrac25\times\dfrac14$ is $\dfrac{1}{10}$ too.

Small chances grow when they are repeated. Slide the chance of one success and watch the curve.

```ng-graph
id: graph-at-least-one
title: At least one success in n tries
x: number of tries n | 0 | 20
y: chance (%) | 0 | 100
curve: at least one | 100*(1-(1-p/100)^x)
slider: p | chance each time (%) | 2 | 60 | 1 | 10
preset: One in ten | p=10
preset: A six on a die | p=17
note: At 10% each, seven independent tries already make "at least once" more likely than not: 1 − 0.9⁷ ≈ 0.52. This is why hospitals count small errors that are repeated many times.
```

```ng-numerical
id: num-union-independent
title: At least one of two independent events
question: $A$ and $B$ are independent events with $P(A)={{p}}$ and $P(B)={{q}}$. Find $P(A\cup B)$.
var: p | 0.2 | 0.6 | 0.1
var: q | 0.3 | 0.7 | 0.1
answer: p+q-p*q
dp: 2
tol: 0.5
step: Independent: $P(A\cap B)=P(A)P(B)={{p}}\times{{q}}={{p*q:2}}$
step: $P(A\cup B)={{p}}+{{q}}-{{p*q:2}}=$ **{{p+q-p*q:2}}**
```

**In one breath:** *At least one* is 1 minus *none*. *Exactly one* is this-not-that plus that-not-this.

## Taking turns

*NCERT Miscellaneous Example 23*

A and B throw a die in turn, A first. Whoever first gets a 5 or a 6 wins. Each throw wins with probability $\frac13$ and fails with $\frac23$. A wins on throw 1, or 3, or 5, and so on:

$$\begin{aligned}P(A)&=\frac13+\left(\frac23\right)^2\frac13+\left(\frac23\right)^4\frac13+\dots\\&=\frac{1/3}{1-4/9}=\boxed{\frac35}\end{aligned}$$

There is a shorter way. If A misses, B becomes the "first player" of the same game. So A's chance $w$ obeys

$$w=\frac13+\frac23(1-w)$$

and $w=\frac35$ again. Going first is worth a lot.

```ng-numerical
id: num-taking-turns
title: Who throws first?
question: A and B try in turn, A first. Each try succeeds with probability {{p}}. The first success wins. Find the probability that A wins.
var: p | 0.1 | 0.5 | 0.1
let: q = 1-p
answer: p/(1-q*q)
dp: 3
tol: 1
step: A wins on tries 1, 3, 5, …: a G.P. with $a={{p}}$ and $r={{q:1}}^2={{q*q:2}}$
step: Sum $=\dfrac{ {{p}} }{1-{{q*q:2}}}=$ **{{p/(1-q*q):3}}**
```

**In one breath:** A's turns make a G.P. whose ratio is "both miss".

## Cut the whole into causes

*NCERT 13.5.1, 13.5.2 · Theorem of total probability*

A late bus can happen by two routes: rain, or no rain. To use routes safely, they must form a [[partition|partition-of-a-sample-space]] of $S$: no two overlap, together they leave nothing out (they are [[exhaustive|exhaustive-events]]), and none has probability zero.

<figure class="fig" id="ch13-partition">
<svg viewBox="0 0 322 176" role="img" aria-label="Sample space S cut into four parts E1 to E4; an oval event A lies across all four" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="20" y="14" width="280" height="150" rx="10" stroke-width="1.6"/><ellipse cx="164" cy="98" rx="112" ry="38" fill="#E0B400" fill-opacity="0.55" stroke-width="1.6"/><path d="M92,14C84,60 100,110 88,164M164,14C172,70 156,110 166,164M232,14C226,60 242,120 230,164" class="u" stroke-width="2"/><text x="54" y="38" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">E₁</text><text x="128" y="38" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">E₂</text><text x="200" y="38" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">E₃</text><text x="268" y="38" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">E₄</text><text x="312" y="160" text-anchor="middle" font-size="13" fill="currentColor" stroke="none">S</text><text x="128" y="102" text-anchor="middle" font-size="11.5" fill="currentColor" stroke="none">A ∩ E₂</text><text x="200" y="102" text-anchor="middle" font-size="11.5" fill="currentColor" stroke="none">A ∩ E₃</text></svg>
<figcaption>The cuts E₁ to E₄ slice A into pieces that do not overlap. Add the pieces and you have A.</figcaption>
</figure>

:::formula Theorem of total probability
For a partition $E_1,\dots,E_n$ and any event $A$:

$$\begin{aligned}P(A)&=P(E_1)P(A|E_1)\\&\quad+P(E_2)P(A|E_2)\\&\quad+\dots+P(E_n)P(A|E_n)\end{aligned}$$
:::

This is the [[theorem of total probability|total-probability]]. As an area: each cause is a strip, its width is $P(E_i)$, and the filled height is $P(A|E_i)$.

```ng-figure
id: total-probability-square
title: Total probability as a shaded area
svg: <svg viewBox="0 0 310 204" role="img" aria-label="Unit square: a rain strip of width 0.3 filled to height 0.4 and a dry strip of width 0.7 filled to height 0.1" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="84" y="116" width="45" height="60" fill="#E0B400" stroke="none"/><rect x="129" y="161" width="105" height="15" fill="#E0B400" fill-opacity="0.55" stroke="none"/><rect x="84" y="26" width="150" height="150" stroke-width="1.6"/><path d="M129,26V176" stroke-width="1.6"/><path d="M84,116H129M129,161H234" class="u" stroke-width="2.2"/><text x="106.5" y="18" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">rain</text><text x="181.5" y="18" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">dry</text><text x="106.5" y="193" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">0.3</text><text x="181.5" y="193" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">0.7</text><text x="76" y="150" text-anchor="end" font-size="12" fill="currentColor" stroke="none">0.4 late</text><text x="242" y="172.5" text-anchor="start" font-size="12" fill="currentColor" stroke="none">0.1 late</text></svg>
caption: Gold area = P(late). Each gold block is one route: width × height.
part: 106, 146 | Rain, then late | Area 0.3 × 0.4 = 0.12
part: 215, 169 | Dry, then late | Area 0.7 × 0.1 = 0.07
part: 106, 70 | Rain, on time | Area 0.3 × 0.6 = 0.18. Not part of the event.
part: 181, 90 | Dry, on time | Area 0.7 × 0.9 = 0.63. Not part of the event.
```

$$P(\text{late})=0.3\times0.4+0.7\times0.1=0.19$$

```ng-draw
id: draw-total-square
title: Draw the late-bus square
svg: ref: notes#total-probability-square
time: 3
```

```ng-fill
id: fill-late-bus
title: Is the bus late? Two routes
cols: Route | Working | Value
row: Rain (0.3), then late (0.4) | $0.3\times0.4$ | [[0.12]]
row: Dry (0.7), then late (0.1) | $0.7\times0.1$ | [[0.07]]
row: Late, by either route | add the routes | [[0.19]]
```

**In one breath:** For each cause: width × height. Add the blocks.

## The second draw is as good as the first

*NCERT Exercise 13.3, Question 1 (a cousin of it)*

Back to the basket: 12 mangoes, 9 ripe. You take one, your sister takes the next. Is your sister worse off?

:::skeleton Worked example: the second mango (3 marks)
$R_1$: the first is ripe. $R_1$ and $R_1'$ form a partition. $A$: the second is ripe [½]

$P(R_1)=\dfrac{9}{12}$, $P(R_1')=\dfrac{3}{12}$; $\ P(A|R_1)=\dfrac{8}{11}$, $P(A|R_1')=\dfrac{9}{11}$ [1]

$$\begin{aligned}P(A)&=\frac{9}{12}\cdot\frac{8}{11}+\frac{3}{12}\cdot\frac{9}{11}\\&=\frac{99}{132}=\boxed{\frac34}\end{aligned}$$

Theorem used and answer [1½]
:::

Exactly the same as yours. As long as nobody has *looked* at the first mango, the second is just another mango from the basket. The place in the queue does not matter; only a clue does.

```ng-numerical
id: num-second-draw
title: The second ball, by both routes
question: A bag has {{r}} red and {{b}} blue balls. Two are drawn without replacement. Find the probability that the *second* is red.
var: r | 2 | 7 | 1
var: b | 2 | 6 | 1
let: t = r+b
answer: r/(r+b)
dp: 3
tol: 1
step: Red then red: $\dfrac{ {{r}}\times{{r-1:0}} }{ {{t:0}}\times{{t-1:0}} }$. Blue then red: $\dfrac{ {{b}}\times{{r}} }{ {{t:0}}\times{{t-1:0}} }$
step: Add: $\dfrac{ {{r}} }{ {{t:0}} }=$ **{{r/t:3}}**, the same as for the first ball
```

**In one breath:** Without news of the first draw, every draw has the same chance.

## Turn the question round

*NCERT 13.5, Bayes' Theorem with proof · Examples 16 to 20*

Total probability runs from causes to a result. Now the result is known, and you ask for the cause. That is where we began: the bus is late, was it rain? [[Bayes' theorem|bayes-theorem]] is one line of work: my block over all the gold.

$$\begin{aligned}P(E_i|A)&=\frac{P(E_i\cap A)}{P(A)}\\&=\frac{P(E_i)\,P(A|E_i)}{P(A)}\end{aligned}$$

Write $P(A)$ out by total probability and you have the full statement.

:::formula Bayes' theorem
$$P(E_i|A)=\dfrac{P(E_i)\,P(A|E_i)}{\sum_{k=1}^{n}P(E_k)\,P(A|E_k)}$$
:::

For the bus: $\dfrac{0.12}{0.19}=\dfrac{12}{19}$, the same 12 of 19 that you counted. $P(E_i)$ is the [[prior probability|prior-probability]], before the clue; $P(E_i|A)$ is the [[posterior probability|posterior-probability]], after it.

With three causes a [[tree|tree-diagram]] keeps the numbers tidy.

<figure class="fig" id="ch13-bayes-tree">
<svg viewBox="0 0 320 190" role="img" aria-label="Tree: dairies A, B, C with shares 0.20, 0.30, 0.50; leaking 0.06, 0.04, 0.02; products 0.012, 0.012, 0.010" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="18" cy="100" r="3.6" fill="#E0B400" stroke="none"/><path d="M22,98L96,40" class="u" stroke-width="1.8"/><text x="108" y="44" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">A</text><path d="M118,38L196,26" class="u" stroke-width="1.8"/><path d="M118,42L196,54" stroke-width="1" opacity="0.55"/><text x="156" y="24" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">0.06</text><text x="202" y="30" text-anchor="start" font-size="12" fill="currentColor" stroke="none">leaks</text><text x="202" y="59" text-anchor="start" font-size="12" opacity="0.7" fill="currentColor" stroke="none">sound</text><text x="312" y="30" text-anchor="end" font-size="12" font-weight="700" fill="currentColor" stroke="none">0.012</text><path d="M22,100L96,100" class="u" stroke-width="1.8"/><text x="108" y="104" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">B</text><path d="M118,98L196,86" class="u" stroke-width="1.8"/><path d="M118,102L196,114" stroke-width="1" opacity="0.55"/><text x="156" y="84" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">0.04</text><text x="202" y="90" text-anchor="start" font-size="12" fill="currentColor" stroke="none">leaks</text><text x="202" y="119" text-anchor="start" font-size="12" opacity="0.7" fill="currentColor" stroke="none">sound</text><text x="312" y="90" text-anchor="end" font-size="12" font-weight="700" fill="currentColor" stroke="none">0.012</text><path d="M22,102L96,160" class="u" stroke-width="1.8"/><text x="108" y="164" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">C</text><path d="M118,158L196,146" class="u" stroke-width="1.8"/><path d="M118,162L196,174" stroke-width="1" opacity="0.55"/><text x="156" y="144" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">0.02</text><text x="202" y="150" text-anchor="start" font-size="12" fill="currentColor" stroke="none">leaks</text><text x="202" y="179" text-anchor="start" font-size="12" opacity="0.7" fill="currentColor" stroke="none">sound</text><text x="312" y="150" text-anchor="end" font-size="12" font-weight="700" fill="currentColor" stroke="none">0.010</text><text x="48" y="58" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">0.20</text><text x="66" y="92" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">0.30</text><text x="48" y="152" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">0.50</text><text x="312" y="14" text-anchor="end" font-size="11" fill="currentColor" stroke="none">product</text></svg>
<figcaption>Multiply along a path. The three paths that end in a leak add up to 0.034.</figcaption>
</figure>

:::skeleton Worked example: which dairy? (5 marks)
*Dairies A, B and C supply 20%, 30% and 50% of the milk packets in a shop. Of their packets 6%, 4% and 2% leak. A packet taken at random leaks. Find the probability that it came from C.*

$E_1$, $E_2$, $E_3$: the packet is from A, B, C; $L$: the packet leaks [1]

$P(E_1)=0.20$, $P(E_2)=0.30$, $P(E_3)=0.50$

$P(L|E_1)=0.06$, $P(L|E_2)=0.04$, $P(L|E_3)=0.02$ [1]

By Bayes' theorem [1]

$$P(E_3|L)=\frac{P(E_3)P(L|E_3)}{\sum P(E_k)P(L|E_k)}$$

$$=\frac{0.010}{0.012+0.012+0.010}$$

$$=\frac{0.010}{0.034}=\boxed{\frac{5}{17}}$$

Substitution [1], answer [1]
:::

C fills half the shop, yet it is the *least* likely source of a leak. Two of the five marks come before any calculation, for naming the events and listing the probabilities.

```ng-mnemonic
id: my-path-over-all-paths
title: Bayes' theorem on a tree
trick: **My path ÷ all paths**
meaning: Multiply along each branch that ends in the observed result.
meaning: Bayes' answer = (the path through the cause asked about) ÷ (the sum of all those paths).
prompt: On a probability tree, what is Bayes' theorem in four words?
```

```ng-steps
id: steps-bayes
title: A Bayes' theorem answer
step: Define the causes $E_1,E_2,\dots$ and the observed event $A$ in words.
step: List $P(E_i)$ and $P(A\mid E_i)$ for every cause. A cause that cannot give $A$ gets $0$, but it is still listed.
step: Write Bayes' formula for the cause asked about.
step: Substitute: the numerator is one path, the denominator is the sum of all paths.
step: Simplify to a fraction in lowest terms.
```

```ng-draw
id: draw-bayes-tree
title: Draw the tree for the three dairies
svg: ref: notes#ch13-bayes-tree
time: 3
```

```ng-video
id: video-geometry-beliefs
title: Bayes' theorem as an area
youtube: https://www.youtube.com/watch?v=HZGCoVF3YvM
channel: 3Blue1Brown
note: The square in the video is our late-bus square with another story. Pause, draw the square for the three dairies (three strips) and shade the leaks.
```

```ng-numerical
id: num-two-bags-bayes
title: Which bag did it come from?
question: Bag I has {{r}} red and {{b}} black balls; Bag II has {{s}} red and {{c}} black balls. A bag is chosen at random and a ball drawn from it is red. Find the probability that it came from Bag II.
var: r | 2 | 5 | 1
var: b | 3 | 6 | 1
var: s | 3 | 6 | 1
var: c | 2 | 5 | 1
let: p1 = r/(r+b)
let: p2 = s/(s+c)
answer: (s/(s+c))/(r/(r+b)+s/(s+c))
dp: 3
step: $P(E_1)=P(E_2)=\dfrac12$; $P(A\mid E_1)=\dfrac{\,{{r}}\,}{\,{{r+b:0}}\,}$, $P(A\mid E_2)=\dfrac{\,{{s}}\,}{\,{{s+c:0}}\,}$
step: $P(E_2\mid A)=\dfrac{\frac12\cdot\frac{\,{{s}}\,}{\,{{s+c:0}}\,}}{\frac12\cdot\frac{\,{{r}}\,}{\,{{r+b:0}}\,}+\frac12\cdot\frac{\,{{s}}\,}{\,{{s+c:0}}\,}}=$ **{{p2/(p1+p2):3}}** (give the exact fraction in the exam)
```

**In one breath:** Name the causes and the result, list the probabilities, then my path over all paths.

## When the cause is rare

*NCERT Example 18 · Exercise 13.3, Question 5*

A screening test finds a disease in 95% of the people who have it, and wrongly shows positive (a [[false positive|false-positive]]) for 5% of those who do not. One person in 100 has the disease. Yours is positive. How worried should you be?

Think of 2000 people. 20 are ill, and 19 of them test positive. 1980 are healthy, and 5% of them, 99 people, test positive as well.

<figure class="fig" id="ch13-screening-dots">
<svg viewBox="0 0 322 150" role="img" aria-label="118 people with a positive test drawn as dots: 19 filled gold are ill, 99 open are healthy" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="18" cy="30" r="5" fill="#E0B400" stroke-width="1"/><circle cx="33" cy="30" r="5" fill="#E0B400" stroke-width="1"/><circle cx="48" cy="30" r="5" fill="#E0B400" stroke-width="1"/><circle cx="63" cy="30" r="5" fill="#E0B400" stroke-width="1"/><circle cx="78" cy="30" r="5" fill="#E0B400" stroke-width="1"/><circle cx="93" cy="30" r="5" fill="#E0B400" stroke-width="1"/><circle cx="108" cy="30" r="5" fill="#E0B400" stroke-width="1"/><circle cx="123" cy="30" r="5" fill="#E0B400" stroke-width="1"/><circle cx="138" cy="30" r="5" fill="#E0B400" stroke-width="1"/><circle cx="153" cy="30" r="5" fill="#E0B400" stroke-width="1"/><circle cx="168" cy="30" r="5" fill="#E0B400" stroke-width="1"/><circle cx="183" cy="30" r="5" fill="#E0B400" stroke-width="1"/><circle cx="198" cy="30" r="5" fill="#E0B400" stroke-width="1"/><circle cx="213" cy="30" r="5" fill="#E0B400" stroke-width="1"/><circle cx="228" cy="30" r="5" fill="#E0B400" stroke-width="1"/><circle cx="243" cy="30" r="5" fill="#E0B400" stroke-width="1"/><circle cx="258" cy="30" r="5" fill="#E0B400" stroke-width="1"/><circle cx="273" cy="30" r="5" fill="#E0B400" stroke-width="1"/><circle cx="288" cy="30" r="5" fill="#E0B400" stroke-width="1"/><circle cx="303" cy="30" r="5" stroke-width="1" opacity="0.55"/><circle cx="18" cy="45" r="5" stroke-width="1" opacity="0.55"/><circle cx="33" cy="45" r="5" stroke-width="1" opacity="0.55"/><circle cx="48" cy="45" r="5" stroke-width="1" opacity="0.55"/><circle cx="63" cy="45" r="5" stroke-width="1" opacity="0.55"/><circle cx="78" cy="45" r="5" stroke-width="1" opacity="0.55"/><circle cx="93" cy="45" r="5" stroke-width="1" opacity="0.55"/><circle cx="108" cy="45" r="5" stroke-width="1" opacity="0.55"/><circle cx="123" cy="45" r="5" stroke-width="1" opacity="0.55"/><circle cx="138" cy="45" r="5" stroke-width="1" opacity="0.55"/><circle cx="153" cy="45" r="5" stroke-width="1" opacity="0.55"/><circle cx="168" cy="45" r="5" stroke-width="1" opacity="0.55"/><circle cx="183" cy="45" r="5" stroke-width="1" opacity="0.55"/><circle cx="198" cy="45" r="5" stroke-width="1" opacity="0.55"/><circle cx="213" cy="45" r="5" stroke-width="1" opacity="0.55"/><circle cx="228" cy="45" r="5" stroke-width="1" opacity="0.55"/><circle cx="243" cy="45" r="5" stroke-width="1" opacity="0.55"/><circle cx="258" cy="45" r="5" stroke-width="1" opacity="0.55"/><circle cx="273" cy="45" r="5" stroke-width="1" opacity="0.55"/><circle cx="288" cy="45" r="5" stroke-width="1" opacity="0.55"/><circle cx="303" cy="45" r="5" stroke-width="1" opacity="0.55"/><circle cx="18" cy="60" r="5" stroke-width="1" opacity="0.55"/><circle cx="33" cy="60" r="5" stroke-width="1" opacity="0.55"/><circle cx="48" cy="60" r="5" stroke-width="1" opacity="0.55"/><circle cx="63" cy="60" r="5" stroke-width="1" opacity="0.55"/><circle cx="78" cy="60" r="5" stroke-width="1" opacity="0.55"/><circle cx="93" cy="60" r="5" stroke-width="1" opacity="0.55"/><circle cx="108" cy="60" r="5" stroke-width="1" opacity="0.55"/><circle cx="123" cy="60" r="5" stroke-width="1" opacity="0.55"/><circle cx="138" cy="60" r="5" stroke-width="1" opacity="0.55"/><circle cx="153" cy="60" r="5" stroke-width="1" opacity="0.55"/><circle cx="168" cy="60" r="5" stroke-width="1" opacity="0.55"/><circle cx="183" cy="60" r="5" stroke-width="1" opacity="0.55"/><circle cx="198" cy="60" r="5" stroke-width="1" opacity="0.55"/><circle cx="213" cy="60" r="5" stroke-width="1" opacity="0.55"/><circle cx="228" cy="60" r="5" stroke-width="1" opacity="0.55"/><circle cx="243" cy="60" r="5" stroke-width="1" opacity="0.55"/><circle cx="258" cy="60" r="5" stroke-width="1" opacity="0.55"/><circle cx="273" cy="60" r="5" stroke-width="1" opacity="0.55"/><circle cx="288" cy="60" r="5" stroke-width="1" opacity="0.55"/><circle cx="303" cy="60" r="5" stroke-width="1" opacity="0.55"/><circle cx="18" cy="75" r="5" stroke-width="1" opacity="0.55"/><circle cx="33" cy="75" r="5" stroke-width="1" opacity="0.55"/><circle cx="48" cy="75" r="5" stroke-width="1" opacity="0.55"/><circle cx="63" cy="75" r="5" stroke-width="1" opacity="0.55"/><circle cx="78" cy="75" r="5" stroke-width="1" opacity="0.55"/><circle cx="93" cy="75" r="5" stroke-width="1" opacity="0.55"/><circle cx="108" cy="75" r="5" stroke-width="1" opacity="0.55"/><circle cx="123" cy="75" r="5" stroke-width="1" opacity="0.55"/><circle cx="138" cy="75" r="5" stroke-width="1" opacity="0.55"/><circle cx="153" cy="75" r="5" stroke-width="1" opacity="0.55"/><circle cx="168" cy="75" r="5" stroke-width="1" opacity="0.55"/><circle cx="183" cy="75" r="5" stroke-width="1" opacity="0.55"/><circle cx="198" cy="75" r="5" stroke-width="1" opacity="0.55"/><circle cx="213" cy="75" r="5" stroke-width="1" opacity="0.55"/><circle cx="228" cy="75" r="5" stroke-width="1" opacity="0.55"/><circle cx="243" cy="75" r="5" stroke-width="1" opacity="0.55"/><circle cx="258" cy="75" r="5" stroke-width="1" opacity="0.55"/><circle cx="273" cy="75" r="5" stroke-width="1" opacity="0.55"/><circle cx="288" cy="75" r="5" stroke-width="1" opacity="0.55"/><circle cx="303" cy="75" r="5" stroke-width="1" opacity="0.55"/><circle cx="18" cy="90" r="5" stroke-width="1" opacity="0.55"/><circle cx="33" cy="90" r="5" stroke-width="1" opacity="0.55"/><circle cx="48" cy="90" r="5" stroke-width="1" opacity="0.55"/><circle cx="63" cy="90" r="5" stroke-width="1" opacity="0.55"/><circle cx="78" cy="90" r="5" stroke-width="1" opacity="0.55"/><circle cx="93" cy="90" r="5" stroke-width="1" opacity="0.55"/><circle cx="108" cy="90" r="5" stroke-width="1" opacity="0.55"/><circle cx="123" cy="90" r="5" stroke-width="1" opacity="0.55"/><circle cx="138" cy="90" r="5" stroke-width="1" opacity="0.55"/><circle cx="153" cy="90" r="5" stroke-width="1" opacity="0.55"/><circle cx="168" cy="90" r="5" stroke-width="1" opacity="0.55"/><circle cx="183" cy="90" r="5" stroke-width="1" opacity="0.55"/><circle cx="198" cy="90" r="5" stroke-width="1" opacity="0.55"/><circle cx="213" cy="90" r="5" stroke-width="1" opacity="0.55"/><circle cx="228" cy="90" r="5" stroke-width="1" opacity="0.55"/><circle cx="243" cy="90" r="5" stroke-width="1" opacity="0.55"/><circle cx="258" cy="90" r="5" stroke-width="1" opacity="0.55"/><circle cx="273" cy="90" r="5" stroke-width="1" opacity="0.55"/><circle cx="288" cy="90" r="5" stroke-width="1" opacity="0.55"/><circle cx="303" cy="90" r="5" stroke-width="1" opacity="0.55"/><circle cx="18" cy="105" r="5" stroke-width="1" opacity="0.55"/><circle cx="33" cy="105" r="5" stroke-width="1" opacity="0.55"/><circle cx="48" cy="105" r="5" stroke-width="1" opacity="0.55"/><circle cx="63" cy="105" r="5" stroke-width="1" opacity="0.55"/><circle cx="78" cy="105" r="5" stroke-width="1" opacity="0.55"/><circle cx="93" cy="105" r="5" stroke-width="1" opacity="0.55"/><circle cx="108" cy="105" r="5" stroke-width="1" opacity="0.55"/><circle cx="123" cy="105" r="5" stroke-width="1" opacity="0.55"/><circle cx="138" cy="105" r="5" stroke-width="1" opacity="0.55"/><circle cx="153" cy="105" r="5" stroke-width="1" opacity="0.55"/><circle cx="168" cy="105" r="5" stroke-width="1" opacity="0.55"/><circle cx="183" cy="105" r="5" stroke-width="1" opacity="0.55"/><circle cx="198" cy="105" r="5" stroke-width="1" opacity="0.55"/><circle cx="213" cy="105" r="5" stroke-width="1" opacity="0.55"/><circle cx="228" cy="105" r="5" stroke-width="1" opacity="0.55"/><circle cx="243" cy="105" r="5" stroke-width="1" opacity="0.55"/><circle cx="258" cy="105" r="5" stroke-width="1" opacity="0.55"/><circle cx="273" cy="105" r="5" stroke-width="1" opacity="0.55"/><text x="10" y="16" text-anchor="start" font-size="12" font-weight="700" fill="currentColor" stroke="none">19 ill</text><text x="312" y="140" text-anchor="end" font-size="12" fill="currentColor" stroke="none">99 healthy</text></svg>
<figcaption>Everyone with a positive result, out of 2000 people. Gold: really ill.</figcaption>
</figure>

$$P(\text{ill}|+)=\frac{19}{19+99}=\frac{19}{118}\approx0.16$$

A test that is "95% right" gives a positive result that is right 16% of the time. The illness is rare: its [[base rate|base-rate]] is 1%. The healthy are so many that a small share of them outnumbers the ill. So a positive screening result calls for a second, different test, not for despair.

:::tip Do not mix up the two directions
"Positive in 95% of the ill" is $P(+|\text{ill})$. The patient asks for $P(\text{ill}|+)$. The whole of Bayes' theorem lives between these two.
:::

```ng-graph
id: graph-rare-cause
title: What a positive test means
x: people who have it (%) | 0 | 20
y: chance if positive (%) | 0 | 100
curve: P(D given +) | 100*s*x/(s*x+f*(100-x))
slider: s | found if ill (%) | 80 | 99 | 1 | 95
slider: f | false alarm (%) | 1 | 10 | 1 | 5
preset: Our example | s=95, f=5
preset: Fewer false alarms | s=95, f=1
note: Read the curve at 1% and at 10%. Raising the first slider barely moves the left end; cutting false alarms lifts it at once.
```

```ng-video
id: video-tree-drug-test
title: A tree with 10,000 people in it
youtube: https://www.youtube.com/watch?v=hxEdXUB_IdQ
channel: Khan Academy
note: The tree counts people instead of multiplying probabilities. Redraw it on paper with probabilities on the branches and check that you reach the same 72%.
```

```ng-explain
id: explain-rare-cause
prompt: In three lines, explain to a worried friend why one positive result of a good test for a rare disease is probably a false alarm.
lines: 3
answer: Very few people have the disease, so even if the test finds nearly all of them, that is a small group. The healthy group is huge, and a small share of false alarms in a huge group is more people. Most positives come from there.
```

**In one breath:** For a rare cause, count people: false alarms from the many can outnumber true cases from the few.

## Two clues

*NCERT Miscellaneous Example 24*

Your cousin's school bus is late as well. Suppose that, once the weather is fixed, the two buses are late independently, with the same chances as before. The chance of *both* late is $0.4^2$ in rain and $0.1^2$ on a dry day.

$$\begin{aligned}P(&\text{rain}|\text{both late})\\&=\frac{0.3\times0.16}{0.3\times0.16+0.7\times0.01}\\&=\frac{0.048}{0.055}=\frac{48}{55}\approx0.87\end{aligned}$$

<figure class="fig" id="ch13-belief">
<svg viewBox="0 0 320 152" role="img" aria-label="Three bars: chance of rain 0.30 before any clue, 0.63 after one late bus, 0.87 after two" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><text x="14" y="17" text-anchor="start" font-size="12" fill="currentColor" stroke="none">before any clue</text><rect x="14" y="24" width="87.6" height="20" fill="#E0B400" stroke="none"/><rect x="14" y="24" width="292" height="20" stroke-width="1.4"/><text x="306" y="17" text-anchor="end" font-size="12" font-weight="700" fill="currentColor" stroke="none">rain 0.30</text><text x="14" y="67" text-anchor="start" font-size="12" fill="currentColor" stroke="none">one bus late</text><rect x="14" y="74" width="184.4" height="20" fill="#E0B400" stroke="none"/><rect x="14" y="74" width="292" height="20" stroke-width="1.4"/><text x="306" y="67" text-anchor="end" font-size="12" font-weight="700" fill="currentColor" stroke="none">rain 0.63</text><text x="14" y="117" text-anchor="start" font-size="12" fill="currentColor" stroke="none">two buses late</text><rect x="14" y="124" width="254.8" height="20" fill="#E0B400" stroke="none"/><rect x="14" y="124" width="292" height="20" stroke-width="1.4"/><text x="306" y="117" text-anchor="end" font-size="12" font-weight="700" fill="currentColor" stroke="none">rain 0.87</text></svg>
<figcaption>The same question asked three times, with more known each time.</figcaption>
</figure>

Each clue starts from where the last one left you: take $\frac{12}{19}$ as the new prior, use one more late bus, and you reach $\frac{48}{55}$ again.

:::tip The square belongs inside
If two bolts, two seeds or two buses are observed, $P(A|E_i)$ is a *product*, such as $0.4\times0.4$. The prior $P(E_i)$ is written once and never squared.
:::

```ng-numerical
id: num-two-clues
title: A second positive test
question: Before testing, the chance of an illness is {{p}}. A test shows positive for 0.9 of the ill and 0.1 of the healthy. Two independent tests are both positive. Find the chance of illness now.
var: p | 0.1 | 0.4 | 0.1
answer: p*0.81/(p*0.81+(1-p)*0.01)
dp: 3
tol: 1
step: Two positives: $0.9^2=0.81$ if ill, $0.1^2=0.01$ if healthy
step: $\dfrac{ {{p}}\times0.81 }{ {{p}}\times0.81+{{1-p:1}}\times0.01 }=$ **{{p*0.81/(p*0.81+(1-p)*0.01):3}}**
```

**In one breath:** Yesterday's posterior is today's prior. Every clue moves the bar again.

## Causes you cannot see

*NCERT Example 21 · Exercise 13.3, Questions 4, 12, 13 · Miscellaneous Question 10*

The hard part of these questions is to say what the "causes" are. Ask: *what happened first, that I do not know?*

```ng-fill
id: fill-hidden-cause
title: What happened first?
cols: The story | The hidden causes
row: A card is lost; then a card is drawn | [[lost card is an ace, or not]]
row: A ball is moved from bag I to bag II | [[red ball moved, or black]]
row: A student ticks the right option | [[knew it, or guessed]]
row: Someone reports a six | [[it was a six, or not]]
```

**A lost card.** One card of a pack is lost. A card drawn from the other 51 is an ace. What is the chance that the lost card is an ace?

$$\begin{aligned}P(E_1|A)&=\frac{\frac{4}{52}\cdot\frac{3}{51}}{\frac{4}{52}\cdot\frac{3}{51}+\frac{48}{52}\cdot\frac{4}{51}}\\&=\frac{12}{12+192}=\boxed{\frac{1}{17}}\end{aligned}$$

There is a quick check. You have seen one ace. The lost card is one of the 51 you have *not* seen, and 3 of those are aces: $\dfrac{3}{51}=\dfrac{1}{17}.$

```ng-derive
id: derive-truth-and-six
title: Bayes' theorem: a reported six
prompt: A girl speaks the truth 4 times out of 5. She throws a die and reports a six. Find the probability that it really is a six. (Board questions assume that if it is not a six and she lies, she says "six".)
time: 5
check: $E_1$: six occurs, $E_2$: six does not occur; $A$: she reports a six | 1
check: $P(E_1)=\dfrac16$, $P(E_2)=\dfrac56$; $P(A\mid E_1)=\dfrac45$, $P(A\mid E_2)=\dfrac15$ | 1
check: Bayes' formula written and substituted: $\dfrac{\frac16\cdot\frac45}{\frac16\cdot\frac45+\frac56\cdot\frac15}$ | 1
check: $=\dfrac49$ | 1
```

A truthful girl, and still less than an even chance: a six is rare, so its false reports are common. It is the screening test in other clothes.

**In one breath:** The causes are the possible versions of what you did not see. List them all, then use Bayes.

## A number for each outcome

*NCERT, the Remark after Example 21*

Often you do not care about the outcome itself, only about a number it gives: how many heads, how many ripe mangoes. A rule that gives one real number to each outcome is a [[**random variable**|random-variable]]. It is a function whose domain is the sample space.

<figure class="fig" id="ch13-random-variable">
<svg viewBox="0 0 322 152" role="img" aria-label="Eight outcomes of three tosses, each sent by a line to its number of heads 0, 1, 2 or 3" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><text x="22" y="18" text-anchor="middle" font-size="11.5" fill="currentColor" stroke="none">TTT</text><path d="M22,24L50,100" class="u" stroke-width="1.4"/><text x="61.5" y="18" text-anchor="middle" font-size="11.5" fill="currentColor" stroke="none">TTH</text><path d="M61.5,24L123,100" class="u" stroke-width="1.4"/><text x="101" y="18" text-anchor="middle" font-size="11.5" fill="currentColor" stroke="none">THT</text><path d="M101,24L123,100" class="u" stroke-width="1.4"/><text x="140.5" y="18" text-anchor="middle" font-size="11.5" fill="currentColor" stroke="none">HTT</text><path d="M140.5,24L123,100" class="u" stroke-width="1.4"/><text x="180" y="18" text-anchor="middle" font-size="11.5" fill="currentColor" stroke="none">THH</text><path d="M180,24L196,100" class="u" stroke-width="1.4"/><text x="219.5" y="18" text-anchor="middle" font-size="11.5" fill="currentColor" stroke="none">HTH</text><path d="M219.5,24L196,100" class="u" stroke-width="1.4"/><text x="259" y="18" text-anchor="middle" font-size="11.5" fill="currentColor" stroke="none">HHT</text><path d="M259,24L196,100" class="u" stroke-width="1.4"/><text x="298.5" y="18" text-anchor="middle" font-size="11.5" fill="currentColor" stroke="none">HHH</text><path d="M298.5,24L269,100" stroke="#E0B400" stroke-width="2.6"/><path d="M20,106H300" stroke-width="1.6"/><circle cx="50" cy="106" r="4" fill="currentColor" stroke="none"/><text x="50" y="126" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">0</text><text x="50" y="144" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">1/8</text><circle cx="123" cy="106" r="4" fill="currentColor" stroke="none"/><text x="123" y="126" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">1</text><text x="123" y="144" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">3/8</text><circle cx="196" cy="106" r="4" fill="currentColor" stroke="none"/><text x="196" y="126" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">2</text><text x="196" y="144" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">3/8</text><circle cx="269" cy="106" r="4" fill="currentColor" stroke="none"/><text x="269" y="126" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">3</text><text x="269" y="144" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">1/8</text></svg>
<figcaption>X = number of heads. Every outcome goes to exactly one number.</figcaption>
</figure>

Three outcomes land on 1, so $P(X=1)=\dfrac38.$ The outcomes are equally likely; the *values* are not. Another rule on the same tosses, such as $Y$ = heads minus tails, gives another random variable with values $-3,-1,1,3$.

```ng-fill
id: fill-heads-distribution
title: Number of heads in three tosses of a coin
cols: $X$ | $P(X)$
row: 0 | [[$\dfrac18$]]
row: 1 | [[$\dfrac38$]]
row: 2 | [[$\dfrac38$]]
row: 3 | [[$\dfrac18$]]
row: Total | [[$1$]]
```

**In one breath:** A random variable is a function: outcome in, number out. Count how many outcomes land on each number.

## The table that adds up to 1

*2026–27 syllabus: probability distribution of a random variable*

List every value with its probability and you have the [[probability distribution|probability-distribution]] of $X$. Two things must hold: every $p_i\ge0$, and $\sum p_i=1$.

:::skeleton Worked example: distribution and mean (3 marks)
*From 12 mangoes, 9 of them ripe, two are taken without replacement. Find the distribution of the number $X$ of unripe mangoes, and its mean.*

$X$ can be 0, 1 or 2 [½]

$P(X=0)=\dfrac{9}{12}\cdot\dfrac{8}{11}=\dfrac{12}{22}$

$P(X=1)=2\cdot\dfrac{9}{12}\cdot\dfrac{3}{11}=\dfrac{9}{22}$

$P(X=2)=\dfrac{3}{12}\cdot\dfrac{2}{11}=\dfrac{1}{22}$ [1½]

| $X$ | $P(X)$ | $X\,P(X)$ |
|---|---|---|
| 0 | $\tfrac{12}{22}$ | 0 |
| 1 | $\tfrac{9}{22}$ | $\tfrac{9}{22}$ |
| 2 | $\tfrac{1}{22}$ | $\tfrac{2}{22}$ |

Table and mean [1]

$$E(X)=\frac{11}{22}=\boxed{\frac12}$$
:::

:::tip The factor of 2
"One unripe" can happen in two orders. If your total is not 1, this is nearly always the reason. Check: $12+9+1=22$.
:::

**An unknown $k$.** Let $X=0,1,2,3$ have probabilities $k,\ 2k,\ 3k^2,\ k^2$. The total is 1, so $4k^2+3k-1=0$, that is $(4k-1)(k+1)=0.$ A probability cannot be negative, so $k=\frac14$. The table is $\frac14,\ \frac12,\ \frac{3}{16},\ \frac{1}{16}$.

```ng-numerical
id: num-mean-distribution
title: Missing probability, then the mean
question: A random variable $X$ takes the values 0, 1 and 2 with $P(X=0)={{a}}$ and $P(X=1)={{b}}$. Find the mean of $X$.
var: a | 0.1 | 0.4 | 0.1
var: b | 0.2 | 0.5 | 0.1
let: c = 1-a-b
answer: b+2*(1-a-b)
dp: 1
tol: 0.5
step: Total is 1: $P(X=2)=1-{{a}}-{{b}}={{c:1}}$
step: $E(X)=0\times{{a}}+1\times{{b}}+2\times{{c:1}}=$ **{{b+2*c:1}}**
```

**In one breath:** Values, probabilities, total 1. Use the total to check, or to find $k$.

## Where the table balances

*2026–27 syllabus: mean of a random variable*

Put the probabilities as weights along a rod. The rod balances at the [[mean|expected-value]], also called the expectation of $X$.

<figure class="fig" id="ch13-balance">
<svg viewBox="0 0 300 172" role="img" aria-label="Bars of height 12, 9 and 1 at 0, 1 and 2 balance on a point at one half" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="46" y="28" width="28" height="96" class="uf" fill-opacity="0.4" stroke-width="1.2"/><text x="60" y="22" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">12/22</text><text x="60" y="141" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">0</text><rect x="136" y="52" width="28" height="72" class="uf" fill-opacity="0.4" stroke-width="1.2"/><text x="150" y="46" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">9/22</text><text x="150" y="141" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">1</text><rect x="226" y="116" width="28" height="8" class="uf" fill-opacity="0.4" stroke-width="1.2"/><text x="240" y="110" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">1/22</text><text x="240" y="141" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor" stroke="none">2</text><path d="M30,124H270" stroke-width="2.2"/><path d="M105.0,126l-11,22h22z" fill="#E0B400" stroke-width="1.2"/><text x="105" y="164" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">mean 1/2</text></svg>
<figcaption>The bars at 1 and 2 are lighter, but the one at 2 stands farther out.</figcaption>
</figure>

:::formula Mean of a random variable
$$\begin{aligned}E(X)&=\mu=\sum x_ip_i\\&=x_1p_1+x_2p_2+\dots+x_np_n\end{aligned}$$
:::

The mean is the long-run average, not a value you must be able to see: nobody ever picks half an unripe mango. And never divide $\sum x_ip_i$ by the number of values. The probabilities have already done the dividing.

**What is a lottery ticket worth?** 10,000 tickets are sold at ₹50 each. One wins ₹1,00,000 and ten win ₹5,000.

$$\begin{aligned}E(X)&=\frac{100000}{10000}+10\times\frac{5000}{10000}\\&=10+5=15\text{ rupees}\end{aligned}$$

You pay ₹50 for something worth ₹15 on average. The missing ₹35 is what every ticket loses, year after year.

```ng-video
id: video-mean-random-variable
title: The mean of a random variable from its table
youtube: https://www.youtube.com/watch?v=qafPcWNUiM8
channel: Khan Academy
note: Copy the table of workouts, check that the probabilities add to 1, and find $\sum x_ip_i$ on paper before the video does.
```

```ng-numerical
id: num-ticket-worth
title: What is this ticket worth?
question: Of 1000 tickets, one wins ₹{{a}} and {{m}} win ₹{{c}} each. Find the mean winning of one ticket, in rupees.
var: a | 5000 | 20000 | 5000
var: m | 5 | 20 | 5
var: c | 100 | 500 | 100
answer: (a+m*c)/1000
dp: 1
tol: 0.5
step: $E(X)=\dfrac{ {{a}} }{1000}+{{m}}\times\dfrac{ {{c}} }{1000}$
step: $=$ **{{(a+m*c)/1000:1}}** rupees
```

**In one breath:** Value × probability, added up. It is where the distribution balances.

## Which tool does the question want?

*A one-page map of NCERT Chapter 13*

```ng-fill
id: fill-which-tool
title: From words to tool
cols: The question says | Use
row: given that, if it is known that | [[conditional probability]]
row: both, one after the other | [[multiplication theorem]]
row: at least one, is solved | [[$1-P(\text{none})$]]
row: may come from any of several bags | [[total probability]]
row: is found to be… came from? | [[Bayes' theorem]]
row: how many, on average | [[table, then $\sum x_ip_i$]]
```

Not in the 2026–27 syllabus: variance, Bernoulli trials and the binomial distribution.

And the curtains? You were 30% sure of rain. One buzz made it 63%, two made it 87%. You are still behind the curtains. Now go and look.

```ng-explain
id: explain-share
prompt: In three lines, tell a friend how "my share of what is still possible" explains both conditional probability and Bayes' theorem.
lines: 3
answer: A clue removes outcomes, so what is left becomes the new whole. Conditional probability is the share of E in what is left. In Bayes' theorem what is left is every route to the result, and the answer is the share of the route I ask about.
```

**In one breath:** Find what is still possible. Then find your share of it.
