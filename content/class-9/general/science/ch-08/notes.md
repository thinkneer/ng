# Ch 8 · Journey Inside the Atom

Book: NCERT *Exploration*, Grade 9, Chapter 8 ([ncert.nic.in](https://ncert.nic.in/textbook.php)). Read the book's diagrams of the models beside this guide.

You, your house and the air between are all made of [[atoms|atom]], far too small to see. For two thousand years people argued about whether they could be cut any smaller. Then, in about thirty years (1897–1932), three experiments broke the atom open and found the **electron**, the **nucleus** with its **protons**, and the **neutron**. Each discovery forced a new picture of the atom. This chapter follows that story, then uses it to describe any atom with two numbers and a list of shells.

:::tip You need from earlier
- **Atoms, elements and compounds** (Grade 8 *Curiosity*).
- **Like charges repel, unlike charges attract** (Grade 8 *Curiosity*; Ch 7 on potential energy of charges).
- **Circular motion is accelerated motion** (Ch 4, Describing Motion Around Us).
- **Powers of ten**, e.g. $10^{-10}$ (Maths).
:::

## The roots of atomic theory

More than 2000 years ago, **Acharya Kanada** in India reasoned that if matter (*dravya*) is divided again and again, you finally reach particles that cannot be divided: *parmanu*. His ideas are in the *Vaisesika Sutras*. Parmanus join into pairs (dyads), threes (triads) and bigger groups to make everything, even living bodies, though he did not say in what proportions. In Greece, **Leucippus and Democritus** imagined the same and called the particles *atomos*, "uncuttable". These were ideas from thinking, not from experiments.

In 1808 **John Dalton** gave the first **scientific** atomic theory, built on experiments (the laws of chemical combination, Ch 9): matter is made of indivisible atoms, the building blocks of everything. Then the questions began. What are atoms made of? What do they look like? What makes a gold atom different from an oxygen atom?

```ng-fill
id: roots-check
title: Quick check: who said it?
cols: Idea | Thinker
row: Parmanu, the smallest particle of matter | [[Acharya Kanada]]
row: Atomos, "uncuttable" | [[Leucippus and Democritus]]
row: First theory of atoms based on experiments (1808) | [[John Dalton]]
```

**In one breath:** Kanada (parmanu) and the Greeks (atomos) imagined indivisible particles over 2000 years ago. Dalton (1808) gave the first atomic theory based on experiments.

## The electron and Thomson's model

In the late 1800s scientists found that some elements give off invisible rays and particles on their own (**[[radioactivity|radioactivity]]**), so atoms must contain smaller parts. In 1897 **J. J. Thomson** passed a high voltage through gas at very low pressure in a glass tube. Rays streamed from the cathode (−) to the anode (+): **cathode rays**. Electric and magnetic fields bent them as if they were **negatively charged particles far lighter than any atom**. They were the same whatever metal or gas he used, so they must be in **every** atom. They were named [[electrons|electron]]. An electron's charge, $-1.602\times10^{-19}$ C, is called $-1$ for convenience.

Atoms are neutral, so where is the positive charge? Thomson suggested the atom is a **sphere of positive charge with electrons scattered through it**, like plums in a pudding or seeds in a watermelon (the red pulp is the positive charge, the seeds are electrons). It was the first attempt to show how positive and negative charges balance.

<figure class="fig" id="thomson-model">
<svg viewBox="0 0 300 150" role="img" aria-label="Thomson's model: a shaded sphere of positive charge with small negative electrons scattered through it, beside a watermelon slice with seeds" fill="none" stroke="currentColor" stroke-width="1.5">
<circle cx="80" cy="72" r="54" class="uf" fill-opacity="0.2"/>
<g font-size="12" fill="currentColor" stroke="none"><text x="52" y="52">+</text><text x="92" y="44">+</text><text x="110" y="78">+</text><text x="44" y="92">+</text><text x="80" y="108">+</text><text x="66" y="74">+</text></g>
<g fill="currentColor" stroke="none"><circle cx="72" cy="48" r="4"/><circle cx="104" cy="60" r="4"/><circle cx="54" cy="72" r="4"/><circle cx="96" cy="96" r="4"/><circle cx="62" cy="102" r="4"/><circle cx="86" cy="76" r="4"/></g>
<path d="M180,120 A70,70 0 0 1 290,120 Z" fill="#C0392B" fill-opacity="0.35"/>
<path d="M180,120 A70,70 0 0 1 290,120" stroke="#2E8B3A" stroke-width="5"/>
<g fill="currentColor" stroke="none"><ellipse cx="210" cy="100" rx="2.5" ry="4"/><ellipse cx="235" cy="88" rx="2.5" ry="4"/><ellipse cx="260" cy="100" rx="2.5" ry="4"/><ellipse cx="225" cy="110" rx="2.5" ry="4"/><ellipse cx="250" cy="110" rx="2.5" ry="4"/></g>
<text x="30" y="144" font-size="11" fill="currentColor" stroke="none">positive sphere, electrons inside</text>
</svg>
<figcaption>Thomson's "plum pudding" (watermelon) model: positive charge spread through the whole atom, electrons embedded in it. Colours are only to help you see; atoms have no colour.</figcaption>
</figure>

```ng-explain
id: why-electrons-everywhere
prompt: In three lines, explain why Thomson concluded that electrons are present in the atoms of every element.
lines: 3
```

**In one breath:** Thomson (1897) found that cathode rays are light, negative particles present in all atoms: electrons. He pictured the atom as a positive sphere with electrons embedded in it, like seeds in a watermelon.

## The gold foil experiment and Rutherford's model

In 1911 **Geiger and Marsden**, working under **Ernest Rutherford**, fired a narrow beam of **alpha (α) particles** (small, positive, fast particles from radioactive elements; really helium nuclei) at gold foil only a few hundred atoms thick. If Thomson were right, the spread-out positive charge would barely nudge them. The results:

```ng-steps
id: gold-foil
title: What the alpha particles did
svg:
<svg viewBox="0 0 320 180" role="img" aria-label="Alpha particles from a source hit a thin gold foil: most pass straight through, a few are deflected at angles, and a very few bounce back" fill="none" stroke="currentColor" stroke-width="1.5">
<rect x="8" y="80" width="30" height="20" class="uf" fill-opacity="0.4"/>
<text x="4" y="118" font-size="10" fill="currentColor" stroke="none">α source</text>
<path d="M200,20 V160" stroke="#E0B400" stroke-width="4"/>
<text x="190" y="176" font-size="10" fill="currentColor" stroke="none">gold foil</text>
<g data-step="1"><path class="flow u" d="M40,84 H310 M40,90 H310 M40,96 H310"/><text x="232" y="76" font-size="10" fill="currentColor" stroke="none">most go straight</text></g>
<g data-step="2"><path class="flow u" d="M40,88 H200 L300,30 M40,92 H200 L300,150"/><text x="248" y="24" font-size="10" fill="currentColor" stroke="none">a few deflected</text></g>
<g data-step="3"><path class="flow" d="M40,90 H200 L90,40" stroke="#C0392B"/><text x="80" y="32" font-size="10" fill="currentColor" stroke="none">very few bounce back</text></g>
</svg>
step: **Most alpha particles passed straight through** the foil: most of the atom must be empty space.
step: **Some were deflected through large angles** (scattered): something small, heavy and positive repelled them.
step: **A very few bounced straight back**, which only a tiny, dense, positive centre could do. Thomson's spread-out model could not explain this.
```

Rutherford's conclusions, the **nuclear (planetary) model**:

- Most of the atom is **empty space**.
- All the positive charge and almost all the mass sit in a tiny, dense centre, the [[nucleus|nucleus]].
- Electrons **revolve around the nucleus**, like planets round the Sun.

The nucleus is about $10^5$ (one lakh) times smaller than the atom: atom about $10^{-10}$ m across, nucleus about $10^{-15}$ m. If an atom were a cricket ground 100 m wide, the nucleus would be a peppercorn at the centre.

:::formula Sizes in the atom
atom $\approx10^{-10}$ m · nucleus $\approx10^{-15}$ m · ratio $\approx10^5$

Atoms in a stack $=\dfrac{\text{thickness}}{\text{diameter of one atom}}$
:::

```ng-numerical
id: atoms-in-stack
title: Quick check: atoms in a sheet
question: A sheet of foil is {{t}} mm thick. Taking the diameter of one atom as $10^{-10}$ m, about how many atoms thick is it?
var: t | 0.01 | 0.2 | 0.01
answer: t*1e-3/1e-10
unit: atoms
dp: 0
step: Thickness $={{t}}$ mm $={{t}}\times10^{-3}$ m
step: Number $=\dfrac{ {{t}}\times10^{-3} }{10^{-10}}\approx$ **{{t*1e-3/1e-10:0}}** atoms
```

```ng-video
id: watch-gold-foil
title: Rutherford's gold foil experiment
youtube: https://www.youtube.com/watch?v=WEPMwhNsLbU
channel: Free Animated Education
note: Pause after the first alpha particles hit the foil and predict what happens next. Then draw the foil, the nucleus and three alpha paths (straight, deflected, bounced back) and write what each one proves.
```

**In one breath:** In the gold foil experiment most alpha particles went straight through, some were deflected and a few bounced back. So Rutherford said the atom is mostly empty space with a tiny, dense, positive nucleus and electrons revolving round it.

## Limits of Rutherford's model, and the proton

Rutherford's model had a fatal flaw. An electron moving in a circle is always changing direction, so it is **accelerating**, and an accelerating charge should **lose energy**. It would spiral inward and crash into the nucleus in a tiny fraction of a second. Atoms would collapse, and nothing could exist. But matter is stable, so the model was incomplete.

Rutherford also showed that the nucleus's positive charge comes from particles he named [[protons|proton]]: much heavier than electrons, with a charge equal and opposite to an electron's ($+1$). A neutral atom has **as many protons as electrons**: helium 2 and 2, sodium 11 and 11.

```ng-fill
id: neutral-check
title: Quick check: neutral atoms
cols: Atom | Protons | Electrons
row: Hydrogen | 1 | [[1]]
row: Carbon | [[6]] | 6
row: Sodium | 11 | [[11]]
row: Chlorine | [[17]] | 17
```

**In one breath:** Rutherford's model could not explain why orbiting electrons do not lose energy and fall into the nucleus. The nucleus holds protons (+1, heavy), and a neutral atom has equal numbers of protons and electrons.

## Bohr's model

In 1913 **Niels Bohr** fixed the stability problem with a bold new rule:

- Electrons move only in certain **fixed circular orbits** called **shells**, **energy levels** or **stationary states**, named **K, L, M, N…** or $n=1,2,3,4\ldots$
- **In an allowed shell an electron does not lose energy**, though it keeps moving. That is why the atom does not collapse.
- The K shell ($n=1$) is closest to the nucleus and has the **least energy**; energy rises outward.
- An electron jumps to another shell only by **absorbing or giving out exactly** the energy difference between the two levels.
- Each shell can hold only a certain number of electrons.

```ng-figure
id: bohr-sodium
title: Bohr model of a sodium atom
svg:
<svg viewBox="0 0 320 200" role="img" aria-label="Bohr model of sodium: a nucleus at the centre, three circular shells K, L and M, with two electrons on K, eight on L and one on M" fill="none" stroke="currentColor" stroke-width="1.5">
<circle cx="140" cy="100" r="14" class="uf" fill-opacity="0.5"/>
<circle cx="140" cy="100" r="32"/>
<circle cx="140" cy="100" r="56"/>
<circle cx="140" cy="100" r="80" stroke-dasharray="4 3"/>
<g fill="currentColor" stroke="none"><circle cx="172" cy="100" r="4"/><circle cx="108" cy="100" r="4"/>
<circle cx="196" cy="100" r="4"/><circle cx="179.6" cy="139.6" r="4"/><circle cx="140" cy="156" r="4"/><circle cx="100.4" cy="139.6" r="4"/><circle cx="84" cy="100" r="4"/><circle cx="100.4" cy="60.4" r="4"/><circle cx="140" cy="44" r="4"/><circle cx="179.6" cy="60.4" r="4"/></g>
<circle cx="140" cy="20" r="5" fill="#E0B400" stroke="none"/>
<g font-size="11" fill="currentColor" stroke="none"><text x="152" y="144">K</text><text x="160" y="168">L</text><text x="168" y="190">M</text></g>
<text x="236" y="70" font-size="11" fill="currentColor" stroke="none">11 p, 12 n</text>
<text x="236" y="170" font-size="11" fill="currentColor" stroke="none">2, 8, 1</text>
</svg>
caption: Sodium (Z = 11): K holds 2, L holds 8, M has 1 valence electron.
part: 140, 100 | Nucleus | 11 protons and 12 neutrons; almost all the mass.
part: 108, 100 | K shell (n = 1) | Closest and lowest energy; full with 2 electrons.
part: 196, 100 | L shell (n = 2) | Holds up to 8; full here.
part: 140, 20 | Valence electron (M shell) | One electron in the outermost shell, lost easily: valency 1.
```

```ng-draw
id: draw-bohr
title: Draw the Bohr model of sodium (or any of the first 18 elements)
svg: ref: notes#bohr-sodium
time: 3
```

Why K and not A? An X-ray scientist, Charles Barkla, named his first X-ray line K to leave room for earlier letters; Bohr used the same letters for shells. Later even Bohr's model needed improving; today's model pictures electrons as **clouds** where they are likely to be found.

```ng-compare
id: rutherford-vs-bohr
title: Rutherford vs Bohr
cols: Rutherford (1911) | Bohr (1913)
row: Nucleus | tiny, dense, positive | same
row: Electrons | revolve anywhere | only in fixed shells
row: Energy while orbiting | should be lost | not lost
row: Stable atom? | not explained | explained
```

**In one breath:** Bohr (1913) said electrons move only in fixed shells (K, L, M, N or n = 1, 2, 3, 4) where they lose no energy, so atoms are stable. Energy rises from K outward, and an electron jumps shells only by taking in or giving out the exact difference.

## The neutron: what makes up the mass

Hydrogen has 1 proton and helium 2, yet helium is about **four** times as heavy, not two. Something in the nucleus adds mass but no charge. In 1932 **James Chadwick** (Rutherford's student) found it: the [[neutron|neutron]], about as heavy as a proton but **neutral**. Every nucleus except ordinary hydrogen has neutrons.

```ng-fill
id: particles-table
title: The three subatomic particles
cols: Particle | Charge | Mass
row: Electron, in shells | [[−1]] | almost nothing
row: Proton, in nucleus | [[+1]] | [[about 1 u]]
row: Neutron, in nucleus | [[0]] | about 1 u
```

Light atoms have about equal protons and neutrons (carbon 6 and 6, oxygen 8 and 8); heavy atoms have many more neutrons (iron 26 p and 30 n, uranium 92 p and 146 n). Why don't the crowded protons fly apart? Neutrons space them out and add to the strong **nuclear force** that binds the nucleus. Neutrons, being uncharged, also slip easily into other nuclei, which opened the way to nuclear power. At the Bhabha Atomic Research Centre (BARC) in Mumbai, neutron beams from the Dhruva reactor are used to study materials for batteries, medicines and alloys.

```ng-mnemonic
id: model-order
title: The models in order
trick: **"Don't Touch Raw Bananas"**
meaning: **D**alton (1808, solid ball) → **T**homson (1897, pudding) → **R**utherford (1911, nucleus) → **B**ohr (1913, shells).
meaning: Then Chadwick (1932) adds the neutron.
prompt: Put the four atomic models in order.
```

**In one breath:** Chadwick (1932) found the neutron, as heavy as a proton but uncharged, in every nucleus except ordinary hydrogen. Protons and neutrons give an atom almost all its mass.

## Symbols of elements

In 1803 Dalton drew circles with marks inside as symbols. In 1813 **Berzelius** proposed letters taken from the elements' (often Latin) names. Today **IUPAC** (International Union of Pure and Applied Chemistry) approves names and symbols. The rules:

- Use the first letter, or the first two letters: H, O, C; Al, Ca, Ne.
- The **first letter is a capital, the second is small**: cobalt is Co (CO is carbon monoxide), aluminium Al (not AL).
- Sometimes the second letter is a later one: chlorine Cl, zinc Zn, magnesium Mg.
- Some come from Latin, Greek or German names: iron **Fe** (*ferrum*), copper **Cu** (*cuprum*), silver **Ag** (*argentum*), gold **Au** (*aurum*), lead **Pb** (*plumbum*), sodium **Na** (*natrium*), potassium **K** (*kalium*), mercury **Hg** (Greek *hydrargyros*), tungsten **W** (German *wolfram*).

About 118 elements are known today, some made only in laboratories. Shared symbols let scientists in every language understand each other.

```ng-fill
id: latin-symbols
title: Quick check: symbols from old names
cols: Element | Symbol
row: Sodium (natrium) | [[Na]]
row: Potassium (kalium) | [[K]]
row: Iron (ferrum) | [[Fe]]
row: Silver (argentum) | [[Ag]]
row: Gold (aurum) | [[Au]]
row: Lead (plumbum) | [[Pb]]
```

```ng-mnemonic
id: latin-hook
title: The Latin symbols
trick: **"Natty King Ferried Cups of Argent and Aura on Plum boats"**
meaning: **Na**trium sodium, **K**alium potassium, **Fe**rrum iron, **Cu**prum copper, **Ag** (argentum) silver, **Au** (aurum) gold, **Pb** (plumbum) lead.
prompt: Which element has the symbol Pb, and why?
```

**In one breath:** Symbols are one or two letters, a capital then a small letter, approved by IUPAC; some come from Latin names (Na, K, Fe, Cu, Ag, Au, Pb). They let scientists everywhere write chemistry the same way.

## Atomic number and mass number

The number of protons in an atom's nucleus is its [[atomic number|atomic-number]], $Z$. It decides **which element** an atom is and how it behaves: every atom with 6 protons is carbon. In a neutral atom, electrons $=Z$ too.

Protons and neutrons together are **[[nucleons|nucleon]]**. Their total is the [[mass number|mass-number]], $A$. Electrons are so light they are ignored.

:::formula Atomic number and mass number
$Z=$ number of protons ($=$ electrons in a neutral atom)

$A=$ protons $+$ neutrons · neutrons $=A-Z$ · written $^{A}_{Z}\text{X}$, e.g. $^{12}_{6}\text{C}$
:::

:::skeleton Worked example: particles in an atom
**Given:** an atom with $Z=26$ and $A=56$
**To find:** protons, electrons, neutrons
**Protons:** $=Z=26$; electrons $=26$ (neutral atom) · 1 mark
**Neutrons:** $A-Z=56-26$ · 1 mark
**Answer:** $\boxed{26\ p,\ 26\ e,\ 30\ n}$ (this is iron) · 1 mark
:::

:::tip Mass number is not atomic mass
Mass number is a **count** of nucleons (a whole number, no unit). Atomic mass, such as 35.5 u for chlorine, is an average mass in u.
:::

```ng-numerical
id: neutrons-fresh
title: Quick check: count the neutrons
question: An atom has atomic number {{z}} and mass number {{z*2+k}}. How many neutrons does it have?
var: z | 3 | 20 | 1
var: k | 0 | 4 | 1
answer: z+k
unit: neutrons
dp: 0
step: Neutrons $=A-Z={{z*2+k}}-{{z}}$
step: $=$ **{{z+k}}**
```

**In one breath:** Atomic number Z is the number of protons and fixes the element; mass number A is protons plus neutrons. Neutrons = A − Z, written as $^{A}_{Z}$X.

## How electrons fill the shells

**Bohr and Bury** gave three rules for arranging electrons:

:::formula Filling rules
Maximum in shell $n$: $2n^2$ → K 2, L 8, M 18, N 32

The outermost shell holds at most 8. Fill in order K, L, M, N…: a shell starts only when the one inside it is full (for the first 18 elements).
:::

The arrangement is the [[electronic configuration|electronic-configuration]]. Add one electron each time $Z$ goes up by 1:

```ng-fill
id: configurations
title: Quick check: first 18 elements
cols: Element (Z) | K, L, M
row: Hydrogen (1) | 1
row: Helium (2) | [[2]]
row: Carbon (6) | [[2, 4]]
row: Oxygen (8) | [[2, 6]]
row: Neon (10) | [[2, 8]]
row: Sodium (11) | [[2, 8, 1]]
row: Magnesium (12) | [[2, 8, 2]]
row: Aluminium (13) | [[2, 8, 3]]
row: Sulfur (16) | [[2, 8, 6]]
row: Chlorine (17) | [[2, 8, 7]]
row: Argon (18) | [[2, 8, 8]]
```

```ng-numerical
id: two-n-squared
title: Quick check: shell capacity
question: What is the greatest number of electrons that shell number $n={{n}}$ can hold?
var: n | 1 | 5 | 1
answer: 2*n^2
unit: electrons
dp: 0
step: Capacity $=2n^2=2\times{{n}}^2$
step: $=$ **{{2*n^2}}**
```

:::tip Not 2, 8, 9
Potassium (Z = 19) is 2, 8, 8, 1, not 2, 8, 9: the outermost shell never holds more than 8.
:::

**In one breath:** Shell n holds at most 2n² electrons (K 2, L 8, M 18), the outermost shell at most 8, and shells fill from K outward. Sodium is 2, 8, 1; chlorine 2, 8, 7.

## Valency: combining capacity

The outermost shell with electrons is the **valence shell**, and its electrons are the valence electrons. An atom with 8 there (an **octet**), or 2 if K is its only shell, is stable and hardly reacts: helium, neon, argon. Other atoms lose, gain or share electrons to reach an octet. The number they lose, gain or share is the [[valency|valency]] (combining capacity).

- **1, 2 or 3 valence electrons:** lose them. Sodium 2, 8, 1 → valency 1; magnesium 2, 8, 2 → 2.
- **5, 6 or 7:** gain $8-$ that number. Oxygen 2, 6 → valency 2; chlorine 2, 8, 7 → 1; nitrogen 2, 5 → 3.
- **4:** share. Carbon 2, 4 → valency 4.

Chemists first measured combining capacity by counting hydrogen or chlorine atoms (each of valency 1) joined to one atom: in $\ce{H2O}$ oxygen holds 2 H, so its valency is 2; in $\ce{NH3}$ nitrogen 3; in $\ce{MgCl2}$ magnesium 2.

:::formula Valency from valence electrons
valence electrons 1–3: valency $=$ that number · 5–7: valency $=8-$ that number · 4: valency 4 · 8 (or 2 for He): 0
:::

```ng-fill
id: valency-check
title: Quick check: valency
cols: Element (configuration) | Valency
row: Lithium (2, 1) | [[1]]
row: Aluminium (2, 8, 3) | [[3]]
row: Nitrogen (2, 5) | [[3]]
row: Sulfur (2, 8, 6) | [[2]]
row: Argon (2, 8, 8) | [[0]]
```

**In one breath:** Valency is the number of electrons an atom loses, gains or shares to complete its octet. Fewer than four valence electrons: lose them; more than four: gain 8 minus that number; four: share.

## Isotopes and average atomic mass

Dalton thought all atoms of an element are identical. In fact atoms of one element can have **different numbers of neutrons**. Atoms with the **same atomic number but different mass numbers** are [[isotopes|isotope]]. Hydrogen has three: protium $^{1}_{1}$H (no neutron, about 99.98 %), deuterium $^{2}_{1}$H (1 neutron) and tritium $^{3}_{1}$H (2 neutrons, traces). Carbon has $^{12}_{6}$C, $^{13}_{6}$C and $^{14}_{6}$C.

Isotopes have the **same chemical properties** (same electrons, same configuration) but slightly different **physical** properties such as melting and boiling points.

**Uses:** uranium-235 is fuel in nuclear power plants; cobalt-60 treats cancer; iodine-131 treats goitre and thyroid cancer; carbon-14 dates fossils and old objects.

**Average atomic mass.** Atomic masses are given in **u** (unified atomic mass unit), because grams are far too big. Chlorine is a mix of $^{35}$Cl (75 %) and $^{37}$Cl (25 %). A simple average (36 u) is wrong because the two are not equally common. Weight each mass by its share:

:::formula Average atomic mass
average $=\sum(\text{mass of isotope}\times\text{fraction})$

Chlorine: $35\times\tfrac{75}{100}+37\times\tfrac{25}{100}=35.5$ u
:::

No single chlorine atom weighs 35.5 u. In a million chlorine atoms, about 7.5 lakh are $^{35}$Cl and 2.5 lakh are $^{37}$Cl, and their average is 35.5 u.

```ng-numerical
id: average-mass
title: Quick check: average atomic mass
question: An element has two isotopes of mass 10 u and 11 u. The lighter one is {{p}} % of natural atoms. Find the average atomic mass.
var: p | 10 | 90 | 5
answer: (10*p + 11*(100-p))/100
unit: u
dp: 2
step: Average $=10\times\dfrac{ {{p}} }{100}+11\times\dfrac{ {{100-p}} }{100}$
step: $=$ **{{(10*p + 11*(100-p))/100:2}} u**
```

**In one breath:** Isotopes are atoms of one element (same Z) with different numbers of neutrons (different A); they behave the same chemically. The atomic mass of an element is the average of its isotopes' masses weighted by how common each is.

## Isobars, and where the story goes next

Calcium (Z = 20), potassium (Z = 19) and argon (Z = 18) can all have mass number 40. Atoms of **different elements with the same mass number** are [[isobars|isobar]]: same number of nucleons, different numbers of protons, so different chemistry.

```ng-compare
id: isotopes-vs-isobars
title: Isotopes vs isobars
cols: Isotopes | Isobars
row: Element | same | different
row: Atomic number Z | same | different
row: Mass number A | different | same
row: Chemistry | same | different
row: Example | $^{35}$Cl, $^{37}$Cl | $^{40}$Ar, $^{40}$Ca
```

The story is not finished. Electrons do not run on neat Bohr tracks; they form **clouds** around the nucleus, and we can only say where they are likely to be. Scanning tunnelling microscopes now show pictures of single atoms on surfaces. **Homi Jehangir Bhabha**, father of India's nuclear programme, founded TIFR and BARC to use atomic energy peacefully for electricity, farming and medicine.

```ng-explain
id: isotope-or-isobar
prompt: In three lines, explain why two atoms with 11 protons each (one with 12 neutrons, one with 13) are the same element, while two atoms with mass number 40 and 18 and 20 protons are not.
lines: 3
```

**In one breath:** Isobars are different elements with the same mass number (⁴⁰Ar, ⁴⁰Ca); isotopes are one element with different mass numbers. Today's model sees electrons as clouds, and the search goes on.

## In the lab: building Bohr models

Your practical record can include a model activity using the rules of this chapter.

- **Aim:** to make 2-D Bohr models of the first 18 elements and find each one's valency.
- **Materials:** chart paper, a compass, two colours of bindis or beads (one for nucleus particles, one for electrons), glue, a marker.
- **Method:** for each element draw a small circle (nucleus) and write its protons and neutrons inside; draw K, L, M circles around it; stick on electrons following $2n^2$ and "fill inner shells first". Count the valence electrons and work out the valency.
- **Observation table:**

```ng-fill
id: model-lab-table
title: Observation table
cols: Element (p, n) | K, L, M | Valency
row: Carbon (6, 6) | 2, 4 | [[4]]
row: Oxygen (8, 8) | [[2, 6]] | [[2]]
row: Sodium (11, 12) | [[2, 8, 1]] | 1
row: Chlorine (17, 18) | 2, 8, 7 | [[1]]
row: Argon (18, 22) | 2, 8, 8 | [[0]]
```

- **Result:** elements with full outer shells (He, Ne, Ar) have valency 0; the rest show valency equal to the electrons lost (1–3) or 8 minus the electrons present (5–7).
- **Precautions:** draw shells as neat concentric circles; place K electrons first; count protons = electrons; use the common isotope's neutron number.

**In one breath:** Building Bohr models of the first 18 elements shows the filling rules and gives each element's valency. Full outer shells mean valency 0.
