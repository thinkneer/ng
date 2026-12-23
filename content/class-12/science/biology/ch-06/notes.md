# Ch 6 · Evolution

Evolution is the story of how today's living things came from earlier forms over billions of years. This chapter moves from the origin of life to the evidence that evolution happened, to the mechanism Darwin proposed, the maths of Hardy and Weinberg, and finally our own ancestry. Learn the examples precisely: homologous vs analogous organs, Darwin's finches, peppered moths and the brain sizes of human ancestors are favourites.

:::tip You need from earlier
- **Allele, genotype, homozygous, heterozygous** (Class 12, Ch 4).
- **Mutation and recombination** make new variation (Class 12, Ch 4 and Ch 5).
- **The square of a sum:** $(p+q)^2=p^2+2pq+q^2$ (Class 9 Maths).
- **Root and stem:** which plant parts are modified stems (Class 11, Morphology of Flowering Plants).
:::

## Origin of life

The universe is very old, almost 20 billion years by NCERT's account, and Earth formed about **4.5 billion years** ago. Early Earth had no atmosphere as we know it; water vapour, methane, carbon dioxide and ammonia released from molten material covered the surface. Ultraviolet rays from the Sun split water into hydrogen and oxygen, and oxygen combined with ammonia and methane to form water, carbon dioxide and other gases. Life appeared about **4 billion years** ago.

Several ideas were proposed. Early Greek thinkers believed units of life called spores travelled to different planets (**[[panspermia]]**). For a long time people believed in **[[spontaneous generation|spontaneous-generation]]**: life arising from decaying matter. **Louis Pasteur** disproved it: in pre-sterilised flasks no life came from killed yeast, while in flasks open to air new organisms appeared.

**Oparin** (Russia) and **Haldane** (England) proposed that the first life came from pre-existing non-living organic molecules such as RNA and protein, and that its formation was preceded by **[[chemical evolution|chemical-evolution]]**: the formation of diverse organic molecules from inorganic ones under the conditions of early Earth (high temperature, volcanic storms, a reducing atmosphere of CH₄, NH₃ and water vapour).

In **1953**, **S. L. Miller** tested this. In a closed flask he passed electric discharges through **CH₄, H₂, NH₃ and water vapour at 800 °C**, and **amino acids** formed. Others obtained sugars, nitrogen bases, pigments and fats in similar experiments. The first non-cellular forms of life could have appeared about 3 billion years ago as giant molecules (RNA, proteins, polysaccharides) that could reproduce, and the first cellular forms about 2000 million years ago.

<aside class="side-note"><b>Side note:</b> Today the best measurements put the age of the universe at about 13.8 billion years. The textbook's "almost 20 billion" is an older estimate; write the textbook figure if a question asks for it.</aside>

```ng-figure
id: ch06-miller
title: Miller's experiment
svg:
<svg viewBox="0 0 330 204" role="img" aria-label="Miller's apparatus: spark chamber, condenser, trap and boiling flask" fill="none" stroke="currentColor">
<circle cx="230" cy="62" r="40" stroke-width="1.6"/>
<path stroke-width="1.4" d="M70,122V30H230V22M230,102V172M230,172V186H110V150H98"/>
<path stroke-width="2" d="M204,36L221,55M256,36L239,55"/>
<path stroke="#E0B400" stroke-width="2" d="M221,55l5,-4l3,6l4,-5l3,5l3,-2"/>
<rect class="u" x="219" y="116" width="22" height="42" stroke-width="1.4"/>
<path class="u" d="M241,122h10M219,152h-10"/>
<circle cx="70" cy="150" r="28" stroke-width="1.6"/>
<path class="uf" stroke="none" fill-opacity="0.3" d="M43,156A28,28,0,0,0,97,156Z"/>
<path stroke-width="1.2" d="M62,196l8,-14l8,14z"/>
<g fill="#E0B400" stroke="none"><circle cx="160" cy="183" r="2.5"/><circle cx="170" cy="183" r="2.5"/><circle cx="180" cy="183" r="2.5"/></g>
<g fill="currentColor" stroke="none" font-size="10"><text x="200" y="76">CH₄ NH₃</text><text x="206" y="88">H₂ H₂O</text><text x="262" y="30">Electrodes</text><text x="276" y="56">Spark</text><text x="248" y="140">Condenser</text><text x="76" y="76">Water</text><text x="76" y="88">vapour</text><text x="2" y="134">Boiling</text><text x="2" y="146">water</text><text x="84" y="198">Heat</text><text x="126" y="200">Amino acids collect</text></g>
</svg>
caption: Electric sparks pass through CH₄, NH₃, H₂ and water vapour; after cooling, amino acids collect in the trap. Our simplified drawing.
part: 240, 92 | Spark chamber | Holds CH₄, NH₃, H₂ and water vapour (a model early atmosphere).
part: 204, 36 | Electrodes | Electric discharge supplies energy, like lightning.
part: 230, 137 | Condenser | Cools the gases so water and products condense.
part: 70, 160 | Boiling water | Supplies water vapour; the model ocean.
part: 170, 186 | Trap | Amino acids collect here after about a week.
```

