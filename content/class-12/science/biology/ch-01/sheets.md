# Ch 1 · Sexual Reproduction in Flowering Plants — sheets

## Derivation sheet: How many meioses make a hundred seeds?

*About 8 lines · 5 minutes · 2 marks.*

**To prove:** N seeds need at least N + N/4 meiotic divisions, so 100 seeds need 125.

<figure class="fig" id="sheet-meioses">
<svg viewBox="0 0 344 176" role="img" aria-label="One pollen mother cell gives four grains; one megaspore mother cell gives one embryo sac" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<g class="uf" fill-opacity="0.25" stroke="currentColor"><circle cx="40" cy="48" r="17"/><circle cx="40" cy="132" r="17"/></g><circle cx="40" cy="48" r="5" fill="currentColor" stroke="none"/><circle cx="40" cy="132" r="5" fill="currentColor" stroke="none"/><path stroke="currentColor" stroke-width="1.6" d="M66,48L112,48M105.9,44.6L112,48L105.9,51.4"/><path stroke="currentColor" stroke-width="1.6" d="M66,132L112,132M105.9,128.6L112,132L105.9,135.4"/><circle cx="138" cy="48" r="10" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="138" cy="132" r="10" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="168" cy="48" r="10" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="168" cy="132" r="10" stroke-dasharray="2 3"/><path stroke-width="1.2" d="M163,127l10,10m0,-10l-10,10"/><circle cx="198" cy="48" r="10" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="198" cy="132" r="10" stroke-dasharray="2 3"/><path stroke-width="1.2" d="M193,127l10,10m0,-10l-10,10"/><circle cx="228" cy="48" r="10" fill="#E0B400" stroke="currentColor" stroke-width="0.8"/><circle cx="228" cy="132" r="10" stroke-dasharray="2 3"/><path stroke-width="1.2" d="M223,127l10,10m0,-10l-10,10"/>
<g fill="currentColor" stroke="none" font-size="12"><text x="40" y="84" text-anchor="middle">PMC</text><text x="40" y="168" text-anchor="middle">MMC</text><text x="252" y="45">4 grains</text><text x="252" y="59" font-size="11">4 can be used</text><text x="252" y="129">1 embryo sac</text><text x="252" y="143" font-size="11">3 of 4 die</text></g>
</svg>
<figcaption>The same division, two very different harvests.</figcaption>
</figure>

1. Each seed needs one embryo sac and one pollen grain.
2. **Female side.** One megaspore mother cell undergoes one meiosis and gives four megaspores; three degenerate. One meiosis, **one** embryo sac.
3. So N embryo sacs need N meioses.
4. **Male side.** One pollen mother cell undergoes one meiosis and gives four grains, and all four can be used. One meiosis, **four** grains.
5. So N grains need N/4 meioses.
6. Add the two sides:

$$\boxed{N+\frac{N}{4}=\frac{5N}{4}}$$

7. For N = 100: 100 + 25 = 125.
8. Check: the two male gametes of a grain come from one **mitosis**, so they add nothing.

**Marks examiners look for:** one sac per MMC, four grains per PMC, and the sum. If N is not a multiple of 4, round N/4 up: 10 seeds need 10 + 3 = 13.

## Derivation sheet: What selfing does, generation by generation

*About 9 lines · 6 minutes · 3 marks.*

**To prove:** after n generations of selfing, the share of heterozygous plants is (½)ⁿ of what it was.

