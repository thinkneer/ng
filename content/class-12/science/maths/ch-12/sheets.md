# Ch 12 · Linear Programming — sheets

## Derivation sheet: Why a corner is enough

*About 12 lines · 7 minutes · one figure. The book leaves this proof out; it needs only the idea of a segment.*

**To prove:** if the feasible region is a bounded polygon, no point of it gives $Z=ax+by$ a larger value than the best corner.

<figure class="fig">
<svg viewBox="0 0 320 170" role="img" aria-label="A point X inside a polygon on a chord from P to Q; Q lies on the edge between corners C1 and C2" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M50,140L40,60L130,20L250,50L230,142Z" class="uf" fill-opacity="0.18" stroke="none"/><path d="M50,140L40,60L130,20L250,50L230,142Z" class="u" stroke-width="2.2"/><path d="M44,92L190,35" stroke="#E0B400" stroke-width="3"/><circle cx="44" cy="92" r="3.6" fill="currentColor" stroke="none"/><circle cx="190" cy="35" r="3.6" fill="currentColor" stroke="none"/><circle cx="110" cy="66.2" r="3.6" fill="currentColor" stroke="none"/><text x="28" y="96" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">P</text><text x="196" y="26" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">Q</text><text x="114" y="84" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">X</text><text x="128" y="13" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">C₁</text><text x="266" y="52" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">C₂</text></svg>
<figcaption>X is any point inside. The gold segment through X ends on the boundary at P and Q.</figcaption>
</figure>

1. **On a segment.** Any point of the segment from $P$ to $Q$ is $(1-t)P+tQ$ with $0\le t\le1$. Because $Z$ is linear,
$$Z=(1-t)Z_P+tZ_Q$$
2. This is a weighted average of $Z_P$ and $Z_Q$. An average is never more than the larger of the two:
$$Z\le\max(Z_P,Z_Q)$$
3. **From inside to the boundary.** Let $X$ be any point of the region. Draw any line through $X$. The region is bounded and convex, so the line leaves it at two boundary points $P$ and $Q$. By line 2, one of them has $Z\ge Z_X$.
4. **From the boundary to a corner.** That point, say $Q$, lies on an edge $C_1C_2$. Use line 2 again on this edge:
$$Z_Q\le\max(Z_{C_1},Z_{C_2})$$
5. So for *every* point $X$ there is a corner that is at least as good:
$$\boxed{Z_X\le\text{largest corner value}}$$
6. Replace "larger" by "smaller" throughout, and the same proof settles the minimum.

**Marks examiners look for:** nothing here is asked in the board paper; the part they do ask is line 1 for two equal ends: a tie fills the whole edge.

**What to notice:** the word *bounded* is used once, in line 3. In an unbounded region the line through $X$ may never come out again, and that is exactly where the extra half-plane check comes from.

## Famous problem: What is one more kilogram of clay worth?

*The potter of this chapter has 24 kg of clay and 16 shelf places. Plates: 2 kg, 2 places, ₹40. Jugs: 3 kg, 1 place, ₹30. The best day is 6 plates and 4 jugs, ₹360. A neighbour offers a few extra kilograms of clay for ₹8 a kilogram. Should the potter buy? And what would be a fair price for one more place on the shelf?*

<figure class="fig">
<svg viewBox="0 0 320 196" role="img" aria-label="The potter region; the clay line moves from 24 to 27 kilograms and the corner slides up the shelf line" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M34,170L196.5,170L155.8,110L34,50Z" class="uf" fill-opacity="0.2" stroke="none"/><path d="M28,170H306M34,176V12" stroke-width="1.2"/><path d="M313,170l-9,4v-8z M34,5l-4,9h8z" fill="currentColor" stroke="none"/><text x="310" y="186" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">x</text><text x="21" y="14" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">y</text><path d="M115.2,170v4" stroke-width="1"/><text x="115.2" y="186" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">4</text><path d="M196.5,170v4" stroke-width="1"/><text x="196.5" y="186" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">8</text><path d="M277.7,170v4" stroke-width="1"/><text x="277.7" y="186" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">12</text><path d="M34,110h-4" stroke-width="1"/><text x="27" y="114" text-anchor="end" font-size="11" fill="currentColor" stroke="none">4</text><path d="M34,50h-4" stroke-width="1"/><text x="27" y="54" text-anchor="end" font-size="11" fill="currentColor" stroke="none">8</text><path d="M34,50L277.7,170" class="u" stroke-width="2.2"/><path d="M94.9,20L196.5,170" class="u" stroke-width="2.2"/><path d="M34,35L298,165" stroke="#E0B400" stroke-width="2.6" stroke-dasharray="6 4"/><circle cx="155.8" cy="110" r="3.4" fill="currentColor" stroke="none"/><text x="145.8" y="126" text-anchor="end" font-size="12" fill="currentColor" stroke="none">(6, 4)</text><circle cx="140.6" cy="87.5" r="5" fill="#E0B400" stroke="none"/><text x="151.8" y="75.5" text-anchor="start" font-size="12" fill="currentColor" stroke="none">27 kg: (5.25, 5.5)</text></svg>
<figcaption>Three more kilograms move the clay line outwards. The best corner slides up along the shelf line.</figcaption>
</figure>

Try it on paper first: solve the corner again with 25 kg, then with 26 kg.

<details><summary>Our worked solution</summary>

**With $24+k$ kg of clay** the best corner is where

$$\begin{gathered}2x+3y=24+k\\[4pt]2x+y=16\end{gathered}$$

Subtract: $2y=8+k$, so $y=4+\frac k2$ and $x=6-\frac k4$. The profit is

