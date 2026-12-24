# Ch 13 · Biodiversity and Conservation

Life on Earth is astonishingly varied, and that variety is disappearing fast. This chapter asks four questions: how much [[biodiversity]] there is and how it is spread across the planet, why it matters, why we are losing it, and how we can conserve it. It is a fact-rich chapter: numbers, examples and the [[species]]–area equation come up again and again.

:::tip You need from earlier
- **Species, genus and family:** how living things are named and grouped (Class 11, The Living World).
- **Mutualism, parasitism and competition** (Ch 11, Organisms and Populations).
- **Productivity and [[biomass]]** (Ch 12, Ecosystem).
- **Logarithms and the straight line $y=mx+c$** (Class 10 and 11 Maths).
:::

## Levels of biodiversity

The term **biodiversity** was popularised by the sociobiologist **Edward Wilson** to describe the combined diversity at all levels of biological organisation. The most important levels are:

- **[[Genetic diversity|genetic-diversity]]**: a single species can show high diversity at the genetic level over its range. The medicinal plant ***Rauwolfia vomitoria*** growing in different Himalayan ranges varies in the potency and concentration of the active chemical (**[[reserpine]]**) it makes. India has more than **50,000** genetically different strains of **rice** and **1,000** varieties of **mango**.
- **[[Species diversity|species-diversity]]**: diversity at the species level. The **Western Ghats** have a greater amphibian species diversity than the **Eastern Ghats**.
- **[[Ecological diversity|ecological-diversity]]**: diversity at the ecosystem level. India, with deserts, rain forests, mangroves, coral reefs, wetlands, estuaries and alpine meadows, has greater ecosystem diversity than a Scandinavian country like Norway.

```ng-fill
id: ch13-levels
title: Three levels of biodiversity
cols: Level | NCERT example
row: Genetic | [[*Rauwolfia vomitoria*: reserpine varies across the Himalaya; 50,000 rice strains, 1,000 mango varieties]]
row: Species | [[Western Ghats have more amphibian species than the Eastern Ghats]]
row: Ecological | [[India (deserts to coral reefs) vs Norway]]
```

**In one breath:** Biodiversity (a term popularised by Edward Wilson) is the variety of life at all levels: genetic (*Rauwolfia vomitoria* and its reserpine; 50,000 rice strains, 1,000 mango varieties), species (Western Ghats amphibians) and ecological (India against Norway).

## How many species are there?

According to the IUCN (2004), slightly more than **1.5 million** plant and animal species have been described. Nobody knows how many are still waiting. Species lists are more complete for temperate countries than for tropical ones, so biologists use a ratio:

1. Take one group of insects that has been studied exhaustively everywhere.
2. Find how many tropical species it has for each temperate species.
3. [[Extrapolate|extrapolate]] that ratio to other groups of animals and plants.

Some extreme estimates reach 20 to 50 million. **Robert May**'s more careful estimate is about **7 million**, which means that only about **22%** of all species have been recorded so far.

