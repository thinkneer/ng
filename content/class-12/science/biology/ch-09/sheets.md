# Ch 9 · Biotechnology: Principles and Processes — sheets

## Derivation sheet: How many copies are exactly the right length?

*About 10 lines · 7 minutes · 3 marks.*

**To prove:** after $n$ cycles from one double-stranded molecule, $2^n-2n$ of the $2^n$ molecules hold only the target stretch.

<figure class="fig" id="sheet-pcr">
<svg viewBox="0 0 344 260" role="img" aria-label="One PCR cycle: heat separates the strands, primers bind the ends of the target, Taq polymerase extends them" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M104,18H334" stroke-width="2"/><path d="M160,18H278" stroke-width="4.5" stroke="#E0B400"/><path d="M104,28H334" stroke-width="2"/><path d="M160,28H278" stroke-width="4.5" stroke="#E0B400"/><path d="M104,62H334" stroke-width="2"/><path d="M160,62H278" stroke-width="4.5" stroke="#E0B400"/><path d="M104,92H334" stroke-width="2"/><path d="M160,92H278" stroke-width="4.5" stroke="#E0B400"/><path d="M104,132H334" stroke-width="2"/><path d="M160,132H278" stroke-width="4.5" stroke="#E0B400"/><path d="M104,166H334" stroke-width="2"/><path d="M160,166H278" stroke-width="4.5" stroke="#E0B400"/><path d="M278,141L252,141M257.3,143.9L252,141L257.3,138.1" stroke-width="4" class="u"/><path d="M160,157L186,157M180.7,154.1L186,157L180.7,159.9" stroke-width="4" class="u"/><path d="M104,206H334" stroke-width="2"/><path d="M160,206H278" stroke-width="4.5" stroke="#E0B400"/><path d="M104,250H334" stroke-width="2"/><path d="M160,250H278" stroke-width="4.5" stroke="#E0B400"/><path d="M278,216L104,216M109.3,218.9L104,216L109.3,213.1" stroke-width="3" class="u"/><path d="M160,240L334,240M328.7,237.1L334,240L328.7,242.9" stroke-width="3" class="u"/><g fill="currentColor" stroke="none" font-size="12"><text x="8" y="28" font-weight="700">start</text><text x="8" y="72" font-weight="700">1 Denature</text><text x="8" y="87" font-size="11">about 94 °C</text><text x="8" y="142" font-weight="700">2 Anneal</text><text x="8" y="157" font-size="11">about 55 °C</text><text x="219" y="154" text-anchor="middle" font-size="11">primers</text><text x="8" y="220" font-weight="700">3 Extend</text><text x="8" y="235" font-size="11">about 72 °C</text><text x="219" y="232" text-anchor="middle" font-size="11">new strands</text></g>
</svg>
<figcaption>In the first cycle the new strands run past the target. The primers fix one end only.</figcaption>
</figure>

1. Every cycle doubles the molecules, so there are $2^n$ of them, with $2\times2^n$ strands.
2. The **2 original strands** are never destroyed. In each cycle each of them is copied once.
3. A copy of an original starts at a primer and runs on past the other end of the target. Call it a *long* strand. So 2 long strands are made in every cycle: $2n$ after $n$ cycles.
4. A copy of a long strand starts at the other primer and stops where the long strand began. It has **exactly the target length**. A copy of such a strand has that length too.
5. The strands of exactly the target length are therefore the rest:

$$2\times2^n-2n-2$$

6. Now pair them up. After the last cycle the 2 originals are paired with 2 new long strands, and the other $2n-2$ long strands with short ones. That spoils $2+(2n-2)=2n$ molecules.

$$\boxed{2^n-2n}$$

| Cycles n | All 2ⁿ | Not exact 2n | Exact |
|---|---|---|---|
| 1 | 2 | 2 | 0 |
| 2 | 4 | 4 | 0 |
| 3 | 8 | 6 | 2 |
| 4 | 16 | 8 | 8 |
| 10 | 1024 | 20 | 1004 |

**Check:** the first exact molecules appear after the third cycle: 2 of 8. After 30 cycles only 60 molecules in a billion are too long, which is why the gel shows one sharp band.

**Marks examiners look for:** doubling, originals copied once a cycle, $2n$, the subtraction, one check.

## Famous problem: Where are the scissors’ marks?

A ring of 5000 base pairs is cut three times, in three tubes, and each is run on a gel.

