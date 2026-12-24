# Practical · Standard solutions and the burette

Volumetric analysis carries 8 of the 30 practical marks. The 2026–27 list has one task in it: find the [[molarity]] of a potassium permanganate solution, against oxalic acid or against Mohr's salt. You also **weigh and prepare the standard solution yourself**. This page is the skill behind both experiments; the next two pages are the experiments.

:::tip You need from earlier
- **Molarity:** moles in one litre, $M=n/V$ (Ch 1).
- **Moles from mass:** $n=m/$molar mass (Class 11 Chemistry).
- **[[Oxidation]] and [[reduction]]:** loss and gain of electrons (Ch 2).
- **Permanganate in acid:** $\ce{MnO4-}$ takes 5 electrons (Ch 4).
:::

## What a titration does

You have a purple solution and want to know how strong it is. You cannot weigh the answer. But you can let it react with something whose amount you *do* know, and measure how much of it is used up. That is a **[[titration]]**.

Three things make it work:

- a **[[standard solution|standard-solution]]**, whose concentration is known exactly;
- a reaction that is fast, complete and follows one balanced equation;
- a clear sign that the reaction has just finished.

```ng-figure
id: titration-setup
title: The titration set-up
svg:
<svg viewBox="0 0 330 322" role="img" aria-label="Titration set-up: burette of permanganate clamped over a conical flask on a white tile" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path stroke-width="6" stroke-opacity="0.55" d="M50,312L190,312"/><path stroke-width="3" d="M66,309L66,18"/><path stroke-width="3" d="M66,92L139,92"/><path stroke-width="3" d="M136,85L136,99M160,85L160,99"/><path d="M141,44L155,44L155,196L141,196Z" fill="#9C3F9A" fill-opacity="0.55" stroke="none"/><path d="M141,22L141,196L146,206L146,214M155,22L155,196L150,206L150,214"/><path stroke-width="1" d="M141,44.0L149,44.0"/><path stroke-width="1" d="M141,53.6L145,53.6"/><path stroke-width="1" d="M141,63.2L145,63.2"/><path stroke-width="1" d="M141,72.8L145,72.8"/><path stroke-width="1" d="M141,82.4L145,82.4"/><path stroke-width="1" d="M141,92.0L149,92.0"/><path stroke-width="1" d="M141,101.6L145,101.6"/><path stroke-width="1" d="M141,111.2L145,111.2"/><path stroke-width="1" d="M141,120.8L145,120.8"/><path stroke-width="1" d="M141,130.4L145,130.4"/><path stroke-width="1" d="M141,140.0L149,140.0"/><path stroke-width="1" d="M141,149.6L145,149.6"/><path stroke-width="1" d="M141,159.2L145,159.2"/><path stroke-width="1" d="M141,168.8L145,168.8"/><path stroke-width="1" d="M141,178.4L145,178.4"/><path stroke-width="1" d="M141,188.0L149,188.0"/><path stroke-width="5" d="M137,214L159,214"/><path d="M146,217L147,236M150,217L149,236"/><path d="M126.8,278L169.2,278L184,300L112,300Z" fill="#E58CBF" fill-opacity="0.45" stroke="none"/><path stroke-width="1" d="M126.8,278L169.2,278"/><path d="M137,244L139,247L139,260L112,300L184,300L157,260L157,247L159,244"/><rect x="100" y="301" width="96" height="6" rx="1" stroke="#E0B400" stroke-width="2"/><path stroke-width="1" stroke-dasharray="2 3" stroke-opacity="0.7" d="M158,60L214,60"/><text x="218" y="64.5" text-anchor="start" fill="currentColor" stroke="none">KMnO₄ solution</text><path stroke-width="1" stroke-dasharray="2 3" stroke-opacity="0.7" d="M163,214L214,214"/><text x="218" y="218.5" text-anchor="start" fill="currentColor" stroke="none">glass stopcock</text><path stroke-width="1" stroke-dasharray="2 3" stroke-opacity="0.7" d="M182,286L214,286"/><text x="218" y="290.5" text-anchor="start" fill="currentColor" stroke="none">reducing agent</text><path stroke-width="1" stroke-dasharray="2 3" stroke-opacity="0.7" d="M199,304L214,304"/><text x="218" y="308.5" text-anchor="start" fill="currentColor" stroke="none">white tile</text></svg>
caption: Permanganate in the burette, a measured volume of the reducing agent in the flask, a white tile below.
part: 122, 78 | Clamp | Holds the burette upright; a tilted burette reads wrongly.
part: 120, 150 | Burette | Delivers any volume, read to 0.1 mL or better.
part: 120, 215 | Glass stopcock | Permanganate attacks rubber, so no rubber tube and pinch-cock.
part: 118, 262 | Conical flask | Narrow neck: you can swirl without splashing.
part: 84, 294 | White tile | Makes the first pale pink easy to see.
```

