# Ch 14 · Probability — sheets

## Derivation sheet: The addition rule

*About 9 lines · 6 minutes.*

**To prove:** P(A ∪ B) = P(A) + P(B) − P(A ∩ B) for any two events.

<figure class="fig">
<svg viewBox="0 0 320 176" role="img" aria-label="Venn diagram: A kept whole, the part of B outside A is gold" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="8" y="8" width="304" height="160" rx="8" stroke-opacity="0.4"/><path d="M160,40.8 A62 62 0 1 1 160,143.2 A62 62 0 0 0 160,40.8 Z" fill="#E0B400" fill-opacity="0.45" stroke="none"/><circle cx="125" cy="92" r="62"/><circle cx="195" cy="92" r="62"/><text x="66" y="44" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">A</text><text x="254" y="44" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">B</text><text x="300" y="26" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">S</text></svg>
<figcaption>A stays whole. Gold: B − A, the part of B outside A.</figcaption>
</figure>

1. Cut the union into two pieces that do not overlap:
$$A\cup B=A\cup(B-A)$$
2. Axiom 3 adds them:
$$\begin{aligned}P(A\cup B)=\;&P(A)\\&+P(B-A)\quad(1)\end{aligned}$$
3. Cut B in the same way:
$$B=(A\cap B)\cup(B-A)$$
4. Axiom 3 again:
$$\begin{aligned}P(B)=\;&P(A\cap B)\\&+P(B-A)\quad(2)\end{aligned}$$
5. Take (2) away from (1). The gold piece disappears:
$$\boxed{\begin{aligned}P(A\cup B)=\;&P(A)+P(B)\\&-P(A\cap B)\end{aligned}}$$

**Why not simply count?** Counting needs equally likely outcomes. This proof needs only the axioms, so it is also true for a loaded die.

**Marks examiners look for:** both cuts written as sets · “mutually exclusive” said each time · axiom 3 named · the elimination.

## Derivation sheet: Three events

*About 10 lines · 7 minutes.*

**To prove:** the rule for P(A ∪ B ∪ C).

<figure class="fig">
<svg viewBox="0 0 300 210" role="img" aria-label="Three overlapping circles A, B, C with the chances of the seven regions" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="6" width="288" height="198" rx="8" stroke-opacity="0.4"/><circle cx="116" cy="84" r="58"/><circle cx="184" cy="84" r="58"/><circle cx="150" cy="138" r="58"/><text x="52" y="44" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">A</text><text x="248" y="44" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">B</text><text x="220" y="186" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">C</text><text x="90" y="76" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">0.25</text><text x="210" y="76" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">0.10</text><text x="150" y="172" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">0.10</text><text x="150" y="68" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">0.15</text><text x="114" y="122" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">0.05</text><text x="186" y="122" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">0.10</text><text x="150" y="106" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">0.05</text><text x="34" y="192" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">0.20</text></svg>
<figcaption>Eight regions. Numbers for a check at the end.</figcaption>
</figure>

1. Call the last two events one event: E = B ∪ C.
2. The rule for two events, for A and E:
$$\begin{aligned}P(A\cup E)=\;&P(A)+P(E)\\&-P(A\cap E)\end{aligned}$$
3. The same rule for E:
$$\begin{aligned}P(E)=\;&P(B)+P(C)\\&-P(B\cap C)\end{aligned}$$
4. Open the bracket with the distributive law:
$$\begin{aligned}A\cap E=\;&(A\cap B)\\&\cup(A\cap C)\end{aligned}$$
5. The rule once more. What the two share is A ∩ B ∩ C:
$$\begin{aligned}P(A\cap E)=\;&P(A\cap B)\\&+P(A\cap C)\\&-P(A\cap B\cap C)\end{aligned}$$
6. Put lines 3 and 5 into line 2. The minus before P(A ∩ E) turns the last sign:
$$\boxed{\begin{aligned}&P(A\cup B\cup C)\\&=P(A)+P(B)+P(C)\\&\;-P(A\cap B)-P(B\cap C)\\&\;-P(A\cap C)+P(A\cap B\cap C)\end{aligned}}$$

**Check with the drawing:** 1.2 − 0.45 + 0.05 = 0.8, and outside the circles there is 0.2.

