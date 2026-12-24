# Practical · KMnO₄ against Mohr's salt

The same purple bottle, a different judge. Oxalic acid said 0.0204 M. If the method is sound, iron(II) must give the same number. This experiment is quicker, needs no heating, and has a simpler ratio.

:::tip You need from earlier
- **Rinsing, reading and [[concordant|concordant-readings]] volumes:** *Standard solutions and the burette*.
- **Permanganate takes 5 electrons in acid:** the oxalic acid practical.
- **$\ce{Fe^2+}$ is $3d^6$, $\ce{Fe^3+}$ is $3d^5$:** iron(II) gives up one electron readily (Ch 4).
- **[[Double salt|double-salt]] and complex:** a double salt breaks into simple ions in water (Ch 5).
:::

## Why Mohr's salt and not plain ferrous sulphate?

**Aim.** To find the [[molarity]] and strength of a given potassium permanganate solution by [[titrating|titration]] it against a standard solution of ferrous ammonium sulphate.

Iron(II) is the reducing agent here. The obvious source, green vitriol $\ce{FeSO4.7H2O}$, is a poor one to weigh: its crystals lose water and turn brown as air oxidises them to iron(III). **[[Mohr's salt|mohrs-salt]]**, $\ce{FeSO4.(NH4)2SO4.6H2O}$, keeps its iron as iron(II) for much longer, so it can serve as a [[primary standard|primary-standard]].

It is also heavy. One mole is 392 g, and only 56 g of that is iron.

```ng-figure
id: mohr-mass-bar
title: What is in 392 g of Mohr's salt
svg:
<svg viewBox="0 0 340 130" role="img" aria-label="Mass of one mole of Mohrs salt: iron 56, sulphate 192, ammonium 36, water 108, total 392 grams" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="12.0" y="44" width="45.1" height="40" fill="#E0B400" fill-opacity="0.75"/><text x="34.6" y="36" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">Fe</text><text x="34.6" y="69" text-anchor="middle" fill="currentColor" stroke="none">56</text><rect x="57.1" y="44" width="154.8" height="40" fill="currentColor" fill-opacity="0.1"/><text x="134.5" y="36" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">2 SO₄</text><text x="134.5" y="69" text-anchor="middle" fill="currentColor" stroke="none">192</text><rect x="211.9" y="44" width="29.0" height="40" fill="currentColor" fill-opacity="0.28"/><text x="226.4" y="36" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">2 NH₄</text><text x="226.4" y="69" text-anchor="middle" fill="currentColor" stroke="none">36</text><rect x="240.9" y="44" width="87.1" height="40" fill="currentColor" fill-opacity="0.04"/><text x="284.5" y="36" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">6 H₂O</text><text x="284.5" y="69" text-anchor="middle" fill="currentColor" stroke="none">108</text><path stroke-width="1.2" d="M12,96L12,102L328,102L328,96"/><text x="170" y="120" text-anchor="middle" fill="currentColor" stroke="none">392 g holds 1 mol of iron</text></svg>
caption: One mole of the salt gives one mole of Fe²⁺; the rest only comes along.
part: 35, 92 | Iron, 56 g | One mole of Fe²⁺: the only part that reacts.
part: 270, 92 | Water, 108 g | Six molecules of water of crystallisation.
```

Heavy is good: for the same number of moles you weigh more grams, and a slip of a few milligrams matters less.

:::formula Mass of Mohr's salt
$$m=\frac{M\times V\times392}{1000}$$

$V$ in mL. For 100 mL of 0.1 M: 3.92 g. For 250 mL of 0.05 M: 4.90 g.
:::

```ng-numerical
id: mohr-mass
title: Mass of Mohr's salt to weigh
question: What mass of Mohr's salt (392 g mol⁻¹) makes {{V}} mL of {{c}} M solution?
var: c | 0.04 | 0.1 | 0.01
var: V | 100 | 250 | 50
answer: c*V*392/1000
unit: g
dp: 2
tol: 1
step: Moles $=\dfrac{ {{c}}\times{{V}} }{1000}={{c*V/1000:4}}$ mol
step: Mass $={{c*V/1000:4}}\times392=$ **{{c*V*392/1000:2}} g**
```

**In one breath:** Mohr's salt holds its iron as Fe²⁺ in air, is pure and heavy, and gives one Fe²⁺ per 392 g; plain ferrous sulphate turns to iron(III).

## Acid first, then water

Dissolve Mohr's salt in plain water and it may turn cloudy. Iron(II) ions react with water, a [[hydrolysis]]:

$$\begin{aligned}&\ce{Fe^2+ + 2H2O}\\&\quad\ce{<=> Fe(OH)2 + 2H+}\end{aligned}$$

Extra $\ce{H+}$ pushes this back to the left. So a little dilute sulphuric acid goes into the measuring flask **with the salt**, before most of the water. Acid also slows the oxidation of $\ce{Fe^2+}$ by air.

Make the solution fresh on the day. An old one has lost some iron(II) and will need less permanganate.

```ng-explain
id: mohr-why-acid
prompt: In three lines, explain why dilute sulphuric acid is added while preparing Mohr's salt solution.
lines: 3
answer: Iron(II) ions are hydrolysed by water and give a cloudy hydroxide. The extra hydrogen ions from the acid push this equilibrium back and keep the solution clear. The acid also slows the oxidation of iron(II) by air.
```

**In one breath:** A little dilute H₂SO₄ goes in with the salt to stop hydrolysis; use the solution fresh.

## One permanganate, five irons

$$\begin{aligned}&\ce{MnO4- + 8H+ + 5e-}\\&\quad\ce{-> Mn^2+ + 4H2O}\end{aligned}$$

$$\ce{Fe^2+ -> Fe^3+ + e-}$$

Each iron gives only **one** electron, so one permanganate needs **five** irons.

```ng-figure
id: iron-ledger
title: Five electrons, given and taken
svg:
<svg viewBox="0 0 340 188" role="img" aria-label="Five iron(II) ions give one electron each to one permanganate ion" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="170" y="16" text-anchor="middle" fill="currentColor" stroke="none">each iron(II) gives 1 electron</text><circle cx="40" cy="44" r="19"/><text x="40" y="48.5" text-anchor="middle" fill="currentColor" stroke="none">Fe²⁺</text><path stroke-width="1" stroke-opacity="0.6" d="M40,78L118,110"/><circle cx="40" cy="74" r="4" fill="#E0B400" stroke="none"/><circle cx="118" cy="116" r="5" stroke-width="1.2"/><circle cx="118" cy="116" r="4" fill="#E0B400" stroke="none"/><circle cx="105" cy="44" r="19"/><text x="105" y="48.5" text-anchor="middle" fill="currentColor" stroke="none">Fe²⁺</text><path stroke-width="1" stroke-opacity="0.6" d="M105,78L144,110"/><circle cx="105" cy="74" r="4" fill="#E0B400" stroke="none"/><circle cx="144" cy="116" r="5" stroke-width="1.2"/><circle cx="144" cy="116" r="4" fill="#E0B400" stroke="none"/><circle cx="170" cy="44" r="19"/><text x="170" y="48.5" text-anchor="middle" fill="currentColor" stroke="none">Fe²⁺</text><path stroke-width="1" stroke-opacity="0.6" d="M170,78L170,110"/><circle cx="170" cy="74" r="4" fill="#E0B400" stroke="none"/><circle cx="170" cy="116" r="5" stroke-width="1.2"/><circle cx="170" cy="116" r="4" fill="#E0B400" stroke="none"/><circle cx="235" cy="44" r="19"/><text x="235" y="48.5" text-anchor="middle" fill="currentColor" stroke="none">Fe²⁺</text><path stroke-width="1" stroke-opacity="0.6" d="M235,78L196,110"/><circle cx="235" cy="74" r="4" fill="#E0B400" stroke="none"/><circle cx="196" cy="116" r="5" stroke-width="1.2"/><circle cx="196" cy="116" r="4" fill="#E0B400" stroke="none"/><circle cx="300" cy="44" r="19"/><text x="300" y="48.5" text-anchor="middle" fill="currentColor" stroke="none">Fe²⁺</text><path stroke-width="1" stroke-opacity="0.6" d="M300,78L222,110"/><circle cx="300" cy="74" r="4" fill="#E0B400" stroke="none"/><circle cx="222" cy="116" r="5" stroke-width="1.2"/><circle cx="222" cy="116" r="4" fill="#E0B400" stroke="none"/><rect class="u" stroke-width="2.2" x="95" y="105" width="150" height="54" rx="8"/><text x="170" y="147" text-anchor="middle" fill="currentColor" stroke="none">MnO₄⁻</text><text x="170" y="179" text-anchor="middle" fill="currentColor" stroke="none">one permanganate takes 5</text></svg>
caption: Five Fe²⁺ give one electron each; one MnO₄⁻ takes all five.
part: 72, 74 | Electrons given | 5 × 1 = 5
part: 216, 143 | Electrons taken | 1 × 5 = 5
```

$$\begin{aligned}&\ce{MnO4- + 5Fe^2+ + 8H+}\\&\quad\ce{-> Mn^2+ + 5Fe^3+ + 4H2O}\end{aligned}$$

:::formula Mohr's salt against permanganate
$$\begin{aligned}1\times M_1V_1&=5M_2V_2\\[4pt]M_2&=\frac{M_1V_1}{5V_2}\end{aligned}$$

1 = Mohr's salt, 2 = permanganate.
:::

```ng-derive
id: derive-iron-relation
title: From the half-reactions to the formula
prompt: Write the half-reactions for permanganate and Mohr's salt in acid, add them, and obtain $M_2$.
time: 5
check: $\ce{MnO4- + 8H+ + 5e- -> Mn^2+ + 4H2O}$ | 1
check: $\ce{Fe^2+ -> Fe^3+ + e-}$, multiplied by 5 | 1
check: Sum: $\ce{MnO4- + 5Fe^2+ + 8H+}$ $\ce{-> Mn^2+ + 5Fe^3+ + 4H2O}$ | 1
check: $M_1V_1=5M_2V_2$, so $M_2=\dfrac{M_1V_1}{5V_2}$ | 1
```

```ng-mnemonic
id: mohr-one-five
title: The Mohr's salt ratio
trick: **One hand, five fingers**: one permanganate, five irons
meaning: 1 mol $\ce{MnO4-}$ oxidises 5 mol $\ce{Fe^2+}$, so $M_1V_1=5M_2V_2$.
prompt: How many moles of iron(II) does one mole of permanganate oxidise in acid?
```

```ng-fill
id: mohr-electron-count
title: Moles, without a calculator
cols: Permanganate used | Iron(II) oxidised
row: 1 mol | [[5 mol]]
row: 0.2 mmol | [[1 mmol]]
row: 10 mL of 0.02 M | [[1 mmol]]
row: 10 mL of 0.02 M, as grams of iron | [[0.056 g]]
```

**In one breath:** Fe²⁺ gives 1 electron, MnO₄⁻ takes 5, so M₁V₁ = 5M₂V₂.

## Doing it, without heat

```ng-steps
id: mohr-procedure
title: Permanganate against Mohr's salt
step: **Prepare** 100 mL of 0.1 M Mohr's salt: weigh 3.92 g into the measuring flask, add about 5 mL of dilute $\ce{H2SO4}$ and some water, swirl until clear, make up to the mark, mix.
step: **Fill** the rinsed burette with permanganate. Funnel out, bubble out. Read the upper [[meniscus]].
step: **Pipette** 10 mL of Mohr's salt solution into the conical flask and add about 5 mL of dilute $\ce{H2SO4}$.
step: **Do not heat.** Titrate at room temperature, swirling, drop by drop near the end.
step: **Stop** at the first pale pink that stays. Read, and repeat until three readings are concordant.
```

**Why no heating?** Iron(II) reacts with permanganate at once, even in the cold. Heating would only help air to turn $\ce{Fe^2+}$ into $\ce{Fe^3+}$ before permanganate can reach it. Then $V_2$ is too small and $M_2$ too high.

```ng-video
id: video-iron-permanganate
title: Redox Titration between MnO4- and Fe2+
youtube: https://www.youtube.com/watch?v=ci4cHGLVZQY
channel: Rugby School Chemistry
note: Look only at the flask. Write down what you see at the start, in the middle and at the end point.
```

```ng-fill
id: mohr-predict
title: Predict the titre
cols: What is changed | V₂ compared with a good run
row: Mohr's salt solution is a week old | [[smaller: some Fe²⁺ has become Fe³⁺]]
row: Flask is heated first | [[smaller: air oxidises Fe²⁺]]
row: HCl used in place of H₂SO₄ | [[larger: Cl⁻ is oxidised too]]
row: 10 mL extra water in the flask | [[the same]]
```

**In one breath:** 10 mL Mohr's salt, 5 mL dilute H₂SO₄, room temperature, first lasting pink.

## Readings and calculation

**Sample readings** (made up; 10.0 mL of 0.100 M Mohr's salt each time; 3.92 g in 100 mL; the same permanganate as before)

| Run | Burette, start → end (mL) | V₂ (mL) |
|---|---|---|
| Rough | 0.0 → 10.1 | 10.1 |
| 1 | 0.0 → 9.8 | 9.8 |
| 2 | 9.8 → 19.6 | 9.8 |
| 3 | 19.6 → 29.5 | 9.9 |

:::skeleton Worked calculation (sample readings)
**Given:** $M_1=0.100$ M, $V_1=10.0$ mL, $V_2=9.8$ mL

**Equation:** 1 mol $\ce{KMnO4}$ reacts with 5 mol $\ce{Fe^2+}$, so $M_1V_1=5M_2V_2$

$$\begin{aligned}M_2&=\frac{0.100\times10.0}{5\times9.8}\\[4pt]&=\boxed{0.0204\ \text{mol L}^{-1}}\end{aligned}$$

**Strength**

$$\begin{aligned}&=0.0204\times158\\&=\boxed{3.22\ \text{g L}^{-1}}\end{aligned}$$
:::

**Result.** The permanganate solution is 0.0204 M, or 3.22 g L⁻¹ *(sample readings)*. Two different standards agree, and that is the best evidence that both were made well.

```ng-numerical
id: mohr-find-molarity
title: Your turn: molarity from Mohr's salt
question: {{V1}} mL of {{M1}} M Mohr's salt needed {{V2}} mL of permanganate in cold acid. Find the molarity of the permanganate.
var: M1 | 0.05 | 0.1 | 0.01
var: V1 | 10 | 20 | 10
var: V2 | 8 | 16 | 0.2
answer: M1*V1/(5*V2)
unit: mol L⁻¹
dp: 4
tol: 1
step: $M_1V_1=5M_2V_2$
step: $M_2=\dfrac{ {{M1}}\times{{V1}} }{5\times{{V2}} }=$ **{{M1*V1/(5*V2):4}} mol L⁻¹**
```

The same reaction can measure the iron in anything that dissolves to give $\ce{Fe^2+}$, such as an iron tablet given for anaemia.

```ng-numerical
id: mohr-iron-tablet
title: How much iron is in the tablet?
question: An iron(II) sulphate tablet is crushed and dissolved in dilute sulphuric acid. The whole solution needs {{V}} mL of {{c}} M permanganate. How many milligrams of iron does the tablet hold? (Fe = 56 g mol⁻¹)
var: V | 8 | 20 | 0.5
var: c | 0.01 | 0.02 | 0.005
answer: 5*c*V*56
unit: mg
dp: 1
tol: 1.5
step: Permanganate $={{c}}\times{{V}}={{c*V:3}}$ mmol
step: Iron(II) $=5\times{{c*V:3}}={{5*c*V:3}}$ mmol
step: Mass $={{5*c*V:3}}\times56=$ **{{5*c*V*56:1}} mg**
```

**In one breath:** M₂ = M₁V₁/5V₂; the answer must agree with the oxalic acid result for the same bottle.

## The two titrations side by side

```ng-compare
id: two-titrations
title: Oxalic acid and Mohr's salt
cols: Oxalic acid | Mohr's salt
row: Electrons given | 2 each | 1 each
row: Ratio to MnO₄⁻ | 5 : 2 | 5 : 1
row: Formula | 2M₁V₁ = 5M₂V₂ | M₁V₁ = 5M₂V₂
row: Heating | 50–60 °C | none
row: First drops | slow to fade | fade at once
row: Making it | in water | acid first
row: Molar mass | 126 | 392
```

```ng-fill
id: which-titration
title: Which one is it?
cols: Clue | Oxalic acid or Mohr's salt?
row: Bubbles of a colourless gas may appear | [[oxalic acid: CO₂]]
row: The solution must be freshly made | [[Mohr's salt]]
row: A thermometer is on the bench | [[oxalic acid]]
row: The first drop vanishes instantly in the cold | [[Mohr's salt]]
```

**In one breath:** Oxalic acid: 2 and 5, warm, slow start. Mohr's salt: 1 and 5, cold, fast, acid in the solution.

## On the day

You may be given either titration. A calm order of work:

1. Write aim, balanced equation and formula first; they are ready in your head.
2. Do the mass calculation, show it to the examiner if asked, then weigh.
3. Rule the table **before** the first run, and fill it in pen as you read. Never write a reading later from memory.
4. Do the rough run and three careful ones.
5. Calculate to four decimal places, box the answer with its unit, and write the result as a sentence.

:::tip Do not improve your readings
Examiners often know the true molarity. Honest readings with one odd value are better than three neat ones that were never on the burette.
:::

```ng-explain
id: day-blank-page
prompt: On paper, from memory: write the aim, the ionic equation, the formula and an empty observation table for either titration. Here, note in three lines what you forgot.
lines: 3
answer: Check for these: the word standard in the aim, 8H⁺ (iron) or 16H⁺ (oxalate) in the equation, the 2 or the 1 in front of M₁V₁, and columns for volume pipetted, initial reading, final reading and volume used.
```

**In one breath:** Equation, formula and table first; weigh; rough run; three honest readings; boxed answer with a unit.
