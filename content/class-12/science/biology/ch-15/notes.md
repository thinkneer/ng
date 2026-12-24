# Practical · Quadrat study: density and frequency

Two experiments in the 2026–27 list use the same field method: **population [[density|population-density]]** and **population [[frequency]]** of plants by the [[quadrat]] method. They link to Ch 11 (population attributes), and you can do both from one set of counts.

:::tip You need from earlier
- **Population and its attributes:** density, birth and death rates (Ch 11).
- **Species:** plants of one kind that can breed with each other (Class 11).
- **Random:** every spot has the same chance of being chosen (Class 9 Maths, Probability).
- **Average and percentage** (earlier Maths).
:::

## Aim and principle

**Aims.** (i) To study the population density of plants by the quadrat method. (ii) To study the population frequency of plants by the quadrat method.

**Principle.** We cannot count every plant in a large area, so we count them in a few small, equal **[[sample plots|sample]]** called **quadrats**, placed **[[at random|random]]**, and scale up. A quadrat for herbs is usually **1 m × 1 m**.
- **Density** tells us **how many** individuals of a [[species]] there are per unit area (per quadrat).
- **Frequency** tells us **how widely spread** a species is: in what percentage of the quadrats it occurs.

```ng-fill
id: quadrat-which-measure
title: Density or frequency?
cols: Question about the field | Measure
row: How many tulsi plants grow per square metre? | [[density]]
row: Is grass found almost everywhere? | [[frequency]]
row: How many weed plants must be pulled in all? | [[density (× the area)]]
row: Do daisies grow only in one corner? | [[frequency (it will be low)]]
```

**In one breath:** Count plants in a few random 1 m × 1 m quadrats. Density = how many per quadrat; frequency = in what percentage of quadrats the species turns up.

## Materials

- Four nails or pegs and a string (or a ready 1 m × 1 m frame); a metre scale or measuring tape
- Notebook and pencil; a hand lens to identify small plants
- A field, lawn or open ground with several kinds of herbs

```ng-fill
id: quadrat-size
title: Match the quadrat to the plant
cols: Plants studied | Usual quadrat
row: Herbs and grasses | [[1 m × 1 m]]
row: Shrubs | [[about 5 m × 5 m]]
row: Trees | [[about 10 m × 10 m]]
```

**In one breath:** A string-and-peg quadrat of 1 m², tape, notebook and a patch of ground with mixed herbs.

## Procedure

```ng-steps
id: quadrat-procedure
title: Quadrat method, step by step
step: Choose the study area; **mark a 1 m × 1 m quadrat** with four pegs and string.
step: Place quadrats **at random** in the area, at least **10 quadrats** (throw a marker over your shoulder, or use random numbers).
step: In each quadrat **identify the species** (A, B, C …) present.
step: **Count the individuals** of each species in each quadrat; a plant on the boundary counts only if more than half of it is inside.
step: Record the counts in the observation table.
step: Work out **density** and **frequency** for each species.
```

```ng-figure
id: quadrat-plot
title: A 1 m quadrat
svg:
<svg viewBox="0 0 300 200" role="img" aria-label="A one-metre quadrat with plants of three species" fill="none" stroke="currentColor">
<rect class="u" x="20" y="20" width="160" height="160" stroke-width="2.4"/>
<path stroke-opacity="0.3" stroke-dasharray="3 3" d="M60,20V180M100,20V180M140,20V180M20,60H180M20,100H180M20,140H180"/>
<g fill="currentColor" stroke="none"><circle cx="40" cy="44" r="4"/><circle cx="76" cy="90" r="4"/><circle cx="120" cy="36" r="4"/><circle cx="150" cy="120" r="4"/><circle cx="60" cy="160" r="4"/><circle cx="110" cy="150" r="4"/></g>
<g fill="#E0B400" stroke="none"><path d="M92,60l6,10h-12z"/><path d="M160,52l6,10h-12z"/><path d="M38,110l6,10h-12z"/></g>
<path stroke-width="2" d="M128,96l8,8M136,96l-8,8M162,160l8,8M170,160l-8,8"/>
<circle cx="182" cy="100" r="4" fill="currentColor" stroke="none"/>
<g fill="currentColor" stroke="none" font-size="10"><text x="40" y="196">1 m</text><text x="4" y="100" transform="rotate(-90 10 100)">1 m</text><text x="204" y="44">● species A</text><text x="204" y="64">▲ species B</text><text x="204" y="84">✕ species C</text><text x="196" y="116">on the line:</text><text x="196" y="130">count only if more</text><text x="196" y="144">than half is inside</text></g>
</svg>
caption: Plants of three species inside one 1 m × 1 m quadrat; boundary plants are counted only if more than half lies inside. Our simplified drawing.
part: 100, 100 | Quadrat | Square sample plot, 1 m × 1 m for herbs.
part: 40, 44 | Species A | Count every individual of A in this quadrat.
part: 92, 64 | Species B | A second species, counted separately.
part: 132, 100 | Species C | A third species.
part: 182, 100 | Boundary plant | Counted only if more than half is inside the quadrat.
```