**Marks examiners look for:** E = B ∪ C · the two-event rule used three times · the distributive law · the plus sign of the last term.

## Famous problem: The interrupted game

Two players toss a fair coin again and again. Each H is a point for Asha, each T a point for Bano. Who first has 6 points gets the whole prize of 64 sweets. The game is stopped when Asha has 4 points and Bano 3. How should they share?

This kind of question is what Blaise Pascal and Pierre de Fermat wrote letters about in 1654. Many books let the history of probability begin there.

**Try on paper:** (1) Asha needs 2 more points, Bano 3. After how many more tosses is the game surely over? (2) Imagine that they always play so many. List the rows and share the sweets fairly.

<details><summary>Our worked solution</summary>

**(1)** After 4 more tosses. With fewer than 2 heads in them there are at least 3 tails, so one of the two has finished.

**(2)** The 16 rows of four tosses are equally likely. Asha wins if there are at least two H:

<figure class="fig">
<svg viewBox="0 0 340 142" role="img" aria-label="The sixteen ways four more rounds can go; eleven with at least two H are gold" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="10" y="8" width="74" height="25" rx="4" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="47" y="25" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">HHHH</text><rect x="92" y="8" width="74" height="25" rx="4" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="129" y="25" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">HHHT</text><rect x="174" y="8" width="74" height="25" rx="4" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="211" y="25" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">HHTH</text><rect x="256" y="8" width="74" height="25" rx="4" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="293" y="25" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">HHTT</text><rect x="10" y="40" width="74" height="25" rx="4" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="47" y="57" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">HTHH</text><rect x="92" y="40" width="74" height="25" rx="4" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="129" y="57" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">HTHT</text><rect x="174" y="40" width="74" height="25" rx="4" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="211" y="57" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">HTTH</text><rect x="256" y="40" width="74" height="25" rx="4" stroke-opacity="0.4"/><text x="293" y="57" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">HTTT</text><rect x="10" y="72" width="74" height="25" rx="4" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="47" y="89" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">THHH</text><rect x="92" y="72" width="74" height="25" rx="4" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="129" y="89" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">THHT</text><rect x="174" y="72" width="74" height="25" rx="4" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="211" y="89" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">THTH</text><rect x="256" y="72" width="74" height="25" rx="4" stroke-opacity="0.4"/><text x="293" y="89" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">THTT</text><rect x="10" y="104" width="74" height="25" rx="4" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="47" y="121" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">TTHH</text><rect x="92" y="104" width="74" height="25" rx="4" stroke-opacity="0.4"/><text x="129" y="121" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">TTHT</text><rect x="174" y="104" width="74" height="25" rx="4" stroke-opacity="0.4"/><text x="211" y="121" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">TTTH</text><rect x="256" y="104" width="74" height="25" rx="4" stroke-opacity="0.4"/><text x="293" y="121" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">TTTT</text></svg>
<figcaption>Gold: Asha wins, 11 rows of 16.</figcaption>
</figure>

$$6+4+1=11$$

So Asha has the chance 11/16 and gets

$$\frac{11}{16}\cdot64=\boxed{44\text{ sweets}}$$

and Bano gets 20.

**What it shows.** Two wrong ideas were common. “Share 4 : 3, by the points so far” looks back. “Share 3 : 2, by the points missing” guesses. Only counting the **futures** is fair. It was Fermat's trick to play on in thought even when the game was already decided: that makes all rows equally likely.

</details>

## Famous problem: Two bets on a six

A French gentleman of the 17th century, the Chevalier de Méré, compared two bets:

- **Bet 1:** at least one six in 4 throws of one die.
- **Bet 2:** at least one double six in 24 throws of two dice.

A double six is 6 times rarer than a six, and 24 is 6 times 4. So, by an old rule of players, both bets should be equally good.

<figure class="fig">
<svg viewBox="0 0 340 74" role="img" aria-label="Bar of 1296 results of four throws: 625 without a six, 671 with at least one six" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="16" y="17" font-size="12" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">four throws, 6 · 6 · 6 · 6 = 1296 results</text><rect x="16" y="24" width="148.5" height="30" stroke-opacity="0.4"/><text x="90.3" y="43" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">no six: 625</text><rect x="164.5" y="24" width="159.5" height="30" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="244.3" y="43" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">at least one: 671</text></svg>
<figcaption>Bet 1: all rows of four throws.</figcaption>
</figure>