```ng-steps
id: ch06-miller-steps
title: Miller's experiment, in order
step: A closed flask holds **CH₄, H₂, NH₃ and water vapour** (Miller used **800 °C**).
step: **Electric discharges** pass through the gases (energy, like early lightning).
step: The mixture is **cooled** in a condenser; water and products condense.
step: Products collect in a trap: **amino acids** form. Chemical evolution is possible.
```

```ng-draw
id: ch06-draw-miller
title: Draw Miller's apparatus
svg: ref: notes#ch06-miller
time: 5
```

```ng-fill
id: ch06-origin-names
title: Name the idea or the person
cols: Idea or test | Name
row: Life came as spores from space | [[panspermia]]
row: Life arises from decaying matter | [[spontaneous generation]]
row: Sterilised flasks stay lifeless | [[Louis Pasteur]]
row: First molecules, then life | [[Oparin and Haldane]]
row: Sparks in gases give amino acids | [[S. L. Miller, 1953]]
```

**In one breath:** Earth about 4.5 billion years old, life about 4 billion. Pasteur disproved spontaneous generation; Oparin and Haldane proposed chemical evolution; Miller (1953) made amino acids from CH₄, H₂, NH₃ and water vapour with electric discharge at 800 °C.

## Evidences for evolution

**[[Fossils|fossil]].** Fossils are remains of hard parts of life forms preserved in rocks. Rock layers are laid down one above another, so each layer shows life of its time. Older layers have different, often simpler, life forms than younger ones, and many are [[extinct]] (dinosaurs, for example). The age of fossils is found by **[[radioactive dating|radioactive-dating]]**. Fossils show that life forms have changed over time.

**Comparative anatomy and morphology.** Similarities and differences between organisms today and those of the past reveal common ancestry.

- **[[Homologous organs|homologous-organs]]** have the **same basic structure** (and origin) but perform **different functions**. The forelimbs of whales, bats, cheetahs and humans all have humerus, radius, ulna, carpals, metacarpals and phalanges, but they swim, fly, run and grasp. Vertebrate hearts and brains are homologous too. In plants, the **thorns of *Bougainvillea*** and the **tendrils of *Cucurbita*** are homologous. Homology arises from **[[divergent evolution|divergent-evolution]]**: one ancestral structure adapted to different needs.
- **[[Analogous organs|analogous-organs]]** have **different structures** but perform **similar functions**. The wings of a butterfly and of a bird; the eye of an octopus and of a mammal; the flippers of a penguin and of a dolphin; and the sweet potato (a root modification) and the potato (a stem modification) are analogous. Analogy arises from **[[convergent evolution|convergent-evolution]]**: different structures evolving for the same function in similar habitats.

