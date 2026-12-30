# Ch 2 · Biological Classification — sheets

## Famous problem: Is the juice a poison, or is it alive?

After 1892 the juice of a sick tobacco plant was a riddle. It passed a filter that stopped every bacterium, and still made healthy plants ill. Perhaps it held no germ at all, only a **poison** the bacteria had left behind.

Beijerinck tested the idea by passing the disease from plant to plant. How could that decide between a poison and something that multiplies? Suppose each new plant dilutes the juice 100 times, and the first drop held 10²⁰ particles.

<details><summary>Our worked solution</summary>

<figure class="fig" id="sheet-dilute">
<svg viewBox="0 0 340 108" role="img" aria-label="Tubes diluted a hundredfold at every step" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M20,20V72Q20,84 34,84Q48,84 48,72V20"/><path d="M21,38H47V72Q47,83 34,83Q21,83 21,72Z" class="uf" fill-opacity="0.6" stroke="none"/><path d="M54,50L80,50M74.8,47.0L80,50L74.8,53.0" stroke-width="1.3"/><path d="M86,20V72Q86,84 100,84Q114,84 114,72V20"/><path d="M87,38H113V72Q113,83 100,83Q87,83 87,72Z" class="uf" fill-opacity="0.25" stroke="none"/><path d="M120,50L146,50M140.8,47.0L146,50L140.8,53.0" stroke-width="1.3"/><path d="M152,20V72Q152,84 166,84Q180,84 180,72V20"/><path d="M153,38H179V72Q179,83 166,83Q153,83 153,72Z" class="uf" fill-opacity="0.1" stroke="none"/><path d="M186,50L212,50M206.8,47.0L212,50L206.8,53.0" stroke-width="1.3"/><path d="M218,20V72Q218,84 232,84Q246,84 246,72V20"/><path d="M219,38H245V72Q245,83 232,83Q219,83 219,72Z" class="uf" fill-opacity="0.03" stroke="none"/><g fill="currentColor" stroke="none" font-size="11"><text x="34" y="102" text-anchor="middle" font-weight="bold">1</text><text x="100" y="102" text-anchor="middle" font-weight="bold">1/100</text><text x="166" y="102" text-anchor="middle" font-weight="bold">1/10,000</text><text x="232" y="102" text-anchor="middle" font-weight="bold">1/10 lakh</text><text x="300" y="48" text-anchor="middle">after 12</text><text x="300" y="62" text-anchor="middle" font-weight="bold">steps?</text></g><g fill="currentColor" stroke="none" font-size="11"><text x="133" y="14" text-anchor="middle">a drop passed on, 100 times weaker each time</text></g>
</svg>
<figcaption>Each step leaves one part in a hundred. The numbers are ours, to show the argument.</figcaption>
</figure>

**If it is a poison,** nobody makes more of it. After $k$ plants the amount left is

$$\dfrac{10^{20}}{100^{k}}=10^{20-2k}$$

After 10 plants: $10^{0}=1$ particle. After 12 plants: $10^{-4}$. That means only one chance in 10,000 of finding even a single particle.

$$\boxed{\text{A poison would be gone by plant 12}}$$

**What was seen:** the disease passed on again and again and did not weaken. So the agent was being **made afresh in every plant**.

**What Beijerinck concluded:** it multiplies, but only in living, growing plants, never in the juice alone. Hence his name for it, a living infectious fluid.

**Remember:** a poison runs out; an infection renews itself.

</details>

## Famous problem: Count the coat of a virus

Tobacco mosaic virus is a rod **300 nm** long. Its capsomeres wind round like a spiral stair. One full turn climbs **2.3 nm**, and three turns hold **49 capsomeres**. Each capsomere covers **3 nucleotides** of the RNA.

How many capsomeres make one virus, and how long is its RNA in nucleotides? Work it out on paper first.

<details><summary>Our worked solution</summary>