```ng-figure
id: ch13-hundred-species
title: If the recorded species were just 100
svg:
<svg viewBox="0 0 340 176" role="img" aria-label="One hundred squares standing for one hundred recorded species: fifty insects, twenty-two other animals, twenty-two plants and fungi, six others">
<path fill="#E0B400" fill-opacity="0.75" d="M8,8h13v13h-13ZM23.5,8h13v13h-13ZM39,8h13v13h-13ZM54.5,8h13v13h-13ZM70,8h13v13h-13ZM85.5,8h13v13h-13ZM101,8h13v13h-13ZM116.5,8h13v13h-13ZM132,8h13v13h-13ZM147.5,8h13v13h-13ZM8,23.5h13v13h-13ZM23.5,23.5h13v13h-13ZM39,23.5h13v13h-13ZM54.5,23.5h13v13h-13ZM70,23.5h13v13h-13ZM85.5,23.5h13v13h-13ZM101,23.5h13v13h-13ZM116.5,23.5h13v13h-13ZM132,23.5h13v13h-13ZM147.5,23.5h13v13h-13ZM8,39h13v13h-13ZM23.5,39h13v13h-13ZM39,39h13v13h-13ZM54.5,39h13v13h-13ZM70,39h13v13h-13ZM85.5,39h13v13h-13ZM101,39h13v13h-13ZM116.5,39h13v13h-13ZM132,39h13v13h-13ZM147.5,39h13v13h-13ZM8,54.5h13v13h-13ZM23.5,54.5h13v13h-13ZM39,54.5h13v13h-13ZM54.5,54.5h13v13h-13ZM70,54.5h13v13h-13ZM85.5,54.5h13v13h-13ZM101,54.5h13v13h-13ZM116.5,54.5h13v13h-13ZM132,54.5h13v13h-13ZM147.5,54.5h13v13h-13ZM8,70h13v13h-13ZM23.5,70h13v13h-13ZM39,70h13v13h-13ZM54.5,70h13v13h-13ZM70,70h13v13h-13ZM85.5,70h13v13h-13ZM101,70h13v13h-13ZM116.5,70h13v13h-13ZM132,70h13v13h-13ZM147.5,70h13v13h-13Z"/>
<path fill="currentColor" fill-opacity="0.4" d="M8,85.5h13v13h-13ZM23.5,85.5h13v13h-13ZM39,85.5h13v13h-13ZM54.5,85.5h13v13h-13ZM70,85.5h13v13h-13ZM85.5,85.5h13v13h-13ZM101,85.5h13v13h-13ZM116.5,85.5h13v13h-13ZM132,85.5h13v13h-13ZM147.5,85.5h13v13h-13ZM8,101h13v13h-13ZM23.5,101h13v13h-13ZM39,101h13v13h-13ZM54.5,101h13v13h-13ZM70,101h13v13h-13ZM85.5,101h13v13h-13ZM101,101h13v13h-13ZM116.5,101h13v13h-13ZM132,101h13v13h-13ZM147.5,101h13v13h-13ZM8,116.5h13v13h-13ZM23.5,116.5h13v13h-13Z"/>
<path class="uf" fill-opacity="0.7" d="M39,116.5h13v13h-13ZM54.5,116.5h13v13h-13ZM70,116.5h13v13h-13ZM85.5,116.5h13v13h-13ZM101,116.5h13v13h-13ZM116.5,116.5h13v13h-13ZM132,116.5h13v13h-13ZM147.5,116.5h13v13h-13ZM8,132h13v13h-13ZM23.5,132h13v13h-13ZM39,132h13v13h-13ZM54.5,132h13v13h-13ZM70,132h13v13h-13ZM85.5,132h13v13h-13ZM101,132h13v13h-13ZM116.5,132h13v13h-13ZM132,132h13v13h-13ZM147.5,132h13v13h-13ZM8,147.5h13v13h-13ZM23.5,147.5h13v13h-13ZM39,147.5h13v13h-13ZM54.5,147.5h13v13h-13Z"/>
<path fill="none" stroke="currentColor" stroke-width="0.9" d="M70,147.5h13v13h-13ZM85.5,147.5h13v13h-13ZM101,147.5h13v13h-13ZM116.5,147.5h13v13h-13ZM132,147.5h13v13h-13ZM147.5,147.5h13v13h-13Z"/>
<path fill="none" stroke="currentColor" stroke-width="0.7" stroke-dasharray="2 2" d="M165,42H186"/><text x="190" y="46" font-size="12" font-weight="bold" fill="currentColor">50 insects</text><text x="190" y="59" font-size="10.5" fill="currentColor">7 of every 10 animals</text>
<path fill="none" stroke="currentColor" stroke-width="0.7" stroke-dasharray="2 2" d="M165,96H186"/><text x="190" y="100" font-size="12" font-weight="bold" fill="currentColor">22 other animals</text><text x="190" y="113" font-size="10.5" fill="currentColor">72 animals in all</text>
<path fill="none" stroke="currentColor" stroke-width="0.7" stroke-dasharray="2 2" d="M165,126H186"/><text x="190" y="130" font-size="12" font-weight="bold" fill="currentColor">22 plants</text><text x="190" y="143" font-size="10.5" fill="currentColor">with algae and fungi</text>
<path fill="none" stroke="currentColor" stroke-width="0.7" stroke-dasharray="2 2" d="M165,158H186"/><text x="190" y="162" font-size="12" font-weight="bold" fill="currentColor">6 the rest</text>
</svg>
caption: Rounded shares of all recorded species. Prokaryotes are not counted here.
part: 86, 47 | Insects | The most species-rich group: more than 70% of all animals.
part: 47, 101 | Other animals | With insects, animals make up more than 70% of recorded species.
part: 86, 132 | Plants, algae and fungi | No more than 22%. Fungi alone outnumber fishes, amphibians, reptiles and mammals together.
part: 132, 155 | The rest | Groups that fit neither share.
```

These figures leave out **[[prokaryotes|prokaryote]]**. Many microbes cannot be grown in a laboratory, and the usual ways of telling species apart do not suit them. Judged by their molecules, they alone might run into millions.

India has only **2.4%** of the world's land area but **8.1%** of its species diversity, which makes it one of the **12 [[mega-diversity]] countries**. Nearly **45,000** plant species and twice as many animal species have been recorded here. If only 22% are known, more than 1,00,000 plant species and 3,00,000 animal species may still be undiscovered in India.

```ng-mnemonic
id: ch13-india-numbers
title: India's share of the world
trick: **2.4 land, 8.1 life**
meaning: India has **2.4%** of the world's land but **8.1%** of its species: one of **12** mega-diversity countries.
prompt: What share of global species diversity does India hold?
```

```ng-numerical
id: ch13-may-ratio
title: Estimating species you have not seen
question: In a well-studied insect group there are {{b}} tropical species for every {{a}} temperate ones. Another group has {{N}} known temperate species, but its tropical species were never fully listed. Estimate the total number of species in that group.
var: a | 2 | 5 | 1
var: b | 6 | 12 | 1
var: N | 200 | 800 | 100
let: T = N*b/a
answer: N + N*b/a
unit: species
dp: 0
tol: 1
step: Tropical species $={{N}}\times\dfrac{ {{b}} }{ {{a}} }={{T:0}}$.
step: Total $={{N}}+{{T:0}}=$ **{{N + N*b/a:0}} species**. The answer is only as good as the ratio.
```

