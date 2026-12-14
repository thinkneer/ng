## Derivation sheet: a weighted mean lies between the values, and the see-saw rule

*About 10 lines · 6 minutes · the two facts behind every mixture answer.*

**To prove:** for two values $x_1<x_2$ with positive weights $w_1, w_2$, the weighted mean $\bar{x}$ lies between $x_1$ and $x_2$, and $w_1(\bar{x}-x_1)=w_2(x_2-\bar{x})$.

<figure class="fig">
<svg viewBox="0 0 320 120" role="img" aria-label="A beam with weight w1 at x1 and weight w2 at x2, balanced at the mean x bar" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M30,70 H290" stroke-width="3"/><rect x="40" y="36" width="30" height="30" class="u"/><rect x="262" y="50" width="20" height="16" class="u"/><path d="M127,72 L115,96 H139 Z" fill="#E0B400" stroke="none"/><path d="M55,84 H127 M127,84 H272" stroke-width="1" stroke-dasharray="3 3"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="55" y="28">w₁ at x₁</text><text x="272" y="42">w₂ at x₂</text><text x="127" y="112">x̄</text><text x="91" y="100">x̄ − x₁</text><text x="200" y="100">x₂ − x̄</text></g></svg>
<figcaption>The weighted mean is the balance point of the beam.</figcaption>
</figure>

1. **Definition.** $\bar{x}=\dfrac{w_1x_1+w_2x_2}{w_1+w_2}$.
2. **Above $x_1$.** $\bar{x}-x_1=\dfrac{w_1x_1+w_2x_2-(w_1+w_2)x_1}{w_1+w_2}=\dfrac{w_2(x_2-x_1)}{w_1+w_2}>0$.
3. **Below $x_2$.** In the same way, $x_2-\bar{x}=\dfrac{w_1(x_2-x_1)}{w_1+w_2}>0$.
4. **See-saw rule.** Multiply step 2 by $w_1$ and step 3 by $w_2$: both give $\dfrac{w_1w_2(x_2-x_1)}{w_1+w_2}$, so
$$\boxed{w_1(\bar{x}-x_1)=w_2(x_2-\bar{x})}$$
5. **Reading it.** The bigger weight sits nearer the mean. Equal weights put $\bar{x}$ exactly midway.

**Use it:** buffalo milk at 7% and cow milk at 3% mixed to 4.5%: $w_1(4.5-3)=w_2(7-4.5)$, so cow : buffalo $=2.5:1.5=5:3$.

**Marks examiners look for:** the definition of $\bar{x}$; the two differences each written with $x_2-x_1$; positive weights making both positive; the boxed see-saw rule.

## Famous problem: Better in every group, worse overall

In 1986 doctors in London compared two ways of removing kidney stones. Open surgery succeeded in 81 of 87 patients with small stones and 192 of 263 with large stones. A newer keyhole method succeeded in 234 of 270 with small stones and 55 of 80 with large stones. Which method did better? Work out every success rate on paper before you open the solution.

<details><summary>Our worked solution</summary>

| Stones | Open surgery | Keyhole |
|---|---|---|
| Small | 81/87 ≈ 93% | 234/270 ≈ 87% |
| Large | 192/263 ≈ 73% | 55/80 ≈ 69% |
| All | 273/350 ≈ 78% | 289/350 ≈ 83% |

Open surgery wins for small stones **and** for large stones, yet the keyhole method wins overall. How?

Each overall rate is a **weighted mean** of the small-stone and large-stone rates, weighted by how many patients of each kind it treated. Large stones are harder for both methods. Open surgery was given mostly large stones (263 of 350), so its overall rate is pulled towards its large-stone rate, 73%. The keyhole method was given mostly small stones (270 of 350), so its rate is pulled towards 87%.

So the fair comparison is group by group: open surgery did better. The overall numbers mix up the method with the kind of patient. This is **Simpson's paradox**, named after Edward Simpson, who described it in 1951.

</details>

## Famous problem: Move one person, raise both averages

Group X has scores 50, 60, 70, 80; group Y has scores 10, 20, 30. Can you move **one** person from X to Y so that **both** group averages go up? Try it on paper before you open the solution.

<details><summary>Our worked solution</summary>

Before: X averages $\tfrac{260}{4}=65$ and Y averages $\tfrac{60}{3}=20$.

Move the person with 60. X becomes 50, 70, 80 with average $\tfrac{200}{3}\approx66.7$ (up). Y becomes 10, 20, 30, 60 with average $\tfrac{120}{4}=30$ (up).

Why it works: removing a value **below** a group's average raises that average; adding a value **above** a group's average raises that one. 60 is below 65 and above 20, so it does both. Any value between the two averages works; 50 or 70 would not do both.

The trick has a name, the *Will Rogers phenomenon*, after an American comedian's joke about people moving between two states. It matters in medicine: when better scans move borderline patients from a "mild" group to a "severe" group, the average outcomes of **both** groups can improve while no single patient is any better.

</details>
