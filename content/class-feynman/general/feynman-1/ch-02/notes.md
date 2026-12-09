# Lecture 2 · Basic Physics

**Read the lecture:** [Feynman Lectures, Vol I, Lecture 2](https://www.feynmanlectures.caltech.edu/I_02.html), free on Caltech's site. Read it once straight through, then come back here to understand it, draw it and test yourself.

Lecture 1 gave you atoms. Lecture 2 asks the bigger question: what is the whole world made of, and what are the rules that move it? Feynman takes a tour of physics as it stood around 1960, from Newton's forces through fields and light to quantum mechanics and the strange new particles found inside the nucleus. It is a map, not a textbook: most of what you meet here is worked out properly in later lectures. Read it the way you look at a map before a trip, to see where the roads go.

:::tip You need from earlier
- Coulomb's law and the electric field of a point charge (Class 12 Physics, Electric Charges and Fields)
- Newton's law of gravitation (Class 11 Physics, Gravitation)
- The electromagnetic spectrum and $c = f\lambda$ (Class 12 Physics, Electromagnetic Waves)
- Photons, $E = hf$, and the structure of the atom and nucleus (Class 12 Physics, Dual Nature, Atoms, Nuclei)
:::

## 2-1 · The rules of the game

Feynman pictures nature as an enormous game being played in front of us. We are allowed to watch but nobody tells us the rules. By watching carefully we can guess some of them, and a guess counts as a rule only if every move we see obeys it. Even if we knew every rule, we might still not be able to predict a whole game, just as knowing how each chess piece moves does not make you a champion. Physics is the business of finding the rules; using them on complicated situations is a second, separate skill.

Three things make the search hopeful. First, many different-looking things turn out to follow the same rule. Feynman's examples are the great **unifications**: heat turned out to be the motion of atoms (so heat joined mechanics), and electricity, magnetism and light turned out to be one subject, **electromagnetism**. Second, rules are often simple when you find the right way to say them. Third, the rules are tested by experiment, the judge you met in Lecture 1.

```ng-fill
id: l02-unifications
title: Things that turned out to be one thing
cols: Looked separate | Turned out to be | Idea that joined them
row: Heat and motion | [[one subject, mechanics]] | heat is the jiggling of atoms
row: Electricity and magnetism | [[electromagnetism]] | a moving charge makes a magnetic field
row: Light and electromagnetism | [[light is an electromagnetic wave]] | the wave speed equals $1/\sqrt{\mu_0\varepsilon_0}$
row: Chemistry and physics | [[atoms and electric forces]] | quantum mechanics of electrons
```

Feynman also warns you about the word **[[phenomenon]]**: physics starts with things we can see, but the rule behind them often lives at a scale we can never see directly. That is why imagination matters as much as measurement.

**In one breath:** nature is a game whose rules we learn by watching; a guessed rule stays only while every observation obeys it. The big wins are unifications, where separate subjects turn out to follow one rule.

## 2-2 · Physics before 1920: matter, space, time and two forces

Before about 1920 the picture was clear and confident. There is a stage, **space**, with three dimensions, and a clock, **time**. On the stage move **particles** of matter, the atoms of about ninety-two elements, and they move according to Newton's laws: a force changes a body's motion. Two kinds of force were known.

The first is **gravitation**, an [[inverse-square law]] attraction between every pair of masses. The second is the **electrical force**, also inverse-square, but with two kinds of charge: likes repel, unlikes attract. Both laws have the same shape:

:::formula Gravitation and Coulomb's law side by side
$F_g = \dfrac{G\,m_1 m_2}{r^2}$, $F_e = \dfrac{k\,q_1 q_2}{r^2}$

$G = 6.674\times10^{-11}$ N m²/kg², $k = 8.99\times10^{9}$ N m²/C²
:::

The shapes match, but the sizes are wildly different. Compare the electrical push between two electrons with their gravitational pull. Because both fall off as $1/r^2$, the distance cancels and the ratio is a pure number:

:::formula Electric against gravitational force
$\dfrac{F_e}{F_g} = \dfrac{k e^2}{G m^2}$

Two electrons: about $4.2\times10^{42}$. Two protons: about $1.2\times10^{36}$.
:::

So why do we feel gravity and hardly ever notice electricity? Because matter holds almost perfectly equal amounts of positive and negative charge. The pushes and pulls cancel so precisely that only the tiny leftover, gravity, adds up over a whole planet. Where the balance is broken a little, as in a lightning bolt or a comb rubbed on hair, the electric force shows its strength at once. All of chemistry, friction, the stiffness of a table and the grip of glue is electrical.

```ng-numerical
id: l02-electron-forces
title: Electric push against gravitational pull
question: Two electrons are {{r}} nm apart. Find the electric force between them in nanonewtons. ($k = 8.99\times10^{9}$ N m²/C², $e = 1.602\times10^{-19}$ C)
var: r | 0.1 | 1.0 | 0.1
let: F = 8.99e9*(1.602e-19)^2/(r*1e-9)^2
answer: F*1e9
unit: nN
dp: 3
tol: 2
step: $F = \dfrac{ke^2}{r^2} = \dfrac{8.99\times10^9\times(1.602\times10^{-19})^2}{({{r}}\times10^{-9})^2}$
step: $F =$ **{{F*1e9:3}} nN**; gravity between them is $4.2\times10^{42}$ times smaller, whatever the distance
```

```ng-graph
id: l02-coulomb-graph
title: How fast the electric force falls with distance
x: r (nm) | 0.05 | 1
y: F (nN) | 0 | 100
curve: F | 0.2307*Z1*Z2/x^2
slider: Z1 | charge 1 (in units of e) | 1 | 3 | 1 | 1
slider: Z2 | charge 2 (in units of e) | 1 | 3 | 1 | 1
preset: Two electrons | Z1=1, Z2=1
preset: Electron and helium nucleus | Z1=1, Z2=2
note: Halve the distance and the force becomes four times larger. Gravity follows the same curve shape but is about $10^{42}$ times weaker.
```

Then came a new idea: the **field**. A charge changes the space around it, giving every point an [[electric field]]; another charge placed there feels a force set by the field at its own position. A moving charge also makes a [[magnetic field]]. Fields are not just bookkeeping. Shake a charge and the change in its field does not appear everywhere at once: it spreads out at the speed of light. That travelling disturbance is an **electromagnetic wave**.

```ng-steps
id: l02-shaken-charge
title: How a shaken charge sends a wave
svg:
<svg viewBox="0 0 320 150" role="img" aria-label="A charge on the left is shaken; a kink in its field travels to the right at the speed of light and later shakes a second charge" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<circle cx="40" cy="75" r="9" class="uf" stroke="none"/><text x="40" y="112" text-anchor="middle" fill="currentColor" stroke="none">source</text>
<circle cx="280" cy="75" r="9" fill="currentColor" fill-opacity="0.3"/><text x="280" y="112" text-anchor="middle" fill="currentColor" stroke="none">far charge</text>
<g data-step="1"><path d="M52,75 H268" stroke-dasharray="5 4"/><text x="160" y="62" text-anchor="middle" fill="currentColor" stroke="none">field line</text></g>
<g data-step="2" class="u" stroke-width="2"><path d="M40,58 V36 M35,42 L40,36 L45,42"/></g>
<g data-step="3"><path d="M52,75 H140 q10,0 15,-14 q5,-14 15,0 q5,14 15,14" stroke="#E0B400" stroke-width="2.2"/><path d="M185,45 L215,45 M209,41 L215,45 L209,49" stroke="#E0B400" stroke-width="2"/><text x="200" y="35" text-anchor="middle" fill="currentColor" stroke="none">speed c</text></g>
<g data-step="4" stroke-width="2"><path d="M280,58 V36 M275,42 L280,36 L285,42"/><text x="312" y="138" text-anchor="end" fill="currentColor" stroke="none">shaken a time r/c later</text></g>
</svg>
step: **A charge sits still.** Its field reaches out through space and is steady.
step: **Shake the charge.** Its field near it changes at once.
step: **The change travels outward** as a kink in the field, at the speed of light $c$.
step: **A far charge is shaken later,** after the time $r/c$. That travelling disturbance is light, radio or X-rays, depending on how fast the source was shaken.
```

What we call radio, light and X-rays are the same kind of wave, shaken at different rates. The whole family is the [[electromagnetic spectrum]]. [[Frequency|frequency]] and [[wavelength]] are tied by the wave speed:

:::formula Speed, frequency and wavelength
$c = f\lambda$, $c = 3.00\times10^8$ m/s
:::

```ng-figure
id: l02-spectrum
title: The electromagnetic spectrum
svg:
<svg viewBox="0 0 340 160" role="img" aria-label="Electromagnetic spectrum from radio on the left to gamma rays on the right, with a wave whose wavelength gets shorter to the right" fill="none" stroke="currentColor" stroke-width="1.4" font-size="11">
<rect x="20" y="40" width="300" height="22" rx="3"/>
<rect x="20" y="40" width="70" height="22" class="uf" fill-opacity="0.15" stroke="none"/>
<rect x="90" y="40" width="50" height="22" class="uf" fill-opacity="0.3" stroke="none"/>
<rect x="140" y="40" width="45" height="22" class="uf" fill-opacity="0.15" stroke="none"/>
<rect x="185" y="40" width="15" height="22" fill="#E0B400" stroke="none"/>
<rect x="200" y="40" width="35" height="22" class="uf" fill-opacity="0.15" stroke="none"/>
<rect x="235" y="40" width="40" height="22" class="uf" fill-opacity="0.3" stroke="none"/>
<rect x="275" y="40" width="45" height="22" class="uf" fill-opacity="0.15" stroke="none"/>
<path d="M90,40 V62 M140,40 V62 M185,40 V62 M200,40 V62 M235,40 V62 M275,40 V62" stroke-width="1"/>
<text x="55" y="84" text-anchor="middle" fill="currentColor" stroke="none">Radio</text>
<text x="115" y="100" text-anchor="middle" fill="currentColor" stroke="none">Microwave</text>
<text x="160" y="84" text-anchor="middle" fill="currentColor" stroke="none">Infrared</text>
<text x="192" y="100" text-anchor="middle" fill="currentColor" stroke="none">Visible</text>
<text x="218" y="84" text-anchor="middle" fill="currentColor" stroke="none">UV</text>
<text x="255" y="100" text-anchor="middle" fill="currentColor" stroke="none">X-ray</text>
<text x="297" y="84" text-anchor="middle" fill="currentColor" stroke="none">Gamma</text>
<path class="u" d="M20,125 q12.0,-16 24.0,0 q10.8,16 21.6,0 q9.7,-16 19.4,0 q8.7,16 17.5,0 q7.9,-16 15.7,0 q7.1,16 14.2,0 q6.4,-16 12.8,0 q5.7,16 11.5,0 q5.2,-16 10.3,0 q4.6,16 9.3,0 q4.2,-16 8.4,0 q3.8,16 7.5,0 q3.4,-16 6.8,0 q3.1,16 6.1,0 q2.7,-16 5.5,0 q2.5,16 4.9,0 q2.2,-16 4.4,0 q2.0,16 4.0,0 q2.0,-16 4.0,0 q2.0,16 4.0,0 q2.0,-16 4.0,0 q2.0,16 4.0,0 q2.0,-16 4.0,0 q2.0,16 4.0,0 q2.0,-16 4.0,0 q2.0,16 4.0,0 q2.0,-16 4.0,0 q2.0,16 4.0,0 q2.0,-16 4.0,0 q2.0,16 4.0,0 q2.0,-16 4.0,0 q2.0,16 4.0,0 q2.0,-16 4.0,0 q2.0,16 4.0,0 q2.0,-16 4.0,0 q2.0,16 4.0,0 q2.0,-16 4.0,0 q2.0,16 4.0,0 q2.0,-16 4.0,0 q2.0,16 4.0,0 q2.0,-16 4.0,0 q2.0,16 4.0,0"/>
<text x="20" y="25" fill="currentColor" stroke="none">long λ, low f</text>
<text x="320" y="25" text-anchor="end" fill="currentColor" stroke="none">short λ, high f, big photons</text>
<path d="M120,152 H220 M214,148 L220,152 L214,156" stroke-width="1.2"/><text x="115" y="155" text-anchor="end" fill="currentColor" stroke="none">frequency</text>
</svg>
caption: Our sketch: one family of waves, from radio (metres to kilometres) to gamma rays (smaller than an atom). Visible light is the thin yellow strip.
part: 55, 51 | Radio | Wavelengths of metres and more; made by currents shaking in an aerial.
part: 115, 51 | Microwave | Centimetres; ovens, radar and mobile phones.
part: 192, 51 | Visible light | About 400 to 700 nm, the only strip our eyes detect.
part: 255, 51 | X-rays | About 0.01 to 10 nm, the size of atoms; they pass through soft tissue.
part: 297, 51 | Gamma rays | Shorter than X-rays; come from atomic nuclei.
```

```ng-mnemonic
id: l02-spectrum-order
title: The spectrum in order of rising frequency
trick: **R**aging **M**artians **I**nvaded **V**enus **U**sing **X**-ray **G**uns
meaning: **R**adio, **M**icrowave, **I**nfrared, **V**isible, **U**ltraviolet, **X**-rays, **G**amma rays: frequency and photon energy rise, wavelength falls.
prompt: List the electromagnetic spectrum from lowest to highest frequency.
```

```ng-draw
id: l02-draw-spectrum
title: Draw the spectrum from memory
svg: ref: notes#l02-spectrum
time: 3
```

```ng-numerical
id: l02-radio-wavelength
title: How long is a radio wave?
question: An FM station broadcasts at {{f}} MHz. Find the wavelength of its waves. ($c = 3.00\times10^8$ m/s)
var: f | 88 | 108 | 2
answer: 3e8/(f*1e6)
unit: m
dp: 2
tol: 2
step: $\lambda = \dfrac{c}{f} = \dfrac{3.00\times10^8}{ {{f}}\times10^{6} }$
step: $\lambda =$ **{{3e8/(f*1e6):2}} m**; an aerial is often made about a quarter of this long
```

:::tip Where Feynman goes next
Gravitation gets its own lecture (7); the electric field and the wave from a shaken charge return in Lecture 28 (electromagnetic radiation) and fill most of Vol II.
:::

**In one breath:** before 1920 physics had particles moving in space and time under two inverse-square forces, gravity and electricity, with electricity about 10⁴² times stronger. Charges make fields, and a shaken charge sends a wave at speed c: radio, light and X-rays are one spectrum.

## 2-3 · Quantum physics

Around 1920 the confident picture broke. Small things do not behave like small billiard balls, and they do not behave like waves either; they behave in a new way that we call **[[quantum mechanics]]**.

The first surprise is that light, which looked like a pure wave, arrives in lumps. Each lump is a [[photon]], and its energy is fixed by the frequency:

:::formula Energy of a photon
$E = hf = \dfrac{hc}{\lambda}$

$h = 6.626\times10^{-34}$ J s; $1$ eV $= 1.602\times10^{-19}$ J. Green light (500 nm): about 2.5 eV.
:::

```ng-numerical
id: l02-photon-energy
title: Energy of one photon
question: Find the energy of one photon of wavelength {{L}} nm, in electronvolts. ($h = 6.626\times10^{-34}$ J s, $c = 3.00\times10^8$ m/s, $1$ eV $= 1.602\times10^{-19}$ J)
var: L | 100 | 900 | 50
let: E = 6.626e-34*3e8/(L*1e-9)
answer: E/1.602e-19
unit: eV
dp: 2
tol: 2
step: $E = \dfrac{hc}{\lambda} = \dfrac{6.626\times10^{-34}\times3.00\times10^8}{ {{L}}\times10^{-9} } = {{E*1e19:3}}\times10^{-19}$ J
step: $E =$ **{{E/1.602e-19:2}} eV**
```

The second surprise is the [[uncertainty principle]]. You cannot know both where a particle is and how much momentum it has as precisely as you like. Squeeze its position into a smaller range and its momentum must spread wider:

:::formula Uncertainty principle
$\Delta x\,\Delta p \gtrsim \dfrac{\hbar}{2}$, $\hbar = \dfrac{h}{2\pi} = 1.055\times10^{-34}$ J s

For estimates, use $p \approx \hbar/a$ for a particle confined to a size $a$.
:::

This answers a question that classical physics could not. An electron is attracted to the nucleus, so why does it not fall in? Because squeezing it into a smaller space gives it a larger momentum, and so more kinetic energy. The atom settles at the size where the total energy is lowest: pulling in more costs more kinetic energy than it saves in electric energy.

```ng-derive
id: l02-derive-atom-size
title: Why an atom has the size it has
prompt: An electron is confined within a distance $a$ of a proton. Using $p \approx \hbar/a$, write its total energy and find the $a$ that makes it smallest. Evaluate $a$ in metres.
time: 8
check: Kinetic energy $\dfrac{p^2}{2m} \approx \dfrac{\hbar^2}{2ma^2}$ | 1
check: Electric potential energy $-\dfrac{ke^2}{a}$ | 1
check: Total $E(a) = \dfrac{\hbar^2}{2ma^2} - \dfrac{ke^2}{a}$; set $\dfrac{dE}{da} = 0$ | 1
check: $a = \dfrac{\hbar^2}{mke^2}$ | 1
check: $a \approx 0.53\times10^{-10}$ m, and the energy there is about $-13.6$ eV | 1
```

:::skeleton Estimate: the size of a hydrogen atom from the uncertainty principle
**Given:** $\hbar = 1.055\times10^{-34}$ J s, $m = 9.11\times10^{-31}$ kg, $ke^2 = 2.31\times10^{-28}$ J m.<br>
**To find:** the radius $a$ where the energy is lowest.

$$a = \frac{\hbar^2}{m\,ke^2}$$

$$a = \frac{(1.055\times10^{-34})^2}{9.11\times10^{-31}\times2.31\times10^{-28}}$$

$$\boxed{a \approx 5.3\times10^{-11}\ \text{m} \approx 0.5\ \text{Å}}$$

This is the measured size of the hydrogen atom: a two-line estimate lands on the real answer.
:::

The third surprise is the hardest to accept. Quantum mechanics predicts only **probabilities**. Send one electron at a pair of slits and nobody, not even nature, can say in advance where it will land; only the pattern after many electrons is predictable. The old dream of [[determinism]], that knowing the present exactly fixes the future exactly, is gone.

There is good news too. Quantum mechanics explains why every atom of an element is the same as every other: electrons can only take certain patterns around a nucleus, so atoms of one kind are identical and chemistry is regular. And the combined theory of electrons and light, [[quantum electrodynamics]], is the most precisely tested theory in all of science. It covers everything electrical: chemistry, light, the solidity of matter, all of it except gravity and the nucleus.

```ng-mnemonic
id: l02-squeeze-and-squirm
title: Why the electron does not fall in
trick: **Squeeze it and it squirms**
meaning: Confine an electron to a smaller space and its momentum (and kinetic energy) must grow. The atom sits where the squirming balances the pull of the nucleus.
prompt: Use the uncertainty principle to say why the electron does not fall into the nucleus.
```

```ng-explain
id: l02-why-no-collapse
prompt: In three lines, explain why the uncertainty principle stops an atom from collapsing.
lines: 3
```

:::tip Where Feynman goes next
Lectures 37 and 38 open quantum behaviour properly with the two-slit experiment; Vol III is the whole theory.
:::

**In one breath:** small things obey quantum mechanics: light comes in photons of energy hf, position and momentum cannot both be sharp, and only probabilities are predicted. Squeezing an electron raises its energy, which is why atoms have a fixed size of about half an ångström.

## 2-4 · Nuclei and particles

Inside the atom sits the [[nucleus]], about $10^{-15}$ m across, a hundred thousand times smaller than the atom yet holding nearly all its mass. It is made of protons and neutrons. The protons repel each other electrically, very strongly at that distance, so something else must hold them together: the [[nuclear force]]. It is far stronger than the electric force but reaches only about the width of a proton, which is why nuclei are small.

```ng-figure
id: l02-atom-scale
title: Atom and nucleus (not to scale)
svg:
<svg viewBox="0 0 320 180" role="img" aria-label="An atom: a cloud of electrons around a tiny central nucleus made of protons and neutrons, with the sizes marked" fill="none" stroke="currentColor" stroke-width="1.4" font-size="11">
<circle cx="110" cy="95" r="70" fill="currentColor" fill-opacity="0.08" stroke-dasharray="4 3"/>
<circle cx="110" cy="95" r="45" fill="currentColor" fill-opacity="0.08" stroke="none"/>
<circle cx="66" cy="62" r="3.5" class="uf" stroke="none"/><circle cx="160" cy="118" r="3.5" class="uf" stroke="none"/><circle cx="92" cy="150" r="3.5" class="uf" stroke="none"/>
<circle cx="110" cy="95" r="7" fill="#E0B400" stroke="none"/>
<path d="M118,92 L226,66" stroke-width="1"/>
<circle cx="262" cy="63" r="36"/>
<g stroke="none"><circle cx="246" cy="50" r="10" class="uf"/><circle cx="278" cy="50" r="10" fill="currentColor" fill-opacity="0.45"/><circle cx="246" cy="76" r="10" fill="currentColor" fill-opacity="0.45"/><circle cx="278" cy="76" r="10" class="uf"/></g>
<text x="262" y="116" text-anchor="middle" fill="currentColor" stroke="none">nucleus ≈ 10⁻¹⁵ m</text>
<path d="M40,19 H180 M40,15 V23 M180,15 V23" stroke-width="1"/><text x="110" y="11" text-anchor="middle" fill="currentColor" stroke="none">atom ≈ 10⁻¹⁰ m</text>
<text x="262" y="138" text-anchor="middle" fill="currentColor" stroke="none">filled: protons</text>
<text x="262" y="154" text-anchor="middle" fill="currentColor" stroke="none">grey: neutrons</text>
</svg>
caption: Our sketch: a cloud of electrons around a nucleus a hundred thousand times smaller, which holds the protons and neutrons.
part: 140, 140 | Electron cloud | Electrons spread over a region about 10⁻¹⁰ m across; they give the atom its size and its chemistry.
part: 110, 95 | Nucleus | About 10⁻¹⁵ m across, with nearly all the mass and all the positive charge.
part: 246, 50 | Proton | Positive charge +e; the number of protons fixes the element.
part: 278, 76 | Neutron | No charge, almost the same mass as a proton; adds nuclear glue without electric repulsion.
```

How empty is an atom? If the nucleus were a cricket ball in the middle of a stadium, the electrons would be specks out by the boundary rope and beyond, with nothing in between. Yet the nucleus is fantastically dense.

```ng-numerical
id: l02-nuclear-density
title: How dense is a nucleus?
question: A nucleon (mass $1.67\times10^{-27}$ kg) is a sphere of radius {{r}} fm (1 fm $= 10^{-15}$ m). Find its density in units of $10^{17}$ kg/m³.
var: r | 0.9 | 1.4 | 0.1
let: V = 4/3*pi*(r*1e-15)^3
answer: 1.67e-27/V/1e17
unit: × 10¹⁷ kg/m³
dp: 2
tol: 2
step: $V = \tfrac43\pi r^3 = {{V*1e45:2}}\times10^{-45}$ m³
step: $\rho = \dfrac{m}{V} =$ **{{1.67e-27/V/1e17:2}} × 10¹⁷ kg/m³**: a teaspoon of it would weigh hundreds of millions of tonnes
```

Nuclear energies are huge for the same reason: a strong force acting over a tiny distance. Pulling a proton out of a nucleus takes a few million electronvolts (MeV), while pulling an electron off an atom takes a few eV. That factor of about a million is why one kilogram of nuclear fuel does the work of millions of kilograms of coal.

When physicists smashed particles together at high energy, they found far more than protons, neutrons and electrons: a whole zoo of short-lived particles, such as mesons, and the ghostly **[[neutrino]]**, which hardly interacts with anything. Every particle has an [[antiparticle]] with the same mass and opposite charge; the positron is the anti-electron. When a particle meets its antiparticle, both can vanish into photons. In 1960 the zoo had no clear order yet, and Feynman says so honestly: this was the frontier.

What did emerge is that all the forces in nature fall into four families, very different in strength.

```ng-fill
id: l02-four-forces
title: The four kinds of interaction
cols: Force | Strength | Reach and job
row: Strong | 1 | [[10⁻¹⁵ m; holds nuclei]]
row: Electric and magnetic | [[10⁻²]] | unlimited; atoms, light
row: Weak | 10⁻⁵ or less | [[very short; beta decay]]
row: Gravity | [[10⁻⁴⁰]] | unlimited; planets, stars
```

:::tip Rough strengths, not exact numbers
Comparing forces of different kinds depends on the energy and the particles chosen; the table gives orders of magnitude only. The safe facts: strong > electromagnetic > weak > gravity, and gravity is weaker by a factor of about 10⁴⁰ or more.
:::

```ng-mnemonic
id: l02-four-forces-order
title: The four forces, strongest first
trick: **S**trong **E**lephants **W**alk **G**ently
meaning: **S**trong nuclear, **E**lectromagnetic, **W**eak, **G**ravity: from strongest to weakest.
prompt: Put the four interactions in order of strength.
```

```ng-compare
id: l02-electric-vs-nuclear
title: Electric force against nuclear force
cols: Electric force | Nuclear (strong) force
row: Acts on | charged particles | protons and neutrons
row: Range | unlimited, falls as $1/r^2$ | about $10^{-15}$ m, then almost nothing
row: Typical energy | a few eV (chemistry) | a few MeV (nuclear)
row: Sign | attracts or repels | attracts nucleons at their normal spacing
```

:::tip Where Feynman goes next
Lecture 3 shows how all of chemistry, biology and astronomy rest on these few rules; Lecture 4 picks out the one rule that never fails, conservation of energy.
:::

**In one breath:** the nucleus is 10⁻¹⁵ m across, holds almost all the mass and is glued by a short-range nuclear force; nuclear energies are about a million times chemical ones. Nature has four kinds of interaction: strong, electromagnetic, weak and gravity, in falling order of strength.

## Explain it to a friend

Feynman's test of understanding: can you explain it simply to someone who has not studied it? Close the app and do this on paper first.

```ng-explain
id: l02-explain-to-a-friend
prompt: Explain to a friend in Class 10, in six lines and without formulas, (a) why we notice gravity every day but rarely the much stronger electric force, and (b) why an atom does not collapse.
lines: 6
answer: (a) Matter holds almost exactly equal amounts of positive and negative charge, so electric pushes and pulls cancel; gravity only ever attracts, so over a whole planet it adds up. (b) Squeezing an electron closer to the nucleus forces its momentum and energy up (uncertainty principle), so the atom settles at the size where that cost balances the pull of the nucleus.
```

**In one breath:** the world runs on a few rules: particles in space and time, four kinds of interaction, fields that carry waves at the speed of light, and quantum mechanics, which deals in probabilities and fixes the size of atoms.
