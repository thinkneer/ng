# Ch 11 · Organisms and Populations

Ecology studies how organisms interact with each other and with their surroundings. In the rationalised syllabus, this chapter is about **[[populations|population]]**: groups of individuals of one species living in an area. We look at what a population has that a single individual does not (birth rate, death rate, sex ratio, age structure), how populations grow, and how populations of different species interact. The first part of the NCERT chapter, "Organism and its environment" (abiotic factors, responses, adaptations), is **not in boards**.

:::tip You need from earlier
- **Natural selection and fitness:** who leaves more surviving young (Class 12, Ch 6).
- **Microbes as partners:** mycorrhiza, and biological control of pests (Class 12, Ch 8).
- **Pollination by animals** and the rewards flowers offer (Class 12, Ch 1).
- **The number e and exponential curves** (Class 12 Maths, Continuity and Differentiability).
:::

## Population attributes

A single organism has a birth and a death, but a **population** has a **birth rate** and a **death rate**. These are expressed **[[per capita|per-capita]]**, relative to the members of the population.

- **Birth rate**: if a pond had 20 lotus plants last year and 8 new plants were added by reproduction, the birth rate is 8 ÷ 20 = **0.4 offspring per lotus per year**.
- **Death rate**: if 4 of 40 fruit flies in a laboratory population die during a week, the death rate is 4 ÷ 40 = **0.1 individuals per fruit fly per week**.
- **[[Sex ratio|sex-ratio]]**: an individual is male or female, but a population has a ratio, for example 60% females and 40% males.
- **Age distribution**: a population has individuals of different ages. Plotting the proportion in each age group gives an **[[age pyramid|age-pyramid]]**. For human populations it shows pre-reproductive, reproductive and post-reproductive groups and tells us whether the population is **expanding**, **stable** or **declining**.

```ng-figure
id: ch11-age-pyramids
title: Age pyramids
svg:
<svg viewBox="0 0 330 140" role="img" aria-label="Age pyramids for expanding, stable and declining populations">
<g class="uf" fill-opacity="0.15" stroke="currentColor" stroke-width="1.2"><path d="M55,20L95,104H15Z"/><path d="M150,20L175,40L180,104H120L125,40Z"/><path d="M262,20L292,36L300,64L282,104H242L224,64L232,36Z"/></g>
<path stroke="currentColor" stroke-dasharray="3 2" stroke-width="0.8" d="M15,76H95M15,48H95M120,76H180M120,48H180M224,76H300M224,48H300"/>
<g font-size="9" fill="currentColor" text-anchor="middle" font-weight="bold"><text x="55" y="122">Expanding</text><text x="150" y="122">Stable</text><text x="262" y="122">Declining</text></g>
<g font-size="8" fill="currentColor" text-anchor="middle"><text x="55" y="134">broad base (triangle)</text><text x="150" y="134">bell-shaped</text><text x="262" y="134">narrow base (urn)</text></g>
</svg>
caption: Bands from bottom to top: pre-reproductive, reproductive, post-reproductive. A broad base of young people means an expanding population; similar bands mean a stable one; fewer young than adults means a declining one.
part: 55, 88 | Expanding population | Broad base: many pre-reproductive individuals (triangle).
part: 150, 88 | Stable population | Bands of similar width (bell-shaped).
part: 262, 88 | Declining population | Fewer young than adults (urn-shaped).
part: 55, 36 | Post-reproductive band | Top band of each pyramid.
part: 150, 62 | Reproductive band | Middle band of each pyramid.
```

**[[Population density|population-density]] (N)** is the size of a population. It does not always have to be a count: percentage cover or biomass can be better (one huge banyan tree and 200 carrot-grass plants in an area should not be compared by numbers). Sometimes only **relative density** is needed, for example the number of fish caught per trap. For tigers in a reserve, density is often estimated indirectly from **pugmarks and faecal pellets**.

```ng-numerical
id: ch11-per-capita-rate
title: Per capita birth rate
question: A pond had {{N}} lotus plants last year. This year {{b}} new plants were added by reproduction. Find the birth rate.
var: N | 20 | 100 | 5
var: b | 4 | 40 | 2
answer: b/N
unit: per plant per year
dp: 2
tol: 2
step: Birth rate $=\dfrac{\text{new individuals}}{\text{population}}=\dfrac{ {{b}} }{ {{N}} }$.
step: $=$ **{{b/N:2}} offspring per plant per year**.
```

```ng-fill
id: ch11-pyramid-shapes
title: Three age pyramids
cols: Shape | Young vs adults, and the future
row: Triangle (broad base) | [[many more young: expanding population]]
row: Bell | [[young ≈ adults: stable population]]
row: Urn (narrow base) | [[fewer young: declining population]]
```

