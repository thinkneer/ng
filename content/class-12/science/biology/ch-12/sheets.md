# Ch 12 · Ecosystem — sheets

## Derivation sheet: When does a pyramid of biomass turn over?

*About 7 lines · 6 minutes.*

**To prove:** the biomass pyramid is inverted when the eaters live more than about ten times as long as the eaten.

<figure class="fig" id="sheet-sea">
<svg viewBox="0 0 360 150" role="img" aria-label="Today there are 4 g of phytoplankton under 12 g of zooplankton; in a year 800 g and 80 g are made" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="72" y="70" width="40" height="24" class="uf" fill-opacity="0.35"/><rect x="32" y="46" width="120" height="24" fill="currentColor" fill-opacity="0.12"/><rect x="182" y="70" width="160" height="24" class="uf" fill-opacity="0.35"/><rect x="254" y="46" width="16" height="24" fill="currentColor" fill-opacity="0.12"/><g fill="currentColor" stroke="none" font-size="11"><text x="118" y="87">4 g</text><text x="92" y="63" text-anchor="middle">12 g</text><text x="92" y="116" text-anchor="middle" font-weight="bold">there today, each m²</text><text x="262" y="87" text-anchor="middle">800 g</text><text x="276" y="63">80 g</text><text x="262" y="116" text-anchor="middle" font-weight="bold">made in a year</text><text x="92" y="34" text-anchor="middle">zooplankton</text><text x="92" y="132" text-anchor="middle">upside down</text><text x="262" y="132" text-anchor="middle">upright</text><text x="20" y="87">phyto-</text><text x="20" y="99">plankton</text></g>
</svg>
<figcaption>The patch of sea from the notes. We now find the rule behind it.</figcaption>
</figure>

1. A standing crop $B$ (g m⁻²) that is replaced once in every $T$ days makes, each day,

$$P=\frac{B}{T}\quad\Rightarrow\quad B=PT$$

2. Write this for the producers (1) and for the consumers that eat them (2):

$$B_1=P_1T_1,\qquad B_2=P_2T_2$$

3. By the 10 per cent law $P_2=0.1\,P_1$. Divide:

$$\boxed{\frac{B_2}{B_1}=0.1\times\frac{T_2}{T_1}}$$

4. The pyramid is inverted when $B_2>B_1$, that is, when

$$\boxed{T_2>10\,T_1}$$

**Check with the sea:** phytoplankton, $T_1=4\div800$ of a year, about 1.8 days. Zooplankton, $T_2=12\div80$ of a year, about 55 days. The ratio is 30, so $B_2/B_1=3$: 12 g over 4 g.

**Check on land:** a grass plant lasts about as long as a grasshopper, so the ratio is near 1 and $B_2/B_1$ is near 0.1. Upright.

**Marks examiners look for:** small standing crop, fast multiplication, large yearly production. The formula is ours; the words win the marks.

## Famous problem: Two bottles in a lake

You cannot weigh the plants of a lake: they are too small and are eaten as fast as they grow. In the 1920s two Norwegian scientists, Gaarder and Gran, measured their work with two bottles of sea water, one clear and one black, and the oxygen in each.

A lake sample starts with 8.0 mg of oxygen per litre. After a day hanging in the water the clear bottle has 10.4 and the black one 6.8. Find R, NPP and GPP for the day. The same test 10 m down gives 7.4 and 6.8. What does that say about the plants there?

<details><summary>Our worked solution</summary>