```ng-figure
id: ch06-forelimbs
title: One plan, four jobs
svg:
<svg viewBox="0 0 340 238" role="img" aria-label="Forelimb bones of human, cheetah, whale and bat in matching colours" fill="none" stroke="currentColor">
<path class="uf" fill-opacity="0.1" stroke="none" d="M280,84L300,140L331,192Q322,196,318,208Q308,204,300,210Q292,201,282,200Q270,170,280,84Z"/><g stroke-linecap="round" stroke-linejoin="round"><path class="u" stroke-width="8" d="M92,44L92,92"/><path stroke="#E0B400" stroke-width="4.5" d="M88,100L85,142M96,100L99,142"/><path stroke-width="3" d="M81.4,166.2L75.6,173.8M72.8,178.4L70.2,183.6M87.6,167.7L85.4,183.3M84.8,188.7L84.2,200.3M92.0,168.7L92.0,185.3M92.0,190.7L92.0,204.3M96.4,167.7L98.6,183.3M99.2,188.7L99.8,200.3M100.9,165.6L105.1,178.4M106.6,183.6L108.4,192.4"/></g><g stroke-width="1.2"><circle cx="85" cy="150" r="2.7"/><circle cx="92" cy="151" r="2.7"/><circle cx="99" cy="150" r="2.7"/><circle cx="88" cy="157" r="2.7"/><circle cx="96" cy="157" r="2.7"/></g><g stroke-linecap="round" stroke-linejoin="round"><path class="u" stroke-width="8" d="M166,44L156,80"/><path stroke="#E0B400" stroke-width="4.5" d="M154,88L160,136M162,86L167,136"/><path stroke-width="3" d="M157.8,158.7L156.2,181.3M154.8,186.4L151.2,193.6M161.9,158.7L161.1,184.3M160.0,189.5L157.0,197.5M166.0,158.7L166.0,184.3M165.4,189.6L163.6,198.4M170.1,157.7L170.9,181.3M170.8,186.7L170.2,194.3"/></g><g stroke-width="1.2"><circle cx="160" cy="143" r="2.7"/><circle cx="167" cy="143" r="2.7"/><circle cx="163" cy="149" r="2.7"/></g><g stroke-linecap="round" stroke-linejoin="round"><path class="u" stroke-width="15" d="M228,46L228,64"/><path stroke="#E0B400" stroke-width="10" d="M221,74L218,98M235,74L238,98"/><path stroke-width="4.5" d="M210.6,119.2L207.4,126.8M205.2,133.3L203.8,138.7M218.2,125.3L214.8,138.7M213.4,145.4L211.6,156.6M210.6,163.4L209.4,172.6M227.8,128.4L227.2,142.6M226.8,149.4L226.2,162.6M225.8,169.4L225.2,182.6M224.8,189.4L224.2,200.6M236.3,125.4L237.7,138.6M238.2,145.4L238.8,156.6M239.0,163.4L239.0,172.6M244.4,118.1L247.6,124.9M249.8,131.3L251.2,136.7"/></g><g stroke-width="1.2"><circle cx="216" cy="107" r="3.4"/><circle cx="224" cy="109" r="3.4"/><circle cx="232" cy="109" r="3.4"/><circle cx="240" cy="107" r="3.4"/><circle cx="228" cy="116" r="3.4"/></g><g stroke-linecap="round" stroke-linejoin="round"><path class="u" stroke-width="5" d="M290,44L280,84"/><path stroke="#E0B400" stroke-width="3" d="M280,92L300,140M286,92L302,132"/><path stroke-width="1.8" d="M307.6,138.6L312.4,134.4M308.3,151.7L320.7,168.3M322.8,171.9L330.2,190.1M305.7,154.0L313.3,176.0M314.3,180.1L317.7,205.9M303.0,155.1L303.0,179.9M302.8,184.1L300.2,207.9M299.3,155.0L291.7,176.0M290.2,179.9L282.8,198.1"/></g><g stroke-width="1.2"><circle cx="301" cy="146" r="2"/><circle cx="306" cy="143" r="2"/></g><path stroke-opacity="0.5" stroke-dasharray="2 3" d="M56,66H84M56,120H80M50,152H78M46,188H76"/><g fill="currentColor" stroke="none" font-size="11"><text x="2" y="70">Humerus</text><text x="2" y="117">Radius</text><text x="2" y="130">and ulna</text><text x="2" y="156">Carpals</text><text x="2" y="186">Hand</text><text x="2" y="199">bones</text><g text-anchor="middle"><text x="92" y="230">Human</text><text x="162" y="230">Cheetah</text><text x="228" y="230">Whale</text><text x="300" y="230">Bat</text></g></g>
</svg>
caption: Matching colours are matching bones: humerus, radius and ulna, carpals, then the metacarpals and phalanges of the hand. Only their sizes differ. Our simplified drawing, not to scale.
part: 92, 24 | Human: grasps | Five movable fingers with an opposable thumb.
part: 162, 24 | Cheetah: runs | Long, straight bones close together give a long stride.
part: 228, 24 | Whale: swims | Short, thick arm bones and long rows of finger bones make a paddle.
part: 292, 24 | Bat: flies | Very long, thin finger bones hold the wing skin open.
```