<figure class="fig" id="sheet-selfing">
<svg viewBox="0 0 344 190" role="img" aria-label="Heterozygous share after each generation of selfing: 100, 50, 25, 12.5, 6.25 per cent" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M36,150H326"/><rect x="48" y="30.0" width="36" height="120.0" fill="#E0B400" fill-opacity="0.6"/><rect x="104" y="90.0" width="36" height="60.0" fill="#E0B400" fill-opacity="0.6"/><rect x="160" y="120.0" width="36" height="30.0" fill="#E0B400" fill-opacity="0.6"/><rect x="216" y="135.0" width="36" height="15.0" fill="#E0B400" fill-opacity="0.6"/><rect x="272" y="142.5" width="36" height="7.5" fill="#E0B400" fill-opacity="0.6"/>
<g fill="currentColor" stroke="none" font-size="12"><text x="66" y="25.0" text-anchor="middle" font-size="11">100 %</text><text x="66" y="166" text-anchor="middle">0</text><text x="122" y="85.0" text-anchor="middle" font-size="11">50 %</text><text x="122" y="166" text-anchor="middle">1</text><text x="178" y="115.0" text-anchor="middle" font-size="11">25 %</text><text x="178" y="166" text-anchor="middle">2</text><text x="234" y="130.0" text-anchor="middle" font-size="11">12.5 %</text><text x="234" y="166" text-anchor="middle">3</text><text x="290" y="137.5" text-anchor="middle" font-size="11">6.25 %</text><text x="290" y="166" text-anchor="middle">4</text><text x="180" y="184" text-anchor="middle" font-size="11">generations of selfing</text></g>
</svg>
<figcaption>Start with every plant Aa and let each one pollinate itself.</figcaption>
</figure>

1. Self a plant Aa. Its gametes are ½ A and ½ a on each side.
2. Offspring: ¼ AA, ½ Aa, ¼ aa. So Aa gives only **half** Aa.
3. Self AA: all AA. Self aa: all aa. These never return to Aa.
4. So in each generation the heterozygous share is halved:

$$H_n=\left(\tfrac12\right)^n H_0$$

5. From 100 %: 50, 25, 12.5, 6.25 %.
6. What is lost goes equally to AA and aa. After 3 generations: 12.5 % Aa, 43.75 % AA, 43.75 % aa.
7. If a is harmful only in pairs, it was hidden in every plant at the start and shows in 43.75 % after three generations. That is **inbreeding depression**.

**Marks examiners look for:** ¼ : ½ : ¼, the halving rule, and the sentence that joins it to weaker offspring.

## Famous problem: One cob, two colours

A field of white maize grows beside a field of yellow maize. In autumn a cob from the white field is found to carry yellow grains among the white ones. But a white-fruited plant pollinated by a yellow one does not usually change the colour of its fruit at once. Why do the grains change this very season? (Yellow is dominant, and the colour is in the endosperm.)