<figure class="fig" id="sheet-bottles">
<svg viewBox="0 0 360 160" role="img" aria-label="Three bottles of lake water: 8.0 mg of oxygen per litre at the start, 10.4 in the light bottle and 6.8 in the dark bottle after a day" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<g transform="translate(62 120) scale(1 1)"><path d="M-10,-86V-72Q-24,-66 -24,-52V-6Q-24,0 -18,0H18Q24,0 24,-6V-52Q24,-66 10,-72V-86Z" fill="none" fill-opacity="0"/><rect x="-11" y="-96" width="22" height="10" rx="2" fill="currentColor" fill-opacity="0.3"/><circle cx="-12" cy="-20" r="2" class="uf" fill-opacity="0.6" stroke-width="0.6"/><circle cx="4" cy="-34" r="2" class="uf" fill-opacity="0.6" stroke-width="0.6"/><circle cx="12" cy="-14" r="2" class="uf" fill-opacity="0.6" stroke-width="0.6"/><circle cx="-6" cy="-46" r="2" class="uf" fill-opacity="0.6" stroke-width="0.6"/><circle cx="8" cy="-52" r="2" class="uf" fill-opacity="0.6" stroke-width="0.6"/></g><g transform="translate(180 120) scale(1 1)"><path d="M-10,-86V-72Q-24,-66 -24,-52V-6Q-24,0 -18,0H18Q24,0 24,-6V-52Q24,-66 10,-72V-86Z" fill="none" fill-opacity="0"/><rect x="-11" y="-96" width="22" height="10" rx="2" fill="currentColor" fill-opacity="0.3"/><circle cx="-12" cy="-20" r="2" class="uf" fill-opacity="0.6" stroke-width="0.6"/><circle cx="4" cy="-34" r="2" class="uf" fill-opacity="0.6" stroke-width="0.6"/><circle cx="12" cy="-14" r="2" class="uf" fill-opacity="0.6" stroke-width="0.6"/><circle cx="-6" cy="-46" r="2" class="uf" fill-opacity="0.6" stroke-width="0.6"/><circle cx="8" cy="-52" r="2" class="uf" fill-opacity="0.6" stroke-width="0.6"/></g><g transform="translate(300 120) scale(1 1)"><path d="M-10,-86V-72Q-24,-66 -24,-52V-6Q-24,0 -18,0H18Q24,0 24,-6V-52Q24,-66 10,-72V-86Z" fill="currentColor" fill-opacity="0.6"/><rect x="-11" y="-96" width="22" height="10" rx="2" fill="currentColor" fill-opacity="0.3"/></g><path d="M122,30L150,50M146.5,42.8L150,50L142.1,49" stroke="#E0B400" stroke-width="3.5"/><g fill="currentColor" stroke="none" font-size="11"><text x="62" y="138" text-anchor="middle">at the start</text><text x="62" y="152" text-anchor="middle" font-weight="bold">8.0 mg/L</text><text x="180" y="138" text-anchor="middle">light bottle, 1 day</text><text x="180" y="152" text-anchor="middle" font-weight="bold">10.4 mg/L</text><text x="300" y="138" text-anchor="middle">dark bottle, 1 day</text><text x="300" y="152" text-anchor="middle" font-weight="bold">6.8 mg/L</text></g>
</svg>
<figcaption>Same water, same day. Only the light differs.</figcaption>
</figure>

**Black bottle:** no light, so only respiration. $R=8.0-6.8=1.2$ mg/L.

**Clear bottle:** photosynthesis and respiration together. $\text{NPP}=10.4-8.0=2.4$ mg/L.

**Gross:** $\text{GPP}=\text{NPP}+R=2.4+1.2=$ **3.6 mg/L** in the day. (It is simply clear minus black: $10.4-6.8$.)

**At 10 m:** NPP $=7.4-8.0=-0.6$ mg/L; GPP $=7.4-6.8=0.6$ mg/L. The plants still make food, but less than the life in the bottle burns. Somewhere between lies the depth where the two just balance, and below it the lake lives on what sinks from above.

**One caution:** the bottle also holds bacteria and tiny animals, so R is the breathing of all of them, not only of the plants.

</details>

## Famous problem: How big a jar for one person?

The jar on the first page keeps a fern. How large must a glasshouse be to feed you? Take 10,000 kJ of food a day, a field that makes 1,800 g of dry matter on each m² in a year, one-third of it grain, and 17 kJ in a gram of dry grain.

Work it out for a person who eats the grain, and for one who eats only the goats that were fed on it.

<details><summary>Our worked solution</summary>

**Food needed in a year:** $10{,}000\times365=36{,}50{,}000$ kJ.

