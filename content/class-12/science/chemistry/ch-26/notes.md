# Practical · Tests for functional groups

You are given a few drops of an organic compound and one question: which [[functional group|functional-group]] does it carry? Seven answers are possible in your syllabus. You met every reaction in Chapters 6 to 9. Here they become things you *see*: a fizz, a violet colour, a mirror, a smell.

:::tip You need from earlier
- **Alcohols and [[phenols|phenol]], and which is acidic:** Ch 7.
- **[[Aldehydes|aldehyde]], [[ketones|ketone]] and oxidation:** Ch 8.
- **[[Amines|amine]] and [[diazonium salts|diazonium-salt]]:** Ch 9.
- **Addition to C=C:** Class 11 Chemistry.
:::

:::tip Safety, before anything else
Use 2 or 3 drops, never a spoonful. Bromine, phenol and concentrated acid burn skin. Chloroform vapour and isocyanides are poisonous: fume cupboard only. Heat in a **water bath**, not on a flame.
:::

## Fizz first: carboxylic acid or phenol?

Start here, because an acid interferes with other tests. Two groups turn blue [[litmus]] red: carboxylic acids and phenols. Hydrogencarbonate tells them apart.

$$\begin{aligned}&\ce{RCOOH + NaHCO3}\\&\ce{-> RCOONa + H2O + CO2 ^}\end{aligned}$$

**Do it.** Put 2 mL of saturated $\ce{NaHCO3}$ solution in a tube. Add a few drops of the compound, slowly. Brisk [[effervescence]] means $\ce{-COOH}$. Phenol is a weaker acid than carbonic acid, so it cannot drive the gas out.

**Confirm the acid by its [[ester]].** Warm the compound with 1 mL of ethanol and 2 or 3 drops of concentrated $\ce{H2SO4}$ for 10 to 15 minutes in a water bath, then pour into sodium carbonate solution. A fruity smell confirms it.

**Confirm the phenol with neutral iron(III) chloride.** A violet, blue or green colour appears. Phenol itself gives violet.

:::tip "Neutral" is not a detail
Bottled $\ce{FeCl3}$ is acidic, and acid breaks up the coloured complex. Add dilute $\ce{NaOH}$ until a little brown solid just stays, filter, and use the clear liquid.
:::

**The phthalein test** is a second proof. Heat the phenol with phthalic anhydride and a drop of concentrated $\ce{H2SO4}$, cool, and pour into dilute $\ce{NaOH}$. Phenol gives pink: you have just made phenolphthalein. Resorcinol gives a green glow, which is fluorescein.

```ng-compare
id: acid-vs-phenol
title: Benzoic acid vs phenol
cols: Benzoic acid | Phenol
row: Blue litmus | red | faint red
row: $\ce{NaHCO3}$ | brisk fizz | no fizz
row: $\ce{NaOH}$ | dissolves | dissolves
row: Neutral $\ce{FeCl3}$ | buff solid | violet
```

```ng-explain
id: separate-phenol-acid
prompt: In three lines, say how you would separate a mixture of phenol and benzoic acid dissolved in ether.
lines: 3
answer: Shake the ether solution with sodium hydrogencarbonate solution. Benzoic acid becomes sodium benzoate and moves into the water layer; phenol stays in the ether. Add dilute HCl to the water layer to get benzoic acid back, and evaporate the ether to get phenol.
```

**In one breath:** Carboxylic acids fizz with hydrogencarbonate; phenols do not, but turn neutral iron(III) chloride violet.

## The carbonyl pair: aldehyde or ketone?

One test says "C=O is here". Three more say which kind.