```ng-draw
id: draw-titration-setup
title: Draw the titration set-up
svg: ref: notes#titration-setup
time: 5
```

The solution in the [[burette]] is the **[[titrant]]**. When exactly the right amount has been added, the reaction is at its **[[equivalence point|equivalence-point]]**. What you actually *see* is the **[[end point|end-point]]**, the moment the colour changes. A good titration keeps the two within a drop of each other.

```ng-fill
id: tt-who-is-who
title: Name the word
cols: In our experiment | The word
row: 0.05 M oxalic acid, made by weighing | [[standard solution]]
row: Permanganate in the burette | [[titrant]]
row: Exactly 2 mol permanganate for 5 mol oxalic acid | [[equivalence point]]
row: The first pink that stays | [[end point]]
```

**In one breath:** A titration measures an unknown solution by the volume that just reacts with a known amount of a standard; the equivalence point is the exact finish, the end point is the finish you see.

## Which solids can you trust?

Weigh a solid, dissolve it, make up the volume: the concentration is known only if the solid is exactly what its label says. A solid you can trust this way is a **[[primary standard|primary-standard]]**. It is pure, it does not change in air, it dissolves easily, and its molar mass is high, so a small slip in weighing matters less.

Oxalic acid crystals, $\ce{H2C2O4.2H2O}$, and Mohr's salt pass this test well enough for school work. Potassium permanganate does not. It usually carries a little $\ce{MnO2}$, and in solution it slowly oxidises water and dust and leaves more $\ce{MnO2}$ behind; light speeds this up. So permanganate is a **[[secondary standard|secondary-standard]]**: you make it roughly, then find its exact strength by titration. That is the reason for this whole experiment.

```ng-fill
id: tt-primary-or-not
title: Can you weigh it and trust it?
cols: Solid | Verdict and reason
row: Oxalic acid crystals | [[yes: pure and stable in air]]
row: Mohr's salt | [[yes: its iron(II) resists air]]
row: Potassium permanganate | [[no: carries MnO₂, decomposes slowly]]
row: Sodium hydroxide | [[no: takes in water and CO₂ from air]]
```

**In one breath:** A primary standard is pure, stable and heavy enough to weigh well; permanganate is not one, so we standardise it.

## Making the standard solution

First work out the mass. Moles needed are molarity × volume in litres; multiply by molar mass.

:::formula Mass for a standard solution
$$m=\frac{M\times V\times\text{molar mass}}{1000}$$

$V$ in mL. Oxalic acid crystals: 126 g mol⁻¹. Mohr's salt: 392 g mol⁻¹.
:::

For 250 mL of 0.05 M oxalic acid: $m=\dfrac{0.05\times250\times126}{1000}=1.575$ g.

```ng-numerical
id: tt-mass-oxalic
title: What must you weigh?
question: What mass of oxalic acid crystals (126 g mol⁻¹) makes {{V}} mL of {{c}} M solution?
var: c | 0.02 | 0.1 | 0.01
var: V | 100 | 500 | 50
answer: c*V*126/1000
unit: g
dp: 3
tol: 1
step: Moles $=\dfrac{ {{c}}\times{{V}} }{1000}={{c*V/1000:4}}$ mol
step: Mass $={{c*V/1000:4}}\times126=$ **{{c*V*126/1000:3}} g**
```