**Food from 1 m²:** $1800\div3=600$ g of grain; $600\times17=10{,}200$ kJ.

**Eating the grain:**

$$\frac{3650000}{10200}\approx\boxed{360\text{ m}^2}$$

**Eating the goats:** only about a tenth of the energy becomes goat, so about **3,600 m²**.

<figure class="fig" id="sheet-plot">
<svg viewBox="0 0 340 160" role="img" aria-label="Land to feed one person: about 360 square metres on grain, ten times as much through a goat" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="16" y="16" width="126" height="126" class="uf" fill-opacity="0.12"/><rect x="16" y="102.2" width="39.8" height="39.8" fill="#E0B400" fill-opacity="0.6"/><path d="M55.8,122H160M142,40H160" stroke-dasharray="2 2" stroke-width="0.9"/><g fill="currentColor" stroke="none" font-size="11"><text x="164" y="38">fed on goat: 3,600 m²</text><text x="164" y="51">(ten times the land)</text><text x="164" y="120" font-weight="bold">fed on grain: 360 m²</text><text x="164" y="133">(a plot 19 m by 19 m)</text></g>
</svg>
<figcaption>The two plots, to scale.</figcaption>
</figure>

**Check:** Biosphere 2, a sealed glasshouse in Arizona, gave eight people a farm of about 2,000 m², or 250 m² each. They ate almost only plants, worked it hard, stayed hungry and lost weight. Our 360 m² is of the right order.

</details>

## Famous problem: The oxygen that went missing

In September 1991 eight people were sealed inside that glasshouse with about 170,000 m³ of air, a forest, a farm and a small sea. The soil had been made very rich in organic matter. In 16 months the oxygen fell from 20.9% of the air to 14.5%, and fresh oxygen had to be pumped in.

Who used it? How much organic matter does that loss stand for? And one more puzzle: the carbon dioxide did *not* rise by the same 6.4%. Take 24.5 L of gas per mole and organic matter as CH₂O (30 g per mole).

<details><summary>Our worked solution</summary>

<figure class="fig" id="sheet-oxygen">
<svg viewBox="0 0 350 160" role="img" aria-label="Oxygen in the sealed glasshouse fell from 20.9 per cent to 14.5 per cent in 16 months" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M50,20V128H330"/><path d="M50,30.1L306,100.5" class="u" stroke-width="2.6"/><circle cx="50" cy="30.1" r="4" fill="#E0B400" stroke-width="1"/><circle cx="306" cy="100.5" r="4" fill="#E0B400" stroke-width="1"/><g fill="currentColor" stroke="none" font-size="11"><text x="60" y="26" font-weight="bold">20.9%</text><text x="312" y="92.5" text-anchor="middle" font-weight="bold">14.5%</text><text x="50" y="144" text-anchor="middle">sealed</text><text x="306" y="144" text-anchor="middle">16 months</text><text x="14" y="80">O₂</text></g>
</svg>
<figcaption>Two measurements, joined by a straight line.</figcaption>
</figure>

**Oxygen lost:** $20.9-14.5=6.4\%$ of 170,000 m³ ≈ 10,900 m³.

**In moles:** $1.09\times10^{7}\text{ L}\div24.5\approx4.4\times10^5$ mol.

**Organic matter burnt:** in

$$\ce{CH2O + O2 -> CO2 + H2O}$$

one mole of O₂ goes with 30 g, so $4.4\times10^5\times30$ g ≈ **13 tonnes** more was burnt than the plants made.

**Who did it?** Eight people use only about 3 tonnes of oxygen in that time; about 14 tonnes went missing. The rest was the work of **decomposers** in the rich soil. Production and decomposition were out of balance, exactly the danger for a small closed ecosystem.

**Where was the carbon dioxide?** The new concrete took it in. Calcium hydroxide in the concrete turned to calcium carbonate:

$$\ce{Ca(OH)2 + CO2 -> CaCO3 + H2O}$$

With the CO₂ locked in the walls, the plants could not turn it back into oxygen. The matter had left the cycle.

**Remember:** a sealed world works only if what is taken apart is put together again at the same rate.

</details>
