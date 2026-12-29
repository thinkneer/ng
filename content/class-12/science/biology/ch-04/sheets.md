# Ch 4 · Principles of Inheritance and Variation — sheets

## Derivation sheet: 9 : 3 : 3 : 1 without sixteen boxes

*About 8 lines · 5 minutes · 3 marks.*

**To prove:** selfing RrYy gives four phenotypes in the ratio 9 : 3 : 3 : 1.

<figure class="fig" id="sheet-area">
<svg viewBox="0 4 344 126" role="img" aria-label="A rectangle cut three to one both ways: areas 9, 3, 3, 1" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="40" y="24" width="198" height="75" class="uf" fill-opacity="0.45" stroke="currentColor"/><rect x="238" y="24" width="66" height="75" class="uf" fill-opacity="0.15" stroke="currentColor"/><rect x="40" y="99" width="198" height="25" class="uf" fill-opacity="0.15" stroke="currentColor"/><rect x="238" y="99" width="66" height="25" fill="#E0B400" fill-opacity="0.7" stroke="currentColor"/>
<g fill="currentColor" stroke="none" font-size="12"><text x="139" y="18" text-anchor="middle">yellow, 3 parts</text><text x="271" y="18" text-anchor="middle">green, 1</text><text x="4" y="60" font-size="11">round</text><text x="4" y="74" font-size="11">3</text><text x="4" y="110" font-size="11">wr. 1</text><text x="139" y="66" text-anchor="middle" font-size="16" font-weight="700">9</text><text x="271" y="66" text-anchor="middle" font-size="16" font-weight="700">3</text><text x="139" y="117" text-anchor="middle" font-size="16" font-weight="700">3</text><text x="271" y="117" text-anchor="middle" font-size="14" font-weight="700">1</text></g>
</svg>
<figcaption>A field of 16 seeds cut 3 to 1 in both directions. Each area is a phenotype.</figcaption>
</figure>

1. Follow shape alone. Rr × Rr gives ¾ round and ¼ wrinkled.
2. Follow colour alone. Yy × Yy gives ¾ yellow and ¼ green.
3. The two pairs of alleles assort **independently**, so the chances multiply.
4. Round and yellow: ¾ × ¾ = 9/16.
5. Round and green: ¾ × ¼ = 3/16.
6. Wrinkled and yellow: ¼ × ¾ = 3/16.
7. Wrinkled and green: ¼ × ¼ = 1/16.
8. Check: 9 + 3 + 3 + 1 = 16.

$$\boxed{9:3:3:1}$$

**Go on:** for $n$ heterozygous pairs, selfed, there are $2^n$ kinds of gametes, $2^n$ phenotypes (with full dominance) and $3^n$ genotypes. For three pairs that is 8, 8 and 27, and a Punnett square would need 64 boxes.

**Marks examiners look for:** the two 3 : 1 ratios, the word *independently*, the multiplication, the final ratio.

## Famous problem: The drone's family tree

A drone has a mother but no father. A queen has both. Go back through the ancestors of one drone. How many did he have five generations ago? Ten generations ago?

Draw it on paper before you look. Use a square for a drone and a circle for a queen.

<details><summary>Our worked solution</summary>

1. One rule for each: every drone comes from **one** parent (a queen). Every queen comes from **two** (a queen and a drone).