```ng-steps
id: standard-solution-steps
title: From crystals to a standard solution
svg:
<svg viewBox="0 0 340 186" role="img" aria-label="Making a standard solution: weigh, transfer through a funnel, dissolve, fill to the mark" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><g data-step="1"><path d="M18,150L72,150L66,136L24,136Z"/><rect x="28" y="140" width="34" height="8" stroke-width="1"/><path stroke-width="2" d="M45,136L45,128M22,128L68,128"/><rect x="34" y="106" width="22" height="22" rx="2"/><path d="M36,118L54,118L54,126L36,126Z" fill="#E0B400" fill-opacity="0.9" stroke="none"/><text x="45" y="176" text-anchor="middle" fill="currentColor" stroke="none">weigh</text></g><g data-step="2"><path d="M121,80L123,83L123,102.5A26,26 0 1 0 133,102.5L133,83L135,80"/><path d="M112,62L144,62L132,78L131,96L125,96L124,78Z"/><path d="M118,60L138,60L132,68L124,68Z" fill="#E0B400" fill-opacity="0.9" stroke="none"/><text x="128" y="176" text-anchor="middle" fill="currentColor" stroke="none">transfer</text></g><g data-step="3"><path d="M238.0,128A26,26 0 0 1 186.0,128Z" fill="currentColor" fill-opacity="0.18" stroke="none"/><path stroke-width="1" d="M186.0,128L238.0,128"/><path d="M205,80L207,83L207,102.5A26,26 0 1 0 217,102.5L217,83L219,80"/><path stroke-width="1.2" stroke-dasharray="3 3" d="M186,100Q180,126 188,146M238,100Q244,126 236,146"/><text x="212" y="176" text-anchor="middle" fill="currentColor" stroke="none">dissolve</text></g><g data-step="4"><path d="M291,94L301,94L301,102.5A26,26 0 1 1 291,102.5Z" fill="currentColor" fill-opacity="0.18" stroke="none"/><path stroke-width="1" d="M291,94L301,94"/><path d="M289,80L291,83L291,102.5A26,26 0 1 0 301,102.5L301,83L303,80"/><path stroke="#E0B400" stroke-width="2.6" d="M285,94L307,94"/><path d="M293,38L293,58L295,72L297,72L299,58L299,38"/><ellipse cx="296" cy="30" rx="7" ry="10"/><circle cx="296" cy="79" r="1.8" fill="currentColor"/><text x="296" y="176" text-anchor="middle" fill="currentColor" stroke="none">to the mark</text></g></svg>
step: **Weigh** the solid in a clean, dry weighing bottle. Write down the mass you really have, not the mass you wanted.
step: **Transfer** it through a funnel into the measuring flask. Weigh the empty bottle again: the difference is the mass that went in.
step: Wash the funnel into the flask with distilled water. Fill about half, and **swirl until every crystal is gone**.
step: Add water up to the mark, the last part **drop by drop**, with the mark at eye level. Stopper it and turn it over several times.
```

You will rarely hit 1.575 g exactly, and you need not. If the balance says 1.590 g, the solution is $\dfrac{1.590}{126\times0.250}=0.0505$ M. Use *that* number in the calculation.

```ng-numerical
id: tt-actual-molarity
title: The molarity you really made
question: You weighed {{m}} g of oxalic acid crystals (126 g mol⁻¹) into a 250 mL flask. What is the molarity?
var: m | 1.50 | 1.65 | 0.01
answer: m/126/0.25
unit: mol L⁻¹
dp: 4
tol: 0.5
step: Moles $=\dfrac{ {{m}} }{126}={{m/126:5}}$ mol
step: Molarity $=\dfrac{ {{m/126:5}} }{0.250}=$ **{{m/126/0.25:4}} mol L⁻¹**
```

```ng-video
id: video-standard-solution
title: Preparing a standard solution | Chemistry
youtube: https://www.youtube.com/watch?v=iPYyRNjXkgY
channel: Royal Society of Chemistry
note: Count how many times something is rinsed into the flask. Then write the four steps from memory.
```

**In one breath:** Mass = M × V × molar mass ÷ 1000; weigh, transfer, dissolve, fill to the mark, mix; then use the mass you really weighed.

## What do you rinse with what?

Every piece of glass is washed with water first. The last rinse differs, and it follows one question: **does this vessel measure a solution, or hold an amount?**

