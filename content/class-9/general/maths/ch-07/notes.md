# Ch 7 · The Mathematics of Maybe: Introduction to Probability

Before a cricket match the two captains walk out, one tosses a coin, and nobody on the ground can say how it will land. Yet everyone agrees the toss is fair. Will it rain this evening? Will your name come out of the lucky-draw box? We cannot answer such questions with a yes or a no, but we are not completely in the dark either: some things are *more likely* than others. This chapter shows how to turn "maybe" into a **number between 0 and 1**, in two honest ways: by **counting what happened** in many trials, and by **reasoning about what can happen** when every outcome is equally likely. One question runs through it: **how sure can we be, and how do we know?**

:::tip You need from earlier
- **Fractions, decimals and percentages** (Class 6–7): $\tfrac{3}{4}=0.75=75\%$, and putting a fraction in lowest terms.
- **Ratio and proportion** (Class 6–8): scaling 12 out of 40 up to a group of 800.
- **Collecting and organising data** (Class 6–8): tally marks and frequency tables.
- **Chance words** (Class 6–7 data handling): *certain*, *impossible*, *equally likely*.
:::

**Where this goes next:** Class 10 Chapter 14, *Probability*, and Class 11, where sample spaces and events become sets and the rules for "and" and "or" are proved.

## Can we measure a "maybe"?

Some questions have one fixed answer: 7 × 8 is 56 every time. Others have **several possible answers**, and only one of them will turn out true. Will it rain today: yes or no? Will our team win, lose or draw? We know the list of possibilities but not which one will happen.

<aside class="discovery"><span class="discovery__kicker">Discovery · India, 19th-century game cloths</span><b class="discovery__title">A board game that taught right and wrong</b><p>Long before plastic boards, Indian families played <i>Jñān Chaupaḍ</i> (gyan chaupar) on painted cloth: dice decided each move, ladders stood for virtues and snakes for vices. Cloths of the 1800s survive in Indian museums; the game itself is older, though nobody knows exactly how old. It became the Snakes and Ladders played everywhere today.</p><p class="discovery__why"><b>Why it matters here:</b> every roll of the dice in that game is a random experiment, the subject of this chapter.</p></aside>

When people answer such questions from a feeling ("the sky looks clear, so it probably won't rain"), they are giving a **subjective** chance: two friends looking at the same sky may disagree. Mathematics asks for something better: an **objective** estimate, one that anybody can check by counting. **[[Probability]]** is the measurement of how likely an event is, just as length measures how long a thing is.

```ng-explain
id: why-toss-fair
prompt: In two lines, explain why a coin toss is accepted as a fair way to decide which cricket team bats first.
lines: 2
answer: Nobody can predict or control how a fairly tossed coin lands, and heads and tails are equally likely. So neither captain has an advantage.
```

**In one breath:** Many questions have several possible answers and we cannot know in advance which will happen. Probability measures how likely each one is, objectively, so that anyone can check it.

## Random experiments: you know what can happen, not what will

Toss a coin: it will show heads or tails, but you cannot say which. Roll a die: one of 1, 2, 3, 4, 5, 6 will come up, but which one? An action like this, which can be **repeated**, whose possible results are **known**, but whose result each time **cannot be predicted**, is called a **[[random]] experiment**. Each repetition is a **[[trial]]**, and each possible result is an **[[outcome]]**.

Rain is random too, but for a different reason: it depends on temperature, humidity, wind and pressure so delicately that no one can be sure of it on a given day. Weather offices still give it a number ("60% chance of rain") worked out from patterns in past data.

<aside class="side-note"><b>Side note:</b> A forecast of "60% chance of rain" means that on days with weather like today's, it rained on about 6 days out of 10. It does not mean it will rain for 60% of the day.</aside>

Randomness can be useful: a fair toss or a lucky draw from a box of name slips is trusted precisely because **nobody can control the result**.

```ng-fill
id: random-or-not
title: Random experiment or not?
cols: Action | Random? | Why
row: Rolling a die | [[Yes]] | outcomes known, result unpredictable
row: Adding 17 and 25 | [[No]] | [[always 42: one fixed answer]]
row: Drawing a name slip from a box | [[Yes]] | each slip can come out
```

**In one breath:** A random experiment can be repeated; we know all its outcomes but cannot predict the outcome of any one trial. Each repetition is a trial.

## The probability scale: from 0 to 1

Probabilities are measured on a scale from **0 to 1**. Probability 0 means **impossible**; probability 1 means **certain**; ½ means an **even chance**, as likely to happen as not. Most events sit strictly between 0 and 1. A probability is often written as a percentage too: 0.75 is a 75% chance.