```ng-video
id: ch06-video-homologous
title: Homologous & analogous structures | Heredity & Evolution | Biology | Khan Academy
youtube: https://www.youtube.com/watch?v=m0_W3xXIgDE
channel: Khan Academy India - English
note: Then rule two columns on paper, homologous and analogous, and put three pairs of your own in each.
```

```ng-compare
id: ch06-homologous-vs-analogous
title: Homologous vs analogous organs
cols: Homologous organs | Analogous organs
row: Structure and origin | same | different
row: Function | different | similar
row: Evolution | divergent | convergent
row: Examples | forelimbs of whale, bat, cheetah, human; thorn of *Bougainvillea* and tendril of *Cucurbita* | wings of butterfly and bird; eyes of octopus and mammals; flippers of penguin and dolphin; sweet potato (root) and potato (stem)
```

**Molecular similarities.** Similar proteins and genes performing a given function in different organisms point to common ancestry.

**Embryology.** Ernst Haeckel noted features common to all vertebrate embryos that are absent in adults, such as a row of vestigial gill slits behind the head, which are functional only in fish. **Karl Ernst von Baer** disproved the idea that embryos pass through the adult stages of other animals.

**Natural selection in action.** In England, before industrialisation set in (around 1850), collections showed more **white-winged** peppered moths on trees than dark ones; collections made after industrialisation (around 1920) showed more **dark-winged** moths. After industrialisation, soot darkened the tree trunks and killed the light-coloured **[[lichens|lichen]]** covering them, so white moths were easily spotted by predators while dark ones were [[camouflaged|camouflage]]. In unpolluted areas white moths remained common. The selection worked on existing variation; no moth changed its colour. Lichens are also indicators of air pollution, since they cannot grow in polluted areas. Similar human-driven selection is seen in the resistance of weeds to herbicides, pests to pesticides and microbes to antibiotics, over months or years, not centuries: this is **anthropogenic evolution**.

:::tip Thorn and tendril
The thorn of *Bougainvillea* and the tendril of *Cucurbita* are homologous (both modified stems); potato and sweet potato are analogous (stem vs root).
:::

```ng-mnemonic
id: ch06-homo-ana
title: Homologous or analogous?
trick: **Homo** = same **Home** (origin) · **Ana** = same **Action** (function)
meaning: Homologous: same basic structure and origin, different function (divergent). Analogous: same function, different structure (convergent).
prompt: Wings of a butterfly and a bird: homologous or analogous?
```

```ng-steps
id: ch06-peppered-moth
title: Industrial melanism in peppered moths
step: **Before 1850**: lichen-covered pale trunks; **white-winged** moths were camouflaged and outnumbered dark ones.
step: Industrial **soot** killed the lichens and darkened tree trunks.
step: Birds now spotted and ate the **white** moths more easily.
step: **By 1920**: **dark-winged** moths outnumbered white ones. Selection changed the population, not individual moths.
```

