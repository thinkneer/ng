# Lecture 3 · The Relation of Physics to Other Sciences

**Read the lecture:** [Feynman Lectures, Vol I, Lecture 3](https://www.feynmanlectures.caltech.edu/I_03.html), free on Caltech's site. Read it once straight through, then come back here to understand it, draw it and test yourself.

Physics is the most basic science: every other science deals with atoms, and atoms obey the rules from Lecture 2. But Feynman is careful not to boast. Knowing the rules of chess does not make you a grandmaster, and knowing the laws of atoms does not tell a chemist which medicine will work or a geologist why a mountain rose where it did. In this lecture he walks through chemistry, biology, astronomy, geology and psychology, asking two questions each time: how does physics help here, and what is still not understood? It is a lecture of ideas, but we will put numbers on several of them so you can feel the sizes on paper.

:::tip You need from earlier
- Atoms, nuclei and the four interactions (Lectures 1 and 2)
- Mass–energy, $E = mc^2$, and nuclear fusion (Class 12 Physics, Nuclei)
- DNA, genes and protein synthesis (Class 12 Biology, Molecular Basis of Inheritance)
- Radioactive decay and half-life (Class 12 Physics, Nuclei)
:::

## 3-1 · Physics underneath everything

Every science studies something made of atoms, so in principle every science rests on physics. Feynman uses this lecture to show the connections, and to show something just as important: a long list of questions physics cannot yet answer. A science is not "solved" just because its atoms obey known laws. Going from the laws to the behaviour of a cell, a storm or a brain is often far too hard to do in practice, and new ideas are needed at every level.

```ng-fill
id: l03-sciences-and-physics
title: What each science borrows from physics
cols: Science | What physics gives it | What is still hard
row: Chemistry | [[quantum mechanics of electrons]] | predicting complex reactions exactly
row: Biology | [[the motion and forces of molecules]] | [[how the whole cell and brain work]]
row: Astronomy | [[spectra and nuclear reactions]] | how galaxies formed
row: Geology | [[heat flow, convection, radioactivity]] | predicting earthquakes and weather
```

**In one breath:** every science is built of atoms, so physics underlies them all. But knowing the rules is not the same as being able to work out everything they lead to, and each science has its own hard problems.

## 3-2 · Chemistry

Chemistry is the science closest to physics. Feynman says that, in principle, inorganic chemistry is completely explained by quantum mechanics: the periodic table, valence, why sodium and chlorine bind, why noble gases do not react. All of it follows from electrons arranging themselves around nuclei under electric forces. The catch is the word "principle": exact calculations for anything bigger than a few atoms are so hard that chemists still rely on rules of thumb and experiments.

Another branch of physics was born partly in chemistry: **[[statistical mechanics]]**, the study of heat from the point of view of enormous numbers of atoms. One of its key results tells you why chemistry depends so strongly on temperature. In a reaction, two molecules must collide with at least a certain energy $E$, the activation energy. The fraction of collisions with that much energy goes as the [[Boltzmann factor]]:

:::formula Boltzmann factor
fraction with energy above $E \propto e^{-E/kT}$

$k = 8.617\times10^{-5}$ eV/K; $kT \approx 0.026$ eV at 300 K.
:::

Because $E$ (around half an electronvolt) is about twenty times larger than $kT$, a small rise in temperature makes a large change in the fraction. That is why food spoils faster in summer and why a fever speeds up the body's chemistry.

```ng-graph
id: l03-boltzmann-graph
title: How much faster does a reaction run when warmer?
x: T (K) | 270 | 370
y: rate ÷ rate at 300 K | 0 | 30
curve: ratio | exp(E/8.617e-5*(1/300 - 1/x))
slider: E | activation energy $E$ (eV) | 0.2 | 1.0 | 0.05 | 0.5
preset: Typical reaction | E=0.5
preset: Very sensitive reaction | E=0.9
note: With $E = 0.5$ eV, warming from 300 K to 310 K almost doubles the rate. The bigger the activation energy, the steeper the curve.
```

```ng-numerical
id: l03-rate-ratio
title: Warmer by a few degrees
question: A reaction has activation energy {{E}} eV. By what factor does its rate grow when the temperature rises from 300 K to {{T}} K? Use rate $\propto e^{-E/kT}$, $k = 8.617\times10^{-5}$ eV/K.
var: E | 0.3 | 0.9 | 0.1
var: T | 305 | 330 | 5
let: r = exp(E/8.617e-5*(1/300 - 1/T))
answer: r
unit: times
dp: 2
tol: 2
step: $\dfrac{E}{k} = \dfrac{ {{E}} }{8.617\times10^{-5}} = {{E/8.617e-5:0}}$ K
step: $\dfrac{1}{300} - \dfrac{1}{ {{T}} } = {{(1/300-1/T)*1e5:2}}\times10^{-5}$ K⁻¹
step: Ratio $= e^{ {{E/8.617e-5*(1/300-1/T):2}} } =$ **{{r:2}}**
```

Organic chemistry, the chemistry of carbon compounds, grows into biochemistry, which leads straight into living things.

**In one breath:** chemistry is quantum mechanics of electrons in principle, but too hard to calculate exactly in practice. Statistical mechanics explains why reactions are so sensitive to temperature: the energetic fraction goes as $e^{-E/kT}$.

## 3-3 · Biology

Biology is where Feynman spends the most time, because it is full of physics problems in disguise. Take the **[[nerve impulse]]**. A nerve cell, or [[neuron]], is a long thin tube with a thin skin, the membrane. Pumps in the membrane keep different amounts of ions inside and outside, so there is a small voltage across it. A signal is a wave of change in that voltage: the membrane lets ions rush through at one spot, which triggers the next spot, and so on down the fibre. It is electrical, but it is not a current in a wire; it travels at only about 1 to 100 m/s.

```ng-figure
id: l03-neuron
title: A nerve cell
svg:
<svg viewBox="0 0 330 150" role="img" aria-label="A nerve cell: branching dendrites, a cell body with a nucleus, a long axon wrapped in myelin segments, and branching terminals at the far end" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<circle cx="60" cy="80" r="22" fill="currentColor" fill-opacity="0.12"/>
<circle cx="60" cy="80" r="7" class="uf" stroke="none"/>
<path d="M42,67 L26,52 L14,50 M26,52 L22,38 M45,97 L28,112 L16,114 M28,112 L26,126 M55,58 L50,40 L40,32 M50,40 L58,28"/>
<path d="M82,80 H270"/>
<g class="uf" fill-opacity="0.35" stroke="none"><rect x="95" y="73" width="30" height="14" rx="6"/><rect x="133" y="73" width="30" height="14" rx="6"/><rect x="171" y="73" width="30" height="14" rx="6"/><rect x="209" y="73" width="30" height="14" rx="6"/></g>
<path d="M270,80 L292,62 L312,58 M292,62 L300,50 M270,80 L296,82 L316,80 M270,80 L290,100 L310,106"/>
<g fill="currentColor" stroke="none"><circle cx="312" cy="58" r="3"/><circle cx="300" cy="50" r="3"/><circle cx="316" cy="80" r="3"/><circle cx="310" cy="106" r="3"/></g>
<path d="M110,55 H230 M224,51 L230,55 L224,59" stroke="#E0B400" stroke-width="2.2"/>
<text x="170" y="40" text-anchor="middle" fill="currentColor" stroke="none">signal, about 1 to 100 m/s</text>
<text x="60" y="145" text-anchor="middle" fill="currentColor" stroke="none">cell body</text>
<text x="170" y="120" text-anchor="middle" fill="currentColor" stroke="none">axon in myelin</text>
<text x="292" y="140" text-anchor="middle" fill="currentColor" stroke="none">terminals</text>
</svg>
caption: Our sketch: signals come in on the dendrites, pass the cell body and travel down the axon to the terminals, which pass them to the next cell.
part: 22, 38 | Dendrites | Short branches that receive signals from other cells.
part: 60, 80 | Cell body | Holds the nucleus; adds up incoming signals.
part: 186, 80 | Axon with myelin | Long fibre; the fatty myelin wrapping makes the signal travel faster.
part: 312, 58 | Terminals | Pass the signal chemically to the next cell across a tiny gap.
```

```ng-draw
id: l03-draw-neuron
title: Draw and label a nerve cell
svg: ref: notes#l03-neuron
time: 3
```

```ng-numerical
id: l03-nerve-delay
title: How long does a message take to reach your foot?
question: A nerve signal travels {{d}} m from the spinal cord to a toe at {{v}} m/s. How long does it take, in milliseconds?
var: d | 0.6 | 1.2 | 0.1
var: v | 20 | 100 | 10
answer: d/v*1000
unit: ms
dp: 1
tol: 2
step: $t = \dfrac{d}{v} = \dfrac{ {{d}} }{ {{v}} }$ s
step: $t =$ **{{d/v*1000:1}} ms**: slow next to electricity in a wire, which is why reflexes take a noticeable moment
```

Next, chemistry inside the cell. Almost every reaction a cell needs would run far too slowly at body temperature on its own. Special molecules called [[enzymes|enzyme]] speed each one up enormously, and each enzyme does one job. Enzymes are **[[proteins|protein]]**: long chains built from about twenty kinds of [[amino acids|amino-acid]], folded into a definite shape. The shape is what does the work, gripping just the right molecules and bringing them together.

Where do the instructions for making proteins come from? From **[[DNA]]**, a long double chain whose links come in four kinds, the bases A, T, G and C. Three bases in a row name one amino acid. Why three? Two bases give only $4^2 = 16$ combinations, too few for twenty amino acids; three give $4^3 = 64$, which is enough with room to spare.

```ng-steps
id: l03-dna-to-protein
title: From DNA to a working protein
svg:
<svg viewBox="0 0 330 140" role="img" aria-label="DNA is copied into a messenger strand, which a ribosome reads three letters at a time to join amino acids into a chain that folds into a protein" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M15,30 q10,-14 20,0 t20,0 t20,0 t20,0" stroke-width="2"/><path d="M15,30 q10,14 20,0 t20,0 t20,0 t20,0" class="u" stroke-width="2"/>
<text x="55" y="62" text-anchor="middle" fill="currentColor" stroke="none">DNA</text>
<g data-step="1"><path d="M110,30 H140 M134,26 L140,30 L134,34"/><path d="M150,30 H230" class="u" stroke-width="2.5"/><text x="190" y="18" text-anchor="middle" fill="currentColor" stroke="none">messenger copy</text></g>
<g data-step="2"><ellipse cx="190" cy="48" rx="26" ry="14" fill="currentColor" fill-opacity="0.15"/><text x="190" y="80" text-anchor="middle" fill="currentColor" stroke="none">ribosome</text></g>
<g data-step="3" stroke="none"><circle cx="230" cy="105" r="6" fill="#E0B400"/><circle cx="246" cy="105" r="6" class="uf"/><circle cx="262" cy="105" r="6" fill="currentColor" fill-opacity="0.5"/><circle cx="278" cy="105" r="6" class="uf"/><circle cx="294" cy="105" r="6" fill="currentColor" fill-opacity="0.5"/><path d="M205,60 L226,98" stroke="currentColor" stroke-width="1.2"/></g>
<g data-step="4"><path d="M290,55 q20,10 10,30 q-12,20 -30,8" stroke-width="2"/><text x="322" y="30" text-anchor="end" fill="currentColor" stroke="none">folded protein</text></g>
</svg>
step: **Copy.** A stretch of DNA (a gene) is copied into a single messenger strand.
step: **Carry.** The messenger strand travels to a ribosome, the cell's assembly machine.
step: **Build.** The ribosome reads three bases at a time and joins the matching amino acid to a growing chain.
step: **Fold.** The finished chain folds into its own shape, and the shape makes it a working enzyme or structure.
```

```ng-mnemonic
id: l03-copy-carry-build
title: How a gene becomes a protein
trick: **Copy, carry, build, fold**
meaning: DNA is **copied** into a messenger strand, **carried** to a ribosome, read three letters at a time to **build** a chain, which **folds** into a working protein.
prompt: Name the four stages from a gene to a working protein.
```

```ng-mnemonic
id: l03-four-three-sixtyfour
title: Why the genetic code uses three letters
trick: **4 letters, 3 a word, 64 words**
meaning: Four bases taken **3** at a time give $4^3 = 64$ words, enough for **20** amino acids; 2 at a time give only 16.
prompt: Why must a codon have three bases?
```

Feynman's point is that every one of these processes is atoms moving under physical laws. Nothing extra is needed; but the machinery is so intricate that understanding it is a science of its own.

**In one breath:** nerve signals are waves of ion flow along a membrane at 1 to 100 m/s; enzymes are folded proteins that speed up one reaction each; DNA spells proteins in three-letter words because $4^3 = 64 \ge 20$.

## 3-4 · Astronomy

Astronomy gave physics one of its greatest surprises: the stars are made of the same atoms as the Earth. Each element gives out and absorbs light only at its own set of wavelengths, its **[[spectral lines|spectral-line]]**, like a barcode. Spread starlight into a spectrum and you can read off which elements are there. Helium was found in the Sun's spectrum before it was found on Earth.

Physics also answered why stars shine. The Sun's energy comes from **nuclear [[fusion]]**: deep in its core, hydrogen nuclei are squeezed together into helium. The mass of one helium nucleus is about 0.7 % less than the four hydrogen nuclei that made it, and that missing mass comes out as energy, $E = mc^2$.

```ng-steps
id: l03-sun-fusion
title: How the Sun turns hydrogen into helium
svg:
<svg viewBox="0 0 330 140" role="img" aria-label="Four hydrogen nuclei join step by step into one helium nucleus, releasing energy as light and fast particles" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<g stroke="none"><circle cx="30" cy="40" r="9" class="uf"/><circle cx="30" cy="70" r="9" class="uf"/><circle cx="30" cy="100" r="9" class="uf"/><circle cx="30" cy="130" r="9" class="uf"/></g>
<text x="62" y="20" text-anchor="middle" fill="currentColor" stroke="none">4 hydrogen</text>
<g data-step="1"><path d="M48,85 H95 M89,81 L95,85 L89,89"/><text x="72" y="74" text-anchor="middle" fill="currentColor" stroke="none">squeeze</text></g>
<g data-step="2"><circle cx="135" cy="85" r="22" fill="currentColor" fill-opacity="0.15"/><text x="135" y="125" text-anchor="middle" fill="currentColor" stroke="none">10⁷ K core</text></g>
<g data-step="3"><path d="M165,85 H200 M194,81 L200,85 L194,89"/><g stroke="none"><circle cx="225" cy="78" r="9" class="uf"/><circle cx="241" cy="78" r="9" fill="currentColor" fill-opacity="0.5"/><circle cx="225" cy="94" r="9" fill="currentColor" fill-opacity="0.5"/><circle cx="241" cy="94" r="9" class="uf"/></g><text x="233" y="125" text-anchor="middle" fill="currentColor" stroke="none">1 helium</text></g>
<g data-step="4" stroke="#E0B400" stroke-width="2.2"><path d="M258,70 L280,52 M258,86 L290,86 M258,102 L280,120"/><text x="322" y="28" text-anchor="end" fill="currentColor" stroke="none">0.7 % of mass</text><text x="322" y="42" text-anchor="end" fill="currentColor" stroke="none">as energy</text></g>
</svg>
step: **Four hydrogen nuclei** (protons) are the fuel.
step: **The core is hot and dense:** about $10^7$ K, so protons collide hard enough to overcome their electric repulsion.
step: **In a chain of steps** they join into one helium nucleus (two protons turn into neutrons on the way).
step: **About 0.7 % of the mass disappears** and comes out as energy, $E = \Delta m\,c^2$: the sunlight that reaches us.
```

```ng-mnemonic
id: l03-four-in-one-out
title: The Sun's fusion in one line
trick: **Four in, one out, 0.7 off**
meaning: **Four** hydrogen nuclei go **in**, **one** helium nucleus comes **out**, and **0.7 %** of the mass is lost as energy.
prompt: Summarise hydrogen fusion in the Sun in one line.
```

:::formula Mass turned into energy
$\dfrac{\Delta m}{\Delta t} = \dfrac{L}{c^2}$

$L$ = power output; Sun $L = 3.83\times10^{26}$ W, so $\Delta m/\Delta t \approx 4.3\times10^9$ kg/s.
:::

```ng-numerical
id: l03-star-mass-loss
title: How much mass does a star turn into light?
question: A star shines with power {{n}} times the Sun's ($L_\odot = 3.83\times10^{26}$ W). How much mass does it turn into energy each second, in units of $10^9$ kg? ($c = 3.00\times10^8$ m/s)
var: n | 0.5 | 5 | 0.5
let: m = n*3.83e26/9e16
answer: m/1e9
unit: × 10⁹ kg/s
dp: 2
tol: 2
step: $L = {{n}}\times3.83\times10^{26} = {{n*3.83:2}}\times10^{26}$ W
step: $\dfrac{\Delta m}{\Delta t} = \dfrac{L}{c^2} = \dfrac{ {{n*3.83:2}}\times10^{26} }{9.00\times10^{16}} =$ **{{m/1e9:2}} × 10⁹ kg/s**
```

Will the Sun run out? Here is a Feynman-style estimate.

:::skeleton Estimate: how long can the Sun shine?
**Given:** Sun's mass $M = 2.0\times10^{30}$ kg, power $L = 3.83\times10^{26}$ W; only the core, about 10 % of the mass, gets hot enough to burn; fusion turns 0.7 % of that mass into energy.<br>
**To find:** the lifetime $t$.

$$E = 0.1\times0.007\times Mc^2$$

$$\begin{aligned}E &= 0.1\times0.007\times2.0\times10^{30}\\ &\quad\times9.0\times10^{16}\end{aligned}$$

$$E \approx 1.3\times10^{44}\ \text{J}$$

$$t = \frac{E}{L} = \frac{1.3\times10^{44}}{3.83\times10^{26}} \approx 3.3\times10^{17}\ \text{s}$$

$$\boxed{t \approx 1\times10^{10}\ \text{years}}$$

The Sun is about 4.6 billion years old, so it is roughly halfway through.
:::

```ng-derive
id: l03-derive-sun-life
title: A formula for a star's lifetime
prompt: A star of mass $M$ and power $L$ can burn a fraction $f$ of its mass, and fusion turns a fraction $\varepsilon$ of the burnt mass into energy. Show that its lifetime is $t = f\varepsilon Mc^2/L$, and say how $t$ changes if a star is ten times heavier but a thousand times brighter.
time: 6
check: Energy available $E = (fM)\,\varepsilon c^2$ | 1
check: Power is energy per time, so $t = E/L$ | 1
check: $t = f\varepsilon Mc^2/L$ | 1
check: Ten times the mass, a thousand times the power: $t$ falls 100 times | 1
```

Fusion also builds the elements. Stars turn hydrogen into helium, and big stars go on to make carbon, oxygen and iron; heavier elements are made in the explosions of dying stars. The calcium in your bones and the iron in your blood were made inside stars that died before the Sun was born.

**In one breath:** spectral lines show stars are made of the same atoms as Earth. Stars shine by fusing hydrogen into helium, losing 0.7 % of the mass as energy, enough to keep the Sun burning about ten billion years; stars also build the heavier elements.

## 3-5 · Geology

Geology asks how the Earth got its shape. Two big sets of processes fight each other. Wind, rain, rivers and frost wear the land down: **[[erosion]]**. Something else pushes it back up into mountains, or the continents would have been worn flat long ago. What drives the pushing?

The answer lies inside. Beneath the thin crust is the [[mantle]], hot rock that behaves like an extremely thick fluid over millions of years. Heat from the core and from radioactive elements makes it churn slowly by **[[convection]]**: hot rock rises, spreads, cools and sinks. Feynman pointed out that in his day nobody really knew how this worked; within a few years of the lectures, the theory of plate tectonics showed that the crust is broken into plates carried by these slow currents, and that their collisions push up mountains.

```ng-figure
id: l03-earth-inside
title: Inside the Earth (not to scale)
svg:
<svg viewBox="0 0 320 210" role="img" aria-label="Half of the Earth cut open: thin crust, thick mantle with slow convection loops, liquid outer core and solid inner core" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M10,180 A150,150 0 0 1 310,180 Z" fill="currentColor" fill-opacity="0.08"/>
<path d="M17,180 A143,143 0 0 1 303,180" stroke-width="1"/>
<path d="M65,180 A95,95 0 0 1 255,180" class="uf" fill-opacity="0.25" stroke="none"/>
<path d="M105,180 A55,55 0 0 1 215,180 Z" fill="#E0B400" fill-opacity="0.7" stroke="none"/>
<path d="M10,180 H310" stroke-width="1.2"/>
<g class="u" stroke-width="1.6"><ellipse cx="62" cy="118" rx="26" ry="14" transform="rotate(-45 62 118)"/><path d="M78,96 l6,-2 l-1,6"/><ellipse cx="258" cy="118" rx="26" ry="14" transform="rotate(45 258 118)"/><path d="M242,96 l-6,-2 l1,6"/></g>
<path d="M26,22 L83,50" stroke-width="1"/><text x="10" y="18" fill="currentColor" stroke="none">crust</text>
<path d="M300,24 L230,58" stroke-width="1"/><text x="312" y="18" text-anchor="end" fill="currentColor" stroke="none">mantle</text>
<text x="160" y="200" text-anchor="middle" fill="currentColor" stroke="none">inner core</text>
<text x="240" y="200" text-anchor="middle" fill="currentColor" stroke="none">outer core</text>
</svg>
caption: Our sketch: a thin rocky crust, a thick slowly churning mantle, a liquid iron outer core and a solid inner core. Loops show convection in the mantle.
part: 86, 52 | Crust | Thin rocky skin, broken into plates that slowly move.
part: 200, 52 | Mantle | Hot rock that flows over millions of years; convection here drives the plates.
part: 160, 102 | Outer core | Liquid iron and nickel; its currents make the Earth's magnetic field.
part: 160, 158 | Inner core | Solid iron, hotter than the Sun's surface but squeezed solid.
```

```ng-mnemonic
id: l03-earth-layers
title: Earth's layers from outside in
trick: **C**urd **M**akes **O**ur **I**dli
meaning: **C**rust, **M**antle, **O**uter core (liquid), **I**nner core (solid).
prompt: Name the Earth's layers from the surface inwards.
```

Plates move about as fast as your fingernails grow, a few centimetres a year. That sounds like nothing, but geology has time. The Indian plate, pushing north into Asia, has raised the Himalaya.

```ng-numerical
id: l03-plate-drift
title: Slow, but for a long time
question: A plate moves {{v}} cm per year. How far does it travel in {{t}} million years, in kilometres?
var: v | 1 | 10 | 1
var: t | 1 | 50 | 1
answer: v*1e-5*t*1e6
unit: km
dp: 0
tol: 2
step: Distance $= {{v}}\ \text{cm/yr}\times{{t}}\times10^{6}$ yr $= {{v*t}}\times10^{6}$ cm
step: $= {{v*t}}\times10^{6}\times10^{-5}$ km $=$ **{{v*t*10:0}} km**
```

How do geologists know the ages of rocks? Physics again: radioactive atoms decay at a fixed rate, measured by the [[half-life]]. Measure how much of a radioactive element is left, and you have a clock.

:::formula Radioactive decay
$\dfrac{N}{N_0} = \left(\tfrac12\right)^{t/T_{1/2}}$, so $t = T_{1/2}\,\dfrac{\ln(N_0/N)}{\ln 2}$
:::

```ng-numerical
id: l03-radio-dating
title: Reading a radioactive clock
question: A piece of wood holds {{f}} % of the carbon-14 that living wood holds. Carbon-14 has a half-life of 5730 years. How old is the wood, in years?
var: f | 10 | 90 | 5
answer: 5730*ln(100/f)/ln(2)
unit: years
dp: 0
tol: 2
step: $t = T_{1/2}\dfrac{\ln(N_0/N)}{\ln 2} = 5730\times\dfrac{\ln(100/{{f}})}{0.693}$
step: $t =$ **{{5730*ln(100/f)/ln(2):0}} years**
```

The weather is also geology's business, and also physics: air is a fluid heated from below. Yet predicting it for more than a week or so is still very hard, because the flow is **[[turbulent|turbulent-flow]]**: small swirls grow into big ones.

**In one breath:** erosion wears land down while slow convection in the hot mantle moves plates and raises mountains, a few centimetres a year. Radioactive half-lives date rocks, and turbulence keeps weather hard to predict.

## 3-6 · Psychology

The brain is the hardest case. It is made of about $10^{11}$ nerve cells, each linked to thousands of others, and every signal in it is the nerve physics of section 3-3. Yet nobody can yet explain from that physics how memories are stored, how we recognise a face or how a thought arises. Feynman's point is not that the brain breaks the laws of physics; it is that the path from the laws to the behaviour is so long that we do not yet know how to walk it. Some questions about the mind may first need ideas at a higher level, as chemistry has its own ideas above physics.

```ng-explain
id: l03-brain-physics
prompt: In three lines, explain what it means to say "the brain obeys the laws of physics, yet physics cannot yet explain thinking".
lines: 3
```

**In one breath:** the brain's ten-to-the-eleven neurons all work by ordinary physics, but how that physics adds up to memory and thought is still unknown; knowing the parts is not knowing the whole.

## 3-7 · How did it get that way?

Feynman closes by noticing a question that runs through every science and that physics, with its timeless laws, does not usually ask: **how did it get that way?** Why is the Earth the way it is, why do stars have the elements they have, why do living things look as they do? These are questions of history. In biology the answer is [[evolution]] by [[natural selection]]: small inherited changes that help survival spread over many generations. In astronomy it is the life story of stars and galaxies. Physics may one day face the same question about its own laws.

He also names a famous problem that sits right inside physics and is still unsolved: [[turbulent flow|turbulent-flow]]. We know the laws of a flowing fluid exactly, but we cannot predict the details of a swirling river or the smoke from an incense stick. Exact laws, and still no full understanding: that is the lecture's theme in one example.

Finally he turns the lecture around. Look closely at anything ordinary, a cup of chai for instance, and all the sciences meet in it: the physics of the liquid's surface and its evaporation, the chemistry of the tea and sugar, the biology of the leaves, the astronomy of the atoms that were cooked inside stars, the geology of the clay of the cup. We split nature into subjects for our own convenience; nature does not know about the split.

```ng-fill
id: l03-chai-sciences
title: All the sciences in a cup of chai
cols: Science | What it sees in the cup
row: Physics | [[evaporation and convection of the hot liquid]]
row: Chemistry | [[the molecules that give colour, taste and smell]]
row: Biology | [[the tea plant's leaves and the cow's milk]]
row: Astronomy | [[atoms made inside long-dead stars]]
row: Geology | [[the clay or rock the cup was made from]]
```

:::tip Where Feynman goes next
Lecture 4 picks out the deepest rule of all, conservation of energy, and Lecture 6 introduces the probability ideas behind statistical mechanics. Turbulence returns in Vol II, Lectures 40 and 41.
:::

**In one breath:** every science also asks a history question, "how did it get that way?", answered by evolution, the life of stars and the Earth's past. Turbulence shows that exact laws are not the same as full understanding, and one cup of tea holds every science at once.

## Explain it to a friend

Feynman's test of understanding: can you explain it simply to someone who has not studied it? Close the app and do this on paper first.

```ng-explain
id: l03-explain-to-a-friend
prompt: Explain to a friend in Class 10, in six lines and without formulas, (a) how we know the Sun is made of the same atoms as the Earth, (b) where the Sun's energy comes from, and (c) why knowing the laws of atoms does not let us predict the weather a month ahead.
lines: 6
answer: (a) Each element gives light only at its own set of colours, like a barcode; the Sun's light shows the same barcodes as elements on Earth. (b) In the Sun's hot core, hydrogen nuclei fuse into helium and a little mass turns into a lot of energy. (c) Air flow is turbulent: tiny swirls grow into big ones, so tiny errors in what we know today grow until the forecast fails.
```

**In one breath:** physics underlies every science, but each science has its own hard problems and its own history; the laws of atoms are the start of understanding, not the end of it.