<figure class="fig" id="sheet-drone">
<svg viewBox="0 14 344 200" role="img" aria-label="Ancestors of one drone: 1 mother, 2 grandparents, 3, 5, 8" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M172.0,178L172.0,162" stroke-opacity="0.5" stroke-width="1"/><rect x="165.0" y="179" width="14" height="14" fill="#E0B400" fill-opacity="0.75" stroke-width="1.2" stroke="currentColor"/><path d="M172.0,146L138.0,130" stroke-opacity="0.5" stroke-width="1"/><path d="M172.0,146L206.0,130" stroke-opacity="0.5" stroke-width="1"/><circle cx="172.0" cy="154" r="7.5" class="uf" fill-opacity="0.3" stroke-width="1.2" stroke="currentColor"/><path d="M138.0,114L104.0,98" stroke-opacity="0.5" stroke-width="1"/><path d="M138.0,114L172.0,98" stroke-opacity="0.5" stroke-width="1"/><path d="M206.0,114L240.0,98" stroke-opacity="0.5" stroke-width="1"/><circle cx="138.0" cy="122" r="7.5" class="uf" fill-opacity="0.3" stroke-width="1.2" stroke="currentColor"/><rect x="199.0" y="115" width="14" height="14" fill="#E0B400" fill-opacity="0.75" stroke-width="1.2" stroke="currentColor"/><path d="M104.0,82L63.2,66" stroke-opacity="0.5" stroke-width="1"/><path d="M104.0,82L117.6,66" stroke-opacity="0.5" stroke-width="1"/><path d="M172.0,82L172.0,66" stroke-opacity="0.5" stroke-width="1"/><path d="M240.0,82L226.4,66" stroke-opacity="0.5" stroke-width="1"/><path d="M240.0,82L280.8,66" stroke-opacity="0.5" stroke-width="1"/><circle cx="104.0" cy="90" r="7.5" class="uf" fill-opacity="0.3" stroke-width="1.2" stroke="currentColor"/><rect x="165.0" y="83" width="14" height="14" fill="#E0B400" fill-opacity="0.75" stroke-width="1.2" stroke="currentColor"/><circle cx="240.0" cy="90" r="7.5" class="uf" fill-opacity="0.3" stroke-width="1.2" stroke="currentColor"/><path d="M63.2,50L53.0,34" stroke-opacity="0.5" stroke-width="1"/><path d="M63.2,50L87.0,34" stroke-opacity="0.5" stroke-width="1"/><path d="M117.6,50L121.0,34" stroke-opacity="0.5" stroke-width="1"/><path d="M172.0,50L155.0,34" stroke-opacity="0.5" stroke-width="1"/><path d="M172.0,50L189.0,34" stroke-opacity="0.5" stroke-width="1"/><path d="M226.4,50L223.0,34" stroke-opacity="0.5" stroke-width="1"/><path d="M226.4,50L257.0,34" stroke-opacity="0.5" stroke-width="1"/><path d="M280.8,50L291.0,34" stroke-opacity="0.5" stroke-width="1"/><circle cx="63.2" cy="58" r="7.5" class="uf" fill-opacity="0.3" stroke-width="1.2" stroke="currentColor"/><rect x="110.6" y="51" width="14" height="14" fill="#E0B400" fill-opacity="0.75" stroke-width="1.2" stroke="currentColor"/><circle cx="172.0" cy="58" r="7.5" class="uf" fill-opacity="0.3" stroke-width="1.2" stroke="currentColor"/><circle cx="226.4" cy="58" r="7.5" class="uf" fill-opacity="0.3" stroke-width="1.2" stroke="currentColor"/><rect x="273.8" y="51" width="14" height="14" fill="#E0B400" fill-opacity="0.75" stroke-width="1.2" stroke="currentColor"/><circle cx="53.0" cy="26" r="7.5" class="uf" fill-opacity="0.3" stroke-width="1.2" stroke="currentColor"/><rect x="80.0" y="19" width="14" height="14" fill="#E0B400" fill-opacity="0.75" stroke-width="1.2" stroke="currentColor"/><circle cx="121.0" cy="26" r="7.5" class="uf" fill-opacity="0.3" stroke-width="1.2" stroke="currentColor"/><circle cx="155.0" cy="26" r="7.5" class="uf" fill-opacity="0.3" stroke-width="1.2" stroke="currentColor"/><rect x="182.0" y="19" width="14" height="14" fill="#E0B400" fill-opacity="0.75" stroke-width="1.2" stroke="currentColor"/><circle cx="223.0" cy="26" r="7.5" class="uf" fill-opacity="0.3" stroke-width="1.2" stroke="currentColor"/><rect x="250.0" y="19" width="14" height="14" fill="#E0B400" fill-opacity="0.75" stroke-width="1.2" stroke="currentColor"/><circle cx="291.0" cy="26" r="7.5" class="uf" fill-opacity="0.3" stroke-width="1.2" stroke="currentColor"/>
<g fill="currentColor" stroke="none" font-size="12"><text x="334" y="190" text-anchor="end" font-weight="700">1</text><text x="334" y="158" text-anchor="end" font-weight="700">1</text><text x="334" y="126" text-anchor="end" font-weight="700">2</text><text x="334" y="94" text-anchor="end" font-weight="700">3</text><text x="334" y="62" text-anchor="end" font-weight="700">5</text><text x="334" y="30" text-anchor="end" font-weight="700">8</text><text x="172" y="208" text-anchor="middle" font-size="11">square: drone · circle: queen</text></g>
</svg>
<figcaption>The drone is at the bottom. Each row up is one generation back.</figcaption>
</figure>