```ng-fill
id: ch06-which-kind
title: Same plan or same job?
cols: Pair | Your answer
row: Arm of a human, flipper of a whale | [[homologous (divergent)]]
row: Wing of a bird, wing of a butterfly | [[analogous (convergent)]]
row: Potato, sweet potato | [[analogous: stem and root]]
row: *Bougainvillea* thorn, *Cucurbita* tendril | [[homologous: both are stems]]
row: Eye of an octopus, eye of a mammal | [[analogous (convergent)]]
```

**In one breath:** Fossils in rock layers (dated radioactively); homologous organs (same structure, different function, divergent evolution) and analogous organs (different structure, same function, convergent evolution); molecular similarity; embryology (von Baer corrected Haeckel); peppered moths and drug resistance show natural selection at work.

## Adaptive radiation

**[[Adaptive radiation|adaptive-radiation]]** is the evolution of different [[species]] in a geographical area, starting from one point and spreading to other areas (habitats). Charles **Darwin** saw a striking example on the **Galapagos Islands**: a variety of small black birds, now called **Darwin's finches**. From an original seed-eating ancestor, finches evolved with beaks altered for different foods, including insects, and became different species.

Another example is the **Australian [[marsupials|marsupial]]**. From an ancestral stock, many marsupials evolved in Australia, each different from the others: the koala, kangaroo, wombat, sugar glider, Tasmanian wolf, marsupial mole and others.

When more than one adaptive radiation occurs in an isolated area, representing different habitats, the result is **convergent evolution**. **Placental mammals** in other parts of the world show adaptive radiation into forms that look like the matching marsupials: placental wolf and Tasmanian wolf, flying squirrel and flying phalanger, mole and marsupial mole, lemur and spotted cuscus, anteater and numbat.

```ng-compare
id: ch06-radiation-vs-convergence
title: Adaptive radiation vs convergent evolution
cols: Adaptive radiation | Convergent evolution
row: Starts from | one ancestor | different ancestors
row: Result | many different forms in different habitats | unrelated forms that look alike
row: Example | Darwin's finches; Australian marsupials | placental wolf and Tasmanian wolf; flying squirrel and flying phalanger
```

```ng-video
id: ch06-video-finches
title: Galapagos Finch Evolution — HHMI BioInteractive Video
youtube: https://www.youtube.com/watch?v=mcM23M-CCog
channel: biointeractive
note: Then draw one ancestor finch with three arrows to three foods (seeds, insects, cactus) and sketch the beak that suits each.
```

```ng-fill
id: ch06-look-alikes
title: Find the marsupial look-alike
cols: Placental mammal | Australian marsupial
row: Wolf | [[Tasmanian wolf]]
row: Flying squirrel | [[flying phalanger]]
row: Mole | [[marsupial mole]]
row: Lemur | [[spotted cuscus]]
row: Anteater | [[numbat]]
```

**In one breath:** Adaptive radiation = many species from one ancestor spreading into different habitats: Darwin's finches (Galapagos) and Australian marsupials. Look-alike placental and marsupial pairs (wolf and Tasmanian wolf) show convergent evolution.

## Darwin's theory and the mechanism of evolution

During his voyage on **HMS Beagle**, Darwin saw that existing living forms share similarities with each other and with forms that lived millions of years ago, many now extinct. He concluded that populations vary, and that variations which help survival and reproduction become more common. Alfred **Wallace**, working in the **Malay Archipelago**, reached similar conclusions.

Darwin's idea rests on two key concepts: **branching descent** and **[[natural selection|natural-selection]]**. Members of a population vary, resources are limited, and those better fitted to their environment leave more progeny. For Darwin, **[[fitness]]** means **reproductive fitness**: the ability to leave more offspring. Over generations, nature selects the fit, and new types of organisms arise.

What causes variation? Darwin did not know. Working on the evening primrose (***Oenothera lamarckiana***), **Hugo de Vries** proposed that evolution is driven by **[[mutation]]**: large, sudden changes. He called single-step large mutation **[[saltation]]**. Darwinian variations are small and directional, while de Vries' mutations are random and directionless. Today we know that mutation and genetic recombination supply variation and natural selection sorts it.