```ng-draw
id: quadrat-draw
title: Draw a quadrat with plants
svg: ref: notes#quadrat-plot
time: 2
```

```ng-mnemonic
id: quadrat-random
title: How to place quadrats
trick: **Throw, don't choose**
meaning: Quadrats are placed at random, so the sample is not biased towards thick or thin patches.
prompt: Why are quadrats placed at random?
```

```ng-video
id: quadrat-video
title: Sampling with Quadrats - GCSE Biology Required Practical
youtube: https://www.youtube.com/watch?v=RhMOCxXcDrQ
channel: Malmesbury Education
note: Then write, in your own words, the two steps that keep the sampling random.
```

```ng-explain
id: quadrat-explain-random
prompt: Your friend puts all ten quadrats where the grass looks thickest. In two or three lines, say what happens to the result and how to fix it.
lines: 3
answer: The sample is biased: the density comes out higher than the true value for the whole field. Mark the field like a graph with two tapes, draw random numbers for the two coordinates, and place each quadrat there, even where the ground is bare.
```

**In one breath:** Mark 1 m² quadrats, place at least ten at random, identify and count each species (boundary plants only if more than half inside), record, then calculate.

## Observation table and calculation

Record one row per species and one column per quadrat (Q1 … Q10), then two totals:

| Species | Total individuals | Quadrats with it |
|---|---|---|
| A | | |
| B | | |
| C | | |

(Keep the count for each quadrat, Q1 to Q10, in your notebook; the table holds the totals.)

:::formula Population density
$$\text{Density}=\frac{\text{total individuals}}{\text{quadrats studied}}$$
:::

:::formula Population frequency
$$\begin{aligned}&\text{Frequency (\%)}\\&=\frac{\text{quadrats with it}}{\text{quadrats studied}}\times100\end{aligned}$$
:::

:::skeleton Worked example (3 marks)
*In 10 quadrats a species had 4, 0, 3, 5, 0, 2, 6, 0, 1, 3 individuals. Find its density and frequency.*<br>
Total individuals $=24$; quadrats studied $=10$ [½]<br>
Density $=24\div10=$ **2.4 per m²** [1]<br>
Quadrats with the species $=7$ [½]<br>
Frequency $=\dfrac{7}{10}\times100=$ **70%** [1]
:::

```ng-numerical
id: quadrat-density
title: Density from quadrat counts
question: In {{q}} quadrats of 1 m² a student counted {{n}} plants of *Parthenium* in all. Find the population density.
var: q | 5 | 20 | 1
var: n | 10 | 120 | 2
answer: n/q
unit: plants per m²
dp: 2
tol: 1
step: Density $=\dfrac{\text{total individuals}}{\text{quadrats studied}}=\dfrac{ {{n}} }{ {{q}} }$.
step: $=$ **{{n/q:2}} plants per m²**.
```

```ng-numerical
id: quadrat-frequency
title: Frequency from quadrat counts
question: A grass species was found in {{k}} out of {{q}} quadrats. Find its frequency.
var: q | 10 | 20 | 2
var: k | 1 | 10 | 1
answer: k/q*100
unit: %
dp: 1
tol: 1
step: Frequency $=\dfrac{ {{k}} }{ {{q}} }\times100$.
step: $=$ **{{k/q*100:1}}%**.
```

