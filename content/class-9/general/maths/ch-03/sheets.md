## Derivation sheet: √2 is irrational

*About 10 lines · 6 minutes · the proof by contradiction every Class 9 and 10 paper can ask.*

**To prove:** the length of the diagonal of a square of side 1, $\sqrt2$, cannot be written as $\tfrac pq$ with integers $p$, $q$ and $q\neq0$.

<figure class="fig">
<svg viewBox="0 0 240 170" role="img" aria-label="A unit square with its diagonal of length root 2 highlighted" fill="none" stroke="currentColor" stroke-width="1.5">
<rect x="60" y="30" width="110" height="110" class="u" stroke-width="2"/>
<path d="M60,140 L170,30" stroke="#E0B400" stroke-width="2.5"/>
<path d="M60,128 H72 V140" stroke-width="1"/>
<g fill="currentColor" stroke="none" font-size="12" text-anchor="middle">
<text x="115" y="158">1</text><text x="46" y="90">1</text><text x="104" y="76">√2</text><text x="120" y="20">d² = 1² + 1² = 2</text>
</g>
</svg>
<figcaption>The diagonal of a unit square has length √2.</figcaption>
</figure>

1. **Assume the opposite.** Suppose $\sqrt2=\dfrac pq$, where $p$ and $q$ are integers, $q\neq0$, and the fraction is in lowest terms ($p$ and $q$ co-prime).
2. **Square both sides** and multiply by $q^2$:
$$2q^2=p^2$$
3. **So $p$ is even.** $p^2$ is 2 times an integer, so it is even; an odd number has an odd square, so $p$ itself is even. Write $p=2k$.
4. **Substitute:**
$$2q^2=4k^2$$
$$q^2=2k^2$$
5. **So $q$ is even** too, by the same reason as in step 3.
6. **Contradiction.** $p$ and $q$ are both even, so 2 is a common factor. But we chose $\tfrac pq$ in lowest terms.
7. **Conclusion.** The assumption was false:
$$\boxed{\sqrt2\text{ is irrational}}$$

**Marks examiners look for:** "lowest terms" or "co-prime" stated at the start; $2q^2=p^2$; the reason $p$ is even (not just the claim); $p=2k$ substituted; $q$ even; the contradiction named; the conclusion written. For $\sqrt3$ replace "even" by "a multiple of 3" throughout.

## Famous problem: Āryabhaṭa's rule for the circle

In the *Āryabhaṭīya* (499 CE) Āryabhaṭa gives a rule in one verse. In our words: *add 4 to 100, multiply by 8, then add 62 000. That is close to the circumference of a circle whose diameter is 20 000.* He calls the value *āsanna*, "approaching". **What value of π does the rule give, and how good is it?**

**Try it on paper first:** work out the circumference the rule gives, divide by the diameter, and compare with $\pi=3.14159265\ldots$ How far off would the rule be for a circular track 100 m across?

<details><summary>Our worked solution</summary>

**The rule.**
$$(100+4)\times8+62000=62832$$

**The ratio.**
$$\pi\approx\dfrac{62832}{20000}=\boxed{3.1416}$$

**How good?** The true circumference for diameter 20 000 is $20000\pi=62831.853\ldots$ The rule is too big by about 0.147, about 2 parts in a million. For a track 100 m across, the rule gives $314.16$ m against $314.159\ldots$ m: an error of under a millimetre.

**Why "approaching"?** $\pi$ is irrational (Lambert, 1761), so no fraction is exactly $\pi$; Āryabhaṭa seems to have known that this was a near value, not an exact one. Mādhava (c. 1400) later found an exact form as an endless sum.
</details>

## Famous problem: Is 0.999… really 1?

Most people feel that $0.999\ldots$, with nines for ever, is "just less than 1". **Is it less than 1, or equal to it?**

**Try it on paper first:** what is $\tfrac13$ as a decimal? Multiply both sides of that by 3.

<details><summary>Our worked solution</summary>

**Way 1, by algebra.** Let $x=0.999\ldots$
$$10x=9.999\ldots$$
$$10x-x=9$$
$$9x=9,\ \boxed{x=1}$$

**Way 2, by thirds.** $\tfrac13=0.333\ldots$, so $3\times\tfrac13=0.999\ldots$, but $3\times\tfrac13=1$.

**Way 3, by the gap.** If $0.999\ldots$ were less than 1, the gap $1-0.999\ldots$ would be a positive number. It is smaller than 0.1, than 0.01, than 0.001, smaller than every positive number you can write, so it is 0.

**What it teaches:** one real number can have two decimal names. Every terminating decimal has a twin ending in nines: $2.47=2.46999\ldots$
</details>