```ng-figure
id: carbonyl-tubes
title: One test for both, three for aldehydes
svg:
<svg viewBox="0 0 336 168" role="img" aria-label="Four carbonyl tests: orange solid with 2,4-DNP, silver mirror with Tollens, red solid with Fehling, pink with Schiff" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="42" y="14" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">2,4-DNP</text><path d="M26.0,50H58.0V108.0A16.0,16.0 0 0 1 26.0,108.0Z" fill="#F0A030" fill-opacity="0.12" stroke="none"/><path d="M26.0,50H58.0" stroke-width="1"/><path d="M26.0,88H58.0V108.0A16.0,16.0 0 0 1 26.0,108.0Z" fill="#E8791E" fill-opacity="0.95" stroke="none"/><path d="M23.0,24H26.0V108.0A16.0,16.0 0 0 0 58.0,108.0V24H61.0"/><text x="42" y="144" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">orange solid</text><text x="42" y="160" text-anchor="middle" font-size="11.5" fill="currentColor" stroke="none">both</text><text x="126" y="14" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">Tollens’</text><path d="M110.0,50H142.0V108.0A16.0,16.0 0 0 1 110.0,108.0Z" fill="currentColor" fill-opacity="0.05" stroke="none"/><path d="M110.0,50H142.0" stroke-width="1"/><path d="M107.0,24H110.0V108.0A16.0,16.0 0 0 0 142.0,108.0V24H145.0"/><path d="M113,52V108A13,13 0 0 0 139,108V52" stroke="#9AA4AD" stroke-width="5"/><text x="126" y="144" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">silver mirror</text><text x="126" y="160" text-anchor="middle" font-size="11.5" fill="currentColor" stroke="none">aldehyde</text><text x="210" y="14" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">Fehling’s</text><path d="M194.0,50H226.0V108.0A16.0,16.0 0 0 1 194.0,108.0Z" fill="#2E86C1" fill-opacity="0.12" stroke="none"/><path d="M194.0,50H226.0" stroke-width="1"/><path d="M194.0,98H226.0V108.0A16.0,16.0 0 0 1 194.0,108.0Z" fill="#B5401F" fill-opacity="0.95" stroke="none"/><path d="M191.0,24H194.0V108.0A16.0,16.0 0 0 0 226.0,108.0V24H229.0"/><text x="210" y="144" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">red solid</text><text x="210" y="160" text-anchor="middle" font-size="11.5" fill="currentColor" stroke="none">aliphatic –CHO</text><text x="294" y="14" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">Schiff’s</text><path d="M278.0,50H310.0V108.0A16.0,16.0 0 0 1 278.0,108.0Z" fill="#D63384" fill-opacity="0.55" stroke="none"/><path d="M278.0,50H310.0" stroke-width="1"/><path d="M275.0,24H278.0V108.0A16.0,16.0 0 0 0 310.0,108.0V24H313.0"/><text x="294" y="144" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">pink</text><text x="294" y="160" text-anchor="middle" font-size="11.5" fill="currentColor" stroke="none">aldehyde</text></svg>
caption: Write the first tube before the other three: prove the C=O, then its kind.
part: 42, 66 | 2,4-DNP | Orange or yellow solid with an aldehyde or a ketone.
part: 126, 80 | Tollens' | A shining coat of silver on clean glass.
part: 210, 74 | Fehling's | Copper(I) oxide. Aromatic aldehydes fail this one.
part: 294, 80 | Schiff's | Pink returns in the cold. Never heat it.
```

```ng-draw
id: draw-carbonyl-tubes
title: Draw the four tubes
svg: ref: notes#carbonyl-tubes
time: 4
```

**2,4-DNP.** Add a few drops of 2,4-dinitrophenylhydrazine in alcohol to 2 or 3 drops of the compound. A yellow to orange-red solid proves C=O.