```ng-mnemonic
id: ch11-pyramid-shapes-hook
title: Pyramid shapes
trick: **T**omorrow **B**etter or **U**h-oh: **T**riangle → **B**ell → **U**rn
meaning: **T**riangle = expanding; **B**ell = stable; **U**rn = declining.
prompt: Which age-pyramid shape shows a declining population?
```

```ng-draw
id: ch11-draw-pyramids
title: Draw the three age pyramids
svg: ref: notes#ch11-age-pyramids
time: 3
```

```ng-video
id: ch11-video-pyramids
title: Age pyramids | Organisms and Populations | Biology | Khan Academy
youtube: https://www.youtube.com/watch?v=knCweQ4gLKg
channel: Khan Academy India - English
note: Then draw the pyramid you would expect for your own town, and write one line on what it says about the next 20 years.
```

**In one breath:** Populations have birth and death rates (per capita), sex ratio and age distribution. Age pyramids show expanding (broad base), stable (bell) or declining (urn) populations. Density can be numbers, cover, biomass or relative counts; tigers are counted from pugmarks and faecal pellets.

## Population growth

Population density changes through four processes. **[[Natality|natality]] (B)** and **[[immigration]] (I)** add individuals; **[[mortality]] (D)** and **[[emigration]] (E)** remove them. Immigration is individuals of the same species coming in from elsewhere; emigration is individuals leaving.

:::formula Population change
$N_{t+1} = N_t + [(B + I) - (D + E)]$
:::

Under normal conditions births and deaths matter most; immigration and emigration matter in special cases, such as a new [[habitat]] being colonised.

### Exponential growth

If resources (food and space) are **unlimited**, each species grows to its full potential. Let N be population size, b the per capita birth rate and d the per capita death rate. Then $dN/dt = (b - d) \times N$. Writing $r = b - d$:

:::formula Exponential growth
$\dfrac{dN}{dt} = rN$, integrated form $N_t = N_0\,e^{rt}$
:::

Here **r** is the **[[intrinsic rate of natural increase|intrinsic-rate-of-increase]]**, a key measure of the biotic potential of a population. Values from NCERT: Norway rat **0.015**, flour beetle **0.12**; for the human population of India in 1981, r was **0.0205**. Plotting N against time gives a **J-shaped curve**. Any species growing exponentially under unlimited resources can reach enormous numbers in a short time.

### Logistic growth

No natural population has unlimited resources forever. Resources are finite, so competition sets in and the "fittest" survive. Each habitat can support only a certain maximum number of a species: its **[[carrying capacity|carrying-capacity]] (K)**. A population growing in a habitat with limited resources shows an initial **lag phase**, then phases of **acceleration** and **deceleration**, and finally an **[[asymptote]]** when N reaches K. The curve is **[[sigmoid]] (S-shaped)**; this is **Verhulst–Pearl [[logistic growth|logistic-growth]]**.

:::formula Logistic growth
$\dfrac{dN}{dt} = rN\left(\dfrac{K - N}{K}\right)$
:::

As N approaches K, the term (K − N)/K approaches 0 and growth stops. Since resources for most animals are finite, the logistic model is considered more realistic.

```ng-graph
id: ch11-growth-graph
title: Exponential vs logistic growth
x: time (t) | 0 | 60
y: population (N) | 0 | 1200
curve: exponential (J) | N0*exp(r*x)
curve: logistic (S) | K/(1+((K-N0)/N0)*exp(-r*x))
slider: r | $r$ (intrinsic rate) | 0.05 | 0.40 | 0.01 | 0.15
slider: K | $K$ (carrying capacity) | 200 | 1000 | 50 | 600
slider: N0 | $N_0$ (start) | 5 | 50 | 5 | 10
preset: Fast breeder | r=0.35, K=600, N0=10
preset: Slow breeder | r=0.08, K=600, N0=10
note: Both curves start together. The J-curve shoots up without limit; the S-curve bends over and levels off at $K$, where $(K-N)/K=0$.
```

```ng-figure
id: ch11-growth-curves
title: J-shaped and S-shaped growth curves
svg:
<svg viewBox="0 0 330 160" role="img" aria-label="Exponential J-shaped and logistic S-shaped growth curves">
<path fill="none" stroke="currentColor" stroke-width="1.2" d="M40,140V12M40,140H310"/>
<path fill="none" stroke="currentColor" stroke-dasharray="4 3" d="M40,44H310"/>
<path class="u" fill="none" stroke-width="2" d="M40,136C120,134,160,120,180,96S210,20,222,12"/>
<path fill="none" stroke="#E0B400" stroke-width="2" d="M40,136C110,134,140,110,165,80S220,46,310,45"/>
<g font-size="9" fill="currentColor"><text x="226" y="20">a: exponential (J)</text><text x="230" y="60">b: logistic (S)</text><text x="290" y="40">K</text><text x="10" y="70" transform="rotate(-90 14 70)">Population (N)</text><text x="160" y="154">Time (t)</text><text x="44" y="40">carrying capacity</text></g>
</svg>
caption: Curve a (J-shaped): unlimited resources. Curve b (S-shaped): limited resources; growth levels off at the carrying capacity K.
part: 205, 50 | Exponential (J) curve | Unlimited resources: dN/dt = rN.
part: 165, 80 | Logistic (S) curve | Limited resources: growth slows as N nears K.
part: 140, 44 | Carrying capacity (K) | Maximum population the habitat can support; the asymptote.
part: 90, 132 | Lag phase | Slow start before acceleration.
```

