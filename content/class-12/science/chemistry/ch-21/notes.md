# Practical · Sols, dialysis and emulsions

Milk, blood, paint, ink, shaving foam: none of them is a true solution, and none of them settles. In this practical you make two such mixtures, clean one, and keep oil and water together. *Surface Chemistry* is no longer a theory chapter, so everything you need for the viva is on this page.

:::tip You need from earlier
- **True solution, [[colloid]] and [[suspension]]:** Class 9 Science.
- **Ionic and molecular solids in water:** Ch 1.
- **[[Hydrolysis]] of salts** such as $\ce{FeCl3}$: Class 11 Chemistry.
- **Carboxylate ions, $\ce{RCOO-}$:** Ch 8.
:::

## Two kinds of sol

A **[[sol]]** is a [[colloid]] with a solid spread through a liquid. The solid is the [[dispersed phase|dispersed-phase]], the liquid the [[dispersion medium|dispersion-medium]]. Its particles are about 1 to 1000 nm across: too small to settle or to be caught by filter paper, large enough to scatter light.

```ng-figure
id: tyndall
title: Solution or sol? Shine a torch
svg:
<svg viewBox="0 0 336 160" role="img" aria-label="A torch beam crosses a salt solution unseen but shows as a bright path in a ferric hydroxide sol" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="62" width="34" height="24" rx="3" fill="currentColor" fill-opacity="0.12"/><path d="M40,58V90L50,96V52Z"/><path d="M50,66H88M50,82H88" stroke-width="1" stroke-dasharray="3 4"/><rect x="90" y="44" width="80" height="72" fill="currentColor" fill-opacity="0.07" stroke="none"/><path d="M90,44H170" stroke-width="1"/><path d="M86,30H90V116H170V30H174"/><path d="M172,64H208M172,84H208" stroke-width="1" stroke-dasharray="3 4"/><path d="M212,62L292,54V94L212,86Z" fill="#E0B400" fill-opacity="0.55" stroke="none"/><rect x="212" y="44" width="80" height="72" fill="currentColor" fill-opacity="0.07" stroke="none"/><path d="M212,44H292" stroke-width="1"/><path d="M208,30H212V116H292V30H296"/><circle cx="234.051" cy="66.0633" r="1.3" fill="currentColor" stroke="none"/><circle cx="244.932" cy="67.0994" r="1.3" fill="currentColor" stroke="none"/><circle cx="222.523" cy="72.0318" r="1.3" fill="currentColor" stroke="none"/><circle cx="280.421" cy="80.009" r="1.3" fill="currentColor" stroke="none"/><circle cx="270.031" cy="68.4386" r="1.3" fill="currentColor" stroke="none"/><circle cx="254.494" cy="69.5337" r="1.3" fill="currentColor" stroke="none"/><circle cx="229.741" cy="66.1237" r="1.3" fill="currentColor" stroke="none"/><circle cx="232.579" cy="82.5495" r="1.3" fill="currentColor" stroke="none"/><circle cx="274.367" cy="80.133" r="1.3" fill="currentColor" stroke="none"/><circle cx="272.43" cy="67.8687" r="1.3" fill="currentColor" stroke="none"/><circle cx="239.07" cy="76.5395" r="1.3" fill="currentColor" stroke="none"/><circle cx="267.769" cy="81.093" r="1.3" fill="currentColor" stroke="none"/><circle cx="277.843" cy="65.7344" r="1.3" fill="currentColor" stroke="none"/><circle cx="259.198" cy="77.434" r="1.3" fill="currentColor" stroke="none"/><circle cx="252.405" cy="67.5558" r="1.3" fill="currentColor" stroke="none"/><circle cx="250.204" cy="65.7869" r="1.3" fill="currentColor" stroke="none"/><circle cx="281.552" cy="81.3097" r="1.3" fill="currentColor" stroke="none"/><circle cx="255.239" cy="70.0049" r="1.3" fill="currentColor" stroke="none"/><circle cx="279.803" cy="75.4473" r="1.3" fill="currentColor" stroke="none"/><circle cx="277.998" cy="80.9609" r="1.3" fill="currentColor" stroke="none"/><circle cx="252.569" cy="72.2789" r="1.3" fill="currentColor" stroke="none"/><circle cx="258.726" cy="72.6209" r="1.3" fill="currentColor" stroke="none"/><circle cx="228.97" cy="70.1022" r="1.3" fill="currentColor" stroke="none"/><circle cx="273.256" cy="64.8648" r="1.3" fill="currentColor" stroke="none"/><circle cx="221.15" cy="76.527" r="1.3" fill="currentColor" stroke="none"/><circle cx="237.069" cy="74.6924" r="1.3" fill="currentColor" stroke="none"/><text x="23" y="112" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">torch</text><text x="130" y="136" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">salt solution</text><text x="130" y="152" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">no beam</text><text x="252" y="136" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">Fe(OH)₃ sol</text><text x="252" y="152" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">beam shows</text></svg>
caption: Light passes a salt solution unseen. In a sol, the particles scatter it sideways into your eye.
part: 130, 44 | True solution | Ions are far too small to scatter visible light.
part: 252, 44 | Sol | The path of the beam shows.
```

