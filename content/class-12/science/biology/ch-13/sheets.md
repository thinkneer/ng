# Ch 13 · Biodiversity and Conservation — sheets

## Derivation sheet: From the curve to the line, and to the loss

*About 9 lines · 7 minutes.*

**To prove:** $S=CA^Z$ is a straight line on log scales, and a region that loses a fraction $f$ of its area keeps only $(1-f)^Z$ of its species.

<figure class="fig" id="sheet-line">
<svg viewBox="0 0 350 152" role="img" aria-label="Species–area curve, a rectangular hyperbola, and its straight line on log–log axes" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M34,10V130H160M210,10V130H336" stroke-width="1.3"/><path d="M34,130C40,66 66,40 158,30" class="u" stroke-width="2.4"/><path d="M210,108L330,34" class="u" stroke-width="2.4"/><path d="M258,78.4H298V53.7" stroke-width="0.9" stroke-dasharray="3 2"/><g fill="currentColor" stroke="none" font-size="11"><text x="97" y="146" text-anchor="middle">area, A</text><text x="273" y="146" text-anchor="middle">log A</text><text x="6" y="12">S</text><text x="172" y="14">log S</text><text x="112" y="82" text-anchor="middle">levels off</text><text x="302" y="72" font-weight="bold">slope Z</text><text x="214" y="124" font-weight="bold">log C</text></g>
</svg>
<figcaption>One relation, two pictures.</figcaption>
</figure>

1. Start from the curve and take logs to base 10 of both sides:

$$\log S=\log\left(CA^Z\right)$$

2. The log of a product is a sum, and a power comes down in front:

$$\boxed{\log S=\log C+Z\log A}$$

3. Compare with $y=c+mx$. So $y=\log S$, $x=\log A$, slope $=Z$, intercept $=\log C$.

4. Now let the area fall from $A$ to $A(1-f)$. Write the relation twice and divide; $C$ cancels:

$$\frac{S_2}{S_1}=\left(\frac{A(1-f)}{A}\right)^Z$$

$$\boxed{\frac{S_2}{S_1}=(1-f)^Z}$$

**Check:** if $f=0$, all species stay. If $f=0.9$ and $Z=0.15$, then $0.1^{0.15}=0.71$: **29% of the species go** with 90% of the area.

**Look again:** the first half of the forest costs $1-0.5^{0.15}=10\%$ of the species. The next 40% costs another 19%. The last pieces are worth the most.

**Marks examiners look for:** the equation with every symbol named, labelled axes on both graphs, and the usual range of Z.

## Famous problem: Three crore species from one tree

In the 1970s Terry Erwin spread sheets under 19 trees of one kind in Panama, sent an insect-killing fog into the leaves and collected what fell. There were about 1,200 kinds of beetle. He judged that 163 of them lived on this kind of tree and no other.

The tropics have about 50,000 kinds of tree. Beetles are about 40% of all arthropods (insects, spiders and their relatives). Suppose the forest floor holds half as many kinds as the leaves. How many kinds of arthropod does that make? Then find the weakest step.

<details><summary>Our worked solution</summary>

<figure class="fig" id="sheet-erwin">
<svg viewBox="0 0 372 158" role="img" aria-label="Erwin’s four steps from 163 beetles to three crore species" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="8" y="8" width="150" height="26" fill="#E0B400" fill-opacity="0.8" rx="6" stroke-width="1.1"/><g fill="currentColor" stroke="none" font-size="11"><text x="83" y="25" text-anchor="middle" font-weight="bold">163</text><text x="168" y="25">beetles found on one kind of tree only</text></g><path d="M83,35L83,45M85.2,40.5L83,45L80.8,40.5" stroke-width="1.1"/><rect x="8" y="46" width="150" height="26" class="uf" fill-opacity="0.32" rx="6" stroke-width="1.1"/><g fill="currentColor" stroke="none" font-size="11"><text x="83" y="63" text-anchor="middle" font-weight="bold">× 50,000 = 81.5 lakh</text><text x="168" y="63">kinds of tropical tree</text></g><path d="M83,73L83,83M85.2,78.5L83,83L80.8,78.5" stroke-width="1.1"/><rect x="8" y="84" width="150" height="26" class="uf" fill-opacity="0.32" rx="6" stroke-width="1.1"/><g fill="currentColor" stroke="none" font-size="11"><text x="83" y="101" text-anchor="middle" font-weight="bold">÷ 0.40 ≈ 2 crore</text><text x="168" y="101">beetles are 40% of arthropods</text></g><path d="M83,111L83,121M85.2,116.5L83,121L80.8,116.5" stroke-width="1.1"/><rect x="8" y="122" width="150" height="26" class="uf" fill-opacity="0.32" rx="6" stroke-width="1.1"/><g fill="currentColor" stroke="none" font-size="11"><text x="83" y="139" text-anchor="middle" font-weight="bold">× 1.5 ≈ 3 crore</text><text x="168" y="139">add those on the forest floor</text></g>
</svg>
<figcaption>One count and four guesses.</figcaption>
</figure>