```ng-numerical
id: ch11-doubling-time
title: How long until it doubles?
question: A population grows exponentially with $r={{r}}$ per year. How many years does it take to double? (ln 2 = 0.693)
var: r | 0.005 | 0.05 | 0.005
answer: 0.693/r
unit: years
dp: 1
tol: 2
step: Doubling means $N_t=2N_0$, so $e^{rt}=2$ and $rt=\ln 2=0.693$.
step: $t=\dfrac{0.693}{ {{r}} }=$ **{{0.693/r:1}} years**.
```

<aside class="side-note"><b>Side note:</b> India's r has fallen since 1981. The national sample survey for 2023 gave 18.4 births and 6.4 deaths per 1,000 people, so r = (18.4 − 6.4) ÷ 1,000 = 0.012. At the 1981 value of 0.0205 a population doubles in about 34 years; at 0.012 it takes about 58.</aside>

:::skeleton Worked example: per capita rates
*In a pond of 50 frogs, 10 tadpoles became frogs and 5 frogs died in a year. Find the birth rate, death rate and net change.*<br>
Birth rate = 10/50 = **0.2 per frog per year** [1]<br>
Death rate = 5/50 = **0.1 per frog per year** [1]<br>
Net increase = (10 − 5) = 5, so next year N = **55** (no migration) [1]
:::

```ng-numerical
id: ch11-logistic-rate
title: Growth rate in the logistic model
question: A population has $r={{r}}$ per year, carrying capacity $K={{K}}$ and present size $N={{N}}$. Find its growth rate $dN/dt$.
var: r | 0.1 | 0.5 | 0.05
var: K | 500 | 2000 | 100
var: N | 100 | 400 | 20
answer: r*N*(K-N)/K
unit: individuals per year
dp: 1
tol: 2
step: $\dfrac{dN}{dt}=rN\left(\dfrac{K-N}{K}\right)={{r}}\times{{N}}\times\dfrac{ {{K}}-{{N}} }{ {{K}} }$.
step: $={{r*N:1}}\times{{(K-N)/K:3}}=$ **{{r*N*(K-N)/K:1}} per year**.
```

```ng-compare
id: ch11-j-vs-s
title: Exponential vs logistic growth
cols: Exponential | Logistic
row: Resources | unlimited | limited
row: Equation | $dN/dt = rN$ | $dN/dt = rN(K-N)/K$
row: Curve | J-shaped | S-shaped (sigmoid)
row: Upper limit | none | carrying capacity K
row: Realistic? | rarely, for short periods | more realistic
```

```ng-mnemonic
id: ch11-bide
title: What changes population size
trick: **BIDE**: **B**irths and **I**mmigrants come in, **D**eaths and **E**migrants go out
meaning: $N_{t+1} = N_t + [(B + I) - (D + E)]$.
prompt: Write the equation for population change.
```

```ng-draw
id: ch11-draw-growth-curves
title: Draw the J and S growth curves
svg: ref: notes#ch11-growth-curves
time: 3
```

**In one breath:** $N_{t+1} = N_t + [(B + I) - (D + E)]$. Unlimited resources: $dN/dt = rN$, J-curve (r: Norway rat 0.015, flour beetle 0.12, India 1981 0.0205). Limited resources: $dN/dt = rN(K - N)/K$, S-curve levelling at carrying capacity K: more realistic.

## Life history variation

Populations evolve to **maximise their [[reproductive fitness|fitness]]** (Darwinian fitness, a high r) in their habitat. Under different selection pressures, organisms evolve different strategies. Some breed **only once in their lifetime**, like the Pacific salmon fish and bamboo; others breed **many times**, like most birds and mammals. Some produce a **large number of small-sized offspring**, like oysters and [[pelagic]] fishes; others produce a **small number of large-sized offspring**, like birds and mammals. Ecologists suggest that life history traits evolve in relation to the constraints of the abiotic and biotic environment.