```ng-explain
id: ch06-explain-resistance
prompt: An antibiotic cured a hospital's patients for years; now it often fails. In three lines, explain this with variation and natural selection. Do not write that the bacteria "learnt" or "tried".
lines: 3
answer: The bacteria already varied, and by chance mutation a few could survive the drug. Each course of the antibiotic killed the sensitive ones, so the resistant ones left more offspring. After many generations most of the population is resistant: the population changed, not any single bacterium.
```

**In one breath:** Darwin (HMS Beagle) and Wallace (Malay Archipelago): branching descent + natural selection; fitness = reproductive fitness. de Vries (*Oenothera*): mutations, saltation; random and directionless, unlike Darwin's small directional variations.

## Hardy–Weinberg principle

In a population, the frequency of each [[allele]] can be measured. The **Hardy–Weinberg principle** says that allele frequencies in a population are **stable and constant from generation to generation** if nothing disturbs them. This state is **[[genetic equilibrium|genetic-equilibrium]]**. The total of all alleles at a locus is constant, so the frequencies add up to 1.

:::formula Hardy–Weinberg equation
$p + q = 1$ and $p^2 + 2pq + q^2 = 1$, where $p$, $q$ are allele frequencies; $p^2$, $q^2$ are homozygote frequencies; $2pq$ is the heterozygote frequency.
:::

When measured frequencies differ from the expected values, evolution is happening. **Five factors** disturb the equilibrium: **gene migration or [[gene flow|gene-flow]]** (alleles added or lost as individuals move between populations), **[[genetic drift|genetic-drift]]** (chance changes in small populations; if a small group founds a new population, its allele frequencies may differ sharply from the original, the **[[founder effect|founder-effect]]**), **mutation**, **genetic recombination** during gamete formation, and **natural selection**.

:::skeleton Worked example: carrier frequency
*In a population, 1 in 400 people has a recessive disorder (aa). Find the frequency of carriers.*<br>
$q^2 = 1/400 = 0.0025$, so $q = 0.05$ [1]<br>
$p = 1 - q = 0.95$ [½]<br>
Carriers $= 2pq = 2 \times 0.95 \times 0.05 = 0.095$, about **9.5%** [1½]
:::

```ng-numerical
id: ch06-carrier-frequency
title: Carrier frequency from the number affected
question: In a population in Hardy–Weinberg equilibrium, 1 in {{N}} people has a recessive disorder (aa). What percentage of the population are carriers (Aa)?
var: N | 100 | 2500 | 100
let: q = sqrt(1/N)
let: p = 1 - q
answer: 2*p*q*100
unit: %
dp: 1
tol: 2
step: $q^2=\dfrac{1}{ {{N}} }$, so $q={{q:4}}$.
step: $p=1-q={{p:4}}$.
step: Carriers $=2pq=2\times{{p:4}}\times{{q:4}}=$ **{{2*p*q*100:1}}%**.
```

```ng-graph
id: ch06-hw-graph
title: Genotype frequencies as q changes
x: q (frequency of a) | 0 | 1
y: frequency | 0 | 1
curve: AA = p² | (1-x)^2
curve: Aa = 2pq | 2*x*(1-x)
curve: aa = q² | x^2
note: Carriers ($2pq$) peak at 0.5 when $p=q=0.5$. When $q$ is small, almost all copies of a hide in carriers, not in affected aa people.
```

Now let selection act. Suppose nobody with genotype aa ever leaves children. Does the allele a vanish? It falls quickly while it is common, then hardly at all, because the last copies sit in healthy carriers where selection cannot see them.

```ng-graph
id: ch06-hidden-allele
title: Why harmful recessive alleles linger
x: Generations | 0 | 60
y: Allele frequency q | 0 | 0.6
curve: q if aa leaves no children | q/(1+q*x)
curve: q with no selection | q
slider: q | Starting q | 0.02 | 0.6 | 0.02 | 0.5
preset: Common allele | q=0.5
preset: Rare allele | q=0.04
note: After $n$ generations $q_n=\dfrac{q_0}{1+nq_0}$. From 0.5 it needs 2 generations to halve; from 0.04 it needs 25.
```