2. Count upwards from the drone: 1, 1, 2, 3, 5, 8.
3. Each number is the sum of the two before it. These are the **Fibonacci numbers**. The reason: the queens in any row are as many as the whole row below, and the drones are as many as the queens below.
4. Five generations back he has **8** ancestors, not 32 as a person would.
5. Carry on: 13, 21, 34, 55, 89. Ten generations back he has **89**. A person has 1024 places to fill.
6. Look at the second row up from him: one queen and one drone. The drone is his **grandfather**, on his mother's side. He has no other.

**The idea to keep:** "no father, but a grandfather" is not a riddle. It is what an unfertilised egg does to a family tree.

</details>

## Famous problem: Eight per cent, but not 0.64

Colour blindness is found in about 8 % of men. A woman needs the allele on both her X chromosomes. So the share of women should be 8 % of 8 %, which is 0.64 %. The textbook says 0.4 %. Is the textbook wrong?

<details><summary>Our worked solution</summary>

1. The step 0.08 × 0.08 = 0.0064 is correct **for one gene**.
2. But there are **two** genes side by side on the X: one for the red pigment, one for the green. A fault in either makes a man colour-blind.
3. Among men, about 2 % have a fault in the red gene and about 6 % in the green one. Together that is 8 %.
4. A woman is colour-blind only if **both** her X chromosomes have a fault in the **same** gene. If one X lacks red and the other lacks green, each covers for the other.
5. So add the two cases separately:

$$0.02^2+0.06^2=0.0004+0.0036$$

$$\boxed{0.0040=0.4\ \%}$$

6. The textbook is right, and the gap between 0.64 and 0.4 is evidence that two genes are involved.

These shares are rounded and come from people of European descent. They differ between populations.

**The idea to keep:** when a simple product does not fit the count, the count may be telling you there is another gene.

</details>

## Famous problem: Ten seedlings each

Mendel wanted to know how many tall F2 plants were pure. He expected one in three. In several such tests he took 100 plants with the dominant trait, selfed each, and raised **ten** seedlings from each. If even one showed the recessive trait, he called the parent a hybrid. What could go wrong, and by how much?

<details><summary>Our worked solution</summary>

1. A hybrid (Tt), selfed, gives a dominant-looking seedling with chance ¾.
2. All ten could look dominant by luck:

$$\left(\tfrac34\right)^{10}=0.056$$

3. So about 6 hybrids in every 100 would be counted as pure.
4. Of 600 plants, 400 should be hybrids. About 23 of them would be missed, leaving 377 counted as hybrids and 223 as pure.
5. Mendel's own totals were **399 and 201**, almost exactly 2 : 1.
6. In 1936 the statistician R. A. Fisher pointed out that these results are *closer to the ideal* than they should be. People still argue about why. The law itself is safe: later tests with far more plants agree with it.
7. How many seedlings would have been enough? For a chance below 1 %, 17 of them. A test cross needs only 7.

**The idea to keep:** before an experiment, ask how often it would fool you.

</details>