**Beetles tied to one kind of tree:** $163\times50{,}000=81{,}50{,}000$.

**All arthropods in the leaves:** $81{,}50{,}000\div0.40\approx2{,}04{,}00{,}000$.

**With the forest floor:** $\times1.5\approx$ **3 crore, or 30 million species.**

This is where the *extreme estimates of 20 to 50 million* in your textbook come from.

**The weakest step** is 163. It is about 14% of the beetles found. Later work showed that many beetles share related trees. Suppose only 4% are tied to one tree: that is 48 beetles, and the answer falls to

$$\frac{48\times50000}{0.40}\times1.5=90\text{ lakh}$$

or 9 million, close to **Robert May's 7 million**.

**Remember:** when you extrapolate, an error in the first number is multiplied all the way to the last.

</details>

## Famous problem: Which two parks?

There is money for two parks. Ten species need a home.

<figure class="fig" id="sheet-parks">
<svg viewBox="0 0 340 136" role="img" aria-label="Ten species in three parks: A holds 1 to 6, B holds 1, 2, 3, 7, 8, C holds 4, 5, 6, 9, 10" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<g fill="currentColor" stroke="none" font-size="11"><text x="14" y="35" font-weight="bold">Park A</text></g><circle cx="100" cy="30" r="8" class="uf" fill-opacity="0.32" stroke-width="1"/><circle cx="124" cy="30" r="8" class="uf" fill-opacity="0.32" stroke-width="1"/><circle cx="148" cy="30" r="8" class="uf" fill-opacity="0.32" stroke-width="1"/><circle cx="172" cy="30" r="8" class="uf" fill-opacity="0.32" stroke-width="1"/><circle cx="196" cy="30" r="8" class="uf" fill-opacity="0.32" stroke-width="1"/><circle cx="220" cy="30" r="8" class="uf" fill-opacity="0.32" stroke-width="1"/><circle cx="244" cy="30" r="8" fill="none" stroke-opacity="0.35" stroke-width="1"/><circle cx="268" cy="30" r="8" fill="none" stroke-opacity="0.35" stroke-width="1"/><circle cx="292" cy="30" r="8" fill="none" stroke-opacity="0.35" stroke-width="1"/><circle cx="316" cy="30" r="8" fill="none" stroke-opacity="0.35" stroke-width="1"/><g fill="currentColor" stroke="none" font-size="11"><text x="14" y="69" font-weight="bold">Park B</text></g><circle cx="100" cy="64" r="8" class="uf" fill-opacity="0.32" stroke-width="1"/><circle cx="124" cy="64" r="8" class="uf" fill-opacity="0.32" stroke-width="1"/><circle cx="148" cy="64" r="8" class="uf" fill-opacity="0.32" stroke-width="1"/><circle cx="172" cy="64" r="8" fill="none" stroke-opacity="0.35" stroke-width="1"/><circle cx="196" cy="64" r="8" fill="none" stroke-opacity="0.35" stroke-width="1"/><circle cx="220" cy="64" r="8" fill="none" stroke-opacity="0.35" stroke-width="1"/><circle cx="244" cy="64" r="8" class="uf" fill-opacity="0.32" stroke-width="1"/><circle cx="268" cy="64" r="8" class="uf" fill-opacity="0.32" stroke-width="1"/><circle cx="292" cy="64" r="8" fill="none" stroke-opacity="0.35" stroke-width="1"/><circle cx="316" cy="64" r="8" fill="none" stroke-opacity="0.35" stroke-width="1"/><g fill="currentColor" stroke="none" font-size="11"><text x="14" y="103" font-weight="bold">Park C</text></g><circle cx="100" cy="98" r="8" fill="none" stroke-opacity="0.35" stroke-width="1"/><circle cx="124" cy="98" r="8" fill="none" stroke-opacity="0.35" stroke-width="1"/><circle cx="148" cy="98" r="8" fill="none" stroke-opacity="0.35" stroke-width="1"/><circle cx="172" cy="98" r="8" class="uf" fill-opacity="0.32" stroke-width="1"/><circle cx="196" cy="98" r="8" class="uf" fill-opacity="0.32" stroke-width="1"/><circle cx="220" cy="98" r="8" class="uf" fill-opacity="0.32" stroke-width="1"/><circle cx="244" cy="98" r="8" fill="none" stroke-opacity="0.35" stroke-width="1"/><circle cx="268" cy="98" r="8" fill="none" stroke-opacity="0.35" stroke-width="1"/><circle cx="292" cy="98" r="8" class="uf" fill-opacity="0.32" stroke-width="1"/><circle cx="316" cy="98" r="8" class="uf" fill-opacity="0.32" stroke-width="1"/><g fill="currentColor" stroke="none" font-size="11"><text x="100" y="12" text-anchor="middle">1</text><text x="124" y="12" text-anchor="middle">2</text><text x="148" y="12" text-anchor="middle">3</text><text x="172" y="12" text-anchor="middle">4</text><text x="196" y="12" text-anchor="middle">5</text><text x="220" y="12" text-anchor="middle">6</text><text x="244" y="12" text-anchor="middle">7</text><text x="268" y="12" text-anchor="middle">8</text><text x="292" y="12" text-anchor="middle">9</text><text x="316" y="12" text-anchor="middle">10</text><text x="14" y="130">filled = that species lives there</text></g>
</svg>
<figcaption>Which species live in which park.</figcaption>
</figure>