Picture six cards, face down, some of them yellow. If none is yellow, picking a yellow card is impossible (0). If three are yellow, it is an even chance (½). If all six are yellow, it is certain (1). Each extra yellow card moves the chance one step of $\tfrac16$ to the right.

```ng-figure
id: probability-scale
title: The probability scale
svg:
<svg viewBox="0 0 340 150" role="img" aria-label="A probability scale from 0, impossible, to 1, certain, with decks of six cards below" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M30,70 H310" class="u" stroke-width="2.5"/><path d="M30,63 V77"/><path d="M100,63 V77"/><path d="M170,63 V77"/><path d="M240,63 V77"/><path d="M310,63 V77"/><g fill="currentColor" stroke="none" font-size="11" text-anchor="middle"><text x="30" y="44">impossible</text><text x="100" y="44">less likely</text><text x="170" y="44">even chance</text><text x="240" y="44">more likely</text><text x="310" y="44">certain</text><text x="30" y="100" font-size="12">0</text><text x="100" y="100" font-size="12">¼</text><text x="170" y="100" font-size="12">½</text><text x="240" y="100" font-size="12">¾</text><text x="310" y="100" font-size="12">1</text></g><rect x="6" y="116" width="7" height="12" rx="1" stroke-width="1"/><rect x="14" y="116" width="7" height="12" rx="1" stroke-width="1"/><rect x="22" y="116" width="7" height="12" rx="1" stroke-width="1"/><rect x="30" y="116" width="7" height="12" rx="1" stroke-width="1"/><rect x="38" y="116" width="7" height="12" rx="1" stroke-width="1"/><rect x="46" y="116" width="7" height="12" rx="1" stroke-width="1"/><rect x="146" y="116" width="7" height="12" rx="1" stroke-width="1" fill="#E0B400"/><rect x="154" y="116" width="7" height="12" rx="1" stroke-width="1" fill="#E0B400"/><rect x="162" y="116" width="7" height="12" rx="1" stroke-width="1" fill="#E0B400"/><rect x="170" y="116" width="7" height="12" rx="1" stroke-width="1"/><rect x="178" y="116" width="7" height="12" rx="1" stroke-width="1"/><rect x="186" y="116" width="7" height="12" rx="1" stroke-width="1"/><rect x="286" y="116" width="7" height="12" rx="1" stroke-width="1" fill="#E0B400"/><rect x="294" y="116" width="7" height="12" rx="1" stroke-width="1" fill="#E0B400"/><rect x="302" y="116" width="7" height="12" rx="1" stroke-width="1" fill="#E0B400"/><rect x="310" y="116" width="7" height="12" rx="1" stroke-width="1" fill="#E0B400"/><rect x="318" y="116" width="7" height="12" rx="1" stroke-width="1" fill="#E0B400"/><rect x="326" y="116" width="7" height="12" rx="1" stroke-width="1" fill="#E0B400"/><g fill="currentColor" stroke="none" font-size="10" text-anchor="middle"><text x="30" y="144">0 of 6 yellow</text><text x="170" y="144">3 of 6 yellow</text><text x="310" y="144" text-anchor="end">6 of 6</text></g></svg>
caption: Probability runs from 0 (impossible) to 1 (certain); ½ is an even chance. Below: six cards with 0, 3 and 6 yellow.
part: 30, 70 | Impossible: 0 | It can never happen, e.g. a 7 on an ordinary die.
part: 100, 70 | Less likely | Closer to 0 than to 1, e.g. rolling a 3.
part: 170, 70 | Even chance: ½ | As likely as not, e.g. heads on a fair coin.
part: 240, 70 | More likely | Closer to 1, e.g. a die showing more than 1.
part: 310, 70 | Certain: 1 | It must happen, e.g. a red sweet from a jar of only red sweets.
```

```ng-mnemonic
id: zero-to-one
title: Where a probability can live
trick: **"Nothing below zero, nothing above one."**
meaning: Every probability $P$ obeys $0\le P\le1$: 0 is **impossible**, 1 is **certain**.
meaning: An answer like 1.2 or −0.3 means a mistake in your counting.
prompt: Between which two numbers must every probability lie?
```

```ng-draw
id: draw-scale
title: Draw the probability scale
svg: ref: notes#probability-scale
time: 3
```

```ng-fill
id: place-on-scale
title: Place each event on the scale
cols: Event | Word | Probability
row: A Tuesday follows a Monday | [[certain]] | [[1]]
row: A fair coin shows tails | [[even chance]] | [[½]]
row: An ordinary die shows 8 | [[impossible]] | [[0]]
```

**In one breath:** Probability lies on a scale from 0 (impossible) to 1 (certain), with ½ an even chance. Most events lie strictly between, and can also be written as percentages.

