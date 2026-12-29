# Ch 3 · Reproductive Health — sheets

## Derivation sheet: Why 2 per cent a year doubles a nation in 35 years

*About 8 lines · 6 minutes · 3 marks.*

**To prove:** doubling time ≈ 70 ÷ growth rate in per cent.

<figure class="fig" id="sheet-doubling">
<svg viewBox="0 2 344 120" role="img" aria-label="350 doubled again and again every 35 years" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="26" y="93" width="52" height="11" class="uf" fill-opacity="0.5" stroke="currentColor"/><rect x="108" y="82" width="52" height="22" class="uf" fill-opacity="0.5" stroke="currentColor"/><rect x="190" y="60" width="52" height="44" class="uf" fill-opacity="0.5" stroke="currentColor"/><rect x="272" y="16" width="52" height="88" class="uf" fill-opacity="0.5" stroke="currentColor"/>
<g fill="currentColor" stroke="none" font-size="12"><text x="52" y="88" text-anchor="middle" font-weight="700">350</text><text x="134" y="77" text-anchor="middle" font-weight="700">700</text><text x="216" y="55" text-anchor="middle" font-weight="700">1400</text><text x="298" y="14" text-anchor="middle" font-weight="700">2800</text><text x="52" y="118" text-anchor="middle" font-size="11">1947</text><text x="134" y="118" text-anchor="middle" font-size="11">1982</text><text x="216" y="118" text-anchor="middle" font-size="11">2017</text><text x="298" y="118" text-anchor="middle" font-size="11">2052</text></g>
</svg>
<figcaption>Millions of people, if India had gone on at exactly 2 % a year. It did not: see step 7.</figcaption>
</figure>

1. Let the number be N₀ now, growing by r per cent a year. After one year it is N₀(1 + r/100).
2. After t years:

$$N=N_0\left(1+\dfrac r{100}\right)^t$$

3. For doubling, N = 2N₀. Take logarithms:

$$t=\dfrac{\ln2}{\ln(1+r/100)}$$

4. For a small r, ln(1 + r/100) is very nearly r/100. And ln 2 = 0.693. So

$$t\approx\dfrac{69.3}r$$

$$\boxed{t\approx\dfrac{70}r\ \text{years}}$$

5. For r = 2, t ≈ 35 years. The exact value is 35.0.
6. Check with real numbers: 350 million in 1947, at 2 % for 64 years, gives 1243 million. The 2011 census counted 1210 million.
7. The model holds only while r stays the same. India's r has been falling, so the last bar will not be reached.

**Marks examiners look for:** the growth equation, N = 2N₀, the logarithm, and the unit.

## Derivation sheet: What a 7 per cent failure becomes in ten years

*About 8 lines · 6 minutes.*

**To find:** the chance of at least one pregnancy in ten years, when 7 couples in 100 conceive each year.

<figure class="fig" id="sheet-risk">
<svg viewBox="0 2 344 190" role="img" aria-label="Share of couples who have conceived against years, at 7 and at 1 in 100 a year" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path stroke-width="1.2" d="M40,20V160H330"/><path stroke-width="1" d="M36,92.0H40"/><path stroke-width="1" d="M36,24.0H40"/><path stroke-width="1" stroke-dasharray="4 4" d="M40,92.0H307.4V160"/><path class="u" stroke-width="2.6" d="M40.0,160.0L54.0,155.2L68.0,150.5L82.0,146.0L96.0,141.6L110.0,137.4L124.0,133.4L138.0,129.5L152.0,125.7L166.0,122.1L180.0,118.6L194.0,115.2L208.0,112.0L222.0,108.9L236.0,105.8L250.0,102.9L264.0,100.1L278.0,97.4L292.0,94.8L306.0,92.3L320.0,89.8"/><path stroke-width="2.6" stroke="#E0B400" d="M40.0,160.0L54.0,159.3L68.0,158.6L82.0,158.0L96.0,157.3L110.0,156.6L124.0,156.0L138.0,155.3L152.0,154.6L166.0,154.0L180.0,153.3L194.0,152.7L208.0,152.0L222.0,151.4L236.0,150.8L250.0,150.1L264.0,149.5L278.0,148.9L292.0,148.2L306.0,147.6L320.0,147.0"/>
<g fill="currentColor" stroke="none" font-size="12"><text x="32" y="96.0" text-anchor="end" font-size="11">50</text><text x="32" y="28.0" text-anchor="end" font-size="11">100</text><text x="40" y="176" text-anchor="middle" font-size="11">0</text><text x="320" y="176" text-anchor="middle" font-size="11">10 years</text><text x="200" y="72" text-anchor="middle">7 in 100 a year</text><text x="262" y="136" text-anchor="middle">1 in 100 a year</text><text x="48" y="30" font-size="11">% who have conceived</text></g>
</svg>
<figcaption>The dashed line: half have conceived after about nine and a half years.</figcaption>
</figure>