$$\begin{aligned}Z&=40\left(6-\tfrac k4\right)+30\left(4+\tfrac k2\right)\\&=360+5k\end{aligned}$$

Every extra kilogram is worth **₹5**, so ₹8 is too dear. Do not buy.

**With $16+k$ shelf places:** $2y=8-k$, so $y=4-\frac k2$ and $x=6+\frac{3k}4$. Then $Z=360+15k$. One more place is worth **₹15**.

**Now multiply.** All the clay and all the shelf, at these inner prices:

$$24\times5+16\times15=120+240=360$$

It is the whole profit, to the rupee. A plate uses $2\times5+2\times15=40$ and a jug $3\times5+1\times15=30$: exactly what they earn.

These inner prices are called *shadow prices*. They tell any workshop, hospital or farm which limit is really holding it back. A limit that is not reached, such as "at most 11 pieces", has shadow price zero: more of it is worth nothing.

**How far does it go?** ₹5 holds only while $x=6-\frac k4\ge0$, that is up to 48 kg. After that the shelf is full of jugs and more clay is useless.

</details>

**On paper:** a plate now earns ₹50. Find both shadow prices again and check that they add up to the new profit.

## Famous problem: The cheapest healthy diet on Earth

*In 1945 the economist George Stigler asked how cheaply a man could be kept in good health for a year. He listed 77 foods and nine needs (energy, protein, iron, calcium and five vitamins). By clever guessing he reached \$39.93 a year at the prices of 1939. Two years later nine clerks with desk calculators spent 120 working days between them testing Dantzig's new method on the same table. How much money do you think they saved? And how many of the 77 foods do you expect in the best diet?*

Start with a baby version: two needs, three foods. For ₹10 you get

| Food | Iron, zinc (units) |
|---|---|
| P | 4, 1 |
| Q | 2, 2 |
| R | 1, 4 |

*You need 12 units of each. Which foods do you buy?*

<details><summary>Our worked solution</summary>

$Q$ looks made for the job: it gives both. With $Q$ alone you need ₹60.

<figure class="fig">
<svg viewBox="0 0 320 196" role="img" aria-label="Foods P (4, 1), Q (2, 2) and R (1, 4) by iron and zinc per ten rupees; the middle of P R lies beyond Q" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M28,170H306M34,176V12" stroke-width="1.2"/><path d="M313,170l-9,4v-8z M34,5l-4,9h8z" fill="currentColor" stroke="none"/><text x="310" y="186" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">iron</text><text x="21" y="14" text-anchor="middle" font-size="12" fill="currentColor" stroke="none"></text><path d="M86.8,170v4" stroke-width="1"/><text x="86.8" y="186" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">1</text><path d="M139.6,170v4" stroke-width="1"/><text x="139.6" y="186" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">2</text><path d="M245.2,170v4" stroke-width="1"/><text x="245.2" y="186" text-anchor="middle" font-size="11" fill="currentColor" stroke="none">4</text><path d="M34,140h-4" stroke-width="1"/><text x="27" y="144" text-anchor="end" font-size="11" fill="currentColor" stroke="none">1</text><path d="M34,110h-4" stroke-width="1"/><text x="27" y="114" text-anchor="end" font-size="11" fill="currentColor" stroke="none">2</text><path d="M34,50h-4" stroke-width="1"/><text x="27" y="54" text-anchor="end" font-size="11" fill="currentColor" stroke="none">4</text><path d="M245.2,140L86.8,50" class="u" stroke-width="2.4"/><path d="M34,170L166,95" stroke-width="1.2" stroke-dasharray="4 4"/><circle cx="245.2" cy="140" r="3.4" fill="currentColor" stroke="none"/><text x="253.2" y="136" text-anchor="start" font-size="12" fill="currentColor" stroke="none">P</text><circle cx="86.8" cy="50" r="3.4" fill="currentColor" stroke="none"/><text x="94.8" y="46" text-anchor="start" font-size="12" fill="currentColor" stroke="none">R</text><circle cx="139.6" cy="110" r="3.4" fill="currentColor" stroke="none"/><text x="149.6" y="118" text-anchor="start" font-size="12" fill="currentColor" stroke="none">Q</text><circle cx="166" cy="95" r="5" fill="#E0B400" stroke="none"/><text x="176" y="89" text-anchor="start" font-size="12" fill="currentColor" stroke="none">half P, half R</text><text x="41.9" y="14" text-anchor="start" font-size="12" fill="currentColor" stroke="none">zinc</text></svg>
<figcaption>Each food is a point: what ₹10 buys. Spending half on P and half on R lands in the middle of the segment PR.</figcaption>
</figure>

Spend ₹5 on $P$ and ₹5 on $R$: you get $2+\frac12=2\frac12$ units of iron and $\frac12+2=2\frac12$ of zinc. That beats $Q$ in both. For 12 units you need

$$\frac{12}{2.5}\times10=\text{₹}48$$

So $Q$, the food with everything, is never bought.

**Why so few foods?** The best plan sits at a corner. With two needs, a corner is fixed by two conditions, so at most *two* foods are bought, however long the list. With nine needs, at most *nine* of the 77 foods can be needed. Stigler's own list had just five: wheat flour, evaporated milk, cabbage, spinach and dried navy beans.

**And the saving?** The exact answer was \$39.69. All that work beat his guess by 24 cents a year.

**What the model forgot:** nobody would eat it. Taste, variety and custom were not among the constraints. A linear program answers exactly the question you wrote down, so write down the right one.

</details>

**On paper:** change $Q$ to $(3,3)$ for ₹10. Which foods are bought now? Find the exact point where the answer flips.