```ng-figure
id: quadrat-same-density
title: Same density, different frequency
svg:
<svg viewBox="0 0 330 128" role="img" aria-label="Ten quadrats with all twenty plants in one, beside ten quadrats with two plants in each">
<path fill="none" stroke="currentColor" stroke-width="1" d="M14,24h23v23h-23ZM40,24h23v23h-23ZM66,24h23v23h-23ZM92,24h23v23h-23ZM118,24h23v23h-23ZM14,50h23v23h-23ZM40,50h23v23h-23ZM66,50h23v23h-23ZM92,50h23v23h-23ZM118,50h23v23h-23Z"/><g fill="#E0B400" stroke="currentColor" stroke-width="0.4"><circle cx="95.8" cy="29" r="1.5"/><circle cx="99.7" cy="29" r="1.5"/><circle cx="103.6" cy="29" r="1.5"/><circle cx="107.5" cy="29" r="1.5"/><circle cx="111.4" cy="29" r="1.5"/><circle cx="95.8" cy="33.4" r="1.5"/><circle cx="99.7" cy="33.4" r="1.5"/><circle cx="103.6" cy="33.4" r="1.5"/><circle cx="107.5" cy="33.4" r="1.5"/><circle cx="111.4" cy="33.4" r="1.5"/><circle cx="95.8" cy="37.8" r="1.5"/><circle cx="99.7" cy="37.8" r="1.5"/><circle cx="103.6" cy="37.8" r="1.5"/><circle cx="107.5" cy="37.8" r="1.5"/><circle cx="111.4" cy="37.8" r="1.5"/><circle cx="95.8" cy="42.2" r="1.5"/><circle cx="99.7" cy="42.2" r="1.5"/><circle cx="103.6" cy="42.2" r="1.5"/><circle cx="107.5" cy="42.2" r="1.5"/><circle cx="111.4" cy="42.2" r="1.5"/></g>
<path fill="none" stroke="currentColor" stroke-width="1" d="M188,24h23v23h-23ZM214,24h23v23h-23ZM240,24h23v23h-23ZM266,24h23v23h-23ZM292,24h23v23h-23ZM188,50h23v23h-23ZM214,50h23v23h-23ZM240,50h23v23h-23ZM266,50h23v23h-23ZM292,50h23v23h-23Z"/><g class="uf" stroke="currentColor" stroke-width="0.4"><circle cx="195" cy="35.5" r="2.6"/><circle cx="204" cy="35.5" r="2.6"/><circle cx="221" cy="35.5" r="2.6"/><circle cx="230" cy="35.5" r="2.6"/><circle cx="247" cy="35.5" r="2.6"/><circle cx="256" cy="35.5" r="2.6"/><circle cx="273" cy="35.5" r="2.6"/><circle cx="282" cy="35.5" r="2.6"/><circle cx="299" cy="35.5" r="2.6"/><circle cx="308" cy="35.5" r="2.6"/><circle cx="195" cy="61.5" r="2.6"/><circle cx="204" cy="61.5" r="2.6"/><circle cx="221" cy="61.5" r="2.6"/><circle cx="230" cy="61.5" r="2.6"/><circle cx="247" cy="61.5" r="2.6"/><circle cx="256" cy="61.5" r="2.6"/><circle cx="273" cy="61.5" r="2.6"/><circle cx="282" cy="61.5" r="2.6"/><circle cx="299" cy="61.5" r="2.6"/><circle cx="308" cy="61.5" r="2.6"/></g>
<text x="78" y="14" text-anchor="middle" font-size="12" font-weight="bold" fill="currentColor">Species A</text>
<text x="252" y="14" text-anchor="middle" font-size="12" font-weight="bold" fill="currentColor">Species B</text>
<text x="78" y="96" text-anchor="middle" font-size="11" fill="currentColor">20 plants ÷ 10 = 2 per m²</text><text x="78" y="112" text-anchor="middle" font-size="11" fill="currentColor">1 of 10 quadrats: 10%</text>
<text x="252" y="96" text-anchor="middle" font-size="11" fill="currentColor">20 plants ÷ 10 = 2 per m²</text><text x="252" y="112" text-anchor="middle" font-size="11" fill="currentColor">10 of 10 quadrats: 100%</text>
</svg>
caption: Ten quadrats of 1 m² for each species. Counting plants cannot tell A from B; counting quadrats can.
part: 78, 60 | Species A | Clumped: all 20 plants stand in one quadrat. Frequency 10%.
part: 252, 60 | Species B | Spread out: 2 plants in every quadrat. Frequency 100%.
```

```ng-compare
id: quadrat-density-vs-frequency
title: Density vs frequency
cols: Density | Frequency
row: Tells you | how many individuals per unit area | how widely the species is spread
row: Formula | total individuals ÷ quadrats studied | quadrats with species ÷ quadrats studied × 100
row: Unit | individuals per m² | per cent
```

```ng-mnemonic
id: quadrat-heads-boxes
title: Density or frequency?
trick: **Density counts heads, frequency counts boxes**
meaning: Density: total plants (heads) ÷ quadrats. Frequency: quadrats (boxes) where the species occurs ÷ total quadrats × 100.
prompt: Which one uses the number of quadrats in which the species occurred?
```

**In one breath:** Density = total individuals ÷ quadrats studied (per m²). Frequency = quadrats with the species ÷ quadrats studied × 100. A species can be dense in a few quadrats yet have low frequency.

## Result and precautions

**Result.** The density and frequency of each species are as calculated in the table; the species with the highest frequency is the most widely distributed, and the one with the highest density is the most numerous.

**Precautions**
1. Place quadrats **at random**; do not pick "good" patches.
2. Keep all quadrats the **same size**.
3. Identify species **carefully** and count each individual **only once**.
4. Count a boundary plant only if **more than half** of it lies inside.
5. Study **enough quadrats** (at least 10) for a reliable average.

```ng-explain
id: quadrat-explain-both
prompt: In your field, *Parthenium* has a density of 6 per m² but a frequency of only 20%. What does this tell you about how it grows? Answer in two lines.
lines: 2
answer: It is crowded into a few patches: 80% of the quadrats have none, so the quadrats that do have it hold about 30 plants each (6 ÷ 0.2). It is numerous but not widespread.
```

**In one breath:** Result from the table. Precautions: random, equal-size quadrats; careful identification; each plant once; the boundary rule; at least ten quadrats.
