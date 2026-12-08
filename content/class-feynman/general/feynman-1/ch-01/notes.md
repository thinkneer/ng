# Lecture 1 · Atoms in Motion

**Read the lecture:** [Feynman Lectures, Vol I, Lecture 1](https://www.feynmanlectures.caltech.edu/I_01.html), free on Caltech's site. Read it once straight through, then come back here to understand it, draw it and test yourself.

Feynman opens his whole course not with forces or equations but with a picture: everything around you is made of tiny particles that never stop moving. Hold on to that picture and a surprising amount of the world explains itself: why steam pushes, why ice floats, why blowing on tea cools it, why salt vanishes in water and why a fire keeps burning. This lecture has almost no formulas. Its job is to give you an imagination that thinks in atoms. We will add a few numbers of our own so you can check the picture with a pen.

:::tip You need from earlier
- Atoms, molecules, the mole and Avogadro's number (Class 9 Science, Atoms and Molecules; Class 11 Chemistry, Some Basic Concepts)
- The kinetic theory picture of a gas and $pV = nRT$ (Class 11 Physics, Kinetic Theory)
- Latent heat and change of state (Class 11 Physics, Thermal Properties of Matter)
- Ions and ionic crystals such as NaCl (Class 10 Science, Metals and Non-metals; Class 11 Chemistry, Chemical Bonding)
:::

## 1-1 · How physics knows anything: approximate laws and experiment

Feynman starts by being honest about what a physics course can do. Nature is too big to learn all at once, so we learn it in pieces, and every piece is an **[[approximation]]**: a law that works very well over some range and needs fixing outside it. The fixing is decided by one judge only: **experiment**. Feynman says it in seven words: [[The test of all knowledge is experiment]]. However beautiful an idea is, if careful measurement disagrees with it, the idea goes.

His favourite example is mass. For centuries mass was "the amount of stuff" and stayed fixed whether a body moved or not. It turns out mass grows with speed. At everyday speeds the change is so tiny that no kitchen scale could ever see it, so the old law is an excellent approximation; near the speed of light it fails completely. The lesson is not "the old law was useless". The lesson is that a law comes with a range where it holds, and a deeper idea may be hiding behind a correction too small to notice.

Where do new laws come from, then? From experiment, which gives hints; from imagination, which makes a guess that goes beyond the hints; and from experiment again, which checks the guess. Physics is that loop, run over and over.

```ng-numerical
id: l01-mass-at-speed
title: How much heavier is a moving car?
question: A car moves at {{v}} km/h. Mass grows by the fraction $\dfrac{v^2}{2c^2}$ (a good approximation at low speed, $c = 3\times10^8$ m/s). Find this fraction in units of $10^{-15}$.
var: v | 50 | 300 | 50
let: u = v/3.6
answer: u^2/(2*9e16)*1e15
unit: × 10⁻¹⁵
dp: 2
tol: 2
step: $v = {{v}}/3.6 = {{u:2}}$ m/s
step: $\dfrac{v^2}{2c^2} = \dfrac{({{u:2}})^2}{2\times9\times10^{16}}$
step: $=$ **{{u^2/(2*9e16)*1e15:2}} × 10⁻¹⁵**: far too small for any scale
```

:::tip Where Feynman goes next
The changing mass returns properly in Lectures 15 and 16 (special relativity). For now it is just the example of a law with a range.
:::

**In one breath:** every law of physics is an approximation that works over a range, and experiment alone decides whether it holds. Imagination guesses new laws; experiment checks them.

## 1-2 · Matter is made of atoms: a drop of water up close

Feynman asks a game-changing question. Suppose all scientific knowledge were about to be lost and you could hand on only one sentence to the next generation. Which sentence would carry the most? His answer is the **[[atomic hypothesis]]**: everything is made of [[atoms|atom]], tiny particles in endless motion, which pull on each other when they are a little apart and push each other away when squeezed together. Almost every idea in this lecture is that one sentence, applied.

```ng-mnemonic
id: l01-jiggle-hug-shove
title: The atomic hypothesis in three words
trick: **Jiggle, hug, shove**
meaning: Atoms **jiggle** for ever; they **hug** (attract) when a little apart; they **shove** (repel) when squeezed.
prompt: State the atomic hypothesis in three words and then in full.
```

Now look at a drop of water. Magnify it as much as you like with an ordinary microscope and it still looks like smooth, continuous water. Keep magnifying, far beyond what any lens can do, and the smoothness breaks up into a crowd of [[molecules|molecule]], each one an oxygen atom with two hydrogen atoms stuck to it, packed close together and jostling all the time.

```ng-figure
id: l01-water-molecule
title: One water molecule
svg:
<svg viewBox="0 0 320 210" role="img" aria-label="A water molecule: a large oxygen atom with two smaller hydrogen atoms at an angle of about 104.5 degrees" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M96,30 H224 M96,25 V35 M224,25 V35"/><text x="160" y="20" text-anchor="middle" fill="currentColor" stroke="none">about 0.3 nm across</text>
<circle cx="116" cy="129" r="22" class="u" stroke-width="2"/><circle cx="204" cy="129" r="22" class="u" stroke-width="2"/>
<circle cx="160" cy="95" r="40" fill="currentColor" fill-opacity="0.18" stroke-width="2"/>
<path d="M160,95 L87,151 M160,95 L233,151" stroke-dasharray="3 3" stroke-width="1"/>
<path d="M97,144 A80,80 0 0 0 223,144" stroke="#E0B400" stroke-width="2"/>
<text x="160" y="200" text-anchor="middle" fill="currentColor" stroke="none">104.5°</text>
</svg>
caption: Our sketch of a water molecule: one oxygen atom (large) and two hydrogen atoms at an angle of about 104.5°.
part: 174, 79 | Oxygen atom | The big atom; it pulls electrons slightly towards itself.
part: 110, 135 | Hydrogen atom | Two of them, slightly positive; they stick to oxygens of neighbouring molecules.
```

How small? Atoms are about $10^{-10}$ m across, a length physicists call one **[[ångström|angstrom]]**. A water molecule is about three ångströms. Here is a picture of our own to feel that: if every water molecule in a raindrop were blown up to the size of a marble, the drop would be well over a hundred kilometres across, roughly the distance from Pune to Mumbai.

You can find the size yourself from two things you already know: the density of water and the mass of one molecule.

:::skeleton Estimate: how far apart are water molecules?
**Given:** density of water $\rho = 1000$ kg/m³, molar mass $M = 18$ g/mol $= 0.018$ kg/mol, $N_A = 6.02\times10^{23}$ mol⁻¹.<br>
**To find:** the spacing $d$ between neighbouring molecules.<br>
**Idea:** each molecule "owns" a small cube of side $d$, so $d^3$ = volume per molecule.

$$d^3 = \frac{M}{\rho N_A} = \frac{0.018}{1000 \times 6.02\times10^{23}}$$

$$d^3 = 3.0\times10^{-29}\ \text{m}^3$$

$$\boxed{d \approx 3.1\times10^{-10}\ \text{m} = 3.1\ \text{Å}}$$
:::

```ng-numerical
id: l01-molecules-in-drop
title: Count the molecules in a drop
question: A drop of water has a mass of {{m}} g. How many molecules does it hold? ($M = 18$ g/mol, $N_A = 6.022\times10^{23}$ mol⁻¹.) Give the answer in units of $10^{21}$.
var: m | 0.02 | 0.10 | 0.01
let: n = m/18
answer: n*6.022e23/1e21
unit: × 10²¹ molecules
dp: 2
tol: 2
step: Moles: $n = \dfrac{ {{m}} }{18} = {{n*1000:3}}\times10^{-3}$ mol
step: $N = nN_A =$ **{{n*6.022e23/1e21:2}} × 10²¹ molecules**
```

```ng-numerical
id: l01-blow-up-drop
title: Blow up a drop
question: A raindrop {{D}} mm across is magnified until each water molecule (0.31 nm) looks {{s}} cm wide. How wide does the drop look, in km?
var: D | 2 | 6 | 1
var: s | 0.5 | 2 | 0.5
let: k = s*1e-2/0.31e-9
answer: D*1e-3*k/1000
unit: km
dp: 0
tol: 2
step: Magnification $= \dfrac{ {{s}}\times10^{-2} }{0.31\times10^{-9}} = {{k/1e7:2}}\times10^{7}$
step: Drop $= {{D}}\times10^{-3}$ m $\times$ magnification $=$ **{{D*1e-3*k/1000:0}} km**
```

```ng-fill
id: l01-sizes
title: Sizes worth carrying in your head
cols: Thing | Size (m) | Feel for it
row: Atom | [[10⁻¹⁰]] | one ångström
row: Water molecule | [[3 × 10⁻¹⁰]] | three atoms wide
row: Nucleus | [[10⁻¹⁵]] | 10⁵ × smaller than an atom
row: Red blood cell | 8 × 10⁻⁶ | [[≈ 26 000 molecules wide]]
```

**In one breath:** the atomic hypothesis says everything is made of atoms that jiggle for ever, attract when a little apart and repel when squeezed. Water molecules are about 3 × 10⁻¹⁰ m apart, so a single drop holds around 10²¹ of them.

## 1-2 · Heat is jiggling: steam, pressure and the piston

Why do the molecules in the drop keep moving? Because that motion **is** what we call heat. A warm body is one whose atoms jiggle more; a cold body is one whose atoms jiggle less. This random shaking of atoms is called **[[thermal agitation]]**, and temperature is a measure of how violent it is.

Heat the water and the jiggling grows until molecules break away from each other altogether and fly about freely: you have steam. In steam the molecules are far apart and spend most of their time flying in straight lines, crashing into each other and into the walls.

Those crashes explain **pressure**. Put steam (or any gas) in a cylinder with a movable piston. Every second, an enormous number of molecules hit the piston and bounce back, and each bounce gives it a tiny push. Added up, the pushes are a steady force: the gas pressure. To hold the piston still you must push back with an equal force. Now the predictions come for free:

- Put twice as many molecules into the same space at the same temperature: twice as many hits per second, so **twice the pressure**.
- Keep the number fixed but heat the gas: each molecule moves faster, hits harder and hits more often, so **the pressure rises**.

```ng-steps
id: l01-piston
title: Why pushing a piston heats a gas
svg:
<svg viewBox="0 0 320 160" role="img" aria-label="Gas in a cylinder with a piston: molecules bounce off it; when the piston is pushed in they bounce back faster and the gas gets hotter" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M20,25 H280 M20,135 H280 M20,25 V135" stroke-width="2"/>
<rect x="240" y="26" width="12" height="108" class="uf" fill-opacity="0.35" stroke="none"/><path d="M252,80 H300" stroke-width="3"/>
<g fill="currentColor" stroke="none"><circle cx="50" cy="50" r="4.5"/><circle cx="95" cy="110" r="4.5"/><circle cx="140" cy="60" r="4.5"/><circle cx="185" cy="100" r="4.5"/><circle cx="70" cy="85" r="4.5"/><circle cx="160" cy="40" r="4.5"/><circle cx="120" cy="120" r="4.5"/><circle cx="205" cy="62" r="4.5"/></g>
<g stroke-width="1.2"><path d="M55,50 L64,42 M62,48 L64,42 L58,44"/><path d="M90,110 L85,120 M85,114 L85,120 L90,116"/><path d="M145,60 L152,70 M147,67 L152,70 L151,64"/><path d="M190,100 L199,94 M196,99 L199,94 L193,95"/><path d="M65,85 L56,79 M62,80 L56,79 L59,84"/><path d="M155,40 L148,48 M150,42 L148,48 L154,46"/><path d="M125,120 L134,124 M128,124 L134,124 L130,119"/></g>
<g data-step="1" class="u" stroke-width="1.8"><path d="M205,62 L236,72 M230,73 L236,72 L232,68"/><path d="M236,78 L212,90 M216,85 L212,90 L218,90"/></g>
<g data-step="2"><rect x="215" y="26" width="12" height="108" stroke-dasharray="4 3"/><g stroke="#E0B400" stroke-width="2.5"><path d="M300,60 L262,60 M267,57 L262,60 L267,63"/></g></g>
<g data-step="3" stroke="#E0B400" stroke-width="2.2"><path d="M210,98 L180,118 M183,113 L180,118 L186,117"/></g>
<g data-step="4"><text x="150" y="152" text-anchor="middle" fill="currentColor" stroke="none">faster molecules = hotter gas</text></g>
</svg>
step: **Molecules bounce off the piston.** A molecule hitting a still piston comes back with the same speed; billions of such hits each second make the pressure.
step: **Push the piston in.** It now moves towards the molecules that are about to hit it.
step: **They bounce back faster.** A ball hit by a moving bat leaves faster than it came; a molecule hit by a moving piston does the same.
step: **Faster molecules mean a hotter gas.** So compressing a gas heats it (a bicycle pump gets warm); letting a piston move out slowly makes the molecules come back slower, so an expanding gas cools.
```

```ng-mnemonic
id: l01-bat-and-ball
title: Why does compression heat a gas?
trick: **The piston is a bat**
meaning: A ball leaves a moving bat faster than it arrived. Molecules leave an incoming piston faster, so the gas heats. A retreating bat (expansion) slows them, so the gas cools.
prompt: Explain with one picture why compressing a gas heats it.
```

In Class 11 you turned this picture into numbers. The average kinetic energy of a molecule is set by temperature, and the speed that matters for pressure is the [[root-mean-square speed]]:

:::formula Root-mean-square speed of gas molecules
$v_\text{rms} = \sqrt{\dfrac{3RT}{M}}$

$R = 8.314$ J/mol K; $M$ in **kg/mol**; $T$ in kelvin.
:::

:::tip Grams or kilograms?
Put $M$ in kg/mol: nitrogen is 0.028, not 28. With 28 your answer comes out about 32 times too small.
:::

```ng-graph
id: l01-vrms-graph
title: How fast are gas molecules?
x: T (K) | 100 | 1000
y: v_rms (m/s) | 0 | 3500
curve: v_rms | sqrt(3*8.314*x/(M/1000))
slider: M | molar mass $M$ (g/mol) | 2 | 50 | 1 | 28
preset: Hydrogen | M=2
preset: Nitrogen | M=28
preset: Oxygen | M=32
preset: Carbon dioxide | M=44
note: At room temperature (300 K) air molecules move at about 500 m/s, faster than sound; light hydrogen molecules move about four times faster than oxygen.
```

The same picture gives the pressure formula you met in kinetic theory, with molecules bouncing inside a box:

:::formula Pressure from molecular hits
$p = \tfrac13\,n\,m\,v_\text{rms}^2 = \tfrac13\,\rho\,v_\text{rms}^2$

$n$ = molecules per m³, $m$ = mass of one molecule, $\rho = nm$.
:::

```ng-derive
id: l01-derive-pressure
title: Pressure from molecules bouncing in a box
prompt: A cube of side $L$ holds $N$ molecules of mass $m$. Show that the pressure on a wall is $p = \tfrac13 \rho\, v_\text{rms}^2$.
time: 8
check: One molecule with x-velocity $v_x$ hitting a wall changes momentum by $2mv_x$ | 1
check: Time between its hits on the same wall is $2L/v_x$, so its average force is $mv_x^2/L$ | 1
check: Sum over N molecules: $F = Nm\overline{v_x^2}/L$, $p = F/L^2 = Nm\overline{v_x^2}/V$ | 1
check: No direction is special: $\overline{v_x^2} = \tfrac13 v_\text{rms}^2$ | 1
check: $p = \tfrac13 (Nm/V)\, v_\text{rms}^2 = \tfrac13 \rho\, v_\text{rms}^2$ | 1
```

```ng-numerical
id: l01-vrms
title: Speed of a gas molecule
question: Find the rms speed of {{M}}-g/mol gas molecules at {{T}} K. ($R = 8.314$ J/mol K)
var: M | 2 | 44 | 2
var: T | 200 | 800 | 50
answer: sqrt(3*8.314*T/(M/1000))
unit: m/s
dp: 0
tol: 2
step: $M = {{M}}$ g/mol $= {{M/1000}}$ kg/mol
step: $v_\text{rms} = \sqrt{\dfrac{3\times8.314\times{{T}} }{ {{M/1000}} }}$
step: $v_\text{rms} =$ **{{sqrt(3*8.314*T/(M/1000)):0}} m/s**
```

:::tip Where Feynman goes next
Lecture 39 (kinetic theory of gases) builds this into real equations, and Lecture 41 shows the jiggling directly in Brownian motion.
:::

**In one breath:** heat is the jiggling of atoms, and gas pressure is the drumming of molecules on the walls. More molecules or faster molecules mean more pressure; a piston pushed in speeds the molecules up (heating), one moving out slows them down (cooling).

## 1-2 · Ice: atoms locked in a pattern

Cool water down and the jiggling calms until the molecules settle into fixed places in a repeating pattern: a **[[crystal lattice]]**. Ice is a crystal. Each molecule still vibrates about its place, but it no longer wanders. Heat the ice and the vibration grows until the molecules shake loose from their places: the ice melts.

```ng-figure
id: l01-three-states
title: Ice, water and steam, molecule by molecule
svg:
<svg viewBox="0 0 330 165" role="img" aria-label="Ice, water and steam as molecules: a fixed open pattern, a close jiggling crowd, and a few molecules flying far apart" fill="none" stroke="currentColor" stroke-width="1.4" font-size="11">
<rect x="5" y="10" width="100" height="115" rx="6"/>
<rect x="115" y="10" width="100" height="115" rx="6"/>
<rect x="225" y="10" width="100" height="115" rx="6"/>
<path class="u" stroke-width="1" d="M20,26 L38,26 M20,26 L29,47 M38,26 L56,26 M38,26 L29,47 M38,26 L47,47 M56,26 L74,26 M56,26 L47,47 M56,26 L65,47 M74,26 L92,26 M74,26 L65,47 M74,26 L83,47 M92,26 L83,47 M29,47 L47,47 M29,47 L20,68 M29,47 L38,68 M47,47 L65,47 M47,47 L38,68 M47,47 L56,68 M65,47 L83,47 M65,47 L56,68 M65,47 L74,68 M83,47 L74,68 M83,47 L92,68 M20,68 L38,68 M20,68 L29,89 M38,68 L56,68 M38,68 L29,89 M38,68 L47,89 M56,68 L74,68 M56,68 L47,89 M56,68 L65,89 M74,68 L92,68 M74,68 L65,89 M74,68 L83,89 M92,68 L83,89 M29,89 L47,89 M29,89 L20,110 M29,89 L38,110 M47,89 L65,89 M47,89 L38,110 M47,89 L56,110 M65,89 L83,89 M65,89 L56,110 M65,89 L74,110 M83,89 L74,110 M83,89 L92,110 M20,110 L38,110 M38,110 L56,110 M56,110 L74,110 M74,110 L92,110"/>
<g fill="currentColor" stroke="none"><circle cx="20" cy="26" r="4.5"/><circle cx="38" cy="26" r="4.5"/><circle cx="56" cy="26" r="4.5"/><circle cx="74" cy="26" r="4.5"/><circle cx="92" cy="26" r="4.5"/><circle cx="29" cy="47" r="4.5"/><circle cx="47" cy="47" r="4.5"/><circle cx="65" cy="47" r="4.5"/><circle cx="83" cy="47" r="4.5"/><circle cx="20" cy="68" r="4.5"/><circle cx="38" cy="68" r="4.5"/><circle cx="56" cy="68" r="4.5"/><circle cx="74" cy="68" r="4.5"/><circle cx="92" cy="68" r="4.5"/><circle cx="29" cy="89" r="4.5"/><circle cx="47" cy="89" r="4.5"/><circle cx="65" cy="89" r="4.5"/><circle cx="83" cy="89" r="4.5"/><circle cx="20" cy="110" r="4.5"/><circle cx="38" cy="110" r="4.5"/><circle cx="56" cy="110" r="4.5"/><circle cx="74" cy="110" r="4.5"/><circle cx="92" cy="110" r="4.5"/></g>
<g fill="currentColor" stroke="none"><circle cx="150" cy="33" r="4.5"/><circle cx="178" cy="26" r="4.5"/><circle cx="168" cy="54" r="4.5"/><circle cx="128" cy="68" r="4.5"/><circle cx="129" cy="27" r="4.5"/><circle cx="159" cy="100" r="4.5"/><circle cx="134" cy="40" r="4.5"/><circle cx="176" cy="111" r="4.5"/><circle cx="205" cy="23" r="4.5"/><circle cx="195" cy="47" r="4.5"/><circle cx="139" cy="75" r="4.5"/><circle cx="180" cy="60" r="4.5"/><circle cx="189" cy="87" r="4.5"/><circle cx="127" cy="84" r="4.5"/><circle cx="187" cy="75" r="4.5"/><circle cx="193" cy="111" r="4.5"/><circle cx="163" cy="84" r="4.5"/><circle cx="147" cy="59" r="4.5"/><circle cx="154" cy="74" r="4.5"/><circle cx="203" cy="86" r="4.5"/><circle cx="132" cy="54" r="4.5"/><circle cx="126" cy="104" r="4.5"/><circle cx="192" cy="34" r="4.5"/><circle cx="167" cy="33" r="4.5"/><circle cx="137" cy="94" r="4.5"/><circle cx="153" cy="21" r="4.5"/><circle cx="203" cy="62" r="4.5"/><circle cx="178" cy="97" r="4.5"/><circle cx="142" cy="112" r="4.5"/><circle cx="206" cy="100" r="4.5"/><circle cx="172" cy="70" r="4.5"/><circle cx="156" cy="50" r="4.5"/><circle cx="180" cy="47" r="4.5"/><circle cx="154" cy="112" r="4.5"/><circle cx="149" cy="90" r="4.5"/><circle cx="190" cy="22" r="4.5"/><circle cx="206" cy="41" r="4.5"/><circle cx="167" cy="19" r="4.5"/><circle cx="141" cy="21" r="4.5"/><circle cx="204" cy="116" r="4.5"/><circle cx="177" cy="83" r="4.5"/><circle cx="128" cy="116" r="4.5"/></g>
<g stroke-width="1"><path d="M156,30 q3,3 0,6"/><path d="M184,23 q3,3 0,6"/><path d="M174,51 q3,3 0,6"/><path d="M134,65 q3,3 0,6"/><path d="M135,24 q3,3 0,6"/><path d="M165,97 q3,3 0,6"/><path d="M140,37 q3,3 0,6"/><path d="M182,108 q3,3 0,6"/><path d="M211,20 q3,3 0,6"/><path d="M201,44 q3,3 0,6"/></g>
<g fill="currentColor" stroke="none"><circle cx="245" cy="35" r="4.5"/><circle cx="290" cy="28" r="4.5"/><circle cx="262" cy="78" r="4.5"/><circle cx="300" cy="95" r="4.5"/><circle cx="240" cy="108" r="4.5"/><circle cx="285" cy="60" r="4.5"/></g>
<g class="u"><path d="M250,38 L263,43 M257,43 L263,43 L259,39"/><path d="M285,31 L280,44 M280,38 L280,44 L284,40"/><path d="M267,75 L278,66 M275,71 L278,66 L272,67"/><path d="M295,92 L286,85 M292,86 L286,85 L289,90"/><path d="M245,111 L256,112 M250,114 L256,112 L251,109"/><path d="M280,63 L273,78 M273,72 L273,78 L278,74"/></g>
<text x="55" y="145" text-anchor="middle" fill="currentColor" stroke="none">Ice (solid)</text>
<text x="165" y="145" text-anchor="middle" fill="currentColor" stroke="none">Water (liquid)</text>
<text x="275" y="145" text-anchor="middle" fill="currentColor" stroke="none">Steam (gas)</text>
</svg>
caption: Our sketch: in ice the molecules hold fixed places in an open pattern; in water they crowd close and slide past each other; in steam a few fly far apart.
part: 74, 68 | Ice | Molecules fixed in an open hexagonal pattern held by hydrogen bonds; they only vibrate in place.
part: 159, 100 | Liquid water | Molecules touch and attract but roll past one another, always jiggling.
part: 262, 78 | Steam | Molecules far apart, flying straight until they hit something; their hits make pressure.
```

Water has a famous oddity. Most substances shrink when they freeze, because their atoms pack closer in the solid. Ice does the opposite: its pattern, held by **[[hydrogen bonds|hydrogen-bond]]** between neighbouring molecules, is full of open gaps, so ice is **less dense** than water (about 917 kg/m³ against 1000). That is why ice floats, why lakes freeze from the top down and why fish survive the winter underneath.

```ng-compare
id: l01-states-compare
title: Solid, liquid and gas, seen as molecules
cols: Arrangement | Motion and shape
row: Solid (ice) | fixed places in a pattern | vibrate in place; keeps its shape
row: Liquid (water) | close, no fixed places | jiggle and slide; keeps its volume
row: Gas (steam) | far apart, about 12 × wider | fly freely; keeps neither
```

```ng-draw
id: l01-draw-three-states
title: Draw ice, water and steam as molecules
svg: ref: notes#l01-three-states
time: 4
```

```ng-mnemonic
id: l01-locked-rolling-flying
title: The three states in three words
trick: **Locked, rolling, flying**
meaning: Solid: molecules **locked** in a pattern. Liquid: molecules **rolling** past each other. Gas: molecules **flying** free.
prompt: Describe solid, liquid and gas in one word each, then explain each word.
```

```ng-explain
id: l01-why-ice-floats
prompt: In three lines, explain with molecules why ice floats on water while most solids sink in their own liquid.
lines: 3
```

**In one breath:** in a solid the molecules hold fixed places in a crystal and only vibrate; melting is the vibration growing until they break free. Ice's open hydrogen-bonded pattern makes it less dense than water, so it floats.

## 1-3 · Evaporation: why blowing on tea cools it

Look closely at the surface of water in an open glass. Molecules at the surface are jiggling like all the others, and now and then one gets an unusually hard kick from below, hard enough to break free of its neighbours' pull. It escapes into the air: that is **[[evaporation]]**. At the same time, water molecules already in the air above sometimes hit the surface and stick. Evaporation is a two-way traffic.

```ng-figure
id: l01-evaporation
title: Traffic at a water surface
svg:
<svg viewBox="0 0 320 200" role="img" aria-label="Surface of water: molecules in the liquid, a fast one escaping upward, one vapour molecule returning, and air molecules above" fill="none" stroke="currentColor" stroke-width="1.4" font-size="11">
<rect x="10" y="115" width="300" height="75" class="uf" fill-opacity="0.12" stroke="none"/>
<path d="M10,115 H310" class="u" stroke-width="2"/>
<g fill="currentColor" stroke="none"><circle cx="194" cy="153" r="4"/><circle cx="289" cy="135" r="4"/><circle cx="212" cy="139" r="4"/><circle cx="273" cy="157" r="4"/><circle cx="235" cy="148" r="4"/><circle cx="92" cy="161" r="4"/><circle cx="294" cy="163" r="4"/><circle cx="114" cy="157" r="4"/><circle cx="211" cy="158" r="4"/><circle cx="246" cy="142" r="4"/><circle cx="130" cy="156" r="4"/><circle cx="267" cy="123" r="4"/><circle cx="21" cy="142" r="4"/><circle cx="45" cy="158" r="4"/><circle cx="81" cy="128" r="4"/><circle cx="175" cy="163" r="4"/><circle cx="162" cy="145" r="4"/><circle cx="149" cy="140" r="4"/><circle cx="214" cy="127" r="4"/><circle cx="118" cy="126" r="4"/><circle cx="43" cy="145" r="4"/><circle cx="69" cy="154" r="4"/><circle cx="113" cy="144" r="4"/><circle cx="225" cy="141" r="4"/><circle cx="129" cy="140" r="4"/><circle cx="81" cy="143" r="4"/><circle cx="20" cy="163" r="4"/><circle cx="99" cy="145" r="4"/><circle cx="35" cy="131" r="4"/><circle cx="165" cy="124" r="4"/><circle cx="67" cy="135" r="4"/><circle cx="276" cy="141" r="4"/><circle cx="202" cy="126" r="4"/><circle cx="174" cy="135" r="4"/><circle cx="260" cy="164" r="4"/><circle cx="235" cy="129" r="4"/><circle cx="52" cy="137" r="4"/><circle cx="158" cy="164" r="4"/><circle cx="193" cy="136" r="4"/><circle cx="254" cy="126" r="4"/><circle cx="259" cy="144" r="4"/><circle cx="247" cy="165" r="4"/><circle cx="291" cy="147" r="4"/><circle cx="181" cy="151" r="4"/><circle cx="151" cy="125" r="4"/><circle cx="21" cy="124" r="4"/><circle cx="96" cy="130" r="4"/><circle cx="301" cy="135" r="4"/><circle cx="80" cy="161" r="4"/><circle cx="302" cy="154" r="4"/><circle cx="150" cy="153" r="4"/><circle cx="55" cy="150" r="4"/><circle cx="233" cy="160" r="4"/><circle cx="186" cy="125" r="4"/><circle cx="55" cy="165" r="4"/><circle cx="133" cy="126" r="4"/><circle cx="53" cy="125" r="4"/><circle cx="187" cy="164" r="4"/><circle cx="200" cy="162" r="4"/><circle cx="284" cy="123" r="4"/><circle cx="34" cy="165" r="4"/><circle cx="70" cy="122" r="4"/><circle cx="31" cy="151" r="4"/><circle cx="140" cy="164" r="4"/><circle cx="302" cy="123" r="4"/><circle cx="221" cy="165" r="4"/><circle cx="139" cy="146" r="4"/><circle cx="204" cy="148" r="4"/><circle cx="108" cy="133" r="4"/><circle cx="249" cy="153" r="4"/></g>
<g fill="currentColor" stroke="none"><circle cx="80" cy="48" r="4"/><circle cx="210" cy="52" r="4"/><circle cx="150" cy="80" r="4"/><circle cx="40" cy="95" r="4"/><circle cx="285" cy="40" r="4"/></g>
<g stroke-width="1.2"><circle cx="267" cy="72" r="4"/><circle cx="273" cy="72" r="4"/><circle cx="127" cy="40" r="4"/><circle cx="133" cy="40" r="4"/><circle cx="177" cy="100" r="4"/><circle cx="183" cy="100" r="4"/><circle cx="52" cy="62" r="4"/><circle cx="58" cy="62" r="4"/><circle cx="237" cy="95" r="4"/><circle cx="243" cy="95" r="4"/></g>
<g stroke="#E0B400" stroke-width="2"><path d="M80,110 L80,58 M83,63 L80,58 L77,63"/></g>
<g class="u" stroke-width="1.6"><path d="M210,60 L210,108 M207,103 L210,108 L213,103"/></g>
<text x="14" y="22" text-anchor="start" fill="currentColor" stroke="none">air with some water vapour</text>
<text x="16" y="184" text-anchor="start" fill="currentColor" stroke="none">liquid water</text>
</svg>
caption: Our sketch: a fast molecule escapes from the surface, a vapour molecule returns, and air molecules (pairs) move above.
part: 80, 48 | Escaping molecule | Only an unusually fast one can break free of its neighbours' pull.
part: 210, 52 | Returning molecule | Vapour molecules hit the surface and stick; the more vapour above, the more come back.
part: 270, 72 | Air molecule | Nitrogen and oxygen; they bump the vapour molecules around but do not stop evaporation.
part: 250, 115 | Surface | Where the two-way traffic happens.
```

Close the glass with a lid and wait. Vapour builds up above the water until as many molecules return each second as leave. Nothing seems to change any more, but the traffic has not stopped: it has balanced. This is a **[[dynamic equilibrium]]**, and the pressure of the vapour at that balance is the **[[vapour pressure]]** of water at that temperature.

Now two everyday puzzles answer themselves:

- **Why does an open glass dry out?** Without a lid, the vapour drifts away, so fewer molecules come back than leave.
- **Why does evaporation cool?** The molecules that escape are the fastest ones. Take away the fastest and the average jiggling of those left behind drops, and lower average jiggling *is* a lower temperature. Every kilogram that evaporates carries away its [[latent heat]], about 2.4 MJ near body temperature.

Blowing on hot tea does both jobs: it sweeps the vapour away so molecules cannot return, and it lets the fastest keep escaping, so the tea cools.

```ng-mnemonic
id: l01-fastest-flee
title: Why evaporation cools
trick: **The fastest flee first**
meaning: Only the fastest molecules escape, so the slower ones left behind have less average energy: the liquid is cooler.
prompt: Why does a liquid cool when it evaporates?
```

:::formula Heat carried away by evaporation
$Q = mL$, cooling power $P = \dfrac{mL}{t}$

$L \approx 2.4\times10^6$ J/kg for water near 30–40 °C ($2.26\times10^6$ at 100 °C).
:::

```ng-numerical
id: l01-sweat-power
title: How much does sweating cool you?
question: During a run, {{m}} g of sweat evaporates from your skin in one hour. Taking $L = 2.4\times10^6$ J/kg, at what rate (in watts) is heat carried away?
var: m | 200 | 1000 | 100
answer: m/1000*2.4e6/3600
unit: W
dp: 0
tol: 2
step: $Q = mL = {{m/1000}}\times2.4\times10^6 = {{m/1000*2.4:2}}\times10^{6}$ J
step: $P = \dfrac{Q}{t} = \dfrac{Q}{3600\ \text{s}} =$ **{{m/1000*2.4e6/3600:0}} W**
```

```ng-draw
id: l01-draw-evaporation
title: Draw the traffic at a water surface
svg: ref: notes#l01-evaporation
time: 3
```

```ng-explain
id: l01-closed-jar
prompt: A jar half full of water is sealed. In three lines, explain why the water level stops falling even though molecules are still leaving the surface.
lines: 3
```

**In one breath:** evaporation is the fastest surface molecules escaping, while vapour molecules return; in a closed jar the two rates balance (dynamic equilibrium). Taking away the fastest molecules lowers the average jiggling, so evaporation cools.

## 1-3 · Dissolving: salt in water

Drop a crystal of common salt into water. Salt is not made of molecules but of **[[ions|ion]]**: sodium atoms that have given away an electron (Na⁺) and chlorine atoms that have taken one (Cl⁻), stacked in a strict alternating crystal. Water molecules are lopsided, slightly negative on the oxygen side and slightly positive on the hydrogen side, so they crowd round the ions at the crystal's edge and tug. Now and then an ion is pulled loose and wanders off inside a jacket of water molecules. That is dissolving.

```ng-steps
id: l01-salt-dissolves
title: How salt dissolves, ion by ion
svg:
<svg viewBox="0 0 320 170" role="img" aria-label="A salt crystal of alternating sodium and chloride ions; water molecules surround an edge ion, pull it into the water, and some ions settle back" fill="none" stroke="currentColor" stroke-width="1.4" font-size="11">
<g data-step="1"><circle cx="35" cy="45" r="6" class="uf" stroke="none"/><circle cx="59" cy="45" r="9" stroke-width="1.6"/><circle cx="83" cy="45" r="6" class="uf" stroke="none"/><circle cx="107" cy="45" r="9" stroke-width="1.6"/><circle cx="35" cy="69" r="9" stroke-width="1.6"/><circle cx="59" cy="69" r="6" class="uf" stroke="none"/><circle cx="83" cy="69" r="9" stroke-width="1.6"/><circle cx="35" cy="93" r="6" class="uf" stroke="none"/><circle cx="59" cy="93" r="9" stroke-width="1.6"/><circle cx="83" cy="93" r="6" class="uf" stroke="none"/><circle cx="107" cy="93" r="9" stroke-width="1.6"/><circle cx="35" cy="117" r="9" stroke-width="1.6"/><circle cx="59" cy="117" r="6" class="uf" stroke="none"/><circle cx="83" cy="117" r="9" stroke-width="1.6"/><circle cx="107" cy="117" r="6" class="uf" stroke="none"/></g>
<g data-step="2"><circle cx="107" cy="69" r="9" stroke-width="1.6"/><circle cx="128" cy="58" r="4" fill="currentColor" stroke="none"/><circle cx="132" cy="63" r="2.5" fill="currentColor" stroke="none"/><circle cx="132" cy="53" r="2.5" fill="currentColor" stroke="none"/><circle cx="130" cy="82" r="4" fill="currentColor" stroke="none"/><circle cx="134" cy="87" r="2.5" fill="currentColor" stroke="none"/><circle cx="134" cy="77" r="2.5" fill="currentColor" stroke="none"/><circle cx="118" cy="95" r="4" fill="currentColor" stroke="none"/><circle cx="115" cy="102" r="2.5" fill="currentColor" stroke="none"/><circle cx="125" cy="96" r="2.5" fill="currentColor" stroke="none"/></g>
<g data-step="3"><path d="M120,69 H182" stroke-dasharray="4 3"/><circle cx="205" cy="69" r="6" class="uf" stroke="none"/><circle cx="205" cy="47" r="4" fill="currentColor" stroke="none"/><circle cx="200" cy="51" r="2.5" fill="currentColor" stroke="none"/><circle cx="210" cy="51" r="2.5" fill="currentColor" stroke="none"/><circle cx="226" cy="69" r="4" fill="currentColor" stroke="none"/><circle cx="222" cy="64" r="2.5" fill="currentColor" stroke="none"/><circle cx="222" cy="74" r="2.5" fill="currentColor" stroke="none"/><circle cx="205" cy="91" r="4" fill="currentColor" stroke="none"/><circle cx="210" cy="87" r="2.5" fill="currentColor" stroke="none"/><circle cx="200" cy="87" r="2.5" fill="currentColor" stroke="none"/><circle cx="184" cy="69" r="4" fill="currentColor" stroke="none"/><circle cx="188" cy="74" r="2.5" fill="currentColor" stroke="none"/><circle cx="188" cy="64" r="2.5" fill="currentColor" stroke="none"/></g>
<g data-step="4"><circle cx="240" cy="135" r="9" stroke-width="1.6"/><g class="u" stroke-width="1.6"><path d="M228,128 L140,124 M146,122 L140,124 L145,127"/></g><text x="300" y="30" text-anchor="end" fill="currentColor" stroke="none">in and out balance</text></g>
<text x="20" y="160" text-anchor="start" fill="currentColor" stroke="none">crystal</text>
</svg>
step: **A salt crystal** is an alternating stack of small Na⁺ ions (filled) and larger Cl⁻ ions (rings).
step: **Water molecules gather** round an ion at the edge: their oxygen ends face Na⁺, their hydrogen ends face Cl⁻.
step: **An ion is pulled loose** and drifts away wrapped in water molecules.
step: **Ions also come back.** When as many ions return to the crystal as leave it, the solution is saturated.
```

The two-way traffic shows up again. Dissolved ions wander about, and some bump into the crystal and stick back on. Add enough salt and you reach a point where ions rejoin the crystal as fast as they leave: the **[[saturated solution]]**. Stir all you like, no more salt "disappears". Cool or evaporate a saturated solution and the return traffic wins: ions settle out as fresh crystals, a **[[precipitate]]** (that is how salt pans on the coast of Gujarat make salt).

```ng-explain
id: l01-saturated
prompt: In three lines, explain with ions why stirring cannot make unlimited salt dissolve in a glass of water.
lines: 3
```

**In one breath:** salt is a crystal of Na⁺ and Cl⁻ ions; lopsided water molecules surround edge ions and pull them into solution. Ions also return, and when the rates balance the solution is saturated.

## 1-4 · Chemical reactions: atoms swap partners

So far atoms have only moved about. In a **chemical reaction** they change partners. The everyday example is burning, or **[[combustion]]**. Carbon atoms in coal or charcoal and oxygen molecules in the air attract strongly. When an oxygen molecule comes close enough to a hot carbon atom, they snap together into a new molecule, carbon dioxide. They come together so hard that the new molecule shoots away with a lot of energy and shakes everything it hits: that extra jiggling is heat, and if it is violent enough, the glow of the fire.

```ng-steps
id: l01-carbon-burns
title: Carbon burns, atom by atom
svg:
<svg viewBox="0 0 320 150" role="img" aria-label="A carbon atom and an oxygen molecule collide and join into carbon dioxide; the energy released shakes neighbouring molecules" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<g data-step="1"><circle cx="45" cy="75" r="12" fill="currentColor" stroke="none"/><circle cx="110" cy="75" r="10" class="u"/><circle cx="128" cy="75" r="10" class="u"/>
<text x="45" y="132" text-anchor="middle" fill="currentColor" stroke="none">C</text><text x="119" y="132" text-anchor="middle" fill="currentColor" stroke="none">O₂</text></g>
<g data-step="2" stroke-width="1.8"><path d="M62,60 L92,60 M87,63 L92,60 L87,57"/><path d="M100,52 L70,52 M75,49 L70,52 L75,55"/></g>
<g data-step="3"><path d="M150,75 H178" stroke-width="2"/><path d="M172,69 L180,75 L172,81"/><circle cx="220" cy="75" r="10" class="u"/><circle cx="240" cy="75" r="12" fill="currentColor" stroke="none"/><circle cx="260" cy="75" r="10" class="u"/><text x="240" y="132" text-anchor="middle" fill="currentColor" stroke="none">CO₂</text></g>
<g data-step="4"><path d="M261,83 L270,86 M251,94 L256,103 M229,94 L224,103 M219,83 L210,86 M219,67 L210,64 M261,67 L270,64 " stroke="#E0B400" stroke-width="2.2"/><circle cx="290" cy="30" r="4" fill="currentColor" stroke="none"/><path d="M296,27 q3,3 0,6 M300,25 q4,5 0,10" stroke-width="1"/><circle cx="180" cy="30" r="4" fill="currentColor" stroke="none"/><path d="M186,27 q3,3 0,6 M190,25 q4,5 0,10" stroke-width="1"/></g>
</svg>
step: **A carbon atom and an oxygen molecule** come near each other on a hot surface.
step: **They collide** hard enough to overcome the initial push-back.
step: **They join** into carbon dioxide, $\ce{C + O2 -> CO2}$, releasing energy.
step: **The energy shakes the neighbours:** hotter molecules hit more carbon atoms, so the burning keeps itself going (heat and light).
```

Two big ideas sit in that picture. First, **atoms are not created or destroyed**, only rearranged, so mass is conserved: 12 g of carbon and 32 g of oxygen make exactly 44 g of carbon dioxide (**[[conservation of mass]]**). Second, chemical energies are far larger than ordinary thermal jiggling, which is why a fire, once started, keeps itself going. If too little oxygen reaches the carbon, a different molecule forms, carbon monoxide (CO), which is poisonous; that is why a coal angithi in a closed room is dangerous.

The same atom-by-atom picture explains the most complex chemistry, even the smell of a flower: the scent of violets comes from one particular arrangement of carbon, hydrogen and oxygen atoms reaching your nose. And, Feynman's boldest claim, everything that living things do can in principle be understood as atoms jiggling and rearranging according to the laws of physics.

:::formula Energy released per molecule
$E_\text{molecule} = \dfrac{\Delta H}{N_A}$, and $1\ \text{eV} = 1.602\times10^{-19}$ J

Burning carbon: $\Delta H = 394$ kJ/mol $\Rightarrow$ about 4 eV per CO₂.
:::

:::formula Average thermal energy of a molecule
$\overline{KE} = \tfrac32 kT$, $k = 1.381\times10^{-23}$ J/K

At 300 K: about $6.2\times10^{-21}$ J $\approx 0.04$ eV.
:::

```ng-numerical
id: l01-chemical-vs-thermal
title: Chemical energy against thermal jiggling
question: Burning carbon releases {{H}} kJ per mole of CO₂. How many times larger is the energy per molecule than the average thermal energy $\tfrac32 kT$ at {{T}} K? ($N_A = 6.022\times10^{23}$, $k = 1.381\times10^{-23}$ J/K)
var: H | 300 | 400 | 10
var: T | 250 | 400 | 25
let: e = H*1000/6.022e23
let: t = 1.5*1.381e-23*T
answer: e/t
unit: times
dp: 0
tol: 2
step: Per molecule: $\dfrac{ {{H}}\times10^{3} }{6.022\times10^{23}} = {{e*1e19:2}}\times10^{-19}$ J
step: Thermal: $\tfrac32\times1.381\times10^{-23}\times{{T}} = {{t*1e21:2}}\times10^{-21}$ J
step: Ratio $=$ **{{e/t:0}}**: a reaction kicks much harder than heat does
```

```ng-fill
id: l01-mass-balance
title: Atoms are only rearranged
cols: Reaction | In (g) | Out (g)
row: C + O₂ → CO₂ | 12 + 32 | [[44]]
row: 2C + O₂ → 2CO | 24 + 32 | [[56]]
row: 2H₂ + O₂ → 2H₂O | 4 + 32 | [[36]]
```

:::tip Where Feynman goes next
Lecture 3 carries the atomic picture into chemistry, biology, astronomy and geology; Lecture 4 makes "energy is conserved" precise.
:::

**In one breath:** in a reaction atoms swap partners but are never made or destroyed, so mass is conserved. Carbon and oxygen join into CO₂ with an energy kick about a hundred times bigger than thermal jiggling, so a fire keeps itself going.

## Explain it to a friend

Feynman's test of understanding: can you explain it simply to someone who has not studied it? Close the app and do this on paper first.

```ng-explain
id: l01-explain-to-a-friend
prompt: Explain to a friend in Class 9, in six lines and without any formulas, how the idea "everything is made of jiggling atoms" explains (a) steam pushing a lid, (b) ice floating and (c) wet clothes drying.
lines: 6
answer: (a) Steam molecules fly about and keep hitting the lid; each hit is a tiny push, and billions of hits a second add up to a force. (b) In ice the molecules lock into an open pattern with gaps, so ice takes more room than the same water and floats. (c) The fastest water molecules on the cloth escape into the air; wind carries them away so few come back, and slowly all the water leaves.
```

**In one breath:** the single most useful sentence in science is that everything is made of atoms in perpetual motion, attracting at a little distance and repelling when squeezed; steam, ice, evaporation, dissolving and burning are all that sentence at work.
