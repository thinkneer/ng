## Derivation sheet: why every probability lies from 0 to 1, and P(not E) = 1 − P(E)

*About 8 lines · 5 minutes · the reasons behind the two rules used in almost every probability answer.*

**To prove:** for equally likely outcomes, $0\le P(E)\le1$ and $P(\text{not }E)=1-P(E)$.

<figure class="fig">
<svg viewBox="0 0 320 130" role="img" aria-label="A sample space drawn as a box of outcomes; the event E is a shaded part, the rest is not E" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="20" y="20" width="280" height="80" rx="6" class="u" stroke-width="2"/><rect x="28" y="28" width="110" height="64" rx="4" fill="#E0B400" fill-opacity="0.35" stroke="none"/><g fill="currentColor" stroke="none">
<circle cx="50" cy="45" r="4"/><circle cx="80" cy="45" r="4"/><circle cx="110" cy="45" r="4"/><circle cx="50" cy="75" r="4"/><circle cx="80" cy="75" r="4"/><circle cx="170" cy="45" r="4"/><circle cx="200" cy="45" r="4"/><circle cx="230" cy="45" r="4"/><circle cx="260" cy="45" r="4"/><circle cx="170" cy="75" r="4"/><circle cx="200" cy="75" r="4"/><circle cx="230" cy="75" r="4"/></g><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="83" y="118">E: 5 outcomes</text><text x="215" y="118">not E: 7 outcomes</text><text x="160" y="13">S: 12 equally likely outcomes</text></g></svg>
<figcaption>Every outcome of S lies either in E or in "not E", never in both.</figcaption>
</figure>

1. **Count.** Let $S$ have $n$ equally likely outcomes, of which $m$ are in $E$. Then $P(E)=\dfrac mn$.
2. **Bounds.** $m$ cannot be negative and cannot exceed $n$: $0\le m\le n$. Divide by $n$:
$$0\le\frac mn\le1$$
3. **The ends.** $m=0$ (no favourable outcome) gives 0, an impossible event; $m=n$ (every outcome) gives 1, a certain event.
4. **Not E.** The outcomes not in $E$ number $n-m$, so
$$P(\text{not }E)=\frac{n-m}{n}=1-\frac mn$$
$$\boxed{P(\text{not }E)=1-P(E)}$$

**Marks examiners look for:** $P(E)=\tfrac mn$ with $m$ and $n$ named; $0\le m\le n$ divided by $n$; the count $n-m$ for "not E"; the boxed result.

## Famous problem: The unfinished game

In 1654 a gambler asked Blaise Pascal a puzzle, and Pascal wrote to Pierre de Fermat about it. Two players, A and B, put 32 coins each into a pot; the first to win 3 rounds takes all 64. Each round is a fair 50–50 chance. The game stops when A has won 2 rounds and B has won 1. How should the 64 coins be shared fairly? Try it on paper before you open the solution.

<details><summary>Our worked solution</summary>

At most **two more rounds** would settle it. Imagine both are played, even if the first one already decides the game. With a tree, the two rounds have 4 equally likely outcomes:

AA, AB, BA, BB

A takes the pot unless B wins **both** rounds. So A wins in 3 of the 4 outcomes, B in 1:

$$P(\text{A wins})=\frac34,\qquad P(\text{B wins})=\frac14$$

A fair share gives each player the pot times their probability of winning:

$$\text{A: }\tfrac34\times64=48\text{ coins},\qquad\text{B: }\tfrac14\times64=16\text{ coins}$$

Splitting by rounds already won (2 : 1, giving A about 43 coins) is **not** fair: it looks back, while probability looks forward at what could still happen. Counting the futures like this is how probability began as a subject.

</details>

## Famous problem: Galileo's three dice

Players in Italy noticed, around 1600, that with three dice a total of 10 came up a little more often than a total of 9, although each total can be made in six ways:

9 = 1+2+6 = 1+3+5 = 1+4+4 = 2+2+5 = 2+3+4 = 3+3+3<br>
10 = 1+3+6 = 1+4+5 = 2+2+6 = 2+3+5 = 2+4+4 = 3+3+4

They asked Galileo why. Can you find the reason?

<details><summary>Our worked solution</summary>

The six "ways" are not equally likely. The equally likely outcomes are the ordered triples (first die, second die, third die): $6\times6\times6=216$ of them. Count the orders of each way:

- three different numbers (like 1, 2, 6) can come in $3\times2\times1=6$ orders;
- two the same (like 1, 4, 4) in 3 orders (the odd one is first, second or third);
- all three the same (3, 3, 3) in only 1 order.

**Total 9:** $6+6+3+3+6+1=25$ triples. **Total 10:** $6+6+3+6+3+3=27$ triples.

$$P(9)=\frac{25}{216}\approx0.116,\qquad P(10)=\frac{27}{216}=0.125$$

The difference comes from 3 + 3 + 3, which can happen in only one way. It is the same mistake as saying two coins have three outcomes: always count the equally likely outcomes, not the kinds of result.

</details>