<aside class="side-note"><b>Side note:</b> Sometimes carriers do better than both homozygotes. A person with one sickle-cell allele rarely falls ill with sickle-cell disease and is partly protected from severe malaria. So where malaria has long been common, the allele has stayed common too.</aside>

```ng-video
id: ch06-video-hardy-weinberg
title: Applying the Hardy-Weinberg equation | Grade 12 | Biology | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=ttNABNrqpxc
channel: Khan Academy India - English
note: Then solve this on paper: 16% of a population shows a recessive trait. What share are carriers? (48%)
```

```ng-mnemonic
id: ch06-hw-factors
title: Five factors that upset Hardy–Weinberg
trick: **G**ood **G**enes **M**ake **R**eal **N**ews
meaning: **G**ene flow, **G**enetic drift (founder effect), **M**utation, **R**ecombination, **N**atural selection.
prompt: Name the five factors that disturb Hardy–Weinberg equilibrium.
```

**In one breath:** Hardy–Weinberg: allele frequencies stay constant in an undisturbed population, $p^2 + 2pq + q^2 = 1$. Gene flow, genetic drift (founder effect), mutation, recombination and natural selection disturb it.

## Types of natural selection

Natural selection can act on a range of variation in three ways. Imagine a trait such as body size measured across a population and plotted as a bell curve.

- **[[Stabilising selection|stabilising-selection]]**: individuals with the **mean** (average) value are favoured; more individuals acquire the mean character value and the curve becomes narrower and taller.
- **[[Directional selection|directional-selection]]**: individuals at **one extreme** are favoured; more individuals acquire a value other than the mean, and the peak shifts in one direction.
- **[[Disruptive selection|disruptive-selection]]**: individuals at **both extremes** are favoured; the curve develops two peaks.

```ng-figure
id: ch06-selection
title: Three types of natural selection
svg:
<svg viewBox="0 0 330 120" role="img" aria-label="Stabilising, directional and disruptive selection curves">
<path stroke="currentColor" stroke-opacity="0.5" fill="none" d="M8,96H102M118,96H212M228,96H322"/>
<path fill="none" stroke="currentColor" stroke-dasharray="3 2" d="M8,96C30,94,40,40,55,40S80,94,102,96M118,96C140,94,150,40,165,40S190,94,212,96M228,96C250,94,260,40,275,40S300,94,322,96"/>
<path class="u" fill="none" stroke-width="2" d="M20,96C40,94,48,14,55,14S70,94,90,96M140,96C162,94,170,42,182,42S204,94,212,94M228,96C238,94,246,44,256,44S268,82,275,82S286,44,294,44S312,94,322,96"/>
<g font-size="9" fill="currentColor" text-anchor="middle"><text x="55" y="112">Stabilising</text><text x="165" y="112">Directional</text><text x="275" y="112">Disruptive</text></g>
</svg>
caption: Dashed: the original population; coloured: after selection. Stabilising narrows around the mean, directional shifts the peak, disruptive splits it into two.
part: 55, 18 | Stabilising selection | Mean favoured: the peak gets taller and narrower.
part: 182, 44 | Directional selection | One extreme favoured: the peak shifts.
part: 256, 46 | Disruptive selection | Both extremes favoured: two peaks.
part: 150, 58 | Original population | Dashed bell curve before selection.
```

```ng-draw
id: ch06-draw-selection
title: Draw the three selection curves
svg: ref: notes#ch06-selection
time: 4
```

<aside class="side-note"><b>Side note:</b> Directional selection has been watched as it happened. In 1977 a drought on the small Galápagos island of Daphne Major left mostly large, hard seeds. Finches with deeper beaks survived better, and their young had deeper beaks than the generation before.</aside>

```ng-fill
id: ch06-name-selection
title: Which kind of selection?
cols: What happens | Type
row: Tiny and huge babies survive less | [[stabilising]]
row: Soot favours dark moths | [[directional]]
row: Only tiny and huge seeds are left | [[disruptive]]
row: Drug spares resistant bacteria | [[directional]]
```