<figure class="fig" id="sheet-cob">
<svg viewBox="0 0 344 224" role="img" aria-label="A cob from a white maize plant with some yellow grains" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path class="u" stroke-width="2" d="M58,120Q34,60,96,44M58,120Q34,176,96,196"/><rect x="78" y="56.5" width="18.6" height="14.8" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="98" y="55.1" width="18.6" height="15.2" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="118" y="54.2" width="18.6" height="15.4" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="138" y="53.6" width="18.6" height="15.6" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="158" y="53.4" width="18.6" height="15.6" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="178" y="53.6" width="18.6" height="15.6" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="198" y="54.2" width="18.6" height="15.4" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="218" y="55.1" width="18.6" height="15.2" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="238" y="56.5" width="18.6" height="14.8" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="258" y="58.3" width="18.6" height="14.4" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="278" y="60.4" width="18.6" height="13.9" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="298" y="62.9" width="18.6" height="13.2" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="78" y="72.5" width="18.6" height="14.8" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="98" y="71.5" width="18.6" height="15.2" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="118" y="70.8" width="18.6" height="15.4" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="138" y="70.3" width="18.6" height="15.6" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="158" y="70.2" width="18.6" height="15.6" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="178" y="70.3" width="18.6" height="15.6" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="198" y="70.8" width="18.6" height="15.4" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="218" y="71.5" width="18.6" height="15.2" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="238" y="72.5" width="18.6" height="14.8" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="258" y="73.8" width="18.6" height="14.4" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="278" y="75.4" width="18.6" height="13.9" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="298" y="77.3" width="18.6" height="13.2" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="78" y="88.6" width="18.6" height="14.8" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="98" y="87.9" width="18.6" height="15.2" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="118" y="87.4" width="18.6" height="15.4" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="138" y="87.1" width="18.6" height="15.6" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="158" y="87.0" width="18.6" height="15.6" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="178" y="87.1" width="18.6" height="15.6" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="198" y="87.4" width="18.6" height="15.4" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="218" y="87.9" width="18.6" height="15.2" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="238" y="88.6" width="18.6" height="14.8" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="258" y="89.4" width="18.6" height="14.4" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="278" y="90.5" width="18.6" height="13.9" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="298" y="91.8" width="18.6" height="13.2" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="78" y="104.6" width="18.6" height="14.8" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="98" y="104.2" width="18.6" height="15.2" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="118" y="104.0" width="18.6" height="15.4" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="138" y="103.8" width="18.6" height="15.6" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="158" y="103.8" width="18.6" height="15.6" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="178" y="103.8" width="18.6" height="15.6" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="198" y="104.0" width="18.6" height="15.4" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="218" y="104.2" width="18.6" height="15.2" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="238" y="104.6" width="18.6" height="14.8" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="258" y="105.0" width="18.6" height="14.4" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="278" y="105.5" width="18.6" height="13.9" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="298" y="106.2" width="18.6" height="13.2" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="78" y="120.6" width="18.6" height="14.8" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="98" y="120.6" width="18.6" height="15.2" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="118" y="120.6" width="18.6" height="15.4" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="138" y="120.6" width="18.6" height="15.6" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="158" y="120.6" width="18.6" height="15.6" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="178" y="120.6" width="18.6" height="15.6" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="198" y="120.6" width="18.6" height="15.4" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="218" y="120.6" width="18.6" height="15.2" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="238" y="120.6" width="18.6" height="14.8" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="258" y="120.6" width="18.6" height="14.4" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="278" y="120.6" width="18.6" height="13.9" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="298" y="120.6" width="18.6" height="13.2" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="78" y="136.6" width="18.6" height="14.8" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="98" y="137.0" width="18.6" height="15.2" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="118" y="137.2" width="18.6" height="15.4" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="138" y="137.4" width="18.6" height="15.6" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="158" y="137.4" width="18.6" height="15.6" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="178" y="137.4" width="18.6" height="15.6" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="198" y="137.2" width="18.6" height="15.4" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="218" y="137.0" width="18.6" height="15.2" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="238" y="136.6" width="18.6" height="14.8" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="258" y="136.2" width="18.6" height="14.4" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="278" y="135.7" width="18.6" height="13.9" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="298" y="135.0" width="18.6" height="13.2" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="78" y="152.6" width="18.6" height="14.8" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="98" y="153.3" width="18.6" height="15.2" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="118" y="153.8" width="18.6" height="15.4" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="138" y="154.1" width="18.6" height="15.6" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="158" y="154.2" width="18.6" height="15.6" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="178" y="154.1" width="18.6" height="15.6" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="198" y="153.8" width="18.6" height="15.4" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="218" y="153.3" width="18.6" height="15.2" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="238" y="152.6" width="18.6" height="14.8" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="258" y="151.8" width="18.6" height="14.4" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="278" y="150.7" width="18.6" height="13.9" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="298" y="149.4" width="18.6" height="13.2" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="78" y="168.7" width="18.6" height="14.8" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="98" y="169.7" width="18.6" height="15.2" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="118" y="170.4" width="18.6" height="15.4" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="138" y="170.9" width="18.6" height="15.6" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="158" y="171.0" width="18.6" height="15.6" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="178" y="170.9" width="18.6" height="15.6" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="198" y="170.4" width="18.6" height="15.4" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="218" y="169.7" width="18.6" height="15.2" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="238" y="168.7" width="18.6" height="14.8" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/><rect x="258" y="167.4" width="18.6" height="14.4" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="278" y="165.8" width="18.6" height="13.9" rx="5" fill="#E0B400" fill-opacity="0.85" stroke-width="0.9"/><rect x="298" y="163.9" width="18.6" height="13.2" rx="5" fill="currentColor" fill-opacity="0.05" stroke-width="0.9"/>
<g fill="currentColor" stroke="none" font-size="12"><text x="172" y="24" text-anchor="middle">Every grain is a separate fertilisation</text><text x="172" y="218" text-anchor="middle">yellow: 58 grains · white: 38 grains</text></g>
</svg>
<figcaption>One cob of a white plant. What decides the colour of each grain?</figcaption>
</figure>

