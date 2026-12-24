# Practical · Paper chromatography

A spinach leaf looks plain green. Put one drop of its juice on a strip of paper, let a solvent climb past it, and the green comes apart into orange, yellow and two different greens. Nothing was added. The colours were there all along.

:::tip You need from earlier
- **Solubility, "like dissolves like":** Ch 1.
- **[[Hydrogen bonds|hydrogen-bond]] to water and to cellulose:** Ch 10.
- **Lead sulphide is black:** the cation practicals.
- **Leaf [[pigments|pigment]]:** Class 11 Biology, if you study it.
:::

## A race on wet paper

Paper always holds some water in its pores. That water does not move: it is the **[[stationary phase|stationary-phase]]**. The solvent creeping up the paper is the **[[mobile phase|mobile-phase]]**.

Each substance divides its time between the two. One that likes the solvent travels most of the way with it. One that prefers the wet paper keeps stopping. Same start, same time, different distances: they separate. This is **[[chromatography]]**, and since the sharing is between two liquids, paper chromatography is called *partition* chromatography.

```ng-figure
id: leaf-chromatogram
title: Before and after
svg:
<svg viewBox="0 0 336 232" role="img" aria-label="Left: paper hanging in a jar with the spot above the solvent. Right: four pigment spots at 9.5, 7.1, 6.5 and 4.5 cm with the solvent front at 10.0 cm" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M20,30H24V206H124V30H128"/><rect x="24" y="186" width="100" height="20" fill="currentColor" fill-opacity="0.12" stroke="none"/><path d="M24,186H124" stroke-width="1"/><rect x="16" y="20" width="116" height="11" rx="3" fill="currentColor" fill-opacity="0.2"/><path d="M74,31V42"/><rect x="54" y="42" width="40" height="152" fill="none"/><path d="M54,170H94" stroke-width="1"/><circle cx="74" cy="170" r="4" class="uf" stroke="none"/><path d="M94,170L140,160" stroke-width="1" stroke-dasharray="1 4"/><text x="143" y="158" text-anchor="start" font-size="12" fill="currentColor" stroke="none">start line</text><text x="143" y="172" text-anchor="start" font-size="12" fill="currentColor" stroke="none">in pencil</text><path d="M120,196L140,200" stroke-width="1" stroke-dasharray="1 4"/><text x="143" y="204" text-anchor="start" font-size="12" fill="currentColor" stroke="none">solvent</text><text x="74" y="224" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">at the start</text><rect x="228" y="30" width="44" height="176" /><path d="M228,186H272" stroke-width="1"/><path d="M228,46H272" stroke-width="1" stroke-dasharray="4 3"/><ellipse cx="250" cy="53" rx="9" ry="5" fill="#E08A00" stroke="none"/><ellipse cx="250" cy="86.6" rx="9" ry="3.6" fill="#E8C93A" stroke="none"/><ellipse cx="250" cy="95" rx="9" ry="3.6" fill="#1F7A5A" stroke="none"/><ellipse cx="250" cy="123" rx="9" ry="5" fill="#8DB600" stroke="none"/><path d="M282,186L282,47M278.6,53.1L282,47L285.4,53.1"/><path d="M282,47L282,186M285.4,179.9L282,186L278.6,179.9"/><text x="288" y="120" text-anchor="start" font-size="12" fill="currentColor" stroke="none">10.0</text><text x="288" y="134" text-anchor="start" font-size="12" fill="currentColor" stroke="none">cm</text><text x="250" y="24" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">solvent front</text><text x="250" y="224" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">at the end</text><text x="223" y="57" text-anchor="end" font-size="12" fill="currentColor" stroke="none">9.5</text><text x="223" y="85.6" text-anchor="end" font-size="12" fill="currentColor" stroke="none">7.1</text><text x="223" y="105" text-anchor="end" font-size="12" fill="currentColor" stroke="none">6.5</text><text x="223" y="127" text-anchor="end" font-size="12" fill="currentColor" stroke="none">4.5</text></svg>
caption: Sample readings. Every distance is measured from the pencil line, to the centre of the spot.
part: 40, 116 | Closed jar | The air inside fills with solvent vapour, so the paper does not dry out.
part: 74, 96 | Paper strip | It hangs free and touches no wall.
```

```ng-draw
id: draw-leaf-chromatogram
title: Draw the jar and the finished paper
svg: ref: notes#leaf-chromatogram
time: 6
```

The line the solvent reaches is the **[[solvent front|solvent-front]]**. The distance itself means little, because it depends on how long you waited. The *fraction* does not:

:::formula Retardation factor
$$R_f=\frac{\text{distance of spot}}{\text{distance of solvent front}}$$

Both from the starting line. No unit, always less than 1. Fixed for one substance, one solvent, one paper and one temperature. Common slip: measuring from the edge of the paper.
:::

```ng-mnemonic
id: rf-order
title: Which goes on top?
trick: **S**pot over **S**olvent: the **S**maller goes on top
meaning: The spot can never pass the solvent front, so Rf is always below 1.
prompt: Rf comes out as 1.4. What did you do wrong?
```