## Two honest ways to measure a chance

How do we get an objective number? There are two ways, and good probability work uses both.

1. **From experience.** Do the experiment many times, or look at records of what happened before, and count how often the event happened. This gives the **[[experimental probability]]**.
2. **From reasoning.** When there is no reason to expect any outcome more than another, count the outcomes that suit you out of all the possible outcomes. This gives the **[[theoretical probability]]**.

```ng-compare
id: experimental-vs-theoretical
title: Experimental vs theoretical probability
cols: Experimental | Theoretical
row: Comes from | trials or past records | reasoning about outcomes
row: Formula | times it happened ÷ trials | favourable ÷ possible
row: Needs | data | equally likely outcomes
row: Changes when | you do more trials | never, for a fair set-up
row: Example | 13 fives in 60 rolls: 13/60 | one five out of six faces: 1/6
```

```ng-explain
id: which-method
prompt: In two lines, say which method you would use to find the probability that a drawing pin lands point up, and why.
lines: 2
answer: Experimental: toss it many times and count. Point up and point down are not equally likely (the pin is not symmetrical), so the favourable ÷ possible count cannot be used.
```

**In one breath:** Experimental probability counts what actually happened in trials or records; theoretical probability reasons about equally likely outcomes. Use reasoning only when the outcomes really are equally likely.

## Experimental probability: count and divide

Toss a drawing pin 80 times and suppose it lands point up 52 times. Then

:::formula Experimental probability
$$P(E)\approx\frac{\text{number of times }E\text{ happened}}{\text{total number of trials}}$$
:::

$$P(\text{point up})\approx\frac{52}{80}=0.65$$

The fraction $\tfrac{52}{80}$ is also called the **[[relative frequency]]** of "point up": the **[[frequency]]** (52 times) divided by the number of trials. Point down happened $80-52=28$ times, so its relative frequency is $\tfrac{28}{80}=0.35$. Notice $0.65+0.35=1$: the two outcomes share all the trials between them.

:::skeleton Experimental probability (2 marks)
**Given:** a die rolled 60 times shows 5 on 13 of them.<br>**To find:** the experimental probability of a 5.

$$P(5)\approx\frac{13}{60}\approx0.22$$

So about 22%, compared with $\tfrac16\approx0.17$ for a perfect die [1 + 1].
:::

Experimental probabilities are the only kind available when the outcomes are not equally likely: a paper cup landing on its base, top or side; a bus being late; a seed sprouting. They are **estimates**: another 80 tosses would give a slightly different answer.

```ng-numerical
id: experimental-fresh
title: Experimental probability with fresh numbers
question: A seed packet's seeds are tested: {{k}} out of {{n}} seeds sprout. What is the experimental probability that a seed from the packet sprouts?
var: n | 40 | 200 | 20
var: f | 0.5 | 0.95 | 0.05
let: k = round(n*f)
answer: k/n
dp: 2
tol: 1
step: $P(\text{sprouts})\approx\dfrac{\text{seeds that sprouted}}{\text{seeds tested}}=\dfrac{ {{k}} }{ {{n}} }$
step: $=$ **{{k/n:2}}**
```

<aside class="side-note admin-link"><b>Watch on YouTube:</b> <a href="https://www.youtube.com/watch?v=AYnJv68T3MM">How random is a coin toss?</a> · Numberphile. A real experiment on how fair a tossed coin is. Then toss a coin 50 times, tally heads in fives, and write your experimental probability as a fraction. <i>Opens YouTube in a new tab.</i></aside>

**In one breath:** Experimental probability = number of times the event happened ÷ number of trials, also called the relative frequency. It is an estimate, and the only way when outcomes are not equally likely.

## Theoretical probability: favourable over possible

Now roll a **fair** die: it is a perfect cube with no reason to favour any face. Its six outcomes are **[[equally likely]]**. The outcomes that make our event happen are the **[[favourable outcomes|favourable-outcome]]**.

:::formula Theoretical probability
$$P(E)=\frac{\text{favourable outcomes}}{\text{possible outcomes}}$$
(only when all outcomes are equally likely)
:::

**Getting a 5:** one favourable outcome out of six, so $P(5)=\tfrac16\approx0.167$.

**An even number:** favourable outcomes 2, 4, 6, so $P(\text{even})=\tfrac36=\tfrac12$.

**A letter from a word.** Each letter of ASSESSMENT is written on its own card and one card is drawn at random. There are 10 cards, and 4 of them are S, so $P(\text{S})=\tfrac{4}{10}=0.4$. Count the **cards**, not the different letters: the word has only six different letters, but four cards carry an S.