<figure class="fig" id="sheet-tmv">
<svg viewBox="0 0 330 126" role="img" aria-label="The RNA of TMV winds inside the rod; one turn climbs 2.3 nanometres" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M30,16Q80,26 130,12" class="u" stroke-width="2.4"/><path d="M30,16Q80,6 130,23" class="u" stroke-width="1" stroke-opacity="0.45"/><path d="M30,27Q80,37 130,23" class="u" stroke-width="2.4"/><path d="M30,27Q80,17 130,34" class="u" stroke-width="1" stroke-opacity="0.45"/><path d="M30,38Q80,48 130,34" class="u" stroke-width="2.4"/><path d="M30,38Q80,28 130,45" class="u" stroke-width="1" stroke-opacity="0.45"/><path d="M30,49Q80,59 130,45" class="u" stroke-width="2.4"/><path d="M30,49Q80,39 130,56" class="u" stroke-width="1" stroke-opacity="0.45"/><path d="M30,60Q80,70 130,56" class="u" stroke-width="2.4"/><path d="M30,60Q80,50 130,67" class="u" stroke-width="1" stroke-opacity="0.45"/><path d="M30,71Q80,81 130,67" class="u" stroke-width="2.4"/><path d="M30,71Q80,61 130,78" class="u" stroke-width="1" stroke-opacity="0.45"/><path d="M30,82Q80,92 130,78" class="u" stroke-width="2.4"/><path d="M30,82Q80,72 130,89" class="u" stroke-width="1" stroke-opacity="0.45"/><path d="M30,93Q80,103 130,89" class="u" stroke-width="2.4"/><path d="M30,93Q80,83 130,100" class="u" stroke-width="1" stroke-opacity="0.45"/><path d="M30,104Q80,114 130,100" class="u" stroke-width="2.4"/><path d="M30,104Q80,94 130,111" class="u" stroke-width="1" stroke-opacity="0.45"/><rect x="22" y="8" width="116" height="110" rx="6" fill="#E0B400" fill-opacity="0.25"/><path d="M152,8V118M148,8H156M148,118H156" stroke-width="1"/><path d="M14,34V45M10,34H18M10,45H18" stroke-width="1"/><g fill="currentColor" stroke="none" font-size="11"><text x="164" y="60" font-weight="bold">300 nm long</text><text x="164" y="80">one turn climbs 2.3 nm</text><text x="164" y="96">49 capsomeres in 3 turns</text></g>
</svg>
<figcaption>Only a few of the turns are drawn.</figcaption>
</figure>

**Turns:** $300\div2.3\approx130$

**Capsomeres in one turn:** $49\div3\approx16.3$

**Capsomeres in all:** $130\times16.3\approx2120$

**Nucleotides:** $2120\times3\approx6360$

$$\boxed{\begin{gathered}\text{about 2,100 capsomeres}\\\text{about 6,400 nucleotides}\end{gathered}}$$

**Check:** measured values are about 2,130 capsomeres and 6,400 nucleotides. A ruler and a little arithmetic came within one part in a hundred.

**Why build it this way?** One capsomere needs about 158 amino acids, so its gene is about $158\times3=474$ nucleotides, one-thirteenth of the RNA. By using the **same small protein over and over**, the virus covers 6,400 nucleotides with very little information.

**Remember:** a small set of genes can build a large coat if the bricks are identical.

</details>

## Famous problem: How old is the giant under the forest?

In a forest in Oregon, USA, honey mushrooms come up over a huge area. Tests showed that they belong to **one single mycelium**, a basidiomycete called *Armillaria*. It covers about **965 hectares**.

Suppose it began from one spore and spreads outwards by 0.7 m every year. How old is it?

<details><summary>Our worked solution</summary>