- The **burette** and the **[[pipette]]** measure a volume of a solution. Water left inside would dilute it. So rinse each with a little of the solution it will hold.
- The **conical flask** holds an amount already measured by the pipette. Extra water adds no oxalic acid, so a wet flask does no harm. Rinsing it *with oxalic acid* would add some you never measured.

```ng-fill
id: tt-rinse-with
title: The last rinse
cols: Vessel | Rinse with
row: Burette | [[the permanganate solution]]
row: Pipette | [[the oxalic acid or Mohr's salt solution]]
row: Conical flask | [[distilled water only]]
row: Measuring flask | [[distilled water only]]
```

Use a pipette bulb or filler, never your mouth: oxalic acid is poisonous. Let the pipette drain with its tip against the flask wall, and **do not blow out the last drop**; the marking already allows for it.

```ng-mnemonic
id: tt-measure-or-hold
title: Which glass is rinsed with its solution?
trick: **B**urette and **P**ipette: rinse with their **O**wn. **F**lask: **W**ater only
meaning: What measures a solution is rinsed with that solution; what only holds it is rinsed with water.
prompt: Which vessels are rinsed with their own solution, and which only with water?
```

**In one breath:** Burette and pipette get a last rinse with their own solution; the flask gets only water, because water changes the volume there and not the amount.

## Titrating, step by step

```ng-steps
id: tt-procedure
title: One titration
step: Fill the burette through a funnel. **Take the funnel out**, or drops from it will spoil the reading.
step: Open the stopcock for a second to push out the **air bubble** at the tip. Write the initial reading.
step: Pipette the standard solution into the flask, add the acid, and stand the flask on the white tile.
step: Do one **rough** titration, adding about 1 mL at a time, to learn roughly where the end is.
step: Repeat carefully: run in quickly to 1 mL before the rough value, then **one drop at a time**, swirling all along.
step: Stop when one drop leaves a colour that stays for about **30 seconds**. Wait a moment, then read.
step: Repeat until three readings are **concordant**, that is, within 0.1 mL of one another.
```

[[Concordant readings|concordant-readings]] show that your end point is under control. Do not average in the rough value: it was only a scout.

```ng-video
id: video-titration-technique
title: Titration | MIT Digital Lab Techniques Manual
youtube: https://www.youtube.com/watch?v=a4hLUCX893M
channel: MIT OpenCourseWare
note: This titration uses an added indicator; permanganate needs none. Watch the hands: how the last drop is taken off the tip. Then list the steps in order.
```

```ng-fill
id: tt-which-volume
title: Which volume goes into the calculation?
cols: Your readings (mL) | Use
row: 10.4 rough, 9.8, 9.8, 9.8 | [[9.8]]
row: 12.6 rough, 12.1, 12.2, 12.1 | [[12.1, the value found twice]]
row: 9.3, 9.8, 10.2 | [[none: titrate again]]
```

**In one breath:** Funnel out, bubble out, rough run, careful runs, last drops one by one, three readings within 0.1 mL.

## Reading the burette

A liquid in a tube has a curved surface, the **[[meniscus]]**. With a clear liquid you read the bottom of the curve. Permanganate is so dark that you cannot see the bottom, so you read the **upper edge**, for both the initial and the final reading.