*On paper first: write the three nuclei that make the endosperm, and which plant each came from. 6 minutes.*

<details><summary>Our worked solution</summary>

1. The colour of a maize grain is mostly the colour of its **endosperm**, seen through a thin, clear pericarp.
2. The endosperm is not the mother's tissue. It forms by **triple fusion**: two polar nuclei from the white plant and one male gamete from the pollen.
3. Pollen from the white field: endosperm y y y, a white grain.
4. Pollen from the yellow field: endosperm y y **Y**. Y is dominant, so the grain is **yellow at once**.
5. Every grain has its own silk and its own pollen tube, so neighbours can have different fathers. On this cob 58 of 96 grains, about 60 %, were fathered by the yellow field.
6. The flesh of a mango cannot do this: it is **pericarp**, all the mother's own cells.

So the cob is a map of where the pollen came from. This direct effect of pollen on the endosperm is called **xenia**; it was explained in 1899, one year after double fertilisation was discovered.

**The idea to keep:** ask whose cells they are. The endosperm has a father; the fruit wall does not.

</details>

## Famous problem: The flower nobody could open

Vanilla is an orchid from Mexico. In the 1820s it was planted on the island of Réunion, in the Indian Ocean. It grew and flowered well. For about twenty years it gave almost no pods. Each flower opens for one day. What was missing, and how would you put it right with your fingers?

<figure class="fig" id="sheet-vanilla">
<svg viewBox="0 0 344 220" role="img" aria-label="Column of a vanilla flower: a flap, the rostellum, hangs between the anther and the stigma" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path class="uf" fill-opacity="0.15" stroke="currentColor" stroke-width="2" d="M70,206V70Q74,34,112,30Q146,34,150,64Q146,78,126,82Q118,96,120,120V206Z"/><ellipse cx="132" cy="58" rx="15" ry="10" fill="#E0B400" stroke="currentColor"/><path class="u" stroke-width="5" d="M118,86Q138,92,146,110"/><ellipse cx="118" cy="126" rx="7" ry="17" fill="currentColor" fill-opacity="0.6"/><path stroke-width="0.8" stroke-opacity="0.6" d="M148,58L214,44M146,104L214,104M126,130L214,168"/>
<g fill="currentColor" stroke="none" font-size="12"><text x="218" y="42">Pollen (in the</text><text x="218" y="56">anther cap)</text><text x="218" y="102">Rostellum: a flap</text><text x="218" y="116" font-weight="700">in the way</text><text x="218" y="166">Stigma</text><text x="94" y="216" text-anchor="middle" font-size="11">the column</text></g>
</svg>
<figcaption>The column of a vanilla flower, cut from the side. Pollen and stigma are a few millimetres apart.</figcaption>
</figure>

*On paper first: which outbreeding device from the chapter do you see in the drawing? Write the steps you would take. 6 minutes.*

<details><summary>Our worked solution</summary>

1. The plant was healthy, so the trouble was **pollination**. The insects that visit vanilla in Mexico do not live on Réunion.
2. Could the flower pollinate itself? The drawing says no: a flap, the **rostellum**, hangs between the anther and the stigma. This is the device of **position**.
3. So a hand must do the insect's work: open the lip, lift the flap with a thin stick, and press the pollen on to the stigma with the thumb.
4. In 1841 Edmond Albius, a boy of about twelve who was enslaved on the island, worked out exactly this. It takes seconds a flower.
5. No emasculation and no bagging are needed here, because the aim is a pod, not a chosen cross. The pollen may even come from the same flower: the flap is a barrier of position, not of self-incompatibility.

Réunion became for a time the largest producer of vanilla in the world. Albius was freed in 1848, when slavery ended in the French colonies, and died poor. Almost all vanilla is still pollinated by hand with his method.

**The idea to keep:** first ask what stops the pollen: distance, a flap, time or the pistil's own refusal. The cure depends on which.

</details>