```ng-draw
id: draw-tyndall
title: Draw the torch test
svg: ref: notes#tyndall
time: 3
```

That visible path is the [[Tyndall effect|tyndall-effect]]. Now the difference the examiner asks for. Starch and egg white *like* water: they pull a coat of water round each particle. These are **[[lyophilic]]** sols, and you only have to mix and warm. Iron(III) hydroxide does not like water. Its particles stay apart for one reason only: they all carry the same charge. Cancel that charge and [[coagulation]] follows: the particles clump and fall. That is a **[[lyophobic]]** sol, and it has to be made by a reaction.

```ng-compare
id: two-sols
title: Lyophilic vs lyophobic
cols: Lyophilic | Lyophobic
row: Example | starch, egg white | $\ce{Fe(OH)3}$
row: Made by | mixing, warming | a reaction
row: Kept apart by | water coat, charge | charge only
row: A little salt | little effect | solid falls out
row: Once dried | mixes again | will not mix again
```

```ng-mnemonic
id: philic-phobic
title: Which one loves the liquid?
trick: **Phil**ic is **friendly**, **phob**ic is **afraid**
meaning: Lyo**phil**ic: solvent-loving, stable, easy to make. Lyo**phob**ic: solvent-hating, needs a charge and a reaction.
prompt: Which sol is made simply by mixing and warming, and why?
```

```ng-fill
id: name-the-sol
title: Lyophilic or lyophobic?
cols: Sol in water | Type
row: Starch | [[lyophilic]]
row: Aluminium hydroxide | [[lyophobic]]
row: Gum | [[lyophilic]]
row: Gelatine | [[lyophilic]]
row: Arsenic sulphide | [[lyophobic]]
```

**In one breath:** A sol scatters light and never settles; lyophilic sols are held by a coat of water, lyophobic ones only by charge.

## Making both sols

**Aim.** To prepare (a) a lyophilic sol of starch and (b) a lyophobic sol of iron(III) hydroxide.

**Apparatus.** Two 250 mL beakers, glass rod, burner, tripod and gauze, measuring cylinder, dropper.

```ng-steps
id: starch-sol
title: Starch sol
step: Rub 0.5 g of starch with a little water into a **smooth paste**.
step: Boil 100 mL of distilled water in a beaker.
step: Pour the paste in slowly, **stirring all the time**.
step: Keep it boiling and stirred for about 10 minutes, then cool. The liquid is faintly milky.
```

Why a paste first? Dry starch thrown into boiling water makes lumps: the outside swells, seals, and the inside stays dry.

```ng-steps
id: iron-sol
title: Iron(III) hydroxide sol
step: Boil 100 mL of distilled water in a **very clean** beaker.
step: Add iron(III) chloride solution (about 2 g in 100 mL) **drop by drop**, about 10 mL in all, stirring.
step: Keep boiling until the liquid turns a clear, deep **reddish brown**.
step: Cool, and test with a torch in a dark corner.
```

$$\begin{aligned}&\ce{FeCl3 + 3H2O}\\&\quad\ce{-> Fe(OH)3 (sol) + 3HCl}\end{aligned}$$

Each particle picks up leftover $\ce{Fe^3+}$ ions on its surface, so the sol is **positive**. Like charges repel, and the particles cannot clump. Make the same solid by dropping iron(III) chloride into sodium hydroxide and the particles pick up $\ce{OH-}$ instead: that sol is negative.

:::tip Too much, too fast
Pour the iron salt in quickly and you get a brown [[precipitate]], not a sol. Drops, stirring, and a clean beaker: stray ions cancel the charge.
:::

Size is the whole story of a colloid. Cut a solid finer and its surface grows enormously.

```ng-numerical
id: surface-of-cubes
title: How much surface hides in one cube?
question: A 1 cm cube of solid is cut into tiny cubes of side {{d}} nm. What is the total surface area, in square metres?
var: d | 10 | 100 | 10
answer: 6000/d
unit: m²
dp: 0
tol: 2
step: Number of cubes $=\left(\dfrac{10^7}{ {{d}} }\right)^3$, since 1 cm = $10^7$ nm
step: Each has area $6\times({{d}})^2$ nm², so the total is $\dfrac{6\times10^{21} }{ {{d}} }$ nm²
step: $=$ **{{6000/d:0}} m²**; the uncut cube had 0.0006 m²
```