**[[Tollens' reagent|tollens-reagent]].** Make it fresh. Add a drop or two of $\ce{NaOH}$ to 1 mL of silver nitrate: brown $\ce{Ag2O}$ falls. Add ammonia drop by drop until it *just* dissolves. Add the compound and stand the tube in hot water for 5 minutes.

$$\begin{aligned}&\ce{RCHO + 2[Ag(NH3)2]+}\\&\ce{+ 3OH-}\\&\quad\ce{-> RCOO- + 2Ag v}\\&\qquad\ce{+ 4NH3 + 2H2O}\end{aligned}$$

**[[Fehling's solution|fehlings-solution]].** Mix 1 mL each of A (copper sulphate) and B (alkaline tartrate). Add 2 or 3 drops of the compound and heat in a water bath for 2 minutes.

$$\begin{aligned}&\ce{RCHO + 2Cu^2+ + 5OH-}\\&\quad\ce{-> RCOO- + Cu2O v}\\&\qquad\ce{+ 3H2O}\end{aligned}$$

The tartrate holds $\ce{Cu^2+}$ in a complex, so that blue copper hydroxide does not fall out in the alkali. **[[Benedict's solution|benedicts-solution]]** uses citrate for the same job, and keeps for months in one bottle.

**[[Schiff's reagent|schiffs-reagent]].** Two or three drops, cold. The pink comes back with aldehydes.

```ng-derive
id: derive-tollens
title: Balance the silver mirror
prompt: Write the two half-reactions in alkaline solution for Tollens' test on an aldehyde RCHO, and add them.
time: 6
check: Oxidation: $\ce{RCHO + 3OH-}$ $\ce{-> RCOO- + 2H2O + 2e-}$ | 1
check: Reduction: $\ce{[Ag(NH3)2]+ + e-}$ $\ce{-> Ag + 2NH3}$ | 1
check: Double the reduction and add, so that 2 electrons cancel | 1
check: Total: $\ce{RCHO + 2[Ag(NH3)2]+ + 3OH-}$ $\ce{-> RCOO- + 2Ag + 4NH3 + 2H2O}$ | 1
```

```ng-video
id: video-aldehyde
title: Tests for Aldehyde - MeitY OLabs
youtube: https://www.youtube.com/watch?v=X7ZJqLEhX9k
channel: amritacreate
note: Pause before each result and say the colour. Then write the three aldehyde tests as record lines.
```

:::tip Pour the mirror away today
Tollens' reagent left standing can form an explosive black solid. Make a little, use it, then add dilute nitric acid and rinse it down with plenty of water. Never heat it on a flame.
:::

```ng-fill
id: which-carbonyl
title: Name the compound type
cols: 2,4-DNP · Tollens' · Fehling's | It is
row: orange · mirror · red | [[an aliphatic aldehyde, such as ethanal]]
row: orange · mirror · stays blue | [[an aromatic aldehyde, such as benzaldehyde]]
row: orange · no mirror · stays blue | [[a ketone, such as propanone]]
row: no solid · mirror | [[methanoic acid: its H–C=O is easily oxidised]]
```

**In one breath:** 2,4-DNP finds C=O; Tollens', Fehling's and Schiff's pick out aldehydes; Fehling's misses the aromatic ones.

## Alcohols: found, then sorted

**Ceric ammonium nitrate.** Dissolve the compound in water or dioxane and add a few drops of the yellow reagent. A **red** colour means an alcohol:

$$\begin{aligned}&\ce{(NH4)2[Ce(NO3)6] + 3ROH}\\&\ce{-> [Ce(NO3)4(ROH)3]}\\&\qquad\ce{+ 2NH4NO3}\end{aligned}$$

Look at once: with more reagent, or after a while, the red fades.

**[[Lucas test|lucas-test]].** Shake 1 mL with 10 mL of zinc chloride in concentrated $\ce{HCl}$, and watch the clock. The alcohol dissolves; the chloride made from it does not, so it separates.

```ng-figure
id: lucas-tubes
title: The Lucas clock
svg:
<svg viewBox="0 0 336 166" role="img" aria-label="Lucas test: primary stays clear, secondary turns cloudy in one to five minutes, tertiary gives two layers at once" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="60" y="14" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">primary</text><path d="M44.0,50H76.0V108.0A16.0,16.0 0 0 1 44.0,108.0Z" fill="currentColor" fill-opacity="0.07" stroke="none"/><path d="M44.0,50H76.0" stroke-width="1"/><path d="M41.0,24H44.0V108.0A16.0,16.0 0 0 0 76.0,108.0V24H79.0"/><text x="60" y="144" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">one clear layer</text><text x="60" y="159" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">no change yet</text><text x="168" y="14" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">secondary</text><path d="M152.0,50H184.0V108.0A16.0,16.0 0 0 1 152.0,108.0Z" fill="currentColor" fill-opacity="0.2" stroke="none"/><path d="M152.0,50H184.0" stroke-width="1"/><path d="M149.0,24H152.0V108.0A16.0,16.0 0 0 0 184.0,108.0V24H187.0"/><circle cx="170.95" cy="94.5729" r="1.6" fill="#E0B400" stroke="none"/><circle cx="175.085" cy="105.007" r="1.6" fill="#E0B400" stroke="none"/><circle cx="173.758" cy="103.961" r="1.6" fill="#E0B400" stroke="none"/><circle cx="156.696" cy="80.2124" r="1.6" fill="#E0B400" stroke="none"/><circle cx="178.641" cy="89.7467" r="1.6" fill="#E0B400" stroke="none"/><circle cx="177.622" cy="61.8867" r="1.6" fill="#E0B400" stroke="none"/><circle cx="167.258" cy="68.8218" r="1.6" fill="#E0B400" stroke="none"/><circle cx="169.05" cy="85.8449" r="1.6" fill="#E0B400" stroke="none"/><circle cx="156.315" cy="67.2699" r="1.6" fill="#E0B400" stroke="none"/><circle cx="162.708" cy="103.65" r="1.6" fill="#E0B400" stroke="none"/><circle cx="174.377" cy="64.2994" r="1.6" fill="#E0B400" stroke="none"/><circle cx="175.132" cy="63.2159" r="1.6" fill="#E0B400" stroke="none"/><circle cx="170.819" cy="62.5884" r="1.6" fill="#E0B400" stroke="none"/><circle cx="156.043" cy="101.313" r="1.6" fill="#E0B400" stroke="none"/><circle cx="161.027" cy="67.205" r="1.6" fill="#E0B400" stroke="none"/><circle cx="179.578" cy="101.365" r="1.6" fill="#E0B400" stroke="none"/><text x="168" y="144" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">cloudy, then</text><text x="168" y="159" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">2 layers, 1–5 min</text><text x="276" y="14" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">tertiary</text><path d="M260.0,50H292.0V108.0A16.0,16.0 0 0 1 260.0,108.0Z" fill="currentColor" fill-opacity="0.07" stroke="none"/><path d="M260.0,50H292.0" stroke-width="1"/><path d="M257.0,24H260.0V108.0A16.0,16.0 0 0 0 292.0,108.0V24H295.0"/><rect x="260" y="50" width="32" height="22" fill="#E0B400" fill-opacity="0.7" stroke="none"/><path d="M260,72h32" stroke-width="1"/><text x="276" y="144" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">two layers</text><text x="276" y="159" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">at once</text></svg>
caption: The more stable the carbocation, the sooner the chloride appears.
part: 60, 88 | Primary | Hardly reacts in the cold.
part: 168, 88 | Secondary | Cloudy within minutes.
part: 276, 98 | Tertiary | The upper layer is the alkyl chloride.
```

```ng-draw
id: draw-lucas
title: Draw the Lucas tubes
svg: ref: notes#lucas-tubes
time: 3
```

**[[Iodoform test|iodoform-test]].** Warm with iodine in $\ce{KI}$ and $\ce{NaOH}$ at 60 °C. Yellow crystals with a hospital smell mean the molecule has $\ce{CH3-CO-}$, or $\ce{CH3-CH(OH)-}$, which the reagent oxidises to it. So ethanol passes and methanol fails.

```ng-fill
id: iodoform-who
title: Yellow crystals or not?
cols: Compound | Iodoform test
row: Ethanol | [[yes]]
row: Methanol | [[no]]
row: Propan-2-ol | [[yes]]
row: Propan-1-ol | [[no]]
row: Propanone | [[yes]]
row: Benzaldehyde | [[no]]
```

```ng-numerical
id: iodoform-mass
title: Why the crystals look so many
question: {{m}} g of ethanol (46 g mol⁻¹) is fully converted to iodoform, CHI₃ (394 g mol⁻¹). What mass of yellow solid forms?
var: m | 0.1 | 0.5 | 0.05
answer: m/46*394
unit: g
dp: 2
tol: 3
step: 1 mol of ethanol gives 1 mol of $\ce{CHI3}$
step: mass $=\dfrac{ {{m}} }{46}\times394=$ **{{m/46*394:2}} g**
step: The three iodine atoms make the product more than eight times as heavy
```

```ng-mnemonic
id: lucas-tsp
title: Who clouds first?
trick: **T**ea at once, **S**ugar in five minutes, **P**ancakes: keep waiting
meaning: **T**ertiary at once, **S**econdary in 1–5 minutes, **P**rimary not in the cold.
prompt: In the Lucas test, which class of alcohol turns cloudy at once?
```

**In one breath:** Ceric nitrate turns red with alcohols; Lucas sorts them by time; iodoform finds CH₃CO– and CH₃CH(OH)–.

## Primary amines

Amines are bases, so a water-hating amine dissolves in dilute $\ce{HCl}$ as its salt. That is the first hint.

**[[Carbylamine test|carbylamine-test]].** Warm 2 or 3 drops with chloroform and alcoholic $\ce{KOH}$. A foul smell means a **primary** amine, aliphatic or aromatic.

$$\begin{aligned}&\ce{RNH2 + CHCl3 + 3KOH}\\&\ce{-> RNC + 3KCl + 3H2O}\end{aligned}$$

:::tip One faint whiff, then kill it
Isocyanides are poisonous. Do this in the fume cupboard with your teacher. Notice the smell from a distance, cool the tube, and add concentrated $\ce{HCl}$ at once to destroy it.
:::

**[[Azo dye|azo-dye]] test.** This one says *aromatic* primary amine. It is [[diazotisation]] followed by coupling.

```ng-steps
id: azo-test
title: A dye in the cold
step: Dissolve the amine in dilute $\ce{HCl}$ and stand the tube in **ice**.
step: Add ice-cold sodium nitrite solution. Diazotisation gives the diazonium salt.
step: Dissolve 2-naphthol in dilute $\ce{NaOH}$ in another tube and cool it.
step: Pour the **diazonium solution into the naphthol**. A scarlet dye forms.
```

$$\begin{aligned}&\ce{C6H5NH2 + NaNO2 + 2HCl}\\&\ce{-> C6H5N2+Cl- + NaCl}\\&\qquad\ce{+ 2H2O}\end{aligned}$$

An aliphatic amine also reacts with nitrous acid, but its diazonium salt falls apart even in ice: nitrogen bubbles off and no dye appears.

```ng-numerical
id: nitrite-needed
title: How much nitrite?
question: You diazotise {{m}} g of aniline (93 g mol⁻¹). What mass of sodium nitrite (69 g mol⁻¹) is just enough?
var: m | 0.2 | 1.0 | 0.1
answer: m/93*69
unit: g
dp: 3
tol: 3
step: Aniline and nitrite react 1 : 1
step: mass $=\dfrac{ {{m}} }{93}\times69=$ **{{m/93*69:3}} g**
```

```ng-explain
id: ethylamine-aniline
prompt: In three lines, tell ethylamine, diethylamine and aniline apart with two tests.
lines: 3
answer: Warm each with chloroform and alcoholic KOH: diethylamine, a secondary amine, gives no foul smell; the other two do. Treat those two with cold nitrous acid and then alkaline 2-naphthol: aniline gives a scarlet dye, ethylamine only bubbles of nitrogen.
```

**In one breath:** Foul carbylamine smell: any primary amine. Scarlet dye with cold nitrous acid and 2-naphthol: an aromatic one.

## Unsaturation, and the whole search

A C=C or C≡C bond makes a compound [[unsaturated]]. Two tests, and you need **both**. [[Bromine water|bromine-water]] loses its orange colour, and cold alkaline permanganate ([[Baeyer's reagent|baeyers-test]]) loses its purple and leaves brown $\ce{MnO2}$.

$$\begin{aligned}&\ce{CH2=CH2 + Br2}\\&\quad\ce{-> CH2Br-CH2Br}\end{aligned}$$

Why both? Each can be fooled. Phenol and aniline take the colour from bromine water by *substitution*, giving a white solid. Aldehydes take the colour from permanganate by *oxidation*. So test for C=C **last**, when those groups have been ruled out.

<figure class="fig" id="group-search">
<svg viewBox="0 0 336 276" role="img" aria-label="Search order for one functional group: hydrogencarbonate, ferric chloride, 2,4-DNP, carbylamine, ceric nitrate, then bromine and permanganate" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="8" width="176" height="30" rx="7"/><text x="94" y="28" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">NaHCO₃: fizz?</text><path d="M184,23L226,23M219.9,19.6L226,23L219.9,26.4"/><text x="204" y="17" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">yes</text><rect x="230" y="8" width="100" height="30" rx="7" fill="#E0B400" fill-opacity="0.35"/><text x="280" y="28" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">–COOH</text><path d="M94,39L94,53M97.4,46.9L94,53L90.6,46.9"/><text x="102" y="51" text-anchor="start" font-size="12" fill="currentColor" stroke="none">no</text><rect x="6" y="54" width="176" height="30" rx="7"/><text x="94" y="74" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">neutral FeCl₃: violet?</text><path d="M184,69L226,69M219.9,65.6L226,69L219.9,72.4"/><text x="204" y="63" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">yes</text><rect x="230" y="54" width="100" height="30" rx="7" fill="#E0B400" fill-opacity="0.35"/><text x="280" y="74" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">phenol</text><path d="M94,85L94,99M97.4,92.9L94,99L90.6,92.9"/><text x="102" y="97" text-anchor="start" font-size="12" fill="currentColor" stroke="none">no</text><rect x="6" y="100" width="176" height="30" rx="7"/><text x="94" y="120" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">2,4-DNP: orange?</text><path d="M184,115L226,115M219.9,111.6L226,115L219.9,118.4"/><text x="204" y="109" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">yes</text><rect x="230" y="100" width="100" height="30" rx="7" fill="#E0B400" fill-opacity="0.35"/><text x="280" y="120" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">C=O</text><path d="M94,131L94,145M97.4,138.9L94,145L90.6,138.9"/><text x="102" y="143" text-anchor="start" font-size="12" fill="currentColor" stroke="none">no</text><rect x="6" y="146" width="176" height="30" rx="7"/><text x="94" y="166" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">CHCl₃ + KOH: foul?</text><path d="M184,161L226,161M219.9,157.6L226,161L219.9,164.4"/><text x="204" y="155" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">yes</text><rect x="230" y="146" width="100" height="30" rx="7" fill="#E0B400" fill-opacity="0.35"/><text x="280" y="166" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">–NH₂, 1°</text><path d="M94,177L94,191M97.4,184.9L94,191L90.6,184.9"/><text x="102" y="189" text-anchor="start" font-size="12" fill="currentColor" stroke="none">no</text><rect x="6" y="192" width="176" height="30" rx="7"/><text x="94" y="212" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">ceric nitrate: red?</text><path d="M184,207L226,207M219.9,203.6L226,207L219.9,210.4"/><text x="204" y="201" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">yes</text><rect x="230" y="192" width="100" height="30" rx="7" fill="#E0B400" fill-opacity="0.35"/><text x="280" y="212" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">alcohol</text><path d="M94,223L94,237M97.4,230.9L94,237L90.6,230.9"/><text x="102" y="235" text-anchor="start" font-size="12" fill="currentColor" stroke="none">no</text><rect x="6" y="238" width="176" height="30" rx="7"/><text x="94" y="258" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">Br₂ and KMnO₄ fade?</text><path d="M184,253L226,253M219.9,249.6L226,253L219.9,256.4"/><text x="204" y="247" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">yes</text><rect x="230" y="238" width="100" height="30" rx="7" fill="#E0B400" fill-opacity="0.35"/><text x="280" y="258" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">C=C</text></svg>
<figcaption>Go down until you meet a yes. Then do the confirming test for that group.</figcaption>
</figure>

```ng-draw
id: draw-group-search
title: Draw the search from memory
svg: ref: notes#group-search
time: 5
```

```ng-video
id: video-functional-groups
title: Tests for the Functional Group Present in the Organic Compounds - MeitY OLabs
youtube: https://www.youtube.com/watch?v=n4esSHxz_J8
channel: amritacreate
note: Keep your search diagram beside you. Tick each question as the video answers it.
```

:::skeleton How to write it in the record
**Experiment:** 2 mL saturated $\ce{NaHCO3}$ + 3 drops of compound
**Observation:** brisk effervescence; the gas turns lime water milky
**Inference:** carboxylic acid, $\ce{-COOH}$, present
**Confirming test:** warmed with ethanol and conc. $\ce{H2SO4}$: fruity smell of an ester
**Result:** the compound contains the $\ce{-COOH}$ group
:::

```ng-mnemonic
id: search-order
title: Six questions in order
trick: **A**ll **P**upils **C**an **A**sk **A**mir **U**ncle
meaning: **A**cid, **P**henol, **C**arbonyl, **A**mine, **A**lcohol, **U**nsaturation.
prompt: In what order do you search for a functional group?
```

```ng-fill
id: mystery-bottles
title: Five mystery bottles
cols: What happened | Group
row: No fizz; violet with neutral FeCl₃ | [[phenol]]
row: Red with ceric nitrate; cloudy at once with Lucas reagent | [[tertiary alcohol]]
row: Orange with 2,4-DNP; silver mirror | [[aldehyde]]
row: Dissolves in HCl; scarlet dye in the cold | [[aromatic primary amine]]
row: Only bromine water and cold KMnO₄ fade | [[C=C or C≡C]]
```

**In one breath:** Acid, phenol, carbonyl, amine, alcohol, then unsaturation: stop at the first yes and confirm it.