- Enzyme **A** alone: one band, 5000.
- Enzyme **B** alone: two bands, 2000 and 3000.
- **A and B** together: three bands, 800, 2000 and 2200.

Draw the ring and mark the sites. Is there only one answer?

<details><summary>Our worked solution</summary>

1. In a ring, the number of pieces equals the number of cuts. So A cuts **once** and B cuts **twice**.
2. The two B sites are 2000 apart one way round and 3000 the other way.
3. With both enzymes the 2000 piece is still there. The 3000 piece is gone, and $800+2200=3000$. So the A site lies **inside the 3000 piece**, 800 from one end.
4. From **which** end? The gel cannot say.

<figure class="fig" id="sheet-maps">
<svg viewBox="0 0 344 166" role="img" aria-label="Two possible maps of a ring with two sites for enzyme B and one for enzyme A" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<circle cx="86" cy="76" r="46" stroke-width="2.4"/><path d="M86.0,37.0L86.0,22.0" stroke-width="2.4"/><path d="M108.9,107.6L117.7,119.7" stroke-width="2.4"/><path d="M53.1,55.1L40.4,47.1" stroke-width="2.4" stroke="#E0B400"/><circle cx="258" cy="76" r="46" stroke-width="2.4"/><path d="M258.0,37.0L258.0,22.0" stroke-width="2.4"/><path d="M280.9,107.6L289.7,119.7" stroke-width="2.4"/><path d="M243.6,112.3L238.1,126.2" stroke-width="2.4" stroke="#E0B400"/><g fill="currentColor" stroke="none" font-size="12"><text x="86" y="15" text-anchor="middle" font-weight="700">B</text><text x="124.206" y="132.586" text-anchor="middle" font-weight="700">B</text><text x="31.1187" y="45.1713" text-anchor="middle" font-weight="700">A</text><text x="258" y="15" text-anchor="middle" font-weight="700">B</text><text x="296.206" y="132.586" text-anchor="middle" font-weight="700">B</text><text x="234.072" y="140.435" text-anchor="middle" font-weight="700">A</text><text x="86" y="160" text-anchor="middle">map 1</text><text x="258" y="160" text-anchor="middle">map 2</text></g>
</svg>
<figcaption>Both rings give the same three gels. Map 2 is map 1 seen in a mirror.</figcaption>
</figure>

5. One more site outside this symmetry, for a third enzyme whose place is known, settles it.

Before DNA could be read letter by letter, maps such as that of pBR322 were made in this way.

</details>

## Famous problem: Will the scissors cut our gene too?

The growth hormone gene piece has 600 base pairs. EcoRI cuts at GAATTC. If the bases came in random order, what is the chance that the gene has **no** EcoRI site, so that the enzyme leaves it whole?

<details><summary>Our worked solution</summary>

1. Chance that six given places spell GAATTC: $\left(\tfrac14\right)^6=\tfrac1{4096}$.
2. A site can begin at $600-6+1=595$ places.
3. Chance of no site at any of them:

$$\left(1-\tfrac1{4096}\right)^{595}\approx0.86$$

4. So about **6 genes in 7** of this size escape. For the seventh, choose another enzyme: more than 900 are known.
5. A gene of 6000 base pairs would escape only about once in 4 times ($0.86^{10}\approx0.23$). Long genes are harder to clone whole.

</details>

## Famous problem: The molar concentration of your DNA

The textbook asks for the molar concentration of human DNA in a human cell. A body cell has 46 chromosomes, each **one DNA molecule**. Take a round cell 12.4 micrometres wide, a volume of 1000 cubic micrometres.

<details><summary>Our worked solution</summary>

1. Moles of DNA molecules:

$$\frac{46}{6.022\times10^{23}}=7.6\times10^{-23}\text{ mol}$$

2. Volume: 1000 cubic micrometres $=10^{-12}$ litre.
3. Concentration:

$$\frac{7.6\times10^{-23}}{10^{-12}}=\boxed{7.6\times10^{-11}\text{ M}}$$

4. That is **76 picomolar**. The salt in the cell, about 0.15 M, is some two billion times more concentrated.
5. The answer depends on the cell volume you take, so state it. The number of molecules, 46, does not change.

Yet these 46 molecules, end to end, would be about 2 metres long. **Few molecules, each enormous:** that is why cutting them to size came first in this chapter.

</details>
