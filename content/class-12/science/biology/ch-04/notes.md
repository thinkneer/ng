# Ch 4 · Principles of Inheritance and Variation

You carry two copies of nearly every gene, one from each parent. Your parents carry two each as well, but each gave you only one. Which one was left to chance. So almost every problem here is one question: **two carried, one given: which one?**

:::tip You need from earlier
- **Meiosis:** homologous chromosomes separate in meiosis I, so each gamete is haploid (Class 11, Cell Cycle and Cell Division).
- **Dominant and recessive traits** at first look (Class 10, Heredity).
- **Selfing, crossing, emasculation and bagging** (Class 12, Ch 1).
- **Independent events:** multiply their probabilities, $\tfrac34\times\tfrac14=\tfrac{3}{16}$ (Class 12 Maths, Ch 13).
:::

*Read alongside NCERT Biology, Chapter 4 (in your textbook, or [ncert.nic.in/textbook/pdf/lebo104.pdf](https://ncert.nic.in/textbook/pdf/lebo104.pdf)). Each section below names the NCERT section, figures and questions it explains.*

## A family that looks impossible

*NCERT chapter opening*

```ng-figure
id: ch04-family
title: A family with four puzzles
svg:
<svg viewBox="0 4 344 178" role="img" aria-label="Family tree: father, mother, daughter Meera and son Arjun" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M88,46H256M172,46V104M88,104H256M88,104V124M256,104V124"/><rect x="56" y="30" width="32" height="32" class="uf" fill-opacity="0.35" stroke="currentColor"/><circle cx="272" cy="46" r="16" class="uf" fill-opacity="0.35" stroke="currentColor"/><circle cx="88" cy="140" r="16" class="uf" fill-opacity="0.08" stroke="currentColor"/><rect x="240" y="124" width="32" height="32" class="uf" fill-opacity="0.75" stroke="currentColor"/>
<g fill="currentColor" stroke="none" font-size="12"><text x="72" y="20" text-anchor="middle" font-weight="700">Father</text><text x="272" y="20" text-anchor="middle" font-weight="700">Mother</text><text x="72" y="80" text-anchor="middle">group B</text><text x="272" y="80" text-anchor="middle">group A</text><text x="72" y="94" text-anchor="middle" font-size="11">sees red and green</text><text x="272" y="94" text-anchor="middle" font-size="11">sees red and green</text><text x="110" y="134" font-weight="700">Meera</text><text x="110" y="149">group O</text><text x="88" y="176" text-anchor="middle" font-size="11">much lighter</text><text x="278" y="134" font-weight="700">Arjun</text><text x="278" y="149">AB</text><text x="256" y="176" text-anchor="middle" font-size="11">darker, colour-blind</text></g>
</svg>
caption: An imagined family. The tint of each shape is the shade of the skin.
part: 72, 46 | Father | Blood group B, ordinary colour vision, middling skin.
part: 272, 46 | Mother | Blood group A, ordinary colour vision, middling skin.
part: 88, 140 | Meera | Group O, though neither parent is O.
part: 256, 140 | Arjun | Group AB and colour-blind, though his parents see every colour.
```

Meera is group O, and neither parent is. Arjun cannot tell red from green, and both parents can. One is lighter than both parents, the other darker. Nothing is wrong. By the last page you will write down what each parent carried and what each gave.

**[[Inheritance|inheritance]]** is the passing of characters from parent to progeny. **[[Variation|variation]]** is how far progeny differ from their parents. Farmers used both long before anyone understood them: cattle such as the Sahiwal of Punjab were bred by choosing which animals would mate.

```ng-explain
id: ch04-family-guess
prompt: Before reading on, write your guess on paper: how can two parents who are not group O have a child who is?
lines: 2
answer: Each parent could be carrying something that does not show. If both gave that hidden copy, the child has two of it, and now it shows. The rest of the chapter makes this exact.
```

**In one breath:** Inheritance passes characters on; variation is how progeny differ. Parents can carry, and give, what they do not show.

## Why peas, and why count?

*NCERT 4.1 · Figures 4.1, 4.2 · Table 4.1 · Exercise Q1*

Gregor Mendel crossed garden peas for seven years (1856–1863). Peas suited him well (Exercise Q1):

- many characters come in **two clear, opposite forms**, with nothing in between;
- the flower **self-pollinates**, so pure lines are easy to keep;
- it can still be **cross-pollinated by hand**;
- it grows quickly and gives **many seeds**.

<aside class="discovery discovery--story" id="story-mendel"><span class="discovery__kicker">True story · Brno, 1856 to 1900</span><b class="discovery__title">The monk whose paper slept for 34 years</b>
<svg class="story__strip" viewBox="0 0 360 144" role="img" aria-label="Three panels: a pea pod with yellow peas; tally marks and the ratio 3 to 1; a book from 1866 with an arrow to 1900" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><g transform="translate(4,4)"><rect x="0" y="0" width="113" height="104" rx="10" stroke-width="1.5"/><path d="M14,60 Q56,22 100,48 Q58,80 14,60 Z"/><circle cx="34" cy="54" r="7" fill="#E0B400" stroke="currentColor" stroke-width="1.5"/><circle cx="52" cy="50" r="7" fill="#E0B400" stroke="currentColor" stroke-width="1.5"/><circle cx="70" cy="50" r="7" fill="#E0B400" stroke="currentColor" stroke-width="1.5"/><circle cx="86" cy="52" r="7" fill="#E0B400" stroke="currentColor" stroke-width="1.5"/></g><text x="60.5" y="123" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">1856–63: about</text><text x="60.5" y="137" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">28,000 plants</text><g transform="translate(123,4)"><rect x="0" y="0" width="113" height="104" rx="10" stroke-width="1.5"/><text x="56" y="50" font-size="26" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">3 : 1</text><path d="M22,70 v16 M28,70 v16 M34,70 v16 M40,70 v16 M18,80 L44,74 M64,70 v16 M70,70 v16 M76,70 v16" class="u"/></g><text x="179.5" y="123" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">He counts and</text><text x="179.5" y="137" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">finds ratios</text><g transform="translate(242,4)"><rect x="0" y="0" width="113" height="104" rx="10" stroke-width="1.5"/><path d="M12,34 h34 v44 h-34 Z M16,34 v44" /><text x="29" y="60" font-size="10" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1866</text><path d="M50,56 H66 M60,50 L66,56 L60,62"/><path d="M70,34 h34 v44 h-34 Z M74,34 v44" class="u"/><text x="87" y="60" font-size="10" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1900</text></g><text x="298.5" y="123" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">Ignored, then</text><text x="298.5" y="137" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">rediscovered</text></svg>
<p>Gregor Mendel was a friar at St Thomas's Abbey in Brno (then Brünn, in the Austrian Empire). He failed the exam to become a certified science teacher, twice. In the abbey garden he grew and counted peas instead: about 28,000 plants between 1856 and 1863, noting every tall and dwarf, round and wrinkled seed.</p>
<p>He read his results to the town's natural history society in 1865 and printed them in 1866. Hardly anyone saw what they meant, and in 1868 he became abbot and had little time left for science. He died in 1884. In 1900 three botanists, Hugo de Vries, Carl Correns and Erich von Tschermak, found his paper while doing similar work, and saw that the monk had got there 34 years before them.</p>
<p class="story__myth"><b>Myth check:</b> Some say his numbers are "too perfect" to be real; the statistician R. A. Fisher raised this in 1936. Historians still argue about it, but nobody doubts the laws: they have been confirmed in millions of crosses since.</p>
<p class="discovery__why"><b>Why it matters here:</b> Mendel's method is the method of this chapter: true-breeding lines, one pair of traits at a time, big samples and ratios.</p></aside>

He began with 14 **[[true-breeding|true-breeding]]** varieties, in seven pairs. A true-breeding line, selfed again and again, keeps showing the same trait. He took **large samples**, used **statistics** for the first time in biology, and checked several generations.

```ng-steps
id: ch04-pea-cross
title: How to cross two pea plants
svg:
<svg viewBox="0 6 344 186" role="img" aria-label="Crossing two pea plants by hand in five steps" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<g data-step="1"><path d="M34,110C20,60 50,34 80,40C110,34 140,60 126,110" class="uf" fill-opacity="0.12" stroke="currentColor"/><path d="M70,128C66,112 72,104 78,100L78,66H82L82,100C88,104 94,112 90,128Z" fill="currentColor" fill-opacity="0.12"/><circle cx="80" cy="63" r="5" fill="currentColor" fill-opacity="0.3"/><path d="M66,122C56,100 56,90 58,78M94,122C104,100 104,90 102,78"/><ellipse cx="58" cy="74" rx="5" ry="7" class="uf" fill-opacity="0.7" stroke="currentColor"/><ellipse cx="102" cy="74" rx="5" ry="7" class="uf" fill-opacity="0.7" stroke="currentColor"/><path d="M34,110Q80,142 126,110M80,128V146"/><path d="M218,110C204,60 234,34 264,40C294,34 324,60 310,110" class="uf" fill-opacity="0.12" stroke="currentColor"/><path d="M254,128C250,112 256,104 262,100L262,66H266L266,100C272,104 278,112 274,128Z" fill="currentColor" fill-opacity="0.12"/><circle cx="264" cy="63" r="5" fill="currentColor" fill-opacity="0.3"/><path d="M250,122C240,100 240,90 242,78M278,122C288,100 288,90 286,78"/><ellipse cx="242" cy="74" rx="5" ry="7" class="uf" fill-opacity="0.7" stroke="currentColor"/><ellipse cx="286" cy="74" rx="5" ry="7" class="uf" fill-opacity="0.7" stroke="currentColor"/><path d="M218,110Q264,142 310,110M264,128V146"/><g fill="currentColor" stroke="none" font-size="12"><text x="80" y="22" text-anchor="middle">Mother plant: tall</text><text x="264" y="22" text-anchor="middle">Father plant: dwarf</text></g></g><g data-step="2"><path d="M50,66L66,82M66,66L50,82M94,66L110,82M110,66L94,82" stroke="#E0B400" stroke-width="3"/></g><g data-step="3"><path d="M240,64C200,30 130,28 90,56" class="flow" stroke="#E0B400" stroke-width="2.4"/><circle cx="76" cy="56" r="2.6" fill="#E0B400" stroke-width="0.7"/><circle cx="80" cy="54" r="2.6" fill="#E0B400" stroke-width="0.7"/><circle cx="85" cy="57" r="2.6" fill="#E0B400" stroke-width="0.7"/><circle cx="240" cy="66" r="2.6" fill="#E0B400" stroke-width="0.7"/><circle cx="244" cy="62" r="2.6" fill="#E0B400" stroke-width="0.7"/></g><g data-step="4"><path d="M22,34H138L130,136Q80,150 30,136Z" fill="currentColor" fill-opacity="0.08" stroke-dasharray="5 4"/><path d="M66,140H94" stroke-width="3"/></g><g data-step="5"><path d="M46,176Q80,156 118,172Q82,194 46,176Z" class="uf" fill-opacity="0.3" stroke="currentColor"/><circle cx="64" cy="174" r="5" fill="#E0B400" fill-opacity="0.8"/><circle cx="78" cy="174" r="5" fill="#E0B400" fill-opacity="0.8"/><circle cx="92" cy="174" r="5" fill="#E0B400" fill-opacity="0.8"/><g fill="currentColor" stroke="none" font-size="12"><text x="130" y="178">Seeds of the cross: sow them</text></g></g>
</svg>
step: Choose two true-breeding plants that differ in **one** character.
step: **Emasculate** the mother flower: remove its anthers while it is still a bud.
step: **Dust** its stigma with pollen from the father plant.
step: **Bag** the flower, so that no other pollen can reach it.
step: Collect the **seeds**, sow them, and count the F1 plants.
```

```ng-fill
id: ch04-seven-traits
title: Mendel's seven pairs
cols: Character | Dominant | Recessive
row: Stem height | tall | [[dwarf]]
row: Flower colour | [[violet]] | white
row: Flower position | [[axial]] | terminal
row: Pod shape | inflated | [[constricted]]
row: Pod colour | [[green]] | yellow
row: Seed shape | [[round]] | wrinkled
row: Seed colour | [[yellow]] | green
```

:::tip Green or yellow?
Opposite ways: **green** pod but **yellow** seed is dominant.
:::

**In one breath:** Peas: contrasting traits, selfing or crossing at will, many seeds. Mendel used true-breeding lines, seven pairs, large samples and statistics.

## The trait that came back

*NCERT 4.2 · Figure 4.3*

```ng-figure
id: ch04-generations
title: Tall and dwarf through four generations
svg:
<svg viewBox="0 4 344 322" role="img" aria-label="Tall and dwarf pea plants through four generations" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M130,62V16M130,55q-5,-7 -10,-3q4,5 10,3M130,46q5,-7 10,-3q-4,5 -10,3M130,37q-5,-7 -10,-3q4,5 10,3M130,28q5,-7 10,-3q-4,5 -10,3" class="u" stroke-width="1.4"/><circle cx="130" cy="14" r="2.6" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><path d="M214,62V44M214,55q-5,-7 -10,-3q4,5 10,3" class="u" stroke-width="1.4"/><circle cx="214" cy="42" r="2.6" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><path d="M130,142V98M130,135q-5,-7 -10,-3q4,5 10,3M130,126q5,-7 10,-3q-4,5 -10,3M130,117q-5,-7 -10,-3q4,5 10,3M130,108q5,-7 10,-3q-4,5 -10,3" class="u" stroke-width="1.4"/><circle cx="130" cy="96" r="2.6" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><path d="M158,142V98M158,135q-5,-7 -10,-3q4,5 10,3M158,126q5,-7 10,-3q-4,5 -10,3M158,117q-5,-7 -10,-3q4,5 10,3M158,108q5,-7 10,-3q-4,5 -10,3" class="u" stroke-width="1.4"/><circle cx="158" cy="96" r="2.6" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><path d="M186,142V98M186,135q-5,-7 -10,-3q4,5 10,3M186,126q5,-7 10,-3q-4,5 -10,3M186,117q-5,-7 -10,-3q4,5 10,3M186,108q5,-7 10,-3q-4,5 -10,3" class="u" stroke-width="1.4"/><circle cx="186" cy="96" r="2.6" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><path d="M214,142V98M214,135q-5,-7 -10,-3q4,5 10,3M214,126q5,-7 10,-3q-4,5 -10,3M214,117q-5,-7 -10,-3q4,5 10,3M214,108q5,-7 10,-3q-4,5 -10,3" class="u" stroke-width="1.4"/><circle cx="214" cy="96" r="2.6" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><path d="M76,222V178M76,215q-5,-7 -10,-3q4,5 10,3M76,206q5,-7 10,-3q-4,5 -10,3M76,197q-5,-7 -10,-3q4,5 10,3M76,188q5,-7 10,-3q-4,5 -10,3" class="u" stroke-width="1.4"/><circle cx="76" cy="176" r="2.6" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><path d="M150,222V178M150,215q-5,-7 -10,-3q4,5 10,3M150,206q5,-7 10,-3q-4,5 -10,3M150,197q-5,-7 -10,-3q4,5 10,3M150,188q5,-7 10,-3q-4,5 -10,3" class="u" stroke-width="1.4"/><circle cx="150" cy="176" r="2.6" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><path d="M206,222V178M206,215q-5,-7 -10,-3q4,5 10,3M206,206q5,-7 10,-3q-4,5 -10,3M206,197q-5,-7 -10,-3q4,5 10,3M206,188q5,-7 10,-3q-4,5 -10,3" class="u" stroke-width="1.4"/><circle cx="206" cy="176" r="2.6" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><path d="M296,222V204M296,215q-5,-7 -10,-3q4,5 10,3" class="u" stroke-width="1.4"/><circle cx="296" cy="202" r="2.6" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><path d="M76,244L76,258M78.9,252.7L76,258L73.1,252.7"/><path d="M150,244L150,258M152.9,252.7L150,258L147.1,252.7"/><path d="M206,244L206,258M208.9,252.7L206,258L203.1,252.7"/><path d="M296,244L296,258M298.9,252.7L296,258L293.1,252.7"/><path d="M64,304V272M64,297q-5,-7 -10,-3q4,5 10,3M64,288q5,-7 10,-3q-4,5 -10,3M64,279q-5,-7 -10,-3q4,5 10,3" class="u" stroke-width="1.4"/><circle cx="64" cy="270" r="2.6" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><path d="M76,304V272M76,297q-5,-7 -10,-3q4,5 10,3M76,288q5,-7 10,-3q-4,5 -10,3M76,279q-5,-7 -10,-3q4,5 10,3" class="u" stroke-width="1.4"/><circle cx="76" cy="270" r="2.6" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><path d="M88,304V272M88,297q-5,-7 -10,-3q4,5 10,3M88,288q5,-7 10,-3q-4,5 -10,3M88,279q-5,-7 -10,-3q4,5 10,3" class="u" stroke-width="1.4"/><circle cx="88" cy="270" r="2.6" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><path d="M132,304V272M132,297q-5,-7 -10,-3q4,5 10,3M132,288q5,-7 10,-3q-4,5 -10,3M132,279q-5,-7 -10,-3q4,5 10,3" class="u" stroke-width="1.4"/><circle cx="132" cy="270" r="2.6" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><path d="M144,304V272M144,297q-5,-7 -10,-3q4,5 10,3M144,288q5,-7 10,-3q-4,5 -10,3M144,279q-5,-7 -10,-3q4,5 10,3" class="u" stroke-width="1.4"/><circle cx="144" cy="270" r="2.6" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><path d="M156,304V272M156,297q-5,-7 -10,-3q4,5 10,3M156,288q5,-7 10,-3q-4,5 -10,3M156,279q-5,-7 -10,-3q4,5 10,3" class="u" stroke-width="1.4"/><circle cx="156" cy="270" r="2.6" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><path d="M168,304V291M168,297q-5,-7 -10,-3q4,5 10,3" class="u" stroke-width="1.4"/><circle cx="168" cy="289" r="2.6" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><path d="M188,304V272M188,297q-5,-7 -10,-3q4,5 10,3M188,288q5,-7 10,-3q-4,5 -10,3M188,279q-5,-7 -10,-3q4,5 10,3" class="u" stroke-width="1.4"/><circle cx="188" cy="270" r="2.6" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><path d="M200,304V272M200,297q-5,-7 -10,-3q4,5 10,3M200,288q5,-7 10,-3q-4,5 -10,3M200,279q-5,-7 -10,-3q4,5 10,3" class="u" stroke-width="1.4"/><circle cx="200" cy="270" r="2.6" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><path d="M212,304V272M212,297q-5,-7 -10,-3q4,5 10,3M212,288q5,-7 10,-3q-4,5 -10,3M212,279q-5,-7 -10,-3q4,5 10,3" class="u" stroke-width="1.4"/><circle cx="212" cy="270" r="2.6" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><path d="M224,304V291M224,297q-5,-7 -10,-3q4,5 10,3" class="u" stroke-width="1.4"/><circle cx="224" cy="289" r="2.6" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><path d="M284,304V291M284,297q-5,-7 -10,-3q4,5 10,3" class="u" stroke-width="1.4"/><circle cx="284" cy="289" r="2.6" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><path d="M296,304V291M296,297q-5,-7 -10,-3q4,5 10,3" class="u" stroke-width="1.4"/><circle cx="296" cy="289" r="2.6" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><path d="M308,304V291M308,297q-5,-7 -10,-3q4,5 10,3" class="u" stroke-width="1.4"/><circle cx="308" cy="289" r="2.6" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><path d="M8,88H336M8,166H336" stroke-opacity="0.2"/>
<g fill="currentColor" stroke="none" font-size="12"><text x="4" y="46" font-weight="700">P</text><text x="172" y="50" text-anchor="middle">×</text><text x="130" y="78" text-anchor="middle">TT</text><text x="214" y="78" text-anchor="middle">tt</text><text x="4" y="126" font-weight="700">F1</text><text x="172" y="158" text-anchor="middle">all Tt</text><text x="4" y="206" font-weight="700">F2</text><text x="76" y="238" text-anchor="middle">TT</text><text x="150" y="238" text-anchor="middle">Tt</text><text x="206" y="238" text-anchor="middle">Tt</text><text x="296" y="238" text-anchor="middle">tt</text><text x="4" y="292" font-weight="700">F3</text><text x="76" y="320" text-anchor="middle" font-size="11">all tall</text><text x="178" y="320" text-anchor="middle" font-size="11">3 : 1 again</text><text x="296" y="320" text-anchor="middle" font-size="11">all dwarf</text></g>
</svg>
caption: Every plant below F1 comes from selfing the plant above it.
part: 214, 56 | Dwarf parent | True-breeding: tt.
part: 158, 124 | F1 | All tall. The dwarf trait has gone from sight.
part: 296, 214 | Dwarf in F2 | One quarter of F2. The trait is back, unchanged.
part: 56, 200 | Pure tall in F2 | One in three of the tall plants. It breeds true.
part: 178, 296 | F3 from a hybrid | Selfed, a Tt plant gives 3 : 1 again.
```

Mendel crossed tall with dwarf. All the first generation (**F1**) were tall. He let them self-pollinate, and in the second generation (**F2**) about **one quarter were dwarf**. None was of middle height. The other six pairs did the same.

The dwarf trait had been carried through F1, unseen, and came back whole. So whatever carries a trait is a separate unit that does not blend.

Real counts are never exact: Mendel had 787 tall and 277 dwarf plants, 2.84 : 1. Hence his large samples.

Selfing F2 told him more. Dwarf plants gave only dwarfs. Of the **tall** ones, about one in three gave only tall plants; the other two gave 3 : 1 again.

```ng-numerical
id: ch04-f2-dwarf
title: Counting dwarf plants in F2
question: A cross between true-breeding tall (TT) and dwarf (tt) pea plants gives tall F1 plants, which are selfed. If {{N}} F2 plants are raised, how many are expected to be dwarf?
var: N | 400 | 1200 | 40
answer: N/4
unit: plants
dp: 0
tol: 1
step: F2 phenotypic ratio = 3 tall : 1 dwarf, so dwarf = $\tfrac14$ of F2.
step: Dwarf $=\tfrac14\times{{N}}=$ **{{N/4:0}} plants**; tall $={{3*N/4:0}}$.
```

**In one breath:** F1 all tall; F2 3 tall : 1 dwarf, with no blending. In F3 dwarfs breed true, and only one tall plant in three does.

## Two carried, one given

*NCERT 4.2 · Figure 4.4 · Exercise Q2, Q6*

Mendel's **factors** are our **[[genes|gene]]**. Give each word its place:

- **[[Alleles|allele]]** are the slightly different forms of one gene: T and t.
- **[[Homozygous|homozygous]]** means two alike (TT or tt); **[[heterozygous]]** means two different (Tt).
- The **[[genotype]]** is what is carried (Tt). The **[[phenotype]]** is what is seen (tall).
- The allele that shows in Tt is **[[dominant|dominant-allele]]**; the hidden one is **[[recessive|recessive-allele]]**.

When a Tt plant makes [[gametes|gamete]] by [[meiosis]], the two alleles separate, and each gamete gets one. Half carry T and half carry t. The British geneticist Reginald Punnett drew a grid to show every way they can meet: the **[[Punnett square|punnett-square]]**.

```ng-figure
id: ch04-monohybrid-cross
title: Monohybrid cross: tall × dwarf
svg:
<svg viewBox="0 0 340 226" role="img" aria-label="Monohybrid cross chart from parents to F2 Punnett square" fill="none" stroke="currentColor">
<path stroke-width="1.6" d="M110,110H230V210H110ZM170,110V210M110,160H230"/>
<rect class="uf" x="171" y="161" width="58" height="48" fill-opacity="0.25" stroke="none"/>
<path stroke-width="0.8" d="M100,24L148,40M240,24L192,40M160,54V64M180,54V64M170,84V96"/>
<circle cx="160" cy="46" r="9"/><circle cx="180" cy="46" r="9"/>
<g fill="currentColor" stroke="none" font-size="11"><text x="4" y="20">P</text><text x="60" y="20">TT (tall)</text><text x="160" y="20">×</text><text x="210" y="20">tt (dwarf)</text><text x="4" y="50">Gametes</text><text x="156" y="50">T</text><text x="177" y="50">t</text><text x="4" y="80">F1</text><text x="146" y="80">Tt (all tall)</text><text x="4" y="164">F2</text><text x="40" y="164">Tt × Tt</text><text x="136" y="105">T</text><text x="197" y="105">t</text><text x="96" y="140">T</text><text x="96" y="190">t</text><text x="128" y="140">TT</text><text x="190" y="140">Tt</text><text x="128" y="190">Tt</text><text x="192" y="190">tt</text><text x="240" y="132">3 tall : 1 dwarf</text><text x="240" y="152">1 TT : 2 Tt : 1 tt</text></g>
</svg>
caption: Monohybrid cross: F1 is all tall; selfing F1 gives F2 3 tall : 1 dwarf (phenotype) and 1 TT : 2 Tt : 1 tt (genotype).
part: 38, 16 | Parents (P) | True-breeding tall TT and dwarf tt.
part: 208, 46 | Gametes | Each parent gives one allele per gamete: T or t (segregation).
part: 246, 76 | F1 generation | All Tt and tall: the law of dominance.
part: 216, 200 | Dwarf in F2 | tt: the recessive trait reappears in a quarter of F2.
part: 290, 174 | F2 ratios | Phenotype 3 : 1, genotype 1 : 2 : 1.
```

```ng-fill
id: ch04-punnett-monohybrid
title: Fill the Punnett square for Tt × Tt
cols: ♀ \ ♂ | T | t
row: **T** | [[TT (tall)]] | [[Tt (tall)]]
row: **t** | [[Tt (tall)]] | [[tt (dwarf)]]
```

Multiplying the chances gives the same result:

$$\left(\tfrac12T+\tfrac12t\right)^2=\tfrac14TT+\tfrac12Tt+\tfrac14tt$$

So the genotypes are **1 : 2 : 1** and the phenotypes **3 : 1**.

```ng-draw
id: ch04-draw-monohybrid
title: Write out the monohybrid cross chart
svg: ref: notes#ch04-monohybrid-cross
time: 4
```

:::tip One letter, two sizes
Write T and t, never T and d, or nobody can tell that they are alleles of one gene.
:::

**In one breath:** Two carried, one given, chance ½. Tt × Tt: genotype 1 : 2 : 1, phenotype 3 : 1.

## Ask the plant what it hides

*NCERT 4.2 · Figure 4.5 · Exercise Q5*

A violet-flowered pea may be VV or Vv. You cannot tell by looking. So cross it with a partner that can hide nothing, the recessive **vv**: a **[[test cross|test-cross]]**. Each offspring then shows exactly what the unknown plant gave.

```ng-figure
id: ch04-testcross
title: The test cross
svg:
<svg viewBox="0 8 344 220" role="img" aria-label="Two test crosses: a violet plant that is VV and one that is Vv, each crossed with white" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<g transform="translate(52,46) scale(1.0)"><path class="uf" fill-opacity="0.75" stroke="currentColor" d="M0,4C-18,2 -20,-18 -8,-19C-4,-19 -1,-16 0,-13C1,-16 4,-19 8,-19C20,-18 18,2 0,4Z"/><path class="uf" fill-opacity="0.75" stroke="currentColor" d="M0,4C-10,4 -11,-8 -5,-9C-1,-9 1,-9 5,-9C11,-8 10,4 0,4Z"/><path d="M0,4V13" /></g><g transform="translate(120,46) scale(1.0)"><path class="uf" fill-opacity="0.03" stroke="currentColor" d="M0,4C-18,2 -20,-18 -8,-19C-4,-19 -1,-16 0,-13C1,-16 4,-19 8,-19C20,-18 18,2 0,4Z"/><path class="uf" fill-opacity="0.03" stroke="currentColor" d="M0,4C-10,4 -11,-8 -5,-9C-1,-9 1,-9 5,-9C11,-8 10,4 0,4Z"/><path d="M0,4V13" /></g><path d="M150,44L180,44M174.7,41.1L180,44L174.7,46.9"/><g transform="translate(204,46) scale(0.85)"><path class="uf" fill-opacity="0.75" stroke="currentColor" d="M0,4C-18,2 -20,-18 -8,-19C-4,-19 -1,-16 0,-13C1,-16 4,-19 8,-19C20,-18 18,2 0,4Z"/><path class="uf" fill-opacity="0.75" stroke="currentColor" d="M0,4C-10,4 -11,-8 -5,-9C-1,-9 1,-9 5,-9C11,-8 10,4 0,4Z"/><path d="M0,4V13" /></g><g transform="translate(240,46) scale(0.85)"><path class="uf" fill-opacity="0.75" stroke="currentColor" d="M0,4C-18,2 -20,-18 -8,-19C-4,-19 -1,-16 0,-13C1,-16 4,-19 8,-19C20,-18 18,2 0,4Z"/><path class="uf" fill-opacity="0.75" stroke="currentColor" d="M0,4C-10,4 -11,-8 -5,-9C-1,-9 1,-9 5,-9C11,-8 10,4 0,4Z"/><path d="M0,4V13" /></g><g transform="translate(276,46) scale(0.85)"><path class="uf" fill-opacity="0.75" stroke="currentColor" d="M0,4C-18,2 -20,-18 -8,-19C-4,-19 -1,-16 0,-13C1,-16 4,-19 8,-19C20,-18 18,2 0,4Z"/><path class="uf" fill-opacity="0.75" stroke="currentColor" d="M0,4C-10,4 -11,-8 -5,-9C-1,-9 1,-9 5,-9C11,-8 10,4 0,4Z"/><path d="M0,4V13" /></g><g transform="translate(312,46) scale(0.85)"><path class="uf" fill-opacity="0.75" stroke="currentColor" d="M0,4C-18,2 -20,-18 -8,-19C-4,-19 -1,-16 0,-13C1,-16 4,-19 8,-19C20,-18 18,2 0,4Z"/><path class="uf" fill-opacity="0.75" stroke="currentColor" d="M0,4C-10,4 -11,-8 -5,-9C-1,-9 1,-9 5,-9C11,-8 10,4 0,4Z"/><path d="M0,4V13" /></g><g transform="translate(52,170) scale(1.0)"><path class="uf" fill-opacity="0.75" stroke="currentColor" d="M0,4C-18,2 -20,-18 -8,-19C-4,-19 -1,-16 0,-13C1,-16 4,-19 8,-19C20,-18 18,2 0,4Z"/><path class="uf" fill-opacity="0.75" stroke="currentColor" d="M0,4C-10,4 -11,-8 -5,-9C-1,-9 1,-9 5,-9C11,-8 10,4 0,4Z"/><path d="M0,4V13" /></g><g transform="translate(120,170) scale(1.0)"><path class="uf" fill-opacity="0.03" stroke="currentColor" d="M0,4C-18,2 -20,-18 -8,-19C-4,-19 -1,-16 0,-13C1,-16 4,-19 8,-19C20,-18 18,2 0,4Z"/><path class="uf" fill-opacity="0.03" stroke="currentColor" d="M0,4C-10,4 -11,-8 -5,-9C-1,-9 1,-9 5,-9C11,-8 10,4 0,4Z"/><path d="M0,4V13" /></g><path d="M150,168L180,168M174.7,165.1L180,168L174.7,170.9"/><g transform="translate(204,170) scale(0.85)"><path class="uf" fill-opacity="0.75" stroke="currentColor" d="M0,4C-18,2 -20,-18 -8,-19C-4,-19 -1,-16 0,-13C1,-16 4,-19 8,-19C20,-18 18,2 0,4Z"/><path class="uf" fill-opacity="0.75" stroke="currentColor" d="M0,4C-10,4 -11,-8 -5,-9C-1,-9 1,-9 5,-9C11,-8 10,4 0,4Z"/><path d="M0,4V13" /></g><g transform="translate(240,170) scale(0.85)"><path class="uf" fill-opacity="0.03" stroke="currentColor" d="M0,4C-18,2 -20,-18 -8,-19C-4,-19 -1,-16 0,-13C1,-16 4,-19 8,-19C20,-18 18,2 0,4Z"/><path class="uf" fill-opacity="0.03" stroke="currentColor" d="M0,4C-10,4 -11,-8 -5,-9C-1,-9 1,-9 5,-9C11,-8 10,4 0,4Z"/><path d="M0,4V13" /></g><g transform="translate(276,170) scale(0.85)"><path class="uf" fill-opacity="0.75" stroke="currentColor" d="M0,4C-18,2 -20,-18 -8,-19C-4,-19 -1,-16 0,-13C1,-16 4,-19 8,-19C20,-18 18,2 0,4Z"/><path class="uf" fill-opacity="0.75" stroke="currentColor" d="M0,4C-10,4 -11,-8 -5,-9C-1,-9 1,-9 5,-9C11,-8 10,4 0,4Z"/><path d="M0,4V13" /></g><g transform="translate(312,170) scale(0.85)"><path class="uf" fill-opacity="0.03" stroke="currentColor" d="M0,4C-18,2 -20,-18 -8,-19C-4,-19 -1,-16 0,-13C1,-16 4,-19 8,-19C20,-18 18,2 0,4Z"/><path class="uf" fill-opacity="0.03" stroke="currentColor" d="M0,4C-10,4 -11,-8 -5,-9C-1,-9 1,-9 5,-9C11,-8 10,4 0,4Z"/><path d="M0,4V13" /></g><path d="M8,116H336" stroke-opacity="0.3"/>
<g fill="currentColor" stroke="none" font-size="12"><text x="52" y="76" text-anchor="middle" font-weight="700">VV</text><text x="86" y="50" text-anchor="middle">×</text><text x="120" y="76" text-anchor="middle" font-weight="700">vv</text><text x="204" y="74" text-anchor="middle">Vv</text><text x="240" y="74" text-anchor="middle">Vv</text><text x="276" y="74" text-anchor="middle">Vv</text><text x="312" y="74" text-anchor="middle">Vv</text><text x="258" y="96" text-anchor="middle" font-weight="700">all violet</text><text x="86" y="96" text-anchor="middle">If it is VV</text><text x="52" y="200" text-anchor="middle" font-weight="700">Vv</text><text x="86" y="174" text-anchor="middle">×</text><text x="120" y="200" text-anchor="middle" font-weight="700">vv</text><text x="204" y="198" text-anchor="middle">Vv</text><text x="240" y="198" text-anchor="middle">vv</text><text x="276" y="198" text-anchor="middle">Vv</text><text x="312" y="198" text-anchor="middle">vv</text><text x="258" y="220" text-anchor="middle" font-weight="700">half violet, half white</text><text x="86" y="220" text-anchor="middle">If it is Vv</text></g>
</svg>
caption: The same violet flower, two possible answers.
part: 29, 40 | The plant being tested | Violet: VV or Vv?
part: 142, 26 | The tester | Homozygous recessive, vv. It gives only v.
part: 258, 24 | All violet | The unknown gave V every time: it is VV.
part: 222, 150 | A white flower | One is enough. The unknown gave a v, so it is Vv.
```

One white offspring **proves** Vv. All violet suggests VV, but a Vv plant could give V many times by luck. The chance halves with every seedling:

```ng-graph
id: ch04-how-many-seedlings
title: Can a hybrid fool you?
x: seedlings raised | 0 | 12
y: chance fooled (%) | 0 | 100
curve: chance that no recessive appears | 100*p^x
slider: p | share showing dominant | 0.50 | 0.75 | 0.25 | 0.50
preset: Test cross | p=0.5
preset: Selfing instead | p=0.75
note: With 7 test-cross seedlings the chance of being fooled is below 1 %. If the plant is selfed instead, you need 17.
```

```ng-fill
id: ch04-test-cross-read
title: Read the result
cols: Offspring | The tested plant is
row: 40 violet, 0 white | [[VV]]
row: 21 violet, 19 white | [[Vv]]
row: 5 violet, 1 white | [[Vv: one white proves it]]
row: 3 violet, 0 white | [[not certain: 1 in 8 by luck]]
```

**In one breath:** Test cross = unknown dominant × homozygous recessive. All dominant: homozygous; 1 : 1: heterozygous.

## Two laws from one cross

*NCERT 4.2.1, 4.2.2 · Exercise Q2, Q4*

**Law of dominance.** (i) Characters are controlled by discrete units called **factors**. (ii) Factors occur in **pairs**. (iii) In a **dissimilar pair**, one member (dominant) masks the other (recessive). So F1 shows one parental trait only, and F2 is 3 : 1.

**Law of segregation.** The two alleles of a pair **do not blend**. They separate when gametes form, so a gamete receives **only one** of them. A homozygote makes one kind of gamete; a heterozygote makes two kinds, in equal numbers.

The first law has exceptions, as you will see. The second is simply what meiosis does.

```ng-fill
id: ch04-pairs-of-words
title: Pairs of words the exam asks you to separate
cols: Pair | The difference
row: Dominant / recessive | [[shows in a heterozygote / hidden in it]]
row: Homozygous / heterozygous | [[one kind of gamete / two kinds]]
row: Monohybrid / dihybrid | [[one gene followed / two genes followed]]
row: Genotype / phenotype | [[alleles carried / trait seen]]
```

**In one breath:** In an unlike pair one allele masks the other. Alleles separate, unblended, one to a gamete.

## When the hybrid is pink

*NCERT 4.2.2.1 · Figure 4.6 · Exercise Q13(b)*

In the snapdragon (dog flower, *Antirrhinum*), red (RR) × white (rr) gives a **pink** F1 (Rr). R is not completely dominant over r. This is **[[incomplete dominance|incomplete-dominance]]**.

```ng-figure
id: ch04-snapdragon
title: Red, pink and white snapdragons
svg:
<svg viewBox="0 8 344 230" role="img" aria-label="Red and white snapdragons give pink; selfed pink gives one red, two pink, one white" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<g transform="translate(110,40) scale(1.1)"><path class="uf" fill-opacity="0.95" stroke="currentColor" d="M0,4C-18,2 -20,-18 -8,-19C-4,-19 -1,-16 0,-13C1,-16 4,-19 8,-19C20,-18 18,2 0,4Z"/><path class="uf" fill-opacity="0.95" stroke="currentColor" d="M0,4C-10,4 -11,-8 -5,-9C-1,-9 1,-9 5,-9C11,-8 10,4 0,4Z"/><path d="M0,4V13" /></g><g transform="translate(234,40) scale(1.1)"><path class="uf" fill-opacity="0.02" stroke="currentColor" d="M0,4C-18,2 -20,-18 -8,-19C-4,-19 -1,-16 0,-13C1,-16 4,-19 8,-19C20,-18 18,2 0,4Z"/><path class="uf" fill-opacity="0.02" stroke="currentColor" d="M0,4C-10,4 -11,-8 -5,-9C-1,-9 1,-9 5,-9C11,-8 10,4 0,4Z"/><path d="M0,4V13" /></g><g transform="translate(172,110) scale(1.1)"><path class="uf" fill-opacity="0.42" stroke="currentColor" d="M0,4C-18,2 -20,-18 -8,-19C-4,-19 -1,-16 0,-13C1,-16 4,-19 8,-19C20,-18 18,2 0,4Z"/><path class="uf" fill-opacity="0.42" stroke="currentColor" d="M0,4C-10,4 -11,-8 -5,-9C-1,-9 1,-9 5,-9C11,-8 10,4 0,4Z"/><path d="M0,4V13" /></g><path d="M110,64L160,90M234,64L184,90" stroke-opacity="0.5"/><g transform="translate(76,184) scale(1.1)"><path class="uf" fill-opacity="0.95" stroke="currentColor" d="M0,4C-18,2 -20,-18 -8,-19C-4,-19 -1,-16 0,-13C1,-16 4,-19 8,-19C20,-18 18,2 0,4Z"/><path class="uf" fill-opacity="0.95" stroke="currentColor" d="M0,4C-10,4 -11,-8 -5,-9C-1,-9 1,-9 5,-9C11,-8 10,4 0,4Z"/><path d="M0,4V13" /></g><g transform="translate(140,184) scale(1.1)"><path class="uf" fill-opacity="0.42" stroke="currentColor" d="M0,4C-18,2 -20,-18 -8,-19C-4,-19 -1,-16 0,-13C1,-16 4,-19 8,-19C20,-18 18,2 0,4Z"/><path class="uf" fill-opacity="0.42" stroke="currentColor" d="M0,4C-10,4 -11,-8 -5,-9C-1,-9 1,-9 5,-9C11,-8 10,4 0,4Z"/><path d="M0,4V13" /></g><g transform="translate(204,184) scale(1.1)"><path class="uf" fill-opacity="0.42" stroke="currentColor" d="M0,4C-18,2 -20,-18 -8,-19C-4,-19 -1,-16 0,-13C1,-16 4,-19 8,-19C20,-18 18,2 0,4Z"/><path class="uf" fill-opacity="0.42" stroke="currentColor" d="M0,4C-10,4 -11,-8 -5,-9C-1,-9 1,-9 5,-9C11,-8 10,4 0,4Z"/><path d="M0,4V13" /></g><g transform="translate(268,184) scale(1.1)"><path class="uf" fill-opacity="0.02" stroke="currentColor" d="M0,4C-18,2 -20,-18 -8,-19C-4,-19 -1,-16 0,-13C1,-16 4,-19 8,-19C20,-18 18,2 0,4Z"/><path class="uf" fill-opacity="0.02" stroke="currentColor" d="M0,4C-10,4 -11,-8 -5,-9C-1,-9 1,-9 5,-9C11,-8 10,4 0,4Z"/><path d="M0,4V13" /></g><path d="M172,148L172,160M174.9,154.7L172,160L169.1,154.7"/>
<g fill="currentColor" stroke="none" font-size="12"><text x="4" y="40" font-weight="700">P</text><text x="4" y="110" font-weight="700">F1</text><text x="4" y="186" font-weight="700">F2</text><text x="110" y="72" text-anchor="end" font-weight="700">RR</text><text x="240" y="72" font-weight="700">rr</text><text x="172" y="142" text-anchor="middle">all Rr, pink</text><text x="172" y="44" text-anchor="middle">×</text><text x="70" y="30" text-anchor="middle">red</text><text x="278" y="30" text-anchor="middle">white</text><text x="76" y="214" text-anchor="middle" font-weight="700">RR</text><text x="140" y="214" text-anchor="middle" font-weight="700">Rr</text><text x="204" y="214" text-anchor="middle" font-weight="700">Rr</text><text x="268" y="214" text-anchor="middle" font-weight="700">rr</text><text x="76" y="230" text-anchor="middle">1 red</text><text x="172" y="230" text-anchor="middle">2 pink</text><text x="268" y="230" text-anchor="middle">1 white</text></g>
</svg>
caption: Tint stands for colour: full for red, half for pink.
part: 132, 38 | Red parent | RR.
part: 211, 38 | White parent | rr.
part: 196, 104 | F1 | Rr: between the two parents.
part: 53, 180 | Red in F2 | Red comes back in full: nothing was blended.
part: 292, 180 | White in F2 | White comes back too.
```

Did the colours blend like paint? Self the pink plants: F2 is **1 red : 2 pink : 1 white**. Pure red and white return, so the alleles never blended. Only the *flower* was in between.

The colour shows the genotype, so the phenotypic ratio **equals** the genotypic ratio.

```ng-fill
id: ch04-pink-crosses
title: Cross the pink one
cols: Cross | Offspring
row: pink × pink | [[1 red : 2 pink : 1 white]]
row: pink × white | [[1 pink : 1 white]]
row: pink × red | [[1 red : 1 pink]]
row: red × white | [[all pink]]
```

**In one breath:** Heterozygote in between (pink); F2 1 : 2 : 1 for both phenotype and genotype; alleles never blend.

## What makes an allele dominant?

*NCERT 4.2.2.1, 4.2.2.2*

A gene often carries the information for an **[[enzyme]]**. A changed allele may make an enzyme that works as well, one that does not work, or none.

In the last two cases everything depends on the usual allele. When **one good copy is enough**, the heterozygote looks normal: the usual allele is dominant and the changed one recessive. Recessive usually means *silent*, not weak or rare.

```ng-figure
id: ch04-starch
title: One gene, two answers
svg:
<svg viewBox="0 8 344 214" role="img" aria-label="One gene for starch in pea seeds: seed shape shows dominance, grain size shows incomplete dominance" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M70,96H336M70,96V14"/><rect x="92" y="20" width="40" height="76" class="uf" fill-opacity="0.55" stroke="currentColor"/><rect x="176" y="58" width="40" height="38" class="uf" fill-opacity="0.55" stroke="currentColor"/><rect x="260" y="91" width="40" height="5" class="uf" fill-opacity="0.55" stroke="currentColor"/><path d="M70,74H336" stroke="#E0B400" stroke-width="2.2" stroke-dasharray="6 4"/><circle cx="112" cy="136" r="13" class="uf" fill-opacity="0.2" stroke="currentColor"/><circle cx="102" cy="184" r="8" fill="currentColor" fill-opacity="0.25" stroke-width="1"/><circle cx="121" cy="181" r="8" fill="currentColor" fill-opacity="0.25" stroke-width="1"/><circle cx="112" cy="195" r="8" fill="currentColor" fill-opacity="0.25" stroke-width="1"/><circle cx="196" cy="136" r="13" class="uf" fill-opacity="0.2" stroke="currentColor"/><circle cx="186" cy="184" r="5.5" fill="currentColor" fill-opacity="0.25" stroke-width="1"/><circle cx="205" cy="181" r="5.5" fill="currentColor" fill-opacity="0.25" stroke-width="1"/><circle cx="196" cy="195" r="5.5" fill="currentColor" fill-opacity="0.25" stroke-width="1"/><path d="M267,134q2,-10 9,-8q6,-6 10,1q9,1 6,8q4,8 -5,9q-6,7 -11,0q-10,0 -9,-10ZM275,130q4,4 2,9M283,131q3,3 1,8" class="uf" fill-opacity="0.2" stroke="currentColor"/><circle cx="270" cy="184" r="3" fill="currentColor" fill-opacity="0.25" stroke-width="1"/><circle cx="289" cy="181" r="3" fill="currentColor" fill-opacity="0.25" stroke-width="1"/><circle cx="280" cy="195" r="3" fill="currentColor" fill-opacity="0.25" stroke-width="1"/>
<g fill="currentColor" stroke="none" font-size="12"><text x="4" y="30" font-size="11">Starch</text><text x="4" y="44" font-size="11">made</text><text x="112" y="112" text-anchor="middle" font-weight="700">BB</text><text x="196" y="112" text-anchor="middle" font-weight="700">Bb</text><text x="280" y="112" text-anchor="middle" font-weight="700">bb</text><text x="228" y="52" font-size="11">enough for</text><text x="228" y="66" font-size="11">a round seed</text><text x="4" y="140">Seed</text><text x="4" y="186">Starch</text><text x="4" y="200">grains</text><text x="112" y="164" text-anchor="middle">round</text><text x="112" y="216" text-anchor="middle">large</text><text x="196" y="164" text-anchor="middle">round</text><text x="196" y="216" text-anchor="middle">in between</text><text x="280" y="164" text-anchor="middle">wrinkled</text><text x="280" y="216" text-anchor="middle">small</text></g>
</svg>
caption: Allele B makes starch well, b poorly. Heights are a simple model.
part: 112, 40 | BB | Two good copies: most starch, large grains.
part: 196, 86 | Bb | One good copy: less starch, but above the gold line.
part: 172, 138 | Round seed | Bb looks just like BB: B is dominant for seed shape.
part: 172, 188 | Grains in between | Bb is midway: incomplete dominance for grain size.
```

One gene controls starch in pea seeds. For **shape**, round is dominant. For **starch grains**, the hybrid is in between. So dominance is not fixed in an allele: it depends on the gene product **and on the phenotype we look at**.

```ng-explain
id: ch04-dominance-meaning
prompt: A friend says, "B is dominant, full stop." Correct them in three lines, using the pea seed.
lines: 3
answer: For seed shape Bb is round like BB, so B is dominant. For starch grain size Bb is intermediate, so the same allele shows incomplete dominance. Dominance depends on the product and on the phenotype chosen, not on the allele alone.
```

**In one breath:** Dominant usually means one working copy is enough. It depends on the phenotype you look at.

## Both at once: blood groups

*NCERT 4.2.2.2 · Table 4.2 · Exercise Q12, Q13(a)*

Red blood cells carry sugar polymers on their surface. Gene *I* decides which. It has **three alleles**: $I^A$ and $I^B$ make slightly different sugars, and $i$ makes none.

```ng-figure
id: ch04-abo-cells
title: Four blood groups on the cell surface
svg:
<svg viewBox="0 8 344 270" role="img" aria-label="Red blood cells of groups A, B, AB and O with their surface sugars" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<circle cx="90" cy="60" r="30" fill="currentColor" fill-opacity="0.06"/><circle cx="90" cy="60" r="14" fill="currentColor" fill-opacity="0.05" stroke-width="0.8"/><path d="M120.0,60.0L128.0,60.0" stroke-width="1.2"/><circle cx="132.0" cy="60.0" r="4.2" class="uf" fill-opacity="0.9" stroke-width="1" stroke="currentColor"/><path d="M114.3,77.6L120.7,82.3" stroke-width="1.2"/><circle cx="124.0" cy="84.7" r="4.2" class="uf" fill-opacity="0.9" stroke-width="1" stroke="currentColor"/><path d="M99.3,88.5L101.7,96.1" stroke-width="1.2"/><circle cx="103.0" cy="99.9" r="4.2" class="uf" fill-opacity="0.9" stroke-width="1" stroke="currentColor"/><path d="M80.7,88.5L78.3,96.1" stroke-width="1.2"/><circle cx="77.0" cy="99.9" r="4.2" class="uf" fill-opacity="0.9" stroke-width="1" stroke="currentColor"/><path d="M65.7,77.6L59.3,82.3" stroke-width="1.2"/><circle cx="56.0" cy="84.7" r="4.2" class="uf" fill-opacity="0.9" stroke-width="1" stroke="currentColor"/><path d="M60.0,60.0L52.0,60.0" stroke-width="1.2"/><circle cx="48.0" cy="60.0" r="4.2" class="uf" fill-opacity="0.9" stroke-width="1" stroke="currentColor"/><path d="M65.7,42.4L59.3,37.7" stroke-width="1.2"/><circle cx="56.0" cy="35.3" r="4.2" class="uf" fill-opacity="0.9" stroke-width="1" stroke="currentColor"/><path d="M80.7,31.5L78.3,23.9" stroke-width="1.2"/><circle cx="77.0" cy="20.1" r="4.2" class="uf" fill-opacity="0.9" stroke-width="1" stroke="currentColor"/><path d="M99.3,31.5L101.7,23.9" stroke-width="1.2"/><circle cx="103.0" cy="20.1" r="4.2" class="uf" fill-opacity="0.9" stroke-width="1" stroke="currentColor"/><path d="M114.3,42.4L120.7,37.7" stroke-width="1.2"/><circle cx="124.0" cy="35.3" r="4.2" class="uf" fill-opacity="0.9" stroke-width="1" stroke="currentColor"/><circle cx="254" cy="60" r="30" fill="currentColor" fill-opacity="0.06"/><circle cx="254" cy="60" r="14" fill="currentColor" fill-opacity="0.05" stroke-width="0.8"/><path d="M284.0,60.0L292.0,60.0" stroke-width="1.2"/><rect x="292.0" y="56.0" width="8" height="8" fill="#E0B400" stroke-width="1" stroke="currentColor"/><path d="M278.3,77.6L284.7,82.3" stroke-width="1.2"/><rect x="284.0" y="80.7" width="8" height="8" fill="#E0B400" stroke-width="1" stroke="currentColor"/><path d="M263.3,88.5L265.7,96.1" stroke-width="1.2"/><rect x="263.0" y="95.9" width="8" height="8" fill="#E0B400" stroke-width="1" stroke="currentColor"/><path d="M244.7,88.5L242.3,96.1" stroke-width="1.2"/><rect x="237.0" y="95.9" width="8" height="8" fill="#E0B400" stroke-width="1" stroke="currentColor"/><path d="M229.7,77.6L223.3,82.3" stroke-width="1.2"/><rect x="216.0" y="80.7" width="8" height="8" fill="#E0B400" stroke-width="1" stroke="currentColor"/><path d="M224.0,60.0L216.0,60.0" stroke-width="1.2"/><rect x="208.0" y="56.0" width="8" height="8" fill="#E0B400" stroke-width="1" stroke="currentColor"/><path d="M229.7,42.4L223.3,37.7" stroke-width="1.2"/><rect x="216.0" y="31.3" width="8" height="8" fill="#E0B400" stroke-width="1" stroke="currentColor"/><path d="M244.7,31.5L242.3,23.9" stroke-width="1.2"/><rect x="237.0" y="16.1" width="8" height="8" fill="#E0B400" stroke-width="1" stroke="currentColor"/><path d="M263.3,31.5L265.7,23.9" stroke-width="1.2"/><rect x="263.0" y="16.1" width="8" height="8" fill="#E0B400" stroke-width="1" stroke="currentColor"/><path d="M278.3,42.4L284.7,37.7" stroke-width="1.2"/><rect x="284.0" y="31.3" width="8" height="8" fill="#E0B400" stroke-width="1" stroke="currentColor"/><circle cx="90" cy="188" r="30" fill="currentColor" fill-opacity="0.06"/><circle cx="90" cy="188" r="14" fill="currentColor" fill-opacity="0.05" stroke-width="0.8"/><path d="M120.0,188.0L128.0,188.0" stroke-width="1.2"/><circle cx="132.0" cy="188.0" r="4.2" class="uf" fill-opacity="0.9" stroke-width="1" stroke="currentColor"/><path d="M114.3,205.6L120.7,210.3" stroke-width="1.2"/><rect x="120.0" y="208.7" width="8" height="8" fill="#E0B400" stroke-width="1" stroke="currentColor"/><path d="M99.3,216.5L101.7,224.1" stroke-width="1.2"/><circle cx="103.0" cy="227.9" r="4.2" class="uf" fill-opacity="0.9" stroke-width="1" stroke="currentColor"/><path d="M80.7,216.5L78.3,224.1" stroke-width="1.2"/><rect x="73.0" y="223.9" width="8" height="8" fill="#E0B400" stroke-width="1" stroke="currentColor"/><path d="M65.7,205.6L59.3,210.3" stroke-width="1.2"/><circle cx="56.0" cy="212.7" r="4.2" class="uf" fill-opacity="0.9" stroke-width="1" stroke="currentColor"/><path d="M60.0,188.0L52.0,188.0" stroke-width="1.2"/><rect x="44.0" y="184.0" width="8" height="8" fill="#E0B400" stroke-width="1" stroke="currentColor"/><path d="M65.7,170.4L59.3,165.7" stroke-width="1.2"/><circle cx="56.0" cy="163.3" r="4.2" class="uf" fill-opacity="0.9" stroke-width="1" stroke="currentColor"/><path d="M80.7,159.5L78.3,151.9" stroke-width="1.2"/><rect x="73.0" y="144.1" width="8" height="8" fill="#E0B400" stroke-width="1" stroke="currentColor"/><path d="M99.3,159.5L101.7,151.9" stroke-width="1.2"/><circle cx="103.0" cy="148.1" r="4.2" class="uf" fill-opacity="0.9" stroke-width="1" stroke="currentColor"/><path d="M114.3,170.4L120.7,165.7" stroke-width="1.2"/><rect x="120.0" y="159.3" width="8" height="8" fill="#E0B400" stroke-width="1" stroke="currentColor"/><circle cx="254" cy="188" r="30" fill="currentColor" fill-opacity="0.06"/><circle cx="254" cy="188" r="14" fill="currentColor" fill-opacity="0.05" stroke-width="0.8"/><circle cx="146" cy="266" r="4.2" class="uf" fill-opacity="0.9" stroke-width="1" stroke="currentColor"/><rect x="208" y="262" width="8" height="8" fill="#E0B400" stroke-width="1" stroke="currentColor"/>
<g fill="currentColor" stroke="none" font-size="12"><text x="90" y="65" text-anchor="middle" font-size="14" font-weight="700">A</text><text x="90" y="122" text-anchor="middle">IᴬIᴬ, Iᴬi</text><text x="254" y="65" text-anchor="middle" font-size="14" font-weight="700">B</text><text x="254" y="122" text-anchor="middle">IᴮIᴮ, Iᴮi</text><text x="90" y="193" text-anchor="middle" font-size="14" font-weight="700">AB</text><text x="90" y="250" text-anchor="middle">IᴬIᴮ</text><text x="254" y="193" text-anchor="middle" font-size="14" font-weight="700">O</text><text x="254" y="250" text-anchor="middle">ii</text><text x="156" y="270">sugar A</text><text x="222" y="270">sugar B</text><text x="60" y="270">Key:</text></g>
</svg>
caption: The sugars are drawn far larger than they are.
part: 90, 86 | Group A | Sugar A only.
part: 254, 86 | Group B | Sugar B only.
part: 90, 214 | Group AB | Both sugars on every cell: co-dominance.
part: 254, 214 | Group O | Neither sugar.
```

- $I^A$ and $I^B$ are both **dominant over** $i$.
- Together, both show fully: $I^AI^B$ is group AB. This is **[[co-dominance]]**: F1 resembles **both** parents.
- A person carries only two alleles, but the population has three: **[[multiple alleles|multiple-alleles]]**. They make **six genotypes** and **four groups**.

```ng-fill
id: ch04-abo
title: ABO genotypes and blood groups
cols: Genotype | Blood group
row: $I^AI^A$, $I^Ai$ | [[A]]
row: $I^BI^B$, $I^Bi$ | [[B]]
row: [[$I^AI^B$]] | AB
row: $ii$ | [[O]]
```

Exercise Q12: the child is O, the father A, the mother B. The child is $ii$, so each parent gave an $i$: they are $I^Ai$ and $I^Bi$. Their other children can have any of the four groups. That is Meera's puzzle too.

<aside class="side-note"><b>Side note:</b> The sugars decide who can receive whose blood. A group O person has antibodies against both A and B, so A, B or AB red cells would clump in the blood vessels. O red cells carry neither sugar, so they are the ones kept ready for an emergency (O negative, because the Rh protein matters too).</aside>

```ng-compare
id: ch04-incomplete-vs-co
title: Incomplete dominance vs co-dominance
cols: Incomplete dominance | Co-dominance
row: F1 looks like | a new intermediate (blend) | both parents, side by side
row: Example | snapdragon: red × white → pink | ABO: $I^AI^B$ → blood group AB
row: F2 phenotype ratio | 1 : 2 : 1 (same as genotype) | 1 : 2 : 1 for $I^AI^B \times I^AI^B$
```

```ng-video
id: ch04-video-dominance
title: Incomplete Dominance, Codominance, Polygenic Traits, and Epistasis!
youtube: https://www.youtube.com/watch?v=YJHGfbW55l0
channel: Amoeba Sisters
note: Epistasis is not in your syllabus, so skip that part. Then draw the snapdragon F2 square and write under it why its two ratios are the same.
```

**In one breath:** ABO: three alleles, six genotypes, four groups. $I^A$ and $I^B$ are dominant over $i$ and co-dominant with each other.

## Two characters at once

*NCERT 4.3 · Figure 4.7 · Exercise Q7*

Next Mendel crossed round yellow (RRYY) with wrinkled green (rryy). F1 was all round yellow (RrYy). Selfed, it gave seeds of four kinds:

```ng-figure
id: ch04-dihybrid-square
title: Sixteen boxes of a dihybrid cross
svg:
<svg viewBox="0 2 344 256" role="img" aria-label="Sixteen boxes of a dihybrid cross with the seeds drawn: nine round yellow, three round green, three wrinkled yellow, one wrinkled green" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="66" y="40" width="60" height="46" fill="none" stroke-width="0.8" stroke="currentColor"/><circle cx="96" cy="56" r="10" fill="#E0B400" fill-opacity="0.8" stroke-width="1.2"/><rect x="126" y="40" width="60" height="46" fill="none" stroke-width="0.8" stroke="currentColor"/><circle cx="156" cy="56" r="10" fill="#E0B400" fill-opacity="0.8" stroke-width="1.2"/><rect x="186" y="40" width="60" height="46" fill="none" stroke-width="0.8" stroke="currentColor"/><circle cx="216" cy="56" r="10" fill="#E0B400" fill-opacity="0.8" stroke-width="1.2"/><rect x="246" y="40" width="60" height="46" fill="none" stroke-width="0.8" stroke="currentColor"/><circle cx="276" cy="56" r="10" fill="#E0B400" fill-opacity="0.8" stroke-width="1.2"/><rect x="66" y="86" width="60" height="46" fill="none" stroke-width="0.8" stroke="currentColor"/><circle cx="96" cy="102" r="10" fill="#E0B400" fill-opacity="0.8" stroke-width="1.2"/><rect x="126" y="86" width="60" height="46" fill="none" stroke-width="0.8" stroke="currentColor"/><circle cx="156" cy="102" r="10" fill="currentColor" fill-opacity="0.22" stroke-width="1.2"/><rect x="186" y="86" width="60" height="46" fill="none" stroke-width="0.8" stroke="currentColor"/><circle cx="216" cy="102" r="10" fill="#E0B400" fill-opacity="0.8" stroke-width="1.2"/><rect x="246" y="86" width="60" height="46" fill="none" stroke-width="0.8" stroke="currentColor"/><circle cx="276" cy="102" r="10" fill="currentColor" fill-opacity="0.22" stroke-width="1.2"/><rect x="66" y="132" width="60" height="46" fill="none" stroke-width="0.8" stroke="currentColor"/><circle cx="96" cy="148" r="10" fill="#E0B400" fill-opacity="0.8" stroke-width="1.2"/><rect x="126" y="132" width="60" height="46" fill="none" stroke-width="0.8" stroke="currentColor"/><circle cx="156" cy="148" r="10" fill="#E0B400" fill-opacity="0.8" stroke-width="1.2"/><rect x="186" y="132" width="60" height="46" fill="none" stroke-width="0.8" stroke="currentColor"/><path d="M206,146.5q1.5 -7.7 6.9 -6.2q4.6 -4.6 7.7 0.8q6.9 0.8 4.6 6.2q3.1 6.2 -3.8 6.9q-4.6 5.4 -8.5 0.0q-7.7 0.0 -6.9 -7.7ZM212.2,143.4q3.1 3.1 1.5 6.9" stroke-width="1.2" fill="#E0B400" fill-opacity="0.8"/><rect x="246" y="132" width="60" height="46" fill="none" stroke-width="0.8" stroke="currentColor"/><path d="M266,146.5q1.5 -7.7 6.9 -6.2q4.6 -4.6 7.7 0.8q6.9 0.8 4.6 6.2q3.1 6.2 -3.8 6.9q-4.6 5.4 -8.5 0.0q-7.7 0.0 -6.9 -7.7ZM272.2,143.4q3.1 3.1 1.5 6.9" stroke-width="1.2" fill="#E0B400" fill-opacity="0.8"/><rect x="66" y="178" width="60" height="46" fill="none" stroke-width="0.8" stroke="currentColor"/><circle cx="96" cy="194" r="10" fill="#E0B400" fill-opacity="0.8" stroke-width="1.2"/><rect x="126" y="178" width="60" height="46" fill="none" stroke-width="0.8" stroke="currentColor"/><circle cx="156" cy="194" r="10" fill="currentColor" fill-opacity="0.22" stroke-width="1.2"/><rect x="186" y="178" width="60" height="46" fill="none" stroke-width="0.8" stroke="currentColor"/><path d="M206,192.5q1.5 -7.7 6.9 -6.2q4.6 -4.6 7.7 0.8q6.9 0.8 4.6 6.2q3.1 6.2 -3.8 6.9q-4.6 5.4 -8.5 0.0q-7.7 0.0 -6.9 -7.7ZM212.2,189.4q3.1 3.1 1.5 6.9" stroke-width="1.2" fill="#E0B400" fill-opacity="0.8"/><rect x="246" y="178" width="60" height="46" fill="none" stroke-width="0.8" stroke="currentColor"/><path d="M266,192.5q1.5 -7.7 6.9 -6.2q4.6 -4.6 7.7 0.8q6.9 0.8 4.6 6.2q3.1 6.2 -3.8 6.9q-4.6 5.4 -8.5 0.0q-7.7 0.0 -6.9 -7.7ZM272.2,189.4q3.1 3.1 1.5 6.9" stroke-width="1.2" fill="currentColor" fill-opacity="0.22"/><circle cx="84" cy="242" r="10" fill="#E0B400" fill-opacity="0.8" stroke-width="1.2"/><circle cx="146" cy="242" r="10" fill="currentColor" fill-opacity="0.22" stroke-width="1.2"/><path d="M198,240.5q1.5 -7.7 6.9 -6.2q4.6 -4.6 7.7 0.8q6.9 0.8 4.6 6.2q3.1 6.2 -3.8 6.9q-4.6 5.4 -8.5 0.0q-7.7 0.0 -6.9 -7.7ZM204.2,237.4q3.1 3.1 1.5 6.9" stroke-width="1.2" fill="#E0B400" fill-opacity="0.8"/><path d="M260,240.5q1.5 -7.7 6.9 -6.2q4.6 -4.6 7.7 0.8q6.9 0.8 4.6 6.2q3.1 6.2 -3.8 6.9q-4.6 5.4 -8.5 0.0q-7.7 0.0 -6.9 -7.7ZM266.2,237.4q3.1 3.1 1.5 6.9" stroke-width="1.2" fill="currentColor" fill-opacity="0.22"/>
<g fill="currentColor" stroke="none" font-size="12"><text x="96" y="34" text-anchor="middle" font-weight="700">RY</text><text x="58" y="68" text-anchor="end" font-weight="700">RY</text><text x="96" y="80" text-anchor="middle" font-size="11">RRYY</text><text x="156" y="80" text-anchor="middle" font-size="11">RRYy</text><text x="216" y="80" text-anchor="middle" font-size="11">RrYY</text><text x="276" y="80" text-anchor="middle" font-size="11">RrYy</text><text x="156" y="34" text-anchor="middle" font-weight="700">Ry</text><text x="58" y="114" text-anchor="end" font-weight="700">Ry</text><text x="96" y="126" text-anchor="middle" font-size="11">RRYy</text><text x="156" y="126" text-anchor="middle" font-size="11">RRyy</text><text x="216" y="126" text-anchor="middle" font-size="11">RrYy</text><text x="276" y="126" text-anchor="middle" font-size="11">Rryy</text><text x="216" y="34" text-anchor="middle" font-weight="700">rY</text><text x="58" y="160" text-anchor="end" font-weight="700">rY</text><text x="96" y="172" text-anchor="middle" font-size="11">RrYY</text><text x="156" y="172" text-anchor="middle" font-size="11">RrYy</text><text x="216" y="172" text-anchor="middle" font-size="11">rrYY</text><text x="276" y="172" text-anchor="middle" font-size="11">rrYy</text><text x="276" y="34" text-anchor="middle" font-weight="700">ry</text><text x="58" y="206" text-anchor="end" font-weight="700">ry</text><text x="96" y="218" text-anchor="middle" font-size="11">RrYy</text><text x="156" y="218" text-anchor="middle" font-size="11">Rryy</text><text x="216" y="218" text-anchor="middle" font-size="11">rrYy</text><text x="276" y="218" text-anchor="middle" font-size="11">rryy</text><text x="186" y="16" text-anchor="middle" font-size="11">pollen of RrYy</text><text x="4" y="24" font-size="11">eggs</text><text x="100" y="246" font-weight="700">9</text><text x="162" y="246" font-weight="700">3</text><text x="224" y="246" font-weight="700">3</text><text x="286" y="246" font-weight="700">1</text><text x="4" y="246">Count:</text></g>
</svg>
caption: Gold seeds are yellow and grey seeds are green.
part: 74, 48 | Round yellow | 9 boxes: at least one R and at least one Y.
part: 134, 94 | Round green | 3 boxes: R with yy.
part: 194, 140 | Wrinkled yellow | 3 boxes: rr with Y.
part: 254, 186 | Wrinkled green | 1 box: rryy.
```

**9 round yellow : 3 round green : 3 wrinkled yellow : 1 wrinkled green.**

Count shape alone: 12 round, 4 wrinkled. Count colour alone: 12 yellow, 4 green. Each character still gives 3 : 1, as if the other were not there. So multiply:

$$(3:1)\times(3:1)=9:3:3:1$$

This is quicker than sixteen boxes. In Exercise Q7, TtYy × Ttyy, tall is ¾, dwarf ¼ and green ½. So tall and green is ¾ × ½ = **3/8**; dwarf and green is ¼ × ½ = **1/8**.

```ng-steps
id: ch04-dihybrid
title: The dihybrid cross, step by step
step: **P**: round yellow (RRYY) × wrinkled green (rryy); gametes RY and ry.
step: **F1**: all round yellow (RrYy).
step: F1 forms **four kinds of gametes** in equal numbers: RY, Ry, rY, ry (independent assortment).
step: A 4 × 4 Punnett square gives **16 combinations**.
step: **F2**: 9 round yellow : 3 round green : 3 wrinkled yellow : 1 wrinkled green.
```

```ng-numerical
id: ch04-f2-dihybrid
title: Counting a class in a dihybrid F2
question: Round yellow (RRYY) peas are crossed with wrinkled green (rryy), and F1 is selfed. Out of {{N}} F2 seeds, how many are expected to be round and green?
var: N | 320 | 1600 | 16
answer: 3*N/16
unit: seeds
dp: 0
tol: 1
step: F2 ratio 9 RY : 3 Ry : 3 rY : 1 ry, so round green = $\tfrac{3}{16}$.
step: Round green $=\tfrac{3}{16}\times{{N}}=$ **{{3*N/16:0}} seeds**.
```

```ng-video
id: ch04-video-dihybrid
title: Dihybrid cross and the Law of Independent Assortment | High school biology | Khan Academy
youtube: https://www.youtube.com/watch?v=ZkyX3TmmMag
channel: Khan Academy
note: Then rule your own 4 × 4 square for RrYy × RrYy, fill all 16 boxes and count 9 : 3 : 3 : 1.
```

**In one breath:** RrYy selfed: 9 : 3 : 3 : 1, which is 3 : 1 twice. Take one character at a time and multiply.

## How many kinds of gametes?

*NCERT 4.3.1 · Exercise Q3*

A gamete of RrYy takes R or r, and then Y or y with equal chance. So there are four kinds, **RY, Ry, rY and ry**, each 25 %.

This is the **[[law of independent assortment|independent-assortment]]**: when two pairs of traits are combined in a hybrid, segregation of one pair is **independent** of the other pair. In the test cross RrYy × rryy the four gametes show directly, as **1 : 1 : 1 : 1**.

Each heterozygous pair doubles the choices. With $n$ such pairs:

:::formula Kinds of gametes
$$\text{kinds of gametes}=2^n$$

$n$ = number of **heterozygous** pairs. Homozygous pairs add nothing.
:::

```ng-fill
id: ch04-gamete-count
title: Count the heterozygous pairs first
cols: Genotype | Kinds of gametes
row: Aa | [[2]]
row: AaBb | [[4]]
row: AaBBCc | [[4]]
row: AABBCC | [[1]]
row: heterozygous at 4 loci (Q3) | [[16]]
```

The F2 genotypes are nine (3 × 3), in the ratio 1 : 2 : 1 : 2 : 4 : 2 : 1 : 2 : 1, not 9 : 3 : 3 : 1.

**In one breath:** One pair separates without affecting the other. Kinds of gametes: $2^n$. Dihybrid test cross 1 : 1 : 1 : 1.

## The factors are found on chromosomes

*NCERT 4.3.2 · Figures 4.8, 4.9 · Table 4.3 · Exercise Q15*

Mendel published in 1865 and was ignored until **1900**. News travelled slowly. Units that do not blend seemed to clash with the smooth variation in nature. Mathematics in biology was new. And he could not say what his factors were made of.

In 1900 **de Vries, Correns and von Tschermak** each rediscovered his results. By 1902 microscopes had shown how [[chromosomes|chromosome]] move in meiosis. **Walter Sutton** and **Theodor Boveri** saw that they behave just as genes do. This is the **chromosomal theory of inheritance**: genes sit on chromosomes, and the two alleles of a pair sit at the same place on two [[homologous chromosomes|homologous-chromosomes]].

```ng-figure
id: ch04-assort
title: Two ways to line up
svg:
<svg viewBox="0 4 344 218" role="img" aria-label="Two ways two chromosome pairs can line up in meiosis I, giving four kinds of gametes" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<ellipse cx="88" cy="76" rx="72" ry="48"/><path d="M88,30V122" stroke-dasharray="3 4" stroke-opacity="0.5"/><rect x="67.5" y="42" width="6" height="32" rx="3" class="uf" fill-opacity="0.8" stroke="currentColor" stroke-width="1.1"/><rect x="74.5" y="42" width="6" height="32" rx="3" class="uf" fill-opacity="0.8" stroke="currentColor" stroke-width="1.1"/><rect x="95.5" y="42" width="6" height="32" rx="3" class="uf" fill-opacity="0.05" stroke="currentColor" stroke-width="1.1"/><rect x="102.5" y="42" width="6" height="32" rx="3" class="uf" fill-opacity="0.05" stroke="currentColor" stroke-width="1.1"/><rect x="67.5" y="91" width="6" height="18" rx="3" class="uf" fill-opacity="0.8" stroke="currentColor" stroke-width="1.1"/><rect x="74.5" y="91" width="6" height="18" rx="3" class="uf" fill-opacity="0.8" stroke="currentColor" stroke-width="1.1"/><rect x="95.5" y="91" width="6" height="18" rx="3" class="uf" fill-opacity="0.05" stroke="currentColor" stroke-width="1.1"/><rect x="102.5" y="91" width="6" height="18" rx="3" class="uf" fill-opacity="0.05" stroke="currentColor" stroke-width="1.1"/><path d="M68,128L52,146M57.6,144.0L52,146L53.3,140.2"/><path d="M108,128L124,146M122.7,140.2L124,146L118.4,144.0"/><circle cx="48" cy="176" r="26" fill="none"/><rect x="39" y="162" width="6" height="28" rx="3" class="uf" fill-opacity="0.8" stroke="currentColor" stroke-width="1.1"/><rect x="52" y="168" width="6" height="16" rx="3" class="uf" fill-opacity="0.8" stroke="currentColor" stroke-width="1.1"/><circle cx="128" cy="176" r="26" fill="none"/><rect x="119" y="162" width="6" height="28" rx="3" class="uf" fill-opacity="0.05" stroke="currentColor" stroke-width="1.1"/><rect x="132" y="168" width="6" height="16" rx="3" class="uf" fill-opacity="0.05" stroke="currentColor" stroke-width="1.1"/><ellipse cx="256" cy="76" rx="72" ry="48"/><path d="M256,30V122" stroke-dasharray="3 4" stroke-opacity="0.5"/><rect x="235.5" y="42" width="6" height="32" rx="3" class="uf" fill-opacity="0.8" stroke="currentColor" stroke-width="1.1"/><rect x="242.5" y="42" width="6" height="32" rx="3" class="uf" fill-opacity="0.8" stroke="currentColor" stroke-width="1.1"/><rect x="263.5" y="42" width="6" height="32" rx="3" class="uf" fill-opacity="0.05" stroke="currentColor" stroke-width="1.1"/><rect x="270.5" y="42" width="6" height="32" rx="3" class="uf" fill-opacity="0.05" stroke="currentColor" stroke-width="1.1"/><rect x="235.5" y="91" width="6" height="18" rx="3" class="uf" fill-opacity="0.05" stroke="currentColor" stroke-width="1.1"/><rect x="242.5" y="91" width="6" height="18" rx="3" class="uf" fill-opacity="0.05" stroke="currentColor" stroke-width="1.1"/><rect x="263.5" y="91" width="6" height="18" rx="3" class="uf" fill-opacity="0.8" stroke="currentColor" stroke-width="1.1"/><rect x="270.5" y="91" width="6" height="18" rx="3" class="uf" fill-opacity="0.8" stroke="currentColor" stroke-width="1.1"/><path d="M236,128L220,146M225.6,144.0L220,146L221.3,140.2"/><path d="M276,128L292,146M290.7,140.2L292,146L286.4,144.0"/><circle cx="216" cy="176" r="26" fill="none"/><rect x="207" y="162" width="6" height="28" rx="3" class="uf" fill-opacity="0.8" stroke="currentColor" stroke-width="1.1"/><rect x="220" y="168" width="6" height="16" rx="3" class="uf" fill-opacity="0.05" stroke="currentColor" stroke-width="1.1"/><circle cx="296" cy="176" r="26" fill="none"/><rect x="287" y="162" width="6" height="28" rx="3" class="uf" fill-opacity="0.05" stroke="currentColor" stroke-width="1.1"/><rect x="300" y="168" width="6" height="16" rx="3" class="uf" fill-opacity="0.8" stroke="currentColor" stroke-width="1.1"/><path d="M172,10V216" stroke-opacity="0.25"/>
<g fill="currentColor" stroke="none" font-size="12"><text x="88" y="18" text-anchor="middle" font-weight="700">Arrangement 1</text><text x="48" y="216" text-anchor="middle">RY</text><text x="128" y="216" text-anchor="middle">ry</text><text x="256" y="18" text-anchor="middle" font-weight="700">Arrangement 2</text><text x="216" y="216" text-anchor="middle">Ry</text><text x="296" y="216" text-anchor="middle">rY</text></g>
</svg>
caption: Tinted chromosomes came from one parent, white from the other.
part: 74, 58 | Long pair | Carries R on the tinted one, r on the white one.
part: 74, 100 | Short pair, arrangement 1 | Tinted beside tinted: gametes RY and ry.
part: 242, 100 | Short pair, arrangement 2 | Turned round: gametes Ry and rY.
part: 48, 176 | A gamete | One of each pair, never both.
```

Both arrangements are equally likely, so the four gametes come in equal numbers.

```ng-fill
id: ch04-chromosome-gene
title: Same behaviour, chromosome and gene
cols: Behaviour | Chromosomes | Genes
row: In the body cell | [[in pairs]] | [[in pairs]]
row: At gamete formation | [[one of each pair]] | [[one of each pair]]
row: Two different pairs | [[independent]] | [[independent]]
```

```ng-draw
id: ch04-draw-assort
title: Draw both arrangements and their gametes
svg: ref: notes#ch04-assort
time: 5
```

**In one breath:** Sutton and Boveri: genes lie on chromosomes, whose pairing and separation explain Mendel's laws.

## A fly every two weeks

*NCERT 4.3.2 · Figure 4.10 · Exercise Q9*

**Thomas Hunt Morgan** tested the theory on the fruit fly, *Drosophila melanogaster*.

```ng-figure
id: ch04-fly
title: Female and male fruit flies
svg:
<svg viewBox="0 8 344 180" role="img" aria-label="Fruit flies from above: female with a pointed striped abdomen, male with a blunt dark tip" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<g transform="translate(88,76) scale(1.35)"><path d="M-8,-16L-30,-34M-9,-8L-38,-10M-8,0L-32,20M8,-16L30,-34M9,-8L38,-10M8,0L32,20" stroke-width="1.2"/><ellipse cx="0" cy="-10" rx="11" ry="14" class="uf" fill-opacity="0.35" stroke="currentColor"/><path d="M-10,4C-16,20 -10,36 0,48C10,36 16,20 10,4Z" class="uf" fill-opacity="0.12" stroke="currentColor"/><path d="M-12,12H12M-13,20H13M-12,28H12M-8,36H8"/><path d="M-5,-10C-22,4 -26,34 -16,46C-6,44 -3,16 -3,-6ZM5,-10C22,4 26,34 16,46C6,44 3,16 3,-6Z" fill="currentColor" fill-opacity="0.05" stroke-width="1"/><ellipse cx="0" cy="-28" rx="10" ry="7" class="uf" fill-opacity="0.2" stroke="currentColor"/><circle cx="-9" cy="-28" r="4.5" fill="#E0B400" stroke-width="1"/><circle cx="9" cy="-28" r="4.5" fill="#E0B400" stroke-width="1"/></g><g transform="translate(250,76) scale(1.1)"><path d="M-8,-16L-30,-34M-9,-8L-38,-10M-8,0L-32,20M8,-16L30,-34M9,-8L38,-10M8,0L32,20" stroke-width="1.2"/><ellipse cx="0" cy="-10" rx="11" ry="14" class="uf" fill-opacity="0.35" stroke="currentColor"/><path d="M-10,4C-13,18 -10,32 0,34C10,32 13,18 10,4Z" class="uf" fill-opacity="0.12" stroke="currentColor"/><path d="M-11,20C-9,31 -5,34 0,34C5,34 9,31 11,20Z" fill="currentColor" fill-opacity="0.75"/><path d="M-11,12H11"/><path d="M-5,-10C-22,4 -26,34 -16,46C-6,44 -3,16 -3,-6ZM5,-10C22,4 26,34 16,46C6,44 3,16 3,-6Z" fill="currentColor" fill-opacity="0.05" stroke-width="1"/><ellipse cx="0" cy="-28" rx="10" ry="7" class="uf" fill-opacity="0.2" stroke="currentColor"/><circle cx="-9" cy="-28" r="4.5" fill="#E0B400" stroke-width="1"/><circle cx="9" cy="-28" r="4.5" fill="#E0B400" stroke-width="1"/></g>
<g fill="currentColor" stroke="none" font-size="12"><text x="88" y="166" text-anchor="middle" font-weight="700">Female</text><text x="88" y="181" text-anchor="middle" font-size="11">larger, pointed, striped</text><text x="250" y="166" text-anchor="middle" font-weight="700">Male</text><text x="250" y="181" text-anchor="middle" font-size="11">smaller, blunt, dark tip</text></g>
</svg>
caption: About 3 mm long in life. Not to scale.
part: 88, 102 | Female | Abdomen pointed, with stripes to the tip.
part: 250, 102 | Male | Smaller; the tip of the abdomen is blunt and dark.
part: 100, 38 | Red eye | The usual (wild type) colour. Morgan found a male with white eyes.
```

```ng-fill
id: ch04-why-drosophila
title: Why this fly?
cols: What a geneticist wants | What the fly offers
row: easy keeping | [[grows on a simple synthetic medium]]
row: quick answers | [[life cycle of about two weeks]]
row: large numbers | [[many offspring from one mating]]
row: easy sorting | [[male and female look different]]
row: traits to follow | [[many variations seen under low power]]
```

**In one breath:** *Drosophila*: easily grown, two-week cycle, many offspring, clear sexes, many variations.

## Genes that travel together

*NCERT 4.3.3 · Figure 4.11 · Exercise Q8, Q9*

What if two genes sit on the **same** chromosome? Morgan crossed yellow-bodied, white-eyed females with brown-bodied, red-eyed males, and crossed their F1 with one another. F2 was far from 9 : 3 : 3 : 1. Parental combinations were much too common.

He called the physical association of genes on a chromosome **[[linkage]]**, and the making of non-parental combinations **[[recombination]]**. New combinations do appear, because homologous chromosomes exchange pieces in meiosis. But how often depends on the genes:

```ng-figure
id: ch04-linkage
title: Of 100 gametes, how many are new?
svg:
<svg viewBox="0 4 344 230" role="img" aria-label="Of 100 gametes, about 1 is recombinant for yellow and white, about 37 for white and miniature" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="28" y="40" width="124" height="12" rx="6" class="uf" fill-opacity="0.2" stroke="currentColor"/><rect x="82.5" y="38" width="6" height="16" fill="currentColor" stroke-width="0.8" stroke="currentColor"/><rect x="91.5" y="38" width="6" height="16" fill="currentColor" stroke-width="0.8" stroke="currentColor"/><circle cx="36" cy="78" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="48" cy="78" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="60" cy="78" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="72" cy="78" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="84" cy="78" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="96" cy="78" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="108" cy="78" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="120" cy="78" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="132" cy="78" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="144" cy="78" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="36" cy="90" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="48" cy="90" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="60" cy="90" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="72" cy="90" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="84" cy="90" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="96" cy="90" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="108" cy="90" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="120" cy="90" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="132" cy="90" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="144" cy="90" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="36" cy="102" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="48" cy="102" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="60" cy="102" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="72" cy="102" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="84" cy="102" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="96" cy="102" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="108" cy="102" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="120" cy="102" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="132" cy="102" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="144" cy="102" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="36" cy="114" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="48" cy="114" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="60" cy="114" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="72" cy="114" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="84" cy="114" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="96" cy="114" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="108" cy="114" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="120" cy="114" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="132" cy="114" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="144" cy="114" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="36" cy="126" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="48" cy="126" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="60" cy="126" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="72" cy="126" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="84" cy="126" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="96" cy="126" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="108" cy="126" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="120" cy="126" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="132" cy="126" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="144" cy="126" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="36" cy="138" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="48" cy="138" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="60" cy="138" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="72" cy="138" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="84" cy="138" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="96" cy="138" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="108" cy="138" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="120" cy="138" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="132" cy="138" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="144" cy="138" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="36" cy="150" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="48" cy="150" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="60" cy="150" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="72" cy="150" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="84" cy="150" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="96" cy="150" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="108" cy="150" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="120" cy="150" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="132" cy="150" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="144" cy="150" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="36" cy="162" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="48" cy="162" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="60" cy="162" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="72" cy="162" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="84" cy="162" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="96" cy="162" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="108" cy="162" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="120" cy="162" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="132" cy="162" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="144" cy="162" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="36" cy="174" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="48" cy="174" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="60" cy="174" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="72" cy="174" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="84" cy="174" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="96" cy="174" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="108" cy="174" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="120" cy="174" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="132" cy="174" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="144" cy="174" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="36" cy="186" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="48" cy="186" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="60" cy="186" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="72" cy="186" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="84" cy="186" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="96" cy="186" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="108" cy="186" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="120" cy="186" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="132" cy="186" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="144" cy="186" r="4" fill="#E0B400" stroke-width="0.9"/><rect x="192" y="40" width="124" height="12" rx="6" class="uf" fill-opacity="0.2" stroke="currentColor"/><rect x="217.0" y="38" width="6" height="16" fill="currentColor" stroke-width="0.8" stroke="currentColor"/><rect x="285.0" y="38" width="6" height="16" fill="currentColor" stroke-width="0.8" stroke="currentColor"/><circle cx="200" cy="78" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="212" cy="78" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="224" cy="78" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="236" cy="78" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="248" cy="78" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="260" cy="78" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="272" cy="78" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="284" cy="78" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="296" cy="78" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="308" cy="78" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="200" cy="90" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="212" cy="90" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="224" cy="90" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="236" cy="90" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="248" cy="90" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="260" cy="90" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="272" cy="90" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="284" cy="90" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="296" cy="90" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="308" cy="90" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="200" cy="102" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="212" cy="102" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="224" cy="102" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="236" cy="102" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="248" cy="102" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="260" cy="102" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="272" cy="102" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="284" cy="102" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="296" cy="102" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="308" cy="102" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="200" cy="114" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="212" cy="114" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="224" cy="114" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="236" cy="114" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="248" cy="114" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="260" cy="114" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="272" cy="114" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="284" cy="114" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="296" cy="114" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="308" cy="114" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="200" cy="126" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="212" cy="126" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="224" cy="126" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="236" cy="126" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="248" cy="126" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="260" cy="126" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="272" cy="126" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="284" cy="126" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="296" cy="126" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="308" cy="126" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="200" cy="138" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="212" cy="138" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="224" cy="138" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="236" cy="138" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="248" cy="138" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="260" cy="138" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="272" cy="138" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="284" cy="138" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="296" cy="138" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="308" cy="138" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="200" cy="150" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="212" cy="150" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="224" cy="150" r="4" class="uf" fill-opacity="0.3" stroke-width="0.6" stroke="currentColor"/><circle cx="236" cy="150" r="4" fill="#E0B400" stroke-width="0.9"/><circle cx="248" cy="150" r="4" fill="#E0B400" stroke-width="0.9"/><circle cx="260" cy="150" r="4" fill="#E0B400" stroke-width="0.9"/><circle cx="272" cy="150" r="4" fill="#E0B400" stroke-width="0.9"/><circle cx="284" cy="150" r="4" fill="#E0B400" stroke-width="0.9"/><circle cx="296" cy="150" r="4" fill="#E0B400" stroke-width="0.9"/><circle cx="308" cy="150" r="4" fill="#E0B400" stroke-width="0.9"/><circle cx="200" cy="162" r="4" fill="#E0B400" stroke-width="0.9"/><circle cx="212" cy="162" r="4" fill="#E0B400" stroke-width="0.9"/><circle cx="224" cy="162" r="4" fill="#E0B400" stroke-width="0.9"/><circle cx="236" cy="162" r="4" fill="#E0B400" stroke-width="0.9"/><circle cx="248" cy="162" r="4" fill="#E0B400" stroke-width="0.9"/><circle cx="260" cy="162" r="4" fill="#E0B400" stroke-width="0.9"/><circle cx="272" cy="162" r="4" fill="#E0B400" stroke-width="0.9"/><circle cx="284" cy="162" r="4" fill="#E0B400" stroke-width="0.9"/><circle cx="296" cy="162" r="4" fill="#E0B400" stroke-width="0.9"/><circle cx="308" cy="162" r="4" fill="#E0B400" stroke-width="0.9"/><circle cx="200" cy="174" r="4" fill="#E0B400" stroke-width="0.9"/><circle cx="212" cy="174" r="4" fill="#E0B400" stroke-width="0.9"/><circle cx="224" cy="174" r="4" fill="#E0B400" stroke-width="0.9"/><circle cx="236" cy="174" r="4" fill="#E0B400" stroke-width="0.9"/><circle cx="248" cy="174" r="4" fill="#E0B400" stroke-width="0.9"/><circle cx="260" cy="174" r="4" fill="#E0B400" stroke-width="0.9"/><circle cx="272" cy="174" r="4" fill="#E0B400" stroke-width="0.9"/><circle cx="284" cy="174" r="4" fill="#E0B400" stroke-width="0.9"/><circle cx="296" cy="174" r="4" fill="#E0B400" stroke-width="0.9"/><circle cx="308" cy="174" r="4" fill="#E0B400" stroke-width="0.9"/><circle cx="200" cy="186" r="4" fill="#E0B400" stroke-width="0.9"/><circle cx="212" cy="186" r="4" fill="#E0B400" stroke-width="0.9"/><circle cx="224" cy="186" r="4" fill="#E0B400" stroke-width="0.9"/><circle cx="236" cy="186" r="4" fill="#E0B400" stroke-width="0.9"/><circle cx="248" cy="186" r="4" fill="#E0B400" stroke-width="0.9"/><circle cx="260" cy="186" r="4" fill="#E0B400" stroke-width="0.9"/><circle cx="272" cy="186" r="4" fill="#E0B400" stroke-width="0.9"/><circle cx="284" cy="186" r="4" fill="#E0B400" stroke-width="0.9"/><circle cx="296" cy="186" r="4" fill="#E0B400" stroke-width="0.9"/><circle cx="308" cy="186" r="4" fill="#E0B400" stroke-width="0.9"/>
<g fill="currentColor" stroke="none" font-size="12"><text x="82.5" y="32" text-anchor="middle" font-weight="700">y</text><text x="97.5" y="32" text-anchor="middle" font-weight="700">w</text><text x="90" y="212" text-anchor="middle" font-size="14" font-weight="700">1.3 %</text><text x="90" y="228" text-anchor="middle">tightly linked</text><text x="90" y="16" text-anchor="middle">Cross A</text><text x="220.0" y="32" text-anchor="middle" font-weight="700">w</text><text x="288.0" y="32" text-anchor="middle" font-weight="700">m</text><text x="254" y="212" text-anchor="middle" font-size="14" font-weight="700">37.2 %</text><text x="254" y="228" text-anchor="middle">loosely linked</text><text x="254" y="16" text-anchor="middle">Cross B</text></g>
</svg>
caption: y yellow body, w white eye, m miniature wing. Gold = recombinant.
part: 48, 46 | Genes y and w | Close together: an exchange seldom falls between them.
part: 254, 46 | Genes w and m | Far apart: an exchange falls between them often.
part: 144, 186 | Recombinant | About 1 in 100: tightly linked.
part: 254, 174 | Recombinants | About 37 in 100: loosely linked.
```

So with linked genes (Exercise Q8) the 9 : 3 : 3 : 1 ratio is lost: parental types are far more than expected, new types far fewer.

```ng-explain
id: ch04-linkage-exception
prompt: Which of Mendel's laws does linkage limit, and why does the other law still hold?
lines: 3
answer: It limits independent assortment, because two genes on one chromosome move together unless an exchange separates them. Segregation still holds: the two alleles of each gene are on two homologous chromosomes, which still part in meiosis.
```

```ng-video
id: ch04-video-linkage
title: Chromosomes, linkage and recombination - Part 1 | Principles of Inheritance | Biology | Khan Academy
youtube: https://www.youtube.com/watch?v=qWOdNjclHrw
channel: Khan Academy India - English
note: Then draw two genes close together and two far apart on a chromosome, and write which pair recombines more often and why.
```

**In one breath:** Genes on one chromosome are linked, so parental types are too many. White–yellow 1.3 % recombination (tight); white–miniature 37.2 % (loose).

## Recombination becomes a ruler

*NCERT 4.3.3 · Figure 4.11*

Morgan's student **Alfred Sturtevant** turned this round. If genes far apart recombine more, then recombination frequency can **measure distance**. He used it to draw the first **[[genetic map|genetic-map]]**, the order and spacing of genes on a chromosome. Such maps later helped in sequencing the human genome.

:::formula Recombination frequency
$$RF=\dfrac{\text{recombinants}}{\text{total offspring}}\times100\ \%$$

1 % is read as one unit of distance on the map.
:::

```ng-numerical
id: ch04-recombination-frequency
title: Tight or loose? Count the recombinants
question: A female fly heterozygous for two linked genes is test-crossed. The offspring are {{a}} and {{b}} of the two parental types, and {{c}} and {{d}} of the two new types. Find the recombination frequency.
var: a | 400 | 480 | 10
var: b | 400 | 480 | 10
var: c | 10 | 90 | 5
var: d | 10 | 90 | 5
let: N = a+b+c+d
answer: 100*(c+d)/N
unit: %
dp: 1
tol: 2
step: Total offspring = {{N}}; recombinants = {{c}} + {{d}} = {{c+d}}.
step: Recombination frequency = {{c+d}} ÷ {{N}} × 100 = **{{100*(c+d)/N:1}} %**.
step: Sturtevant read 1 % as one unit of distance on the map. Unlinked genes would give 50 %.
```

Three genes give 5 % for P–Q, 12 % for Q–R and 17 % for P–R. The largest distance joins the two ends, so Q is in the middle:

<figure class="fig" id="ch04-map">
<svg viewBox="0 14 344 112" role="img" aria-label="Three genes P, Q, R on a line: P to Q 5, Q to R 12, P to R 17" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M30,50H314" stroke-width="5" stroke-opacity="0.25"/><path d="M40,40V60" stroke-width="3"/><path d="M115.3,40V60" stroke-width="3"/><path d="M296,40V60" stroke-width="3"/><path d="M40,72V78H115.3V72M115.3,72V78H296V72" stroke-width="1.1"/><path d="M40,98V104H296V98" stroke="#E0B400" stroke-width="2"/>
<g fill="currentColor" stroke="none" font-size="12"><text x="40" y="32" text-anchor="middle" font-size="14" font-weight="700">P</text><text x="115.3" y="32" text-anchor="middle" font-size="14" font-weight="700">Q</text><text x="296" y="32" text-anchor="middle" font-size="14" font-weight="700">R</text><text x="78" y="92" text-anchor="middle">5 %</text><text x="206" y="92" text-anchor="middle">12 %</text><text x="168" y="120" text-anchor="middle" font-weight="700">17 %</text></g>
</svg>
<figcaption>A map from three numbers (made up). 5 + 12 = 17, so the order P, Q, R fits.</figcaption>
</figure>

**In one breath:** Recombination frequency measures distance between genes: a genetic map.

## Many genes, one trait

*NCERT 4.4*

Peas were tall or dwarf. In people, height and skin colour change smoothly. Such traits are **[[polygenic|polygenic-inheritance]]**: controlled by **three or more genes**, with the **environment** adding its share.

In a simple model of skin colour, each dominant allele of three genes adds a little pigment, so only **how many** matters. AABBCC (six) is darkest, aabbcc (none) lightest, AaBbCc (three) in between.

<figure class="fig" id="ch04-skin-colour-bars">
<svg viewBox="0 0 320 182" role="img" aria-label="Seven bars of heights 1, 6, 15, 20, 15, 6 and 1 for 0 to 6 dominant alleles" fill="none" stroke="currentColor">
<path stroke-width="1.2" d="M12,140H314"/><rect class="uf" x="20" y="135" width="34" height="5" fill-opacity="0.12"/><rect class="uf" x="62" y="110" width="34" height="30" fill-opacity="0.25"/><rect class="uf" x="104" y="65" width="34" height="75" fill-opacity="0.38"/><rect class="uf" x="146" y="40" width="34" height="100" fill-opacity="0.51"/><rect class="uf" x="188" y="65" width="34" height="75" fill-opacity="0.64"/><rect class="uf" x="230" y="110" width="34" height="30" fill-opacity="0.77"/><rect class="uf" x="272" y="135" width="34" height="5" fill-opacity="0.90"/>
<g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="37" y="129">1</text><text x="37" y="156">0</text><text x="79" y="104">6</text><text x="79" y="156">1</text><text x="121" y="59">15</text><text x="121" y="156">2</text><text x="163" y="34">20</text><text x="163" y="156">3</text><text x="205" y="59">15</text><text x="205" y="156">4</text><text x="247" y="104">6</text><text x="247" y="156">5</text><text x="289" y="129">1</text><text x="289" y="156">6</text><text x="163" y="175">Number of dominant alleles (light → dark)</text></g>
</svg>
<figcaption>Children expected out of 64 from AaBbCc × AaBbCc. Three genes already give seven shades in a bell shape; the environment smooths the steps into a continuous range.</figcaption>
</figure>

So of 64 children of two AaBbCc parents, 22 would be lighter than both and 22 darker: Meera and Arjun.

```ng-fill
id: ch04-polygenic-count
title: Add up the dominant alleles
cols: Genotype | Dominant alleles | Shade
row: AABBCC | [[6]] | darkest
row: AaBBCc | [[4]] | darker than middle
row: AaBbCc | [[3]] | [[in between]]
row: AAbbCc | [[3]] | [[same as AaBbCc]]
row: aabbCc | [[1]] | very light
```

**In one breath:** Polygenic: three or more genes add up, with the environment, to give a continuous trait such as skin colour or height.

## One gene, many traits

*NCERT 4.5 · Exercise Q16*

The reverse also happens. A **[[pleiotropic|pleiotropy]]** gene affects several phenotypes, mostly because its product works early in a metabolic pathway that feeds many others.

```ng-figure
id: ch04-pku
title: Phenylketonuria: one block, many effects
svg:
<svg viewBox="0 8 344 134" role="img" aria-label="One missing enzyme: phenylalanine piles up and less pigment is made" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="4" y="30" width="104" height="28" rx="6" class="uf" fill-opacity="0.2" stroke="currentColor"/><rect x="186" y="30" width="72" height="28" rx="6" class="uf" fill-opacity="0.2" stroke="currentColor"/><rect x="284" y="30" width="56" height="28" rx="6" class="uf" fill-opacity="0.2" stroke="currentColor"/><path d="M110,44L182,44M176.7,41.1L182,44L176.7,46.9"/><path d="M260,44L281,44M275.7,41.1L281,44L275.7,46.9"/><path d="M136,32L158,56M158,32L136,56" stroke="#E0B400" stroke-width="3.4"/><path d="M56,60L56,92M58.9,86.7L56,92L53.1,86.7"/><rect x="4" y="96" width="130" height="28" rx="6" class="uf" fill-opacity="0.5" stroke="currentColor"/><path d="M136,104L180,96M174.3,94.1L180,96L175.3,99.8"/><path d="M136,116L180,128M175.7,123.8L180,128L174.2,129.4"/>
<g fill="currentColor" stroke="none" font-size="12"><text x="56" y="48" text-anchor="middle">phenylalanine</text><text x="222" y="48" text-anchor="middle">tyrosine</text><text x="312" y="48" text-anchor="middle">pigment</text><text x="146" y="20" text-anchor="middle" font-size="11">enzyme missing</text><text x="66" y="84" font-size="11">piles up</text><text x="69" y="114" text-anchor="middle" font-size="11">phenylpyruvic acid</text><text x="186" y="100">brain: harmed</text><text x="186" y="133">urine: passed out</text><text x="312" y="76" text-anchor="middle" font-size="11">less in skin</text><text x="312" y="90" text-anchor="middle" font-size="11">and hair</text></g>
</svg>
caption: Gold marks the missing step.
part: 147, 44 | The block | The gene for phenylalanine hydroxylase is mutated.
part: 28, 74 | Phenylalanine | It cannot become tyrosine, so it collects.
part: 216, 74 | Tyrosine | Too little is made, so there is less melanin, the pigment.
```

In **[[phenylketonuria]]** the body lacks the enzyme that turns **phenylalanine into tyrosine**. Phenylalanine piles up and becomes phenylpyruvic acid and other derivatives. In the brain they cause **intellectual disability**; some leave in the **urine**; and **hair and skin have less pigment**. One autosomal recessive mutation does all this.

<aside class="side-note"><b>Side note:</b> Phenylketonuria shows that a gene is not always destiny. The harm comes from phenylalanine building up in the blood. Many countries test a drop of blood from every newborn's heel; a baby found early and given a diet low in phenylalanine grows up with a normal mind.</aside>

```ng-compare
id: ch04-polygenic-vs-pleiotropy
title: Polygenic inheritance vs pleiotropy
cols: Polygenic inheritance | Pleiotropy
row: Genes : traits | many genes → one trait | one gene → many traits
row: Variation | continuous, environment adds to it | several distinct effects
row: Example | human skin colour, height | phenylketonuria
```

**In one breath:** Pleiotropy: one gene, many effects, as in phenylketonuria.

## Who makes two kinds of gametes?

*NCERT 4.6 · Figure 4.12*

In 1891 **Henking** saw that half the sperms of some insects received a certain nuclear structure and half did not. His **X body** turned out to be a chromosome, the **X chromosome**. Chromosomes that decide sex are **sex chromosomes**; all the others are **[[autosomes|autosome]]**.

The parent that makes **two kinds** of gametes decides the sex of the young.

```ng-figure
id: ch04-sexsystems
title: Eggs and sperms of three animals
svg:
<svg viewBox="0 4 344 186" role="img" aria-label="Eggs and sperms of grasshopper, human and bird; the parent that makes two kinds decides the sex" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<circle cx="132" cy="50" r="15" fill="currentColor" fill-opacity="0.08"/><ellipse cx="234" cy="50" rx="15" ry="11" fill="currentColor" fill-opacity="0.08"/><path d="M249,50q6,-6 11,0t11,0" stroke-width="1.2"/><circle cx="170" cy="50" r="15" fill="currentColor" fill-opacity="0.08"/><ellipse cx="292" cy="50" rx="15" ry="11" fill="#E0B400" fill-opacity="0.6"/><path d="M307,50q6,-6 11,0t11,0" stroke-width="1.2"/><circle cx="132" cy="108" r="15" fill="currentColor" fill-opacity="0.08"/><ellipse cx="234" cy="108" rx="15" ry="11" fill="currentColor" fill-opacity="0.08"/><path d="M249,108q6,-6 11,0t11,0" stroke-width="1.2"/><circle cx="170" cy="108" r="15" fill="currentColor" fill-opacity="0.08"/><ellipse cx="292" cy="108" rx="15" ry="11" fill="#E0B400" fill-opacity="0.6"/><path d="M307,108q6,-6 11,0t11,0" stroke-width="1.2"/><circle cx="132" cy="166" r="15" fill="currentColor" fill-opacity="0.08"/><ellipse cx="234" cy="166" rx="15" ry="11" fill="currentColor" fill-opacity="0.08"/><path d="M249,166q6,-6 11,0t11,0" stroke-width="1.2"/><circle cx="170" cy="166" r="15" fill="#E0B400" fill-opacity="0.6"/><ellipse cx="292" cy="166" rx="15" ry="11" fill="currentColor" fill-opacity="0.08"/><path d="M307,166q6,-6 11,0t11,0" stroke-width="1.2"/><path d="M8,79H336M8,137H336" stroke-opacity="0.2"/>
<g fill="currentColor" stroke="none" font-size="12"><text x="150" y="18" text-anchor="middle" font-weight="700">Eggs</text><text x="268" y="18" text-anchor="middle" font-weight="700">Sperms</text><text x="4" y="49" font-weight="700">Grasshopper</text><text x="4" y="65" font-size="11">XX and XO</text><text x="132" y="54" text-anchor="middle" font-weight="700">X</text><text x="234" y="54" text-anchor="middle" font-weight="700">X</text><text x="170" y="54" text-anchor="middle" font-weight="700">X</text><text x="4" y="107" font-weight="700">Human, fly</text><text x="4" y="123" font-size="11">XX and XY</text><text x="132" y="112" text-anchor="middle" font-weight="700">X</text><text x="234" y="112" text-anchor="middle" font-weight="700">X</text><text x="170" y="112" text-anchor="middle" font-weight="700">X</text><text x="292" y="112" text-anchor="middle" font-weight="700">Y</text><text x="4" y="165" font-weight="700">Bird</text><text x="4" y="181" font-size="11">ZW and ZZ</text><text x="132" y="170" text-anchor="middle" font-weight="700">Z</text><text x="234" y="170" text-anchor="middle" font-weight="700">Z</text><text x="170" y="170" text-anchor="middle" font-weight="700">W</text><text x="292" y="170" text-anchor="middle" font-weight="700">Z</text></g>
</svg>
caption: Gold marks the gamete that is different.
part: 320, 50 | Sperm with no X | Grasshopper: half the sperms carry only autosomes. XO is male.
part: 320, 108 | Sperm with Y | Humans and *Drosophila*: XY is male.
part: 190, 166 | Egg with W | Birds: the female is ZW, so the egg decides.
```

Two kinds of sperm (XO, XY): **male [[heterogamety]]**. Two kinds of eggs (birds): **female heterogamety**.

```ng-fill
id: ch04-sex-determination
title: Sex determination in four organisms
cols: Organism | Female / male | Who decides sex
row: Grasshopper | [[XX / XO]] | male
row: Humans, *Drosophila* | [[XX / XY]] | [[male (male heterogamety)]]
row: Birds | [[ZW / ZZ]] | [[female (female heterogamety)]]
row: Honey bee | [[2n = 32 / n = 16]] | [[fertilised or not (haplodiploidy)]]
```

```ng-mnemonic
id: ch04-zw-birds
title: Which sex is heterogametic in birds?
trick: **W** for **W**oman bird
meaning: Birds: female **ZW**, male ZZ, so the **egg** decides the sex. Humans: male XY, so the sperm decides.
prompt: In birds, which parent decides the sex of the chick?
```

**In one breath:** XO (grasshopper) and XY (humans, *Drosophila*): male heterogamety. ZW (birds): female heterogamety, so the egg decides.

## Girl or boy?

*NCERT 4.6.1 · Exercise Q11*

Humans have 23 pairs of chromosomes: **22 pairs of autosomes** and one pair of sex chromosomes, XX in a woman and XY in a man. Every ovum carries an X. Half the sperms carry X and half carry Y.

```ng-figure
id: ch04-human
title: The sperm decides
svg:
<svg viewBox="0 10 344 196" role="img" aria-label="Every ovum carries X; a sperm with X gives a girl, a sperm with Y gives a boy" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<circle cx="60" cy="76" r="24" fill="currentColor" fill-opacity="0.08"/><circle cx="60" cy="176" r="24" fill="currentColor" fill-opacity="0.08"/><ellipse cx="136" cy="76" rx="15" ry="11" class="uf" fill-opacity="0.3" stroke="currentColor"/><path d="M151,76q6,-6 11,0t11,0" stroke-width="1.2"/><ellipse cx="136" cy="176" rx="15" ry="11" fill="#E0B400" fill-opacity="0.6"/><path d="M151,176q6,-6 11,0t11,0" stroke-width="1.2"/><path d="M184,76L214,76M208.7,73.1L214,76L208.7,78.9"/><path d="M184,176L214,176M208.7,173.1L214,176L208.7,178.9"/><circle cx="250" cy="76" r="26" class="uf" fill-opacity="0.15" stroke="currentColor"/><rect x="226" y="152" width="48" height="48" class="uf" fill-opacity="0.15" stroke="currentColor"/><path d="M8,126H336" stroke-opacity="0.2"/>
<g fill="currentColor" stroke="none" font-size="12"><text x="60" y="81" text-anchor="middle" font-size="14" font-weight="700">X</text><text x="60" y="181" text-anchor="middle" font-size="14" font-weight="700">X</text><text x="136" y="81" text-anchor="middle" font-weight="700">X</text><text x="136" y="181" text-anchor="middle" font-weight="700">Y</text><text x="98" y="81" text-anchor="middle" font-size="14">+</text><text x="98" y="181" text-anchor="middle" font-size="14">+</text><text x="250" y="81" text-anchor="middle" font-size="14" font-weight="700">XX</text><text x="250" y="181" text-anchor="middle" font-size="14" font-weight="700">XY</text><text x="60" y="38" text-anchor="middle">Ovum</text><text x="60" y="24" text-anchor="middle" font-size="11">mother XX</text><text x="136" y="38" text-anchor="middle">Sperm</text><text x="136" y="24" text-anchor="middle" font-size="11">father XY</text><text x="250" y="38" text-anchor="middle">Zygote</text><text x="284" y="72" font-weight="700">girl</text><text x="284" y="88">1 in 2</text><text x="284" y="172" font-weight="700">boy</text><text x="284" y="188">1 in 2</text></g>
</svg>
caption: One ovum, two kinds of sperm.
part: 44, 92 | Ovum | Always X.
part: 160, 176 | Sperm with Y | Half of all sperms.
part: 250, 96 | Girl | XX.
part: 270, 194 | Boy | XY.
```

So **which sperm** reaches the ovum decides the sex. The chance is **one half in every pregnancy**, whatever the earlier children were.

```ng-explain
id: ch04-blame
prompt: A family with three daughters blames the mother. In three lines, explain what is wrong with that.
lines: 3
answer: Every ovum carries an X, so the mother gives the same to a daughter and a son. The father's sperm carries X or Y, and that decides the sex. He does not choose either: each pregnancy has a 50 per cent chance of a girl, whatever came before.
```

```ng-draw
id: ch04-draw-human
title: Draw sex determination in humans
svg: ref: notes#ch04-human
time: 3
```

```ng-video
id: ch04-video-sex
title: Sex determination in humans | Heredity | Biology Class 10 | Khan Academy
youtube: https://www.youtube.com/watch?v=fNTO6qiy4iE
channel: Khan Academy India - English
note: Then write the cross XX × XY from memory, with gametes and the ratio.
```

**In one breath:** Ova all carry X; sperms carry X or Y. The sperm decides, and each pregnancy has a 1 in 2 chance of a girl.

## A son without a father

*NCERT 4.6.2 · Figure 4.13*

In the honey bee the **number of chromosome sets** decides.

```ng-figure
id: ch04-bee
title: How a honey bee becomes male or female
svg:
<svg viewBox="0 2 344 226" role="img" aria-label="Honey bee: a fertilised egg gives a female with 32 chromosomes, an unfertilised egg a drone with 16" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<g transform="translate(84,48) scale(1.1)"><ellipse cx="0" cy="0" rx="20" ry="11" fill="#E0B400" fill-opacity="0.55"/><path d="M-8,-10V10M0,-11V11M8,-10V10" stroke-width="3"/><circle cx="-26" cy="0" r="7" class="uf" fill-opacity="0.4" stroke="currentColor"/><path d="M-6,-10C-12,-28 6,-30 4,-11M4,-11C6,-28 24,-24 12,-9" fill="currentColor" fill-opacity="0.05" stroke-width="1.1"/></g><g transform="translate(266,48) scale(1)"><ellipse cx="0" cy="0" rx="20" ry="11" fill="#E0B400" fill-opacity="0.55"/><path d="M-8,-10V10M0,-11V11M8,-10V10" stroke-width="3"/><circle cx="-26" cy="0" r="7" class="uf" fill-opacity="0.4" stroke="currentColor"/><path d="M-6,-10C-12,-28 6,-30 4,-11M4,-11C6,-28 24,-24 12,-9" fill="currentColor" fill-opacity="0.05" stroke-width="1.1"/></g><circle cx="84" cy="118" r="14" fill="currentColor" fill-opacity="0.08"/><ellipse cx="266" cy="118" rx="14" ry="10" class="uf" fill-opacity="0.3" stroke="currentColor"/><path d="M280,118q5,-5 10,0t10,0" stroke-width="1.2"/><path d="M84,68L84,100M86.9,94.7L84,100L81.1,94.7"/><path d="M266,68L266,104M268.9,98.7L266,104L263.1,98.7"/><path d="M68,130L56,168M60.3,163.8L56,168L54.8,162.1"/><path d="M100,128L152,170M149.7,164.5L152,170L146.1,168.9"/><path d="M250,126L200,170M205.9,168.7L200,170L202.1,164.4"/><g transform="translate(48,192) scale(1)"><ellipse cx="0" cy="0" rx="20" ry="11" fill="#E0B400" fill-opacity="0.55"/><path d="M-8,-10V10M0,-11V11M8,-10V10" stroke-width="3"/><circle cx="-26" cy="0" r="7" class="uf" fill-opacity="0.4" stroke="currentColor"/><path d="M-6,-10C-12,-28 6,-30 4,-11M4,-11C6,-28 24,-24 12,-9" fill="currentColor" fill-opacity="0.05" stroke-width="1.1"/></g><g transform="translate(180,192) scale(1.1)"><ellipse cx="0" cy="0" rx="20" ry="11" fill="#E0B400" fill-opacity="0.55"/><path d="M-8,-10V10M0,-11V11M8,-10V10" stroke-width="3"/><circle cx="-26" cy="0" r="7" class="uf" fill-opacity="0.4" stroke="currentColor"/><path d="M-6,-10C-12,-28 6,-30 4,-11M4,-11C6,-28 24,-24 12,-9" fill="currentColor" fill-opacity="0.05" stroke-width="1.1"/></g>
<g fill="currentColor" stroke="none" font-size="12"><text x="84" y="16" text-anchor="middle" font-weight="700">Queen, 2n = 32</text><text x="266" y="16" text-anchor="middle" font-weight="700">Drone, n = 16</text><text x="92" y="88" font-size="11">meiosis</text><text x="274" y="88" font-size="11">mitosis</text><text x="84" y="123" text-anchor="middle">16</text><text x="266" y="122" text-anchor="middle">16</text><text x="62" y="122" text-anchor="end" font-size="11">egg</text><text x="8" y="152" font-size="11">alone</text><text x="48" y="222" text-anchor="middle" font-weight="700">Drone, 16</text><text x="180" y="222" text-anchor="middle" font-weight="700">Queen or worker, 32</text></g>
</svg>
caption: Numbers are chromosomes.
part: 84, 48 | Queen | Diploid, 32. She makes eggs by meiosis.
part: 266, 48 | Drone | Haploid, 16. He makes sperms by mitosis.
part: 48, 192 | From an unfertilised egg | A male, by parthenogenesis.
part: 180, 192 | From a fertilised egg | A female: queen or worker.
```

A fertilised egg becomes a female (2n = 32), and an unfertilised egg becomes a male, the drone (n = 16), by [[parthenogenesis]]. This is the **haplodiploid** system. So:

- A drone makes sperms by **mitosis**. He is already [[haploid]].
- He has **no father**, and he can have **no sons**, since his sperms make only daughters.
- Yet he has a **grandfather** (his mother had a father) and can have **grandsons**.

```ng-fill
id: ch04-bee-numbers
title: How many chromosomes?
cols: Cell or animal | Number
row: Queen's body cell | [[32]]
row: Egg | [[16]]
row: Drone's body cell | [[16]]
row: Drone's sperm | [[16]]
row: Worker's body cell | [[32]]
```

**In one breath:** Fertilised egg → female (32); unfertilised → drone (16), who makes sperms by mitosis.

## When the message itself changes

*NCERT 4.7 · Exercise Q14*

Recombination only shuffles old alleles. New ones come from **[[mutation]]**: a change in the **DNA sequence**, and so in genotype and phenotype.

```ng-figure
id: ch04-aberration
title: Four chromosomes, three changes
svg:
<svg viewBox="0 6 344 150" role="img" aria-label="A chromosome with segments A to E: normal, one segment lost, one doubled, one base pair changed" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="100" y="14" width="34" height="20" class="uf" fill-opacity="0.2" stroke="currentColor"/><rect x="134" y="14" width="34" height="20" class="uf" fill-opacity="0.2" stroke="currentColor"/><rect x="168" y="14" width="34" height="20" class="uf" fill-opacity="0.2" stroke="currentColor"/><rect x="202" y="14" width="34" height="20" class="uf" fill-opacity="0.2" stroke="currentColor"/><rect x="236" y="14" width="34" height="20" class="uf" fill-opacity="0.2" stroke="currentColor"/><rect x="100" y="52" width="34" height="20" class="uf" fill-opacity="0.2" stroke="currentColor"/><rect x="134" y="52" width="34" height="20" class="uf" fill-opacity="0.2" stroke="currentColor"/><rect x="168" y="52" width="34" height="20" class="uf" fill-opacity="0.2" stroke="currentColor"/><rect x="202" y="52" width="34" height="20" class="uf" fill-opacity="0.2" stroke="currentColor"/><rect x="100" y="90" width="34" height="20" class="uf" fill-opacity="0.2" stroke="currentColor"/><rect x="134" y="90" width="34" height="20" class="uf" fill-opacity="0.2" stroke="currentColor"/><rect x="168" y="90" width="34" height="20" class="uf" fill-opacity="0.2" stroke="currentColor"/><rect x="202" y="90" width="34" height="20" fill="#E0B400" fill-opacity="0.75" stroke="currentColor"/><rect x="236" y="90" width="34" height="20" class="uf" fill-opacity="0.2" stroke="currentColor"/><rect x="270" y="90" width="34" height="20" class="uf" fill-opacity="0.2" stroke="currentColor"/><rect x="100" y="128" width="34" height="20" class="uf" fill-opacity="0.2" stroke="currentColor"/><rect x="134" y="128" width="34" height="20" class="uf" fill-opacity="0.2" stroke="currentColor"/><rect x="168" y="128" width="34" height="20" class="uf" fill-opacity="0.2" stroke="currentColor"/><rect x="202" y="128" width="34" height="20" class="uf" fill-opacity="0.2" stroke="currentColor"/><rect x="236" y="128" width="34" height="20" class="uf" fill-opacity="0.2" stroke="currentColor"/><path d="M168,46V78" stroke="#E0B400" stroke-width="3"/><path d="M195,128V148" stroke="#E0B400" stroke-width="3.4"/>
<g fill="currentColor" stroke="none" font-size="12"><text x="4" y="28">Normal</text><text x="117" y="28.5" text-anchor="middle" font-weight="700">A</text><text x="151" y="28.5" text-anchor="middle" font-weight="700">B</text><text x="185" y="28.5" text-anchor="middle" font-weight="700">C</text><text x="219" y="28.5" text-anchor="middle" font-weight="700">D</text><text x="253" y="28.5" text-anchor="middle" font-weight="700">E</text><text x="4" y="66">Deletion</text><text x="117" y="66.5" text-anchor="middle" font-weight="700">A</text><text x="151" y="66.5" text-anchor="middle" font-weight="700">B</text><text x="185" y="66.5" text-anchor="middle" font-weight="700">D</text><text x="219" y="66.5" text-anchor="middle" font-weight="700">E</text><text x="4" y="104">Duplication</text><text x="117" y="104.5" text-anchor="middle" font-weight="700">A</text><text x="151" y="104.5" text-anchor="middle" font-weight="700">B</text><text x="185" y="104.5" text-anchor="middle" font-weight="700">C</text><text x="219" y="104.5" text-anchor="middle" font-weight="700">C</text><text x="253" y="104.5" text-anchor="middle" font-weight="700">D</text><text x="287" y="104.5" text-anchor="middle" font-weight="700">E</text><text x="4" y="142">Point mutation</text><text x="117" y="142.5" text-anchor="middle" font-weight="700">A</text><text x="151" y="142.5" text-anchor="middle" font-weight="700">B</text><text x="185" y="142.5" text-anchor="middle" font-weight="700">C</text><text x="219" y="142.5" text-anchor="middle" font-weight="700">D</text><text x="253" y="142.5" text-anchor="middle" font-weight="700">E</text><text x="278" y="142" font-size="11">one base pair</text></g>
</svg>
caption: Letters stand for long stretches of DNA.
part: 168, 70 | A segment lost | Deletion of C.
part: 219, 119 | A segment doubled | Duplication of C.
part: 195, 156 | One base pair | Point mutation: nothing to see under a microscope.
```

- **[[Point mutation|point-mutation]]:** a change in a **single base pair**. Example: sickle-cell anaemia (Exercise Q14).
- **Frameshift mutation:** base pairs are deleted or inserted, and the reading frame shifts (Ch 5).
- **Chromosomal aberration:** loss or gain of a whole segment. Common in **cancer cells**.

Chemical and physical factors that cause mutations are **[[mutagens|mutagen]]**. UV radiation is one.

```ng-fill
id: ch04-mutation-kind
title: Which kind of change?
cols: What happened | Kind
row: GAG became GUG | [[point mutation]]
row: Two base pairs lost from a gene | [[frameshift mutation]]
row: Half an arm of a chromosome missing | [[chromosomal aberration]]
row: Sunburnt skin cells with changed DNA | [[UV acting as a mutagen]]
```

**In one breath:** Mutation: point (one base pair), frameshift (bases added or lost), chromosomal aberration (segments). Mutagens such as UV cause it.

## The signs of a family tree

*NCERT 4.8.1 · Figure 4.13 · Exercise Q10*

We cannot cross people, but we can read family records. **[[Pedigree analysis|pedigree]]** follows a trait over several generations, with standard signs.

```ng-figure
id: ch04-pedigree-symbols
title: Pedigree symbols
svg:
<svg viewBox="0 6 344 232" role="img" aria-label="Standard symbols of a pedigree chart" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="12" y="14" width="20" height="20" fill="none" stroke="currentColor"/><circle cx="22" cy="62" r="10.5" fill="none"/><path d="M22,90L33,101L22,112L11,101Z"/><rect x="12" y="130" width="20" height="20" class="uf" fill-opacity="0.7" stroke="currentColor"/><circle cx="48" cy="140" r="10.5" class="uf" fill-opacity="0.7" stroke="currentColor"/><rect x="12" y="170" width="20" height="20" fill="none" stroke="currentColor"/><circle cx="66" cy="180" r="10.5" fill="none"/><path d="M32,180H55.5"/><rect x="12" y="208" width="20" height="20" fill="none" stroke="currentColor"/><circle cx="66" cy="218" r="10.5" fill="none"/><path d="M32,216H55.5M32,220.5H55.5"/><rect x="188" y="14" width="20" height="20" fill="none" stroke="currentColor"/><circle cx="242" cy="24" r="10.5" fill="none"/><path d="M208,24H231.5M220,24V44M198,44H242M198,44V54M242,44V54"/><circle cx="198" cy="64.5" r="10.5" fill="none"/><rect x="232" y="54" width="20" height="20" fill="none" stroke="currentColor"/><rect x="188" y="98" width="20" height="20" fill="none" stroke="currentColor"/><circle cx="242" cy="108" r="10.5" fill="none"/><path d="M208,108H231.5M220,108V130"/><rect x="210" y="130" width="20" height="20" class="uf" fill-opacity="0.7" stroke="currentColor"/><path d="M198,164L212,178L198,192L184,178Z"/><circle cx="198" cy="218" r="10.5" fill="none"/><circle cx="198" cy="218" r="3" fill="currentColor"/>
<g fill="currentColor" stroke="none" font-size="12"><text x="44" y="29">Male</text><text x="44" y="67">Female</text><text x="44" y="106">Sex not stated</text><text x="68" y="145">Affected</text><text x="86" y="185">Mating</text><text x="86" y="216" font-size="11">Mating between</text><text x="86" y="229" font-size="11">relatives</text><text x="262" y="30" font-size="11">Parents above,</text><text x="262" y="43" font-size="11">children below</text><text x="262" y="114" font-size="11">Parents with an</text><text x="262" y="127" font-size="11">affected son</text><text x="198" y="182" text-anchor="middle" font-weight="700">5</text><text x="222" y="183" font-size="11">Five unaffected</text><text x="222" y="223" font-size="11">Carrier (dot)</text></g>
</svg>
caption: Generations are numbered I, II, III; children go left to right in order of birth.
part: 22, 24 | Male | An open square.
part: 22, 62 | Female | An open circle.
part: 22, 140 | Affected | Shaded, square or circle.
part: 44, 218 | Mating between relatives | A double line: consanguineous mating.
part: 220, 44 | Family line | Down from the mating line to the children.
part: 198, 218 | Carrier | A dot or half-shading. Not in NCERT's list, but often used.
```

It shows (Exercise Q10) whether a trait is dominant or recessive, autosomal or X-linked, and so the **risk for the next child**.

```ng-explain
id: ch04-draw-own-pedigree
prompt: On paper, draw this family. An unaffected couple who are cousins have three children in this order: affected daughter, unaffected son, affected son.
lines: 2
answer: An open square and an open circle joined by a double line. A line down to three children, left to right: shaded circle, open square, shaded square. Number the generations I and II.
```

**In one breath:** Pedigree: square male, circle female, shaded affected, double line for relatives.

## Reading a family tree

*NCERT 4.8.1, 4.8.2 · Figure 4.14 · Exercise Q10*

```ng-figure
id: ch04-two-pedigrees
title: Dominant or recessive? Two family trees
svg:
<svg viewBox="0 0 345 316" role="img" aria-label="Pedigree A shows a dominant trait in every generation; pedigree B shows a recessive trait in children of unaffected parents" fill="none" stroke="currentColor" stroke-width="1.5">
<path d="M69,44H131M100,44V68M40,68H160M40,68V82M100,68V82M160,68V82M169,90H211M190,90V114M165,114H215M165,114V128M215,114V128"/>
<rect x="52" y="36" width="16" height="16" class="uf" fill-opacity="0.7"/>
<circle cx="140" cy="44" r="8.5"/>
<circle cx="40" cy="90" r="8.5" class="uf" fill-opacity="0.7"/>
<rect x="92" y="82" width="16" height="16"/>
<rect x="152" y="82" width="16" height="16" class="uf" fill-opacity="0.7"/>
<circle cx="220" cy="90" r="8.5"/>
<rect x="157" y="128" width="16" height="16" class="uf" fill-opacity="0.7"/>
<circle cx="215" cy="136" r="8.5"/>
<path stroke-opacity="0.3" d="M8,158H337"/>
<path d="M69,208H131M100,208V232M40,232H160M40,232V246M100,232V246M160,232V246M169,254H211M190,254V278M165,278H215M165,278V292M215,278V292"/>
<rect x="52" y="200" width="16" height="16"/>
<circle cx="140" cy="208" r="8.5"/>
<circle cx="40" cy="254" r="8.5"/>
<rect x="92" y="246" width="16" height="16" class="uf" fill-opacity="0.7"/>
<rect x="152" y="246" width="16" height="16"/>
<circle cx="220" cy="254" r="8.5"/>
<rect x="157" y="292" width="16" height="16"/>
<circle cx="215" cy="300" r="8.5" class="uf" fill-opacity="0.7"/>
<g fill="currentColor" stroke="none" font-size="12"><text x="8" y="20" font-weight="700">A · Dominant trait</text><text x="8" y="48" font-size="11">I</text><text x="8" y="94" font-size="11">II</text><text x="8" y="140" font-size="11">III</text><text x="246" y="58" font-size="11">Shows in every</text><text x="246" y="72" font-size="11">generation</text><text x="8" y="184" font-weight="700">B · Recessive trait</text><text x="8" y="212" font-size="11">I</text><text x="8" y="258" font-size="11">II</text><text x="8" y="304" font-size="11">III</text><text x="246" y="222" font-size="11">Parents may be</text><text x="246" y="236" font-size="11">unaffected</text></g>
</svg>
caption: Imagined families; shaded = affected. In A, every affected child has an affected parent. In B, two unaffected couples have affected children, so the parents must be carriers.
part: 34, 44 | A, generation I father | Affected and heterozygous (Aa): he passes the allele to about half his children.
part: 134, 106 | A, affected son | He carries A, so his own child can be affected too: no skipped generation.
part: 178, 208 | B, generation I couple | Both unaffected, yet they have an affected son: both must be Aa.
part: 242, 300 | B, affected daughter | She is aa, but her father is unaffected: so the gene is on an autosome, not on the X.
```

**Step 1: dominant or recessive?** Look for two **unaffected** parents with an affected child. If you find them, the trait is **recessive** and both carry it. If every affected child has an affected parent, it is most likely dominant. NCERT's examples are myotonic dystrophy (autosomal dominant) and sickle-cell anaemia (autosomal recessive).

**Step 2: autosome or X?** For a recessive trait, look for an affected **daughter** with an **unaffected father**. His only X would show the allele, so the gene must be on an autosome. If nearly all the affected are males with unaffected mothers, suspect the X.

```ng-fill
id: ch04-pedigree-clues
title: What does the clue prove or suggest?
cols: Clue | Conclusion
row: Parents unaffected, child affected | [[recessive]]
row: Seen in every generation | [[probably dominant]]
row: Recessive; daughter affected, father not | [[autosomal]]
row: Recessive; mother affected, son not | [[autosomal]]
row: Mostly males; mothers not affected | [[probably X-linked recessive]]
```

```ng-draw
id: ch04-draw-pedigrees
title: Draw a dominant and a recessive pedigree
svg: ref: notes#ch04-two-pedigrees
time: 5
```

```ng-video
id: ch04-video-pedigrees
title: Pedigrees
youtube: https://www.youtube.com/watch?v=Gd09V2AkZv4
channel: Amoeba Sisters
note: Then draw three generations of an imagined family with a recessive trait and write a genotype beside every symbol.
```

**In one breath:** Unaffected parents with an affected child: recessive. Affected daughter of an unaffected father: autosomal. Mostly males: probably X-linked.

## One X has no second chance

*NCERT 4.8.2 · Exercise Q10*

**Mendelian disorders** come from a mutation in a **single gene**, and follow the crosses you know: haemophilia, colour blindness, sickle-cell anaemia, phenylketonuria, thalassaemia, cystic fibrosis.

The first two sit on the X. In a woman a good copy on one X can cover for a faulty one; she is then a **[[carrier]]**. A man has one X, so whatever is on it shows.

```ng-figure
id: ch04-xlinked
title: A carrier mother and an unaffected father
svg:
<svg viewBox="0 0 344 188" role="img" aria-label="Carrier mother and unaffected father: one son in two is colour-blind, one daughter in two is a carrier" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="76" y="20" width="44" height="44" fill="none" stroke="currentColor"/><rect x="103.5" y="40" width="7" height="18" rx="3.5" fill="currentColor" fill-opacity="0.25" stroke-width="1.1" stroke="currentColor"/><rect x="86.5" y="26" width="7" height="32" rx="3.5" class="uf" fill-opacity="0.25" stroke-width="1.1" stroke="currentColor"/><circle cx="246" cy="42" r="25" fill="none"/><rect x="234.5" y="26" width="7" height="32" rx="3.5" class="uf" fill-opacity="0.25" stroke-width="1.1" stroke="currentColor"/><rect x="250.5" y="26" width="7" height="32" rx="3.5" class="uf" fill-opacity="0.25" stroke-width="1.1" stroke="currentColor"/><rect x="249" y="33" width="10" height="7" fill="#E0B400" stroke-width="1" stroke="currentColor"/><path d="M120,42H221M170,42V88M42,88H302M42,88V102M128,88V102M216,88V102M302,88V102"/><circle cx="42" cy="128" r="25" fill="none"/><rect x="30.5" y="112" width="7" height="32" rx="3.5" class="uf" fill-opacity="0.25" stroke-width="1.1" stroke="currentColor"/><rect x="46.5" y="112" width="7" height="32" rx="3.5" class="uf" fill-opacity="0.25" stroke-width="1.1" stroke="currentColor"/><circle cx="128" cy="128" r="25" fill="none"/><rect x="116.5" y="112" width="7" height="32" rx="3.5" class="uf" fill-opacity="0.25" stroke-width="1.1" stroke="currentColor"/><rect x="132.5" y="112" width="7" height="32" rx="3.5" class="uf" fill-opacity="0.25" stroke-width="1.1" stroke="currentColor"/><rect x="131" y="119" width="10" height="7" fill="#E0B400" stroke-width="1" stroke="currentColor"/><rect x="193" y="105" width="46" height="46" fill="none" stroke="currentColor"/><rect x="203.5" y="112" width="7" height="32" rx="3.5" class="uf" fill-opacity="0.25" stroke-width="1.1" stroke="currentColor"/><rect x="221.5" y="126" width="7" height="18" rx="3.5" fill="currentColor" fill-opacity="0.25" stroke-width="1.1" stroke="currentColor"/><rect x="279" y="105" width="46" height="46" class="uf" fill-opacity="0.3" stroke="currentColor"/><rect x="289.5" y="112" width="7" height="32" rx="3.5" class="uf" fill-opacity="0.25" stroke-width="1.1" stroke="currentColor"/><rect x="288" y="119" width="10" height="7" fill="#E0B400" stroke-width="1" stroke="currentColor"/><rect x="307.5" y="126" width="7" height="18" rx="3.5" fill="currentColor" fill-opacity="0.25" stroke-width="1.1" stroke="currentColor"/>
<g fill="currentColor" stroke="none" font-size="12"><text x="98" y="14" text-anchor="middle" font-size="11">Father: sees well</text><text x="246" y="12" text-anchor="middle" font-size="11">Mother: carrier</text><text x="42" y="168" text-anchor="middle" font-size="11">daughter</text><text x="42" y="182" text-anchor="middle" font-size="11">sees well</text><text x="128" y="168" text-anchor="middle" font-size="11">daughter</text><text x="128" y="182" text-anchor="middle" font-size="11">carrier</text><text x="216" y="168" text-anchor="middle" font-size="11">son</text><text x="216" y="182" text-anchor="middle" font-size="11">sees well</text><text x="302" y="168" text-anchor="middle" font-size="11">son</text><text x="302" y="182" text-anchor="middle" font-size="11" font-weight="700">colour-blind</text></g>
</svg>
caption: The gold band is the recessive allele.
part: 268, 50 | Mother | One X carries the allele. She sees well.
part: 70, 46 | Father | One X, one Y. He sees well, so his X is good.
part: 128, 140 | Carrier daughter | One daughter in two.
part: 302, 140 | Colour-blind son | One son in two. He got this X from his mother.
```

- **[[Colour blindness|colour-blindness]]:** a defect in the red or green cones, so red and green look alike. About **8 % of males** and **0.4 % of females**. This is Arjun: his mother is a carrier.
- **[[Haemophilia]]:** one protein in the clotting cascade is affected, so a simple cut goes on bleeding. An affected woman is very rare, as she needs a carrier mother **and** a haemophilic father. Queen Victoria was a carrier.

```ng-fill
id: ch04-x-children
title: Colour blindness in the children
cols: Parents | Sons | Daughters
row: carrier × normal man | [[half affected]] | [[none affected; half carriers]]
row: normal woman × affected man | [[none affected]] | [[all carriers]]
row: carrier × affected man | [[half affected]] | [[half affected, half carriers]]
```

<aside class="side-note"><b>Side note:</b> Haemophilia is treated by injecting the missing clotting protein, usually factor VIII. Without it the danger is less from small cuts than from bleeding inside joints.</aside>

```ng-mnemonic
id: ch04-x-linked
title: X-linked recessive disorders
trick: **H**ey **C**olour-blind **H**ero: **H**aemophilia and **C**olour blindness
meaning: Both are X-linked recessive: commoner in males; the son gets the allele from his carrier mother.
prompt: Name two X-linked recessive disorders.
```

**In one breath:** Haemophilia and colour blindness are X-linked recessive. Sons get them from carrier mothers; an affected daughter needs an affected father too.

## One letter in the haemoglobin gene

*NCERT 4.8.2 · Figure 4.15 · Exercise Q14, Q16*

**[[Sickle-cell anaemia|sickle-cell-anaemia]]** is autosomal recessive. Its alleles are $Hb^A$ and $Hb^S$.

```ng-figure
id: ch04-sickle
title: From one base to a bent cell
svg:
<svg viewBox="0 4 344 218" role="img" aria-label="GAG to GUG puts valine in place of glutamic acid and the red cells turn sickle-shaped" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="26" y="26" width="120" height="22" rx="4" class="uf" fill-opacity="0.12" stroke="currentColor"/><path d="M71,26V48M108,26V48" stroke-width="1"/><path d="M89,52L89,72M91.9,66.7L89,72L86.1,66.7"/><path d="M89,108L89,124M91.9,118.7L89,124L86.1,118.7"/><rect x="198" y="26" width="120" height="22" rx="4" class="uf" fill-opacity="0.12" stroke="currentColor"/><path d="M243,26V48M280,26V48" stroke-width="1"/><rect x="256.5" y="28" width="11" height="18" fill="#E0B400" fill-opacity="0.7" stroke="none"/><path d="M261,52L261,72M263.9,66.7L261,72L258.1,66.7"/><path d="M261,108L261,124M263.9,118.7L261,124L258.1,118.7"/><ellipse cx="52" cy="152" rx="17" ry="14" class="uf" fill-opacity="0.35" stroke="currentColor"/><ellipse cx="52" cy="152" rx="8" ry="6" fill="currentColor" fill-opacity="0.08" stroke-width="0.8"/><ellipse cx="94" cy="146" rx="17" ry="14" class="uf" fill-opacity="0.35" stroke="currentColor"/><ellipse cx="94" cy="146" rx="8" ry="6" fill="currentColor" fill-opacity="0.08" stroke-width="0.8"/><ellipse cx="122" cy="172" rx="17" ry="14" class="uf" fill-opacity="0.35" stroke="currentColor"/><ellipse cx="122" cy="172" rx="8" ry="6" fill="currentColor" fill-opacity="0.08" stroke-width="0.8"/><ellipse cx="74" cy="182" rx="17" ry="14" class="uf" fill-opacity="0.35" stroke="currentColor"/><ellipse cx="74" cy="182" rx="8" ry="6" fill="currentColor" fill-opacity="0.08" stroke-width="0.8"/><g transform="translate(222,152) rotate(-20)"><path d="M-22,6C-12,-14 12,-14 22,6C10,-4 -10,-4 -22,6Z" class="uf" fill-opacity="0.6" stroke="currentColor"/></g><g transform="translate(264,150) rotate(30)"><path d="M-22,6C-12,-14 12,-14 22,6C10,-4 -10,-4 -22,6Z" class="uf" fill-opacity="0.6" stroke="currentColor"/></g><g transform="translate(292,174) rotate(-50)"><path d="M-22,6C-12,-14 12,-14 22,6C10,-4 -10,-4 -22,6Z" class="uf" fill-opacity="0.6" stroke="currentColor"/></g><g transform="translate(244,184) rotate(10)"><path d="M-22,6C-12,-14 12,-14 22,6C10,-4 -10,-4 -22,6Z" class="uf" fill-opacity="0.6" stroke="currentColor"/></g>
<g fill="currentColor" stroke="none" font-size="12"><text x="86" y="16" text-anchor="middle" font-weight="700">Usual allele</text><text x="56" y="42" text-anchor="middle" font-size="11">5th</text><text x="79.5" y="42" text-anchor="middle" font-weight="700">G</text><text x="89.5" y="42" text-anchor="middle" font-weight="700">A</text><text x="99.5" y="42" text-anchor="middle" font-weight="700">G</text><text x="127" y="42" text-anchor="middle" font-size="11">7th</text><text x="89" y="88" text-anchor="middle" font-weight="700">glutamic acid</text><text x="89" y="102" text-anchor="middle" font-size="11">6th in the β chain</text><text x="258" y="16" text-anchor="middle" font-weight="700">Changed allele</text><text x="228" y="42" text-anchor="middle" font-size="11">5th</text><text x="251.5" y="42" text-anchor="middle" font-weight="700">G</text><text x="261.5" y="42" text-anchor="middle" font-weight="700">U</text><text x="271.5" y="42" text-anchor="middle" font-weight="700">G</text><text x="299" y="42" text-anchor="middle" font-size="11">7th</text><text x="261" y="88" text-anchor="middle" font-weight="700">valine</text><text x="261" y="102" text-anchor="middle" font-size="11">6th in the β chain</text><text x="86" y="216" text-anchor="middle" font-size="11">discs that bend and slide</text><text x="258" y="216" text-anchor="middle" font-size="11">at low oxygen: stiff, stuck</text></g>
</svg>
caption: Gold is the only thing that changed.
part: 262, 56 | U for A | One base substituted in the sixth codon of the β-globin gene.
part: 74, 182 | Biconcave discs | They bend through the finest vessels.
part: 292, 172 | Sickled cells | Haemoglobin has polymerised inside them.
```

```ng-steps
id: ch04-sickle-cell
title: From one base change to sickle cells
step: A **point mutation** in the β-globin gene changes codon **GAG** to **GUG**.
step: At the **sixth** position of the β-globin chain, **glutamic acid** is replaced by **valine**.
step: The changed haemoglobin **polymerises at low oxygen tension**.
step: Red blood cells bend from biconcave discs into **sickle shapes**.
step: Only $Hb^SHb^S$ people are ill; $Hb^AHb^S$ carriers pass the allele to half their gametes.
```

Only $Hb^SHb^S$ people have the disease. $Hb^AHb^S$ people appear unaffected but are **carriers** (sickle-cell trait) and pass the allele on with chance ½.

```ng-fill
id: ch04-carrier-risk
title: The risk for each child
cols: Parents | Affected | Carrier
row: carrier × carrier | [[¼]] | [[½]]
row: carrier × not a carrier | [[0]] | [[½]]
row: affected × not a carrier | [[0]] | [[all]]
row: affected × carrier | [[½]] | [[½]]
```

<aside class="side-note"><b>Side note:</b> Cells sickle when oxygen is low, as in high places, hard exercise or fever, so a crisis often follows one of these. Why has so harmful an allele stayed common? Carriers survive severe malaria better. Chapter 6 takes this up.</aside>

```ng-video
id: ch04-video-sickle
title: How this disease changes the shape of your cells - Amber M. Yates
youtube: https://www.youtube.com/watch?v=hRnrIpUMyZQ
channel: TED-Ed
note: Then write the chain from memory in five links: base, amino acid, haemoglobin, cell shape, blood flow.
```

**In one breath:** GAG → GUG, glutamic acid → valine, position 6 of β-globin; cells sickle at low oxygen. Only $Hb^SHb^S$ is ill.

## Too few, or faulty?

*NCERT 4.8.2 · Exercise Q16*

In **[[thalassaemia]]** the globin chain is made **correctly but in too small a number**. Compare it with sickle-cell anaemia:

```ng-figure
id: ch04-globins
title: Quantity and quality
svg:
<svg viewBox="0 4 344 182" role="img" aria-label="Globin chains: equal numbers, too few beta chains, and full numbers with every beta chain changed" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<rect x="14" y="28" width="92" height="96" rx="6" fill="currentColor" fill-opacity="0.03" stroke-width="1" stroke="currentColor"/><rect x="24" y="36" width="13" height="13" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><circle cx="30.5" cy="88.5" r="6.5" fill="currentColor" fill-opacity="0.1" stroke-width="1"/><rect x="44" y="36" width="13" height="13" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><circle cx="50.5" cy="88.5" r="6.5" fill="currentColor" fill-opacity="0.1" stroke-width="1"/><rect x="64" y="36" width="13" height="13" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><circle cx="70.5" cy="88.5" r="6.5" fill="currentColor" fill-opacity="0.1" stroke-width="1"/><rect x="84" y="36" width="13" height="13" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><circle cx="90.5" cy="88.5" r="6.5" fill="currentColor" fill-opacity="0.1" stroke-width="1"/><rect x="24" y="56" width="13" height="13" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><circle cx="30.5" cy="108.5" r="6.5" fill="currentColor" fill-opacity="0.1" stroke-width="1"/><rect x="44" y="56" width="13" height="13" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><circle cx="50.5" cy="108.5" r="6.5" fill="currentColor" fill-opacity="0.1" stroke-width="1"/><rect x="64" y="56" width="13" height="13" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><circle cx="70.5" cy="108.5" r="6.5" fill="currentColor" fill-opacity="0.1" stroke-width="1"/><rect x="84" y="56" width="13" height="13" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><circle cx="90.5" cy="108.5" r="6.5" fill="currentColor" fill-opacity="0.1" stroke-width="1"/><rect x="126" y="28" width="92" height="96" rx="6" fill="currentColor" fill-opacity="0.03" stroke-width="1" stroke="currentColor"/><rect x="136" y="36" width="13" height="13" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><circle cx="142.5" cy="88.5" r="6.5" fill="currentColor" fill-opacity="0.1" stroke-width="1"/><rect x="156" y="36" width="13" height="13" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><circle cx="162.5" cy="88.5" r="6.5" fill="currentColor" fill-opacity="0.1" stroke-width="1"/><rect x="176" y="36" width="13" height="13" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><circle cx="182.5" cy="88.5" r="6.5" fill="currentColor" fill-opacity="0.1" stroke-width="1"/><rect x="196" y="36" width="13" height="13" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><rect x="136" y="56" width="13" height="13" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><rect x="156" y="56" width="13" height="13" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><rect x="176" y="56" width="13" height="13" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><rect x="196" y="56" width="13" height="13" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><rect x="238" y="28" width="92" height="96" rx="6" fill="currentColor" fill-opacity="0.03" stroke-width="1" stroke="currentColor"/><rect x="248" y="36" width="13" height="13" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><circle cx="254.5" cy="88.5" r="6.5" fill="currentColor" fill-opacity="0.1" stroke-width="1"/><circle cx="258" cy="85" r="3.2" fill="#E0B400" stroke-width="0.8"/><rect x="268" y="36" width="13" height="13" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><circle cx="274.5" cy="88.5" r="6.5" fill="currentColor" fill-opacity="0.1" stroke-width="1"/><circle cx="278" cy="85" r="3.2" fill="#E0B400" stroke-width="0.8"/><rect x="288" y="36" width="13" height="13" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><circle cx="294.5" cy="88.5" r="6.5" fill="currentColor" fill-opacity="0.1" stroke-width="1"/><circle cx="298" cy="85" r="3.2" fill="#E0B400" stroke-width="0.8"/><rect x="308" y="36" width="13" height="13" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><circle cx="314.5" cy="88.5" r="6.5" fill="currentColor" fill-opacity="0.1" stroke-width="1"/><circle cx="318" cy="85" r="3.2" fill="#E0B400" stroke-width="0.8"/><rect x="248" y="56" width="13" height="13" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><circle cx="254.5" cy="108.5" r="6.5" fill="currentColor" fill-opacity="0.1" stroke-width="1"/><circle cx="258" cy="105" r="3.2" fill="#E0B400" stroke-width="0.8"/><rect x="268" y="56" width="13" height="13" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><circle cx="274.5" cy="108.5" r="6.5" fill="currentColor" fill-opacity="0.1" stroke-width="1"/><circle cx="278" cy="105" r="3.2" fill="#E0B400" stroke-width="0.8"/><rect x="288" y="56" width="13" height="13" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><circle cx="294.5" cy="108.5" r="6.5" fill="currentColor" fill-opacity="0.1" stroke-width="1"/><circle cx="298" cy="105" r="3.2" fill="#E0B400" stroke-width="0.8"/><rect x="308" y="56" width="13" height="13" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><circle cx="314.5" cy="108.5" r="6.5" fill="currentColor" fill-opacity="0.1" stroke-width="1"/><circle cx="318" cy="105" r="3.2" fill="#E0B400" stroke-width="0.8"/><rect x="92" y="166" width="13" height="13" class="uf" fill-opacity="0.6" stroke-width="1" stroke="currentColor"/><circle cx="190" cy="172.5" r="6.5" fill="currentColor" fill-opacity="0.1" stroke-width="1"/>
<g fill="currentColor" stroke="none" font-size="12"><text x="60" y="18" text-anchor="middle" font-weight="700">Usual</text><text x="60" y="142" text-anchor="middle" font-size="11">α and β in step</text><text x="60" y="156" text-anchor="middle" font-size="11"></text><text x="172" y="18" text-anchor="middle" font-weight="700">β thalassaemia</text><text x="172" y="142" text-anchor="middle" font-size="11">too few β chains</text><text x="172" y="156" text-anchor="middle" font-size="11">(quantity)</text><text x="284" y="18" text-anchor="middle" font-weight="700">Sickle-cell</text><text x="284" y="142" text-anchor="middle" font-size="11">every β chain</text><text x="284" y="156" text-anchor="middle" font-size="11">changed (quality)</text><text x="112" y="177">α chain</text><text x="204" y="177">β chain</text></g>
</svg>
caption: Squares are α chains and circles β chains.
part: 60, 58 | Usual | As many α as β chains.
part: 172, 88 | β thalassaemia | β chains are normal but too few.
part: 284, 98 | Sickle-cell | Enough β chains, each with one wrong amino acid.
```

- **α thalassaemia:** genes **HBA1 and HBA2** on **chromosome 16**. A person has four copies; the more are lost, the fewer α chains.
- **β thalassaemia:** one gene, **HBB**, on **chromosome 11**.
- Both are **autosomal recessive** and cause **anaemia**.

So thalassaemia is a **quantitative** problem and sickle-cell anaemia a **qualitative** one.

```ng-fill
id: ch04-five-disorders
title: Five disorders, what is wrong
cols: Disorder | What fails, and how it passes
row: Haemophilia | [[a clotting protein; X-linked recessive]]
row: Colour blindness | [[red or green cones; X-linked recessive]]
row: Sickle-cell anaemia | [[β-globin is faulty; autosomal recessive]]
row: Thalassaemia | [[too little α or β globin; autosomal recessive]]
row: Phenylketonuria | [[one enzyme; autosomal recessive]]
```

**In one breath:** Thalassaemia: too few globin chains (α genes on chromosome 16, β on 11). Quantitative; sickle-cell is qualitative.

## One chromosome too many

*NCERT 4.8.3 · Figures 4.16, 4.17*

If a chromosome pair fails to separate, one gamete gets two copies and another gets none.

```ng-figure
id: ch04-nondisj
title: When a pair does not part
svg:
<svg viewBox="0 2 344 230" role="img" aria-label="When a chromosome pair does not separate, one gamete gets two and another none" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<circle cx="172" cy="44" r="26" fill="none"/><rect x="161" y="35" width="6" height="18" rx="3" class="uf" fill-opacity="0.6" stroke="currentColor" stroke-width="1"/><rect x="177" y="35" width="6" height="18" rx="3" fill="#E0B400" stroke-width="1"/><path d="M150,62L106,86M112.0,86.0L106,86L109.2,81.0"/><path d="M194,62L238,86M234.8,81.0L238,86L232.0,86.0"/><circle cx="88" cy="106" r="22" fill="none"/><rect x="77" y="97" width="6" height="18" rx="3" class="uf" fill-opacity="0.6" stroke="currentColor" stroke-width="1"/><rect x="93" y="97" width="6" height="18" rx="3" fill="#E0B400" stroke-width="1"/><circle cx="256" cy="106" r="22" fill="none"/><path d="M88,130L88,156M90.9,150.7L88,156L85.1,150.7"/><path d="M256,130L256,156M258.9,150.7L256,156L253.1,150.7"/><circle cx="88" cy="184" r="26" fill="none"/><rect x="73" y="175" width="6" height="18" rx="3" class="uf" fill-opacity="0.6" stroke="currentColor" stroke-width="1"/><rect x="85" y="175" width="6" height="18" rx="3" fill="#E0B400" stroke-width="1"/><rect x="97" y="175" width="6" height="18" rx="3" class="uf" fill-opacity="0.6" stroke="currentColor" stroke-width="1"/><circle cx="256" cy="184" r="26" fill="none"/><rect x="253" y="175" width="6" height="18" rx="3" class="uf" fill-opacity="0.6" stroke="currentColor" stroke-width="1"/>
<g fill="currentColor" stroke="none" font-size="12"><text x="172" y="14" text-anchor="middle" font-size="11">Chromosome 21 pair fails to part</text><text x="20" y="102" font-size="11">gamete</text><text x="20" y="116" font-size="11">with 2</text><text x="286" y="102" font-size="11">gamete</text><text x="286" y="116" font-size="11">with none</text><text x="98" y="146" font-size="11">+ normal gamete</text><text x="266" y="146" font-size="11">+ normal</text><text x="88" y="226" text-anchor="middle" font-weight="700">three: trisomy, 47</text><text x="256" y="226" text-anchor="middle" font-weight="700">one: 45</text></g>
</svg>
caption: Only chromosome 21 is drawn.
part: 172, 60 | The failure | Both copies go to one side.
part: 88, 90 | Gamete with two | 24 chromosomes instead of 23.
part: 88, 184 | Trisomy 21 | Down's syndrome: 47 chromosomes.
part: 256, 184 | Only one copy | For most chromosomes this is not survived.
```

- **[[Aneuploidy]]:** gain or loss of one or a few chromosomes, when chromatids fail to separate in cell division.
- **[[Polyploidy]]:** a whole extra **set**, when cytokinesis fails after telophase. Common in plants.

```ng-fill
id: ch04-chromosomal-disorders
title: Chromosomal disorders
cols: Disorder | Chromo­somes | Key features
row: Down's syndrome | [[trisomy 21 (47)]] | short; furrowed tongue; palm crease; slow develop­ment
row: Kline­felter's | [[XXY (47)]] | [[male; breasts develop; sterile]]
row: Turner's | [[XO (45)]] | [[female; sterile; rudi­mentary ovaries]]
```

Other signs of Down's syndrome (Langdon Down, 1866) are a small round head and a partly open mouth. Breast development in Klinefelter's is called **gynaecomastia**. In Turner's, other secondary sexual characters are also missing.

```ng-mnemonic
id: ch04-chromosomal-hooks
title: Down, Klinefelter, Turner
trick: **Down to 21** · **Kline-fella has an eXtra X** · **Turner turns up with One X**
meaning: Down's: trisomy 21. Klinefelter's: XXY, a sterile male. Turner's: XO, a sterile female.
prompt: What is the karyotype in Klinefelter's and in Turner's syndrome?
```

**In one breath:** Chromatids fail to separate: aneuploidy. Trisomy 21 Down's, XXY Klinefelter's, XO Turner's. Polyploidy: a whole extra set.

## The family, solved

*Whole chapter*

```ng-figure
id: ch04-solved
title: What each one carried
svg:
<svg viewBox="0 4 344 190" role="img" aria-label="Family tree: father, mother, daughter Meera and son Arjun" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" font-family="sans-serif">
<path d="M88,46H256M172,46V104M88,104H256M88,104V124M256,104V124"/><rect x="56" y="30" width="32" height="32" class="uf" fill-opacity="0.35" stroke="currentColor"/><circle cx="272" cy="46" r="16" class="uf" fill-opacity="0.35" stroke="currentColor"/><circle cx="88" cy="140" r="16" class="uf" fill-opacity="0.08" stroke="currentColor"/><rect x="240" y="124" width="32" height="32" class="uf" fill-opacity="0.75" stroke="currentColor"/>
<g fill="currentColor" stroke="none" font-size="12"><text x="72" y="20" text-anchor="middle" font-weight="700">Father</text><text x="272" y="20" text-anchor="middle" font-weight="700">Mother</text><text x="72" y="78" text-anchor="middle">Iᴮ i</text><text x="72" y="93" text-anchor="middle">X Y</text><text x="272" y="78" text-anchor="middle">Iᴬ i</text><text x="272" y="93" text-anchor="middle">X Xᶜ</text><text x="88" y="174" text-anchor="middle" font-weight="700">Meera: i i</text><text x="88" y="189" text-anchor="middle">XX or XXᶜ</text><text x="256" y="174" text-anchor="middle" font-weight="700">Arjun: Iᴬ Iᴮ</text><text x="256" y="189" text-anchor="middle">Xᶜ Y</text></g>
</svg>
caption: Tint is the shade of the skin.
part: 72, 46 | Father | Gave i to Meera and Iᴮ to Arjun.
part: 272, 46 | Mother | Gave i to Meera; gave Iᴬ and Xᶜ to Arjun.
part: 88, 140 | Meera | Two hidden copies of i met in her.
part: 256, 140 | Arjun | His only X came from his mother.
```

- **Meera's group O:** her parents are $I^Bi$ and $I^Ai$. Each gave $i$.
- **Arjun's group AB:** the same parents gave $I^B$ and $I^A$, and both show.
- **Arjun's colour blindness:** his X came from his mother, a carrier. His father gave him a Y, so nothing could cover it.
- **Light and dark:** with three pairs like AaBbCc in each parent, one child got few dominant alleles and the other many.

Two carried, one given. Nothing was wrong with this family.

```ng-explain
id: ch04-family-next
prompt: Their next child: what is the chance of a colour-blind boy of group O? Show the multiplication.
lines: 3
answer: Group O needs i from both: ½ × ½ = ¼. A colour-blind boy needs Y from the father and the affected X from the mother: ½ × ½ = ¼. The genes are on different chromosomes, so multiply: ¼ × ¼ = 1/16.
```

**In one breath:** Write what each parent carries, what each can give, and multiply.