```ng-mnemonic
id: f-over-p
title: The counting formula
trick: **"Favourable on top, Possible at the bottom: F over P."**
meaning: Top: outcomes that make the event happen. Bottom: **all** the equally likely outcomes.
prompt: In theoretical probability, what goes on top and what goes at the bottom?
```

:::tip Equally likely is a condition
"A car starts or it does not" has two outcomes, but they are not equally likely: a working car usually starts. Use favourable ÷ possible only when nothing favours any outcome.
:::

```ng-numerical
id: not-red-fresh
title: Theoretical probability with fresh numbers
question: A bag holds {{r}} red, {{b}} blue and {{g}} green marbles, all the same size. One is drawn at random. What is the probability that it is **not** red?
var: r | 2 | 9 | 1
var: b | 1 | 6 | 1
var: g | 1 | 5 | 1
let: N = r + b + g
answer: (b+g)/N
dp: 3
tol: 1
step: Possible outcomes $={{r}}+{{b}}+{{g}}={{N}}$ marbles.
step: Favourable (blue or green) $={{b+g}}$, so $P=\dfrac{ {{b+g}} }{ {{N}} }=$ **{{(b+g)/N:3}}**
```

**In one breath:** When outcomes are equally likely, P(event) = favourable outcomes ÷ possible outcomes. Count every card, ball or face separately, and check that nothing favours one outcome.

## Probability from a survey: samples and populations

Businesses, hospitals and governments estimate probabilities from **data**. Suppose 60 students of one class say how they come to school: 24 walk, 18 take the bus, 12 cycle and 6 come by car. Pick one of these 60 students at random:

$$P(\text{walks})=\frac{24}{60}=0.4$$

Now the school has 900 students and wants to plan a cycle stand. Asking all 900 is slow, so we treat the class as a **[[sample]]** of the whole **[[population]]** of the school. The sample says $P(\text{cycles})=\tfrac{12}{60}=0.2$, so we estimate

$$0.2\times900=180\text{ cyclists}$$

This is only an estimate. One class may live closer than the rest, so a fair plan would ask a **bigger** sample spread over **every** class. Choosing the sample well is called **[[sampling]]**; a sample that leaves out a part of the population gives a **biased** answer.

```ng-numerical
id: sample-to-school
title: From a sample to the whole school
question: In a sample of 40 students, {{m}} choose football as their favourite game. The school has {{N}} students. About how many in the whole school would you expect to choose football?
var: m | 4 | 20 | 1
var: N | 400 | 1600 | 100
answer: N*m/40
dp: 0
tol: 1
step: $P(\text{football})\approx\dfrac{ {{m}} }{40}={{m/40:3}}$
step: Expected number $\approx{{m/40:3}}\times{{N}}=$ **{{N*m/40:0}}** students
```

**In one breath:** Probabilities from survey data are relative frequencies in a sample. Multiply by the population to estimate how many; a bigger, fairer sample gives a better estimate.

## The law of large numbers

Toss a fair coin 10 times and you might easily get 7 heads: an experimental probability of 0.7, far from ½. Toss it 1000 times and you will almost always get between about 470 and 530 heads. **As the number of trials grows, the experimental probability settles down close to the theoretical one.** This is the **[[law of large numbers]]**.

<aside class="discovery"><span class="discovery__kicker">Discovery · Basel, 1713</span><b class="discovery__title">Bernoulli's "golden theorem"</b><p>Jacob Bernoulli spent about twenty years proving that the fraction of successes in many trials gets as close as you like to the true probability, if you make enough trials. He died in 1705; his book <i>Ars Conjectandi</i> ("the art of guessing") was published by his nephew in 1713.</p><p class="discovery__why"><b>Why it matters here:</b> it is the reason experimental and theoretical probability agree in the long run.</p></aside>

The graph shows how far the experimental probability usually strays. The middle line is the true probability; in about 19 experiments out of 20, the relative frequency lies between the two outer curves.

```ng-graph
id: large-numbers-band
title: How close the experimental probability usually comes
x: number of trials | 10 | 1000
y: relative frequency | 0 | 1
curve: true probability | p
curve: usual upper limit | min(1, p + 2*sqrt(p*(1-p)/x))
curve: usual lower limit | max(0, p - 2*sqrt(p*(1-p)/x))
slider: p | true probability p | 0.05 | 0.95 | 0.01 | 0.5
preset: Fair coin, heads | p=0.5
preset: Fair die, a six | p=0.17
note: The band narrows as trials grow, but slowly: **four times** as many trials only **halve** its width. At 100 coin tosses it is about ±0.1; at 400 tosses, ±0.05.
```