1. In one year the chance of **no** pregnancy is 0.93.
2. The years are taken as independent, so for ten years:

$$0.93^{10}=0.484$$

3. At least one pregnancy is everything else:

$$\boxed{1-0.484=0.516}$$

4. So about **52 couples in 100**, not 70. (Adding 7 ten times would count some couples twice.)
5. For CuT, with 1 in 100 a year: 1 − 0.99¹⁰ = 0.096, about 10 in 100.
6. What is hidden in step 2: some couples are careful and some are not, so the years are not truly independent. The careless conceive early, and later years look safer.

**What to keep:** multiply the chances of *nothing happening*, then subtract from one.

## Famous problem: Stop at the first boy

In an imaginary country every couple goes on having children until a boy is born, and then stops. Many people say that there will soon be far more boys than girls. Others say girls will be more, since some families have four or five of them before a boy. Boy or girl is equally likely at each birth, and nobody uses a sex test. Who is right?

Write your answer, with a reason, before you look.

<figure class="fig" id="sheet-first-boy">
<svg viewBox="0 78 344 110" role="img" aria-label="Sixteen families, each stopping at the first boy" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<circle cx="20.0" cy="150" r="5" fill="none" stroke="currentColor" stroke-width="1.2"/><circle cx="40.2" cy="150" r="5" fill="none" stroke="currentColor" stroke-width="1.2"/><circle cx="60.4" cy="150" r="5" fill="none" stroke="currentColor" stroke-width="1.2"/><circle cx="80.6" cy="150" r="5" fill="none" stroke="currentColor" stroke-width="1.2"/><circle cx="100.8" cy="150" r="5" fill="none" stroke="currentColor" stroke-width="1.2"/><circle cx="121.0" cy="150" r="5" fill="none" stroke="currentColor" stroke-width="1.2"/><circle cx="141.2" cy="150" r="5" fill="none" stroke="currentColor" stroke-width="1.2"/><circle cx="161.4" cy="150" r="5" fill="none" stroke="currentColor" stroke-width="1.2"/><circle cx="181.6" cy="150" r="5" fill="#E0B400" stroke="currentColor" stroke-width="1.2"/><circle cx="181.6" cy="134" r="5" fill="none" stroke="currentColor" stroke-width="1.2"/><circle cx="201.79999999999998" cy="150" r="5" fill="#E0B400" stroke="currentColor" stroke-width="1.2"/><circle cx="201.79999999999998" cy="134" r="5" fill="none" stroke="currentColor" stroke-width="1.2"/><circle cx="222.0" cy="150" r="5" fill="#E0B400" stroke="currentColor" stroke-width="1.2"/><circle cx="222.0" cy="134" r="5" fill="none" stroke="currentColor" stroke-width="1.2"/><circle cx="242.2" cy="150" r="5" fill="#E0B400" stroke="currentColor" stroke-width="1.2"/><circle cx="242.2" cy="134" r="5" fill="none" stroke="currentColor" stroke-width="1.2"/><circle cx="262.4" cy="150" r="5" fill="#E0B400" stroke="currentColor" stroke-width="1.2"/><circle cx="262.4" cy="134" r="5" fill="#E0B400" stroke="currentColor" stroke-width="1.2"/><circle cx="262.4" cy="118" r="5" fill="none" stroke="currentColor" stroke-width="1.2"/><circle cx="282.59999999999997" cy="150" r="5" fill="#E0B400" stroke="currentColor" stroke-width="1.2"/><circle cx="282.59999999999997" cy="134" r="5" fill="#E0B400" stroke="currentColor" stroke-width="1.2"/><circle cx="282.59999999999997" cy="118" r="5" fill="none" stroke="currentColor" stroke-width="1.2"/><circle cx="302.8" cy="150" r="5" fill="#E0B400" stroke="currentColor" stroke-width="1.2"/><circle cx="302.8" cy="134" r="5" fill="#E0B400" stroke="currentColor" stroke-width="1.2"/><circle cx="302.8" cy="118" r="5" fill="#E0B400" stroke="currentColor" stroke-width="1.2"/><circle cx="302.8" cy="102" r="5" fill="none" stroke="currentColor" stroke-width="1.2"/><circle cx="323.0" cy="150" r="5" fill="#E0B400" stroke="currentColor" stroke-width="1.2"/><circle cx="323.0" cy="134" r="5" fill="#E0B400" stroke="currentColor" stroke-width="1.2"/><circle cx="323.0" cy="118" r="5" fill="#E0B400" stroke="currentColor" stroke-width="1.2"/><circle cx="323.0" cy="102" r="5" fill="#E0B400" stroke="currentColor" stroke-width="1.2"/><path stroke-width="1" d="M10,162H334"/>
<g fill="currentColor" stroke="none" font-size="12"><text x="172" y="180" text-anchor="middle" font-size="11">16 families, each stops at its first boy (or at four)</text></g>
</svg>
<figcaption>Gold is a girl, white is a boy. Count both kinds before you decide.</figcaption>
</figure>