**Try on paper:** (1) Find the chance of bet 1. (2) Find the chance of bet 2 as a formula, then with a calculator. (3) From how many throws of two dice is the second bet good?

<details><summary>Our worked solution</summary>

**(1)** Rows in all 6⁴ = 1296, without a six 5⁴ = 625:

$$1-\frac{625}{1296}=\frac{671}{1296}\approx0.518$$

**(2)** One throw of two dice has 36 results, 35 of them no double six:

$$1-\left(\frac{35}{36}\right)^{24}\approx0.491$$

Bet 1 is a little better than even, bet 2 a little worse.

**(3)** For 25 throws the chance is 1 − (35/36)²⁵ ≈ 0.506. So from $\boxed{25}$ throws on.

**What it shows.** Chances of “at least one” do not grow in proportion. With 6 throws of a die the rule would even promise certainty. Go through **none**: there you multiply, and the truth comes out.

*The story is often told as if he noticed the difference from his losses. To feel a gap of less than 1 in 100 he would have needed thousands of games. More likely he calculated it.*

</details>

## Famous problem: Three doors

A prize lies behind one of three doors, by chance. You choose door 1. The host **knows** where the prize is. He always opens another door that is empty, and asks: “Do you want to change to the last closed door?”

**Try on paper:** Two doors are closed. Is it ½ and ½? List the three places of the prize and write beside each what changing does.

<details><summary>Our worked solution</summary>

The three places are equally likely. You always hold door 1:

<figure class="fig">
<svg viewBox="0 0 340 148" role="img" aria-label="Three equally likely places for the prize, and what switching does in each" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="14" y="10" width="38" height="32" rx="3" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="33" y="30" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">prize</text><rect x="58" y="10" width="38" height="32" rx="3" stroke-opacity="0.4"/><text x="77" y="30" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">empty</text><rect x="102" y="10" width="38" height="32" rx="3" stroke-opacity="0.4"/><text x="121" y="30" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">empty</text><text x="156" y="23" font-size="12" text-anchor="start" fill="currentColor" stroke="none">you hold door 1</text><text x="156" y="38" font-size="12" text-anchor="start" fill="currentColor" stroke="none">switch: you lose</text><rect x="14" y="56" width="38" height="32" rx="3" stroke-opacity="0.4"/><text x="33" y="76" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">empty</text><rect x="58" y="56" width="38" height="32" rx="3" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="77" y="76" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">prize</text><rect x="102" y="56" width="38" height="32" rx="3" stroke-opacity="0.4"/><text x="121" y="76" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">empty</text><text x="156" y="69" font-size="12" text-anchor="start" fill="currentColor" stroke="none">you hold door 1</text><text x="156" y="84" font-size="12" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">switch: you win</text><rect x="14" y="102" width="38" height="32" rx="3" stroke-opacity="0.4"/><text x="33" y="122" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">empty</text><rect x="58" y="102" width="38" height="32" rx="3" stroke-opacity="0.4"/><text x="77" y="122" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">empty</text><rect x="102" y="102" width="38" height="32" rx="3" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="121" y="122" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">prize</text><text x="156" y="115" font-size="12" text-anchor="start" fill="currentColor" stroke="none">you hold door 1</text><text x="156" y="130" font-size="12" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">switch: you win</text></svg>
<figcaption>Gold: the prize. Three cases, 1/3 each.</figcaption>
</figure>

- Prize behind 1: the host opens 2 or 3. Changing loses.
- Prize behind 2: he **must** open 3. Changing wins.
- Prize behind 3: he **must** open 2. Changing wins.

$$P(\text{win by changing})=\boxed{\frac23}$$

**What it shows.** Two outcomes do not have to weigh ½ each. Your first door keeps its 1/3, so the other closed door carries the remaining 2/3. Not convinced? Think of 100 doors: you choose one, the host opens 98 empty ones. Would you keep yours? Or play 30 rounds at home with three cups and a coin.

The rule of the host matters. If he opened a door without knowing, and it only happened to be empty, both doors would be equally good.

</details>