```ng-fill
id: phases-check
title: Name the part
cols: On the bench | Its name
row: Water held in the paper | [[stationary phase]]
row: Petroleum ether and acetone | [[mobile phase]]
row: Highest line the solvent reached | [[solvent front]]
row: The dried paper with its spots | [[chromatogram]]
```

**In one breath:** Substances share themselves between still water in the paper and moving solvent; Rf is the fraction of the solvent's distance each one covers.

## Leaf pigments

**Aim.** To separate the pigments of spinach leaves (or of rose or marigold petals) by paper chromatography and find their [[Rf values|rf-value]].

**You need:** Whatman No. 1 paper, 4 cm × 17 cm; a tall jar with a cork and hook; mortar and pestle; a fine capillary; pencil and ruler; acetone; petroleum ether (60–80 °C).

```ng-steps
id: pigment-steps
title: From leaf to spots
step: **Grind** the leaves, shake the paste with a little acetone, filter, and keep the green liquid corked.
step: Draw a **pencil** line 3 cm from one end of the paper.
step: Touch the line with the capillary. Let the spot **dry**. Repeat a few times: small and strong, not large and pale.
step: Pour 20 mL of solvent into the jar: 18 mL petroleum ether + 2 mL acetone.
step: **Hang** the strip so its end dips in the solvent and the spot stays **above** it. Close the jar.
step: Leave it alone until the solvent is two thirds of the way up.
step: Take it out, mark the **solvent front at once**, ring each spot in pencil, and let it dry.
```

:::tip Three ways to ruin it
**Ink line:** the ink dissolves and runs too. **Spot below the solvent:** it washes off into the jar. **Forgetting the front:** the solvent dries in seconds and the line is gone.
:::

:::tip Safety
Both [[solvents|solvent]], petroleum ether and acetone, catch fire easily. No flame anywhere in the room. Do not breathe the vapour.
:::

**Sample readings** (made up; solvent front 10.0 cm)

| Spot | Distance (cm) | Rf |
|---|---|---|
| Carotene, orange | 9.5 | 0.95 |
| Xanthophyll, yellow | 7.1 | 0.71 |
| Chlorophyll *a*, blue-green | 6.5 | 0.65 |
| Chlorophyll *b*, yellow-green | 4.5 | 0.45 |

:::skeleton Rf of carotene (sample readings)
**Given:** spot 9.5 cm, solvent front 10.0 cm, both from the pencil line

$$R_f=\frac{9.5}{10.0}=\boxed{0.95}$$
:::

Can you predict the order from the molecules? [[Carotene|carotene]] is pure hydrocarbon, so it loves petroleum ether and hates water: it leads. [[Xanthophyll|xanthophyll]] is the same skeleton with two $\ce{-OH}$ groups that stick to the wet paper. Chlorophyll *b* has a $\ce{-CHO}$ group where chlorophyll *a* has a $\ce{-CH3}$, so *b* lags behind *a*.

```ng-numerical
id: rf-find
title: Rf from fresh distances
question: The start line is 3.0 cm from the bottom edge. The solvent front is {{s}} cm and a spot {{p}} cm from the same edge. Find Rf.
var: s | 13 | 15 | 0.5
var: p | 6 | 11 | 0.5
answer: (p-3)/(s-3)
unit:
dp: 2
tol: 3
step: Take away the 3.0 cm: solvent ${{s-3:1}}$ cm, spot ${{p-3:1}}$ cm
step: $R_f=\dfrac{ {{p-3:1}} }{ {{s-3:1}} }=$ **{{(p-3)/(s-3):2}}**
```

```ng-numerical
id: rf-predict
title: Rf read backwards
question: A pigment has Rf = {{r}} in this solvent. Where will its spot be when the solvent has moved {{s}} cm?
var: r | 0.45 | 0.95 | 0.05
var: s | 8 | 14 | 1
answer: r*s
unit: cm
dp: 1
tol: 3
step: distance $=R_f\times$ solvent distance
step: $={{r}}\times{{s}}=$ **{{r*s:1}} cm** from the start line
```

```ng-video
id: video-chromatography
title: Chromatography - MeitY OLabs
youtube: https://www.youtube.com/watch?v=yosecfE98Ok
channel: amritacreate
note: Watch how small the spot is and where the solvent level sits. Then list the precautions from memory.
```

<aside class="side-note"><b>Side note:</b> Why do some leaves turn yellow in autumn? The chlorophylls break down first. Carotene and xanthophyll, hidden until then, are what you see. Your body turns carotene from carrots and spinach into vitamin A.</aside>

```ng-explain
id: why-carotene-first
prompt: In three lines, explain why carotene runs far ahead of chlorophyll b.
lines: 3
answer: Carotene is a hydrocarbon with no polar group, so it dissolves well in petroleum ether and hardly in the water of the paper. Chlorophyll b has polar groups that hold it to the wet paper. It spends more time in the stationary phase and moves a shorter distance.
```