So a short experiment can differ a lot from the theory, and that is normal. A die rolled 12 times may show three 3s ($\tfrac{3}{12}=0.25$) even though $P(3)=\tfrac16$; roll it 6000 times and you will get close to 1000 threes.

```ng-explain
id: why-more-trials
prompt: In two lines, explain why an experimental probability from 1000 trials is more trustworthy than one from 20 trials.
lines: 2
answer: With few trials, chance ups and downs make a big share of the result. With many trials they mostly cancel, so the relative frequency settles near the true probability.
```

**In one breath:** With more trials, the experimental probability settles close to the theoretical one (the law of large numbers). Small experiments can stray a long way; four times the trials halves the usual error.

## The coin has no memory

A fair coin comes up heads six times in a row. Surely tails is "due" now? **No.** The coin does not remember what it did. On the seventh toss $P(\text{tails})$ is still exactly ½. Believing that past results change the next one is called the **[[gambler's fallacy|gamblers-fallacy]]**.

The same holds for a die: after three 6s in a row, the next roll still has $P(6)=\tfrac16$. Such trials are **[[independent events|independent-events]]**: one does not affect another. The law of large numbers does not work by "evening out" the next toss; it works because the early streak becomes a tiny part of thousands of later tosses.

A coin or die we can rely on is called **fair** or **[[unbiased]]**: it is symmetrical, so nothing makes one side come up more often, and it is tossed freely, so the thrower cannot steer it.

```ng-mnemonic
id: no-memory
title: The gambler's fallacy
trick: **"Coins and dice have no memory."**
meaning: Each toss of a fair coin is a fresh start: $P(\text{H})=\tfrac12$, whatever came before.
prompt: After five heads in a row, what is the probability of tails on a fair coin?
```

:::tip Wrong: "tails is due"
After a streak of heads, the next toss of a fair coin is still ½ heads, ½ tails. Probability predicts the long run, not the next toss.
:::

```ng-fill
id: streak-check
title: What is the probability now?
cols: What happened before | Next trial | Probability
row: 4 heads in a row (fair coin) | tails | [[½]]
row: three 6s in a row (fair die) | another 6 | [[1/6]]
row: 10 girls' names drawn (box refilled each time) | next a boy's name | [[same as at the start]]
```

**In one breath:** Independent trials do not remember earlier results, so a streak never makes the other outcome "due" (the gambler's fallacy). A fair, unbiased coin gives ½ on every toss.

## Sample space: list every outcome once

The list of **all** possible outcomes of an experiment is its **[[sample space]]**, written $S$ in curly brackets. The number of outcomes in it is written $n(S)$.

- Toss a coin: $S=\{\text{H},\text{T}\}$, $n(S)=2$.
- Roll a die: $S=\{1,2,3,4,5,6\}$, $n(S)=6$.
- A match: $S=\{\text{win},\text{lose},\text{draw}\}$, $n(S)=3$.
- Toss two coins: $S=\{\text{HH},\text{HT},\text{TH},\text{TT}\}$, $n(S)=4$.

Two rules: **every** possible outcome is listed, and **no outcome is listed twice**. HT (first coin heads, second tails) and TH are different outcomes, so both appear.

How detailed should $S$ be? It depends on the question. For "will it rain?", $\{\text{rain},\text{no rain}\}$ is enough. For a farmer deciding whether to water the crop, $\{\text{no rain},\text{drizzle},\text{steady rain},\text{heavy rain}\}$ is more useful.

:::tip Wrong: two coins, three outcomes
"Two heads, one head, no heads" is a list of results, but **one head** happens in two ways (HT and TH). Those three are not equally likely: use the four outcomes HH, HT, TH, TT.
:::

```ng-fill
id: sample-spaces
title: Write the sample space
cols: Experiment | Sample space | n(S)
row: Pick a whole number from 1 to 5 | [[{1, 2, 3, 4, 5}]] | [[5]]
row: A bulb is tested | [[{works, fails}]] | [[2]]
row: A coin is tossed and a die rolled | [[{H1, …, H6, T1, …, T6}]] | [[12]]
```

**In one breath:** The sample space S lists every possible outcome exactly once, and n(S) counts them. Make it as detailed as the question needs; HT and TH are different outcomes.

## Events: a chosen part of the sample space

An **[[event]]** is any outcome, or group of outcomes, that we are interested in. It is a part (a **[[subset]]**) of the sample space.

- Roll a die. Event $E$: "a number greater than 4". $E=\{5,6\}$, so $P(E)=\tfrac26=\tfrac13$.
- Toss two coins. Event: "at least one head" $=\{\text{HH},\text{HT},\text{TH}\}$, so its probability is $\tfrac34$.
- Draw a card from ten cards numbered 1 to 10. Event: "a multiple of 3" $=\{3,6,9\}$, probability $\tfrac{3}{10}$.

An event that contains no outcome at all ("a 7 on a die") is an **[[impossible event]]**, probability 0. The event that contains **every** outcome ("a number from 1 to 6") is a **[[certain event]]**, probability 1.

**The event "not E".** Every outcome either is in $E$ or is not, so the outcomes of $E$ and of "not $E$" together make the whole sample space. Their counts add up to $n(S)$, so their probabilities add up to 1:

:::formula Probability of "not E"
$$P(\text{not }E)=1-P(E)$$
:::

From the bag of 5 red, 3 blue and 2 green marbles, $P(\text{red})=\tfrac{5}{10}$, so $P(\text{not red})=1-\tfrac12=\tfrac12$, without counting blue and green separately. "Not E" is called the **[[complementary event]]** of $E$.

```ng-numerical
id: spinner-event
title: An event on a spinner
question: A spinner has {{n}} equal sectors numbered 1 to {{n}}. What is the probability that it stops on a number greater than {{k}}?
var: n | 6 | 12 | 1
var: k | 1 | 5 | 1
answer: (n-k)/n
dp: 3
tol: 1
step: Event $=\{ {{k+1}},\dots,{{n}}\}$ has ${{n}}-{{k}}={{n-k}}$ outcomes.
step: $P=\dfrac{ {{n-k}} }{ {{n}} }=$ **{{(n-k)/n:3}}**
```

**In one breath:** An event is a group of outcomes, a subset of S; its probability is its count ÷ n(S). The empty event is impossible (0), the whole of S is certain (1), and P(not E) = 1 − P(E).

## Tree diagrams: one path, one outcome

When an experiment has **two or more stages** (toss a coin twice; choose a snack, then a drink), listing outcomes in your head is easy to get wrong. A **[[tree diagram]]** lists them for you. From a starting point draw one branch for each outcome of the first stage; from the end of each branch draw one branch for each outcome of the next stage. **Each path from the start to the right-hand end is one outcome.**

```ng-figure
id: two-coin-tree
title: Tree diagram: a coin tossed twice
svg:
<svg viewBox="0 0 320 196" role="img" aria-label="Tree diagram for tossing a coin twice: four paths HH, HT, TH, TT, each with probability one quarter" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M31.2,94.5 L110.8,55.5"/><path d="M31.2,101.5 L110.8,140.5"/><path d="M127.6,49.3 L202.4,28.7"/><path d="M127.6,54.7 L202.4,75.3"/><path d="M127.6,141.3 L202.4,120.7"/><path d="M127.6,146.7 L202.4,167.3" stroke="#E0B400" stroke-width="2.5"/><circle cx="24" cy="98" r="3" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" font-size="13" text-anchor="middle"><text x="118" y="57">H</text><text x="118" y="149">T</text><text x="212" y="31">H</text><text x="212" y="83">T</text><text x="212" y="123">H</text><text x="212" y="175">T</text></g><g fill="currentColor" stroke="none" font-size="11" text-anchor="middle"><text x="62" y="64">½</text><text x="62" y="142">½</text><text x="158" y="26">½</text><text x="170" y="82">½</text><text x="160" y="121">½</text><text x="158" y="176">½</text><text x="24" y="126">start</text><text x="118" y="12">1st toss</text><text x="212" y="8">2nd toss</text><text x="276" y="8">outcome</text><text x="262" y="31" font-size="12">HH</text><text x="298" y="31">¼</text><text x="262" y="83" font-size="12">HT</text><text x="298" y="83">¼</text><text x="262" y="123" font-size="12">TH</text><text x="298" y="123">¼</text><text x="262" y="175" font-size="12">TT</text><text x="298" y="175">¼</text></g></svg>
caption: Two branches, then two from each: 2 × 2 = 4 paths, so S = {HH, HT, TH, TT}, each with probability ¼.
part: 24, 98 | Start | Every path begins here.
part: 90, 66 | First toss | One branch for each outcome of the first toss, each ½.
part: 188.5, 32.5 | Path H then H | Following one path gives one outcome: HH.
part: 188.5, 163.5 | Path T then T | The last path: TT. Four paths in all.
```

Reading off the tree: two heads is one path out of four, $P(\text{HH})=\tfrac14$. One head and one tail is two paths (HT and TH), so $P=\tfrac24=\tfrac12$. The branch numbers (½ on every branch here) show that each stage is fair.

```ng-steps
id: menu-tree
title: Building a tree: one snack, then one drink
svg:
<svg viewBox="0 0 320 214" role="img" aria-label="Tree diagram: three snacks, each followed by two drinks, giving six outcomes" fill="none" stroke="currentColor" stroke-width="1.5"><g data-step="1"><circle cx="22" cy="106" r="3" fill="currentColor" stroke="none"/><path d="M26.3,101.8 L85.7,44.2"/><path d="M28.0,106.0 L84.0,106.0"/><path d="M26.3,110.2 L85.7,167.8"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="100" y="44">idli</text><text x="100" y="110">dosa</text><text x="100" y="176">vada</text></g></g><g data-step="2"><path d="M117.6,37.5 L168.4,20.5"/><path d="M117.6,42.5 L168.4,59.5"/><path d="M117.6,103.5 L168.4,86.5"/><path d="M117.6,108.5 L168.4,125.5"/><path d="M117.6,169.5 L168.4,152.5"/><path d="M117.6,174.5 L168.4,191.5"/><g fill="currentColor" stroke="none" font-size="11" text-anchor="start"><text x="180" y="22">tea</text><text x="180" y="66">milk</text><text x="180" y="88">tea</text><text x="180" y="132">milk</text><text x="180" y="154">tea</text><text x="180" y="198">milk</text></g></g><g data-step="3"><g fill="currentColor" stroke="none" font-size="11" text-anchor="start"><text x="214" y="22">idli, tea</text><text x="214" y="66">idli, milk</text><text x="214" y="88">dosa, tea</text><text x="214" y="132">dosa, milk</text><text x="214" y="154">vada, tea</text><text x="214" y="198">vada, milk</text></g><path d="M208,8 V206" stroke="#E0B400" stroke-width="2"/></g></svg>
step: **First stage.** From the start, one branch for each snack: idli, dosa, vada.
step: **Second stage.** From the end of **each** snack, one branch for each drink: tea or milk.
step: **Read the paths.** Each path is one outcome: 3 × 2 = **6** outcomes, so a random choice of both gives $P(\text{dosa, tea})=\tfrac16$ and $P(\text{milk})=\tfrac36=\tfrac12$.
```

```ng-mnemonic
id: branch-count
title: Counting the paths
trick: **"Branches multiply."**
meaning: 3 choices, then 2 choices from each: $3\times2=6$ paths. Three coins: $2\times2\times2=8$.
prompt: How many outcomes does tossing three coins have, and why?
```

```ng-draw
id: draw-two-coin-tree
title: Draw the tree for two coin tosses
svg: ref: notes#two-coin-tree
time: 3
```

```ng-numerical
id: three-coins
title: Paths on a bigger tree
question: Three fair coins are tossed. The tree has 8 equally likely paths. What is the probability of exactly {{h}} heads?
var: h | 0 | 3 | 1
let: w = 1 + 2*h*(3-h)/2
answer: w/8
dp: 3
tol: 1
step: Paths with exactly {{h}} heads: {{w}} of the 8 (count them on your tree).
step: $P=\dfrac{ {{w}} }{8}=$ **{{w/8:3}}**
```

**In one breath:** A tree diagram draws one branch per outcome at each stage; every path from start to end is one outcome, and the number of paths is the product of the choices. Count favourable paths over all paths.

## Going further (enrichment, not assessed)

The book's starred problems stretch these ideas. They are not exam content, but they are good puzzles for paper.

**Two dice.** Rolling two dice has $6\times6=36$ equally likely outcomes. A grid shows them all with their sums.

<figure class="fig" id="two-dice-grid">
<svg viewBox="0 0 260 244" role="img" aria-label="Grid of the 36 outcomes of two dice with their sums; the five cells with sum 8 are shaded" fill="none" stroke="currentColor" stroke-width="1"><rect x="52" y="36" width="30" height="30"/><rect x="52" y="66" width="30" height="30"/><rect x="52" y="96" width="30" height="30"/><rect x="52" y="126" width="30" height="30"/><rect x="52" y="156" width="30" height="30"/><rect x="52" y="186" width="30" height="30"/><rect x="82" y="36" width="30" height="30"/><rect x="82" y="66" width="30" height="30"/><rect x="82" y="96" width="30" height="30"/><rect x="82" y="126" width="30" height="30"/><rect x="82" y="156" width="30" height="30"/><rect x="82" y="186" width="30" height="30" fill="#E0B400" fill-opacity="0.4"/><rect x="112" y="36" width="30" height="30"/><rect x="112" y="66" width="30" height="30"/><rect x="112" y="96" width="30" height="30"/><rect x="112" y="126" width="30" height="30"/><rect x="112" y="156" width="30" height="30" fill="#E0B400" fill-opacity="0.4"/><rect x="112" y="186" width="30" height="30"/><rect x="142" y="36" width="30" height="30"/><rect x="142" y="66" width="30" height="30"/><rect x="142" y="96" width="30" height="30"/><rect x="142" y="126" width="30" height="30" fill="#E0B400" fill-opacity="0.4"/><rect x="142" y="156" width="30" height="30"/><rect x="142" y="186" width="30" height="30"/><rect x="172" y="36" width="30" height="30"/><rect x="172" y="66" width="30" height="30"/><rect x="172" y="96" width="30" height="30" fill="#E0B400" fill-opacity="0.4"/><rect x="172" y="126" width="30" height="30"/><rect x="172" y="156" width="30" height="30"/><rect x="172" y="186" width="30" height="30"/><rect x="202" y="36" width="30" height="30"/><rect x="202" y="66" width="30" height="30" fill="#E0B400" fill-opacity="0.4"/><rect x="202" y="96" width="30" height="30"/><rect x="202" y="126" width="30" height="30"/><rect x="202" y="156" width="30" height="30"/><rect x="202" y="186" width="30" height="30"/><g fill="currentColor" stroke="none" font-size="11" text-anchor="middle"><text x="67" y="30" font-weight="bold">1</text><text x="42" y="55" font-weight="bold">1</text><text x="67" y="55">2</text><text x="67" y="85">3</text><text x="67" y="115">4</text><text x="67" y="145">5</text><text x="67" y="175">6</text><text x="67" y="205">7</text><text x="97" y="30" font-weight="bold">2</text><text x="42" y="85" font-weight="bold">2</text><text x="97" y="55">3</text><text x="97" y="85">4</text><text x="97" y="115">5</text><text x="97" y="145">6</text><text x="97" y="175">7</text><text x="97" y="205">8</text><text x="127" y="30" font-weight="bold">3</text><text x="42" y="115" font-weight="bold">3</text><text x="127" y="55">4</text><text x="127" y="85">5</text><text x="127" y="115">6</text><text x="127" y="145">7</text><text x="127" y="175">8</text><text x="127" y="205">9</text><text x="157" y="30" font-weight="bold">4</text><text x="42" y="145" font-weight="bold">4</text><text x="157" y="55">5</text><text x="157" y="85">6</text><text x="157" y="115">7</text><text x="157" y="145">8</text><text x="157" y="175">9</text><text x="157" y="205">10</text><text x="187" y="30" font-weight="bold">5</text><text x="42" y="175" font-weight="bold">5</text><text x="187" y="55">6</text><text x="187" y="85">7</text><text x="187" y="115">8</text><text x="187" y="145">9</text><text x="187" y="175">10</text><text x="187" y="205">11</text><text x="217" y="30" font-weight="bold">6</text><text x="42" y="205" font-weight="bold">6</text><text x="217" y="55">7</text><text x="217" y="85">8</text><text x="217" y="115">9</text><text x="217" y="145">10</text><text x="217" y="175">11</text><text x="217" y="205">12</text><text x="142" y="12">first die</text><text x="18" y="126" transform="rotate(-90 18 126)">second die</text></g></svg>
<figcaption>The 36 outcomes of two dice. A sum of 8 happens in 5 cells, so P(sum 8) = 5/36; a sum of 7 happens in 6 cells, the most of any sum.</figcaption>
</figure>

**Without putting back.** A box has 3 red and 2 blue balls; one is drawn and kept aside, then a second is drawn. Think of the balls as R1, R2, R3, B1, B2: the first draw has 5 choices and the second only 4, so there are $5\times4=20$ equally likely ordered pairs. Both red: $3\times2=6$ pairs, so $P=\tfrac{6}{20}=0.3$. If the first ball were put back, there would be $5\times5=25$ pairs and $3\times3=9$ of them red-red.

**Guessing a test.** Three questions with four options each, all guessed: $4\times4\times4=64$ equally likely answer patterns. Exactly two right: choose which question is wrong (3 ways) and which wrong option was picked for it (3 ways), giving $\tfrac{9}{64}$.

**Probability from area.** A grain dropped at random on a square board 40 cm wide lands inside a circle of radius 10 cm drawn on it with probability $\tfrac{\text{area of circle}}{\text{area of board}}=\tfrac{\pi\times100}{1600}\approx0.20$.

```ng-explain
id: replace-or-not
prompt: In three lines, explain why drawing two balls without putting the first one back gives fewer possible outcomes than drawing with replacement.
lines: 3
answer: With replacement every ball is available both times, so the second draw has as many choices as the first. Without replacement the first ball is missing on the second draw, so it has one choice fewer, and the paths multiply to a smaller number.
```

**In one breath:** For two-stage experiments, count equally likely ordered pairs: 36 for two dice, 5 × 4 without replacement but 5 × 5 with it. When outcomes are spread over a region, probability can be a ratio of areas.