```ng-explain
id: why-boil-drops
prompt: In three lines, say why iron(III) chloride is added drop by drop to boiling water, and not all at once.
lines: 3
answer: Heat drives the hydrolysis, so each drop turns into iron(III) hydroxide at once. Drops and stirring keep the new particles small and far apart, each with its positive coat. Added all at once, there are too many ions and particles, and they clump into a precipitate.
```

**In one breath:** Starch paste into boiling water gives a lyophilic sol; FeCl₃ in drops into boiling water gives a positive, red-brown lyophobic one.

## Dialysis: cleaning a sol

Your iron sol still contains hydrochloric acid. A trace of ions keeps a sol charged; a lot of them destroys it. So wash them out without losing the particles.

A sheet of cellophane or parchment has pores that ions pass through and sol particles do not. Pour the sol into a bag of it and hang the bag in distilled water. This is **[[dialysis]]**.

```ng-figure
id: dialysis-bag
title: What leaves, what stays
svg:
<svg viewBox="0 0 336 206" role="img" aria-label="Dialysis: a membrane bag of sol hangs in water; ions pass out, the large sol particles stay" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="20" y="74" width="190" height="106" fill="currentColor" fill-opacity="0.07" stroke="none"/><path d="M20,74H210" stroke-width="1"/><path d="M16,50H20V180H210V50H214"/><path d="M20,34H210" stroke-width="3"/><path d="M115,34V58"/><path d="M101,58H129C150,90 156,150 115,158C74,150 80,90 101,58Z" class="u" stroke-width="2.4" stroke-dasharray="7 3"/><circle cx="108" cy="96" r="5.5" class="uf" stroke="none"/><circle cx="126" cy="108" r="5.5" class="uf" stroke="none"/><circle cx="104" cy="124" r="5.5" class="uf" stroke="none"/><circle cx="122" cy="136" r="5.5" class="uf" stroke="none"/><circle cx="112" cy="146" r="5.5" class="uf" stroke="none"/><circle cx="116" cy="84" r="2" fill="currentColor" stroke="none"/><circle cx="95" cy="112" r="2" fill="currentColor" stroke="none"/><circle cx="132" cy="124" r="2" fill="currentColor" stroke="none"/><circle cx="58" cy="100" r="2" fill="currentColor" stroke="none"/><circle cx="48" cy="150" r="2" fill="currentColor" stroke="none"/><circle cx="70" cy="164" r="2" fill="currentColor" stroke="none"/><circle cx="168" cy="104" r="2" fill="currentColor" stroke="none"/><circle cx="182" cy="146" r="2" fill="currentColor" stroke="none"/><circle cx="160" cy="162" r="2" fill="currentColor" stroke="none"/><circle cx="44" cy="120" r="2" fill="currentColor" stroke="none"/><path d="M90,140L68,146M74.8,147.6L68,146L73.0,141.1" stroke="#E0B400" stroke-width="2.2"/><path d="M145,116L164,120M158.7,115.5L164,120L157.3,122.0" stroke="#E0B400" stroke-width="2.2"/><path d="M132,108L222,96" stroke-width="1" stroke-dasharray="1 4"/><text x="226" y="100" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">sol particle</text><text x="226" y="115" text-anchor="start" font-size="12" fill="currentColor" stroke="none">stays inside</text><path d="M186,146L222,146" stroke-width="1" stroke-dasharray="1 4"/><text x="226" y="150" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">ion</text><text x="226" y="165" text-anchor="start" font-size="12" fill="currentColor" stroke="none">leaves</text><path d="M142,76L222,56" stroke-width="1" stroke-dasharray="1 4"/><text x="226" y="60" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">membrane</text><text x="115" y="198" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">distilled water, changed often</text></svg>
caption: Ions spread out into the water until both sides match. Change the water and they spread out again.
part: 46, 94 | Trough water | Test it: chloride gives a white solid with silver nitrate.
part: 115, 50 | Bag | The neck stays above the water and tied shut.
```

```ng-draw
id: draw-dialysis
title: Draw and label the dialysis bag
svg: ref: notes#dialysis-bag
time: 4
```

Change the water every half hour, and each time test a little of the *old* water with silver nitrate. When it stays clear, the sol is clean.

Several small changes beat one large one:

```ng-numerical
id: dialysis-changes
title: How much salt is left?
question: 100 mL of sol holds 1000 mg of dissolved salt. The bag hangs in {{w}} mL of fresh water each time and is left until inside and outside match. How much salt is still in the bag after {{n}} changes?
var: w | 300 | 900 | 100
var: n | 1 | 3 | 1
answer: 1000*(100/(100+w))^n
unit: mg
dp: 1
tol: 3
step: After one change the bag keeps $\dfrac{100}{100+{{w}}}$ of its salt
step: After {{n}}: $1000\times\left(\dfrac{100}{ {{100+w}} }\right)^{ {{n}} }$
step: $=$ **{{1000*(100/(100+w))^n:1}} mg**
```

<aside class="side-note"><b>Side note:</b> When kidneys fail, a machine does this job. Blood runs along one side of a thin membrane and a carefully made salt solution along the other. Urea and extra ions cross; proteins and blood cells are too large. The solution already holds the right amount of sodium and glucose, so those are not washed away.</aside>

```ng-explain
id: why-not-filter
prompt: In three lines, say why you cannot clean a sol with filter paper, and why cellophane works.
lines: 3
answer: The pores of filter paper are wider than sol particles, so particles and ions both go through. The pores of cellophane are far smaller. Ions pass through them and sol particles cannot, so only the ions are lost to the water.
```

**In one breath:** In dialysis ions cross a membrane into fresh water and sol particles stay; silver nitrate on the old water tells you when to stop.

## Oil, water and soap

**Aim.** To see how an [[emulsifying agent|emulsifying-agent]] steadies emulsions of different oils.

An **[[emulsion]]** is one liquid spread as fine drops in another. Shake mustard oil with water and you get one, for a minute. The drops meet, join and float up. Soap, or a [[detergent]], stops the joining.

```ng-figure
id: soap-drop
title: Why soap holds the drop
svg:
<svg viewBox="0 0 336 184" role="img" aria-label="An oil drop in water wrapped by soap: tails point into the oil and charged heads face the water" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="110" cy="96" r="46" fill="#E0B400" fill-opacity="0.35"/><path d="M167.0,98.2L159.5,93.8L152.0,98.2L144.5,93.8L137.0,98.2" stroke-width="1.2"/><circle cx="173" cy="96" r="5.5" class="uf" stroke="none"/><path d="M161.8,119.8L156.6,112.9L148.0,114.1L142.7,107.2L134.1,108.4" stroke-width="1.2"/><circle cx="168.204" cy="120.109" r="5.5" class="uf" stroke="none"/><path d="M148.7,137.9L146.6,129.4L138.1,127.3L136.0,118.8L127.5,116.6" stroke-width="1.2"/><circle cx="154.548" cy="140.548" r="5.5" class="uf" stroke="none"/><path d="M129.8,149.5L131.0,140.9L124.0,135.6L125.2,127.0L118.3,121.8" stroke-width="1.2"/><circle cx="134.109" cy="154.204" r="5.5" class="uf" stroke="none"/><path d="M107.8,153.0L112.2,145.5L107.8,138.0L112.2,130.5L107.8,123.0" stroke-width="1.2"/><circle cx="110" cy="159" r="5.5" class="uf" stroke="none"/><path d="M86.2,147.8L93.1,142.6L91.9,134.0L98.8,128.7L97.6,120.1" stroke-width="1.2"/><circle cx="85.8909" cy="154.204" r="5.5" class="uf" stroke="none"/><path d="M68.1,134.7L76.6,132.6L78.7,124.1L87.2,122.0L89.4,113.5" stroke-width="1.2"/><circle cx="65.4523" cy="140.548" r="5.5" class="uf" stroke="none"/><path d="M56.5,115.8L65.1,117.0L70.4,110.0L79.0,111.2L84.2,104.3" stroke-width="1.2"/><circle cx="51.7956" cy="120.109" r="5.5" class="uf" stroke="none"/><path d="M53.0,93.8L60.5,98.2L68.0,93.8L75.5,98.2L83.0,93.8" stroke-width="1.2"/><circle cx="47" cy="96" r="5.5" class="uf" stroke="none"/><path d="M58.2,72.2L63.4,79.1L72.0,77.9L77.3,84.8L85.9,83.6" stroke-width="1.2"/><circle cx="51.7956" cy="71.8909" r="5.5" class="uf" stroke="none"/><path d="M71.3,54.1L73.4,62.6L81.9,64.7L84.0,73.2L92.5,75.4" stroke-width="1.2"/><circle cx="65.4523" cy="51.4523" r="5.5" class="uf" stroke="none"/><path d="M90.2,42.5L89.0,51.1L96.0,56.4L94.8,65.0L101.7,70.2" stroke-width="1.2"/><circle cx="85.8909" cy="37.7956" r="5.5" class="uf" stroke="none"/><path d="M112.2,39.0L107.8,46.5L112.2,54.0L107.8,61.5L112.2,69.0" stroke-width="1.2"/><circle cx="110" cy="33" r="5.5" class="uf" stroke="none"/><path d="M133.8,44.2L126.9,49.4L128.1,58.0L121.2,63.3L122.4,71.9" stroke-width="1.2"/><circle cx="134.109" cy="37.7956" r="5.5" class="uf" stroke="none"/><path d="M151.9,57.3L143.4,59.4L141.3,67.9L132.8,70.0L130.6,78.5" stroke-width="1.2"/><circle cx="154.548" cy="51.4523" r="5.5" class="uf" stroke="none"/><path d="M163.5,76.2L154.9,75.0L149.6,82.0L141.0,80.8L135.8,87.7" stroke-width="1.2"/><circle cx="168.204" cy="71.8909" r="5.5" class="uf" stroke="none"/><text x="110" y="100" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">oil</text><path d="M166,65L206,40" stroke-width="1" stroke-dasharray="1 4"/><text x="210" y="38" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">head: loves water</text><text x="210" y="53" text-anchor="start" font-size="12" fill="currentColor" stroke="none">–COO⁻</text><path d="M150,96L206,100" stroke-width="1" stroke-dasharray="1 4"/><text x="210" y="98" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">tail: loves oil</text><text x="210" y="113" text-anchor="start" font-size="12" fill="currentColor" stroke="none">long C–H chain</text><text x="268" y="168" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">water all round</text></svg>
caption: Tails in the oil, charged heads in the water. Every drop now has a negative coat, and the drops repel.
part: 78, 118 | Oil drop | The dispersed phase.
part: 24, 150 | Water | The dispersion medium: this is an oil-in-water emulsion.
```

