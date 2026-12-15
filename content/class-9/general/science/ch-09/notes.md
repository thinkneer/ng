# Ch 9 · Atomic Foundations of Matter

Book: NCERT *Exploration*, Grade 9, Chapter 9 ([ncert.nic.in](https://ncert.nic.in/textbook.php)). Do the book's activities with your teacher; this guide explains the ideas behind them.

Water from a river, a borewell and the sea looks different and tastes different. Purify each one and split it, and every sample gives hydrogen and oxygen in exactly the same ratio by mass. Burn a candle and it seems to vanish, yet nothing is lost. Two simple laws lie behind these facts, and a third idea, that matter is made of [[atoms|atom]], explains both. This chapter goes from those laws to how atoms join (by sharing or by passing electrons), how to write formulas, and how to find the mass of a molecule.

:::tip You need from earlier
- **Electrons in shells and the octet** (Ch 8, Journey Inside the Atom): K holds 2, L holds 8; 8 in the outer shell (2 if only K) is stable.
- **Electronic configuration of the first 18 elements** (Ch 8): e.g. Na 2, 8, 1 and Cl 2, 8, 7.
- **Elements, compounds and mixtures** (Ch 5, Exploring Mixtures; Grade 8 *Curiosity*): a compound has fixed composition, a mixture does not.
- **Physical and chemical changes** (Grade 7 *Curiosity*): baking soda + vinegar gives carbon dioxide.
:::

## Does mass change in a change?

Weigh 50 mL of water and a spoon of salt together on a digital balance, then stir until the salt dissolves. The reading does not change. Tear a sheet of paper into bits: same mass. **In physical changes, mass stays the same.**

Now a chemical change. Put vinegar in a flask and baking soda in a balloon, weigh both, then tip the soda in. It fizzes (brisk **[[effervescence|effervescence]]**) and, if the flask is open, the reading **drops**. Has mass disappeared? Repeat with the balloon **tied over the mouth of the flask**: the gas blows up the balloon and the reading **stays the same**. In the open flask, the carbon dioxide simply escaped into the air.

<figure class="fig" id="closed-flask">
<svg viewBox="0 0 320 170" role="img" aria-label="Two flasks on balances: the open flask loses gas and reads less; the flask with a balloon tied on traps the gas and reads the same" fill="none" stroke="currentColor" stroke-width="1.5">
<path d="M20,140 H140 V152 H20 Z M180,140 H300 V152 H180 Z"/>
<path d="M66,60 V80 L46,138 H114 L94,80 V60" class="u"/>
<path d="M50,128 H110" stroke-dasharray="3 3"/>
<path d="M80,52 Q74,40 82,30 M88,50 Q94,38 86,26" stroke-dasharray="2 3"/>
<text x="56" y="20" font-size="11" fill="currentColor" stroke="none">gas escapes</text>
<text x="46" y="166" font-size="11" fill="currentColor" stroke="none">reading falls</text>
<path d="M226,60 V80 L206,138 H274 L254,80 V60" class="u"/>
<path d="M210,128 H270" stroke-dasharray="3 3"/>
<ellipse cx="240" cy="36" rx="22" ry="24" class="uf" fill-opacity="0.3"/>
<path d="M232,58 H248"/>
<text x="150" y="30" font-size="11" fill="currentColor" stroke="none">gas trapped</text>
<text x="202" y="166" font-size="11" fill="currentColor" stroke="none">reading same</text>
</svg>
<figcaption>Open flask (left): the carbon dioxide leaves and the balance reads less. Closed flask with a balloon (right): nothing leaves, so the mass is the same before and after.</figcaption>
</figure>

```ng-explain
id: why-open-flask-lighter
prompt: In three lines, explain why the open flask of vinegar and baking soda weighs less after the reaction but the flask with a balloon tied on does not.
lines: 3
```

**In one breath:** Mass does not change in physical changes. In a chemical change it seems to fall only when a gas escapes; in a closed flask the mass before and after is the same.

## Law of conservation of mass

These experiments show a rule that holds for **every** chemical reaction: matter is neither created nor destroyed in a chemical reaction, so **total mass of reactants = total mass of products**. This is the [[law of conservation of mass|law-of-conservation-of-mass]], stated by **Antoine Lavoisier** in 1789, often called the father of modern chemistry.

Mix clear solutions of sodium sulfate and barium chloride and a white [[precipitate|precipitate]] of barium sulfate appears, with sodium chloride left in solution. No gas forms, so even an open flask shows the same total mass before and after.

:::formula Law of conservation of mass
mass of reactants $=$ mass of products

Count **every** product, especially gases. If a gas escapes, do the reaction in a closed vessel.
:::

:::skeleton Worked example: checking the law
**Given:** 5.0 g calcium carbonate + 3.65 g hydrochloric acid in a closed flask give 2.2 g carbon dioxide, 0.9 g water and 5.55 g calcium chloride
**To find:** whether the law holds
**Reactants:** $5.0+3.65=8.65$ g · 1 mark
**Products:** $2.2+0.9+5.55=8.65$ g · 1 mark
**Answer:** $\boxed{8.65\ \text{g}=8.65\ \text{g}}$: mass is conserved · 1 mark
:::

:::tip "It vanished"
Burning ethanol or a candle leaves nothing in the dish, but the law still holds: the products (carbon dioxide, water vapour) went into the air. Never say mass was destroyed.
:::

```ng-video
id: video-conservation-of-mass
title: The law of conservation of mass
youtube: https://www.youtube.com/watch?v=2S6e11NBwiw
channel: TED-Ed
note: After watching, write on paper in three lines how Lavoisier showed that mass is not lost when something burns, and why a sealed vessel mattered.
```

```ng-numerical
id: mass-conserved
title: Quick check: the missing product
question: {{a}} g of magnesium burns completely in {{b}} g of oxygen. What mass of magnesium oxide forms?
var: a | 1.2 | 6 | 1.2
var: b | 0.8 | 4 | 0.8
answer: a+b
unit: g
dp: 1
step: Mass of products = mass of reactants
step: $m=\;{{a}}+{{b}}=$ **{{a+b:1}} g**
```

**In one breath:** In every chemical reaction the total mass of reactants equals the total mass of products (Lavoisier, 1789). Apparent losses are gases that escaped.

## Law of constant proportions

Can hydrogen and oxygen form water in any ratio? No. Purified water from a river, a borewell or the ocean always holds hydrogen and oxygen in the mass ratio **1 : 8**: split 9 g of water and you always get 1 g of hydrogen and 8 g of oxygen. **Joseph Proust** found this for compound after compound (he studied copper carbonate made in different ways), giving the [[law of constant proportions|law-of-constant-proportions]], also called the law of definite proportions or Proust's law.

:::formula Law of constant proportions
In a compound, the elements are always combined in the **same fixed ratio by mass**, whatever its source or method of preparation.

Water H : O $=1:8$ · carbon dioxide C : O $=3:8$ · magnesium oxide Mg : O $=3:2$
:::

Ancient painters across many civilisations used a red pigment from rocks, called *hingula* in India and cinnabar in Latin and English. Heating it gives mercury and sulfur in the same percentages every time (about 86 % and 14 %), whichever mine it came from. A **mixture** obeys no such law: salt water can be weak or strong.

:::skeleton Worked example: using a fixed ratio
**Given:** carbon dioxide has C : O $=3:8$ by mass; 15 g carbon burns completely
**To find:** oxygen used and carbon dioxide formed
**Oxygen:** $15\times\dfrac83=40$ g · 1 mark
**Carbon dioxide:** $15+40$ (conservation of mass) · 1 mark
**Answer:** $\boxed{40\ \text{g O},\ 55\ \text{g CO}_2}$ · 1 mark
:::

:::tip Same ratio, different numbers
4 : 1 and 8 : 2 are the **same** ratio. Two students who made copper oxide with these mass ratios both support the law.
:::

```ng-numerical
id: water-ratio
title: Quick check: splitting water
question: Water always contains hydrogen and oxygen in the mass ratio 1 : 8. How much oxygen is obtained when {{w}} g of pure water is decomposed?
var: w | 9 | 90 | 9
answer: w*8/9
unit: g
dp: 0
step: Oxygen is 8 parts out of 9: $\dfrac89\times{{w}}$
step: $m_\text{O}=$ **{{w*8/9:0}} g**
```

**In one breath:** A compound always has its elements in the same ratio by mass, whatever its source (Proust). Water is always H : O = 1 : 8; mixtures have no fixed ratio.

## Dalton's atomic theory

Why should mass be conserved, and why fixed ratios? In 1808 **John Dalton**, a teacher in Manchester, explained both with a few [[postulates|postulate]] (basic assumptions accepted as true, from which other ideas follow):

```ng-steps
id: dalton-postulates
title: Dalton's postulates
step: **All matter is made of tiny particles called atoms**, which take part in chemical reactions.
step: **Atoms cannot be divided, created or destroyed** in a chemical reaction.
step: **Atoms of one element are identical** in mass and chemical properties.
step: **Atoms of different elements differ** in mass and chemical properties.
step: **Atoms combine in small whole-number ratios** to form compounds.
step: **In a given compound, the relative number and kinds of atoms are fixed.**
```

Postulate 2 explains conservation of mass: in a reaction atoms only **rearrange**, so the same atoms (and the same mass) are there at the end. Postulates 3, 5 and 6 explain constant proportions: every water molecule has the same atoms, so every sample has the same mass ratio. When magnesium burns to white magnesium oxide, magnesium atoms simply join oxygen atoms.

```ng-mnemonic
id: dalton-two-laws
title: Which postulate explains which law?
trick: **"Not made, not lost"** and **"Same team every time"**
meaning: Atoms are **not made, not lost** in a reaction → law of conservation of mass.
meaning: A compound always has the **same team** of atoms in the same numbers → law of constant proportions.
prompt: Which of Dalton's ideas explains the law of conservation of mass?
```

```ng-explain
id: dalton-explains
prompt: In three lines, use Dalton's postulates to explain why 18 g of water always splits into 2 g of hydrogen and 16 g of oxygen.
lines: 3
```

**In one breath:** Dalton (1808) said matter is made of indivisible atoms that are neither made nor destroyed in reactions and combine in fixed whole-number ratios. That explains both laws of chemical combination.

## How atoms combine

Atoms join to form [[molecules|molecule]]. A molecule is an electrically neutral group of **two or more atoms** that can exist on its own and shows the properties of the substance. Two hydrogen atoms make a hydrogen molecule $\ce{H2}$; one hydrogen and one chlorine atom make a hydrogen chloride molecule $\ce{HCl}$. Helium and the other noble gases exist as single atoms because their atoms are already stable.

Why join at all? An atom with fewer than 8 [[valence electrons|valence-electron]] (fewer than 2 if K is its only shell) can reach a stable [[octet|octet]] in two ways:

- **share** electrons with another atom, or
- **transfer** electrons: give some away or take some.

Either way the joined atoms have **less energy** than the separate atoms, so the arrangement is more stable. The force that holds atoms together is a [[chemical bond|chemical-bond]].

```ng-video
id: video-how-atoms-bond
title: How atoms bond
youtube: https://www.youtube.com/watch?v=NgD9yHSJ29I
channel: TED-Ed
note: Pause after the sharing part and after the giving-away part. Draw one shared pair (H₂) and one transfer (Na → Cl) on paper, marking which electrons move.
```

```ng-fill
id: share-or-transfer
title: Quick check: what does each atom need?
cols: Atom (configuration) | Needs
row: H (1) | [[1 more electron]]
row: O (2, 6) | [[2 more electrons]]
row: Na (2, 8, 1) | [[to lose 1 electron]]
row: Cl (2, 8, 7) | [[1 more electron]]
row: Ne (2, 8) | [[nothing: stable]]
```

**In one breath:** A molecule is a neutral group of atoms that can exist alone. Atoms bond to reach a stable octet (duplet for H) by sharing or transferring electrons; the force holding them is a chemical bond.

## Covalent bonds: sharing electrons

**Molecules of elements.** Hydrogen has one electron and needs two. Two hydrogen atoms each put one electron into a **shared pair** that both nuclei attract: $\ce{H-H}$. A bond made by a shared pair of electrons is a [[covalent bond|covalent-bond]]; one shared pair is a **single bond**. Chlorine (2, 8, 7) needs one electron, so two chlorine atoms share one pair: $\ce{Cl-Cl}$. Oxygen (2, 6) needs two, so two oxygen atoms share **two pairs**, a [[double bond|double-bond]]: $\ce{O=O}$.

**Molecules of compounds.** Hydrogen and chlorine each need one electron, so they share one pair: $\ce{H-Cl}$. Oxygen needs two electrons but hydrogen can give only one, so **two** hydrogen atoms each share a pair with one oxygen atom: water, $\ce{H2O}$.

```ng-figure
id: water-covalent
title: Sharing in a water molecule
svg:
<svg viewBox="0 0 320 180" role="img" aria-label="Dot and cross diagram of water: an oxygen circle overlaps two hydrogen circles; each overlap holds one dot and one cross; two lone pairs of dots sit at the bottom of the oxygen circle" fill="none" stroke="currentColor" stroke-width="1.5">
<circle cx="160" cy="100" r="40" class="u"/>
<circle cx="112" cy="72" r="24"/>
<circle cx="208" cy="72" r="24"/>
<circle cx="125" cy="78" r="3" fill="currentColor"/>
<path d="M130,82 l6,6 M136,82 l-6,6" stroke-width="1.6"/>
<circle cx="195" cy="78" r="3" fill="currentColor"/>
<path d="M184,82 l6,6 M190,82 l-6,6" stroke-width="1.6"/>
<circle cx="140" cy="131" r="3" fill="currentColor"/><circle cx="148" cy="136" r="3" fill="currentColor"/>
<circle cx="172" cy="136" r="3" fill="currentColor"/><circle cx="180" cy="131" r="3" fill="currentColor"/>
<text x="152" y="108" font-size="16" fill="currentColor" stroke="none">O</text>
<text x="76" y="56" font-size="14" fill="currentColor" stroke="none">H</text>
<text x="234" y="56" font-size="14" fill="currentColor" stroke="none">H</text>
<text x="40" y="172" font-size="11" fill="currentColor" stroke="none">• electron of O    × electron of H</text>
</svg>
caption: Each overlap is one shared pair (a single bond). Oxygen ends with 8 outer electrons, each hydrogen with 2.
part: 130, 84 | Shared pair (O–H) | One electron from O, one from H: a single covalent bond.
part: 190, 84 | Shared pair (O–H) | The second single bond; water is H–O–H.
part: 176, 134 | Lone pairs on oxygen | Four of oxygen's own electrons that are not shared.
```

```ng-draw
id: draw-water
title: Draw the dot-and-cross diagram of a water molecule
svg: ref: notes#water-covalent
time: 3
```

**Naming covalent compounds.** Use prefixes for the number of atoms: mono (1), di (2), tri (3), tetra (4), penta (5), hexa (6). The first element keeps its name (no "mono"); the second ends in **-ide**. Drop the prefix's last "a" or "o" before a vowel: carbon **monoxide** CO, dinitrogen **tetroxide** $\ce{N2O4}$, dinitrogen **pentoxide** $\ce{N2O5}$; keep "i": carbon **dioxide** $\ce{CO2}$, sulfur **trioxide** $\ce{SO3}$. So $\ce{CS2}$ is carbon disulfide, $\ce{PCl3}$ phosphorus trichloride, $\ce{SF6}$ sulfur hexafluoride. With hydrogen first, no prefix: $\ce{H2S}$ is hydrogen sulfide. Some keep common names: $\ce{H2O}$ water, $\ce{NH3}$ ammonia.

```ng-mnemonic
id: prefix-ladder
title: Prefixes 1 to 6
trick: **"My Dog Tried To Pick Hay"**
meaning: **M**ono 1, **D**i 2, **T**ri 3, **T**etra 4, **P**enta 5, **H**exa 6.
prompt: What prefix means 5 atoms in a covalent name?
```

```ng-fill
id: covalent-names
title: Quick check: name it
cols: Formula | Name
row: $\ce{CO2}$ | [[carbon dioxide]]
row: $\ce{NO2}$ | [[nitrogen dioxide]]
row: $\ce{SF6}$ | [[sulfur hexafluoride]]
row: $\ce{PCl3}$ | [[phosphorus trichloride]]
row: $\ce{CO}$ | [[carbon monoxide]]
```

**In one breath:** A covalent bond is a shared pair of electrons: one pair a single bond (H–H, Cl–Cl, H–Cl, H–O–H), two pairs a double bond (O=O). Covalent compounds are named with prefixes and an -ide ending.

## Ionic bonds: transferring electrons

Atoms with **fewer than four** valence electrons usually **give them away**; atoms with **more than four** usually gain (or share) electrons. Sodium (2, 8, 1) loses its one outer electron: 11 protons and now 10 electrons, so it carries a charge of $+1$, a sodium **[[cation|cation]]** $\ce{Na+}$. Chlorine (2, 8, 7) gains that electron: 17 protons and 18 electrons, a chloride **[[anion|anion]]** $\ce{Cl-}$. Cations and anions together are called [[ions|ion]]. Sulfur (2, 8, 6) gains two electrons and becomes $\ce{S^2-}$.

```ng-steps
id: nacl-formation
title: How sodium chloride forms
svg:
<svg viewBox="0 0 340 160" role="img" aria-label="A sodium atom gives its single outer electron to a chlorine atom; the sodium becomes Na plus, the chlorine Cl minus, and the two ions attract" fill="none" stroke="currentColor" stroke-width="1.5">
<circle cx="70" cy="70" r="30"/>
<text x="58" y="76" font-size="15" fill="currentColor" stroke="none">Na</text>
<circle cx="100" cy="70" r="4" fill="#E0B400" stroke="none"/>
<circle cx="250" cy="70" r="36" class="u"/>
<text x="240" y="76" font-size="15" fill="currentColor" stroke="none">Cl</text>
<g fill="currentColor" stroke="none"><circle cx="250" cy="34" r="3"/><circle cx="276" cy="45" r="3"/><circle cx="286" cy="70" r="3"/><circle cx="276" cy="95" r="3"/><circle cx="250" cy="106" r="3"/><circle cx="224" cy="95" r="3"/><circle cx="224" cy="45" r="3"/></g>
<g data-step="1"><path class="flow u" d="M106,64 Q160,28 212,62"/><text x="140" y="30" font-size="11" fill="currentColor" stroke="none">1 electron</text></g>
<g data-step="2"><text x="50" y="128" font-size="15" fill="currentColor" stroke="none">Na⁺ (2, 8)</text><text x="222" y="134" font-size="15" fill="currentColor" stroke="none">Cl⁻ (2, 8, 8)</text><circle cx="214" cy="70" r="4" fill="#E0B400" stroke="none"/></g>
<g data-step="3"><path d="M120,150 H210 M120,150 l8,-5 M120,150 l8,5 M210,150 l-8,-5 M210,150 l-8,5" stroke-width="2"/><text x="132" y="144" font-size="11" fill="currentColor" stroke="none">attraction</text></g>
</svg>
step: **Sodium (2, 8, 1) gives its one outer electron to chlorine (2, 8, 7).**
step: **Both now have an octet:** sodium becomes $\ce{Na+}$ (11 p, 10 e) and chlorine becomes $\ce{Cl-}$ (17 p, 18 e).
step: **Opposite charges attract:** this electrostatic attraction is the ionic bond in $\ce{NaCl}$.
```

The electrostatic attraction between oppositely charged ions is an [[ionic bond|ionic-bond]]. Ionic compounds do not form single molecules. The ions stack in a huge repeating 3-D pattern, a crystal: in sodium chloride each $\ce{Na+}$ is surrounded by six $\ce{Cl-}$ and each $\ce{Cl-}$ by six $\ce{Na+}$. Drawn with ions as points, this pattern is the [[crystal lattice|crystal-lattice]].

<figure class="fig" id="nacl-lattice">
<svg viewBox="0 0 300 160" role="img" aria-label="A flat slice of the sodium chloride crystal: large chloride ions and small sodium ions alternate in rows and columns" fill="none" stroke="currentColor" stroke-width="1.2">
<path d="M40,30 H260 M40,70 H260 M40,110 H260 M40,30 V110 M95,30 V110 M150,30 V110 M205,30 V110 M260,30 V110" stroke-dasharray="3 3"/>
<g class="uf" fill-opacity="0.45"><circle cx="40" cy="30" r="13"/><circle cx="150" cy="30" r="13"/><circle cx="260" cy="30" r="13"/><circle cx="95" cy="70" r="13"/><circle cx="205" cy="70" r="13"/><circle cx="40" cy="110" r="13"/><circle cx="150" cy="110" r="13"/><circle cx="260" cy="110" r="13"/></g>
<g fill="#E0B400" stroke="none"><circle cx="95" cy="30" r="7"/><circle cx="205" cy="30" r="7"/><circle cx="40" cy="70" r="7"/><circle cx="150" cy="70" r="7"/><circle cx="260" cy="70" r="7"/><circle cx="95" cy="110" r="7"/><circle cx="205" cy="110" r="7"/></g>
<text x="40" y="148" font-size="11" fill="currentColor" stroke="none">large: Cl⁻   small (yellow): Na⁺</text>
</svg>
<figcaption>One flat layer of the NaCl crystal. In 3-D, layers above and below complete six neighbours of opposite charge around every ion.</figcaption>
</figure>

**Naming ionic compounds.** Cation first, then anion. Simple anions end in **-ide** (chloride, oxide, sulfide). Metals usually form cations and non-metals anions: sodium chloride, calcium oxide, magnesium sulfide. Some ions are groups of atoms with one overall charge, [[polyatomic ions|polyatomic-ion]]; their names usually do not end in -ide. The charge number is the ion's [[valency|valency]].

```ng-video
id: video-types-of-chemical-bonds
title: Atomic Hook-Ups - Types of Chemical Bonds: Crash Course Chemistry #22
youtube: https://www.youtube.com/watch?v=QXT4OVM4vXI
channel: CrashCourse
audience: admin
note: Goes beyond Class 9 (polar bonds, metallic bonds). Afterwards list on paper the two bond types this chapter needs and one compound of each.
```

```ng-fill
id: ion-table
title: Ions to know (charge = valency)
cols: Ion | Formula
row: Sodium, potassium, silver | [[Na⁺, K⁺, Ag⁺]]
row: Calcium, magnesium, zinc | [[Ca²⁺, Mg²⁺, Zn²⁺]]
row: Aluminium | [[Al³⁺]]
row: Ferrous / ferric | [[Fe²⁺ / Fe³⁺]]
row: Cuprous / cupric | [[Cu⁺ / Cu²⁺]]
row: Oxide, sulfide | [[O²⁻, S²⁻]]
row: Hydroxide, nitrate | [[OH⁻, NO₃⁻]]
row: Hydrogencarbonate | [[HCO₃⁻]]
row: Carbonate, sulfate | [[CO₃²⁻, SO₄²⁻]]
row: Ammonium | [[NH₄⁺]]
```

```ng-mnemonic
id: ferrous-ferric
title: Ferrous or ferric? Cuprous or cupric?
trick: **"-ous is less, -ic is big"**
meaning: The **-ous** ion has the **smaller** charge: ferrous Fe²⁺, cuprous Cu⁺.
meaning: The **-ic** ion has the **bigger** charge: ferric Fe³⁺, cupric Cu²⁺.
prompt: Which has the bigger charge, the ferrous or the ferric ion?
```

**In one breath:** Metals lose outer electrons to become cations and non-metals gain them to become anions; the attraction between them is an ionic bond. Ionic compounds form crystals, not molecules, and are named cation first, anion second.

## Writing chemical formulae

You could work out every formula from electrons, but the **criss-cross method** is quicker.

**Covalent compounds:** write the symbols, write each element's valency below it, and cross the valencies over as subscripts (a 1 is not written). H (1) and Cl (1) → $\ce{HCl}$; H (1) and S (2) → $\ce{H2S}$; C (4) and Cl (1) → $\ce{CCl4}$.

**Ionic compounds:** write the cation then the anion with their charges below, cross only the **numbers**, and divide by any common factor so the formula shows the simplest ratio. Charges are not shown in the final formula.

<figure class="fig" id="criss-cross">
<svg viewBox="0 0 320 130" role="img" aria-label="Criss-cross for aluminium oxide: Al with 3 plus below and O with 2 minus below; arrows cross so the 3 goes to oxygen and the 2 goes to aluminium, giving Al2O3" fill="none" stroke="currentColor" stroke-width="1.5">
<text x="40" y="40" font-size="22" fill="currentColor" stroke="none">Al</text>
<text x="130" y="40" font-size="22" fill="currentColor" stroke="none">O</text>
<text x="44" y="96" font-size="16" fill="currentColor" stroke="none">3+</text>
<text x="132" y="96" font-size="16" fill="currentColor" stroke="none">2−</text>
<path d="M62,84 L128,50" class="u" stroke-width="2"/><path d="M120,50 L130,49 L125,58" class="u" stroke-width="2"/>
<path d="M134,84 L66,50" class="u" stroke-width="2"/><path d="M64,58 L62,49 L72,50" class="u" stroke-width="2"/>
<path d="M175,62 H205 M198,56 L206,62 L198,68" stroke-width="2"/>
<text x="220" y="70" font-size="24" fill="currentColor" stroke="none">Al₂O₃</text>
<text x="210" y="104" font-size="11" fill="currentColor" stroke="none">2(+3) + 3(−2) = 0</text>
</svg>
<figcaption>Criss-cross: aluminium's 3 becomes oxygen's subscript and oxygen's 2 becomes aluminium's. Check: the charges add to zero.</figcaption>
</figure>

$\ce{Ca^2+}$ and $\ce{Cl-}$ → $\ce{CaCl2}$. $\ce{Mg^2+}$ and $\ce{O^2-}$ → $\ce{Mg2O2}$ → divide by 2 → $\ce{MgO}$. With a polyatomic ion, put **brackets** round it when there are two or more of it: $\ce{Mg^2+}$ and $\ce{OH-}$ → $\ce{Mg(OH)2}$; $\ce{Al^3+}$ and $\ce{SO4^2-}$ → $\ce{Al2(SO4)3}$. When there is only one, no brackets: $\ce{CaCO3}$.

```ng-steps
id: criss-cross-steps
title: Criss-cross in four moves
step: **Write the symbols:** cation first, then anion (e.g. Al and SO₄).
step: **Write the charge numbers below:** Al 3, SO₄ 2.
step: **Cross the numbers over as subscripts:** Al₂(SO₄)₃; brackets because there are three sulfate ions.
step: **Simplify and check:** divide by any common factor; total charge $2(+3)+3(-2)=0$.
```

:::tip Brackets matter
Aluminium hydroxide is $\ce{Al(OH)3}$, not $\ce{AlOH3}$. Without brackets the 3 multiplies only the H.
:::

```ng-fill
id: formula-check
title: Quick check: write the formula
cols: Ions | Formula
row: K⁺ and CO₃²⁻ | [[K₂CO₃]]
row: Fe³⁺ and OH⁻ | [[Fe(OH)₃]]
row: Ca²⁺ and Br⁻ | [[CaBr₂]]
row: NH₄⁺ and Cl⁻ | [[NH₄Cl]]
row: Al³⁺ and NO₃⁻ | [[Al(NO₃)₃]]
row: Cu⁺ and O²⁻ | [[Cu₂O]]
```

**In one breath:** Cross the valencies (covalent) or charge numbers (ionic) over as subscripts, cut to the simplest ratio and bracket any polyatomic ion that appears more than once. The charges in an ionic formula always add up to zero.

## Ionic and covalent compounds behave differently

Test camphor, salt, copper sulfate, sugar and naphthalene for solubility in water, kerosene and petrol, and test whether they conduct electricity with a battery, bulb and two electrodes. The results sort them into two families.

```ng-compare
id: ionic-vs-covalent
title: Ionic vs covalent compounds
cols: Ionic | Covalent
row: Bond | electron transfer | electron sharing
row: Units | ions in a crystal | molecules
row: Water | usually dissolve | most do not
row: Kerosene, petrol | do not dissolve | most dissolve
row: Solid conducts? | no | no
row: In water or molten | conducts | does not
row: Melting point | high | low
row: Examples | NaCl, CuSO₄ | camphor, sugar
```

Solid salt does not conduct because its ions are held in fixed places. Dissolve it in water (or melt it) and the ions are free to move, so a current flows. Sugar dissolves in water but gives no ions, so its solution does not conduct. The strong attraction between ions also explains why ionic compounds have high melting and boiling points.

:::tip Dissolves is not conducts
Sugar dissolves in water but its solution does not conduct. Conducting needs free **ions**, not just a solution.
:::

```ng-explain
id: why-salt-conducts
prompt: In three lines, explain why solid common salt does not conduct electricity but salt water does, while sugar water does not.
lines: 3
```

**In one breath:** Ionic compounds dissolve in water, conduct when dissolved or molten (ions free to move) and melt at high temperatures. Covalent compounds usually dissolve in kerosene or petrol, do not conduct and melt at low temperatures.

## In the lab: conservation of mass in a closed flask

A practical-record write-up of the book's balloon experiment.

- **Aim:** to show that mass is conserved in a chemical reaction.
- **Materials:** a 100 mL conical flask, a balloon, thread, about 20 mL vinegar (or lemon juice), about 2 g baking soda, a digital balance.
- **Method:** pour the vinegar into the flask; put the baking soda inside the balloon; tie the balloon over the mouth of the flask without letting the soda fall in; weigh the whole set-up. Lift the balloon so the soda drops into the vinegar. When the fizzing stops, weigh again.
- **Observation:** brisk effervescence; the balloon inflates. Sample readings:

```ng-fill
id: mass-lab-table
title: Observation table
cols: Reading | Mass (g)
row: Before mixing | 118.42
row: After mixing (balloon on) | [[118.42]]
row: Open flask, after gas escaped | [[less: about 117.4]]
```

- **Result:** the mass before and after is the same (a change of ±0.01 g in the last digit is measuring error), so mass is conserved. In an open flask the reading falls only because carbon dioxide escapes.
- **Precautions:** tie the balloon tightly; keep the flask and balloon together on the balance; zero (tare) the balance first; wipe the outside dry.

**In one breath:** With the gas trapped in a balloon, the reading is the same before and after the reaction: mass is conserved. Open the flask and the escaping carbon dioxide makes it look lighter.

## Molecular mass and formula unit mass

Atomic masses are given in **u** (unified atomic mass units): H = 1 u, C = 12 u, N = 14 u, O = 16 u, Na = 23 u, Mg = 24 u, Al = 27 u, S = 32 u, Cl = 35.5 u, K = 39 u, Ca = 40 u.

The [[molecular mass|molecular-mass]] of a covalent compound is the **sum of the masses of all the atoms in one molecule**. Ionic compounds have no molecules, so we use the **[[formula unit|formula-unit]]**, the simplest whole-number group of ions, and add up its atoms to get the **formula unit mass**.

:::formula Molecular mass and formula unit mass
mass $=\sum$ (atomic mass × number of atoms)

Multiply everything inside a bracket by the subscript outside it. Unit: u.
:::

:::skeleton Worked example: molecular mass of sulfuric acid
**Given:** $\ce{H2SO4}$; H = 1 u, S = 32 u, O = 16 u
**To find:** molecular mass
**Add:** $2\times1+1\times32+4\times16$ · 1 mark
**Working:** $2+32+64$ · 1 mark
**Answer:** $\boxed{98\ \text{u}}$ · 1 mark
:::

:::skeleton Worked example: formula unit mass of ammonium sulfate
**Given:** $\ce{(NH4)2SO4}$; N = 14 u, H = 1 u, S = 32 u, O = 16 u
**To find:** formula unit mass
**Bracket first:** $\ce{NH4}=14+4=18$ u, two of them $=36$ u · 1 mark
**Sulfate:** $32+4\times16=96$ u · 1 mark
**Answer:** $\boxed{36+96=132\ \text{u}}$ · 1 mark
:::

```ng-fill
id: mass-check
title: Quick check: add the atoms
cols: Substance | Mass (u)
row: $\ce{NH3}$ | [[17]]
row: $\ce{CO2}$ | [[44]]
row: $\ce{CaCl2}$ | [[111]]
row: $\ce{Al2O3}$ | [[102]]
row: $\ce{K2SO4}$ | [[174]]
row: $\ce{C6H12O6}$ (glucose) | [[180]]
```

:::tip Molecule or formula unit?
Say **molecular mass** for covalent compounds ($\ce{H2O}$, $\ce{CO2}$) and **formula unit mass** for ionic ones ($\ce{NaCl}$, $\ce{CaCO3}$). The adding is the same.
:::

Atoms hold even more energy in their nuclei. Splitting or joining nuclei releases **nuclear energy**, used in power plants to raise steam and make electricity, and in medicine and space research. Raja Ramanna is remembered as a builder of India's nuclear energy programme.

**In one breath:** Molecular mass is the sum of atomic masses in one molecule of a covalent compound; formula unit mass is the same sum for the simplest ion group of an ionic compound. Work out brackets first.
