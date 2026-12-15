## Derivation sheet: the ratio test for a pair of equations

*About 12 lines · 8 minutes · explains the rule school papers use most in this chapter (1–3 marks each time).*

**To prove:** for the pair $a_1x+b_1y+c_1=0$ and $a_2x+b_2y+c_2=0$, there is exactly one solution when $\dfrac{a_1}{a_2}\ne\dfrac{b_1}{b_2}$; when $\dfrac{a_1}{a_2}=\dfrac{b_1}{b_2}$ there are infinitely many solutions if $\dfrac{c_1}{c_2}$ is the same ratio, and none if it is not (with $a_2$, $b_2$, $c_2$ not zero).

<figure class="fig">
<svg viewBox="0 0 336 132" role="img" aria-label="Three graphs: two lines crossing at one point, two parallel lines, and two lines lying on top of each other" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M6,92 H102 M20,106 V12" stroke-width="1"/><path d="M24,96 L98,22" class="u" stroke-width="2"/><path d="M24,26 L98,84" stroke="#E0B400" stroke-width="2"/><circle cx="63" cy="57" r="3" fill="currentColor" stroke="none"/><path d="M116,92 H212 M130,106 V12" stroke-width="1"/><path d="M134,82 L208,26" class="u" stroke-width="2"/><path d="M146,96 L212,46" stroke="#E0B400" stroke-width="2"/><path d="M226,92 H322 M240,106 V12" stroke-width="1"/><path d="M244,88 L318,22" class="u" stroke-width="5" stroke-opacity="0.45"/><path d="M244,88 L318,22" stroke="#E0B400" stroke-width="1.6" stroke-dasharray="6 4"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="54" y="122" font-size="10" text-anchor="middle">intersect: one solution</text><text x="164" y="122" font-size="10" text-anchor="middle">parallel: none</text><text x="274" y="122" font-size="10" text-anchor="middle">coincide: infinitely many</text></g></svg>
<figcaption>The three cases: one crossing point, parallel lines, the same line twice.</figcaption>
</figure>

1. **Eliminate y.** Multiply the first equation by $b_2$ and the second by $b_1$:
$$a_1b_2x+b_1b_2y+c_1b_2=0$$
$$a_2b_1x+b_1b_2y+c_2b_1=0$$
2. **Subtract.** The $y$ terms cancel:
$$(a_1b_2-a_2b_1)\,x=b_1c_2-b_2c_1$$
3. **Case 1: $a_1b_2\ne a_2b_1$**, which is the same as $\dfrac{a_1}{a_2}\ne\dfrac{b_1}{b_2}$. Then we can divide, $x$ has exactly one value, and either equation gives one $y$. **One solution: the lines intersect.**
4. **Case 2: $\dfrac{a_1}{a_2}=\dfrac{b_1}{b_2}=k$.** Then $a_1=ka_2$ and $b_1=kb_2$: the first equation reads $k(a_2x+b_2y)+c_1=0$.
5. **If also $c_1=kc_2$,** the first equation is $k$ times the second. Same solutions, same line: **infinitely many solutions (coincident lines).**
6. **If $c_1\ne kc_2$,** any common solution would make $a_2x+b_2y=-c_2$ and $k(a_2x+b_2y)=-c_1$, so $-kc_2=-c_1$, which is false. **No solution: parallel lines.**

**Result:**
- $\tfrac{a_1}{a_2}\ne\tfrac{b_1}{b_2}$: one solution;
- $\tfrac{a_1}{a_2}=\tfrac{b_1}{b_2}=\tfrac{c_1}{c_2}$: infinitely many;
- $\tfrac{a_1}{a_2}=\tfrac{b_1}{b_2}\ne\tfrac{c_1}{c_2}$: none.

**Marks examiners look for:** the elimination step written out; the condition $a_1b_2\ne a_2b_1$ linked to the ratios; both sub-cases of equal ratios, each with its picture (coincident, parallel).

## Famous problem: chickens and rabbits in one cage

A Chinese book of about the 4th–5th century, the *Sunzi Suanjing*, asks: a cage holds chickens and rabbits. **There are 35 heads and 94 feet. How many of each?**

**Try it on paper first:** let $c$ be the chickens and $r$ the rabbits. What do the heads tell you, and what do the feet tell you?

<details><summary>Our worked solution</summary>

**The pair.** Every animal has one head: $c+r=35$. Chickens have 2 feet and rabbits 4: $2c+4r=94$.

**Elimination.** Double the first: $2c+2r=70$. Subtract from the second: $2r=24$, so $r=12$ and $c=23$.

**Check:** $23+12=35$ heads; $46+48=94$ feet. ✓

**The old trick.** Ask every animal to lift two feet. $94-70=24$ feet are still on the ground, and only rabbits have any left, two each: $24\div2=12$ rabbits. This is elimination told as a story: "lift two feet" is "subtract twice the heads equation".

**What it teaches:** a good subtraction can make one unknown vanish, whether you write it as algebra or act it out.
</details>

## Famous problem: Mahāvīra's swapped prices

Mahāvīrāchārya's *Gaṇitasārasaṅgraha* (about 850 CE) has a fruit-market puzzle whose two equations use the same numbers with the coefficients swapped. Ours: **7 apples and 4 mangoes cost ₹69; 4 apples and 7 mangoes cost ₹63. Find each price, quickly.**

**Try it on paper first:** do not multiply anything. What happens if you add the two equations? If you subtract them?

<details><summary>Our worked solution</summary>

**The pair.** $7x+4y=69$ and $4x+7y=63$.

**Add:** $11x+11y=132$, so $x+y=12$.

**Subtract:** $3x-3y=6$, so $x-y=2$.

**Now it is a sum-and-difference puzzle:** $2x=14$, $x=7$ and $y=5$. An apple costs ₹7 and a mango ₹5.

**Check:** $49+20=69$ ✓ and $28+35=63$ ✓.

**What it teaches:** look at the shape of a pair before choosing a method. When the coefficients are swapped, adding and subtracting give $x+y$ and $x-y$ at once.
</details>