**In one breath:** Pencil line, small dry spot above the solvent, closed jar; mark the front at once, then divide distances.

## Two cations nobody can see

**Aim.** To separate two cations, $\ce{Pb^2+}$ and $\ce{Cd^2+}$, by paper chromatography.

The method is the same, with a spot of mixed lead and cadmium nitrates and a solvent of ethanol, 6 M nitric acid and water (8 : 1 : 1). The new problem is that both ions are colourless. The finished paper looks blank.

So make them show themselves. Spray with ammonium sulphide, and each ion becomes a coloured [[precipitate]]:

$$\ce{Pb^2+ + S^2- -> PbS}\ \text{(black)}$$

$$\ce{Cd^2+ + S^2- -> CdS}\ \text{(yellow)}$$

A reagent that makes invisible spots visible is a **[[locating agent|locating-agent]]**, which NCERT's manual calls a *developer*. For many organic compounds iodine vapour does the job.

```ng-figure
id: cation-paper
title: A blank paper speaks
svg:
<svg viewBox="0 0 336 224" role="img" aria-label="A cation chromatogram looks blank until ammonium sulphide spray shows a black lead spot and a yellow cadmium spot" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="20" y="20" width="60" height="180" /><path d="M20,176H80" stroke-width="1"/><path d="M20,36H80" stroke-width="1" stroke-dasharray="4 3"/><text x="50" y="216" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">before spray</text><rect x="150" y="20" width="60" height="180" /><path d="M150,176H210" stroke-width="1"/><path d="M150,36H210" stroke-width="1" stroke-dasharray="4 3"/><ellipse cx="180" cy="106" rx="11" ry="7" fill="#222222" stroke="#888888" stroke-width="1"/><ellipse cx="180" cy="64" rx="11" ry="7" fill="#F2D43D" stroke="none"/><text x="180" y="216" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">after spray</text><path d="M92,110L138,110M131.9,106.6L138,110L131.9,113.4"/><text x="115" y="98" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">(NH₄)₂S</text><path d="M194,64L224,64" stroke-width="1" stroke-dasharray="1 4"/><text x="228" y="62" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">yellow</text><text x="228" y="77" text-anchor="start" font-size="12" fill="currentColor" stroke="none">CdS</text><path d="M194,106L224,106" stroke-width="1" stroke-dasharray="1 4"/><text x="228" y="104" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">black</text><text x="228" y="119" text-anchor="start" font-size="12" fill="currentColor" stroke="none">PbS</text></svg>
caption: The colours name the ions. Which spot runs farther depends on your solvent, so trust your own paper.
part: 50, 106 | Before | Two spots are here, but colourless.
part: 162, 150 | After | Ring each spot in pencil before it fades.
```

```ng-draw
id: draw-cation-paper
title: Draw the paper after the spray
svg: ref: notes#cation-paper
time: 3
```

**Sample readings** (made up; solvent front 10.0 cm): yellow spot 8.0 cm, black spot 5.0 cm.

$$\begin{aligned}R_f(\ce{Cd^2+})&=\frac{8.0}{10.0}=\boxed{0.80}\\[4pt]R_f(\ce{Pb^2+})&=\frac{5.0}{10.0}=\boxed{0.50}\end{aligned}$$

:::tip Safety
Lead and cadmium salts are poisonous. Ammonium sulphide gives off $\ce{H2S}$. Let your teacher spray, in the fume cupboard, and wash your hands before you touch anything else.
:::

```ng-numerical
id: spot-gap
title: Will two spots separate?
question: Two ions have Rf values 0.80 and 0.50. Each spot is about 1 cm wide. How far apart are the centres when the solvent has moved {{s}} cm?
var: s | 2 | 12 | 1
answer: 0.3*s
unit: cm
dp: 1
tol: 3
step: Gap $=(0.80-0.50)\times{{s}}=$ **{{0.3*s:1}} cm**
step: The spots are clear of each other only when the gap is more than about 1 cm. A longer run separates better.
```

```ng-mnemonic
id: cad-lead
title: Which spot is which?
trick: **Cad**mium is **custard**, **lead** is a pencil **lead**
meaning: CdS is yellow like custard; PbS is black like pencil lead.
prompt: After ammonium sulphide, which cation is yellow and which is black?
```

<aside class="side-note"><b>Side note:</b> The same race, on a column instead of paper, runs in hospital laboratories every day. It separates the forms of haemoglobin in a blood sample, which is how thalassaemia and long-term blood sugar are checked.</aside>

```ng-fill
id: paper-faults
title: Read the faulty paper
cols: What you see | What happened
row: One long smear | [[spot too large or too strong]]
row: A blue streak from the start line | [[line drawn in ink]]
row: Slanting solvent front | [[paper hung crooked or touched the wall]]
row: Coloured solvent, no spot | [[spot was below the solvent level]]
```

**In one breath:** Colourless ions run the same race; ammonium sulphide shows cadmium yellow and lead black, and Rf is worked out as before.