<aside class="side-note"><b>Side note:</b> Why are there so many animal species, and so few plants? Animals have a nervous system and can move, so they can seek food, escape and settle in new places. Insects are also small, breed fast and change form as they grow, so a larva and an adult can live on different foods. This is an open question: write it as "possible reasons".</aside>

**In one breath:** About 1.5 million species are described; Robert May estimates about 7 million, so about 22% are known. Over 70% are animals, and over 70% of animals are insects; plants, algae and fungi make up no more than 22%. India: 2.4% of land, 8.1% of species, one of 12 mega-diversity countries.

## Latitudinal gradients

Species diversity generally **decreases from the equator towards the poles**. Tropics (23.5° N to 23.5° S) harbour more species than temperate or polar areas. Colombia, near the equator, has nearly **1,400** species of birds, New York at 41° N has **105** and Greenland at 71° N only **56**. India, largely in the tropics, has more than **1,200** species of birds. The largely tropical **Amazonian rain forest** has the greatest biodiversity on Earth: more than 40,000 species of plants, 3,000 of fishes, 1,300 of birds, 427 of mammals, 427 of amphibians, 378 of reptiles and more than 1,25,000 invertebrates.

Why are the tropics so rich? Ecologists offer three explanations:

1. **[[Speciation|speciation]] is a function of time.** Temperate regions were subjected to frequent [[glaciations|glaciation]] in the past, while tropical latitudes remained relatively undisturbed for millions of years, giving a long evolutionary time for diversification.
2. Tropical environments are **less seasonal**, relatively **more constant and predictable**, which promotes [[niche]] specialisation and greater species diversity.
3. More **solar energy** is available in the tropics, which contributes to higher productivity and, indirectly, greater diversity.

```ng-mnemonic
id: ch13-tropics-rich
title: Why the tropics are so rich
trick: **T**ime, **S**teady, **S**unshine
meaning: Long undisturbed **t**ime for speciation (no glaciations); **s**teady, less seasonal climate (niche specialisation); more **s**olar energy (higher productivity).
prompt: Give three reasons why the tropics have more species.
```

```ng-video
id: ch13-video-latitude
title: Latitudinal gradients of biodiversity | Biodiversity and conservation | Biology | Khan Academy
youtube: https://www.youtube.com/watch?v=6Hh_0AFi9Pc
channel: Khan Academy India - English
note: Close the phone and write the three reasons for tropical richness, one line each.
```

```ng-fill
id: ch13-latitudinal-birds
title: Bird species and latitude
cols: Place | Latitude | Bird species
row: Colombia | near the equator | [[about 1,400]]
row: New York | 41° N | [[105]]
row: Greenland | 71° N | [[56]]
row: India | largely tropical | [[more than 1,200]]
```

**In one breath:** Diversity falls from the equator to the poles (Colombia about 1,400 birds, New York 105, Greenland 56). The tropics are rich because they had a long undisturbed time, have a steady climate that favours niche specialisation, and get more solar energy.

## Species–area relationship

During his explorations of South American jungles, the German naturalist and geographer **Alexander von Humboldt** observed that within a region, **[[species richness|species-richness]] increases with explored area, but only up to a limit**. The relationship between species richness and area for many taxa (angiosperms, birds, bats, freshwater fishes) turns out to be a **[[rectangular hyperbola|rectangular-hyperbola]]**. On a logarithmic scale, it is a **straight line**:

:::formula Species–area relationship
$\log S = \log C + Z \log A$, or $S = CA^Z$ (S = species richness, A = area, Z = slope / regression coefficient, C = Y-intercept)
:::

Ecologists found that **Z** lies in the range **0.1 to 0.2** regardless of the taxonomic group or region. But when the relationship is analysed for **very large areas like entire continents**, the slope is much steeper, with **Z between 0.6 and 1.2**. For [[frugivorous]] (fruit-eating) birds and mammals in the tropical forests of different continents, Z is **1.15**.

```ng-graph
id: ch13-species-area-graph
title: Species–area line on log–log axes
x: log A | 0 | 4
y: log S | 0 | 6
curve: log S | log(C) + Z*x
slider: C | $C$ (intercept) | 1 | 100 | 1 | 10
slider: Z | $Z$ (slope) | 0.1 | 1.2 | 0.05 | 0.15
preset: Most regions | Z=0.15
preset: Whole continents | Z=0.9
preset: Frugivorous birds and mammals | Z=1.15
note: On log–log axes $S=CA^Z$ is a straight line of slope $Z$ and intercept $\log C$. Steeper lines (bigger $Z$) mean area matters far more.
```

```ng-numerical
id: ch13-area-increase
title: How many more species in a bigger area?
question: For a group with $Z={{Z}}$, the area surveyed is increased {{k}} times. By what factor does species richness increase?
var: Z | 0.10 | 0.20 | 0.01
var: k | 2 | 100 | 2
answer: k^Z
unit: times
dp: 2
tol: 2
step: $S=CA^Z$, so $\dfrac{S_2}{S_1}=\left(\dfrac{A_2}{A_1}\right)^Z={{k}}^{ {{Z}} }$.
step: $=$ **{{k^Z:2}} times**: a big rise in area gives only a modest rise in species.
```