```ng-figure
id: meniscus-reading
title: Where to read
svg:
<svg viewBox="0 0 344 222" role="img" aria-label="Reading a burette: bottom of the meniscus for a clear liquid, top for dark permanganate; both read 13.4 mL" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M56,98Q82,122 108,98L108,192L56,192Z" fill="currentColor" fill-opacity="0.1" stroke="none"/><path stroke-width="2" d="M56,98Q82,122 108,98"/><path d="M56,28L56,192M108,28L108,192"/><path stroke-width="1" d="M56,40L76,40"/><text x="50" y="44.5" text-anchor="end" fill="currentColor" stroke="none">12</text><path stroke-width="1" d="M56,45L64,45"/><path stroke-width="1" d="M56,50L64,50"/><path stroke-width="1" d="M56,55L64,55"/><path stroke-width="1" d="M56,60L64,60"/><path stroke-width="1" d="M56,65L69,65"/><path stroke-width="1" d="M56,70L64,70"/><path stroke-width="1" d="M56,75L64,75"/><path stroke-width="1" d="M56,80L64,80"/><path stroke-width="1" d="M56,85L64,85"/><path stroke-width="1" d="M56,90L76,90"/><text x="50" y="94.5" text-anchor="end" fill="currentColor" stroke="none">13</text><path stroke-width="1" d="M56,95L64,95"/><path stroke-width="1" d="M56,100L64,100"/><path stroke-width="1" d="M56,105L64,105"/><path stroke-width="1" d="M56,110L64,110"/><path stroke-width="1" d="M56,115L69,115"/><path stroke-width="1" d="M56,120L64,120"/><path stroke-width="1" d="M56,125L64,125"/><path stroke-width="1" d="M56,130L64,130"/><path stroke-width="1" d="M56,135L64,135"/><path stroke-width="1" d="M56,140L76,140"/><text x="50" y="144.5" text-anchor="end" fill="currentColor" stroke="none">14</text><path stroke-width="1" d="M56,145L64,145"/><path stroke-width="1" d="M56,150L64,150"/><path stroke-width="1" d="M56,155L64,155"/><path stroke-width="1" d="M56,160L64,160"/><path stroke-width="1" d="M56,165L69,165"/><path stroke-width="1" d="M56,170L64,170"/><path stroke-width="1" d="M56,175L64,175"/><path stroke-width="1" d="M56,180L64,180"/><path stroke-width="1" d="M56,185L64,185"/><path stroke-width="1" d="M56,190L76,190"/><text x="50" y="194.5" text-anchor="end" fill="currentColor" stroke="none">15</text><path d="M224,110Q250,134 276,110L276,192L224,192Z" fill="#9C3F9A" fill-opacity="0.6" stroke="none"/><path stroke-width="2" d="M224,110Q250,134 276,110"/><path d="M224,28L224,192M276,28L276,192"/><path stroke-width="1" d="M224,40L244,40"/><text x="218" y="44.5" text-anchor="end" fill="currentColor" stroke="none">12</text><path stroke-width="1" d="M224,45L232,45"/><path stroke-width="1" d="M224,50L232,50"/><path stroke-width="1" d="M224,55L232,55"/><path stroke-width="1" d="M224,60L232,60"/><path stroke-width="1" d="M224,65L237,65"/><path stroke-width="1" d="M224,70L232,70"/><path stroke-width="1" d="M224,75L232,75"/><path stroke-width="1" d="M224,80L232,80"/><path stroke-width="1" d="M224,85L232,85"/><path stroke-width="1" d="M224,90L244,90"/><text x="218" y="94.5" text-anchor="end" fill="currentColor" stroke="none">13</text><path stroke-width="1" d="M224,95L232,95"/><path stroke-width="1" d="M224,100L232,100"/><path stroke-width="1" d="M224,105L232,105"/><path stroke-width="1" d="M224,110L232,110"/><path stroke-width="1" d="M224,115L237,115"/><path stroke-width="1" d="M224,120L232,120"/><path stroke-width="1" d="M224,125L232,125"/><path stroke-width="1" d="M224,130L232,130"/><path stroke-width="1" d="M224,135L232,135"/><path stroke-width="1" d="M224,140L244,140"/><text x="218" y="144.5" text-anchor="end" fill="currentColor" stroke="none">14</text><path stroke-width="1" d="M224,145L232,145"/><path stroke-width="1" d="M224,150L232,150"/><path stroke-width="1" d="M224,155L232,155"/><path stroke-width="1" d="M224,160L232,160"/><path stroke-width="1" d="M224,165L237,165"/><path stroke-width="1" d="M224,170L232,170"/><path stroke-width="1" d="M224,175L232,175"/><path stroke-width="1" d="M224,180L232,180"/><path stroke-width="1" d="M224,185L232,185"/><path stroke-width="1" d="M224,190L244,190"/><text x="218" y="194.5" text-anchor="end" fill="currentColor" stroke="none">15</text><path stroke="#E0B400" stroke-width="2.4" d="M108,110L146,110"/><text x="150" y="114.5" text-anchor="start" fill="currentColor" stroke="none">13.4</text><path stroke="#E0B400" stroke-width="2.4" d="M276,110L306,110"/><text x="310" y="114.5" text-anchor="start" fill="currentColor" stroke="none">13.4</text><text x="82" y="212" text-anchor="middle" fill="currentColor" stroke="none">clear: read the bottom</text><text x="250" y="212" text-anchor="middle" fill="currentColor" stroke="none">dark: read the top</text></svg>
caption: Both burettes read 13.4 mL. The numbers run downwards.
part: 126, 126 | Bottom of the curve | For clear liquids: oxalic acid, water, acids.
part: 292, 94 | Upper edge | For permanganate, which is too dark to see through.
part: 32, 74 | Scale | Zero is at the top: the reading is the volume that has run out.
```

