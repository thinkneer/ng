# Practical · Making crystals and compounds

Every other practical asks *what is it?* or *how much?* This one asks you to make something, weigh it, and hand it over in a labelled packet. Two skills carry the work: growing good crystals, and knowing how much you *could* have got.

:::tip You need from earlier
- **[[Double salts|double-salt]] and [[complex ions|complex-ion]]:** Ch 5.
- **[[Limiting reagent|limiting-reagent]]:** Class 11 Chemistry.
- **[[Hydrolysis]] of $\ce{Fe^2+}$ and $\ce{Al^3+}$ salts:** Class 11 Chemistry.
- **[[Acylation]] and [[diazonium salts|diazonium-salt]]:** Ch 9.
:::

## Growing a double salt

**Aim.** To prepare crystals of (a) [[Mohr's salt|mohrs-salt]] and (b) [[potash alum|potash-alum]].

$$\begin{aligned}&\ce{FeSO4 + (NH4)2SO4 + 6H2O}\\&\ce{-> FeSO4.(NH4)2SO4.6H2O}\end{aligned}$$

$$\begin{aligned}&\ce{K2SO4 + Al2(SO4)3 + 24H2O}\\&\ce{-> K2SO4.Al2(SO4)3.24H2O}\end{aligned}$$

Growing them is a [[crystallisation|crystallization]] from a [[saturated solution|saturated-solution]]. Two salts go into the water and one kind of crystal comes out, because the ions pack better together than apart. Dissolve that crystal and you get all the separate ions back. That is what makes it a double salt and not a complex.

```ng-figure
id: grow-crystals
title: The three moments
svg:
<svg viewBox="0 0 336 182" role="img" aria-label="Growing crystals: dissolve hot, stop when a crust forms on a glass rod, cool slowly" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="24" y="84" width="68" height="56" fill="currentColor" fill-opacity="0.07" stroke="none"/><path d="M24,84H92" stroke-width="1"/><path d="M20,60H24V140H92V60H96"/><path d="M70,36L52,132" stroke-width="3" stroke-opacity="0.6"/><path d="M40,72q-4,-8 0,-14t0,-14M58,62q-4,-8 0,-14" stroke-width="1"/><text x="58" y="160" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">hot: all dissolved</text><rect x="134" y="112" width="68" height="28" fill="currentColor" fill-opacity="0.16" stroke="none"/><path d="M134,112H202" stroke-width="1"/><path d="M130,60H134V140H202V60H206"/><path d="M186,40L160,132" stroke-width="3" stroke-opacity="0.6"/><path d="M181,56L175,78" stroke="#E0B400" stroke-width="6"/><text x="168" y="160" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">crust on a rod</text><text x="168" y="175" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">stop heating</text><rect x="244" y="112" width="68" height="28" fill="currentColor" fill-opacity="0.05" stroke="none"/><path d="M244,112H312" stroke-width="1"/><path d="M240,60H244V140H312V60H316"/><polygon points="262,124 270,132 262,139 254,132" class="uf" fill-opacity="0.7" stroke-width="1"/><polygon points="280,120 290,130 280,139 270,130" class="uf" fill-opacity="0.7" stroke-width="1"/><polygon points="298,124 306,132 298,139 290,132" class="uf" fill-opacity="0.7" stroke-width="1"/><polygon points="271,114 277,120 271,126 265,120" class="uf" fill-opacity="0.7" stroke-width="1"/><text x="278" y="160" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">cool slowly</text><text x="278" y="175" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">big crystals</text><path d="M102,100L122,100M115.9,96.6L122,100L115.9,103.4"/><path d="M212,100L232,100M225.9,96.6L232,100L225.9,103.4"/></svg>
caption: The middle one decides everything. Stop too soon: no crystals. Too late: a dry crust.
part: 40, 108 | Hot solution | Just enough water to dissolve both salts.
part: 150, 88 | Crystallisation point | A drop on a cold rod forms a crust when you blow on it.
part: 296, 92 | Slow cooling | Do not move the beaker.
```

```ng-draw
id: draw-grow-crystals
title: Draw the three stages
svg: ref: notes#grow-crystals
time: 4
```

```ng-steps
id: mohr-steps
title: Mohr's salt
step: Weigh 3.5 g of iron(II) sulphate and 1.7 g of ammonium sulphate **separately**.
step: Warm 5 mL of distilled water with about 0.5 mL of **dilute sulphuric acid**, and dissolve both in it.
step: Heat gently to the **crystallisation point**. Do not boil for long.
step: Cover and let it cool **slowly, undisturbed**. Pale green crystals grow.
step: Pour off the mother liquor. Wash with a very little cold 1 : 1 water and alcohol.
step: Dry between folds of filter paper, **not** over a flame. Weigh.
```

For the alum, dissolve 6.6 g of aluminium sulphate in 10 mL of water at about 40 °C with 0.4 mL of dilute sulphuric acid, add 2.4 g of powdered potassium sulphate, warm until clear, and go on in the same way. The crystals are colourless octahedra, the same shape for every alum: they are [[isomorphous]].

Each odd-looking step has a reason:

```ng-fill
id: why-crystal-steps
title: Why do we do that?
cols: Step | Reason
row: A little dilute H₂SO₄ | [[stops Fe²⁺ or Al³⁺ hydrolysing to a cloudy hydroxide]]
row: No long boiling (Mohr's salt) | [[air would oxidise Fe²⁺ to Fe³⁺]]
row: Slow cooling | [[few nuclei, so few and large crystals]]
row: Washing with cold water and alcohol | [[removes mother liquor, dissolves little salt]]
row: Drying in filter paper | [[heat would drive off water of crystallisation]]
```

**In one breath:** Dissolve both salts hot with a little acid, stop at the crystallisation point, cool slowly, wash cold, dry in paper.

## How much should you get?

A [[yield]] means nothing alone. Compare it with the most the recipe allows, the *theoretical yield*. The reagent that runs out first sets it.

:::formula Percentage yield
$$\%\ \text{yield}=\frac{\text{mass obtained}}{\text{theoretical mass}}\times100$$

Theoretical mass = moles of the **limiting** reagent × ratio × molar mass of product. Count the water of crystallisation. Common slip: using the reagent of smaller *mass*.
:::

:::skeleton Yield of Mohr's salt (sample readings)
**Given:** 3.5 g $\ce{FeSO4.7H2O}$ (278 g mol⁻¹), 1.7 g $\ce{(NH4)2SO4}$ (132 g mol⁻¹), crystals 3.9 g

**Moles:** iron salt 0.0126, ammonium salt 0.0129; they react 1 : 1, so the iron salt is limiting

**Theoretical mass** $=0.0126\times392=4.94$ g

$$\%=\frac{3.9}{4.94}\times100=\boxed{79\ \%}$$
:::

Where did the rest go? Mostly into the **[[mother liquor|mother-liquor]]**, the liquid left over the crystals. Cold water still holds some salt, and a yield above 100 % would mean your crystals were wet.

```ng-numerical
id: mohr-yield
title: Yield with fresh masses
question: You start with {{a}} g of FeSO₄·7H₂O (278 g mol⁻¹) and more than enough ammonium sulphate. You get {{b}} g of Mohr's salt (392 g mol⁻¹). Find the percentage yield.
var: a | 5 | 8 | 0.5
var: b | 4 | 6 | 0.5
answer: b/(a/278*392)*100
unit: %
dp: 1
tol: 3
step: moles of iron salt $=\dfrac{ {{a}} }{278}={{a/278:4}}$
step: theoretical mass $={{a/278:4}}\times392={{a/278*392:2}}$ g
step: yield $=\dfrac{ {{b}} }{ {{a/278*392:2}} }\times100=$ **{{b/(a/278*392)*100:1}} %**
```

```ng-mnemonic
id: hot-slow-cold
title: Good crystals in five words
trick: **Hot, Stop, Slow, Cold, Fold**
meaning: Dissolve **hot**; **stop** at the crust; cool **slow**ly; wash **cold**; dry in the **fold**s of filter paper.
prompt: Five words for growing and drying crystals?
```

**In one breath:** Moles first, then the limiting reagent, then mass with its water; what you lack is mostly in the mother liquor.

## The green complex

**Aim.** To prepare potassium trioxalatoferrate(III), called potassium ferric oxalate in the syllabus.

$$\begin{aligned}&\ce{FeCl3 + 3H2C2O4 + 6KOH}\\&\ce{-> K3[Fe(C2O4)3] + 3KCl}\\&\qquad\ce{+ 6H2O}\end{aligned}$$

```ng-steps
id: ferrioxalate-steps
title: Emerald crystals
step: Dissolve 3.0 g of oxalic acid in 12.5 mL of **hot** water.
step: Add 3.8 g of potassium hydroxide **in small lots**, stirring. It gives out heat.
step: Add 2.5 g of iron(III) chloride and stir until all has dissolved. The brown colour turns **green**.
step: Filter. Evaporate the green liquid gently on a **water bath**; do not take it to dryness.
step: Cool slowly, **away from bright light**. Filter, wash with cold water and alcohol, and dry in paper.
```

This time the iron does not come back when the crystals dissolve. Three oxalate [[ligands|ligand]], each gripping with two oxygen atoms, hold it in a [[chelate]]: coordination number 6. Add potassium thiocyanate and there is hardly any of the blood-red colour that free $\ce{Fe^3+}$ gives at once.

Now a good question for the viva. Which of the three reagents runs out?

```ng-figure
id: who-runs-out
title: Divide, then compare
svg:
<svg viewBox="0 0 336 186" role="img" aria-label="Bars of millimoles divided by the equation number: iron chloride 9.25, oxalic acid 7.94, potassium hydroxide 11.29; oxalic acid is shortest" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="6" y="43" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">FeCl₃·6H₂O</text><rect x="104" y="24" width="120.25" height="28" fill="currentColor" fill-opacity="0.15"/><text x="232.25" y="43" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">9.25</text><text x="6" y="89" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">oxalic acid</text><rect x="104" y="70" width="103.22" height="28" fill="#E0B400" fill-opacity="0.75"/><text x="215.22" y="89" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">7.94</text><text x="6" y="135" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">KOH</text><rect x="104" y="116" width="146.77" height="28" fill="currentColor" fill-opacity="0.15"/><text x="258.77" y="135" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">11.29</text><path d="M104,14V160"/><path d="M207.2,14V160" stroke-dasharray="4 4" stroke-width="1"/><text x="104" y="178" text-anchor="start" font-size="12" fill="currentColor" stroke="none">mmol ÷ number in the equation</text></svg>
caption: Oxalic acid has the shortest bar, so it runs out first, though its mass is not the smallest.
part: 130, 38 | Iron chloride | 2.5 g ÷ 270.3 = 9.25 mmol.
part: 130, 84 | Oxalic acid | 3.0 g ÷ 126 = 23.8 mmol, needed three at a time.
part: 130, 130 | Potassium hydroxide | 3.8 g ÷ 56.1 = 67.7 mmol, needed six at a time.
```

```ng-numerical
id: ferrioxalate-yield
title: The most you can make
question: With {{m}} g of oxalic acid, H₂C₂O₄·2H₂O (126 g mol⁻¹), as the limiting reagent, what mass of K₃[Fe(C₂O₄)₃]·3H₂O (491 g mol⁻¹) is possible?
var: m | 2 | 4 | 0.2
answer: m/126/3*491
unit: g
dp: 2
tol: 2
step: moles of acid $=\dfrac{ {{m}} }{126}={{m/126:4}}$
step: three make one complex: ${{m/126/3:5}}$ mol
step: mass $={{m/126/3:5}}\times491=$ **{{m/126/3*491:2}} g**
```

:::tip Keep it in the dark
Light passes an electron from oxalate to iron: $\ce{Fe^3+}$ becomes $\ce{Fe^2+}$ and $\ce{CO2}$ escapes. Crystals left on a sunny sill turn yellow and dull.
:::

```ng-explain
id: double-or-complex
prompt: In three lines, say how you would show that Mohr's salt is a double salt and the green crystals are a complex.
lines: 3
answer: Dissolve each in water. Mohr's salt gives the tests of every ion in it: Fe²⁺, NH₄⁺ and SO₄²⁻. The green crystals give tests for K⁺, but not the usual test for Fe³⁺, because the iron stays bound in [Fe(C₂O₄)₃]³⁻.
```

**In one breath:** Oxalate wraps Fe³⁺ in a green chelate; oxalic acid is the limiting reagent, and light spoils the crystals.

## One organic preparation

The syllabus lets the school pick **one** of four. Learn yours well and know the idea behind the others.

```ng-fill
id: four-preparations
title: Four products, four reactions
cols: Product, its look | Reaction (from which chapter)
row: Acetanilide, white flakes, melts at 114 °C | [[acylation of aniline (Ch 9)]]
row: Dibenzalacetone, pale yellow, about 111 °C | [[crossed aldol of benzaldehyde and acetone (Ch 8)]]
row: p-Nitroacetanilide, colourless needles, about 216 °C | [[nitration of acetanilide (Ch 9)]]
row: Aniline yellow, or 2-naphthol aniline dye | [[diazotisation, then coupling (Ch 9)]]
```

**Acetanilide, worked through.** The mixture is boiled under [[reflux]], and the crude solid is cleaned by [[recrystallisation]]. Acetic anhydride hands its acetyl group to the nitrogen of aniline:

$$\begin{aligned}&\ce{C6H5NH2 + (CH3CO)2O}\\&\ce{-> C6H5NHCOCH3}\\&\qquad\ce{+ CH3COOH}\end{aligned}$$

```ng-figure
id: reflux-acetanilide
title: Boiling without losing anything
svg:
<svg viewBox="0 0 336 222" role="img" aria-label="Refluxing aniline with acetic anhydride: flask in a sand bath with an upright air condenser" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M92,16V100M108,16V100"/><path d="M92,100V112A34,34 0 1 0 108,112V100"/><path d="M70,136H130A34,34 0 0 1 123,166A34,34 0 0 1 77,166A34,34 0 0 1 70,136Z" fill="currentColor" fill-opacity="0.12" stroke="none"/><path d="M54,160V184H146V160"/><rect x="55" y="172" width="90" height="12" fill="#E0B400" fill-opacity="0.4" stroke="none"/><path d="M100,214Q88,202 100,190Q112,202 100,214Z" class="u"/><path d="M86,92L86,50M82.6,56.1L86,50L89.4,56.1"/><path d="M114,50L114,92M117.4,85.9L114,92L110.6,85.9"/><path d="M108,34L172,34" stroke-width="1" stroke-dasharray="1 4"/><text x="176" y="32" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">air condenser: vapour</text><text x="176" y="47" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">cools and drips back</text><path d="M128,146L172,122" stroke-width="1" stroke-dasharray="1 4"/><text x="176" y="118" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">aniline + acetic</text><text x="176" y="133" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">anhydride + acid</text><path d="M146,178L172,178" stroke-width="1" stroke-dasharray="1 4"/><text x="176" y="182" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">sand bath</text><circle cx="92" cy="164" r="2.5" /><circle cx="104" cy="166" r="2.5" /><path d="M106,166L172,152" stroke-width="1" stroke-dasharray="1 4"/><text x="176" y="157" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">pumice</text></svg>
caption: Under reflux the vapour rises, cools on the glass and drips back, so you can boil for a long time.
part: 60, 70 | Air condenser | Air is cold enough: these liquids boil far above room temperature.
part: 70, 126 | Flask | Never more than half full.
```

```ng-draw
id: draw-reflux
title: Draw the reflux set-up
svg: ref: notes#reflux-acetanilide
time: 4
```

```ng-steps
id: acetanilide-steps
title: From oil to white flakes
step: In a **dry** flask put 5 mL of aniline, 5 mL of acetic anhydride and 5 mL of glacial acetic acid. Add a few pieces of pumice.
step: Fit the condenser. Reflux gently for 10 to 15 minutes.
step: Cool, then pour slowly into 150 to 200 mL of **ice-cold water**, stirring. A white solid falls.
step: Filter and wash until the washings are **neutral to litmus**.
step: Recrystallise from hot water with a few drops of alcohol. Dry.
step: Weigh, and take the melting point.
```

:::skeleton Yield of acetanilide (sample readings)
**Aniline:** 5.1 g ÷ 93.1 = 0.0548 mol

**Acetic anhydride:** 5.4 g ÷ 102.1 = 0.0529 mol → limiting

**Theoretical mass** $=0.0529\times135.2=7.15$ g

**Obtained** 5.4 g:
$$\%=\frac{5.4}{7.15}\times100=\boxed{76\ \%}$$
:::

A sharp [[melting point|melting-point]] is your proof of purity. An impure solid melts lower and over a wide range.

```ng-derive
id: derive-recrystallise
title: Defend every step of recrystallising
prompt: Explain how recrystallisation from hot water purifies acetanilide, step by step.
time: 5
check: Acetanilide is much more soluble in hot water than in cold | 1
check: Dissolve in the least hot water; filter hot to remove insoluble dirt | 1
check: On cooling acetanilide crystallises, while small amounts of soluble impurity stay in the mother liquor | 1
check: Filter, wash with a little cold water, dry, and check the melting point | 1
```

**For the dyes,** three rules: keep [[diazotisation]] at **0–5 °C**, because the diazonium salt breaks up into phenol and nitrogen when warm; pour the **diazonium solution into the alkaline 2-naphthol**, not the other way; and note that aniline yellow couples in weak *acid*, 2-naphthol in *alkali*.

:::tip Safety for the organic bench
Aniline passes through skin and harms the blood; acetic anhydride and nitrating mixture burn. Gloves, goggles, fume cupboard, and a teacher beside you. No tasting, no smelling, no flames near alcohol.
:::

<aside class="side-note"><b>Side note:</b> Acetanilide was sold as a fever medicine in 1886 under the name Antifebrin. It worked, but it also damaged the haemoglobin of some patients. Its close relative with one extra –OH, paracetamol, is what people take today.</aside>

```ng-mnemonic
id: dye-pouring
title: Which goes into which?
trick: **D into N**: **D**iazo goes into **N**aphthol, never the reverse
meaning: Pouring diazonium solution into alkaline 2-naphthol keeps the mixture alkaline, and the coupling needs alkali.
prompt: In making the 2-naphthol dye, which solution is poured into which?
```

```ng-explain
id: why-anhydride
prompt: In two lines, say why acetic anhydride is preferred to acetyl chloride for this preparation.
lines: 2
answer: Acetic anhydride reacts smoothly and gives ethanoic acid. Acetyl chloride reacts violently, fumes in moist air and gives HCl, which ties up some aniline as its salt.
```

**In one breath:** Reflux aniline with acetic anhydride, drown in ice water, recrystallise, and let a sharp 114 °C prove it pure.
