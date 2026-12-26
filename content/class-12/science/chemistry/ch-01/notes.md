# Ch 1 · Solutions

Sea water, blood, medicine in a drip, the acid in a car battery: most chemistry happens in solution. Behind its many formulas is one habit. Ask: ***how many particles are there, and what share of them is solvent?*** Turn the count round and it weighs a molecule nobody can see.

*Read beside the book:* [NCERT Chemistry Part I, Unit 1](https://ncert.nic.in/textbook/pdf/lech101.pdf). The line in italics under each heading says where the idea sits in the book.

:::tip You need from earlier
- **Mole concept and molar mass** (Class 11, Some Basic Concepts of Chemistry): $n=m/M$.
- **Vapour pressure and boiling** (Class 9 Science): a liquid boils when its vapour pressure equals the outside pressure.
- **Equilibrium and Le Chatelier's principle** (Class 11, Equilibrium).
- **Hydrogen bonds** (Class 11, Chemical Bonding).
:::

## What a solution is

*NCERT 1.1 · Table 1.1 · Exercises 1.1, 1.2*

A solution is a [[homogeneous mixture|homogeneous-mixture]]: the same composition and the same properties all the way through. We study **binary** solutions, which have two components. The larger one is the **[[solvent]]**, and it decides the physical state. The other is the **[[solute]]**. The solvent gets subscript 1 and the solute subscript 2, so $n_1$ is moles of solvent and $M_2$ is the molar mass of the solute.

Either component can be a solid, a liquid or a gas, so nine types are possible. Palladium metal soaks up hydrogen like a sponge: gas in solid. An [[amalgam]] is liquid mercury in a solid metal; most [[alloys|alloy]] are solid in solid.

```ng-fill
id: solution-types
title: Which is the solute, which the solvent?
cols: Solution | Solute in solvent
row: Air (oxygen in nitrogen) | [[gas in gas]]
row: Soda water | [[gas in liquid]]
row: Brass (zinc in copper) | [[solid in solid]]
row: Sodium amalgam (mercury in sodium) | [[liquid in solid]]
row: Hydrogen in palladium | [[gas in solid]]
row: Ethanol in water | [[liquid in liquid]]
row: Camphor vapour in nitrogen | [[solid in gas]]
row: Saline drip (salt in water) | [[solid in liquid]]
```

**In one breath:** A solution is a uniform mixture; the solvent (1) is the major component and sets the state, the solute (2) is the minor one.

## Saying how much is dissolved

*NCERT 1.2 (i) to (v) · Example 1.1 · Intext 1.1, 1.2 · Exercises 1.3, 1.28*

"Strong" and "weak" are no use in a calculation. Each exact measure suits one job.

- **Mass percent (w/w):** grams of solute in 100 g of solution. A 10% glucose solution is 10 g glucose and 90 g water.
- **Volume percent (v/v):** mL of solute in 100 mL of solution, for a liquid in a liquid.
- **Mass by volume percent (w/V):** grams of solute in 100 mL of solution. This is the one on medicine labels.
- **[[Parts per million|parts-per-million]] (ppm):** grams in a million grams of solution, for traces.
- **Mole fraction:** moles of one component divided by total moles. It counts molecules, so vapour pressure depends on it.

:::formula Mole fraction
$x_2=\dfrac{n_2}{n_1+n_2}$ , with $x_1+x_2=1$
:::

In a percentage question, start with 100 g of solution.

<aside class="side-note"><b>Side note:</b> Traces matter. About 1 ppm of fluoride in drinking water protects teeth from decay; 1.5 ppm can leave them mottled; much more is poisonous.</aside>

```ng-fill
id: read-the-label
title: Read the label
cols: On the label | So it holds
row: 500 mL of 5% (w/V) glucose drip | [[25 g glucose]]
row: 250 g of 10% (w/w) sugar syrup | [[25 g sugar]]
row: 200 mL of 30% (v/v) alcohol | [[60 mL alcohol]]
row: 1000 kg of water with 2 ppm chlorine | [[2 g chlorine]]
```

**In one breath:** Percentages and ppm share out mass or volume; mole fraction shares out molecules, and the fractions add up to 1.

## Molarity and molality

*NCERT 1.2 (vi), (vii) · Examples 1.2, 1.3 · Intext 1.3, 1.4 · Exercises 1.29, 1.30*

**[[Molarity|molarity]]** ($M$) is moles of solute per litre of *solution*. **[[Molality|molality]]** ($m$) is moles of solute per kilogram of *solvent*.

:::formula Molarity and molality
$M=\dfrac{n_2}{V_\text{solution in L}}$ (mol L$^{-1}$)

$m=\dfrac{n_2}{W_\text{solvent in kg}}=\dfrac{1000\,w_2}{M_2\,w_1}$ (mol kg$^{-1}$), with $w_1$, $w_2$ in grams
:::

Why keep both? A liquid expands on heating, so its molarity changes. Mass does not. Molality, [[mole fraction|mole-fraction]], mass percent and ppm stay the same at every temperature. So the formulas for boiling and freezing use molality.

:::tip Molality denominator
Molality divides by the mass of the **solvent**, not the solution. In 100 g of a 10% solution the solvent is 90 g.
:::

```ng-numerical
id: molality-glucose
title: Molality with fresh numbers
question: {{w}} g of glucose ($M=180$ g mol⁻¹) is dissolved in {{W}} g of water. Find the molality.
var: w | 9 | 45 | 4.5
var: W | 100 | 500 | 50
answer: w*1000/(180*W)
unit: mol kg⁻¹
dp: 3
step: Moles of glucose $=\dfrac{ {{w}} }{180}={{w/180:4}}$ mol
step: $m=\dfrac{\text{moles of solute}\times1000}{\text{mass of solvent in g}}=\dfrac{ {{w/180:4}}\times1000}{ {{W}} }$
step: $m=$ **{{w*1000/(180*W):3}} mol kg⁻¹**
```

```ng-mnemonic
id: momos-molality
title: Which concentration terms ignore temperature?
trick: **Momos** taste the same hot or cold
meaning: **Mo**lality and **mo**le fraction (and mass %) use only masses or moles, so they do not change with temperature.
meaning: Mola**r**ity uses the **volume** of solution, which expands on heating, so it changes.
prompt: Which concentration terms do not depend on temperature?
```

**In one breath:** Molarity is per litre of solution and changes with temperature; molality is per kilogram of solvent and does not.

## From one measure to another

*NCERT Intext 1.3, 1.5 · Exercises 1.4, 1.5, 1.7 to 1.9, 1.26*

A bottle of acid gives a mass percent and a density; a titration needs molarity. **Take exactly one litre**, find its mass, and split it.

```ng-figure
id: one-litre-bottle
title: Open the bottle: what is in one litre?
svg:
<svg viewBox="0 0 344 180" role="img" aria-label="One litre of concentrated hydrochloric acid divided into acid and water" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="30" y="24" width="70" height="130" rx="4"/><rect x="31" y="106.55" width="68" height="47.45" class="uf" fill="currentColor" fill-opacity="0.42" stroke="none"/><rect x="31" y="25" width="68" height="81.55" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><path d="M30,106.5H100"/><text x="65" y="172" text-anchor="middle" fill="currentColor" stroke="none">1 litre</text><text x="65" y="16" text-anchor="middle" fill="currentColor" stroke="none">1180 g</text><path d="M106,66H126" stroke-dasharray="2 3"/><text x="132" y="68.775" text-anchor="start" fill="currentColor" stroke="none">water: 1180 − 431 = 749 g</text><path d="M106,130H126" stroke-dasharray="2 3"/><text x="132" y="126.275" text-anchor="start" fill="currentColor" stroke="none">HCl: 36.5% of 1180</text><text x="132" y="143.275" text-anchor="start" fill="currentColor" stroke="none">= 431 g = 11.8 mol</text></svg>
caption: Per litre of solution: 11.8 mol, so 11.8 M. Per kilogram of water: 11.8 ÷ 0.749 = 15.8 mol, so 15.8 m.
part: 100, 40 | Water | What is left after the acid: 749 g, or 0.749 kg. Molality divides by this.
part: 100, 124 | Acid | 36.5% of the mass. Molarity counts its moles in the whole litre.
```

:::skeleton Worked example: concentrated hydrochloric acid
*The acid is 36.5% HCl by mass, density 1.18 g mL$^{-1}$. Find its molarity and molality.*

Mass of 1 L $=1000\times1.18=1180$ g [½]

HCl in it $=0.365\times1180=430.7$ g $=\dfrac{430.7}{36.5}=11.8$ mol [1]

Molarity $=$ **11.8 mol L$^{-1}$** [½]

Water in it $=1180-430.7=749.3$ g [½]

Molality $=\dfrac{11.8}{0.7493}=$ **15.7 mol kg$^{-1}$** [½]
:::

**Mixing and diluting** need one idea: the solute is not lost. When you [[dilute|dilution]], moles before = moles after, so $M_1V_1=M_2V_2$. When you mix two solutions, add the grams of solute, add the total grams, and divide. Mix 200 g of 10% with 300 g of 35%: $20+105=125$ g of solute in 500 g, which is 25%. (The plain average, 22.5%, is wrong.)

```ng-fill
id: sulphuric-bottle
title: Concentrated sulphuric acid: 98% by mass, 1.84 g mL⁻¹
cols: Step | Answer
row: Mass of one litre | [[1840 g]]
row: $\ce{H2SO4}$ in it (98%) | [[1803 g]]
row: Moles of acid ($M=98$) | [[18.4 mol]]
row: Molarity | [[18.4 mol L⁻¹]]
row: Water in it | [[37 g]]
row: Molality | [[500 mol kg⁻¹]]
```

**In one breath:** Take one litre, find its mass from the density, then split it; on diluting or mixing, the solute stays the same.

## Solids in liquids: like dissolves like

*NCERT 1.3.1 · Exercises 1.10, 1.23 to 1.25, 1.27*

Salt dissolves in water but not in benzene; naphthalene does the opposite. A solute dissolves when the new attractions are about as strong as the old ones: **like dissolves like**. Ions and molecules that form [[hydrogen bonds|hydrogen-bond]] go into water; non-polar molecules into non-polar liquids.

Pentanol has an –OH end that suits water and a carbon chain that does not, so it is only partly soluble.

Keep adding solute and at last no more dissolves. Particles leave the solid and settle back equally fast: a [[dynamic equilibrium|dynamic-equilibrium]]. The solution is **[[saturated|saturated-solution]]**, and its concentration is the **[[solubility]]** at that temperature.

- **Temperature:** by Le Chatelier's principle, if dissolving absorbs heat ($\Delta_\text{sol}H>0$), solubility rises on warming. If it gives out heat, solubility falls.
- **Pressure:** almost no effect, because solids and liquids can hardly be squeezed.

```ng-fill
id: main-attraction
title: Which attraction matters most?
cols: Pair | Main attraction
row: n-hexane and n-octane | [[London (dispersion) forces]]
row: Iodine and carbon tetrachloride | [[London forces]]
row: Sodium chloride and water | [[ion–dipole]]
row: Methanol and water | [[hydrogen bonds]]
row: Propanone and ethanenitrile | [[dipole–dipole]]
```

**In one breath:** A solute dissolves when it attracts the solvent about as strongly as each attracts itself; a saturated solution is an equilibrium that heat can shift but pressure hardly can.

## Gases in liquids: Henry's law

*NCERT 1.3.2 · Figs 1.1, 1.2 · Example 1.4 · Intext 1.6, 1.7 · Exercises 1.12, 1.13*

A gas can be squeezed, so here pressure matters.

```ng-figure
id: henry-piston
title: Press the gas and more of it dissolves
svg:
<svg viewBox="0 0 344 186" role="img" aria-label="A gas over a liquid in a cylinder at pressure p and at twice the pressure" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M30,20V160H130V20"/><rect x="31" y="112" width="98" height="47" class="uf" fill="currentColor" fill-opacity="0.16" stroke="none"/><path d="M30,112H130"/><rect x="32" y="38" width="96" height="9" fill="currentColor" fill-opacity="0.35"/><path d="M80,38V14" stroke-width="3"/><circle cx="44" cy="58" r="4" class="uf" fill="currentColor" stroke="none"/><circle cx="64" cy="84" r="4" class="uf" fill="currentColor" stroke="none"/><circle cx="84" cy="62" r="4" class="uf" fill="currentColor" stroke="none"/><circle cx="106" cy="92" r="4" class="uf" fill="currentColor" stroke="none"/><circle cx="118" cy="66" r="4" class="uf" fill="currentColor" stroke="none"/><circle cx="50" cy="100" r="4" class="uf" fill="currentColor" stroke="none"/><circle cx="74" cy="100" r="4" class="uf" fill="currentColor" stroke="none"/><circle cx="96" cy="78" r="4" class="uf" fill="currentColor" stroke="none"/><circle cx="52" cy="136" r="4.2" fill="#E0B400" stroke="none"/><circle cx="84" cy="128" r="4.2" fill="#E0B400" stroke="none"/><circle cx="110" cy="144" r="4.2" fill="#E0B400" stroke="none"/><text x="80" y="178" text-anchor="middle" fill="currentColor" stroke="none">pressure p</text><path d="M210,20V160H310V20"/><rect x="211" y="112" width="98" height="47" class="uf" fill="currentColor" fill-opacity="0.16" stroke="none"/><path d="M210,112H310"/><rect x="212" y="66" width="96" height="9" fill="currentColor" fill-opacity="0.35"/><path d="M260,66V42" stroke-width="3"/><circle cx="222" cy="88" r="4" class="uf" fill="currentColor" stroke="none"/><circle cx="236" cy="101" r="4" class="uf" fill="currentColor" stroke="none"/><circle cx="248" cy="86" r="4" class="uf" fill="currentColor" stroke="none"/><circle cx="262" cy="100" r="4" class="uf" fill="currentColor" stroke="none"/><circle cx="274" cy="88" r="4" class="uf" fill="currentColor" stroke="none"/><circle cx="288" cy="101" r="4" class="uf" fill="currentColor" stroke="none"/><circle cx="298" cy="88" r="4" class="uf" fill="currentColor" stroke="none"/><circle cx="260" cy="84" r="4" class="uf" fill="currentColor" stroke="none"/><circle cx="224" cy="130" r="4.2" fill="#E0B400" stroke="none"/><circle cx="242" cy="146" r="4.2" fill="#E0B400" stroke="none"/><circle cx="258" cy="128" r="4.2" fill="#E0B400" stroke="none"/><circle cx="272" cy="148" r="4.2" fill="#E0B400" stroke="none"/><circle cx="286" cy="130" r="4.2" fill="#E0B400" stroke="none"/><circle cx="300" cy="146" r="4.2" fill="#E0B400" stroke="none"/><text x="260" y="178" text-anchor="middle" fill="currentColor" stroke="none">pressure 2p</text><path d="M144,90L189.0,90.0" stroke-width="2"/><path d="M196,90L189.0,86.6L189.0,93.4Z" fill="currentColor" stroke="none"/><text x="170" y="80" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">press</text><text x="170" y="132" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">gas in</text><text x="170" y="146" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">solution</text></svg>
caption: Double the pressure and twice as many molecules strike the surface each second. A new balance is reached with twice as many dissolved (gold).
part: 45, 74 | Gas above the liquid | Its molecules keep striking the surface and entering.
part: 117, 124 | Dissolved gas | They also keep leaving. At equilibrium the two rates are equal.
part: 296, 42 | Piston pushed down | Same gas, smaller volume, higher pressure.
```

**[[Henry's law|henrys-law]]:** at a constant temperature, the partial pressure of a gas above a solution is directly proportional to its mole fraction in the solution.

:::formula Henry's law
$p=K_H\,x$

$p$ = partial pressure of the gas, $x$ = its mole fraction in the solution, $K_H$ = Henry's law constant (same unit as $p$). $K_H$ depends on the gas, the solvent and the temperature.
:::

```ng-figure
id: henry-lines
title: Steep line, shy gas
svg:
<svg viewBox="0 0 344 190" role="img" aria-label="Pressure against mole fraction dissolved for helium, nitrogen and oxygen in water at 293 K" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M52,150L311.0,150.0"/><path d="M318,150L311.0,146.6L311.0,153.4Z" fill="currentColor" stroke="none"/><path d="M52,150L52.0,25.0"/><path d="M52,18L48.6,25.0L55.4,25.0Z" fill="currentColor" stroke="none"/><text x="318" y="182" text-anchor="end" fill="currentColor" stroke="none" font-size="12">mole fraction dissolved (× 10⁻⁵)</text><text x="58" y="20" text-anchor="start" fill="currentColor" stroke="none" font-size="12">pressure (bar)</text><path d="M132,150v4"/><text x="128" y="165" text-anchor="end" fill="currentColor" stroke="none" font-size="11">1</text><path d="M212,150v4"/><text x="208" y="165" text-anchor="end" fill="currentColor" stroke="none" font-size="11">2</text><path d="M292,150v4"/><text x="288" y="165" text-anchor="end" fill="currentColor" stroke="none" font-size="11">3</text><path d="M52,40H281.6" stroke-dasharray="3 4" stroke-width="1"/><text x="46" y="44" text-anchor="end" fill="currentColor" stroke="none" font-size="12">1</text><path d="M52,150L107.2,40.0" class="u" stroke-width="2.2"/><text x="107.18383113747672" y="33" text-anchor="middle" fill="currentColor" stroke="none">He</text><path d="M52,150L156.6,40.0" class="u" stroke-width="2.2"/><text x="156.60251046025104" y="33" text-anchor="middle" fill="currentColor" stroke="none">N₂</text><path d="M52,150L281.5,40.0" stroke="#E0B400" stroke-width="3"/><text x="281.4893861158921" y="33" text-anchor="middle" fill="currentColor" stroke="none">O₂</text></svg>
caption: Water at 293 K. The slope of each line is $K_H$. At 1 bar helium, the steepest, has dissolved least.
part: 83, 54 | Helium | $K_H=145$ kbar, the largest here, so the least soluble.
part: 204, 100 | Oxygen | $K_H=34.9$ kbar: about twice as soluble as nitrogen.
```

:::skeleton Worked example: Henry's law
*$K_H$ for oxygen in water at 293 K is 34.86 kbar. How much oxygen dissolves in 1 L of water when its partial pressure is 0.20 bar?*

$x=\dfrac{p}{K_H}=\dfrac{0.20}{34860}=5.74\times10^{-6}$ [1]

1 L of water is $\dfrac{1000}{18}=55.5$ mol, and so little gas dissolves that $x\approx\dfrac{n}{55.5}$ [½]

$n=5.74\times10^{-6}\times55.5=3.19\times10^{-4}$ mol [1]

Mass $=3.19\times10^{-4}\times32=$ **0.010 g (about 10 mg)** [½]
:::

```ng-numerical
id: henry-nitrogen
title: Henry's law with fresh numbers
question: $K_H$ for $\ce{N2}$ in water at 293 K is 76.48 kbar. Air above the water has a partial pressure of $\ce{N2}$ of {{p}} bar. How many millimoles of $\ce{N2}$ dissolve in 1 L of water (55.5 mol)?
var: p | 0.6 | 4.0 | 0.2
let: x = p/76480
answer: x*55.5*1000
unit: mmol
dp: 2
step: $x_{\ce{N2}}=\dfrac{p}{K_H}=\dfrac{ {{p}} }{76480}$ (both in bar)
step: $n_{\ce{N2}}\approx x\times n_{\ce{H2O}}=x\times55.5$ mol (since $n_{\ce{N2}}\ll n_{\ce{H2O}}$)
step: $n=$ **{{x*55.5*1000:2}} mmol**
```

```ng-mnemonic
id: high-kh-hardly
title: What does a big Henry's constant mean?
trick: **High $K_H$, Hardly dissolves**
meaning: $p=K_Hx$, so for the same pressure a larger $K_H$ gives a smaller mole fraction: the gas is less soluble.
prompt: Does a higher $K_H$ mean a gas is more or less soluble?
```

```ng-video
id: watch-henry
title: Henry's Law | Solutions | Chemistry | Khan Academy
youtube: https://www.youtube.com/watch?v=rtIqSFQmkek
channel: Khan Academy India - English
note: Then draw the two pistons from memory and write the law in words and as an equation.
```

**In one breath:** Double the pressure of a gas and twice as much dissolves: p = K<sub>H</sub>x, and a big K<sub>H</sub> means a shy gas.

## Henry's law at work: fizz, divers and warm ponds

*NCERT 1.3.2 · Exercises 1.11, 1.35, 1.39*

**Fizzy drinks** are sealed under high $\ce{CO2}$ pressure. Open the cap and the extra gas leaves.

**Divers.** A diver breathes air at high pressure, so more nitrogen dissolves in the blood. Coming up fast is like opening the bottle: bubbles block small blood vessels, a dangerous condition called **[[the bends|bends]]**. So their tanks hold air diluted with helium (11.7% He, 56.2% $\ce{N2}$, 32.1% $\ce{O2}$).

**High mountains.** Little oxygen in the air means little in the blood. Climbers feel weak and confused: **[[anoxia]]**.

**Warm water.** Dissolving a gas is like condensing it: heat is given out. By Le Chatelier's principle, heating drives the gas out again. $K_H$ of oxygen rises from 34.9 kbar at 293 K to 46.8 kbar at 303 K, so ten degrees of warming costs a pond a quarter of its oxygen.

<aside class="side-note"><b>Side note:</b> Henry's law sets a limit on blood too. Plasma can carry only about 3 mL of oxygen a litre by simply dissolving it, far too little to live on. Haemoglobin carries some 200 mL more.</aside>

```ng-explain
id: why-pond-fish-gasp
prompt: On a hot afternoon fish come to the surface of a pond and gasp. In three lines, explain why, using $K_H$.
lines: 3
answer: Dissolving oxygen gives out heat, so its solubility falls as the water warms. In terms of the law, K_H of oxygen rises with temperature, so x = p/K_H falls while p stays the same. The warm water holds too little oxygen, so the fish come up to the surface layer, where there is most.
```

**In one breath:** Gases dissolve more under pressure and less in warm liquids.

## Two volatile liquids: Raoult's law

*NCERT 1.4.1 · Fig. 1.3 · Exercise 1.16*

Every liquid in a closed container evaporates until its vapour exerts a steady pressure, the [[vapour pressure|vapour-pressure]]. Mix two [[volatile]] liquids, and only a fraction of the surface is liquid 1, so fewer of its molecules escape each second. Its pressure shrinks with its share of the molecules.

**[[Raoult's law|raoults-law]]:** for a solution of volatile liquids, the partial vapour pressure of each component is directly proportional to its mole fraction in the solution.

:::formula Raoult's law
$p_1=x_1\,p_1^\circ$ and $p_2=x_2\,p_2^\circ$

$p_\text{total}=p_1+p_2=p_1^\circ+(p_2^\circ-p_1^\circ)\,x_2$

$p^\circ$ = vapour pressure of the pure liquid at that temperature.
:::

```ng-figure
id: ideal-solution-vp
title: Vapour pressure of an ideal solution
svg:
<svg viewBox="0 0 320 195" role="img" aria-label="Vapour pressure of an ideal solution" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M40,20 V170 H280 V20"/><path d="M40,90L280,170" stroke-width="1"/><path d="M40,170L280,40" stroke-width="1"/><path d="M40,90L280,40" stroke="#E0B400" stroke-width="2.5"/>
<g fill="currentColor" stroke="none"><text x="160" y="188" text-anchor="middle">mole fraction x<tspan dy="3" font-size="8">2</tspan><tspan dy="-3"> →</tspan></text><text x="14" y="95" text-anchor="middle" transform="rotate(-90 14 95)">vapour pressure</text><text x="36" y="93" text-anchor="end">p<tspan dy="3" font-size="8">1</tspan><tspan dy="-3">°</tspan></text><text x="285" y="43">p<tspan dy="3" font-size="8">2</tspan><tspan dy="-3">°</tspan></text><text x="100" y="126">p<tspan dy="3" font-size="8">1</tspan></text><text x="205" y="100">p<tspan dy="3" font-size="8">2</tspan></text><text x="150" y="56" text-anchor="middle">p<tspan dy="3" font-size="8">total</tspan><tspan dy="-3"> = p</tspan><tspan dy="3" font-size="8">1</tspan><tspan dy="-3"> + p</tspan><tspan dy="3" font-size="8">2</tspan></text></g>
</svg>
caption: Ideal solution: every line is straight (Raoult’s law).
part: 56, 95 | $p_1^\circ$ | Pure component 1 (at $x_2=0$).
part: 262, 44 | $p_2^\circ$ | Pure component 2 (at $x_2=1$).
part: 100, 110 | $p_1=x_1p_1^\circ$ | Falls in a straight line as component 1 is diluted.
part: 205, 81 | $p_2=x_2p_2^\circ$ | Rises in a straight line.
part: 160, 65 | $p_\text{total}$ | Sum of the two: also a straight line for an ideal solution.
```

```ng-graph
id: raoult-graph
title: Raoult's law: drag the pure vapour pressures
x: x₂ (mole fraction of 2) | 0 | 1
y: p (mm Hg) | 0 | 800
curve: p₁ | a*(1-x)
curve: p₂ | b*x
curve: p total | a*(1-x) + b*x
slider: a | $p_1^\circ$ (mm Hg) | 50 | 750 | 10 | 300
slider: b | $p_2^\circ$ (mm Hg) | 50 | 750 | 10 | 650
preset: Equal liquids | a=400, b=400
preset: Very different | a=100, b=700
note: Every line is straight for an ideal solution. The total always lies between $p_1^\circ$ and $p_2^\circ$.
```

```ng-video
id: watch-raoult
title: Raoult's Law | Solutions | Chemistry | Khan Academy
youtube: https://www.youtube.com/watch?v=9iHiPaiPwmY
channel: Khan Academy India - English
note: Then draw the vapour-pressure–composition diagram for two volatile liquids from memory: both partial-pressure lines and the total line, with $p_1^\circ$ and $p_2^\circ$ marked.
```

```ng-numerical
id: raoult-total
title: Total vapour pressure with fresh numbers
question: Two liquids form an ideal solution. $p_1^\circ={{a}}$ mm Hg and $p_2^\circ={{b}}$ mm Hg. Find the total vapour pressure when $x_1={{x}}$.
var: a | 100 | 400 | 20
var: b | 450 | 750 | 20
var: x | 0.2 | 0.8 | 0.1
answer: x*a + (1-x)*b
unit: mm Hg
dp: 1
step: $p_1=x_1p_1^\circ={{x}}\times{{a}}={{x*a:1}}$ mm Hg
step: $p_2=x_2p_2^\circ={{1-x:1}}\times{{b}}={{(1-x)*b:1}}$ mm Hg
step: $p_\text{total}=p_1+p_2=$ **{{x*a+(1-x)*b:1}} mm Hg**
```

**In one breath:** Each volatile liquid contributes pressure in proportion to its mole fraction, and the total is a straight line between the two pure values.

## The vapour is richer in the volatile liquid

*NCERT 1.4.1 · Example 1.5 · Intext 1.8 · Exercises 1.36, 1.38*

By Dalton's law, a component's share of the pressure is its share of the vapour molecules:

$$y_1=\dfrac{p_1}{p_\text{total}}$$

```ng-figure
id: vapour-richer
title: The vapour is not a copy of the liquid
svg:
<svg viewBox="0 0 344 170" role="img" aria-label="A closed jar with liquid and vapour; the volatile component is a larger share of the vapour" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M30,20V160H150V20"/><path d="M30,14H150" stroke-width="4"/><rect x="31" y="90" width="118" height="69" class="uf" fill="currentColor" fill-opacity="0.13" stroke="none"/><path d="M30,90H150"/><circle cx="46" cy="34" r="4.4" stroke-width="1.5"/><circle cx="66" cy="58" r="5" fill="#E0B400" stroke="none"/><circle cx="88" cy="36" r="4.4" stroke-width="1.5"/><circle cx="108" cy="66" r="5" fill="#E0B400" stroke="none"/><circle cx="128" cy="40" r="4.4" stroke-width="1.5"/><circle cx="50" cy="74" r="5" fill="#E0B400" stroke="none"/><circle cx="76" cy="78" r="4.4" stroke-width="1.5"/><circle cx="132" cy="72" r="4.4" stroke-width="1.5"/><circle cx="106" cy="32" r="5" fill="#E0B400" stroke="none"/><circle cx="90" cy="56" r="4.4" stroke-width="1.5"/><circle cx="42" cy="104" r="4.4" stroke-width="1.5"/><circle cx="64" cy="104" r="5" fill="#E0B400" stroke="none"/><circle cx="86" cy="104" r="4.4" stroke-width="1.5"/><circle cx="108" cy="104" r="4.4" stroke-width="1.5"/><circle cx="130" cy="104" r="4.4" stroke-width="1.5"/><circle cx="42" cy="120" r="4.4" stroke-width="1.5"/><circle cx="64" cy="120" r="4.4" stroke-width="1.5"/><circle cx="86" cy="120" r="4.4" stroke-width="1.5"/><circle cx="108" cy="120" r="5" fill="#E0B400" stroke="none"/><circle cx="130" cy="120" r="4.4" stroke-width="1.5"/><circle cx="42" cy="136" r="4.4" stroke-width="1.5"/><circle cx="64" cy="136" r="4.4" stroke-width="1.5"/><circle cx="86" cy="136" r="5" fill="#E0B400" stroke="none"/><circle cx="108" cy="136" r="4.4" stroke-width="1.5"/><circle cx="130" cy="136" r="4.4" stroke-width="1.5"/><circle cx="42" cy="152" r="5" fill="#E0B400" stroke="none"/><circle cx="64" cy="152" r="4.4" stroke-width="1.5"/><circle cx="86" cy="152" r="4.4" stroke-width="1.5"/><circle cx="108" cy="152" r="4.4" stroke-width="1.5"/><circle cx="130" cy="152" r="5" fill="#E0B400" stroke="none"/><path d="M156,54H176" stroke-dasharray="2 3"/><text x="182" y="50" text-anchor="start" fill="currentColor" stroke="none">vapour: 4 of 10 are A</text><text x="182" y="67" text-anchor="start" fill="currentColor" stroke="none">y<tspan font-size="10" dy="3">A</tspan><tspan dy="-3">&#8203;</tspan> = 0.40</text><path d="M156,125H176" stroke-dasharray="2 3"/><text x="182" y="121" text-anchor="start" fill="currentColor" stroke="none">liquid: 5 of 20 are A</text><text x="182" y="138" text-anchor="start" fill="currentColor" stroke="none">x<tspan font-size="10" dy="3">A</tspan><tspan dy="-3">&#8203;</tspan> = 0.25</text></svg>
caption: A (gold) is twice as volatile as B. It is a quarter of the liquid but two fifths of the vapour.
part: 150, 54 | Vapour | Richer in the more volatile A.
part: 150, 125 | Liquid | Counted molecule by molecule, this is the mole fraction $x$.
```

This one fact runs every distillery. Boil, condense the richer vapour, boil again: that is [[fractional distillation|fractional-distillation]].

:::tip x is for liquid, y is for vapour
If masses are given, turn them into moles first. Raoult's law works on moles, never on grams.
:::

```ng-numerical
id: vapour-share
title: What is in the vapour?
question: Pure liquids A and B have vapour pressures {{a}} mm Hg and {{b}} mm Hg. In an ideal solution $x_A={{x}}$. Find the mole fraction of A in the vapour.
var: a | 400 | 800 | 50
var: b | 100 | 300 | 50
var: x | 0.2 | 0.8 | 0.1
let: pa = x*a
let: pb = (1-x)*b
answer: pa/(pa+pb)
dp: 3
step: $p_A={{x}}\times{{a}}={{pa:0}}$ mm Hg and $p_B={{1-x:1}}\times{{b}}={{pb:0}}$ mm Hg
step: $p_\text{total}={{pa+pb:0}}$ mm Hg
step: $y_A=\dfrac{ {{pa:0}} }{ {{pa+pb:0}} }=$ **{{pa/(pa+pb):3}}** (more than $x_A={{x}}$, because A is more volatile)
```

**In one breath:** The vapour always holds a larger share of the more volatile liquid; its composition is y = partial pressure ÷ total pressure.

## A solute that cannot evaporate

*NCERT 1.4.2, 1.4.3 · Figs 1.4, 1.5*

Put $p=x\,p^\circ$ beside $p=K_H\,x$. Both say pressure is proportional to mole fraction; only the constant differs. So Raoult's law is a special case of Henry's law in which $K_H$ equals $p^\circ$.

Now dissolve sugar, salt or urea. These are non-volatile: all the vapour comes from the solvent, so $p=x_1p_1^\circ$. Since $x_1$ is less than 1, the solution always has a lower vapour pressure than the pure solvent.

```ng-figure
id: solute-on-surface
title: Solute in the front row
svg:
<svg viewBox="0 0 344 176" role="img" aria-label="The surface of a pure solvent and of a solution whose solute particles take up part of the surface" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M24,50V150H152V50"/><rect x="25" y="86" width="126" height="63" class="uf" fill="currentColor" fill-opacity="0.1" stroke="none"/><circle cx="34" cy="94" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="49.4" cy="94" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="64.8" cy="94" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="80.2" cy="94" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="95.6" cy="94" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="111" cy="94" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="126.4" cy="94" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="141.8" cy="94" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="34" cy="109.5" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="49.4" cy="109.5" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="64.8" cy="109.5" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="80.2" cy="109.5" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="95.6" cy="109.5" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="111" cy="109.5" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="126.4" cy="109.5" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="141.8" cy="109.5" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="34" cy="125" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="49.4" cy="125" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="64.8" cy="125" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="80.2" cy="125" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="95.6" cy="125" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="111" cy="125" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="126.4" cy="125" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="141.8" cy="125" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="34" cy="140.5" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="49.4" cy="140.5" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="64.8" cy="140.5" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="80.2" cy="140.5" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="95.6" cy="140.5" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="111" cy="140.5" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="126.4" cy="140.5" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="141.8" cy="140.5" r="5" class="uf" fill="currentColor" stroke="none"/><path d="M34,84L34.0,67.0" stroke-width="1.2"/><path d="M34,62L31.6,67.0L36.4,67.0Z" fill="currentColor" stroke="none"/><path d="M49.4,84L49.4,67.0" stroke-width="1.2"/><path d="M49.4,62L47.0,67.0L51.8,67.0Z" fill="currentColor" stroke="none"/><path d="M64.8,84L64.8,67.0" stroke-width="1.2"/><path d="M64.8,62L62.4,67.0L67.2,67.0Z" fill="currentColor" stroke="none"/><path d="M80.2,84L80.2,67.0" stroke-width="1.2"/><path d="M80.2,62L77.8,67.0L82.6,67.0Z" fill="currentColor" stroke="none"/><path d="M95.6,84L95.6,67.0" stroke-width="1.2"/><path d="M95.6,62L93.2,67.0L98.0,67.0Z" fill="currentColor" stroke="none"/><path d="M111,84L111.0,67.0" stroke-width="1.2"/><path d="M111,62L108.6,67.0L113.4,67.0Z" fill="currentColor" stroke="none"/><path d="M126.4,84L126.4,67.0" stroke-width="1.2"/><path d="M126.4,62L124.0,67.0L128.8,67.0Z" fill="currentColor" stroke="none"/><path d="M141.8,84L141.8,67.0" stroke-width="1.2"/><path d="M141.8,62L139.4,67.0L144.2,67.0Z" fill="currentColor" stroke="none"/><path d="M192,50V150H320V50"/><rect x="193" y="86" width="126" height="63" class="uf" fill="currentColor" fill-opacity="0.1" stroke="none"/><circle cx="202" cy="94" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="217.4" cy="94" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="232.8" cy="94" r="6" fill="#E0B400" stroke="none"/><circle cx="248.2" cy="94" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="263.6" cy="94" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="279" cy="94" r="6" fill="#E0B400" stroke="none"/><circle cx="294.4" cy="94" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="309.8" cy="94" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="202" cy="109.5" r="6" fill="#E0B400" stroke="none"/><circle cx="217.4" cy="109.5" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="232.8" cy="109.5" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="248.2" cy="109.5" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="263.6" cy="109.5" r="6" fill="#E0B400" stroke="none"/><circle cx="279" cy="109.5" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="294.4" cy="109.5" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="309.8" cy="109.5" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="202" cy="125" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="217.4" cy="125" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="232.8" cy="125" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="248.2" cy="125" r="6" fill="#E0B400" stroke="none"/><circle cx="263.6" cy="125" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="279" cy="125" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="294.4" cy="125" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="309.8" cy="125" r="6" fill="#E0B400" stroke="none"/><circle cx="202" cy="140.5" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="217.4" cy="140.5" r="6" fill="#E0B400" stroke="none"/><circle cx="232.8" cy="140.5" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="248.2" cy="140.5" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="263.6" cy="140.5" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="279" cy="140.5" r="5" class="uf" fill="currentColor" stroke="none"/><circle cx="294.4" cy="140.5" r="6" fill="#E0B400" stroke="none"/><circle cx="309.8" cy="140.5" r="5" class="uf" fill="currentColor" stroke="none"/><path d="M202,84L202.0,67.0" stroke-width="1.2"/><path d="M202,62L199.6,67.0L204.4,67.0Z" fill="currentColor" stroke="none"/><path d="M217.4,84L217.4,67.0" stroke-width="1.2"/><path d="M217.4,62L215.0,67.0L219.8,67.0Z" fill="currentColor" stroke="none"/><path d="M248.2,84L248.2,67.0" stroke-width="1.2"/><path d="M248.2,62L245.8,67.0L250.6,67.0Z" fill="currentColor" stroke="none"/><path d="M263.6,84L263.6,67.0" stroke-width="1.2"/><path d="M263.6,62L261.2,67.0L266.0,67.0Z" fill="currentColor" stroke="none"/><path d="M294.4,84L294.4,67.0" stroke-width="1.2"/><path d="M294.4,62L292.0,67.0L296.8,67.0Z" fill="currentColor" stroke="none"/><path d="M309.8,84L309.8,67.0" stroke-width="1.2"/><path d="M309.8,62L307.4,67.0L312.2,67.0Z" fill="currentColor" stroke="none"/><text x="88" y="168" text-anchor="middle" fill="currentColor" stroke="none">pure solvent</text><text x="256" y="168" text-anchor="middle" fill="currentColor" stroke="none">solution</text><text x="88" y="38" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">8 places to escape from</text><text x="256" y="38" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">only 6 places left</text></svg>
caption: Solute particles (gold) cannot evaporate, yet they fill a share of the surface. Fewer solvent molecules escape each second, so the vapour pressure falls.
part: 168, 118 | Pure solvent | The whole surface belongs to the solvent.
part: 330, 118 | Solution | One place in four is taken by solute, so the vapour pressure is three quarters of the pure value.
```

The argument never mentions the *kind* of solute. A mole of sugar and a mole of urea lower the vapour pressure almost equally. The second half of the chapter grows from this.

```ng-explain
id: why-solute-lowers-vp
prompt: In three lines, explain why dissolving a non-volatile solute lowers the vapour pressure of a solvent.
lines: 3
```

**In one breath:** A non-volatile solute takes up part of the surface but gives no vapour, so p = x₁p₁°, always below the pure value.

## Ideal solutions: every neighbour feels the same

*NCERT 1.5.1*

A solution that obeys Raoult's law at every composition is **[[ideal|ideal-solution]]**. This happens when the A–B attraction is about equal to A–A and B–B. A molecule cannot tell who its neighbours are. So:

- no heat is absorbed or given out on mixing: $\Delta_\text{mix}H=0$
- the volumes simply add up: $\Delta_\text{mix}V=0$

Very similar liquids come close: n-hexane and n-heptane, bromoethane and chloroethane, benzene and toluene.

```ng-fill
id: ideal-predictions
title: Predict it: 50 mL benzene + 50 mL toluene
cols: Question | Answer
row: Final volume | [[100 mL]]
row: Does the flask warm or cool? | [[neither]]
row: Graph of total pressure against x | [[a straight line]]
row: Why? | [[A–B forces equal A–A and B–B]]
```

**In one breath:** Ideal means A–B forces equal A–A and B–B: Raoult's law holds, no heat changes hands and the volumes add up.

## Positive and negative deviation

*NCERT 1.5.2 · Fig. 1.6 · Exercises 1.14, 1.37*

Ask of each pair: *do the molecules like each other more or less than before?*

**Positive deviation: they like each other less.** A–B attractions are weaker, molecules escape more easily, and the pressure is above Raoult's law. In ethanol, for example, acetone molecules get in between and break some hydrogen bonds. Carbon disulphide with acetone deviates the same way. Heat is absorbed ($\Delta_\text{mix}H>0$) and the volume grows ($\Delta_\text{mix}V>0$).

**Negative deviation: they like each other more.** A–B attractions are stronger, molecules are held back, and the pressure is below it. Heat is given out ($\Delta_\text{mix}H<0$) and the volume shrinks ($\Delta_\text{mix}V<0$). Chloroform and acetone form a new bond:

```ng-figure
id: chloroform-acetone
title: A bond that neither liquid had
svg:
<svg viewBox="0 0 320 156" role="img" aria-label="Hydrogen bond between the hydrogen of chloroform and the oxygen of acetone" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><text x="40" y="76" text-anchor="middle" fill="currentColor" stroke="none">Cl</text><text x="74" y="34" text-anchor="middle" fill="currentColor" stroke="none">Cl</text><text x="74" y="120" text-anchor="middle" fill="currentColor" stroke="none">Cl</text><text x="78" y="76" text-anchor="middle" fill="currentColor" stroke="none">C</text><path d="M49,71H69"/><path d="M75,40L77,62"/><path d="M75,106L77,82"/><path d="M88,71H112"/><text x="120" y="76" text-anchor="middle" fill="currentColor" stroke="none">H</text><path d="M130,71H168" stroke="#E0B400" stroke-width="3" stroke-dasharray="4 5"/><text x="178" y="76" text-anchor="middle" fill="currentColor" stroke="none">O</text><path d="M188,68H212"/><path d="M188,74H212"/><text x="222" y="76" text-anchor="middle" fill="currentColor" stroke="none">C</text><path d="M231,64L252,44"/><path d="M231,78L252,98"/><text x="256" y="40" text-anchor="start" fill="currentColor" stroke="none">CH₃</text><text x="256" y="110" text-anchor="start" fill="currentColor" stroke="none">CH₃</text><text x="149" y="50" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">hydrogen bond</text><text x="76" y="146" text-anchor="middle" fill="currentColor" stroke="none">chloroform</text><text x="224" y="146" text-anchor="middle" fill="currentColor" stroke="none">acetone</text></svg>
caption: Three chlorines pull electrons away and leave the H of chloroform slightly positive. The oxygen of acetone attracts it.
part: 149, 90 | Hydrogen bond | Forms only after mixing. It holds both molecules back, so fewer escape.
part: 120, 96 | Hydrogen | Short of electrons, because of the three Cl atoms.
part: 178, 96 | Oxygen | Has lone pairs to share.
```

In phenol with aniline, the O–H of phenol bonds to the lone pair on nitrogen.

```ng-figure
id: deviation-curves
title: Positive and negative deviation
svg:
<svg viewBox="0 0 345 188" role="img" aria-label="Positive and negative deviation from Raoult’s law" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M38,30 V165 H158 V30"/><path d="M38,100L158,165" stroke-dasharray="4 3" stroke-width="1"/><path d="M38,165L158,60" stroke-dasharray="4 3" stroke-width="1"/><path d="M38,100L158,60" stroke-dasharray="4 3" stroke-width="1"/><path d="M38,100 Q108,115 158,165" stroke-width="1"/><path d="M38,165 Q88,92 158,60" stroke-width="1"/><path d="M38,100 Q98,18 158,60" stroke="#E0B400" stroke-width="2.5"/><path d="M200,30 V165 H320 V30"/><path d="M200,100L320,165" stroke-dasharray="4 3" stroke-width="1"/><path d="M200,165L320,60" stroke-dasharray="4 3" stroke-width="1"/><path d="M200,100L320,60" stroke-dasharray="4 3" stroke-width="1"/><path d="M200,100 Q250,152 320,165" stroke-width="1"/><path d="M200,165 Q272,152 320,60" stroke-width="1"/><path d="M200,100 Q260,128 320,60" stroke="#E0B400" stroke-width="2.5"/>
<g fill="currentColor" stroke="none"><text x="98" y="18" text-anchor="middle">Positive deviation</text><text x="98" y="181" text-anchor="middle" font-size="9">x<tspan dy="3" font-size="8">2</tspan><tspan dy="-3"> →</tspan></text><text x="260" y="18" text-anchor="middle">Negative deviation</text><text x="260" y="181" text-anchor="middle" font-size="9">x<tspan dy="3" font-size="8">2</tspan><tspan dy="-3"> →</tspan></text><text x="14" y="97" text-anchor="middle" transform="rotate(-90 14 97)">vapour pressure</text><text x="34" y="103" text-anchor="end" font-size="9">p<tspan dy="3" font-size="8">1</tspan><tspan dy="-3">°</tspan></text><text x="162" y="63" font-size="9">p<tspan dy="3" font-size="8">2</tspan><tspan dy="-3">°</tspan></text></g>
</svg>
caption: Dashed: ideal. Positive deviation bulges above (maximum); negative dips below (minimum).
part: 98, 49 | Maximum in total pressure | Positive deviation: A–B attractions weaker, vapour pressure higher → minimum-boiling azeotrope.
part: 98, 80 | Dashed line: ideal | What Raoult's law predicts.
part: 260, 104 | Minimum in total pressure | Negative deviation: A–B attractions stronger → maximum-boiling azeotrope.
part: 40, 100 | $p_1^\circ$ | Vapour pressure of pure component 1.
```

```ng-compare
id: ideal-vs-nonideal
title: Positive vs negative deviation
cols: Positive deviation | Negative deviation
row: A–B attractions | weaker than A–A, B–B | stronger than A–A, B–B
row: $\Delta_\text{mix}H$ | positive (absorbs heat) | negative (gives out heat)
row: $\Delta_\text{mix}V$ | positive (expands) | negative (contracts)
row: Vapour pressure | higher than Raoult | lower than Raoult
row: Azeotrope | minimum-boiling | maximum-boiling
row: Example | ethanol + water | chloroform + acetone
```

```ng-graph
id: deviation-graph
title: Make the solution non-ideal
x: x₂ | 0 | 1
y: p total (mm Hg) | 0 | 900
curve: ideal (Raoult) | a*(1-x) + b*x
curve: real | a*(1-x) + b*x + d*x*(1-x)
slider: d | deviation | -600 | 600 | 20 | 300
slider: a | $p_1^\circ$ | 100 | 700 | 10 | 350
slider: b | $p_2^\circ$ | 100 | 700 | 10 | 450
preset: Positive deviation | d=400
preset: Negative deviation | d=-400
preset: Ideal | d=0
note: Push $d$ above zero and the real curve rises above the ideal line and passes through a maximum (minimum-boiling azeotrope); pull it below zero for a minimum (maximum-boiling azeotrope).
```

```ng-draw
id: draw-deviation-curves
title: Draw the vapour-pressure curves for positive and negative deviation
svg: ref: notes#deviation-curves
time: 4
```

```ng-video
id: watch-ideal-non-ideal
title: Ideal and Non - Ideal Solutions | Solutions| Grade 12 | Chemistry | Khan Academy
youtube: https://www.youtube.com/watch?v=PzMmWwaEWLc
channel: Khan Academy India - English
note: Then make a two-column table on paper: positive and negative deviation, with the A–B forces, the sign of $\Delta_\text{mix}H$ and $\Delta_\text{mix}V$, the azeotrope and one example each.
```

```ng-fill
id: deviation-pairs
title: Which way does each mixture deviate?
cols: Mixture | Deviation | Heat on mixing
row: Benzene + toluene | [[nearly ideal]] | [[about zero]]
row: Ethanol + acetone | [[positive]] | [[absorbed]]
row: Carbon disulphide + acetone | [[positive]] | [[absorbed]]
row: Chloroform + acetone | [[negative]] | [[released]]
row: Phenol + aniline | [[negative]] | [[released]]
```

**In one breath:** Weaker A–B forces: higher pressure, heat absorbed, positive deviation. Stronger A–B forces: lower pressure, heat given out, negative deviation.

## Azeotropes: when distillation stops working

*NCERT 1.5.2*

When a deviation is large, the vapour-pressure curve has a peak or a dip. At that point the liquid and its vapour have the **same composition**. Such a mixture is an **[[azeotrope]]**: it boils at a constant temperature, like a pure liquid.

```ng-figure
id: azeotrope-graphs
title: Highest vapour pressure, lowest boiling point
svg:
<svg viewBox="0 0 344 226" role="img" aria-label="Vapour pressure and boiling point against composition for positive and negative deviation" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M48,30V102H166V30"/><path d="M48.0,84.0L51.0,80.9L53.9,78.0L56.9,75.2L59.8,72.5L62.8,70.0L65.7,67.6L68.7,65.4L71.6,63.3L74.5,61.3L77.5,59.5L80.5,57.8L83.4,56.2L86.3,54.8L89.3,53.6L92.2,52.4L95.2,51.5L98.2,50.6L101.1,49.9L104.0,49.3L107.0,48.9L110.0,48.6L112.9,48.5L115.8,48.4L118.8,48.6L121.8,48.8L124.7,49.3L127.7,49.8L130.6,50.5L133.6,51.3L136.5,52.3L139.4,53.4L142.4,54.6L145.3,56.0L148.3,57.5L151.2,59.2L154.2,61.0L157.2,62.9L160.1,65.0L163.1,67.2L166.0,69.6" class="u" stroke-width="2.4"/><path d="M48,128V200H166V128"/><path d="M48.0,135.2L51.0,138.3L53.9,141.2L56.9,144.0L59.8,146.7L62.8,149.2L65.7,151.6L68.7,153.8L71.6,155.9L74.5,157.9L77.5,159.7L80.5,161.4L83.4,163.0L86.3,164.4L89.3,165.6L92.2,166.8L95.2,167.7L98.2,168.6L101.1,169.3L104.0,169.9L107.0,170.3L110.0,170.6L112.9,170.7L115.8,170.8L118.8,170.6L121.8,170.4L124.7,169.9L127.7,169.4L130.6,168.7L133.6,167.9L136.5,166.9L139.4,165.8L142.4,164.6L145.3,163.2L148.3,161.7L151.2,160.0L154.2,158.2L157.2,156.3L160.1,154.2L163.1,152.0L166.0,149.6" class="u" stroke-width="2.4"/><path d="M114.7,30V200" stroke="#E0B400" stroke-width="1.6" stroke-dasharray="4 4"/><circle cx="114.67" cy="48.4355" r="4.5" fill="#E0B400" stroke="none"/><circle cx="114.67" cy="170.764" r="4.5" fill="#E0B400" stroke="none"/><path d="M204,30V102H322V30"/><path d="M204.0,37.2L206.9,40.3L209.9,43.2L212.8,46.0L215.8,48.7L218.8,51.2L221.7,53.6L224.7,55.8L227.6,57.9L230.6,59.9L233.5,61.7L236.4,63.4L239.4,65.0L242.3,66.4L245.3,67.6L248.2,68.8L251.2,69.7L254.2,70.6L257.1,71.3L260.1,71.9L263.0,72.3L265.9,72.6L268.9,72.7L271.9,72.8L274.8,72.6L277.8,72.4L280.7,71.9L283.6,71.4L286.6,70.7L289.6,69.9L292.5,68.9L295.4,67.8L298.4,66.6L301.4,65.2L304.3,63.7L307.2,62.0L310.2,60.2L313.1,58.3L316.1,56.2L319.1,54.0L322.0,51.6" class="u" stroke-width="2.4"/><path d="M204,128V200H322V128"/><path d="M204.0,182.0L206.9,178.9L209.9,176.0L212.8,173.2L215.8,170.5L218.8,168.0L221.7,165.6L224.7,163.4L227.6,161.3L230.6,159.3L233.5,157.5L236.4,155.8L239.4,154.2L242.3,152.8L245.3,151.6L248.2,150.4L251.2,149.5L254.2,148.6L257.1,147.9L260.1,147.3L263.0,146.9L265.9,146.6L268.9,146.5L271.9,146.4L274.8,146.6L277.8,146.8L280.7,147.3L283.6,147.8L286.6,148.5L289.6,149.3L292.5,150.3L295.4,151.4L298.4,152.6L301.4,154.0L304.3,155.5L307.2,157.2L310.2,159.0L313.1,160.9L316.1,163.0L319.1,165.2L322.0,167.6" class="u" stroke-width="2.4"/><path d="M270.7,30V200" stroke="#E0B400" stroke-width="1.6" stroke-dasharray="4 4"/><circle cx="270.67" cy="72.7645" r="4.5" fill="#E0B400" stroke="none"/><circle cx="270.67" cy="146.436" r="4.5" fill="#E0B400" stroke="none"/><text x="107" y="18" text-anchor="middle" fill="currentColor" stroke="none">positive deviation</text><text x="263" y="18" text-anchor="middle" fill="currentColor" stroke="none">negative deviation</text><text x="22" y="66" text-anchor="middle" fill="currentColor" stroke="none" font-size="12" transform="rotate(-90 22 66)">vapour pressure</text><text x="22" y="164" text-anchor="middle" fill="currentColor" stroke="none" font-size="12" transform="rotate(-90 22 164)">boiling point</text><text x="107" y="218" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">composition</text><text x="263" y="218" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">composition</text></svg>
caption: Read each column downwards. Where the vapour pressure peaks, the boiling point dips, and the other way round. The gold line marks the azeotrope.
part: 141, 52 | Vapour pressure highest | This mixture escapes most easily.
part: 145, 180 | Minimum-boiling azeotrope | So it boils at the lowest temperature of all. Ethanol and water: about 95% ethanol by volume.
part: 301, 80 | Vapour pressure lowest | Strong attraction holds the molecules back.
part: 301, 150 | Maximum-boiling azeotrope | It boils at the highest temperature. Nitric acid and water: 68% acid by mass, 393.5 K.
```

The mixture with the highest vapour pressure reaches the outside pressure soonest, so it boils at the lowest temperature.

- **Large positive deviation** gives a **minimum-boiling azeotrope**: ethanol and water, about 95% ethanol by volume.
- **Large negative deviation** gives a **maximum-boiling azeotrope**: nitric acid and water, 68% acid by mass, boiling at 393.5 K.

```ng-mnemonic
id: plus-gives-minus
title: Which azeotrope goes with which deviation?
trick: **Plus gives Minus, Minus gives Max**
meaning: **Positive** deviation → **minimum**-boiling azeotrope (ethanol + water).
meaning: **Negative** deviation → **maximum**-boiling azeotrope (nitric acid + water).
prompt: Which azeotrope does positive deviation form?
```

```ng-explain
id: why-stops-at-95
prompt: In three lines, explain why fractional distillation cannot give pure ethanol from its mixture with water.
lines: 3
answer: Distillation separates because the vapour is richer than the liquid in the more volatile part. At about 95% ethanol by volume the mixture is an azeotrope, so vapour and liquid have the same composition. Boiling and condensing it again gives the same mixture, so no further separation is possible.
```

**In one breath:** At an azeotrope vapour and liquid have the same composition, so distillation cannot go past it; positive deviation gives minimum-boiling, negative gives maximum-boiling.

## Colligative properties: only the count matters

*NCERT 1.6*

Dissolve a non-volatile solute and four things happen: the vapour pressure falls, the boiling point rises, the freezing point falls and an osmotic pressure appears. In a dilute solution all four depend on **how many** solute particles there are, not on what they are. These are the **[[colligative properties|colligative-property]]**.

```ng-figure
id: only-the-count
title: Only the count matters
svg:
<svg viewBox="0 0 344 174" role="img" aria-label="Three beakers with equal amounts of glucose, urea and sodium chloride" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M14,30V130H102V30"/><rect x="15" y="44" width="86" height="85" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><path d="M14,44H102"/><path d="M128,30V130H216V30"/><rect x="129" y="44" width="86" height="85" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><path d="M128,44H216"/><path d="M242,30V130H330V30"/><rect x="243" y="44" width="86" height="85" class="uf" fill="currentColor" fill-opacity="0.12" stroke="none"/><path d="M242,44H330"/><path d="M45.0,62.0L40.5,69.8L31.5,69.8L27.0,62.0L31.5,54.2L40.5,54.2Z" fill="#E0B400" stroke="none"/><rect x="145" y="57" width="10" height="10" fill="#E0B400" stroke="none"/><path d="M85.0,66.0L80.5,73.8L71.5,73.8L67.0,66.0L71.5,58.2L80.5,58.2Z" fill="#E0B400" stroke="none"/><rect x="185" y="61" width="10" height="10" fill="#E0B400" stroke="none"/><path d="M57.0,100.0L52.5,107.8L43.5,107.8L39.0,100.0L43.5,92.2L52.5,92.2Z" fill="#E0B400" stroke="none"/><rect x="157" y="95" width="10" height="10" fill="#E0B400" stroke="none"/><path d="M91.0,108.0L86.5,115.8L77.5,115.8L73.0,108.0L77.5,100.2L86.5,100.2Z" fill="#E0B400" stroke="none"/><rect x="191" y="103" width="10" height="10" fill="#E0B400" stroke="none"/><circle cx="264" cy="62" r="4.5" fill="#E0B400" stroke="none"/><circle cx="286" cy="56" r="4.5" stroke="#E0B400" stroke-width="2.4"/><circle cx="304" cy="66" r="4.5" fill="#E0B400" stroke="none"/><circle cx="318" cy="86" r="4.5" stroke="#E0B400" stroke-width="2.4"/><circle cx="276" cy="100" r="4.5" fill="#E0B400" stroke="none"/><circle cx="258" cy="84" r="4.5" stroke="#E0B400" stroke-width="2.4"/><circle cx="310" cy="108" r="4.5" fill="#E0B400" stroke="none"/><circle cx="292" cy="118" r="4.5" stroke="#E0B400" stroke-width="2.4"/><text x="58" y="149" text-anchor="middle" fill="currentColor" stroke="none">glucose</text><text x="58" y="166" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">4 particles</text><text x="172" y="149" text-anchor="middle" fill="currentColor" stroke="none">urea</text><text x="172" y="166" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">4 particles</text><text x="286" y="149" text-anchor="middle" fill="currentColor" stroke="none">sodium chloride</text><text x="286" y="166" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">8 ions</text><text x="58" y="20" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">1 × effect</text><text x="172" y="20" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">1 × effect</text><text x="286" y="20" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">2 × effect</text></svg>
caption: Equal moles in equal water. Glucose and urea look nothing alike yet act alike. Salt splits into ions and counts twice.
part: 102, 86 | Glucose | Molar mass 180, one particle each.
part: 216, 86 | Urea | Molar mass 60, still one particle each.
part: 330, 86 | Sodium chloride | Each unit gives Na⁺ and Cl⁻.
```

All four have one cause: diluted solvent escapes less. And all have one use. Weigh the solute, count its particles by one of the effects, and divide: that is the molar mass.

```ng-fill
id: same-or-different
title: Same effect or not? Both in 1 kg of water
cols: Compare | Which lowers the freezing point more?
row: 0.1 mol glucose, 0.1 mol urea | [[the same]]
row: 18 g glucose, 18 g urea | [[urea: three times the moles]]
row: 0.2 mol urea, 0.1 mol sucrose | [[urea: twice the moles]]
row: 6 g urea, 34.2 g sucrose | [[the same: 0.1 mol each]]
```

**In one breath:** Four effects, one cause: fewer solvent molecules escape; they depend only on the number of solute particles.

## Relative lowering of vapour pressure

*NCERT 1.6.1 · Example 1.6 · Intext 1.9 · Exercises 1.15, 1.17 to 1.19, 1.34*

Start from $p_1=x_1p_1^\circ$. The lowering is $p_1^\circ-p_1=p_1^\circ(1-x_1)=p_1^\circ x_2$. Divide by $p_1^\circ$: the **relative** lowering is simply the mole fraction of the solute.

:::formula Relative lowering of vapour pressure
$\dfrac{p_1^\circ-p_1}{p_1^\circ}=x_2=\dfrac{n_2}{n_1+n_2}\approx\dfrac{n_2}{n_1}$ (dilute)

So $\dfrac{p_1^\circ-p_1}{p_1^\circ}=\dfrac{w_2\,M_1}{M_2\,w_1}$, which can be solved for $M_2$.
:::

:::tip When may you drop n₂?
Only in a dilute solution. If the pressure falls by 20%, $x_2=0.20$ and $\dfrac{n_2}{n_1}=\dfrac{0.20}{0.80}=0.25$, not 0.20. Above about 5%, keep the full formula.
:::

```ng-derive
id: derive-rlvp
title: From Raoult's law to molar mass
prompt: Starting from Raoult's law for a non-volatile solute, show that the relative lowering of vapour pressure equals the mole fraction of the solute. Hence obtain an expression for its molar mass $M_2$ in a dilute solution.
time: 5
check: $p_1=x_1p_1^\circ$, so $p_1^\circ-p_1=p_1^\circ(1-x_1)=p_1^\circ x_2$ | 1
check: $\dfrac{p_1^\circ-p_1}{p_1^\circ}=x_2=\dfrac{n_2}{n_1+n_2}$, and $n_2\ll n_1$, so it is $\approx\dfrac{n_2}{n_1}$ | 1
check: $M_2=\dfrac{w_2M_1}{w_1}\cdot\dfrac{p_1^\circ}{p_1^\circ-p_1}$ | 1
```

```ng-numerical
id: rlvp-urea
title: Relative lowering with fresh numbers
question: {{w}} g of urea ($M=60$ g mol⁻¹) is dissolved in 100 g of water at 298 K ($p^\circ=23.8$ mm Hg). Find the vapour pressure of the solution.
var: w | 3 | 15 | 1
let: n2 = w/60
let: n1 = 100/18
let: x2 = n2/(n1+n2)
answer: 23.8*(1-x2)
unit: mm Hg
dp: 2
step: $n_\text{urea}=\dfrac{ {{w}} }{60}={{n2:4}}$ mol; $n_\text{water}=\dfrac{100}{18}=5.556$ mol
step: $x_\text{urea}=\dfrac{ {{n2:4}} }{ {{n2:4}}+5.556}={{x2:4}}$ = relative lowering
step: $p=p^\circ(1-x_\text{urea})=23.8\times(1-{{x2:4}})=$ **{{23.8*(1-x2):2}} mm Hg**
```

**In one breath:** The relative lowering of vapour pressure equals the mole fraction of the solute; it has no unit.

## Boiling higher

*NCERT 1.6.2 · Fig. 1.7 · Table 1.3 · Examples 1.7, 1.8 · Intext 1.10*

A liquid boils when its vapour pressure reaches the outside pressure. At 373 K a sugar solution is still short of it, so it must be heated further.

```ng-figure
id: bp-elevation
title: Elevation of boiling point
svg:
<svg viewBox="0 0 320 200" role="img" aria-label="Elevation of boiling point" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M30,20 V175 H300"/><path d="M32.5,24.3L30,20L27.5,24.3" stroke-width="1"/><path d="M295.7,177.5L300,175L295.7,172.5" stroke-width="1"/><path d="M40,150 Q150,140 220,40"/><path d="M60,160 Q180,150 260,40" stroke="#E0B400" stroke-width="2"/><path d="M30,70L285,70" stroke-dasharray="4 3" stroke-width="1"/><path d="M196.3,70L196.3,175" stroke-dasharray="4 3" stroke-width="1"/><path d="M235.8,70L235.8,175" stroke-dasharray="4 3" stroke-width="1"/><path d="M197.3,160L234.8,160" stroke-width="1"/><path d="M230.4,162.5L234.8,160L230.4,157.5" stroke-width="1"/><path d="M201.6,157.5L197.3,160L201.6,162.5" stroke-width="1"/>
<g fill="currentColor" stroke="none"><text x="100" y="191" text-anchor="middle">temperature →</text><text x="18" y="97.5" text-anchor="middle" transform="rotate(-90 18 97.5)">vapour pressure</text><text x="34" y="66" font-size="9">1 atm</text><text x="196.3" y="188" text-anchor="middle">T<tspan dy="3" font-size="8">b</tspan><tspan dy="-3">°</tspan></text><text x="239.8" y="188" text-anchor="middle">T<tspan dy="3" font-size="8">b</tspan></text><text x="216" y="154" text-anchor="middle" font-size="9">ΔT<tspan dy="3" font-size="8">b</tspan></text><text x="172" y="52" text-anchor="end">solvent</text><text x="266" y="56">solution</text></g>
</svg>
caption: The solution reaches 1 atm at a higher temperature.
part: 196, 70 | Solvent reaches 1 atm | The pure solvent boils at $T_b^\circ$.
part: 236, 70 | Solution reaches 1 atm | Its curve is lower, so it needs a higher temperature: $T_b$.
part: 216, 160 | ΔT_b | The gap $T_b-T_b^\circ$, proportional to molality: $\Delta T_b=K_bm$.
part: 110, 70 | 1 atm line | Boiling means vapour pressure equals atmospheric pressure.
```

This rise, $\Delta T_b=T_b-T_b^\circ$, is the **elevation of boiling point**. For dilute solutions it is proportional to molality.

:::formula Elevation of boiling point
$\Delta T_b=K_b\,m$ , so $M_2=\dfrac{1000\,K_b\,w_2}{\Delta T_b\,w_1}$

$K_b$ = molal elevation (ebullioscopic) constant, K kg mol$^{-1}$. It depends only on the solvent: water 0.52, benzene 2.53.
:::

The effect is small. A whole mole of sugar, 342 g, in 1 kg of water raises the boiling point by only half a degree.

```ng-draw
id: draw-bp-elevation
title: Draw the vapour pressure–temperature graph for elevation of boiling point
svg: ref: notes#bp-elevation
time: 3
```

```ng-video
id: watch-bp-elevation
title: Colligative properties: Elevation of boiling point | Solutions | Chemistry | Khan Academy
youtube: https://www.youtube.com/watch?v=-KlCa_w5ILk
channel: Khan Academy India - English
note: Then draw the two curves and the 1 atm line from memory and mark where each liquid boils.
```

```ng-numerical
id: bp-molar-mass
title: Weigh a molecule by boiling
question: {{w}} g of a non-volatile solute in 90 g of benzene raises the boiling point by {{T}} K. Find its molar mass. ($K_b=2.53$ K kg mol⁻¹)
var: w | 1.0 | 3.0 | 0.25
var: T | 0.30 | 0.90 | 0.05
answer: 1000*2.53*w/(T*90)
unit: g mol⁻¹
dp: 0
tol: 2
step: $m=\dfrac{\Delta T_b}{K_b}=\dfrac{ {{T:2}} }{2.53}={{T/2.53:3}}$ mol kg⁻¹
step: Moles in 90 g of benzene $={{T/2.53:3}}\times0.090={{T/2.53*0.09:4}}$ mol
step: $M_2=\dfrac{ {{w:2}} }{ {{T/2.53*0.09:4}} }=$ **{{1000*2.53*w/(T*90):0}} g mol⁻¹**
```

**In one breath:** A solution has a lower vapour pressure, so it reaches 1 atm only at a higher temperature; the rise is K<sub>b</sub> times the molality.

## Freezing lower

*NCERT 1.6.3 · Fig. 1.8 · Table 1.3 · Examples 1.9, 1.10 · Intext 1.11 · Exercises 1.20, 1.21*

A liquid freezes where its vapour pressure equals that of its solid. The solute sits only in the liquid, so only the liquid's curve drops, and the two meet at a lower temperature.

```ng-figure
id: fp-depression
title: Depression of freezing point
svg:
<svg viewBox="0 0 320 205" role="img" aria-label="Depression of freezing point" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M30,20 V180 H305"/><path d="M32.5,24.3L30,20L27.5,24.3" stroke-width="1"/><path d="M300.7,182.5L305,180L300.7,177.5" stroke-width="1"/><path d="M40.0,178.8 L42.0,178.7 L43.9,178.6 L45.9,178.4 L47.8,178.3 L49.8,178.1 L51.7,177.9 L53.7,177.7 L55.6,177.5 L57.6,177.3 L59.5,177.1 L61.5,176.8 L63.5,176.5 L65.4,176.2 L67.4,175.8 L69.3,175.4 L71.3,175.0 L73.2,174.5 L75.2,174.0 L77.1,173.5 L79.1,172.9 L81.0,172.2 L83.0,171.5 L84.9,170.7 L86.9,169.8 L88.9,168.9 L90.8,167.8 L92.8,166.7 L94.7,165.5 L96.7,164.1 L98.6,162.6 L100.6,161.0 L102.5,159.3 L104.5,157.3 L106.4,155.2 L108.4,152.9 L110.4,150.4 L112.3,147.7 L114.3,144.7 L116.2,141.4 L118.2,137.8" stroke-width="2"/><path d="M100.2,151.2 L104.5,150.0 L108.8,148.8 L113.1,147.6 L117.4,146.3 L121.6,145.0 L125.9,143.6 L130.2,142.1 L134.5,140.6 L138.8,139.0 L143.1,137.4 L147.4,135.7 L151.7,134.0 L156.0,132.1 L160.3,130.2 L164.6,128.2 L168.9,126.2 L173.2,124.0 L177.5,121.8 L181.8,119.5 L186.1,117.1 L190.4,114.6 L194.7,112.0 L199.0,109.3 L203.3,106.4 L207.6,103.5 L211.9,100.5 L216.2,97.3 L220.5,94.0 L224.7,90.6 L229.0,87.0 L233.3,83.3 L237.6,79.5 L241.9,75.5 L246.2,71.3 L250.5,67.0 L254.8,62.5 L259.1,57.8 L263.4,52.9 L267.7,47.8 L272.0,42.6"/><path d="M83.7,166.4 L88.4,165.8 L93.1,165.1 L97.9,164.5 L102.6,163.8 L107.3,163.1 L112.0,162.4 L116.7,161.6 L121.4,160.8 L126.1,159.9 L130.8,159.1 L135.5,158.1 L140.2,157.2 L144.9,156.2 L149.6,155.2 L154.3,154.1 L159.0,152.9 L163.7,151.8 L168.5,150.5 L173.2,149.2 L177.9,147.9 L182.6,146.5 L187.3,145.0 L192.0,143.5 L196.7,141.9 L201.4,140.2 L206.1,138.5 L210.8,136.7 L215.5,134.8 L220.2,132.8 L224.9,130.7 L229.6,128.6 L234.3,126.3 L239.1,124.0 L243.8,121.5 L248.5,119.0 L253.2,116.3 L257.9,113.5 L262.6,110.6 L267.3,107.6 L272.0,104.4" stroke="#E0B400" stroke-width="2"/><path d="M112.2,147.9 V180" stroke-dasharray="4 3" stroke-width="1"/><path d="M95.7,164.8 V180" stroke-dasharray="4 3" stroke-width="1"/><path d="M96.7,166 H111.2" stroke-width="1"/><path d="M101.1,163.5L96.73,166L101.1,168.5" stroke-width="1"/><path d="M106.8,168.5L111.2,166L106.8,163.5" stroke-width="1"/>
<g fill="currentColor" stroke="none"><text x="95.73" y="194" text-anchor="middle">T<tspan dy="3" font-size="8">f</tspan><tspan dy="-3"></tspan></text><text x="116.2" y="194" text-anchor="middle">T<tspan dy="3" font-size="8">f</tspan><tspan dy="-3"></tspan>°</text><text x="104" y="161" text-anchor="middle" font-size="9">ΔT<tspan dy="3" font-size="8">f</tspan><tspan dy="-3"></tspan></text><text x="58" y="60" font-size="10">solid solvent</text><text x="215" y="64" text-anchor="middle" font-size="10">liquid solvent</text><text x="250" y="140" text-anchor="middle" font-size="10">solution</text><text x="150" y="198" text-anchor="middle">temperature →</text><text x="14" y="100" text-anchor="middle" transform="rotate(-90 14 100)">vapour pressure</text></g>
</svg>
caption: The solution's vapour-pressure curve meets the solid-solvent curve at a lower temperature, $T_f$.
part: 112, 148 | Freezing point of solvent | Solid and liquid solvent have the same vapour pressure at $T_f^\circ$.
part: 96, 165 | Freezing point of solution | The lower curve meets the solid curve earlier: $T_f<T_f^\circ$.
part: 104, 166 | ΔT_f | $\Delta T_f=K_fm$; depends only on the number of particles.
part: 80, 173 | Solid solvent | Its vapour pressure rises steeply with temperature.
```

:::formula Depression of freezing point
$\Delta T_f=T_f^\circ-T_f=K_f\,m$ , so $M_2=\dfrac{1000\,K_f\,w_2}{\Delta T_f\,w_1}$

$K_f$ = molal depression (cryoscopic) constant, K kg mol$^{-1}$: water 1.86, benzene 5.12, cyclohexane 20.0.
:::

**What sets the constant?** Only the solvent's own properties:

$$K_f=\dfrac{R\,M_1T_f^2}{1000\,\Delta_\text{fus}H}$$

$$K_b=\dfrac{R\,M_1T_b^2}{1000\,\Delta_\text{vap}H}$$

Melting ice takes far less heat than boiling water, and that heat is in the denominator. So $K_f$ of water is over three times $K_b$, and freezing gives the easier reading.

Salt on an icy road melts the ice, and ethylene glycol keeps a car radiator from freezing in winter.

:::tip Freezing point or the depression
"Find the depression" wants $\Delta T_f$; "find the freezing point" wants $T_f^\circ-\Delta T_f$. Stopping one step early loses the final mark.
:::

```ng-numerical
id: antifreeze-fp
title: Freezing point with fresh numbers
question: {{w}} g of ethylene glycol ($M=62$ g mol⁻¹) is added to {{W}} g of water. Find the freezing point of the solution. ($K_f=1.86$ K kg mol⁻¹)
var: w | 50 | 300 | 25
var: W | 500 | 2000 | 250
let: m = w*1000/(62*W)
let: dT = 1.86*m
answer: 273.15 - dT
unit: K
dp: 2
step: $m=\dfrac{ {{w}}\times1000}{62\times{{W}} }={{m:3}}$ mol kg⁻¹
step: $\Delta T_f=K_fm=1.86\times{{m:3}}={{dT:2}}$ K
step: $T_f=273.15-{{dT:2}}=$ **{{273.15-dT:2}} K** (the freezing point, not just $\Delta T_f$)
```

**In one breath:** Solute in the liquid lets it stay liquid longer; the freezing point falls by K<sub>f</sub> times the molality.

## Osmosis: water goes where water is scarcer

*NCERT 1.6.4 · Fig. 1.9*

A raw mango in brine shrivels. Wilted flowers in fresh water revive. Water has crossed a **[[semipermeable|selectively-permeable]] membrane**: a sheet with holes that let solvent molecules through but not the solute.

**[[Osmosis|osmosis]]** is the flow of *solvent* through such a membrane, from pure solvent to solution, or from a dilute solution to a concentrated one.

```ng-figure
id: thistle-funnel
title: Osmosis lifts a column of liquid
svg:
<svg viewBox="0 0 344 184" role="img" aria-label="A thistle funnel of solution closed by a membrane and dipped in water; the level inside rises" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M60,76V176H260V76"/><rect x="61" y="96" width="198" height="79" class="uf" fill="currentColor" fill-opacity="0.13" stroke="none"/><path d="M60,96H260"/><path d="M154,14V108Q154,120 120,132V152"/><path d="M166,14V108Q166,120 200,132V152"/><path d="M155,46H165V108Q166,120 199,132V151H121V132Q154,120 155,108Z" fill="#E0B400" fill-opacity="0.38" stroke="none"/><path d="M118,153H202" stroke-width="3" stroke-dasharray="5 4"/><path d="M155,46H165" stroke-width="2"/><path d="M176,96L176.0,55.0"/><path d="M176,48L172.6,55.0L179.4,55.0Z" fill="currentColor" stroke="none"/><path d="M176,48L176.0,89.0"/><path d="M176,96L179.4,89.0L172.6,89.0Z" fill="currentColor" stroke="none"/><text x="184" y="72" text-anchor="start" fill="currentColor" stroke="none">h</text><path d="M135,172L135.0,163.0" class="u" stroke-width="1.8"/><path d="M135,157L132.1,163.0L137.9,163.0Z" fill="currentColor" stroke="none"/><path d="M160,172L160.0,163.0" class="u" stroke-width="1.8"/><path d="M160,157L157.1,163.0L162.9,163.0Z" fill="currentColor" stroke="none"/><path d="M185,172L185.0,163.0" class="u" stroke-width="1.8"/><path d="M185,157L182.1,163.0L187.9,163.0Z" fill="currentColor" stroke="none"/><text x="146" y="50" text-anchor="end" fill="currentColor" stroke="none">solution rises</text><text x="272" y="120" text-anchor="start" fill="currentColor" stroke="none">pure</text><text x="272" y="136" text-anchor="start" fill="currentColor" stroke="none">water</text><path d="M206,153H266" stroke-dasharray="2 3" stroke-width="1"/><text x="272" y="158" text-anchor="start" fill="currentColor" stroke="none">membrane</text></svg>
caption: Water enters through the membrane and the solution climbs the stem. It stops when the weight of the column pushes water back as fast as it comes in.
part: 232, 153 | Semipermeable membrane | Water passes. Solute does not.
part: 110, 72 | Rising column | Its extra height $h$ is a measure of the osmotic pressure.
part: 88, 132 | Pure water | Higher vapour pressure, so its molecules leave for the solution.
```

On the solution side, solute takes up some of the places, so fewer solvent molecules cross back each second.

```ng-figure
id: osmosis
title: Osmosis and osmotic pressure
svg:
<svg viewBox="0 0 320 215" role="img" aria-label="Osmosis in a U-tube with a semipermeable membrane and a piston" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M60,40 V180 Q60,196 76,196 H224 Q240,196 240,180 V40"/><path d="M100,40 V156 H200 V40"/>
<path d="M60,82 H100" stroke-width="1"/><path d="M200,82 H240" stroke-width="1"/>
<path d="M150,156 V196" stroke="#E0B400" stroke-width="3" stroke-dasharray="4 3"/>
<rect x="202" y="70" width="36" height="11"/><path d="M220,70 V44"/><path d="M220,18 V38"/><path d="M215,32 L220,38 L225,32" stroke-width="1"/>
<path d="M112,176 H186" stroke-width="1"/><path d="M180,171 L186,176 L180,181" stroke-width="1"/>
<g fill="currentColor" stroke="none"><text x="56" y="112" text-anchor="end">pure</text><text x="56" y="125" text-anchor="end">solvent</text><text x="244" y="112">solution</text><text x="228" y="14" text-anchor="middle">applied pressure = π</text><text x="149" y="170" text-anchor="middle" font-size="9">solvent flow</text><text x="150" y="211" text-anchor="middle">semipermeable membrane</text></g>
</svg>
caption: Solvent flows through the membrane into the solution; the pressure on the piston that just stops it is the osmotic pressure.
part: 150, 176 | Semipermeable membrane | Lets solvent molecules through but not solute particles.
part: 80, 110 | Pure solvent | Higher escaping tendency, so solvent moves out of this side.
part: 220, 110 | Solution | Solvent flows in and its level would rise.
part: 220, 75 | Piston | The pressure that just stops the flow is the osmotic pressure $\pi$.
part: 128, 176 | Solvent flow | Always from solvent (or dilute) to solution (or concentrated).
```

```ng-steps
id: osmosis-steps
title: Osmosis, step by step
svg:
<svg viewBox="0 0 320 215" role="img" aria-label="Osmosis in a U-tube with a semipermeable membrane and a piston" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M60,40 V180 Q60,196 76,196 H224 Q240,196 240,180 V40"/><path d="M100,40 V156 H200 V40"/>
<path d="M60,82 H100" stroke-width="1"/><path d="M200,82 H240" stroke-width="1"/>
<path d="M150,156 V196" stroke="#E0B400" stroke-width="3" stroke-dasharray="4 3"/>
<g data-step="3"><rect x="202" y="70" width="36" height="11"/><path d="M220,70 V44"/><path d="M220,18 V38"/><path d="M215,32 L220,38 L225,32" stroke-width="1"/></g>
<g data-step="2"><path class="flow u" d="M112,176 H186" stroke-width="2"/><path d="M180,171 L186,176 L180,181" stroke-width="1"/></g>
<g fill="currentColor" stroke="none"><text x="56" y="112" text-anchor="end">pure</text><text x="56" y="125" text-anchor="end">solvent</text><text x="244" y="112" data-step="1">solution</text><text x="228" y="14" text-anchor="middle" data-step="3">applied pressure = π</text><text x="149" y="170" text-anchor="middle" font-size="9">solvent flow</text><text x="150" y="211" text-anchor="middle">semipermeable membrane</text></g>
</svg>
step: **Set-up:** pure solvent and a solution, separated by a semipermeable membrane that only solvent can cross.
step: **Osmosis:** solvent flows through the membrane into the solution, from higher to lower solvent concentration.
step: **Osmotic pressure:** the pressure on the solution that *just stops* this flow is $\pi$.
step: **Reverse osmosis:** push harder than $\pi$ and pure solvent is squeezed *out* of the solution: how sea water is made drinkable.
```

```ng-draw
id: draw-osmosis
title: Draw the osmosis set-up and mark the osmotic pressure
svg: ref: notes#osmosis
time: 3
```

<aside class="side-note"><b>Side note:</b> Salted fish and fruit in sugar syrup keep for months because a bacterium that lands on them loses its water by osmosis and dies. Very salty food works on us too: tissues hold extra water and swell, which is called oedema.</aside>

```ng-fill
id: which-way-water
title: Which way does the water go?
cols: Set-up | Water moves
row: Raisin in plain water | [[into the raisin]]
row: Cucumber slices in salt | [[out of the cucumber]]
row: 0.1 M glucose beside 0.3 M glucose | [[into the 0.3 M side]]
row: 0.1 M glucose beside 0.1 M urea | [[no net flow]]
```

**In one breath:** Osmosis is solvent crossing a semipermeable membrane toward the more concentrated solution, because solute keeps solvent from crossing back.

## Osmotic pressure weighs the giants

*NCERT 1.6.4 · Example 1.11 · Intext 1.12 · Exercises 1.22, 1.41*

Push on the solution and you can stop the flow. The extra pressure that *just* stops it is the **[[osmotic pressure|osmotic-pressure]]**, $\pi$. For dilute solutions it obeys an equation just like the gas law.

:::formula Osmotic pressure
$\pi=CRT=\dfrac{n_2}{V}RT$ , so $M_2=\dfrac{w_2RT}{\pi V}$

$C$ = molarity, $V$ in litres, $T$ in kelvin. $R=0.083$ L bar K$^{-1}$ mol$^{-1}$ for bar, 0.0821 for atm.
:::

Now try to weigh a protein. Dissolve 5 g of one with $M=50\,000$ in a litre of water at 300 K: only 0.0001 mol. Work out each effect, then tap.

```ng-fill
id: protein-three-ways
title: Three ways to weigh a protein (0.0001 M)
cols: Property | Size of the effect
row: Boiling point | [[up 0.00005 K]]
row: Freezing point | [[down 0.00019 K]]
row: Osmotic pressure | [[0.0025 bar = 2.5 cm of water]]
```

No ordinary thermometer sees the first two; a ruler reads the third. So osmotic pressure is preferred for proteins and polymers:

1. large enough to measure even for very dilute solutions;
2. measured near room temperature, so heat does not damage the molecules;
3. uses molarity, which is easy to prepare.

```ng-numerical
id: polymer-molar-mass
title: Molar mass from osmotic pressure, fresh numbers
question: {{w}} g of a polymer is dissolved to make {{V}} mL of solution at 300 K. Its osmotic pressure is {{p}} × 10⁻³ bar. Find the molar mass. ($R=0.083$ L bar mol⁻¹ K⁻¹)
var: w | 0.5 | 2.0 | 0.25
var: V | 100 | 500 | 50
var: p | 2 | 8 | 0.5
let: Vl = V/1000
let: pi = p/1000
answer: w*0.083*300/(pi*Vl)
unit: g mol⁻¹
dp: 0
tol: 2
step: $V={{V}}$ mL $={{Vl:3}}$ L (litres!)
step: $M_2=\dfrac{w_2RT}{\pi V}=\dfrac{ {{w}}\times0.083\times300}{ {{p}}\times10^{-3}\times{{Vl:3}} }$
step: $M_2=$ **{{w*0.083*300/(pi*Vl):0}} g mol⁻¹**
```

**In one breath:** Osmotic pressure is the push that just stops osmosis, equal to CRT; it is large enough to weigh proteins and polymers.

## Cells, drips and drinking water from the sea

*NCERT 1.6.4, 1.6.5 · Figs 1.10, 1.11*

Two solutions with the same osmotic pressure are **[[isotonic]]**: put them on two sides of a membrane and nothing flows. The fluid inside a red blood cell matches 0.9% (w/V) sodium chloride, called **normal saline**.

```ng-figure
id: cells-in-salt
title: One cell, three salt solutions
svg:
<svg viewBox="0 0 344 170" role="img" aria-label="A red blood cell shrinking in 1.5 per cent salt, unchanged in 0.9 per cent and swelling in 0.3 per cent" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M79.0,78.0L85.5,86.6L75.0,88.9L74.5,99.7L65.0,94.7L57.7,102.6L53.5,92.7L42.8,94.1L46.0,83.8L37.0,78.0L46.0,72.2L42.8,61.9L53.5,63.3L57.7,53.4L65.0,61.3L74.5,56.3L75.0,67.1L85.5,69.4Z" class="uf" fill="currentColor" fill-opacity="0.35"/><circle cx="172" cy="78" r="30" class="uf" fill="currentColor" fill-opacity="0.35"/><circle cx="172" cy="78" r="12" stroke-width="1"/><circle cx="282" cy="78" r="40" class="uf" fill="currentColor" fill-opacity="0.35"/><path d="M78.9706,94.9706L89.6,105.6" stroke="#E0B400" stroke-width="2.4"/><path d="M94.5269,110.527L92.0,103.2L87.2,108.0Z" fill="currentColor" stroke="none"/><path d="M321.598,117.598L312.4,108.4" stroke="#E0B400" stroke-width="2.4"/><path d="M307.456,103.456L310.0,110.8L314.8,106.0Z" fill="currentColor" stroke="none"/><path d="M45.0294,94.9706L34.4,105.6" stroke="#E0B400" stroke-width="2.4"/><path d="M29.4731,110.527L36.8,108.0L32.0,103.2Z" fill="currentColor" stroke="none"/><path d="M242.402,117.598L251.6,108.4" stroke="#E0B400" stroke-width="2.4"/><path d="M256.544,103.456L249.2,106.0L254.0,110.8Z" fill="currentColor" stroke="none"/><path d="M45.0294,61.0294L34.4,50.4" stroke="#E0B400" stroke-width="2.4"/><path d="M29.4731,45.4731L32.0,52.8L36.8,48.0Z" fill="currentColor" stroke="none"/><path d="M242.402,38.402L251.6,47.6" stroke="#E0B400" stroke-width="2.4"/><path d="M256.544,52.5442L254.0,45.2L249.2,50.0Z" fill="currentColor" stroke="none"/><path d="M78.9706,61.0294L89.6,50.4" stroke="#E0B400" stroke-width="2.4"/><path d="M94.5269,45.4731L87.2,48.0L92.0,52.8Z" fill="currentColor" stroke="none"/><path d="M321.598,38.402L312.4,47.6" stroke="#E0B400" stroke-width="2.4"/><path d="M307.456,52.5442L314.8,50.0L310.0,45.2Z" fill="currentColor" stroke="none"/><path d="M204,72L212.0,72.0" stroke="#E0B400" stroke-width="2.4"/><path d="M218,72L212.0,69.1L212.0,74.9Z" fill="currentColor" stroke="none"/><path d="M218,84L210.0,84.0" stroke="#E0B400" stroke-width="2.4"/><path d="M204,84L210.0,86.9L210.0,81.1Z" fill="currentColor" stroke="none"/><text x="62" y="146" text-anchor="middle" fill="currentColor" stroke="none">1.5% salt</text><text x="62" y="162" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">hypertonic</text><text x="172" y="146" text-anchor="middle" fill="currentColor" stroke="none">0.9% salt</text><text x="172" y="162" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">isotonic</text><text x="282" y="146" text-anchor="middle" fill="currentColor" stroke="none">0.3% salt</text><text x="282" y="162" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">hypotonic</text><text x="62" y="18" text-anchor="middle" fill="currentColor" stroke="none">shrinks</text><text x="172" y="18" text-anchor="middle" fill="currentColor" stroke="none">no change</text><text x="282" y="18" text-anchor="middle" fill="currentColor" stroke="none">swells</text></svg>
caption: Gold arrows show water. It always goes to the side with more dissolved particles.
part: 20, 78 | Hypertonic outside | More particles outside, so water leaves.
part: 130, 78 | Isotonic | Water crosses both ways at the same rate.
part: 232, 110 | Hypotonic outside | Water enters. In plain water the cell may burst.
```

A solution with a higher osmotic pressure than the cell is **[[hypertonic]]**; one with a lower is **[[hypotonic]]**. So a drip into a vein must be isotonic, never plain water.

**[[Reverse osmosis|reverse-osmosis]].** Press harder than $\pi$ on the solution side and the flow turns round: pure solvent is squeezed out of the solution.

```ng-figure
id: reverse-osmosis-cell
title: Osmosis, pushed backwards
svg:
<svg viewBox="0 0 344 166" role="img" aria-label="Sea water pressed through a membrane that lets only water pass" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M40,60V140H304V60"/><rect x="41" y="76" width="125" height="63" class="uf" fill="currentColor" fill-opacity="0.3" stroke="none"/><rect x="175" y="96" width="128" height="43" class="uf" fill="currentColor" fill-opacity="0.1" stroke="none"/><path d="M170,56V140" stroke-width="4" stroke-dasharray="5 4"/><rect x="41" y="66" width="126" height="10" fill="currentColor" fill-opacity="0.35"/><path d="M104,28L104.0,55.0" stroke-width="2.6"/><path d="M104,64L108.3,55.0L99.7,55.0Z" fill="currentColor" stroke="none"/><circle cx="58" cy="92" r="3.2" fill="currentColor" stroke="none"/><circle cx="80" cy="116" r="3.2" fill="currentColor" stroke="none"/><circle cx="102" cy="94" r="3.2" fill="currentColor" stroke="none"/><circle cx="126" cy="124" r="3.2" fill="currentColor" stroke="none"/><circle cx="146" cy="98" r="3.2" fill="currentColor" stroke="none"/><circle cx="64" cy="128" r="3.2" fill="currentColor" stroke="none"/><circle cx="118" cy="104" r="3.2" fill="currentColor" stroke="none"/><circle cx="92" cy="130" r="3.2" fill="currentColor" stroke="none"/><path d="M140,112L206.0,112.0" stroke="#E0B400" stroke-width="3"/><path d="M214,112L206.0,108.2L206.0,115.8Z" fill="currentColor" stroke="none"/><text x="112" y="40" text-anchor="start" fill="currentColor" stroke="none">pressure more than π</text><text x="104" y="158" text-anchor="middle" fill="currentColor" stroke="none">sea water</text><text x="240" y="158" text-anchor="middle" fill="currentColor" stroke="none">pure water</text><text x="178" y="66" text-anchor="start" fill="currentColor" stroke="none">membrane</text><text x="240" y="130" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">water only</text></svg>
caption: Press harder than the osmotic pressure and water crosses the wrong way, from the salty side to the fresh. The ions stay behind.
part: 60, 71 | Pressed side | For sea water the push must beat about 30 bar; plants use more.
part: 170, 86 | Membrane | A film of cellulose acetate or another polymer on a strong support.
part: 286, 112 | Pure water | Leaves the salt behind.
```

Many countries make drinking water from the sea this way.

```ng-video
id: watch-osmosis
title: Colligative Properties: Osmotic Pressure, Reverse Osmosis | Solutions | Grade 12 | Chemistry
youtube: https://www.youtube.com/watch?v=x_uWPIs_Ovs
channel: Khan Academy India - English
note: Then draw the thistle-funnel set-up with the semipermeable membrane and mark which way the solvent moves in osmosis and in reverse osmosis.
```

<aside class="side-note"><b>Side note:</b> A drip of 5% glucose is isotonic as well. It has 0.28 mol of particles in a litre, and 0.9% salt has 0.15 mol that splits into about 0.3 mol of ions.</aside>

```ng-fill
id: cell-outcomes
title: What happens to the cell?
cols: Red blood cell placed in | Result
row: 0.9% sodium chloride | [[no change: isotonic]]
row: 3% sodium chloride | [[shrinks: hypertonic]]
row: Distilled water | [[swells and may burst]]
row: 5% glucose | [[no change: isotonic]]
```

**In one breath:** Same osmotic pressure is isotonic, higher is hypertonic (cells shrink), lower is hypotonic (cells swell); a push greater than π reverses the flow and gives fresh water.

## When the count changes: the van't Hoff factor

*NCERT 1.7 · Table 1.4 · Exercises 1.40, 1.41*

One mole of solute does not always give one mole of particles.

- **[[Dissociation|dissociation]].** One mole of $\ce{NaCl}$ gives nearly two moles of ions. The freezing point falls almost twice as far as expected. The molar mass worked out from it is about half the true value.
- **Association.** In benzene, molecules of ethanoic acid join in pairs through hydrogen bonds, $\ce{2CH3COOH <=> (CH3COOH)2}$. Half as many particles, half the effect, and a molar mass about *twice* the true value.

These are **abnormal molar masses**. The **[[van't Hoff factor|vant-hoff-factor]]** puts them right.

:::formula van't Hoff factor
$\begin{aligned}i&=\dfrac{\text{observed effect}}{\text{calculated effect}}\\ &=\dfrac{\text{normal molar mass}}{\text{abnormal molar mass}}\\ &=\dfrac{\text{particles after}}{\text{particles before}}\end{aligned}$

Corrected: $\Delta T_b=iK_bm$ , $\Delta T_f=iK_fm$ , $\pi=iCRT$ , $\dfrac{p_1^\circ-p_1}{p_1^\circ}=i\,\dfrac{n_2}{n_1}$
:::

For complete dissociation, $i$ is the number of ions in one formula unit. Real solutions fall a little short:

```ng-figure
id: i-and-dilution
title: Dilute it and i climbs to a whole number
svg:
<svg viewBox="0 0 344 192" role="img" aria-label="Van’t Hoff factor against dilution for potassium sulphate, sodium chloride and magnesium sulphate" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M52,150L323.0,150.0"/><path d="M330,150L323.0,146.6L323.0,153.4Z" fill="currentColor" stroke="none"/><path d="M52,150L52.0,23.0"/><path d="M52,16L48.6,23.0L55.4,23.0Z" fill="currentColor" stroke="none"/><text x="58" y="18" text-anchor="start" fill="currentColor" stroke="none" font-size="12">van’t Hoff factor i</text><path d="M80,150v4"/><text x="80" y="167" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">0.1 m</text><path d="M170,150v4"/><text x="170" y="167" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">0.01 m</text><path d="M260,150v4"/><text x="260" y="167" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">0.001 m</text><text x="190" y="184" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">more dilute →</text><text x="45" y="154" text-anchor="end" fill="currentColor" stroke="none" font-size="12">1</text><text x="45" y="96" text-anchor="end" fill="currentColor" stroke="none" font-size="12">2</text><path d="M52,92H322" stroke-width="0.8" stroke-dasharray="2 4"/><text x="45" y="38" text-anchor="end" fill="currentColor" stroke="none" font-size="12">3</text><path d="M52,34H322" stroke-width="0.8" stroke-dasharray="2 4"/><path d="M80,73.4L170,51.4L260,43.3" class="u" stroke-width="2.2"/><circle cx="80" cy="73.44" r="3.4" class="uf" fill="currentColor" stroke="none"/><circle cx="170" cy="51.4" r="3.4" class="uf" fill="currentColor" stroke="none"/><circle cx="260" cy="43.28" r="3.4" class="uf" fill="currentColor" stroke="none"/><path d="M80,99.5L170,95.5L260,93.7" class="u" stroke-width="2.2"/><circle cx="80" cy="99.54" r="3.4" class="uf" fill="currentColor" stroke="none"/><circle cx="170" cy="95.48" r="3.4" class="uf" fill="currentColor" stroke="none"/><circle cx="260" cy="93.74" r="3.4" class="uf" fill="currentColor" stroke="none"/><path d="M80,137.8L170,119.3L260,102.4" stroke="#E0B400" stroke-width="2.8"/><circle cx="80" cy="137.82" r="3.6" fill="#E0B400" stroke="none"/><circle cx="170" cy="119.26" r="3.6" fill="#E0B400" stroke="none"/><circle cx="260" cy="102.44" r="3.6" fill="#E0B400" stroke="none"/><text x="286" y="57.28" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">K₂SO₄</text><text x="292" y="85.74000000000001" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">NaCl</text><text x="290" y="118.44" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">MgSO₄</text></svg>
caption: Measured values. In a crowded solution, ions of opposite charge cling together and count as one.
part: 80, 57 | Potassium sulphate | Heads for 3: two K⁺ and one sulphate ion.
part: 125, 83 | Sodium chloride | Close to 2 all the way.
part: 80, 120 | Magnesium sulphate | Ions of charge 2 pull hardest on each other, so many stay paired until the solution is very dilute.
```

:::tip Forgetting the van't Hoff factor
For any [[electrolyte]], write the ions and the value of $i$ before you touch the formula.
:::

```ng-fill
id: vant-hoff-values
title: van't Hoff factor on complete dissociation or association
cols: Solute (solvent) | Particles from one unit | $i$
row: NaCl (water) | $\ce{Na+}$, $\ce{Cl-}$ | [[2]]
row: $\ce{CaCl2}$ (water) | [[$\ce{Ca^2+}$, 2 $\ce{Cl-}$]] | 3
row: $\ce{K2SO4}$ (water) | 2 $\ce{K+}$, $\ce{SO4^2-}$ | [[3]]
row: $\ce{Al2(SO4)3}$ (water) | 2 $\ce{Al^3+}$, 3 $\ce{SO4^2-}$ | [[5]]
row: glucose (water) | molecules stay whole | [[1]]
row: ethanoic acid (benzene) | pairs into dimers | [[½]]
```

```ng-numerical
id: kcl-fp-i
title: Freezing point of an electrolyte, fresh numbers
question: Find the freezing point of a {{m}} m aqueous solution of $\ce{CaCl2}$, assuming complete dissociation. ($K_f=1.86$ K kg mol⁻¹)
var: m | 0.05 | 0.50 | 0.05
let: dT = 3*1.86*m
answer: 273.15 - dT
unit: K
dp: 2
step: $\ce{CaCl2 -> Ca^2+ + 2Cl-}$, so $i=3$
step: $\Delta T_f=iK_fm=3\times1.86\times{{m}}={{dT:3}}$ K
step: $T_f=273.15-{{dT:3}}=$ **{{273.15-dT:2}} K**
```

```ng-video
id: watch-vant-hoff
title: Abnormal Molar Masses, Van 't Hoff Factor | Solutions | Grade 12 | Chemistry | Khan Academy
youtube: https://www.youtube.com/watch?v=vBuoAHMNHEU
channel: Khan Academy India - English
note: Then write i for five salts from memory, with the ions beside each.
```

**In one breath:** Splitting raises the count and lowers the measured molar mass; pairing does the opposite. Put i in every formula.

## How much has split, how much has paired

*NCERT 1.7 · Example 1.12*

Often only part of the solute changes. **Take one mole and count.**

```ng-figure
id: count-the-particles
title: Where i comes from: count
svg:
<svg viewBox="0 0 344 184" role="img" aria-label="Ten units counted before and after eight of them split in two or join in pairs" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><text x="8" y="30" text-anchor="start" fill="currentColor" stroke="none">before</text><text x="8" y="86" text-anchor="start" fill="currentColor" stroke="none">splits</text><text x="8" y="150" text-anchor="start" fill="currentColor" stroke="none">pairs up</text><rect x="77" y="19" width="14" height="14" rx="3" class="uf" fill="currentColor" fill-opacity="0.45"/><rect x="97" y="19" width="14" height="14" rx="3" class="uf" fill="currentColor" fill-opacity="0.45"/><rect x="117" y="19" width="14" height="14" rx="3" class="uf" fill="currentColor" fill-opacity="0.45"/><rect x="137" y="19" width="14" height="14" rx="3" class="uf" fill="currentColor" fill-opacity="0.45"/><rect x="157" y="19" width="14" height="14" rx="3" class="uf" fill="currentColor" fill-opacity="0.45"/><rect x="177" y="19" width="14" height="14" rx="3" class="uf" fill="currentColor" fill-opacity="0.45"/><rect x="197" y="19" width="14" height="14" rx="3" class="uf" fill="currentColor" fill-opacity="0.45"/><rect x="217" y="19" width="14" height="14" rx="3" class="uf" fill="currentColor" fill-opacity="0.45"/><rect x="237" y="19" width="14" height="14" rx="3" class="uf" fill="currentColor" fill-opacity="0.45"/><rect x="257" y="19" width="14" height="14" rx="3" class="uf" fill="currentColor" fill-opacity="0.45"/><text x="292" y="30" text-anchor="start" fill="currentColor" stroke="none">10</text><rect x="77" y="75" width="14" height="14" rx="3" class="uf" fill="currentColor" fill-opacity="0.45"/><rect x="97" y="75" width="14" height="14" rx="3" class="uf" fill="currentColor" fill-opacity="0.45"/><circle cx="124" cy="74" r="5" fill="#E0B400" stroke="none"/><circle cx="124" cy="92" r="4.4" stroke-width="1.5"/><circle cx="144" cy="74" r="5" fill="#E0B400" stroke="none"/><circle cx="144" cy="92" r="4.4" stroke-width="1.5"/><circle cx="164" cy="74" r="5" fill="#E0B400" stroke="none"/><circle cx="164" cy="92" r="4.4" stroke-width="1.5"/><circle cx="184" cy="74" r="5" fill="#E0B400" stroke="none"/><circle cx="184" cy="92" r="4.4" stroke-width="1.5"/><circle cx="204" cy="74" r="5" fill="#E0B400" stroke="none"/><circle cx="204" cy="92" r="4.4" stroke-width="1.5"/><circle cx="224" cy="74" r="5" fill="#E0B400" stroke="none"/><circle cx="224" cy="92" r="4.4" stroke-width="1.5"/><circle cx="244" cy="74" r="5" fill="#E0B400" stroke="none"/><circle cx="244" cy="92" r="4.4" stroke-width="1.5"/><circle cx="264" cy="74" r="5" fill="#E0B400" stroke="none"/><circle cx="264" cy="92" r="4.4" stroke-width="1.5"/><text x="292" y="79" text-anchor="start" fill="currentColor" stroke="none">2 + 16</text><text x="292" y="95" text-anchor="start" fill="currentColor" stroke="none">= 18</text><rect x="77" y="139" width="14" height="14" rx="3" class="uf" fill="currentColor" fill-opacity="0.45"/><rect x="97" y="139" width="14" height="14" rx="3" class="uf" fill="currentColor" fill-opacity="0.45"/><rect x="123" y="139" width="14" height="14" rx="3" class="uf" fill="currentColor" fill-opacity="0.45"/><rect x="138" y="139" width="14" height="14" rx="3" class="uf" fill="currentColor" fill-opacity="0.45"/><rect x="119" y="135" width="37" height="22" rx="8" stroke="#E0B400" stroke-width="2.2"/><rect x="161" y="139" width="14" height="14" rx="3" class="uf" fill="currentColor" fill-opacity="0.45"/><rect x="176" y="139" width="14" height="14" rx="3" class="uf" fill="currentColor" fill-opacity="0.45"/><rect x="157" y="135" width="37" height="22" rx="8" stroke="#E0B400" stroke-width="2.2"/><rect x="199" y="139" width="14" height="14" rx="3" class="uf" fill="currentColor" fill-opacity="0.45"/><rect x="214" y="139" width="14" height="14" rx="3" class="uf" fill="currentColor" fill-opacity="0.45"/><rect x="195" y="135" width="37" height="22" rx="8" stroke="#E0B400" stroke-width="2.2"/><rect x="237" y="139" width="14" height="14" rx="3" class="uf" fill="currentColor" fill-opacity="0.45"/><rect x="252" y="139" width="14" height="14" rx="3" class="uf" fill="currentColor" fill-opacity="0.45"/><rect x="233" y="135" width="37" height="22" rx="8" stroke="#E0B400" stroke-width="2.2"/><text x="292" y="143" text-anchor="start" fill="currentColor" stroke="none">2 + 4</text><text x="292" y="159" text-anchor="start" fill="currentColor" stroke="none">= 6</text><path d="M8,52H336" stroke-width="0.6"/><path d="M8,116H336" stroke-width="0.6"/><text x="172" y="112" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">i = 18 ÷ 10 = 1.8</text><text x="172" y="176" text-anchor="middle" fill="currentColor" stroke="none" font-size="12">i = 6 ÷ 10 = 0.6</text></svg>
caption: Eight out of ten change in each case, so the degree is 0.80. Splitting adds eight particles; pairing removes four.
part: 60, 82 | Splitting | Each unit that splits into two ions adds one particle.
part: 72, 164 | Pairing | Two units become one particle, so each unit that joins removes half a particle.
```

If a fraction $\alpha$ **splits** into $n$ ions, $1-\alpha$ stays whole and $n\alpha$ ions appear:

$$i=1-\alpha+n\alpha$$

If a fraction $\alpha$ **joins** in groups of $n$, $1-\alpha$ stays single and $\dfrac{\alpha}{n}$ groups appear:

$$i=1-\alpha+\dfrac{\alpha}{n}$$

:::formula Degree of dissociation and association
Dissociation into $n$ ions: $\alpha=\dfrac{i-1}{n-1}$

Association of $n$ molecules: $\alpha=\dfrac{1-i}{1-\frac{1}{n}}$
:::

:::skeleton Worked example: degree of dissociation
*0.50 g of $\ce{KCl}$ ($M=74.5$) in 100 g of water lowers the freezing point by 0.24 K. Find $i$ and the percentage dissociation. ($K_f=1.86$ K kg mol$^{-1}$)*

$m=\dfrac{1000\times0.50}{74.5\times100}=0.0671$ mol kg$^{-1}$; calculated $\Delta T_f=1.86\times0.0671=0.125$ K [1]

$i=\dfrac{0.24}{0.125}=$ **1.92** [1]

$\ce{KCl -> K+ + Cl-}$, so $n=2$ and $\alpha=\dfrac{1.92-1}{2-1}=0.92$: **92% dissociated** [1]
:::

```ng-numerical
id: dimer-share
title: How much of the acid is paired?
question: An acid forms dimers in benzene. A {{m}} m solution freezes {{T}} K lower than pure benzene. What percentage of the acid is paired? ($K_f=5.12$ K kg mol⁻¹)
var: m | 0.10 | 0.30 | 0.05
var: a | 0.70 | 0.95 | 0.05
let: T = round(5.12*m*(1-a/2)*1000)/1000
let: i = T/(5.12*m)
answer: 200*(1-i)
unit: %
dp: 1
tol: 3
step: Expected with no pairing: $\Delta T_f=5.12\times{{m:2}}={{5.12*m:3}}$ K
step: $i=\dfrac{ {{T:3}} }{ {{5.12*m:3}} }={{i:3}}$
step: For pairs, $i=1-\dfrac{\alpha}{2}$, so $\alpha=2(1-{{i:3}})=$ **{{200*(1-i):1}} %**
```

**In one breath:** Start with one mole, write what stays and what appears, and add: 1 − α + nα for splitting, 1 − α + α/n for joining.

## A thermometer that measures the strength of an acid

*NCERT Example 1.13 · Exercises 1.31 to 1.33*

A weak acid splits only a little, so its $i$ is just above 1. The excess is $\alpha$, and $\alpha$ gives $K_a$.

:::skeleton Worked example: Ka from a freezing point
*A 0.100 m solution of chloroethanoic acid freezes at −0.207 °C. Find $i$, $\alpha$ and $K_a$. ($K_f=1.86$ K kg mol$^{-1}$; take molarity = molality.)*

Calculated $\Delta T_f=1.86\times0.100=0.186$ K, so $i=\dfrac{0.207}{0.186}=$ **1.11** [1]

$\ce{HA <=> H+ + A-}$, so $n=2$ and $\alpha=i-1=$ **0.113** [½]

$K_a=\dfrac{C\alpha^2}{1-\alpha}$ [½]

$=\dfrac{0.100\times(0.113)^2}{0.887}=$ **$1.4\times10^{-3}$** [1]
:::

Equal amounts of ethanoic, trichloroethanoic and trifluoroethanoic acid lower the freezing point of water in that *increasing* order. Fluorine pulls electrons hardest and helps $\ce{H+}$ leave: most ions, largest fall.

```ng-numerical
id: ka-from-freezing
title: Ka from i, fresh numbers
question: For a {{c}} M solution of a weak acid HA, the van't Hoff factor is {{i}}. Find $K_a$. Give the answer in units of 10⁻³.
var: c | 0.05 | 0.20 | 0.05
var: i | 1.06 | 1.16 | 0.02
let: a = i-1
answer: 1000*c*a^2/(1-a)
dp: 2
tol: 3
step: $\alpha=i-1={{a:2}}$
step: $K_a=\dfrac{C\alpha^2}{1-\alpha}=\dfrac{ {{c:2}}\times({{a:2}})^2}{ {{1-a:2}} }$
step: $K_a=$ **{{1000*c*a^2/(1-a):2}} × 10⁻³**
```

**In one breath:** For a weak acid α = i − 1, and K<sub>a</sub> = Cα²/(1 − α): a freezing point tells you how strong the acid is.