<details><summary>Our worked solution</summary>

1. Take 16 families. First births: 8 boys, 8 girls. Eight families stop.
2. The other 8 have a second child: 4 boys, 4 girls. Four stop.
3. Third births: 2 boys, 2 girls. Fourth births: 1 boy, 1 girl.
4. Total so far: 8 + 4 + 2 + 1 = **15 boys**, and 8 + 4 + 2 + 1 = **15 girls**.
5. At every round the births divide equally. A rule about when to **stop** cannot change what each birth is. The ratio stays **1 : 1**.
6. Family sizes do change: every one-child family has a boy, and nearly every girl has a brother.
7. Now look at real figures. The 2011 census of India found **919 girls for every 1000 boys** under seven years. Wanting a son cannot do that by itself. Something must remove girls: sex tests followed by abortion, or neglect after birth.

**The idea to keep:** this is why the law bans the *test*. Without knowing the sex, no choice of family size can bend the ratio.

</details>

## Famous problem: One embryo or two?

A clinic finds that each good embryo placed in the uterus has a 40 % chance of becoming a baby. A couple has two embryos. Should both go in together, or one now and the other, frozen, later? Assume that each embryo succeeds or fails on its own.

<details><summary>Our worked solution</summary>

1. **Both together.** Twins: 0.4 × 0.4 = 0.16. None: 0.6 × 0.6 = 0.36. Exactly one child: the rest, 0.48.

<figure class="fig" id="sheet-two-embryos">
<svg viewBox="0 32 344 76" role="img" aria-label="Two embryos: 16 per cent twins, 48 per cent one child, 36 per cent none" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="20.0" y="44" width="48.6" height="34" fill="#E0B400" fill-opacity="0.75" stroke="currentColor"/><rect x="68.6" y="44" width="145.9" height="34" fill="#E0B400" fill-opacity="0.3" stroke="currentColor"/><rect x="214.6" y="44" width="109.4" height="34" fill="currentColor" fill-opacity="0.06" stroke="currentColor"/>
<g fill="currentColor" stroke="none" font-size="12"><text x="44.3" y="66" text-anchor="middle" font-weight="700">16 %</text><text x="44.3" y="96" text-anchor="middle">twins</text><text x="141.6" y="66" text-anchor="middle" font-weight="700">48 %</text><text x="141.6" y="96" text-anchor="middle">one child</text><text x="269.3" y="66" text-anchor="middle" font-weight="700">36 %</text><text x="269.3" y="96" text-anchor="middle">no child</text></g>
</svg>
<figcaption>Two embryos at once: 100 couples.</figcaption>
</figure>

2. So 64 couples in 100 have a child, but **16 have twins**. That is one birth in four: 16 out of 64.
3. **One after the other.** The first succeeds for 40 couples. The other 60 use the second embryo, and 24 of them succeed.

$$40+24=64$$

4. The same 64 couples in 100 have a child, **with no twins** from two embryos.
5. Twins sound like a gift, but they are born early and small far more often, and the mother runs a higher risk too.
6. The price of the second plan is time, and a second visit.

**The idea to keep:** when two plans give the same chance of success, compare what else they bring.

</details>