```ng-figure
id: ch13-species-area
title: Species–area relationship
svg:
<svg viewBox="0 0 330 150" role="img" aria-label="Species–area curve and its log–log straight line">
<path fill="none" stroke="currentColor" stroke-width="1.2" d="M30,130V12M30,130H150M190,130V12M190,130H310"/>
<path class="u" fill="none" stroke-width="2" d="M32,128C40,70,70,40,148,30"/>
<path class="u" fill="none" stroke-width="2" d="M196,118L304,30"/>
<g font-size="9" fill="currentColor"><text x="80" y="144">Area (A)</text><text x="230" y="144">log A</text><text x="4" y="72" transform="rotate(-90 12 72)">Species (S)</text><text x="168" y="72" transform="rotate(-90 176 72)">log S</text><text x="250" y="96">slope = Z</text><text x="58" y="112">rectangular hyperbola</text></g>
</svg>
caption: Species richness rises with area and levels off (left); on log–log axes it becomes a straight line whose slope is Z (right).
part: 80, 44 | Species–area curve | Rectangular hyperbola: richness rises with area, then levels off.
part: 250, 74 | Log–log line | log S = log C + Z log A: a straight line.
part: 300, 34 | Slope = Z | Usually 0.1–0.2; 0.6–1.2 for whole continents.
part: 196, 118 | Intercept (log C) | Where the line meets the log S axis.
```

```ng-draw
id: ch13-draw-species-area
title: Draw the species–area curve and its log–log line
svg: ref: notes#ch13-species-area
time: 3
```

```ng-explain
id: ch13-explain-slope
prompt: For frugivorous birds and mammals across continents, Z is 1.15, not 0.15. In three lines, say what the steeper slope means.
lines: 3
answer: Z tells how fast species richness rises with area. With Z near 0.15, ten times the area gives only about 1.4 times the species. With Z = 1.15 it gives about 14 times. So across continents, every extra stretch of land adds many new species, because each continent has its own.
```

**In one breath:** Humboldt found that species richness rises with area up to a limit: a rectangular hyperbola, which becomes the straight line $\log S = \log C + Z\log A$ on log axes. Z is 0.1–0.2 normally and 0.6–1.2 for whole continents (1.15 for frugivorous birds and mammals).

## Importance of species diversity

Does the number of species matter for an ecosystem? For many decades ecologists believed that communities with more species tend to be more stable than those with fewer. What is **stability**? A stable community should not show too much variation in productivity from year to year; it must be resistant or [[resilient|resilience]] to occasional disturbances and resistant to invasion by alien species.

**David Tilman**'s long-term ecosystem experiments in outdoor plots found that plots with **more species showed less year-to-year variation in total biomass**. He also showed that increased diversity contributed to **higher productivity**.

The Stanford ecologist **Paul Ehrlich** explained why losing species matters with the **rivet popper hypothesis**. In an airplane (the ecosystem), all parts are joined by thousands of rivets (species). If every passenger pops a rivet to take home, the plane may not be affected at first, but as more rivets are removed it becomes dangerously weak. Losing rivets on the wings (key species that drive major ecosystem functions) is a more serious threat to flight safety than losing a few rivets on the seats or windows.

```ng-steps
id: ch13-rivet-popper
title: Ehrlich's rivet popper hypothesis
step: The **airplane** is an ecosystem; its thousands of **rivets** are species.
step: Each passenger pops a rivet and takes it home: at first the plane flies on (**redundancy**).
step: As more rivets go, the plane becomes **dangerously weak** over time.
step: Losing rivets on the **wings** (key species driving major ecosystem functions) is far more serious than losing seats' rivets.
```

```ng-video
id: ch13-video-important
title: Why is biodiversity so important? - Kim Preshoff
youtube: https://www.youtube.com/watch?v=GK_vRtHJZu4
channel: TED-Ed
note: Then draw a web of six species you know near home. Cross one out and mark every species it touches.
```

```ng-fill
id: ch13-which-rivet
title: Wing rivet or seat rivet?
cols: What is lost | Which rivet?
row: Figs that feed most fruit-eaters in a forest | [[wing: many species depend on it]]
row: One of 40 beetles that eat the same leaf | [[seat: others do its job, for now]]
row: The only bee that pollinates a tree | [[wing: the tree goes too]]
row: Ten more of those 40 beetles | [[no longer safe: each loss weakens the plane]]
```