Park A has the most species, so it seems the natural first choice. Which two parks should you buy? Try every pair on paper.

<details><summary>Our worked solution</summary>

| Pair | Species saved |
|---|---|
| A and B | 1 to 8: **8** |
| A and C | 1 to 6, 9, 10: **8** |
| B and C | 1 to 10: **all 10** |

The best pair **leaves out the richest park**. Everything in A is also found in B or in C, so A adds nothing that the other two cannot give.

**The rule:** do not ask how many species a place has. Ask how many it **adds** to those already safe. This is why conservationists look for endemic species, and it is the chapter's question once more: could we find them anywhere else?

**Going further:** with 100 possible parks and money for 10, there are more than 17 lakh crore ways to choose. Planners use computers for it, and the rule stays the same.

</details>

## Famous problem: How much faster than normal?

Species have always died out. To say that the loss is *faster now*, we need a normal rate. From fossils, a common estimate is **1 extinction a year for every million species**.

About 5,500 kinds of mammal are known, and about 80 have been lost in the last 500 years. How many losses would be normal? How many times faster is it now? Some newer studies put the normal rate ten times lower. What does that change?

<details><summary>Our worked solution</summary>

**Species-years watched:** $5500\times500=27{,}50{,}000$, that is, 2.75 million.

**Normal loss:** $2.75\times1\approx$ **3 species** in 500 years.

**Actual loss:** about 80.

$$\frac{80}{2.75}\approx\boxed{29\text{ times}}$$

**With the lower normal rate** (0.1 for each million species in a year) we expect only 0.275, so

$$\frac{80}{0.275}\approx\boxed{290\text{ times}}$$

**What this teaches:** the answer depends on the normal rate, which is hard to read from fossils. We also count only the losses somebody noticed, and most came in the last 100 years, so the present rate is higher than this average. That is why the textbook gives a wide range, **100 to 1,000 times**, and not one number.

</details>