```ng-steps
id: emulsion-steps
title: Four oils, with and without soap
step: Dissolve 1 g of soap in 10 mL of warm distilled water: tube **A**.
step: Put 5 mL of water in tubes **B, C, D, E**. Add 10 drops of mustard, linseed, castor and machine oil, one to each.
step: Shake one tube for 5 minutes. Stand it up, **start the watch**, and stop when two layers show. Repeat for the others.
step: Add **2 drops of soap solution** to every tube. Shake for the same time and time each again.
```

**Sample readings** (made up; use your own)

| Oil | No soap (s) | With soap (s) |
|---|---|---|
| Mustard | 42 | 610 |
| Linseed | 55 | 720 |
| Castor | 95 | 1150 |
| Machine | 38 | 540 |

**Result.** Soap made every emulsion last many times longer *(sample readings)*.

A fair test changes one thing. Same drops of oil, same soap, same shaking time, same water. Then the time depends only on the oil.

```ng-numerical
id: times-steadier
title: How many times steadier?
question: Without soap the layers separate in {{a}} s; with soap in {{b}} minutes. By what factor did soap steady the emulsion?
var: a | 30 | 90 | 10
var: b | 8 | 20 | 1
answer: 60*b/a
unit: times
dp: 1
tol: 3
step: {{b}} minutes = {{60*b}} s
step: Factor $=\dfrac{ {{60*b}} }{ {{a}} }=$ **{{60*b/a:1}}**
```

:::tip Oil in water, or water in oil?
Add a drop of water-soluble dye. If the whole liquid takes the colour, water is the medium (milk). If only specks are coloured, oil is the medium (butter).
:::

<aside class="side-note"><b>Side note:</b> Your body emulsifies too. Bile salts coat fat drops in the small intestine just as soap does here. The finer the drops, the more surface the enzyme lipase has to work on.</aside>

```ng-mnemonic
id: soap-manners
title: Soap's manners
trick: Soap keeps its **head in the water** and its **tail in the oil**
meaning: The charged –COO⁻ head faces water; the long hydrocarbon tail dissolves in oil.
prompt: Which end of a soap ion points into the oil drop?
```

```ng-explain
id: soap-explain
prompt: In three lines, explain how two drops of soap keep oil and water mixed for ten minutes.
lines: 3
answer: Soap ions gather on the surface of each oil drop, tails in the oil and charged heads in the water. Every drop now carries a negative coat, so drops repel and cannot join. Small drops rise slowly, so the layers take much longer to separate.
```

**In one breath:** Shaken oil and water separate quickly; soap coats each drop with charge, so the drops cannot join.