```ng-fill
id: ch11-life-history-check
title: How does each one breed?
cols: Organism | Its strategy
row: Bamboo | [[flowers and seeds once, then dies]]
row: Oyster | [[a very large number of small young]]
row: Sparrow | [[breeds many times; few, large young]]
row: Pacific salmon | [[breeds only once in its life]]
```

**In one breath:** Life histories maximise reproductive fitness: breed once (Pacific salmon, bamboo) or many times (birds, mammals); many small offspring (oysters, pelagic fish) or few large ones (birds, mammals).

## Population interactions

No species lives alone. Even a green plant needs soil microbes to free its minerals and, often, an animal to carry its pollen. An interaction between two species can be beneficial (+), detrimental (−) or neutral (0) for each partner, and the pair of signs gives it its name.

```ng-fill
id: ch11-interactions
title: Population interactions
cols: Interaction | Signs | Example
row: Mutualism | [[+ / +]] | lichens; mycorrhiza; fig and wasp
row: Competition | [[− / −]] | flamingoes and fishes for zoo­plankton
row: Predation | + / [[−]] | tiger eating deer
row: Parasitism | + / − | [[*Cuscuta* on hedge plants]]
row: Commen­salism | + / [[0]] | [[orchid on mango; cattle egret]]
row: Amen­salism | [[− / 0]] | one harmed, other unaffected
```

[[Predation|predation]], parasitism and commensalism share a feature: the interacting species live closely together. In **[[amensalism]]** one species is harmed and the other is unaffected. A mould whose antibiotic kills the bacteria around it (Ch 8) is a common example.

```ng-mnemonic
id: ch11-signs
title: Commensalism or amensalism?
trick: **Com**mensalism = "**Come** sit with me" · **A**mensalism = "**A**h, me hurt, you fine"
meaning: Commensalism **+/0**: the guest gains, the host is unaffected (orchid on mango). Amensalism **−/0**: one is harmed, the other unaffected.
prompt: What are the signs for commensalism and amensalism?
```

**In one breath:** Give each partner a sign. [[Mutualism|mutualism]] +/+, competition −/−, predation and parasitism +/−, commensalism +/0, amensalism −/0.

## Predation

**Predation** is nature's way of transferring energy fixed by plants to higher trophic levels. Predators also **keep prey populations under control**. When the **prickly pear cactus** was introduced into Australia in the early 1920s, it spread rapidly over millions of hectares because it had no predators there; it was finally controlled by introducing a **cactus-feeding predator (a moth)** from its natural habitat. [[Biological control|biocontrol]] of pests rests on this ability. Predators also maintain **species diversity** by reducing competition among prey: when **Robert Paine** removed the starfish ***Pisaster*** from an [[intertidal]] community on the American Pacific coast, more than 10 species of invertebrates became extinct within a year, because of competition among them. A predator that is too efficient eats its prey to extinction and then starves, which is why predators in nature are called **prudent**.

Prey have evolved defences. Some insects and frogs are **cryptically coloured ([[camouflaged|camouflage]])**. Some are poisonous: the **monarch butterfly** is distasteful to its predator, the bird, because of a chemical it acquires by feeding on a poisonous weed as a caterpillar. Plants defend themselves morphologically, with **thorns** (*Acacia*, cactus), and chemically: the **Calotropis** weed makes highly poisonous **[[cardiac glycosides|cardiac-glycoside]]**, so cattle and goats never browse it. Many chemicals we extract from plants, such as **nicotine, caffeine, quinine, strychnine and opium**, are defences against grazers and browsers.

```ng-steps
id: ch11-prickly-pear
title: Biological control of prickly pear in Australia
step: Prickly pear cactus was **introduced into Australia** in the early 1920s.
step: With **no natural predators**, it spread over millions of hectares of rangeland.
step: A **cactus-feeding moth** was brought in from its natural habitat.
step: The moth (a predator) **brought the cactus under control**. Predators keep prey populations in check.
```

<aside class="side-note"><b>Side note:</b> A poison can be a medicine in a small, measured dose. Digoxin, a cardiac glycoside from the foxglove plant, is given to some people with heart failure because it makes the heart muscle contract more strongly. The gap between a helpful and a harmful dose is narrow, so its level in the blood is checked.</aside>

```ng-video
id: ch11-video-keystone
title: Some Animals Are More Equal than Others: Keystone Species and Trophic Cascades
youtube: https://www.youtube.com/watch?v=hRGg5it5FMI
channel: biointeractive
note: Watch for the starfish on the shore. Then write the experiment in three lines: what was removed, what happened, and why.
```

```ng-fill
id: ch11-defence-check
title: How does it defend itself?
cols: Prey | Its defence
row: Leaf-coloured insect | [[camouflage (cryptic colour)]]
row: Monarch butterfly | [[distasteful chemical, from the weed it ate as a caterpillar]]
row: *Acacia*, cactus | [[thorns]]
row: *Calotropis* | [[cardiac glycosides]]
```