**In one breath:** Stabilising favours the mean, directional favours one extreme, disruptive favours both extremes.

## A brief account of evolution and the origin of humans

About 2000 million years ago the first cellular life forms appeared. By about 500 million years ago invertebrates were active, and jawless fish probably evolved around 350 million years ago. The first organisms to invade land were plants. Fish with stout, strong fins (lobefins) could move on land and go back to water; a lobefin, the **coelacanth**, was caught in South Africa in 1938, though it was thought extinct. These animals gave rise to the first **[[amphibians|amphibian]]**, and amphibians to **reptiles**, which laid thick-shelled eggs that do not dry up. About 200 million years ago reptiles of various sizes dominated; dinosaurs disappeared suddenly about **65 million years ago**, for reasons still debated. Mammals, which were small at first, then spread; the pouched mammals of Australia survived because of the lack of competition from other mammals.

**Human evolution.** About **15 million years ago**, [[primates|primate]] called ***Dryopithecus*** and ***Ramapithecus*** existed. They were hairy and walked like gorillas and chimpanzees; *Ramapithecus* was more man-like, *Dryopithecus* more ape-like. Man-like bones have been found in Ethiopia and Tanzania. About **2 million years ago**, ***Australopithecines*** lived in the East African grasslands; they probably hunted with stone weapons but essentially ate fruit.

```ng-fill
id: ch06-human-ancestors
title: Human ancestors
cols: Ancestor | When | Brain
row: *Homo habilis* | about 2 million years ago | [[650–800 cc]]
row: *Homo erectus* | about 1.5 million years ago | [[about 900 cc]]
row: Neanderthal | 1,00,000–40,000 years ago | [[1400 cc]]
row: *Homo sapiens* | arose in Africa | —
```

*Homo habilis* probably did not eat meat; *Homo erectus* probably did; Neanderthals buried their dead.

During the ice age, between 75,000 and 10,000 years ago, modern *Homo sapiens* arose. Pre-historic cave art developed about 18,000 years ago (one example is the Bhimbetka rock shelter in Raisen district, Madhya Pradesh). Agriculture began about 10,000 years ago, and human settlements started.

<aside class="side-note"><b>Side note:</b> The human story is still being rewritten as new bones and ancient DNA are found. Many scientists now group <i>Ramapithecus</i> with <i>Sivapithecus</i>, a relative of the orangutan. For the exam, keep to the textbook's order and dates.</aside>

:::tip Brain sizes
Habilis 650–800 cc · erectus 900 cc · Neanderthal 1400 cc. A favourite MCQ: arrange them or match them.
:::

```ng-steps
id: ch06-human-line
title: The human line, oldest first
step: ***Dryopithecus*** (more ape-like) and ***Ramapithecus*** (more man-like): about **15 million** years ago.
step: ***Australopithecines***: about **2 million** years ago, East African grasslands; stone weapons, ate mostly fruit.
step: ***Homo habilis***: first human-like being, **650–800 cc**.
step: ***Homo erectus***: about 1.5 million years ago, **900 cc**, probably ate meat.
step: **Neanderthal man**: **1400 cc**, buried their dead.
step: ***Homo sapiens***: arose in Africa; modern form during the ice age (75,000–10,000 years ago).
```

```ng-mnemonic
id: ch06-brain-sizes
title: Brain capacity in order
trick: **6-9-14**: **H**andy → **E**rect → **N**eat burial
meaning: *Homo **h**abilis* 650–800 cc → *Homo **e**rectus* 900 cc → **N**eanderthal 1400 cc.
prompt: Arrange habilis, Neanderthal and erectus by brain capacity.
```

**In one breath:** Life moved from water to land through lobefins (coelacanth) and amphibians; dinosaurs vanished 65 million years ago. Human line: *Dryopithecus*, *Ramapithecus* (15 mya) → *Australopithecus* (2 mya) → *H. habilis* (650–800 cc) → *H. erectus* (900 cc) → Neanderthal (1400 cc) → *H. sapiens* from Africa.