**In one breath:** Richer communities are more stable and productive (Tilman's plots). Ehrlich's rivet popper hypothesis: each species is a rivet; losing key "wing" rivets endangers the whole ecosystem.

## How fast species are being lost

The colonisation of tropical Pacific islands by humans is said to have led to the [[extinction|extinct]] of more than 2,000 species of native birds. The **[[IUCN Red List|red-list]] (2004)** documents the extinction of **784 species** (338 vertebrates, 359 invertebrates and 87 plants) in the last 500 years. Recent extinctions include the **dodo** (Mauritius), **quagga** (Africa), **thylacine** (Australia), **Steller's sea cow** (Russia) and three subspecies of **tiger** (Bali, Javan, Caspian). The last twenty years alone saw the disappearance of 27 species. Extinctions are not random: some groups, such as **amphibians**, are more vulnerable. Currently, more than 15,500 species worldwide face the threat of extinction; **12% of all bird species, 23% of mammals, 32% of amphibians and 31% of gymnosperms** are threatened. Current extinction rates are estimated to be **100 to 1,000 times faster** than in pre-human times, and humans are largely responsible. The Earth has seen **five** [[mass extinctions|mass-extinction]] before, all before humans appeared. The one in progress is called the **sixth extinction**, and what sets it apart is its **rate**. If the trend continues, ecologists warn, nearly half of all species might be wiped out within 100 years.

Loss of biodiversity in a region may lead to a **decline in plant production**, **lowered resistance to environmental perturbations** such as drought, and **increased variability** in certain ecosystem processes such as plant productivity, water use and pest and disease cycles.

<aside class="side-note"><b>Side note:</b> The figures above are the textbook's (2004): write these in the exam. By mid-2026 the IUCN Red List had assessed about 1,76,000 species and listed about 49,500 of them as threatened. The list is longer partly because far more species have now been checked.</aside>

```ng-mnemonic
id: ch13-recent-extinctions
title: Recent extinctions
trick: **D**o **Q**uiet **T**igers **S**leep?
meaning: **D**odo (Mauritius), **Q**uagga (Africa), **T**hylacine (Australia), **S**teller's sea cow (Russia), plus three **tiger** subspecies (Bali, Javan, Caspian).
prompt: Name four recently extinct animals and where they lived.
```

```ng-graph
id: ch13-area-loss-graph
title: Cut the forest, lose the species
x: area lost (%) | 0 | 100
y: species lost (%) | 0 | 100
curve: species lost | 100*(1-(max(0,1-x/100))^Z)
slider: Z | $Z$ (slope) | 0.1 | 1.2 | 0.05 | 0.15
preset: One region | Z=0.15
preset: Whole continents | Z=1.15
note: The species–area line read backwards. With $Z=0.15$, losing half the area costs about 10% of species, but the last few per cent of forest hold a great many. It is a rough estimate, and the losses can take decades to show.
```

```ng-numerical
id: ch13-species-lost
title: How many species go with the forest?
question: A region loses {{f}}% of its forest. Taking $Z={{Z}}$, what percentage of its forest species is expected to disappear?
var: f | 20 | 90 | 5
var: Z | 0.10 | 0.20 | 0.01
let: r = 1-f/100
answer: 100*(1-(1-f/100)^Z)
unit: %
dp: 1
tol: 3
step: Fraction of area left $={{r:2}}$.
step: Fraction of species left $={{r:2}}^{ {{Z}} }={{r^Z:3}}$.
step: Species lost $=(1-{{r^Z:3}})\times100=$ **{{100*(1-r^Z):1}}%**.
```

**In one breath:** IUCN (2004): 784 extinctions in 500 years (dodo, quagga, thylacine, Steller's sea cow, three tiger subspecies), and over 15,500 species threatened. Five mass extinctions came before humans; the sixth runs 100–1,000 times faster than the pre-human rate. Loss brings lower plant production, less resistance to drought and more variable ecosystems.

## The Evil Quartet: causes of loss

Four causes, nicknamed the **"Evil Quartet"**, explain most losses today.

1. **Habitat loss and [[fragmentation|habitat-fragmentation]]**, the most important cause. Tropical rain forests once covered more than **14%** of the Earth's land surface; now they cover **no more than 6%**. The **Amazon rain forest**, so huge it is called the "**lungs of the planet**", is being cut and cleared for cultivating **soya beans** or converting to grasslands for raising **beef cattle**. When large habitats are broken into small fragments, mammals and birds that need large territories, and animals with migratory habits, are badly affected.
2. **[[Over-exploitation|over-exploitation]]**. When "need" turns to "greed", natural resources are over-exploited. Many species extinct in the last 500 years, such as **Steller's sea cow** and the **passenger pigeon**, were over-exploited by humans. Many marine fish populations are over-harvested today.
3. **Alien species invasions**. Some introduced species turn [[invasive|invasive-species]] and cause decline or extinction of native species. The **Nile perch** introduced into **Lake Victoria** in East Africa led to the extinction of an ecologically unique assemblage of more than **200 species of cichlid fish**. Invasive weeds such as **carrot grass (*Parthenium*)**, ***Lantana*** and **water hyacinth (*Eichhornia*)** threaten native species. The illegal introduction of the **African catfish *Clarias gariepinus*** for aquaculture threatens the indigenous catfishes in our rivers.
4. **[[Co-extinctions|co-extinction]]**. When a species becomes extinct, the plant and animal species associated with it obligatorily also become extinct. When a host fish species becomes extinct, its unique assemblage of parasites meets the same fate. Another example is a co-evolved plant–pollinator [[mutualism]], where extinction of one invariably leads to the extinction of the other.

Cutting a forest into pieces does harm even when little of it is felled. Near an edge it is hotter, drier, windier and easier to hunt in, so animals of the deep forest keep away.

```ng-figure
id: ch13-fragmentation
title: The same forest, cut into pieces
svg:
<svg viewBox="0 0 340 178" role="img" aria-label="One forest of 100 square kilometres left whole, cut into four and cut into twenty-five pieces; the deep forest inside shrinks from 64 to 36 to zero">
<path fill="#E0B400" fill-opacity="0.45" stroke="currentColor" stroke-width="0.8" d="M8,30h84v84h-84ZM114,26h42v42h-42ZM164,26h42v42h-42ZM114,76h42v42h-42ZM164,76h42v42h-42ZM229,22h16.8v16.8h-16.8ZM249.8,22h16.8v16.8h-16.8ZM270.6,22h16.8v16.8h-16.8ZM291.4,22h16.8v16.8h-16.8ZM312.2,22h16.8v16.8h-16.8ZM229,42.8h16.8v16.8h-16.8ZM249.8,42.8h16.8v16.8h-16.8ZM270.6,42.8h16.8v16.8h-16.8ZM291.4,42.8h16.8v16.8h-16.8ZM312.2,42.8h16.8v16.8h-16.8ZM229,63.6h16.8v16.8h-16.8ZM249.8,63.6h16.8v16.8h-16.8ZM270.6,63.6h16.8v16.8h-16.8ZM291.4,63.6h16.8v16.8h-16.8ZM312.2,63.6h16.8v16.8h-16.8ZM229,84.4h16.8v16.8h-16.8ZM249.8,84.4h16.8v16.8h-16.8ZM270.6,84.4h16.8v16.8h-16.8ZM291.4,84.4h16.8v16.8h-16.8ZM312.2,84.4h16.8v16.8h-16.8ZM229,105.2h16.8v16.8h-16.8ZM249.8,105.2h16.8v16.8h-16.8ZM270.6,105.2h16.8v16.8h-16.8ZM291.4,105.2h16.8v16.8h-16.8ZM312.2,105.2h16.8v16.8h-16.8Z"/>
<path class="uf" fill-opacity="0.7" stroke="currentColor" stroke-width="0.6" d="M16.4,38.4h67.2v67.2h-67.2ZM122.4,34.4h25.2v25.2h-25.2ZM172.4,34.4h25.2v25.2h-25.2ZM122.4,84.4h25.2v25.2h-25.2ZM172.4,84.4h25.2v25.2h-25.2Z"/>
<text x="50" y="14" text-anchor="middle" font-size="12" font-weight="bold" fill="currentColor">1 piece</text><text x="50" y="142" text-anchor="middle" font-size="12" fill="currentColor">64 km² deep</text>
<text x="160" y="14" text-anchor="middle" font-size="12" font-weight="bold" fill="currentColor">4 pieces</text><text x="160" y="142" text-anchor="middle" font-size="12" fill="currentColor">36 km² deep</text>
<text x="279" y="14" text-anchor="middle" font-size="12" font-weight="bold" fill="currentColor">25 pieces</text><text x="279" y="142" text-anchor="middle" font-size="12" fill="currentColor">0 km² deep</text>
<path class="uf" fill-opacity="0.7" stroke="currentColor" stroke-width="0.6" d="M30,158h11v11h-11Z"/><text x="46" y="168" font-size="11" fill="currentColor">deep forest</text><path fill="#E0B400" fill-opacity="0.45" stroke="currentColor" stroke-width="0.6" d="M150,158h11v11h-11Z"/><text x="166" y="168" font-size="11" fill="currentColor">edge strip, 1 km wide</text>
</svg>
caption: Each drawing has the same 100 km² of forest. Only the number of pieces changes.
part: 50, 72 | Deep forest | Cool, dark and quiet: home of species that need large territories.
part: 88, 104 | Edge strip | Hotter, drier, windier; hunters, cattle and weeds enter here.
part: 160, 72 | A road or field between pieces | Many animals will not cross it, so each group is small and cut off.
part: 279, 72 | All edge | The forest is still on the map, but there is no deep forest left.
```

:::tip The Evil Quartet
Habitat loss and fragmentation (most important), over-exploitation, alien species invasions and co-extinctions. Pair each with its NCERT example.
:::

```ng-fill
id: ch13-evil-quartet
title: The Evil Quartet and its examples
cols: Cause | NCERT example
row: Habitat loss and fragmentation | [[rain forests 14% → 6% of land; Amazon cleared for soya and beef cattle]]
row: Over-exploitation | [[Steller's sea cow, passenger pigeon]]
row: Alien species invasions | [[Nile perch in Lake Victoria (200+ cichlids lost); *Parthenium*, *Lantana*, water hyacinth; *Clarias gariepinus*]]
row: Co-extinctions | [[host fish and its parasites; plant and its co-evolved pollinator]]
```

```ng-mnemonic
id: ch13-hoac
title: The four causes of biodiversity loss
trick: **HOAC**: "**H**ow **O**ur **A**nimals **C**ollapse"
meaning: **H**abitat loss and fragmentation (most important), **O**ver-exploitation, **A**lien species invasions, **C**o-extinctions.
prompt: Name the four causes in the Evil Quartet.
```

```ng-video
id: ch13-video-quartet
title: Loss of biodiversity - the evil quartet | Biodiversity and conservation | Biology | Khan Academy
youtube: https://www.youtube.com/watch?v=hSiOCVfbsos
channel: Khan Academy India - English
note: Pause after each cause and write its textbook example before it is shown.
```

```ng-numerical
id: ch13-deep-forest
title: How much deep forest is left?
question: A square forest is {{L}} km long on each side. Conditions are disturbed up to 1 km in from every edge. What percentage of the forest is undisturbed deep forest?
var: L | 3 | 20 | 1
let: m = L-2
answer: 100*(L-2)^2/L^2
unit: %
dp: 1
tol: 2
step: The undisturbed square is $L-2={{m}}$ km long: 1 km is lost at each end.
step: Percentage $=\dfrac{ {{m}}^2 }{ {{L}}^2 }\times100=$ **{{100*m^2/L^2:1}}%**. Try a small forest, then a large one.
```

**In one breath:** Evil Quartet: habitat loss and fragmentation, the most important (rain forests 14% → 6%; Amazon), over-exploitation (Steller's sea cow, passenger pigeon), alien invasions (Nile perch, *Parthenium*, *Lantana*, water hyacinth, *Clarias gariepinus*) and co-extinctions (host and parasite, plant and pollinator).

## Why conserve biodiversity?

The reasons fall into three groups:

- **Narrowly [[utilitarian]]**: humans get countless direct benefits: food (cereals, pulses, fruits), firewood, fibre, construction material, industrial products (tannins, lubricants, dyes, resins, perfumes) and medicines. More than **25%** of the drugs sold worldwide come from plants, and **25,000** plant species contribute to traditional medicines used by native peoples. Exploring molecular, genetic and species-level diversity for products of economic importance is **[[bioprospecting]]**.
- **Broadly utilitarian**: biodiversity provides [[ecosystem services|ecosystem-services]]. The **Amazon forest** is estimated to produce, through photosynthesis, about **20% of the total oxygen** in the Earth's atmosphere. Pollination by bees, bumblebees, birds and bats is another service without which plants cannot give us fruits or seeds. Plant cover also **controls floods and soil erosion**: leaves break the force of rain, roots hold the soil, and litter soaks up water and lets it go slowly. There are also intangible benefits: the aesthetic pleasures of walking through thick woods, watching spring flowers or waking up to a bulbul's song.
- **Ethical**: every species has an intrinsic value, even if it is not of economic value to us. We have a moral duty to care for their well-being and pass on our biological legacy in good order to future generations.

<aside class="side-note"><b>Side note:</b> Medicines show the narrow argument best. Reserpine from <i>Rauwolfia</i> was one of the first drugs for high blood pressure. Quinine for malaria came from cinchona bark, morphine for severe pain from the opium poppy, and vincristine for childhood leukaemia from <i>Catharanthus</i>, the pink periwinkle of our gardens.</aside>

<aside class="side-note"><b>Side note:</b> Write "about 20% of the oxygen" for the Amazon in the exam: it is the textbook's line. Scientists today add that a mature forest uses up nearly all the oxygen it makes, through its own respiration and that of its decomposers. The stronger reasons to save it are its species, its stored carbon and its rain.</aside>

```ng-fill
id: ch13-why-conserve
title: Three reasons to conserve
cols: Reason | Idea and example
row: Narrowly utilitarian | [[direct products: food, fibre, medicines (25% of drugs from plants); bioprospecting]]
row: Broadly utilitarian | [[ecosystem services: Amazon ≈ 20% of oxygen; pollination; aesthetic pleasure]]
row: Ethical | [[every species has intrinsic value; duty to future generations]]
```

```ng-explain
id: ch13-explain-extinct
prompt: Is there any species we would want to make extinct? Give one example and defend your answer in three lines.
lines: 3
answer: The smallpox virus. It infected only humans, killed about three in ten of its victims and did no useful work in any ecosystem. Vaccination wiped it out in the wild, and in 1980 the world was declared free of it. The case is narrow: the harm was great, there was no other host, and no other species depended on it.
```

**In one breath:** Conserve for narrowly utilitarian reasons (food, fibre, medicines, bioprospecting), broadly utilitarian reasons (Amazon ≈ 20% of oxygen, pollination, flood and erosion control, beauty) and ethical reasons (every species has intrinsic value; we owe it to future generations).

## In situ conservation

When we conserve and protect a whole ecosystem, its biodiversity at all levels is protected: we save the entire forest to save the tiger. Protecting species where they live is **[[in situ|in-situ-conservation]]** (on-site) conservation. No country can protect everything, so conservationists choose the richest places first.

Some areas have very high levels of species richness and a high degree of **[[endemism|endemic]]** (species found only there). These are **[[biodiversity hotspots|biodiversity-hotspot]]**. Initially 25 were identified; now there are **34** hotspots worldwide. They are also regions where habitat is being lost fast. **Three** cover India's exceptionally rich regions: the **Western Ghats and Sri Lanka**, **Indo-Burma** and the **Himalaya**. Together the hotspots cover **less than 2%** of the Earth's land area, but they hold a very high number of species, and strict protection could reduce the ongoing mass extinctions by almost **30%**.

In India, ecologically unique and biodiversity-rich regions are legally protected as **[[biosphere reserves|biosphere-reserve]]**, **national parks** and **wildlife sanctuaries** (textbook figures: 14 biosphere reserves, 90 national parks and 448 wildlife sanctuaries).

India also has a history of religious and cultural traditions that emphasise protecting nature: tracts of forest are set aside and all trees and wildlife within them are venerated. Such **[[sacred groves|sacred-grove]]** are found in the **Khasi and Jaintia Hills** in Meghalaya, the **Aravalli Hills** of Rajasthan, the **Western Ghats** regions of Karnataka and Maharashtra, and the **Sarguja, Chanda and Bastar** areas of Madhya Pradesh. In Meghalaya, sacred groves are the last refuges for a large number of rare and threatened plants. Wetlands of international importance are also protected as **[[Ramsar sites|ramsar-site]]** under the Ramsar Convention.

:::tip Protected-area numbers
In the board answer, write the NCERT figures (14 biosphere reserves, 90 national parks, 448 wildlife sanctuaries); the real numbers have grown since.
:::

<aside class="side-note"><b>Side note:</b> Today's lists are longer. The world count of hotspots is now 36, and India has parts of four, since the Nicobar Islands belong to Sundaland. In 2026 India reported 106 national parks and 574 wildlife sanctuaries, with 18 biosphere reserves. In the exam, keep to 34, three, 14, 90 and 448.</aside>

```ng-mnemonic
id: ch13-indian-hotspots
title: India's three hotspots
trick: **W**e **I**ndians **H**ave three
meaning: **W**estern Ghats and Sri Lanka, **I**ndo-Burma, **H**imalaya. All 34 hotspots cover under 2% of Earth's land.
prompt: Name the three biodiversity hotspots that cover India.
```

```ng-video
id: ch13-video-groves
title: Sacred Groves of India
youtube: https://www.youtube.com/watch?v=m0-qCYZ8AW8
channel: NCERT OFFICIAL
note: Then write two lines: what a sacred grove is, and why it can protect a plant that a nearby forest has lost.
```

```ng-fill
id: ch13-hotspot-or-not
title: Would it count as a hotspot?
cols: Region | Verdict
row: Rich in species, many endemic, forest shrinking fast | [[yes: high richness, high endemism, under threat]]
row: Rich in species, but all are found elsewhere too | [[no: no endemism]]
row: A few endemic species on a bare rock | [[no: low species richness]]
```

**In one breath:** In situ = on site, the whole ecosystem saved. 34 hotspots (rich, endemic, threatened) cover under 2% of land; three are in India: Western Ghats and Sri Lanka, Indo-Burma, Himalaya. India's network: 14 biosphere reserves, 90 national parks, 448 sanctuaries, sacred groves and Ramsar sites.

## Ex situ conservation and world efforts

When a species faces a very high risk of extinction in the wild and needs urgent help, we protect it away from home. In **[[ex situ|ex-situ-conservation]]** (off-site) conservation, threatened animals and plants are taken out of their natural habitat and placed in special settings where they can be protected and given special care: **zoological parks, botanical gardens and wildlife safari parks**. Many animals that have become extinct in the wild continue to be maintained in zoos. Gametes of threatened species can be preserved in viable and fertile condition for long periods by **[[cryopreservation]]**; eggs can be fertilised **in vitro** and plants propagated by **[[tissue culture|tissue-culture]]**. Seeds of commercially important plants can be kept for long periods in **[[seed banks|seed-bank]]**.

**International efforts.** Biodiversity knows no political boundaries, so conservation is a collective responsibility. The historic **Convention on Biological Diversity** ("**The Earth Summit**") held in **Rio de Janeiro in 1992** called on all nations to take measures for conservation and sustainable use of biodiversity. At the **World Summit on Sustainable Development** in **Johannesburg, South Africa, in 2002**, **190 countries** pledged to achieve, by **2010**, a significant reduction in the current rate of biodiversity loss.

```ng-compare
id: ch13-in-situ-vs-ex-situ
title: In situ vs ex situ conservation
cols: In situ (on site) | Ex situ (off site)
row: Where | in the natural habitat | outside it, in special settings
row: Protects | the whole ecosystem, all levels of biodiversity | chosen threatened species
row: Examples | hotspots, biosphere reserves, national parks, sanctuaries, sacred groves, Ramsar sites | zoos, botanical gardens, safari parks, cryopreservation, seed banks
```

<aside class="side-note"><b>Side note:</b> The 2010 target was missed. In 2022, in Montreal, countries agreed on a new plan: protect 30% of the world's land and 30% of its seas by 2030.</aside>

```ng-video
id: ch13-video-seedbank
title: Inside the frozen vault where scientists are preserving the world’s plants for the future
youtube: https://www.youtube.com/watch?v=RLdKlfHBVec
channel: Associated Press
note: Then answer on paper: what must be done to a seed before it is frozen, and what is not saved when only its seeds are kept?
```

```ng-fill
id: ch13-sort-conservation
title: On site or off site?
cols: What is done | In situ or ex situ?
row: Rhinos guarded in Kaziranga | [[in situ (national park)]]
row: Rice seeds kept at −20 °C | [[ex situ (seed bank)]]
row: A holy forest no one may cut | [[in situ (sacred grove)]]
row: Sperm of a rare cat in liquid nitrogen | [[ex situ (cryopreservation)]]
row: Orchids multiplied in glass jars | [[ex situ (tissue culture)]]
```

**In one breath:** Ex situ = off site: zoos, botanical gardens, safari parks, cryopreserved gametes, in vitro fertilisation, tissue culture and seed banks, for species in urgent danger. World efforts: the Rio Earth Summit, 1992 (Convention on Biological Diversity), and Johannesburg, 2002 (190 countries, target 2010).