**In one breath:** Predators pass energy up the food chain, control prey (prickly pear and the moth) and keep diversity (Paine's *Pisaster*). Prey answer with camouflage, bad taste, thorns and poisons.

## Competition

**[[Competition|competition]]** is a process in which the fitness of one species, measured by its r, is significantly lower in the presence of another. It is commonest between closely related species competing for the same, limited resource, but unrelated species compete too: in some shallow South American lakes, visiting **flamingoes** and resident **fishes** compete for their common food, the **[[zooplankton]]**. Competition can occur even when resources are not limiting, through **interference**: one species reduces the feeding efficiency of another. When goats were introduced on the Galapagos Islands, the **Abingdon tortoise** became extinct within a decade, because goats were better browsers. A species whose distribution is restricted by a competitively superior species can expand its range dramatically when the competitor is removed: **[[competitive release|competitive-release]]**. In Scotland's rocky sea coasts, **Connell** showed that the larger, competitively superior barnacle ***Balanus*** dominates the intertidal area and excludes the smaller barnacle ***Chthamalus*** from that zone.

<figure class="fig" id="ch11-barnacles">
<svg viewBox="0 0 340 196" role="img" aria-label="Two barnacles on a rocky shore before and after Balanus is removed">
<path fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.1" d="M14,30H124V166H14Z"/>
<path fill="none" stroke="currentColor" stroke-width="0.8" stroke-dasharray="4 3" d="M14,44H124M14,152H124"/>
<path fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.1" d="M182,30H292V166H182Z"/>
<path fill="none" stroke="currentColor" stroke-width="0.8" stroke-dasharray="4 3" d="M182,44H292M182,152H292"/>
<path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M23,58L25.8,51H30.2L33,58Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M39,58L41.8,51H46.2L49,58Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M55,58L57.8,51H62.2L65,58Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M71,58L73.8,51H78.2L81,58Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M87,58L89.8,51H94.2L97,58Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M103,58L105.8,51H110.2L113,58Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M27,72L29.8,65H34.2L37,72Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M43,72L45.8,65H50.2L53,72Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M59,72L61.8,65H66.2L69,72Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M75,72L77.8,65H82.2L85,72Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M91,72L93.8,65H98.2L101,72Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M107,72L109.8,65H114.2L117,72Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M23,86L25.8,79H30.2L33,86Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M39,86L41.8,79H46.2L49,86Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M55,86L57.8,79H62.2L65,86Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M71,86L73.8,79H78.2L81,86Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M87,86L89.8,79H94.2L97,86Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M103,86L105.8,79H110.2L113,86Z"/><path fill="#E0B400" fill-opacity="0.55" stroke="currentColor" stroke-width="1" d="M22,108L27.4,93H36.6L42,108Z"/><path fill="#E0B400" fill-opacity="0.55" stroke="currentColor" stroke-width="1" d="M46,108L52.4,93H61.6L68,108Z"/><path fill="#E0B400" fill-opacity="0.55" stroke="currentColor" stroke-width="1" d="M72,108L77.4,93H86.6L92,108Z"/><path fill="#E0B400" fill-opacity="0.55" stroke="currentColor" stroke-width="1" d="M96,108L102.4,93H111.6L118,108Z"/><path fill="#E0B400" fill-opacity="0.55" stroke="currentColor" stroke-width="1" d="M22,128L27.4,113H36.6L42,128Z"/><path fill="#E0B400" fill-opacity="0.55" stroke="currentColor" stroke-width="1" d="M46,128L52.4,113H61.6L68,128Z"/><path fill="#E0B400" fill-opacity="0.55" stroke="currentColor" stroke-width="1" d="M72,128L77.4,113H86.6L92,128Z"/><path fill="#E0B400" fill-opacity="0.55" stroke="currentColor" stroke-width="1" d="M96,128L102.4,113H111.6L118,128Z"/><path fill="#E0B400" fill-opacity="0.55" stroke="currentColor" stroke-width="1" d="M22,148L27.4,133H36.6L42,148Z"/><path fill="#E0B400" fill-opacity="0.55" stroke="currentColor" stroke-width="1" d="M46,148L52.4,133H61.6L68,148Z"/><path fill="#E0B400" fill-opacity="0.55" stroke="currentColor" stroke-width="1" d="M72,148L77.4,133H86.6L92,148Z"/><path fill="#E0B400" fill-opacity="0.55" stroke="currentColor" stroke-width="1" d="M96,148L102.4,133H111.6L118,148Z"/>
<path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M191,58L193.8,51H198.2L201,58Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M207,58L209.8,51H214.2L217,58Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M223,58L225.8,51H230.2L233,58Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M239,58L241.8,51H246.2L249,58Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M255,58L257.8,51H262.2L265,58Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M271,58L273.8,51H278.2L281,58Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M195,72L197.8,65H202.2L205,72Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M211,72L213.8,65H218.2L221,72Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M227,72L229.8,65H234.2L237,72Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M243,72L245.8,65H250.2L253,72Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M259,72L261.8,65H266.2L269,72Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M275,72L277.8,65H282.2L285,72Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M191,86L193.8,79H198.2L201,86Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M207,86L209.8,79H214.2L217,86Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M223,86L225.8,79H230.2L233,86Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M239,86L241.8,79H246.2L249,86Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M255,86L257.8,79H262.2L265,86Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M271,86L273.8,79H278.2L281,86Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M195,102L197.8,95H202.2L205,102Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M211,102L213.8,95H218.2L221,102Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M227,102L229.8,95H234.2L237,102Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M243,102L245.8,95H250.2L253,102Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M259,102L261.8,95H266.2L269,102Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M275,102L277.8,95H282.2L285,102Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M191,118L193.8,111H198.2L201,118Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M207,118L209.8,111H214.2L217,118Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M223,118L225.8,111H230.2L233,118Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M239,118L241.8,111H246.2L249,118Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M255,118L257.8,111H262.2L265,118Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M271,118L273.8,111H278.2L281,118Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M195,134L197.8,127H202.2L205,134Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M211,134L213.8,127H218.2L221,134Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M227,134L229.8,127H234.2L237,134Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M243,134L245.8,127H250.2L253,134Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M259,134L261.8,127H266.2L269,134Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M275,134L277.8,127H282.2L285,134Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M191,148L193.8,141H198.2L201,148Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M207,148L209.8,141H214.2L217,148Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M223,148L225.8,141H230.2L233,148Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M239,148L241.8,141H246.2L249,148Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M255,148L257.8,141H262.2L265,148Z"/><path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M271,148L273.8,141H278.2L281,148Z"/>
<g font-size="10.5" font-weight="bold" fill="currentColor" text-anchor="middle"><text x="69" y="20">Both species</text><text x="237" y="20">Balanus removed</text></g>
<g font-size="9.5" fill="currentColor"><text x="128" y="47">high</text><text x="128" y="57">tide</text><text x="128" y="152">low</text><text x="128" y="162">tide</text></g>
<path class="uf" fill-opacity="0.55" stroke="currentColor" stroke-width="0.8" d="M19,186L21.8,179H26.2L29,186Z"/><path fill="#E0B400" fill-opacity="0.55" stroke="currentColor" stroke-width="1" d="M186,187L191.4,173H200.6L206,187Z"/><g font-size="10" fill="currentColor"><text x="34" y="186" font-style="italic">Chthamalus (small)</text><text x="212" y="186" font-style="italic">Balanus (large)</text></g>
</svg>
<figcaption>Competitive release. Left: <em>Balanus</em> holds the lower shore and <em>Chthamalus</em> is kept to a strip at the top. Right: once <em>Balanus</em> is removed, <em>Chthamalus</em> spreads down.</figcaption>
</figure>

**Gause's [[competitive exclusion principle|competitive-exclusion]]** states that two closely related species competing for the same resources cannot coexist indefinitely; the competitively inferior one is eliminated eventually. But species facing competition can evolve ways to coexist. **[[Resource partitioning|resource-partitioning]]** is one: **MacArthur** showed that five closely related species of **warblers** living on the same tree avoided competition and coexisted because of behavioural differences in their foraging activities. Species may also share a resource by feeding at different times.

<figure class="fig" id="ch11-warblers">
<svg viewBox="0 0 340 222" role="img" aria-label="A spruce tree divided into five feeding zones, one for each warbler">
<defs><clipPath id="ch11-spruce"><path d="M96,20L128,52L113,48L144,80L121,76L156,112L127,108L168,148L133,144L182,186L10,186L59,144L24,148L65,108L36,112L71,76L48,80L79,48L64,52Z"/></clipPath></defs>
<path fill="currentColor" fill-opacity="0.3" stroke="currentColor" stroke-width="1" d="M91,182h10v28h-10Z"/>
<g clip-path="url(#ch11-spruce)" stroke="none"><path fill="#E0B400" fill-opacity="0.42" d="M0,0H192V80H0Z"/><path fill="currentColor" fill-opacity="0.16" d="M0,148H192V200H0Z"/><path fill="#E0B400" fill-opacity="0.42" fill-opacity="0.25" d="M0,80H192V148H0Z"/></g>
<g clip-path="url(#ch11-spruce)" stroke="none"><path fill="currentColor" fill-opacity="0.12" d="M96,36L120,80H72Z"/><path class="uf" fill-opacity="0.5" d="M96,36L120,80H72Z"/><path class="uf" fill-opacity="0.32" d="M66,80H126L134,148H58Z"/></g>
<g fill="none" stroke="currentColor" stroke-width="0.9"><path d="M96,20V184"/><path stroke-opacity="0.55" d="M96,35Q112,41 125,49M96,35Q80,41 67,49M96,25Q107,31 116,39M96,25Q85,31 76,39M96,18Q102,24 108,32M96,18Q90,24 84,32M96,63Q120,69 139,77M96,63Q72,69 53,77M96,53Q112,59 126,67M96,53Q80,59 66,67M96,46Q106,52 113,60M96,46Q86,52 79,60M96,95Q126,101 150,109M96,95Q66,101 42,109M96,85Q116,91 133,99M96,85Q76,91 59,99M96,78Q108,84 118,92M96,78Q84,84 74,92M96,131Q132,137 161,145M96,131Q60,137 31,145M96,121Q121,127 141,135M96,121Q71,127 51,135M96,114Q110,120 122,128M96,114Q82,120 70,128M96,169Q139,175 173,183M96,169Q53,175 19,183M96,159Q125,165 149,173M96,159Q67,165 43,173M96,152Q113,158 127,166M96,152Q79,158 65,166"/></g>
<path class="u" fill="none" stroke-width="1.6" stroke-linejoin="round" d="M96,20L128,52L113,48L144,80L121,76L156,112L127,108L168,148L133,144L182,186L10,186L59,144L24,148L65,108L36,112L71,76L48,80L79,48L64,52Z"/>
<path fill="none" stroke="currentColor" stroke-width="1" stroke-dasharray="4 3" d="M44,80H148M22,148H170"/>
<path fill="none" stroke="currentColor" stroke-width="0.8" d="M134,75L196,20"/><circle cx="134" cy="75" r="2.2" fill="currentColor"/>
<text x="200" y="24" font-size="10.5" font-weight="bold" fill="currentColor">1 Cape May</text><text x="200" y="36" font-size="9.5" fill="currentColor">top, outer tips</text>
<path fill="none" stroke="currentColor" stroke-width="0.8" d="M102,66L196,56"/><circle cx="102" cy="66" r="2.2" fill="currentColor"/>
<text x="200" y="60" font-size="10.5" font-weight="bold" fill="currentColor">2 Blackburnian</text><text x="200" y="72" font-size="9.5" fill="currentColor">top, nearer the trunk</text>
<path fill="none" stroke="currentColor" stroke-width="0.8" d="M142,106L196,94"/><circle cx="142" cy="106" r="2.2" fill="currentColor"/>
<text x="200" y="98" font-size="10.5" font-weight="bold" fill="currentColor">3 Black-throated green</text><text x="200" y="110" font-size="9.5" fill="currentColor">middle, outer tips</text>
<path fill="none" stroke="currentColor" stroke-width="0.8" d="M116,122L196,134"/><circle cx="116" cy="122" r="2.2" fill="currentColor"/>
<text x="200" y="138" font-size="10.5" font-weight="bold" fill="currentColor">4 Bay-breasted</text><text x="200" y="150" font-size="9.5" fill="currentColor">middle, near the trunk</text>
<path fill="none" stroke="currentColor" stroke-width="0.8" d="M160,176L196,174"/><circle cx="160" cy="176" r="2.2" fill="currentColor"/>
<text x="200" y="178" font-size="10.5" font-weight="bold" fill="currentColor">5 Myrtle</text><text x="200" y="190" font-size="9.5" fill="currentColor">lowest branches</text>
</svg>
<figcaption>Resource partitioning: five warblers, one spruce, five main feeding zones (simplified; in life the zones overlap).</figcaption>
</figure>

```ng-fill
id: ch11-competition-check
title: Name the idea
cols: What is seen | Name
row: A smaller species spreads when a stronger one is removed | [[competitive release]]
row: Two species on one limited food: one dies out | [[competitive exclusion (Gause)]]
row: Two species hunt the same field, one by day and one by night | [[resource partitioning]]
row: Food is plentiful, yet one species disturbs the other's feeding | [[interference competition]]
```

**In one breath:** Competition lowers a species' r. Unrelated species can compete (flamingoes and fishes), and so can species with plenty of food (interference). Gause: close competitors cannot coexist indefinitely when resources are limiting. Connell showed release, MacArthur showed partitioning.

## Parasitism

A parasite gets free lodging and meals from its host. Many parasites are **[[host-specific]]** (they can parasitise only one host species), so host and parasite tend to [[co-evolve|co-evolution]]. Parasites have special adaptations: **loss of unnecessary sense organs**, **adhesive organs or suckers** to cling to the host, **loss of the digestive system**, and **high reproductive capacity**. Life cycles can be complex: the **human liver fluke** depends on two [[intermediate hosts|intermediate-host]], a **snail and a fish**, and the **malarial parasite** needs a mosquito as its [[vector]]. **[[Ectoparasites|ectoparasite]]** feed on the external surface of the host (lice on humans, ticks on dogs, copepods on marine fish, and ***Cuscuta***, a parasitic plant with no chlorophyll and no leaves, on hedge plants). **[[Endoparasites|endoparasite]]** live inside the host (in liver, kidney, lungs, red blood cells). In **[[brood parasitism|brood-parasitism]]**, the parasitic bird lays eggs in its host's nest and lets the host incubate them: the **cuckoo (koel)** lays eggs in a **crow's** nest, and its eggs have evolved to resemble the host's in size and colour.

```ng-explain
id: ch11-explain-mosquito
prompt: A female mosquito feeds on our blood, yet it is not called a parasite. In three lines, say why. What is the real parasite when the mosquito spreads malaria?
lines: 3
answer: A parasite lives on or in its host and depends on it for food. The female mosquito only visits for a few minutes, lives freely and feeds mainly on plant juices; it needs blood just to mature its eggs. In malaria the parasite is Plasmodium, and the mosquito is its vector.
```

<aside class="side-note"><b>Side note:</b> A life cycle with several hosts can be broken at any link. People catch the liver fluke by eating raw or undercooked freshwater fish, so cooking the fish well stops the infection even where the snails cannot be removed.</aside>

**In one breath:** Parasites are often host-specific and co-evolve with the host. They lose sense organs and gut, and gain suckers and high reproduction. Ecto (lice, ticks, *Cuscuta*), endo (liver fluke, *Plasmodium*), brood (cuckoo in the crow's nest).

## Commensalism and mutualism

**[[Commensalism|commensalism]]**: one species benefits and the other is neither harmed nor benefited. An **orchid** growing as an [[epiphyte]] on a mango branch; **barnacles** growing on the back of a whale; the **cattle egret** foraging close to grazing **cattle**, catching insects stirred up by them; and the **clown fish** living among the stinging tentacles of a **sea anemone**, protected from predators.

**Mutualism**: both species benefit. **[[Lichens|lichen]]** are an intimate association between a **fungus** and photosynthesising **algae or cyanobacteria**. **[[Mycorrhizae|mycorrhiza]]** are associations between fungi and the roots of higher plants: the fungi help absorb nutrients from soil; the plant gives carbohydrates. Many plants offer rewards (nectar, fruits) to pollinators and seed dispersers. In the **fig and wasp** pair, each fig species is pollinated by only one partner wasp species; the female wasp uses the fig fruit for laying eggs and nourishing larvae, and pollinates the fig's flowers while searching for egg-laying sites. The **Mediterranean orchid *Ophrys*** uses **sexual deceit**: one petal looks like a female bee, so a male bee "pseudocopulates" with it and is dusted with pollen, which he carries to another flower.

:::tip Commensalism vs mutualism
Commensalism: +/0 (orchid on mango, cattle egret). Mutualism: +/+ (lichen, mycorrhiza, fig–wasp). Clown fish and sea anemone is listed by NCERT under commensalism.
:::

```ng-compare
id: ch11-commensalism-vs-mutualism
title: Commen­salism vs mutualism
cols: Commen­salism | Mutualism
row: Signs | + / 0 | + / +
row: Examples | orchid on mango; barnacles on whale; cattle egret and cattle; clown fish and sea anemone | lichen (fungus + alga); mycorrhiza; fig and wasp
```

<aside class="side-note"><b>Side note:</b> You carry a mutualism yourself. Bacteria in the large intestine get warmth and food; in return they make some vitamin K and leave little room for harmful microbes. A long course of a strong antibiotic can upset this balance, which is one reason some people get diarrhoea during treatment.</aside>

```ng-video
id: ch11-video-interactions
title: Competition, predation, and mutualism | Middle school biology | Khan Academy
youtube: https://www.youtube.com/watch?v=S65RR_pEyPw
channel: Khan Academy
note: A quick recap of three interactions. Add the other three (parasitism, commensalism, amensalism) on paper, each with its signs and one example of your own.
```

```ng-fill
id: ch11-who-gains-check
title: What does each partner get?
cols: Pair | Who gains what
row: Mycorrhiza | [[fungus: carbohydrates; plant: nutrients from the soil]]
row: Fig and wasp | [[fig: pollination; wasp: egg-laying site and food for larvae]]
row: Cattle and egret | [[egret: flushed-out insects; cattle: nothing]]
row: *Ophrys* and bee | [[orchid: pollination; bee: no reward, it is deceived]]
```

**In one breath:** Commensalism +/0: orchid on mango, barnacles on a whale, cattle egret, clown fish. Mutualism +/+: lichens, mycorrhiza, fig and its one wasp. *Ophrys* tricks its bee by looking like a female.