<figure class="fig" id="sheet-ring">
<svg viewBox="0 0 340 152" role="img" aria-label="One underground fungus spreading outwards under a forest" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M10,96H330" stroke-width="1.2"/><path d="M20,96Q170,150 320,96" class="uf" fill-opacity="0.18" stroke-dasharray="4 3"/><g transform="translate(24 82) scale(0.5)"><path d="M-20,0Q-18,-20 0,-20Q18,-20 20,0Z" class="uf" fill-opacity="0.2"/><path d="M-5,0Q-3,10 -6,20H6Q3,10 5,0" class="uf" fill-opacity="0.08"/><path d="M-14,0V3M-8,0V4M8,0V4M14,0V3" stroke-width="0.9"/><path d="M-20,0Q-18,-20 0,-20Q18,-20 20,0Z" stroke="#E0B400" stroke-width="2.6"/></g><g transform="translate(60 82) scale(0.5)"><path d="M-20,0Q-18,-20 0,-20Q18,-20 20,0Z" class="uf" fill-opacity="0.2"/><path d="M-5,0Q-3,10 -6,20H6Q3,10 5,0" class="uf" fill-opacity="0.08"/><path d="M-14,0V3M-8,0V4M8,0V4M14,0V3" stroke-width="0.9"/><path d="M-20,0Q-18,-20 0,-20Q18,-20 20,0Z" stroke="#E0B400" stroke-width="2.6"/></g><g transform="translate(96 82) scale(0.5)"><path d="M-20,0Q-18,-20 0,-20Q18,-20 20,0Z" class="uf" fill-opacity="0.2"/><path d="M-5,0Q-3,10 -6,20H6Q3,10 5,0" class="uf" fill-opacity="0.08"/><path d="M-14,0V3M-8,0V4M8,0V4M14,0V3" stroke-width="0.9"/><path d="M-20,0Q-18,-20 0,-20Q18,-20 20,0Z" stroke="#E0B400" stroke-width="2.6"/></g><g transform="translate(246 82) scale(0.5)"><path d="M-20,0Q-18,-20 0,-20Q18,-20 20,0Z" class="uf" fill-opacity="0.2"/><path d="M-5,0Q-3,10 -6,20H6Q3,10 5,0" class="uf" fill-opacity="0.08"/><path d="M-14,0V3M-8,0V4M8,0V4M14,0V3" stroke-width="0.9"/><path d="M-20,0Q-18,-20 0,-20Q18,-20 20,0Z" stroke="#E0B400" stroke-width="2.6"/></g><g transform="translate(282 82) scale(0.5)"><path d="M-20,0Q-18,-20 0,-20Q18,-20 20,0Z" class="uf" fill-opacity="0.2"/><path d="M-5,0Q-3,10 -6,20H6Q3,10 5,0" class="uf" fill-opacity="0.08"/><path d="M-14,0V3M-8,0V4M8,0V4M14,0V3" stroke-width="0.9"/><path d="M-20,0Q-18,-20 0,-20Q18,-20 20,0Z" stroke="#E0B400" stroke-width="2.6"/></g><g transform="translate(316 82) scale(0.5)"><path d="M-20,0Q-18,-20 0,-20Q18,-20 20,0Z" class="uf" fill-opacity="0.2"/><path d="M-5,0Q-3,10 -6,20H6Q3,10 5,0" class="uf" fill-opacity="0.08"/><path d="M-14,0V3M-8,0V4M8,0V4M14,0V3" stroke-width="0.9"/><path d="M-20,0Q-18,-20 0,-20Q18,-20 20,0Z" stroke="#E0B400" stroke-width="2.6"/></g><g transform="translate(170 76) scale(0.9)"><path d="M0,22V6" stroke-width="4"/><path d="M0,-34L-16,-8H-8L-20,8H20L8,-8H16Z" class="uf" fill-opacity="0.4"/></g><path d="M174,112L312,112M306.8,109.0L312,112L306.8,115.0" stroke-width="1.3"/><g fill="currentColor" stroke="none" font-size="11"><text x="170" y="146" text-anchor="middle">radius, growing every year</text><text x="170" y="24" text-anchor="middle" font-weight="bold">one fungus under a forest</text></g>
</svg>
<figcaption>The mushrooms are only the fruit. The body is underground.</figcaption>
</figure>

**Area:** 965 hectares $=965\times10^4\ \text{m}^2=9.65\times10^6\ \text{m}^2$

**Radius, if it is a circle:**

$$r=\sqrt{\dfrac{9.65\times10^6}{3.14}}\approx1750\ \text{m}$$

**Age:** $1750\div0.7=2500$ years.

$$\boxed{\text{about 2,500 years}}$$

**Now doubt it.** The growth rate was only supposed. If it spreads at 0.2 m a year, the answer becomes 8,750 years. Published estimates run from about 2,400 to 8,650 years for exactly this reason.

**Remember:** the arithmetic is safe; the assumption decides the answer. Always say what you assumed.

</details>