Keep your eye level with the surface. From above or below, [[parallax]] shifts the reading.

Why is the upper edge allowed? Because you **subtract**. If both readings are taken at the top, both are off by the same amount, and the difference is right. Mix the two ways and the error stays.

Small volumes are also risky. Each of the two readings can be off by 0.05 mL, about 0.1 mL in all.

```ng-numerical
id: tt-reading-error
title: What 0.1 mL costs
question: The two burette readings together may be off by 0.1 mL. What percentage error is that in a titre of {{V}} mL?
var: V | 4 | 25 | 1
answer: 0.1/V*100
unit: %
dp: 1
tol: 6
step: Percentage error $=\dfrac{0.1}{ {{V}} }\times100=$ **{{0.1/V*100:1}} %**
```

That is why solutions are chosen to give a titre near 10 mL or more, never 2 mL.

```ng-explain
id: tt-why-upper
prompt: In three lines, explain why the upper meniscus can be read for permanganate without spoiling the result.
lines: 3
answer: Permanganate is too dark for the bottom of the curve to be seen. If the upper edge is read both at the start and at the end, both readings differ from the true level by the same amount. The volume used is their difference, so the shift cancels.
```

**In one breath:** Clear liquid, bottom of the curve; permanganate, top edge both times; eye level; and a titre of about 10 mL keeps the error near 1 %.

## Which way does the error go?

Examiners like this question, and one formula answers all of it. In both experiments the unknown is

$$M_2=\frac{\text{amount of standard}}{\text{factor}\times V_2}$$

$V_2$ is the permanganate used, and it is **at the bottom**. Anything that makes $V_2$ look too big makes $M_2$ come out too small.

```ng-fill
id: tt-error-direction
title: Slip by slip
cols: The slip | Effect on V₂, then M₂
row: Burette left wet with water | [[V₂ larger, M₂ too low]]
row: Bubble in the tip escapes midway | [[V₂ larger, M₂ too low]]
row: You run past the end point | [[V₂ larger, M₂ too low]]
row: Pipette left wet with water | [[V₂ smaller, M₂ too high]]
row: Flask left wet with water | [[no change]]
row: Flask rinsed with oxalic acid | [[V₂ larger, M₂ too low]]
```

```ng-mnemonic
id: tt-upside-down
title: Error direction
trick: **V₂ lives downstairs**: when it goes up, M₂ comes down
meaning: The permanganate volume is in the denominator, so too much permanganate gives too small a molarity.
prompt: If too much permanganate is run in, is its calculated molarity too high or too low?
```

**In one breath:** The permanganate volume is in the denominator: read too much and the molarity comes out too low; read too little and it comes out too high.

## Safety

1. Wear an apron and eye protection. Permanganate stains skin and cloth brown.
2. Oxalic acid is poisonous. No mouth pipetting; wash your hands afterwards.
3. When diluting sulphuric acid, add **acid to water**, slowly, with stirring. This is your teacher's job.
4. Pour used solutions where your teacher says, and wash the burette soon: old permanganate leaves a brown film of $\ce{MnO2}$.

```ng-explain
id: tt-acid-to-water
prompt: In two lines, say why acid is added to water and never water to acid.
lines: 2
answer: Diluting sulphuric acid gives out a lot of heat. A little acid in much water warms safely, but a little water on acid can boil at once and spit acid out.
```

**In one breath:** Goggles on, bulb on the pipette, acid into water, burette washed at the end.
