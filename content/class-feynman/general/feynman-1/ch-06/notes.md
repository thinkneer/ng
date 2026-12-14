# Lecture 6 · Probability

**Read the lecture:** [Feynman Lectures, Vol I, Lecture 6](https://www.feynmanlectures.caltech.edu/I_06.html), free on Caltech's site. Read it once straight through, then come back here to understand it, draw it and test yourself.

Physics is supposed to predict. Yet a great deal of nature can only be predicted on average: which atom of a radioactive sample decays next, which way a molecule of air will be heading a second from now, how many heads a hundred coin tosses will give. This lecture builds the small toolkit physicists use when exact prediction is impossible: what a probability means, how much results scatter around the average, how far a random walker drifts, how to describe a spread of possible values, and finally the surprise of quantum mechanics, where chance is not ignorance but the way nature works.

:::tip You need from earlier
- Fractions, percentages and square roots (Class 9–10 Maths)
- Probability of simple events with coins and dice (Class 10 Maths, Probability)
- Molecules in constant random motion (Lecture 1; Class 11 Physics, Kinetic Theory)
- Momentum $p = mv$ and the uncertainty principle in words (Class 11 Physics, Laws of Motion; Lecture 2)
:::

## 6-1 · Chance and likelihood

What does it mean to say a coin has a "50 % chance" of landing heads? Feynman's answer is practical, like his answer about time: imagine repeating the toss a great many times under the same conditions. The **[[probability]]** of heads is the fraction of tosses that come up heads, in the limit of very many tosses. Each toss is one **[[trial]]**; the outcome we are counting is the event.

:::formula Probability as a fraction of trials
$P(A) \approx \dfrac{N_A}{N}$ for a large number of trials $N$

$N_A$ = trials in which $A$ happened. $0 \le P \le 1$.
:::

For a fair coin or die we can often guess the probability before experimenting, by symmetry: nothing favours one face over another, so each of the six faces of a die has probability $1/6$. That guess is a prediction, and the experiment is its test. A die that comes up six in a third of a thousand throws is not fair, however it looks.

Once you know a probability, you can predict the **[[expected value|expected-value]]**: the number of times you expect the event in $N$ trials, $N P$. In 600 throws of a fair die you expect 100 sixes. Not exactly 100: you would be mildly surprised by 100 on the dot. How far from 100 is normal is the subject of the next section.

Two more rules carry most of the weight. If two events cannot both happen (a die cannot show a 2 and a 5 at once), the probability of one *or* the other is the sum: $1/6 + 1/6 = 1/3$. If two events do not influence each other, they are **[[independent events|independent-events]]**, and the probability of both is the product: two sixes on two dice has probability $1/6 \times 1/6 = 1/36$.

:::formula Adding and multiplying probabilities
Either of two exclusive events: $P(A\text{ or }B) = P(A) + P(B)$

Both of two independent events: $P(A\text{ and }B) = P(A)\,P(B)$
:::

```ng-mnemonic
id: l06-or-and
title: When to add, when to multiply
trick: **OR adds, AND multiplies**
meaning: Either of two events that can't happen together: **add** the probabilities. Two independent events both happening: **multiply** them.
prompt: Do you add or multiply probabilities for two independent events both happening?
```

Feynman also stresses that a probability depends on what you know. Before a card is turned over, the chance it is an ace is $4/52$. If you glimpse a corner and see it is a face card or an ace, the chance changes. The card has not changed; your knowledge has. In classical physics, probability measures incomplete knowledge. Keep that in mind: section 6-5 will turn it upside down.

```ng-numerical
id: l06-expected-count
title: How many should you expect?
question: A fair die is thrown {{N}} times. How many times do you expect it to show a number greater than 4?
var: N | 60 | 1200 | 60
answer: N/3
unit: times
dp: 0
tol: 1
step: Greater than 4 means 5 or 6: $P = \tfrac16 + \tfrac16 = \tfrac13$
step: Expected number $= NP = {{N}}\times\tfrac13 =$ **{{N/3:0}}**
```

**In one breath:** a probability is the fraction of times an event happens in very many trials; symmetry can predict it, experiment tests it. Exclusive events add, independent events multiply, and the expected count in $N$ trials is $NP$.

## 6-2 · Fluctuations

Toss a coin 10 times and count the heads. Do it again. You will not get 5 every time: you will get 4, 6, 5, 7, 3… The result jumps around the expected value. These departures from the average are **[[fluctuations|fluctuation]]**, and they are not a failure of the theory: the theory predicts them.

The chance of exactly $k$ heads in $N$ tosses comes from counting. Each particular sequence of $N$ tosses (say HHTH…) has probability $(1/2)^N$, and the number of sequences with exactly $k$ heads is the number of ways to choose which $k$ tosses are heads, $\binom{N}{k}$. This gives the **[[binomial distribution]]**.

:::formula Chance of k heads in N tosses
$P(k) = \dbinom{N}{k}\left(\tfrac12\right)^{N}$

$\binom{N}{k} = \dfrac{N!}{k!\,(N-k)!}$, the number of ways to pick which tosses are heads.
:::

For 10 tosses there are $2^{10} = 1024$ equally likely sequences. Only one is all tails, but 252 of them have exactly five heads. So even the most likely result, 5 heads, turns up only about a quarter of the time ($252/1024 = 24.6$ %).

```ng-figure
id: l06-heads-chart
title: How many heads in 10 tosses?
svg:
<svg viewBox="0 0 320 200" role="img" aria-label="Bar chart of the chance of 0 to 10 heads in 10 coin tosses: a symmetric hump with its peak at 5 heads, about one quarter, falling to almost nothing at 0 and 10" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M28,160 H300" stroke-width="1.5"/>
<path d="M28,160 V28" stroke-width="1"/>
<g class="uf" stroke="none">
<rect x="34" y="159.5" width="18" height="0.5"/>
<rect x="58" y="155.2" width="18" height="4.8"/>
<rect x="82" y="138.6" width="18" height="21.4"/>
<rect x="106" y="102.9" width="18" height="57.1"/>
<rect x="130" y="60" width="18" height="100"/>
<rect x="178" y="60" width="18" height="100"/>
<rect x="202" y="102.9" width="18" height="57.1"/>
<rect x="226" y="138.6" width="18" height="21.4"/>
<rect x="250" y="155.2" width="18" height="4.8"/>
<rect x="274" y="159.5" width="18" height="0.5"/>
</g>
<rect x="154" y="40" width="18" height="120" fill="#E0B400" stroke="none"/>
<g fill="currentColor" stroke="none">
<text x="43" y="178" text-anchor="middle">0</text>
<text x="163" y="178" text-anchor="middle">5</text>
<text x="283" y="178" text-anchor="middle">10</text>
<text x="163" y="196" text-anchor="middle">number of heads in 10 tosses</text>
<text x="163" y="32" text-anchor="middle">24.6 %</text>
<text x="34" y="22">chance</text>
</g>
</svg>
caption: Our chart of the binomial distribution for 10 fair tosses. The result scatters around 5; landing exactly on 5 happens only about one time in four.
part: 163, 110 | Exactly 5 heads | The most likely single result, yet only 252 of 1024 sequences: 24.6 %.
part: 115, 135 | Exactly 3 heads | 120 of 1024 sequences, 11.7 %; 7 heads is just as likely.
part: 43, 145 | No heads at all | Only one sequence of 1024: about 0.1 %.
part: 211, 90 | 6 heads | 210 of 1024, 20.5 %: one more or one fewer than 5 is nearly as likely as 5 itself.
```

```ng-draw
id: l06-draw-heads-chart
title: Sketch the chance of each number of heads
svg: ref: notes#l06-heads-chart
time: 3
```

How big is a typical fluctuation? The usual measure is the **[[standard deviation]]** $\sigma$, the root-mean-square distance of the results from the expected value. For $N$ tosses of a fair coin it is $\sqrt{N}/2$. For 100 tosses, $\sigma = 5$: getting between 45 and 55 heads is normal, and in fact happens about 73 % of the time. For 10 000 tosses, $\sigma = 50$.

:::formula Typical fluctuation in the number of heads
$\sigma = \dfrac{\sqrt{N}}{2}$, so $\dfrac{\sigma}{N} = \dfrac{1}{2\sqrt{N}}$

General event of probability $p$: $\sigma = \sqrt{Np(1-p)}$.
:::

Look at what this says. The fluctuation in the *number* grows with $N$, but only as $\sqrt{N}$, so the fluctuation in the *fraction* shrinks as $1/\sqrt{N}$. That is why a probability defined as "the fraction in many trials" makes sense at all: the fraction settles down, the **[[law of large numbers]]**. It is also why a pressure gauge on a tank of gas reads steadily even though each molecular hit is random: with $10^{23}$ hits, the fractional wobble is a few parts in $10^{12}$.

```ng-graph
id: l06-fraction-wobble
title: How the scatter in the fraction shrinks
x: number of tosses N | 1 | 2000
y: scatter in the fraction | 0 | 0.2
curve: σ/N | 1/(2*sqrt(x))
note: The scatter falls as $1/(2\sqrt{N})$: 100 times more tosses give a fraction only 10 times steadier.
```

```ng-numerical
id: l06-sigma-tosses
title: What counts as a normal scatter?
question: A fair coin is tossed {{N}} times. What is the standard deviation of the number of heads?
var: N | 100 | 10000 | 100
answer: sqrt(N)/2
unit: heads
dp: 1
tol: 2
step: $\sigma = \dfrac{\sqrt{N}}{2} = \dfrac{\sqrt{ {{N}} }}{2}$
step: $\sigma =$ **{{sqrt(N)/2:1}} heads** around an expected {{N/2}}
```

```ng-mnemonic
id: l06-root-n
title: The root-N rule
trick: **Noise grows as root N; the share steadies as one over root N**
meaning: In $N$ random trials the scatter in the **count** is about $\sqrt{N}$ (times a constant); the scatter in the **fraction** is about $1/\sqrt{N}$.
prompt: How does the scatter in a count of N random trials grow with N?
```

**In one breath:** repeated trials scatter around the expected value. For coin tosses the number of heads follows the binomial distribution with standard deviation $\sqrt{N}/2$, so the count wobbles more but the fraction steadies as $1/\sqrt{N}$.

## 6-3 · The random walk

Now a problem that runs through all of physics, the **[[random walk]]**. A walker stands at a point and takes steps of equal length, each one forward or backward at random, like a coin toss deciding each step. After $N$ steps, how far is the walker from the start?

On average the displacement is zero: forward and back are equally likely. But that does not mean the walker stays home. Ask instead for the average of the *square* of the distance. Call the distance after $N$ steps $D_N$ and the step length 1. The next step changes it to $D_N + 1$ or $D_N - 1$, with equal chance, so

$$D_{N+1}^2 = D_N^2 \pm 2D_N + 1.$$

Averaged over many walkers, the $\pm 2D_N$ terms cancel, leaving $\langle D_{N+1}^2\rangle = \langle D_N^2\rangle + 1$. Each step adds exactly 1 to the mean square distance. Starting from zero, after $N$ steps $\langle D_N^2 \rangle = N$, and the root-mean-square distance is $\sqrt{N}$.

:::formula Random-walk distance
$D_\text{rms} = \sqrt{\langle D_N^2\rangle} = \ell\sqrt{N}$

$\ell$ = length of one step; $N$ = number of steps. Same in 1, 2 or 3 dimensions, with random directions.
:::

```ng-derive
id: l06-derive-random-walk
title: Why a random walker gets √N steps away
prompt: A walker takes steps of length 1, each forward or backward with equal chance. Show that the mean square distance after $N$ steps is $N$, and hence that the typical distance is $\sqrt{N}$.
time: 6
check: Write $D_{N+1} = D_N \pm 1$ and square it: $D_{N+1}^2 = D_N^2 \pm 2D_N + 1$ | 1
check: Average over many walkers: the $\pm2D_N$ term averages to zero | 1
check: So $\langle D_{N+1}^2\rangle = \langle D_N^2\rangle + 1$, each step adds 1 | 1
check: From $D_0 = 0$: $\langle D_N^2\rangle = N$, so $D_\text{rms} = \sqrt{N}$ | 1
```

This is exactly the coin-toss result in disguise: the distance is (heads − tails), and its spread grows as $\sqrt{N}$.

```ng-figure
id: l06-random-walk
title: One random walk of 36 steps
svg:
<svg viewBox="0 0 320 200" role="img" aria-label="Graph of a walker's distance from the start against the number of steps: a jagged path wandering below and then above zero, between two dashed curves that widen as the square root of the number of steps" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M30,100 H305" stroke-width="0.8" stroke-dasharray="2 3"/>
<path d="M30,24 V176" stroke-width="1"/>
<polyline class="u" stroke-dasharray="5 4" points="30,100.0 45,88.7 60,84.0 75,80.4 90,77.4 105,74.7 120,72.3 135,70.1 150,68.0 165,66.1 180,64.2 195,62.5 210,60.8 225,59.2 240,57.7 255,56.2 270,54.7 285,53.4 300,52.0"/>
<polyline class="u" stroke-dasharray="5 4" points="30,100.0 45,111.3 60,116.0 75,119.6 90,122.6 105,125.3 120,127.7 135,129.9 150,132.0 165,133.9 180,135.8 195,137.5 210,139.2 225,140.8 240,142.3 255,143.8 270,145.3 285,146.6 300,148.0"/>
<polyline stroke-width="2" points="30,100 37.5,108 45,116 52.5,124 60,116 67.5,108 75,100 82.5,108 90,116 97.5,108 105,116 112.5,108 120,116 127.5,108 135,116 142.5,124 150,116 157.5,108 165,100 172.5,92 180,84 187.5,76 195,68 202.5,76 210,68 217.5,76 225,68 232.5,60 240,68 247.5,60 255,68 262.5,60 270,68 277.5,76 285,84 292.5,76 300,68"/>
<circle cx="300" cy="68" r="4" fill="#E0B400" stroke="none"/>
<g fill="currentColor" stroke="none">
<text x="36" y="20">distance from start</text>
<text x="300" y="40" text-anchor="end">+√N</text>
<text x="300" y="166" text-anchor="end">−√N</text>
<text x="300" y="192" text-anchor="end">number of steps N</text>
</g>
</svg>
caption: Our sketch of one walk with steps of ±1. The path wanders back and forth; the dashed curves at ±√N show the typical distance after N steps, about 6 after 36 steps.
part: 30, 100 | Start | Distance zero; on average the walker never moves, but the square of the distance grows.
part: 142, 124 | Wandering back | A random walk often returns to and crosses its start: it has no memory.
part: 210, 61 | Typical distance √N | The dashed curve: the root-mean-square distance after N steps.
part: 285, 84 | After 36 steps | This walker ended 4 steps from home; a typical walker is about √36 = 6 away.
```

```ng-draw
id: l06-draw-random-walk
title: Draw a random walk and its √N envelope
svg: ref: notes#l06-random-walk
time: 4
```

Why does it matter? A molecule in the air is a random walker. It flies a short distance, its **[[mean free path]]** (about $7\times10^{-8}$ m at room conditions), hits another molecule and sets off in a new direction. At about 500 m/s it makes some $7\times10^{9}$ such steps a second, but it gets only about $\sqrt{N}$ steps away. This slow spreading by random steps is **[[diffusion]]**, and the same mathematics describes the jiggling of a pollen grain in water ([[Brownian motion|brownian-motion]]), heat spreading through a rod and the escape of light from the centre of the Sun.

:::skeleton Estimate: how far a perfume molecule wanders in one second
**Given:** mean free path $\ell \approx 7\times10^{-8}$ m; speed $v \approx 500$ m/s.<br>
**To find:** the rms distance in 1 s.

$$N = \frac{v}{\ell} = \frac{500}{7\times10^{-8}}$$

$$N \approx 7\times10^{9}\ \text{steps}$$

$$D = \ell\sqrt{N} = 7\times10^{-8}\times8.4\times10^{4}$$

$$\boxed{D \approx 6\ \text{mm}}$$

Though it flies 500 m in that second, the molecule ends up only millimetres away; in an hour, about 35 cm. A smell crosses a room by air currents, not by diffusion.
:::

```ng-numerical
id: l06-walk-distance
title: How far does the walker get?
question: A walker takes {{N}} steps of {{l}} m, each in a random direction. Roughly how far from the start will the walker typically be?
var: N | 100 | 10000 | 100
var: l | 0.5 | 1 | 0.1
answer: l*sqrt(N)
unit: m
dp: 1
tol: 2
step: $D_\text{rms} = \ell\sqrt{N} = {{l}}\times\sqrt{ {{N}} }$
step: $D_\text{rms} =$ **{{l*sqrt(N):1}} m**, against {{l*N:0}} m walked
```

**In one breath:** in a random walk the average displacement is zero, but each step adds one to the mean square distance, so the typical distance after $N$ steps is $\ell\sqrt{N}$. Molecules diffuse this way: fast steps, slow spreading.

## 6-4 · A probability distribution

So far the results were whole numbers: 5 heads, 4 steps. Many quantities are continuous: where a walker ends up after many tiny steps, the speed of a molecule, the time an atom waits before decaying. The chance of any one exact value is zero, so we ask for the chance of landing in a small range. The **[[probability density]]** $p(x)$ is defined so that the chance of a value between $x$ and $x + \Delta x$ is $p(x)\,\Delta x$. The total area under $p(x)$ is 1: the value has to be somewhere.

:::formula Probability from a density
$P(x \text{ to } x+\Delta x) = p(x)\,\Delta x$

$P(a < x < b)$ = area under $p(x)$ from $a$ to $b$; total area = 1.
:::

When many small random contributions add up, like the steps of a walk, the distribution of the total takes a universal bell shape, the **[[normal distribution]]** (also called the Gaussian), centred on the average and with a width set by the standard deviation $\sigma$. For the random walk, $\sigma = \ell\sqrt{N}$: the bell spreads as the walk goes on.

:::formula The normal distribution
$p(x) = \dfrac{1}{\sigma\sqrt{2\pi}}\,e^{-x^2/2\sigma^2}$

About 68 % of values lie within $\pm\sigma$, 95 % within $\pm2\sigma$, 99.7 % within $\pm3\sigma$.
:::

```ng-graph
id: l06-bell
title: The bell curve and its width
x: x | -10 | 10
y: p(x) | 0 | 0.5
curve: p | exp(-x^2/(2*s^2))/(s*sqrt(2*pi))
slider: s | $\sigma$ | 1 | 5 | 0.5 | 2
preset: After 4 steps | s=2
preset: After 16 steps | s=4
note: Widen $\sigma$ and the bell gets lower: the area under it always stays 1. For a random walk with unit steps, $\sigma = \sqrt{N}$.
```

```ng-mnemonic
id: l06-68-95
title: How much of a bell lies near the middle
trick: **68 – 95 – 99.7**
meaning: Within **1σ**: 68 %. Within **2σ**: 95 %. Within **3σ**: 99.7 %. A result beyond 3σ happens about 3 times in a thousand.
prompt: What fraction of a normal distribution lies within ±2σ of the mean?
```

Even two dice show how adding random things builds a hump. One die is flat: each face 1/6. The sum of two is already peaked at 7, because more combinations make 7 than any other total.

```ng-fill
id: l06-two-dice
title: The sum of two dice
cols: Sum | Ways (of 36) | Probability
row: 2 | [[1]] | [[1/36]]
row: 4 | [[3]] | [[1/12]]
row: 7 | [[6]] | [[1/6]]
row: 10 | [[3]] | [[1/12]]
row: 12 | [[1]] | [[1/36]]
```

```ng-steps
id: l06-build-distribution
title: How to measure a probability distribution
step: **Repeat the experiment** many times: throw the dice, release the walker, time the decays.
step: **Sort the results into bins** of equal width $\Delta x$ and count how many land in each.
step: **Divide each count by** (total trials × $\Delta x$): this estimates the density $p(x)$.
step: **Check the total area** under the bars is 1, and compare with the predicted curve.
step: **Expect scatter in each bar** of about the square root of its count: the root-N rule again.
```

**In one breath:** for a continuous quantity we use a probability density, whose area over a range is the chance of landing there. Adding many random bits gives the bell-shaped normal distribution, with 68 % of results within one standard deviation.

## 6-5 · The uncertainty principle

Until now probability meant ignorance: if we knew every detail of the coin's flip, we could in principle predict it. Quantum mechanics says something stranger. For an electron, the most we can ever know is a probability distribution for its position and another for its momentum, and the two widths cannot both be small. If $\Delta x$ is the spread in position and $\Delta p$ the spread in **[[momentum]]**, then

:::formula The uncertainty principle
$\Delta x\,\Delta p \ge \dfrac{\hbar}{2}$

$\hbar = h/2\pi = 1.055\times10^{-34}$ J s; $\Delta x$, $\Delta p$ are standard deviations.
:::

This is the [[uncertainty principle]] met in Lecture 2, now stated as a fact about probability distributions. It is not a statement about clumsy instruments: no better apparatus beats it. Squeeze an electron into a smaller region and its momentum distribution must spread out.

The numbers decide where this matters. For an electron ($m = 9.11\times10^{-31}$ kg) confined to an atom, $\Delta x \approx 10^{-10}$ m:

$$\Delta p \ge \frac{1.055\times10^{-34}}{2\times10^{-10}} = 5.3\times10^{-25}\ \text{kg m/s}$$

$$\Delta v = \frac{\Delta p}{m} \approx 5.8\times10^{5}\ \text{m/s}$$

A spread of hundreds of kilometres a second: the electron in an atom cannot sit still, and that is why atoms do not collapse. For a cricket ball known to within a millimetre, the minimum spread in speed is about $3\times10^{-31}$ m/s, far beyond any measurement. Quantum fuzziness is real everywhere, but only visible at atomic scale.

```ng-numerical
id: l06-electron-box
title: How fast must a trapped electron jiggle?
question: An electron is confined to a region {{dx}} nm wide. What is the smallest possible spread in its speed? ($\hbar = 1.055\times10^{-34}$ J s, $m_e = 9.11\times10^{-31}$ kg)
var: dx | 0.1 | 2 | 0.1
let: dp = 1.055e-34/(2*dx*1e-9)
answer: dp/9.11e-31
unit: m/s
dp: 0
tol: 2
step: $\Delta p \ge \dfrac{\hbar}{2\Delta x} = \dfrac{1.055\times10^{-34}}{2\times{{dx}}\times10^{-9}} = {{dp*1e25:2}}\times10^{-25}$ kg m/s
step: $\Delta v = \dfrac{\Delta p}{m_e} =$ **{{dp/9.11e-31:0}} m/s**
```

The picture of an atom that follows is an **[[electron cloud]]**: not an electron going round on a track, but a probability density, thick where the electron is likely to be found and thin elsewhere. This is the deep turn in the lecture: in classical physics probability is a confession of ignorance; in quantum physics it is the most complete description there is.

```ng-compare
id: l06-classical-vs-quantum-chance
title: Chance in classical and quantum physics
cols: Classical (coin, gas) | Quantum (electron)
row: Why we use probability | we don't know every detail | nature fixes only probabilities
row: Could more knowledge remove it? | yes, in principle | no, not even in principle
row: Position and momentum | both can be known exactly | spreads obey $\Delta x\,\Delta p \ge \hbar/2$
row: Picture of an atom's electron | a tiny planet on an orbit | a cloud of probability density
```

```ng-mnemonic
id: l06-squeeze
title: Squeeze one, the other bulges
trick: **Squeeze the place, the push bulges**
meaning: Make the spread in **position** $\Delta x$ smaller and the spread in **momentum** $\Delta p$ must grow: $\Delta x\,\Delta p \ge \hbar/2$.
prompt: What happens to an electron's momentum spread when you confine it to a smaller region?
```

:::tip Where Feynman goes next
Lecture 37 (Quantum Behavior) shows probability amplitudes at work in the two-slit experiment; Lectures 39 to 41 use random motion for gases and Brownian movement; Lecture 43 turns the random walk into diffusion; Lecture 7 returns to prediction with the clockwork of gravity.
:::

**In one breath:** in quantum mechanics probability is fundamental: position and momentum have spreads with $\Delta x\,\Delta p \ge \hbar/2$. For an electron in an atom this forces speeds of hundreds of km/s; for a ball it is far too small to notice.

## Explain it to a friend

Feynman's test of understanding: can you explain it simply to someone who has not studied it? Close the app and do this on paper first.

```ng-explain
id: l06-explain-to-a-friend
prompt: Explain to a friend in Class 9, in six lines and without formulas, (a) why 100 coin tosses rarely give exactly 50 heads, yet a million tosses give very close to half heads, and (b) why a smell spreads through still air so much more slowly than the molecules fly.
lines: 6
answer: (a) Each toss is random, so the count wanders around 50; the typical wander grows only like the square root of the number of tosses (about 5 for 100), so the share of heads gets closer to a half as tosses pile up (within about 0.05 % for a million). (b) A molecule flies fast but collides billions of times a second, each time heading off in a new direction; like a drunk walker it gets only the square root of its number of steps away, a few millimetres in a second.
```

**In one breath:** probability is the fraction in many trials; random scatter grows as $\sqrt{N}$ while fractions steady as $1/\sqrt{N}$; random walkers get $\ell\sqrt{N}$ away; many random bits make a bell curve; and in quantum mechanics probability is the whole truth, with $\Delta x\,\Delta p \ge \hbar/2$.
