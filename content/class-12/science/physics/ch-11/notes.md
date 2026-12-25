# Ch 11 · Dual Nature of Radiation and Matter

By 1900 light was firmly a wave: it interferes and diffracts. Then light falling on a metal did things that no wave could do, and Einstein explained them with packets of light, photons. Later de Broglie turned the idea round: if waves can behave like particles, particles should behave like waves. One habit settles almost every question here. Ask two things separately: ***how many?*** and ***how energetic?***

*Read beside the book:* [NCERT Physics Part II, Chapter 11](https://ncert.nic.in/textbook.php?leph2=3-6). The line in italics under each heading says where the idea sits in the book.

:::tip You need from earlier
- **Work done by a potential difference** (Ch 2): an electron gains $eV$.
- **Electromagnetic spectrum** (Ch 8): $c=\nu\lambda$.
- **Kinetic energy and momentum** (Class 11, Work, Energy and Power): $K=p^2/2m$.
- **Interference** (Ch 10): bright and dark fringes need waves.
:::

## Getting an electron out of a metal

*NCERT 11.1, 11.2 · Points to Ponder 1 to 3*

In the 1890s gases at very low pressure were made to glow by high voltages. Something streamed from the negative plate: [[cathode rays|cathode-ray]]. In 1897 J. J. Thomson bent them with crossed electric and magnetic fields and measured their speed and their charge-to-mass ratio, the [[specific charge|specific-charge]] $e/m=1.76\times10^{11}$ C kg⁻¹. It came out the same for every metal and every gas, so the same particle must be in all matter: the [[electron]]. Millikan's oil drops (1913) then gave $e$ itself, and with it the mass $m$.

Metals have [[free electrons|free-electron]], but "free" means free to move about *inside*. When an electron tries to leave, the metal is left positive and pulls it back.

```ng-figure
id: ch11-well
title: Why an electron cannot simply leave
svg:
<svg viewBox="0 0 344 214" role="img" aria-label="Electrons at different depths in a metal, below the energy level outside; the work function is the gap from the highest electrons to outside" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="30" y="60" width="165" height="120" class="uf" fill="currentColor" fill-opacity="0.08" stroke="none"/><path d="M30,60V180H195V60H334" stroke-width="2.2"/><path class="u" d="M30,118L195,118" stroke-dasharray="5 4"/><path class="u" d="M195,118L250,118" stroke-dasharray="2 4" stroke-width="1"/><circle cx="48" cy="118" r="3.4" fill="currentColor" stroke="none"/><circle cx="70" cy="118" r="3.4" fill="currentColor" stroke="none"/><circle cx="92" cy="118" r="3.4" fill="currentColor" stroke="none"/><circle cx="114" cy="118" r="3.4" fill="currentColor" stroke="none"/><circle cx="136" cy="118" r="3.4" fill="currentColor" stroke="none"/><circle cx="158" cy="118" r="3.4" fill="currentColor" stroke="none"/><circle cx="180" cy="118" r="3.4" fill="currentColor" stroke="none"/><circle cx="58" cy="133" r="3.4" fill="currentColor" stroke="none"/><circle cx="80" cy="133" r="3.4" fill="currentColor" stroke="none"/><circle cx="102" cy="133" r="3.4" fill="currentColor" stroke="none"/><circle cx="124" cy="133" r="3.4" fill="currentColor" stroke="none"/><circle cx="146" cy="133" r="3.4" fill="currentColor" stroke="none"/><circle cx="168" cy="133" r="3.4" fill="currentColor" stroke="none"/><circle cx="48" cy="148" r="3.4" fill="currentColor" stroke="none"/><circle cx="70" cy="148" r="3.4" fill="currentColor" stroke="none"/><circle cx="92" cy="148" r="3.4" fill="currentColor" stroke="none"/><circle cx="114" cy="148" r="3.4" fill="currentColor" stroke="none"/><circle cx="136" cy="148" r="3.4" fill="currentColor" stroke="none"/><circle cx="158" cy="148" r="3.4" fill="currentColor" stroke="none"/><circle cx="180" cy="148" r="3.4" fill="currentColor" stroke="none"/><circle cx="58" cy="163" r="3.4" fill="currentColor" stroke="none"/><circle cx="80" cy="163" r="3.4" fill="currentColor" stroke="none"/><circle cx="102" cy="163" r="3.4" fill="currentColor" stroke="none"/><circle cx="124" cy="163" r="3.4" fill="currentColor" stroke="none"/><circle cx="146" cy="163" r="3.4" fill="currentColor" stroke="none"/><circle cx="168" cy="163" r="3.4" fill="currentColor" stroke="none"/><path stroke="#E0B400" d="M232,89L232,67" stroke-width="1.6" /><path d="M232,60L235.2,67L228.8,67Z" fill="#E0B400" stroke="none"/><path stroke="#E0B400" d="M232,89L232,111" stroke-width="1.6" /><path d="M232,118L228.8,111L235.2,111Z" fill="#E0B400" stroke="none"/><path d="M14,180L14,47" stroke-width="1.6" /><path d="M14,40L17.2,47L10.8,47Z" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="250" y="94" text-anchor="start" font-size="15" font-weight="bold">φ₀</text><text x="20" y="34" text-anchor="start">energy</text><text x="112" y="202">inside the metal</text><text x="252" y="46">just outside</text></g></svg>
caption: Free electrons fill the energies inside a metal up to a top level. Outside, the energy is higher. The gap between the two is the work function.
part: 92, 118 | Highest electrons | They need only φ₀ to get out.
part: 80, 163 | Deeper electrons | They need more than φ₀.
part: 318, 60 | Energy just outside | A free electron at rest has this energy.
part: 232, 130 | Work function φ₀ | The least energy that sets an electron free.
```

The least energy that frees an electron is the **[[work function|work-function]]** $\phi_0$, usually quoted in [[electron volts|electron-volt]]: 1 eV $=1.6\times10^{-19}$ J, the energy an electron gains through 1 V. It depends on the metal and on how clean its surface is. The electrons inside do not all have the same energy, so "least" matters: only the highest ones get away with paying just $\phi_0$.

The energy can be supplied in three ways: by heating ([[thermionic emission|thermionic-emission]]), by a very strong field of about $10^8$ V m⁻¹ ([[field emission|field-emission]], as in a spark plug), or by light (**[[photoelectric emission|photoelectric-effect]]**).

```ng-fill
id: three-ways-out
title: Which way out of the metal?
cols: What is done | Kind of emission
row: A filament is heated until it glows | [[thermionic]]
row: Ultraviolet light falls on zinc | [[photoelectric]]
row: A needle point is held at a very high negative voltage | [[field]]
row: Common to all three | [[each electron needs at least the work function]]
```

**In one breath:** Electrons are free inside a metal but held in by its positive ions; the least energy that frees one is the work function, supplied by heat, a strong field or light.

## Light knocks electrons out: the zinc plate

*NCERT 11.3.1, 11.3.2*

In 1887 Hertz noticed that his sparks jumped more easily when ultraviolet light fell on the metal. A year later Hallwachs joined a clean zinc plate to an [[electroscope]] and shone ultraviolet light on it.

```ng-figure
id: ch11-zinc
title: Three zinc plates under ultraviolet light
svg:
<svg viewBox="0 0 348 226" role="img" aria-label="Ultraviolet light on a zinc plate joined to an electroscope: a negative plate loses its charge, a neutral plate becomes positive, a positive plate becomes more positive" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path class="u" d="M16,28L34.3,58" stroke-width="1.4" /><path d="M38,64L31.6,59.7L37.1,56.4Z" class="uf" fill="currentColor" stroke="none"/><path class="u" d="M34,28L52.3,58" stroke-width="1.4" /><path d="M56,64L49.6,59.7L55.1,56.4Z" class="uf" fill="currentColor" stroke="none"/><rect x="28" y="68" width="64" height="7" class="uf" fill="currentColor" fill-opacity="0.35"/><path stroke="#E0B400" d="M78,64L84.7,44.6" stroke-width="1.6" /><path d="M87,38L87.7,45.7L81.7,43.6Z" fill="#E0B400" stroke="none"/><circle cx="90" cy="32" r="3.2" fill="#E0B400" stroke="none"/><path d="M60,75L60,140" stroke-width="2.2"/><rect x="24" y="112" width="72" height="78" rx="8"/><path d="M60,140L40,174.6" stroke-dasharray="3 3" stroke-width="1"/><path d="M60,140L55.1,179.7" stroke-width="2.4"/><path d="M60,140L80,174.6" stroke-dasharray="3 3" stroke-width="1"/><path d="M60,140L64.9,179.7" stroke-width="2.4"/><path class="u" d="M130,28L148.3,58" stroke-width="1.4" /><path d="M152,64L145.6,59.7L151.1,56.4Z" class="uf" fill="currentColor" stroke="none"/><path class="u" d="M148,28L166.3,58" stroke-width="1.4" /><path d="M170,64L163.6,59.7L169.1,56.4Z" class="uf" fill="currentColor" stroke="none"/><rect x="142" y="68" width="64" height="7" class="uf" fill="currentColor" fill-opacity="0.35"/><path stroke="#E0B400" d="M192,64L198.7,44.6" stroke-width="1.6" /><path d="M201,38L201.7,45.7L195.7,43.6Z" fill="#E0B400" stroke="none"/><circle cx="204" cy="32" r="3.2" fill="#E0B400" stroke="none"/><path d="M174,75L174,140" stroke-width="2.2"/><rect x="138" y="112" width="72" height="78" rx="8"/><path d="M174,140L174,180" stroke-dasharray="3 3" stroke-width="1"/><path d="M174,140L160.3,177.6" stroke-width="2.4"/><path d="M174,140L174,180" stroke-dasharray="3 3" stroke-width="1"/><path d="M174,140L187.7,177.6" stroke-width="2.4"/><path class="u" d="M244,28L262.3,58" stroke-width="1.4" /><path d="M266,64L259.6,59.7L265.1,56.4Z" class="uf" fill="currentColor" stroke="none"/><path class="u" d="M262,28L280.3,58" stroke-width="1.4" /><path d="M284,64L277.6,59.7L283.1,56.4Z" class="uf" fill="currentColor" stroke="none"/><rect x="256" y="68" width="64" height="7" class="uf" fill="currentColor" fill-opacity="0.35"/><path stroke="#E0B400" d="M306,64L312.7,44.6" stroke-width="1.6" /><path d="M315,38L315.7,45.7L309.7,43.6Z" fill="#E0B400" stroke="none"/><circle cx="318" cy="32" r="3.2" fill="#E0B400" stroke="none"/><path d="M288,75L288,140" stroke-width="2.2"/><rect x="252" y="112" width="72" height="78" rx="8"/><path d="M288,140L275.6,178" stroke-dasharray="3 3" stroke-width="1"/><path d="M288,140L266.2,173.5" stroke-width="2.4"/><path d="M288,140L300.4,178" stroke-dasharray="3 3" stroke-width="1"/><path d="M288,140L309.8,173.5" stroke-width="2.4"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="60" y="14" font-weight="bold">starts −</text><text x="60" y="210">leaves fall</text><text x="174" y="14" font-weight="bold">starts neutral</text><text x="174" y="210">leaves open</text><text x="288" y="14" font-weight="bold">starts +</text><text x="288" y="210">open wider</text></g></svg>
caption: Dashed: the leaves before the light. Solid: after it. All three results have one cause: negative charge leaves the zinc.
part: 34, 71 | Clean zinc plate | Joined to a gold-leaf electroscope.
part: 204, 32 | Electrons leaving | They carry negative charge away.
part: 174, 162 | Neutral plate | Loses electrons, so it is left positive.
part: 306, 168 | Positive plate | Becomes still more positive.
```

A negative plate lost its charge. A neutral plate became positive. A positive plate became more positive. One explanation covers all three: the light drives **negative** charge out of the zinc. After 1897 these particles were recognised as ordinary electrons; those set free by light are called **[[photoelectrons|photoelectron]]**.

Two more facts did not look important at first. Zinc, cadmium and magnesium respond only to [[ultraviolet]] light. Lithium, sodium, potassium, caesium and rubidium respond even to visible light.

```ng-video
id: watch-zinc-demo
title: Photoelectric effect demo
youtube: https://www.youtube.com/watch?v=A9SSfZBMaH8
channel: H C VERMA
note: Then draw the electroscope before and after for a negative plate, and write one line saying which charge left.
```

```ng-explain
id: why-neutral-turns-positive
prompt: A neutral zinc plate becomes positive under ultraviolet light, but the charge soon stops growing. In three lines, explain both.
lines: 3
answer: Light frees electrons, so the plate is left with a positive charge. This charge pulls back the electrons that leave next. When it is strong enough to turn back even the fastest photoelectron, no more can escape and the charge stops growing.
```

**In one breath:** Ultraviolet light discharges negative zinc, makes neutral zinc positive and positive zinc more positive, because it knocks out electrons.

## The experiment, and how many electrons come out

*NCERT 11.4, 11.4.1 · Figures 11.1, 11.2*

```ng-figure
id: ch11-setup
title: Photoelectric apparatus
svg:
<svg viewBox="0 0 300 192" role="img" aria-label="Photoelectric effect apparatus" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="150" cy="70" rx="110" ry="50" fill="none"/><path d="M70,45L70,95" stroke-width="3"/><path d="M230,45L230,95" stroke-width="3"/><path class="u" d="M20,22L66,52" stroke-width="1.4"/><path class="uf" d="M66,52L61.1,51.2L63.3,47.8Z" stroke="none"/><path class="u" d="M20,40L66,70" stroke-width="1.4"/><path class="uf" d="M66,70L61.1,69.2L63.3,65.8Z" stroke="none"/><path class="u" d="M20,58L66,88" stroke-width="1.4"/><path class="uf" d="M66,88L61.1,87.2L63.3,83.8Z" stroke="none"/><path d="M80,58L140,58" stroke="#E0B400" stroke-width="1.4"/><path d="M140,58L136.3,59.6L136.3,56.4Z" fill="#E0B400" stroke="none"/><path d="M80,82L140,82" stroke="#E0B400" stroke-width="1.4"/><path d="M140,82L136.3,83.6L136.3,80.4Z" fill="#E0B400" stroke="none"/><path d="M70,120L70,165"/><path d="M230,120L230,165"/><path d="M70,165L110,165"/><g transform="translate(130,165) rotate(0)"><path d="M-20,0L-11,0"/><circle cx="0" cy="0" r="11"/><path d="M11,0L20,0"/></g><path d="M150,165L175,165"/><g transform="translate(190,165) rotate(0)"><path d="M-15,0L-3,0"/><path d="M-3,-5L-3,5" stroke-width="2.6"/><path d="M3,-11L3,11"/><path d="M3,0L15,0"/></g><path d="M205,165L230,165"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="70" y="108" font-weight="bold">C</text><text x="70" y="36" font-size="12.5">emitter</text><text x="230" y="108" font-weight="bold">A</text><text x="230" y="36" font-size="12.5">collector</text><text class="uf" x="14" y="18" text-anchor="start" font-size="12.5">light, ν</text><text x="110" y="72" font-size="12.5">e⁻</text><text x="130" y="169" font-size="12.5">µA</text><text x="190" y="186" font-size="12.5">battery: A positive or negative</text><text x="150" y="132" font-size="12.5">evacuated tube</text></g></svg>
caption: Light falls on the emitter C in an evacuated tube; emitted electrons are collected at A. The battery can make A positive (accelerating) or negative (retarding), and the microammeter reads the photocurrent.
part: 70, 70 | Emitter C | Light releases electrons from it.
part: 230, 70 | Collector A | Its potential can be positive or negative.
part: 24, 61 | Incident light | Frequency ν must exceed ν₀.
part: 104, 165 | Microammeter | Reads the photocurrent.
```

Light of one colour enters an evacuated tube through a quartz window (glass would stop the ultraviolet) and falls on the emitter C. The electrons collected at A form the **[[photocurrent]]**, read by a microammeter. Four things can be changed: the intensity of the light, its frequency, the potential of A, and the metal of C.

Start with **[[intensity]]**. Keep the colour and the potential of A fixed.

```ng-figure
id: ch11-intensity
title: Brighter light, more electrons
svg:
<svg viewBox="0 0 344 172" role="img" aria-label="Photocurrent rises in a straight line with intensity; it falls as one over distance squared when the lamp is moved away" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M34,132L153,132" stroke-width="1.6" /><path d="M160,132L153,135.2L153,128.8Z" fill="currentColor" stroke="none"/><path d="M34,132L34,27" stroke-width="1.6" /><path d="M34,20L37.2,27L30.8,27Z" fill="currentColor" stroke="none"/><path class="u" d="M34,132L142,36" stroke-width="2.4"/><path d="M204,132L329,132" stroke-width="1.6" /><path d="M336,132L329,135.2L329,128.8Z" fill="currentColor" stroke="none"/><path d="M204,132L204,27" stroke-width="1.6" /><path d="M204,20L207.2,27L200.8,27Z" fill="currentColor" stroke="none"/><path class="u" stroke-width="2.4" d="M240,36L243.6,52.7L247.2,65.3L250.8,75.2L254.4,83L258,89.3L261.6,94.5L265.2,98.8L268.8,102.4L272.4,105.4L276,108L279.6,110.2L283.2,112.2L286.8,113.9L290.4,115.3L294,116.6L297.6,117.8L301.2,118.8L304.8,119.8L308.4,120.6L312,121.3L315.6,122L319.2,122.6L322.8,123.2L326.4,123.7"/><circle cx="240" cy="36" r="3.6" fill="#E0B400" stroke="none"/><path d="M240,132L240,136"/><circle cx="276" cy="108" r="3.6" fill="#E0B400" stroke="none"/><path d="M276,132L276,136"/><circle cx="312" cy="121.3" r="3.6" fill="#E0B400" stroke="none"/><path d="M312,132L312,136"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="97" y="150">intensity</text><text x="40" y="18" text-anchor="start">photocurrent</text><text x="240" y="149">d</text><text x="276" y="149">2d</text><text x="312" y="149">3d</text><text x="210" y="18" text-anchor="start">photocurrent</text><text x="256" y="36">1</text><text x="276" y="94" font-size="15">¼</text><text x="314" y="108" font-size="15">⅑</text><text x="268" y="166">lamp distance</text></g></svg>
caption: Left: the photocurrent is proportional to the intensity. Right: move a small lamp away and the current falls as 1/d², because the light spreads out.
part: 100, 73 | Straight line through 0 | Twice the light, twice the electrons per second.
part: 234, 54 | Lamp at distance d | Call this current 1.
```

The photocurrent is proportional to the intensity. A current counts charge per second, so the **number** of electrons freed per second is proportional to the intensity:

$$n=\frac Ie$$

A photocurrent of 1.6 µA is $10^{13}$ electrons every second.

```ng-video
id: watch-setup
title: Experimental setup & saturation current: photoelectric effect  | Dual nature of light | Khan Academy
youtube: https://www.youtube.com/watch?v=40V1K2VhA6k
channel: Khan Academy India - English
note: Then draw the tube from memory with C, A, the window, the battery and the microammeter.
```

```ng-fill
id: move-the-lamp
title: A small lamp gives a photocurrent of 36 µA from 20 cm
cols: Change | New photocurrent
row: Lamp moved to 40 cm | [[9 µA]]
row: Lamp moved to 60 cm | [[4 µA]]
row: Lamp back at 20 cm, half its light blocked | [[18 µA]]
row: What this tells us | [[how many electrons, not how energetic]]
```

**In one breath:** For light of one colour, the photocurrent is proportional to the intensity: brighter light frees more electrons each second.

## The collector's potential: saturation and stopping

*NCERT 11.4.2 · Figure 11.3 · Equation 11.1 · Exercise Q11.3*

Now fix the light and change the potential of A.

- **A positive:** the current rises, then levels off at the **[[saturation current|saturation-current]]**. Every electron that leaves C is already being collected, so a stronger pull cannot add more.
- **A at zero:** there is still a current. The electrons leave C with kinetic energy of their own, and some reach A without help.
- **A negative:** the electrons are pushed back. The current falls and becomes zero at a sharp value, the **[[stopping potential|stopping-potential]]** $V_0$ (also called the cut-off potential).

```ng-figure
id: ch11-hill
title: The stopping potential is a hill
svg:
<svg viewBox="0 0 344 206" role="img" aria-label="A retarding potential is a hill of height eV0: only the fastest electrons just reach the collector" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M50,160L284,50V160Z" class="uf" fill="currentColor" fill-opacity="0.10" stroke="none"/><path d="M50,160L284,50" stroke-width="2.2"/><path d="M50,160L284,160" stroke-dasharray="4 4" stroke-width="1"/><path d="M50,120L50,176" stroke-width="4"/><path d="M284,34L284,160" stroke-width="4"/><path stroke="#E0B400" d="M62,142.4L267.7,45.7" stroke-width="2" /><path d="M274,42.7L269,48.6L266.3,42.8Z" fill="#E0B400" stroke="none"/><path class="u" d="M62,128.4L113.7,104.1" stroke-width="2" /><path d="M120,101.1L115,107L112.3,101.2Z" class="uf" fill="currentColor" stroke="none"/><path d="M120,97.1q6,-10 -6,-9" stroke-width="1.2"/><path d="M114,88.1L86.1,103.5" stroke-width="1.1" stroke-dasharray="3 3"/><path d="M80,106.9L84.6,100.7L87.7,106.3Z" fill="currentColor" stroke="none"/><path class="u" d="M150,87L189.7,68.3" stroke-width="2" /><path d="M196,65.4L191,71.2L188.3,65.4Z" class="uf" fill="currentColor" stroke="none"/><path d="M196,61.4q6,-10 -6,-9" stroke-width="1.2"/><path d="M190,52.4L162.1,67.8" stroke-width="1.1" stroke-dasharray="3 3"/><path d="M156,71.2L160.6,65L163.7,70.6Z" fill="currentColor" stroke="none"/><path d="M306,105L306,57" stroke-width="1.6" /><path d="M306,50L309.2,57L302.8,57Z" fill="currentColor" stroke="none"/><path d="M306,105L306,153" stroke-width="1.6" /><path d="M306,160L302.8,153L309.2,153Z" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="313" y="110" text-anchor="start" font-size="14" font-weight="bold">eV₀</text><text x="50" y="196">emitter C</text><text x="284" y="196">collector A</text><text x="262" y="26" text-anchor="end">−V₀</text></g></svg>
caption: With A negative, every electron must climb. Slower ones turn back. At the stopping potential the hill is just too high for the fastest.
part: 230, 64 | Fastest electron | Has the maximum kinetic energy and just reaches the top.
part: 100, 104 | Slower electrons | They turn back before A.
part: 306, 66 | Height eV₀ | Equal to the maximum kinetic energy.
```

Think of the negative collector as the top of a hill of height $eV$. Slow electrons turn back early. When the hill is just too high for the fastest ones, the current is zero:

:::formula Stopping potential
$K_\text{max}=eV_0=\tfrac12mv_\text{max}^2$
:::

So a [[voltmeter]] measures the energy of the fastest electrons. If $V_0=1.5$ V, then $K_\text{max}=1.5$ eV $=2.4\times10^{-19}$ J, with no other data needed.

```ng-figure
id: ch11-iv
title: Photocurrent against collector potential
svg:
<svg viewBox="0 0 420 158" role="img" aria-label="Photocurrent against collector potential for different intensities and frequencies" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M70,120L175,120"/><path d="M175,120L170.4,122L170.4,118Z" fill="currentColor" stroke="none"/><path d="M70,120L70,20"/><path d="M70,20L72,24.6L68,24.6Z" fill="currentColor" stroke="none"/><path d="M10,120L70,120" stroke-width="0.8"/><path class="u" d="M30,120L34.7,105.5L39.3,93.6L44,83.9L48.7,75.9L53.3,69.4L58,64.1L62.7,59.7L67.3,56.2L72,53.2L76.7,50.8L81.3,48.9L86,47.3L90.7,45.9L95.3,44.9L100,44L104.7,43.3L109.3,42.7L114,42.2L118.7,41.8L123.3,41.5L128,41.2L132.7,41L137.3,40.8L142,40.7L146.7,40.5L151.3,40.4L156,40.4L160.7,40.3L165.3,40.2L170,40.2" stroke-width="2"/><path d="M30,120L34.7,110.9L39.3,103.5L44,97.4L48.7,92.5L53.3,88.4L58,85.1L62.7,82.3L67.3,80.1L72,78.3L76.7,76.8L81.3,75.5L86,74.5L90.7,73.7L95.3,73L100,72.5L104.7,72L109.3,71.7L114,71.4L118.7,71.1L123.3,70.9L128,70.7L132.7,70.6L137.3,70.5L142,70.4L146.7,70.3L151.3,70.3L156,70.2L160.7,70.2L165.3,70.2L170,70.1" stroke="#E0B400" stroke-width="2"/><path d="M290,120L395,120"/><path d="M395,120L390.4,122L390.4,118Z" fill="currentColor" stroke="none"/><path d="M290,120L290,20"/><path d="M290,20L292,24.6L288,24.6Z" fill="currentColor" stroke="none"/><path d="M210,120L290,120" stroke-width="0.8"/><path d="M260,120L264.5,109.3L269,100.2L273.5,92.5L278,85.9L282.5,80.4L287,75.8L291.5,71.8L296,68.5L300.5,65.6L305,63.2L309.5,61.2L314,59.5L318.5,58L323,56.8L327.5,55.7L332,54.9L336.5,54.1L341,53.5L345.5,53L350,52.5L354.5,52.1L359,51.8L363.5,51.5L368,51.3L372.5,51.1L377,50.9L381.5,50.8L386,50.7L390.5,50.6L395,50.5" stroke="#E0B400" stroke-width="2"/><path class="u" d="M230,120L235.5,109.3L241,100.2L246.5,92.5L252,85.9L257.5,80.4L263,75.8L268.5,71.8L274,68.5L279.5,65.6L285,63.2L290.5,61.2L296,59.5L301.5,58L307,56.8L312.5,55.7L318,54.9L323.5,54.1L329,53.5L334.5,53L340,52.5L345.5,52.1L351,51.8L356.5,51.5L362,51.3L367.5,51.1L373,50.9L378.5,50.8L384,50.7L389.5,50.6L395,50.5" stroke-width="2"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="175" y="133" text-anchor="end" font-style="italic">V</text><text x="66" y="24" text-anchor="end" font-style="italic">I</text><text x="30" y="134" font-size="12.5">−V₀</text><text class="uf" x="170" y="36" text-anchor="end" font-size="12.5">brighter</text><text x="100" y="148" font-size="12.5">same ν: same V₀</text><text x="395" y="133" text-anchor="end" font-style="italic">V</text><text x="286" y="24" text-anchor="end" font-style="italic">I</text><text x="260" y="134" font-size="12.5">−V₁</text><text x="226" y="134" font-size="12.5">−V₂</text><text class="uf" x="390" y="44" text-anchor="end" font-size="12.5">ν₂ &gt; ν₁</text><text x="300" y="148" font-size="12.5">same intensity: same saturation</text></g></svg>
caption: Left: brighter light (same frequency) gives a larger saturation current but the same stopping potential. Right: higher frequency (same intensity) needs a larger stopping potential; the saturation current is the same.
part: 37, 98 | Stopping potential −V₀ | Same for both intensities at the same ν.
part: 100, 44 | Higher saturation | Brighter light: more photons, more electrons.
part: 241, 100 | Larger stopping potential | Higher frequency ν₂.
part: 328, 54 | Same saturation | Same intensity for both frequencies.
```

Repeat with brighter light of the **same** colour (left graph). The saturation current rises: more electrons. The stopping potential does not move at all: no electron is any faster.

```ng-video
id: watch-stopping-potential
title: Stopping potential & maximum kinetic energy | Dual nature of light | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=G1pdTOTgbjE
channel: Khan Academy India - English
note: Then draw the photocurrent against collector potential for two intensities and mark the stopping potential.
```

```ng-draw
id: draw-photocurrent-graphs
title: Sketch photocurrent against collector potential
svg: ref: notes#ch11-iv
time: 3
```

```ng-fill
id: read-the-iv-curve
title: Reading one curve: zero at −1.8 V, level at 6 µA
cols: Question | Answer
row: Maximum kinetic energy | [[1.8 eV]]
row: Electrons freed per second | [[3.75 × 10¹³]]
row: Zero point with twice the intensity | [[still −1.8 V]]
row: Level part with twice the intensity | [[12 µA]]
```

**In one breath:** A positive collector gathers every electron (saturation); a negative one stops them all at $V_0$, where $eV_0=K_\text{max}$, and $V_0$ does not depend on intensity.

## Change the colour: threshold and no delay

*NCERT 11.4.3 · Figures 11.4, 11.5*

Now keep the intensity fixed and raise the [[frequency]] (right graph above). The stopping potential grows: **bluer light gives more energetic electrons**. Lower the frequency and $V_0$ shrinks, until at the **[[threshold frequency|threshold-frequency]]** $\nu_0$ it is zero. Below $\nu_0$ nothing comes out, however bright the light.

The threshold belongs to the metal:

```ng-figure
id: ch11-metals
title: Which light works on which metal
svg:
<svg viewBox="0 0 344 214" role="img" aria-label="Which photons free electrons from which metal: caesium, potassium and sodium respond to visible light, aluminium, copper and platinum only to ultraviolet" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="71" y="24" width="87" height="146" fill="#E0B400" fill-opacity="0.22" stroke="none"/><rect x="100.4" y="32" width="231.6" height="14" class="uf" fill="currentColor" fill-opacity="0.55" stroke="none"/><rect x="110" y="55" width="222" height="14" class="uf" fill="currentColor" fill-opacity="0.55" stroke="none"/><rect x="137" y="78" width="195" height="14" class="uf" fill="currentColor" fill-opacity="0.55" stroke="none"/><rect x="228.8" y="101" width="103.2" height="14" class="uf" fill="currentColor" fill-opacity="0.55" stroke="none"/><rect x="251" y="124" width="81" height="14" class="uf" fill="currentColor" fill-opacity="0.55" stroke="none"/><rect x="311" y="147" width="21" height="14" class="uf" fill="currentColor" fill-opacity="0.55" stroke="none"/><path d="M56,172L335,172" stroke-width="1.6" /><path d="M342,172L335,175.2L335,168.8Z" fill="currentColor" stroke="none"/><path d="M92,172L92,177"/><path d="M152,172L152,177"/><path d="M212,172L212,177"/><path d="M272,172L272,177"/><path d="M332,172L332,177"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="8" y="44" text-anchor="start" font-weight="bold">Cs</text><text x="96.4" y="44" text-anchor="end">2.14</text><text x="8" y="67" text-anchor="start" font-weight="bold">K</text><text x="106" y="67" text-anchor="end">2.30</text><text x="8" y="90" text-anchor="start" font-weight="bold">Na</text><text x="133" y="90" text-anchor="end">2.75</text><text x="8" y="113" text-anchor="start" font-weight="bold">Al</text><text x="224.8" y="113" text-anchor="end">4.28</text><text x="8" y="136" text-anchor="start" font-weight="bold">Cu</text><text x="247" y="136" text-anchor="end">4.65</text><text x="8" y="159" text-anchor="start" font-weight="bold">Pt</text><text x="307" y="159" text-anchor="end">5.65</text><text x="92" y="190">2</text><text x="92" y="206">620</text><text x="152" y="190">3</text><text x="152" y="206">413</text><text x="212" y="190">4</text><text x="212" y="206">310</text><text x="272" y="190">5</text><text x="272" y="206">248</text><text x="332" y="190">6</text><text x="332" y="206">207</text><text x="30" y="190">eV</text><text x="30" y="206">nm</text><text x="114.5" y="16">visible light</text><text x="270" y="16">ultraviolet</text></g></svg>
caption: Each bar starts at the work function of the metal (in eV) and shows the photons that can free its electrons. The gold band is visible light.
part: 240, 39 | Caesium | Works in green, blue and violet light, and all ultraviolet.
part: 290, 85 | Sodium | Needs blue or violet light, or ultraviolet.
part: 306, 131 | Copper | Ultraviolet only.
```

One more observation: the electrons appear at once, within about $10^{-9}$ s, even in very dim light.

```ng-fill
id: intensity-or-frequency
title: What does each result depend on?
cols: Quantity measured | Depends on
row: Photocurrent at a fixed frequency | [[intensity of the light]]
row: Saturation current | [[intensity of the light]]
row: Stopping potential $V_0$ | [[frequency of the light]]
row: Threshold frequency $\nu_0$ | [[the metal (its work function)]]
row: Delay before emission starts | [[nothing: it is instant]]
```

```ng-mnemonic
id: intensity-vs-frequency
title: Intensity or frequency: what changes what?
trick: **"Intensity = Itne electrons (how many); Frequency = Force (how fast)"**
meaning: Brighter light → more photons → larger photocurrent; $V_0$ unchanged.
meaning: Higher frequency → more energetic photons → larger $K_\text{max}$ and $V_0$.
prompt: How do intensity and frequency each affect the photoelectric current and the stopping potential?
```

**In one breath:** Higher frequency gives faster electrons; below the metal's threshold frequency there are none at all; and when there is emission, it is instant.

## Why the wave picture fails

*NCERT 11.5*

In the wave picture, energy is spread evenly over the [[wavefront]], and each electron soaks it up steadily.

```ng-figure
id: ch11-spread
title: Two pictures of the same light
svg:
<svg viewBox="0 0 344 200" role="img" aria-label="Left: a wave spreads its energy thinly over every atom of a plate. Right: a photon gives everything to one electron" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path class="u" d="M34,34L34,154" stroke-width="1.6"/><path class="u" d="M52,34L52,154" stroke-width="1.6"/><path class="u" d="M70,34L70,154" stroke-width="1.6"/><path class="u" d="M88,34L88,154" stroke-width="1.6"/><path class="u" d="M106,34L106,154" stroke-width="1.6"/><path class="u" d="M36,166L105,166" stroke-width="1.6" /><path d="M112,166L105,169.2L105,162.8Z" class="uf" fill="currentColor" stroke="none"/><circle cx="138" cy="34" r="6"/><circle cx="138" cy="34" r="1.6" fill="#E0B400" stroke="none"/><circle cx="138" cy="49" r="6"/><circle cx="138" cy="49" r="1.6" fill="#E0B400" stroke="none"/><circle cx="138" cy="64" r="6"/><circle cx="138" cy="64" r="1.6" fill="#E0B400" stroke="none"/><circle cx="138" cy="79" r="6"/><circle cx="138" cy="79" r="1.6" fill="#E0B400" stroke="none"/><circle cx="138" cy="94" r="6"/><circle cx="138" cy="94" r="1.6" fill="#E0B400" stroke="none"/><circle cx="138" cy="109" r="6"/><circle cx="138" cy="109" r="1.6" fill="#E0B400" stroke="none"/><circle cx="138" cy="124" r="6"/><circle cx="138" cy="124" r="1.6" fill="#E0B400" stroke="none"/><circle cx="138" cy="139" r="6"/><circle cx="138" cy="139" r="1.6" fill="#E0B400" stroke="none"/><circle cx="138" cy="154" r="6"/><circle cx="138" cy="154" r="1.6" fill="#E0B400" stroke="none"/><circle cx="300" cy="34" r="6"/><circle cx="300" cy="49" r="6"/><circle cx="300" cy="64" r="6"/><circle cx="300" cy="79" r="6"/><circle cx="300" cy="94" r="6"/><circle cx="300" cy="109" r="6"/><circle cx="300" cy="124" r="6"/><circle cx="300" cy="139" r="6"/><circle cx="300" cy="154" r="6"/><circle cx="206" cy="52" r="5" fill="#E0B400" stroke="none"/><circle cx="226" cy="94" r="5" fill="#E0B400" stroke="none"/><circle cx="200" cy="130" r="5" fill="#E0B400" stroke="none"/><path stroke="#E0B400" d="M234,94L283,94" stroke-width="1.6" /><path d="M290,94L283,97.2L283,90.8Z" fill="#E0B400" stroke="none"/><circle cx="300" cy="94" r="6" fill="#E0B400" stroke="none"/><path d="M292,90L262.9,60.9" stroke-width="1.6" /><path d="M258,56L265.2,58.7L260.7,63.2Z" fill="currentColor" stroke="none"/><circle cx="254" cy="52" r="3.4" fill="currentColor" stroke="none"/><path d="M170,24L170,176" stroke-dasharray="3 4" stroke-width="0.9"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="84" y="18">wave picture</text><text x="258" y="18">photon picture</text><text x="84" y="190">a little to everyone</text><text x="258" y="190">everything to one</text></g></svg>
caption: In the wave picture each atom gets a tiny, steady share and must wait. In the photon picture one electron gets a whole packet at once.
part: 70, 94 | Wavefronts | Energy spread evenly.
part: 138, 124 | Atoms sharing | Each collects energy slowly.
part: 226, 120 | A photon | One packet of energy hν.
part: 300, 64 | Atoms not hit | They get nothing.
```

That gives three predictions, and all three are wrong:

- Brighter light should give each electron more energy, so $V_0$ should grow with intensity. It does not.
- Any colour should work if it is bright enough, or shines for long enough. Yet there is a threshold.
- In dim light an electron should have to wait. Yet there is no delay.

:::skeleton Worked example: how long should an electron wait?
*Dim light of intensity $10^{-3}$ W m⁻² falls on caesium ($\phi_0=2.14$ eV). In the wave picture, how long does an atom of area $3\times10^{-20}$ m² need to collect $\phi_0$?*

Energy needed: $2.14\times1.6\times10^{-19}=3.4\times10^{-19}$ J [½]

Power collected: $10^{-3}\times3\times10^{-20}=3\times10^{-23}$ W [½]

Time $=\dfrac{3.4\times10^{-19}}{3\times10^{-23}}\approx1.1\times10^4$ s, about **3 hours** [1]
:::

The experiment says a nanosecond. That is wrong by a factor of $10^{13}$.

```ng-explain
id: explain-no-threshold
prompt: In three lines, explain why the wave picture cannot explain a threshold frequency, and how the photon picture does.
lines: 3
answer: In the wave picture energy arrives continuously, so even low-frequency light, if bright enough or given enough time, should free electrons: no threshold. In the photon picture one photon gives its whole energy $h\nu$ to one electron; if $h\nu<\phi_0$ no single photon can free it, however many arrive.
```

**In one breath:** A wave spreads energy smoothly, so it predicts energies that grow with intensity, no threshold and a long wait. All three are wrong.

## Einstein's photoelectric equation

*NCERT 11.6 · Equations 11.2, 11.3 · Example 11.2 · Exercises Q11.2, Q11.7, Q11.9*

Einstein proposed in 1905 that light energy comes in packets, each a [[quantum]] of energy $h\nu$, where $h=6.63\times10^{-34}$ J s is [[Planck's constant|plancks-constant]]. The packet was later named the **[[photon]]**. One photon gives all its energy to one electron, at once. Part of it pays for getting out; the rest is kinetic energy.

<aside class="discovery discovery--story" id="story-einstein"><span class="discovery__kicker">True story · Bern, 1905</span><b class="discovery__title">The patent clerk who said light comes in packets</b>
<svg class="story__strip" viewBox="0 0 360 144" role="img" aria-label="Three panels: a clerk at a desk with papers marked 1905; packets of light knocking electrons out of a metal plate; a Nobel medal marked 1921" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><g transform="translate(4,4)"><rect x="0" y="0" width="113" height="104" rx="10" stroke-width="1.5"/><circle cx="36" cy="34" r="9"/><path d="M36,43 V70 M36,70 L28,96 M36,70 L44,96"/><path d="M25,60 L36,50 L48,58"/><path d="M46,62 H104 M56,62 V96 M98,62 V96"/><path d="M62,50 h16 v12 h-16 Z M80,46 h16 v16 h-16 Z" stroke-width="1.5"/><text x="80" y="34" font-size="11" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1905</text></g><text x="60.5" y="123" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">1905: a clerk's</text><text x="60.5" y="137" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">spare-time paper</text><g transform="translate(123,4)"><rect x="0" y="0" width="113" height="104" rx="10" stroke-width="1.5"/><rect x="70" y="20" width="12" height="76" class="uf" fill="currentColor" stroke="none" opacity="0.35"/><rect x="70" y="20" width="12" height="76"/><path d="M8,34 q4,-5 8,0 t8,0 t8,0 t8,0" stroke="#E0B400" stroke-width="3"/><path d="M44,34 l6,0 m-4,-4 l4,4 l-4,4" /><path d="M8,58 q4,-5 8,0 t8,0 t8,0 t8,0" stroke="#E0B400" stroke-width="3"/><path d="M44,58 l6,0 m-4,-4 l4,4 l-4,4" /><path d="M8,82 q4,-5 8,0 t8,0 t8,0 t8,0" stroke="#E0B400" stroke-width="3"/><path d="M44,82 l6,0 m-4,-4 l4,4 l-4,4" /><circle cx="96" cy="40" r="4" fill="currentColor"/><path d="M100,38 l8,-6"/><circle cx="96" cy="72" r="4" fill="currentColor"/><path d="M100,72 l8,4"/></g><text x="179.5" y="123" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">Light comes in</text><text x="179.5" y="137" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">packets of hf</text><g transform="translate(242,4)"><rect x="0" y="0" width="113" height="104" rx="10" stroke-width="1.5"/><path d="M46,20 L52,38 M66,20 L60,38" class="u"/><circle cx="56" cy="58" r="22" fill="#E0B400" stroke="currentColor"/><circle cx="56" cy="58" r="16"/><text x="56" y="62" font-size="11" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1921</text></g><text x="298.5" y="123" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">Nobel for this,</text><text x="298.5" y="137" font-size="11" text-anchor="middle" fill="currentColor" stroke="none">not relativity</text></svg>
<p>In 1905 Albert Einstein was 26 and worked six days a week as a "technical expert, third class" at the Swiss patent office in Bern, checking other people's inventions; no university had given him a job. In his spare time that year he wrote four papers that changed physics. The first, finished in March, said that light carries energy in packets of $hf$, and used them to explain the photoelectric effect.</p>
<p>Few physicists believed it. Robert Millikan spent about ten years testing the equation, expecting to prove it wrong. His own careful measurements, published in 1916, agreed with it exactly and gave a good value of Planck's constant. Einstein's Nobel Prize, the 1921 prize, was given "for his discovery of the law of the photoelectric effect", not for relativity.</p>
<p class="story__myth"><b>Myth check:</b> Einstein did not fail maths. At 16, about two years younger than usual, he sat the entrance exam of the Zurich Polytechnic, did very well in maths and physics and failed the general part (languages and other subjects). He finished school at Aarau and got in the next year.</p>
<p class="discovery__why"><b>Why it matters here:</b> The equation below, $K_\text{max}=hf-\phi_0$, is exactly what Millikan tested and Einstein's Nobel was for.</p></aside>

```ng-figure
id: ch11-energy
title: One photon, one electron
svg:
<svg viewBox="0 0 344 226" role="img" aria-label="One photon lifts one electron: the highest electrons leave with the most kinetic energy, deeper ones with less, the deepest do not get out" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="30" y="80" width="165" height="112" class="uf" fill="currentColor" fill-opacity="0.08" stroke="none"/><path d="M30,80V192H195V80H334" stroke-width="2.2"/><path class="u" d="M30,136L195,136" stroke-dasharray="5 4"/><path stroke="#E0B400" d="M60,131L60,55" stroke-width="2.4" /><path d="M60,48L63.2,55L56.8,55Z" fill="#E0B400" stroke="none"/><circle cx="60" cy="136" r="4" fill="currentColor" stroke="none"/><path stroke="#E0B400" d="M110,147L110,71" stroke-width="2.4" /><path d="M110,64L113.2,71L106.8,71Z" fill="#E0B400" stroke="none"/><circle cx="110" cy="152" r="4" fill="currentColor" stroke="none"/><path stroke="#E0B400" d="M160,179L160,103" stroke-width="2.4" /><path d="M160,96L163.2,103L156.8,103Z" fill="#E0B400" stroke="none"/><circle cx="160" cy="184" r="4" fill="currentColor" stroke="none"/><path d="M66,46L255,46" stroke-width="1.6" /><path d="M262,46L255,49.2L255,42.8Z" fill="currentColor" stroke="none"/><path d="M116,62L255,62" stroke-width="1.6" /><path d="M262,62L255,65.2L255,58.8Z" fill="currentColor" stroke="none"/><path d="M150,96L170,96" stroke-width="1.2"/><path class="u" d="M290,61L290,49" stroke-width="1.6" /><path d="M290,42L293.2,49L286.8,49Z" class="uf" fill="currentColor" stroke="none"/><path class="u" d="M290,61L290,73" stroke-width="1.6" /><path d="M290,80L286.8,73L293.2,73Z" class="uf" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="312" y="66" text-anchor="start" font-size="14" font-weight="bold">K</text><text x="321" y="70" text-anchor="start" font-size="11">max</text><text x="68" y="112" text-anchor="start" font-size="15" font-weight="bold">hν</text><text x="112" y="214">inside the metal</text><text x="268" y="104">outside</text><text x="12" y="16" text-anchor="start">energy after the photon</text></g></svg>
caption: Every photon gives the same lift, hν. The highest electron has the most left over; a deeper one has less; the deepest does not get out at all.
part: 60, 136 | Highest electron | Pays only φ₀ and keeps hν − φ₀, the maximum.
part: 110, 152 | Deeper electron | Pays more, so it leaves more slowly.
part: 160, 184 | Too deep | The photon is absorbed, but the electron stays inside.
part: 290, 58 | Maximum kinetic energy | What the stopping potential measures.
```

:::formula Einstein's photoelectric equation
$K_\text{max}=h\nu-\phi_0=eV_0$

Work function and threshold: $\phi_0=h\nu_0=\dfrac{hc}{\lambda_0}$
:::

This is only conservation of energy, but it explains everything:

- **Threshold:** if $h\nu<\phi_0$, no single photon can free an electron, however many arrive. So $\nu_0=\phi_0/h$.
- **Energy:** $K_\text{max}$ depends on $\nu$, not on intensity.
- **Number:** brighter light brings more photons per second, so more electrons. Each photon is no stronger.
- **No delay:** the energy arrives in one packet.

:::skeleton Worked example: stopping potential
*Light of wavelength 400 nm falls on a metal of work function 2.0 eV. Find the maximum kinetic energy of the photoelectrons and the stopping potential. ($hc=1240$ eV nm)*

Photon energy $E=\dfrac{hc}{\lambda}=\dfrac{1240}{400}=3.1$ eV [1]

$K_\text{max}=E-\phi_0=3.1-2.0=$ **1.1 eV** [½]

$V_0=\dfrac{K_\text{max}}{e}=$ **1.1 V** [½]
:::

To test whether light will work on a metal at all, compare $1240/\lambda$ with $\phi_0$. For 500 nm it is 2.48 eV: enough for caesium (2.14 eV), not for sodium (2.75 eV).

:::tip Doubling the frequency does not double the energy
$K_\text{max}=h\nu-\phi_0$. Doubling $\nu$ doubles only the first term, so $K_\text{max}$ becomes **more** than double. With $h\nu=3$ eV and $\phi_0=2$ eV it goes from 1 eV to 4 eV.
:::

```ng-video
id: watch-photoelectric-equation
title: Einsteins photoelectric equation & work function | Dual nature of light | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=ARa6MWdmg2Y
channel: Khan Academy India - English
note: Then sketch $K_\text{max}$ against frequency, mark the threshold frequency and write what the slope equals.
```

```ng-numerical
id: photoelectric-v0
title: Stopping potential with fresh numbers
question: Light of wavelength {{lam}} nm falls on a metal of work function {{phi}} eV. Find the maximum kinetic energy of the photoelectrons and the stopping potential. ($hc=1240$ eV nm)
var: lam | 200 | 450 | 25
var: phi | 1.8 | 2.6 | 0.2
let: E = 1240/lam
answer: E - phi
unit: V
dp: 2
step: $E=\dfrac{hc}{\lambda}=\dfrac{1240}{ {{lam}} }={{E:2}}$ eV
step: $K_\text{max}=E-\phi_0={{E:2}}-{{phi}}={{E - phi:2}}$ eV, so $V_0=$ **{{E - phi:2}} V**
```

```ng-compare
id: wave-vs-photon
title: Wave theory vs photon picture of the photoelectric effect
cols: Wave theory predicts | Experiment (and photon picture)
row: $K_\text{max}$ | should grow with intensity | depends only on frequency: $h\nu-\phi_0$
row: Threshold frequency | none: any light works if bright enough | yes: no emission if $h\nu<\phi_0$
row: Time lag | dim light needs time to build up energy | instant: one photon, one electron
```

**In one breath:** Light comes as photons of energy $h\nu$; each frees one electron with $K_\text{max}=h\nu-\phi_0=eV_0$, which explains the threshold, the role of frequency and the instant emission.

## The straight line that measured h

*NCERT 11.4.3, 11.6 · Figure 11.5 · Equation 11.4 · Exercises Q11.5, Q11.6, Q11.8*

Put $K_\text{max}=eV_0$ into Einstein's equation and divide by $e$:

:::formula Stopping potential against frequency
$V_0=\dfrac he\,\nu-\dfrac{\phi_0}e$

Straight line, slope $h/e$
:::

```ng-figure
id: ch11-v0nu
title: Stopping potential against frequency
svg:
<svg viewBox="0 0 370 186" role="img" aria-label="Stopping potential against frequency" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M40,130L340,130"/><path d="M340,130L335.4,132L335.4,128Z" fill="currentColor" stroke="none"/><path d="M40,130L40,15"/><path d="M40,15L42,19.6L38,19.6Z" fill="currentColor" stroke="none"/><path class="u" d="M140,130L330,30" stroke-width="2.2"/><path class="u" d="M40,180L140,130" stroke-dasharray="4 3"/><circle cx="140" cy="130" r="2.2" fill="currentColor"/><path d="M240,72.1L300,72.1" stroke-width="0.8" stroke-dasharray="4 3"/><path d="M300,72.1L300,40.5" stroke-width="0.8" stroke-dasharray="4 3"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="340" y="143" text-anchor="end" font-style="italic">ν</text><text x="36" y="19" text-anchor="end" font-style="italic">V₀</text><text x="168" y="146">ν₀</text><text x="66" y="184" text-anchor="start" font-size="12.5">−φ₀/e</text><text x="306" y="60" text-anchor="start" font-size="12.5">slope = h/e</text></g></svg>
caption: Stopping potential rises linearly with frequency. The slope is h/e for every metal; the intercept on the frequency axis is the threshold frequency ν₀ of that metal.
part: 140, 130 | Threshold frequency ν₀ | Below it no electrons are emitted.
part: 268, 72 | Slope h/e | The same for every metal.
part: 40, 180 | Intercept −φ₀/e | Gives the work function.
```

The slope $h/e=4.14\times10^{-15}$ V s has nothing in it that belongs to the metal, so the lines for all metals are **parallel**. Only the starting point $\nu_0$ moves. Millikan distrusted the photon, and spent ten years (1906 to 1916) testing this line. It came out perfectly straight, and its slope gave the value of $h$ that Planck had found from a quite different problem, the glow of hot bodies.

```ng-video
id: watch-v0-graph
title: Stopping potential vs frequency graph | Dual nature of light | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=8z-uNNWIxtE
channel: Khan Academy India - English
note: Then draw the lines for two metals on one pair of axes and mark the slope and both thresholds.
```

```ng-draw
id: draw-v0-nu
title: Draw stopping potential against frequency
svg: ref: notes#ch11-v0nu
time: 3
```

```ng-derive
id: derive-v0-nu
title: From the photon to the straight line
prompt: Starting from the photon picture, obtain Einstein's photoelectric equation. Show that the graph of $V_0$ against $\nu$ is a straight line, and say how $h$ and $\phi_0$ are found from it.
time: 6
check: One photon of energy $h\nu$ is absorbed by one electron; at least $\phi_0$ is spent in leaving | 1
check: $K_\text{max}=h\nu-\phi_0$ and $K_\text{max}=eV_0$, so $V_0=\dfrac he\nu-\dfrac{\phi_0}e$ | 1
check: Straight line: $h=e\times$ slope; intercept on the ν-axis is $\nu_0$, and $\phi_0=h\nu_0$ | 1
```

```ng-graph
id: v0-nu-two-metals
title: Stopping potential against frequency for two metals
x: ν (×10¹⁴ Hz) | 0 | 15
y: V₀ (V) | 0 | 4
curve: metal 1 | max(0, 0.414*x - p1)
curve: metal 2 | max(0, 0.414*x - p2)
slider: p1 | $\phi_1$ (eV) | 1 | 4 | 0.1 | 2.1
slider: p2 | $\phi_2$ (eV) | 1 | 5 | 0.1 | 4.3
note: Parallel lines: the slope $h/e=4.14\times10^{-15}$ V s is the same for every metal. Each line starts at its own threshold frequency $\nu_0=\phi_0/h$.
```

When the threshold is known, subtract first: $eV_0=h(\nu-\nu_0)$. Light at $8\times10^{14}$ Hz on a metal with $\nu_0=5\times10^{14}$ Hz gives $V_0=4.14\times10^{-15}\times3\times10^{14}=1.24$ V.

```ng-fill
id: same-law-other-axes
title: The same law on other axes
cols: Graph | Slope
row: V₀ against ν | [[h/e]]
row: Maximum kinetic energy against ν | [[h]]
row: V₀ against 1/λ | [[hc/e]]
row: Photocurrent against intensity | [[depends on the metal and the colour; not a constant of nature]]
```

**In one breath:** $V_0$ against $\nu$ is a straight line of slope $h/e$ for every metal; where it meets the ν-axis is the threshold frequency, and from there $\phi_0=h\nu_0$.

## Counting photons

*NCERT 11.6, 11.7 · Example 11.1 · Exercise Q11.4(b)*

A lamp of power $P$ sends out photons of energy $h\nu$ each, so per second

:::formula Photons per second
$N=\dfrac{P}{h\nu}=\dfrac{P\lambda}{hc}$
:::

A 1 mW red laser sends out about $3\times10^{15}$ every second. That is why light looks smooth.

```ng-figure
id: ch11-beams
title: Same power, different photons
svg:
<svg viewBox="0 0 344 190" role="img" aria-label="Two beams of equal power: red light brings six small packets, blue light four larger ones in the same time" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="10" y="35" width="250" height="34" rx="6" stroke-width="1" stroke-dasharray="4 4"/><circle cx="30.8" cy="52" r="7.0" class="uf" fill="currentColor" stroke="none"/><circle cx="72.5" cy="52" r="7.0" class="uf" fill="currentColor" stroke="none"/><circle cx="114.2" cy="52" r="7.0" class="uf" fill="currentColor" stroke="none"/><circle cx="155.8" cy="52" r="7.0" class="uf" fill="currentColor" stroke="none"/><circle cx="197.5" cy="52" r="7.0" class="uf" fill="currentColor" stroke="none"/><circle cx="239.2" cy="52" r="7.0" class="uf" fill="currentColor" stroke="none"/><path d="M268,52L289,52" stroke-width="1.6" /><path d="M296,52L289,55.2L289,48.8Z" fill="currentColor" stroke="none"/><path d="M306,24L306,164" stroke-width="4"/><rect x="10" y="119" width="250" height="34" rx="6" stroke-width="1" stroke-dasharray="4 4"/><circle cx="41.2" cy="136" r="8.6" fill="#E0B400" stroke="none"/><circle cx="103.8" cy="136" r="8.6" fill="#E0B400" stroke="none"/><circle cx="166.2" cy="136" r="8.6" fill="#E0B400" stroke="none"/><circle cx="228.8" cy="136" r="8.6" fill="#E0B400" stroke="none"/><path d="M268,136L289,136" stroke-width="1.6" /><path d="M296,136L289,139.2L289,132.8Z" fill="currentColor" stroke="none"/><path d="M306,24L306,164" stroke-width="4"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="10" y="24" text-anchor="start">red, 660 nm: 6 photons of 1.9 eV</text><text x="10" y="108" text-anchor="start">blue, 440 nm: 4 photons of 2.8 eV</text><text x="10" y="184" text-anchor="start">same power, same time</text></g></svg>
caption: Both beams deliver the same energy each second. Blue photons are bigger, so there are fewer of them.
part: 156, 52 | Red beam | More photons, each with less energy.
part: 166, 136 | Blue beam | Fewer photons, each with more energy.
part: 306, 94 | Metal plate | Counts photons that carry enough energy each.
```

:::tip "Same intensity, higher frequency"
The book draws the same saturation current for every frequency, and so should you. Strictly, equal power means **fewer** bluer photons. If a question says "the same number of photons per second", the saturation current is exactly the same.
:::

Not every photon that lands frees an electron. Many are absorbed deeper in the metal or are reflected; for a plain metal surface often fewer than one in a thousand succeeds. If the photocurrent is $I$, the electrons per second are $I/e$, and their ratio to $N$ is the efficiency.

```ng-numerical
id: photons-per-second
title: Photons per second from a source
question: A source of power {{P}} mW emits light of wavelength {{lam}} nm. How many photons does it emit per second?
var: P | 1 | 10 | 1
var: lam | 400 | 700 | 50
let: E = 6.63e-34*3e8/(lam*1e-9)
answer: P*1e-3/E
unit: per second
step: $E=\dfrac{hc}{\lambda}=\dfrac{6.63\times10^{-34}\times3\times10^8}{ {{lam}}\times10^{-9} }={{E}}$ J
step: $n=\dfrac{P}{E}=\dfrac{ {{P}}\times10^{-3} }{ {{E}} }=$ **{{P*1e-3/E}} photons per second**
```

**In one breath:** Photons per second are $P/h\nu$, electrons per second are $I/e$; at equal power, bluer light has fewer but stronger photons.

## The photon as a particle

*NCERT 11.7 · Exercise Q11.4*

A packet with a definite energy **and** a definite [[momentum]] deserves to be called a particle. In the 1920s Compton scattered X-rays from electrons and found that each photon bounced off like a tiny ball, giving up part of its energy and momentum.

:::formula Photon energy and momentum
$E=h\nu=\dfrac{hc}{\lambda}$;   $p=\dfrac{h}{\lambda}=\dfrac{E}{c}$

Handy form: $E(\text{eV})=\dfrac{1240}{\lambda(\text{nm})}$
:::

- Photons of one frequency all have the same energy and momentum, whatever the intensity.
- They travel at $c$ in vacuum and have zero rest mass.
- They carry no charge, so electric and magnetic fields do not bend them.
- In a collision, energy and momentum are conserved. The **number** of photons need not be: one can be absorbed or created.

<aside class="side-note"><b>Side note:</b> Sunburn is a photon-energy effect, not a brightness effect. A UV-B photon (about 300 nm) carries $1240/300\approx4.1$ eV, enough to lock two neighbouring bases of DNA together (a thymine dimer) and garble the code there; a red photon (700 nm) carries only 1.8 eV, so hours under a bright red lamp do no such harm. Sunscreen works by absorbing those high-energy photons.</aside>

```ng-numerical
id: photon-kick
title: The kick of one photon
question: A hydrogen atom at rest (mass 1.67 × 10⁻²⁷ kg) absorbs a photon of wavelength {{lam}} nm. With what speed does it recoil?
var: lam | 100 | 700 | 50
let: p = 6.63e-34/(lam*1e-9)
answer: p/1.67e-27
unit: m/s
step: Momentum of the photon: $p=\dfrac h\lambda=\dfrac{6.63\times10^{-34} }{ {{lam}}\times10^{-9} }={{p}}$ kg m s⁻¹
step: The atom takes all of it: $v=\dfrac pm=$ **{{p/1.67e-27}} m/s**
```

**In one breath:** A photon carries energy $h\nu$ and momentum $h/\lambda$, travels at $c$, and has no charge or rest mass; intensity counts photons, frequency fixes the energy of each.

## The effect run backwards: X-rays

*NCERT Exercise Q11.1*

In the photoelectric effect a photon disappears and an electron flies off. In an X-ray tube a fast electron stops and a photon flies off.

```ng-figure
id: ch11-xray
title: An X-ray tube runs the photoelectric effect backwards
svg:
<svg viewBox="0 0 344 176" role="img" aria-label="An X-ray tube: electrons from a hot filament are accelerated through a voltage V and stopped by a metal target, which gives out X-rays" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="30" y="24" width="270" height="78" rx="34"/><path d="M62,46q12,4 0,9t0,9t0,9t0,7" stroke-width="2"/><path d="M236,38L262,38L262,90L214,90Z" class="uf" fill="currentColor" fill-opacity="0.35"/><path d="M78,54L216,54" stroke-width="1.5" /><path d="M223,54L216,57.2L216,50.8Z" fill="currentColor" stroke="none"/><path d="M78,64L211.5,64" stroke-width="1.5" /><path d="M218.5,64L211.5,67.2L211.5,60.8Z" fill="currentColor" stroke="none"/><path d="M78,74L207,74" stroke-width="1.5" /><path d="M214,74L207,77.2L207,70.8Z" fill="currentColor" stroke="none"/><path stroke="#E0B400" d="M222,88L210,129.3" stroke-width="2" /><path d="M208,136L206.9,128.4L213,130.2Z" fill="#E0B400" stroke="none"/><path stroke="#E0B400" d="M220.4,88L195.6,130" stroke-width="2" /><path d="M192,136L192.8,128.3L198.3,131.6Z" fill="#E0B400" stroke="none"/><path stroke="#E0B400" d="M218.8,88L180.7,130.8" stroke-width="2" /><path d="M176,136L178.3,128.6L183,132.9Z" fill="#E0B400" stroke="none"/><path d="M62,46L62,14"/><path d="M62,14L140,14"/><path d="M196,14L250,14"/><path d="M250,14L250,38"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="168" y="18" font-size="15" font-weight="bold">V</text><text x="148" y="18">−</text><text x="188" y="18">+</text><text x="48" y="122" text-anchor="start">hot filament</text><text x="262" y="122" text-anchor="start">target</text><text x="192" y="156">X-rays</text></g></svg>
caption: Electrons fall through V and are stopped by the target. An electron that gives all its energy to one photon makes the shortest wavelength.
part: 62, 64 | Filament | Thermionic emission supplies the electrons.
part: 140, 64 | Electrons | Each gains eV.
part: 244, 72 | Target | Stops the electrons.
part: 196, 112 | X-rays | No photon can carry more than eV.
```

An electron accelerated through $V$ arrives with energy $eV$. It may lose this in several steps, so photons of many energies come out. But no photon can carry more than the whole of $eV$. This sets a **maximum frequency** and a **minimum wavelength**:

:::formula Shortest X-ray wavelength
$h\nu_\text{max}=eV$, so $\lambda_\text{min}=\dfrac{hc}{eV}=\dfrac{1240}{V}$ nm
:::

At 30 kV the limit is 0.041 nm. The work function of the target (a few eV) is too small to matter here.

<aside class="side-note"><b>Side note:</b> A chest X-ray uses about 100 kV or more, so that the photons pass through the body. A breast X-ray uses only about 30 kV: gentler photons, because the small difference between soft tissues shows better at low energy.</aside>

```ng-numerical
id: xray-cutoff
title: The X-ray limit
question: Electrons are accelerated through {{V}} kV in an X-ray tube. Find the shortest wavelength of the X-rays, in picometres. (hc = 1240 eV nm, 1 nm = 1000 pm)
var: V | 20 | 120 | 10
answer: 1240/V
unit: pm
step: Largest photon energy: $eV={{V}}\times10^3$ eV
step: $\lambda_\text{min}=\dfrac{1240}{ {{V}}\times10^3 }$ nm $=$ **{{1240/V}} pm**
```

**In one breath:** A stopped electron can give all its energy to one photon, never more, so an X-ray tube at voltage $V$ has $\lambda_\text{min}=hc/eV$.

## Wave or particle? Ask what the experiment does

*NCERT 11.8 · Point to Ponder 4*

Light has not stopped being a wave. How it **travels**, through slits, lenses and gratings, is described by the wave. How it **gives up its energy**, to an electron or a molecule, is described by the photon. This is **[[wave–particle duality|wave-particle-duality]]**. Your eye uses both. The cornea and lens focus light as a wave; in the [[retina]], a molecule in a rod or cone absorbs one photon at a time.

The two pictures meet when particles are sent through a double slit one by one:

```ng-figure
id: ch11-buildup
title: Fringes built one electron at a time
svg:
<svg viewBox="0 0 344 132" role="img" aria-label="Electrons arriving one at a time: a few dots look random, hundreds begin to form stripes, thousands show bright and dark fringes" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><rect x="8" y="10" width="104" height="86" rx="3"/><path stroke-width="2.6" class="u" d="M60.8,28.4h0M61.1,75.9h0M78.6,90.6h0M35.2,50.2h0M61.8,53h0M75.6,35.7h0M42.3,36.5h0M93.3,30.4h0M23.3,21.9h0M55,71.1h0M40.4,21h0M58.4,81.6h0M29.6,84.9h0M22,89.1h0M54.8,27.7h0M24.6,83.5h0M78.4,24.9h0M82.1,91.9h0M81.9,71.3h0M92.5,72.5h0"/><rect x="120" y="10" width="104" height="86" rx="3"/><path stroke-width="2.0" class="u" d="M170.2,68.5h0M171.7,85.8h0M148.6,37.5h0M189.1,27.2h0M155.4,29.5h0M154.4,52.7h0M150.6,49.2h0M150.4,46.3h0M131.2,82.1h0M141.2,50.8h0M192.6,35.2h0M174,73h0M211,86.7h0M193.3,49.4h0M186.5,70.3h0M192.9,84.2h0M206.2,20.5h0M171.3,20.7h0M153.9,79.9h0M210.5,80.4h0M175.4,61.2h0M173.5,76.5h0M190.3,56h0M169.4,47.8h0M169.7,28.9h0M154.9,62.3h0M174.9,43.3h0M139.3,63.2h0M206.2,71.8h0M154.3,86h0M209.2,32.7h0M193.8,21.6h0M172.5,53.2h0M189.8,19.5h0M134.2,57h0M173.4,25.4h0M213,18.8h0M168.8,47.5h0M181.7,68.7h0M205,49.4h0M173.2,83.7h0M172.4,76.8h0M190.7,73.7h0M169,41.7h0M187.9,65.5h0M194.9,45.3h0M160.1,33.6h0M172.8,58.3h0M201.7,60.6h0M196.9,86.6h0M182.7,87.7h0M192.8,15.1h0M147.5,26.2h0M167.7,18.1h0M174.7,48.5h0M188.1,34.4h0M194.5,22.9h0M208.4,18.7h0M183.8,56.2h0M131,66.7h0M131.1,77.1h0M159.4,82.3h0M131.5,58h0M170.5,37.3h0M151.2,41.9h0M193.7,23.2h0M192.1,85.6h0M153.3,45.2h0M208.6,15.7h0M173.5,58.3h0M201.2,56.7h0M210.3,63.5h0M186.3,31.2h0M188.5,55.9h0M174.3,76.6h0M140.1,47.1h0M153.9,77.7h0M170,83.2h0M170.3,17.9h0M173.5,91.2h0M187.1,14.8h0M169.4,76.1h0M192.5,26.3h0M139.1,34.2h0M192.8,51.4h0M174.5,78.9h0M153.9,19.9h0M153.3,69.8h0M192.2,58h0M168,91.3h0M152.6,44.6h0M188,29.6h0M194.2,87.7h0M132.9,21.4h0M189.1,28h0M155.8,15.2h0M187.4,15.4h0M155.8,64.8h0M172.9,78.4h0M176.6,53h0M184.2,20.5h0M190.9,86.5h0M177.8,84.9h0M210.1,58.7h0M203.8,56.7h0M131.3,28h0M187.2,66.4h0M168.9,44.1h0M173.9,58.3h0M155.9,17h0M188.4,88.8h0M190.2,72.6h0M174.5,47.7h0M153.3,19.4h0M172.3,18.1h0M190.7,32.7h0M153.4,32.4h0M210.7,75.8h0M215.3,33h0M152.7,18.9h0M153.6,86.8h0M158,27.4h0M193.7,84.2h0M153.5,29.3h0M175,60.8h0M151.3,76.7h0M172,57.4h0M185.9,65.3h0M172.5,67.4h0M171,59.2h0M171.9,60.6h0M192.6,82.1h0M141.3,15.4h0M171.6,48.5h0M138,17.3h0M154.2,55h0M159,89.7h0M195.5,32.8h0M209.4,44.6h0M152.6,20h0M177,50h0M182.6,45.4h0M186.4,40.8h0M168.4,79.8h0M139.7,30.7h0M168.9,48.9h0M206.8,43.9h0M158.8,15.4h0M192.7,42.2h0M160.9,82.8h0"/><rect x="232" y="10" width="104" height="86" rx="3"/><path stroke-width="1.5" class="u" d="M267.2,54.5h0M258.9,25.8h0M266,56.4h0M300,30h0M319.1,36.8h0M269.1,17.2h0M319.4,63.3h0M283.7,26.4h0M268.8,25.8h0M271,45.5h0M267.3,15.8h0M300.1,50.6h0M320.5,84.9h0M284.7,42.1h0M301.3,14.1h0M288.2,32.7h0M283.4,56.8h0M268,83.1h0M266.1,68.2h0M315.1,62.5h0M283.1,42.8h0M287.3,33.4h0M267.2,54.1h0M248.1,19.4h0M319.5,33.8h0M284.7,44.6h0M304.7,69.8h0M267.4,73.2h0M303.9,78.8h0M304.5,17.3h0M267.7,56.3h0M282.4,38.1h0M263.2,62.2h0M250.1,22.4h0M282.9,39.2h0M262.3,51.6h0M271.1,18h0M265.7,28.2h0M282.5,76.9h0M252.9,27.2h0M247.4,42h0M285.4,30.4h0M303.7,85h0M297.3,35.8h0M307.2,72h0M253,25.1h0M269.6,14.7h0M284.2,39.1h0M266.8,22.5h0M266.9,41.9h0M297.8,62.1h0M290.5,79.3h0M302.2,65.9h0M266,91.2h0M283.1,79.5h0M304.3,77h0M319.1,35.8h0M297.8,57.3h0M271.1,16.9h0M316.1,28.2h0M277.4,40.5h0M266.3,35.7h0M253.3,68.1h0M280.8,23h0M270.3,91.6h0M302.4,42.1h0M265.8,25.4h0M279.9,87.4h0M301,86.8h0M263,88.5h0M300.5,46.1h0M288.4,83.9h0M300.2,84h0M327.2,63.4h0M281,50.3h0M266.3,61.2h0M249.7,71.9h0M244,64.6h0M287.4,22.7h0M284.7,58.3h0M248.5,54h0M286.4,61.8h0M275.7,26h0M304.4,55.4h0M267.6,65h0M270.4,49.2h0M288.6,31.4h0M266.2,32h0M271.4,61.5h0M283.8,72.8h0M318.6,36.3h0M301.3,90.8h0M297.3,86.9h0M277.9,39h0M306.5,23h0M288.6,23.2h0M281.3,47.7h0M302.2,74.7h0M303,34.4h0M260.7,78.3h0M282.7,72.7h0M245.8,80.1h0M268,88.2h0M287.4,23.4h0M302.2,88.2h0M305,80.9h0M305.8,33.4h0M260.3,51.8h0M262.2,35.7h0M284.9,26.5h0M299.1,84.3h0M242.5,58.5h0M286,55.1h0M270,29.4h0M303.7,51.9h0M289.9,37.4h0M268.2,87.2h0M325.8,52.2h0M325.6,54.5h0M302.1,59.2h0M268.2,15.2h0M268.2,49.5h0M252.9,33.8h0M282,40h0M264.9,70.7h0M287.8,73.6h0M281.7,15.1h0M283.9,19.1h0M323.8,30h0M279.6,23.4h0M269.4,37.9h0M253.6,55.1h0M287.9,73.5h0M284.4,39.8h0M280.1,80h0M280.6,87.6h0M283.9,50.3h0M253.5,37.7h0M281.4,38.7h0M287.9,39.9h0M320.7,53.7h0M263.3,67.6h0M269.3,52.8h0M272.4,52.7h0M282.3,89.7h0M262.9,20.6h0M284.4,57.3h0M282.3,79.6h0M284.3,29.3h0M265.1,85.7h0M319.6,28.5h0M302.6,90.8h0M295.8,70.7h0M283.2,41.6h0M302.7,38.6h0M262.2,64.5h0M268,54.8h0M282.8,81.3h0M287.4,72.1h0M267.4,18.1h0M322.6,56.2h0M288.9,70.1h0M305.8,73.8h0M279.8,22.3h0M321.3,19.5h0M278,47.2h0M301.4,17.6h0M304.2,18.3h0M281.5,19.7h0M265.2,81.5h0M284.8,45.1h0M321.2,75.7h0M304,42.5h0M266.3,46.1h0M279.7,82.6h0M279.6,84h0M286.7,27h0M299.7,76.9h0M302.4,78.6h0M299.1,38.3h0M247.3,75.9h0M306.9,52.2h0M302.8,77.9h0M318.5,68.9h0M303.1,82.5h0M266.1,77.4h0M268.8,47.6h0M301,41.7h0M303.8,82.9h0M319.7,42.4h0M245.1,41.5h0M318.8,21.9h0M300,39.1h0M280.9,57.8h0M270.2,33.4h0M264,15.3h0M265.8,35h0M281,38.3h0M302.5,46.2h0M281,55.6h0M264.9,76.1h0M302.4,49.5h0M285.4,81.2h0M300.7,48.9h0M288.2,59.1h0M296.6,31.2h0M299,19.7h0M241.5,76.2h0M249.5,16.3h0M300.7,28.5h0M304.9,18.6h0M283.2,55.4h0M267.7,60.2h0M323.8,53h0M284,58.1h0M305.6,81.4h0M250.2,16.9h0M272.6,17.6h0M324,22.8h0M263.5,22.7h0M252.1,55.8h0M272,58.3h0M284.8,51h0M248.7,69.2h0M323.2,36.2h0M319.1,61.2h0M290.2,74.9h0M262.9,61.3h0M302.6,80.2h0M268.6,14.1h0M297.2,69.8h0M266.5,38.4h0M301.8,75.1h0M245.4,49.8h0M271.7,64h0M281,51.2h0M284.9,18.6h0M279.7,76.7h0M282.5,51.4h0M250.5,47h0M278.7,42.7h0M321.3,14.9h0M248.7,83.5h0M307.9,66.7h0M246.5,64.9h0M281.2,85.5h0M266.8,84.5h0M284.4,56.6h0M266.5,72h0M247.4,27.2h0M297.9,42.8h0M303.5,61.8h0M269.8,80h0M297.7,38.6h0M272.3,25.1h0M320.3,50.9h0M306,63.8h0M293.9,49.4h0M245.3,46h0M298,74.7h0M300.3,55.3h0M315.2,25.3h0M300,54.6h0M246.2,29.4h0M287.2,14.2h0M272.5,78.4h0M247.6,32h0M281.5,41.5h0M280.9,49.5h0M301.8,39.5h0M290.4,17.5h0M316.4,38.7h0M252.9,15.2h0M244,38.6h0M265.1,41.7h0M247.6,48.5h0M264.1,87.5h0M306.2,31.7h0M242.1,46.2h0M288.4,58.1h0M263.9,66.6h0M268.2,43.5h0M261.9,37.1h0M264.6,16.3h0M282.1,82.6h0M286.5,21.9h0M283.4,72.6h0M284.3,79.2h0M300.7,55.6h0M323.2,51.1h0M283,37.9h0M320.8,31.5h0M306.2,86.9h0M286.7,51.4h0M268.5,83.1h0M278.8,66.4h0M246.5,46h0M281.4,60.5h0M316.7,32.5h0M322.2,22h0M304.8,72.3h0M299.6,63.9h0M290.4,71.1h0M299.8,42.7h0M297.4,84.2h0M280.4,49.2h0M301.3,22.5h0M301,81.7h0M268.6,65.8h0M274.1,39.4h0M302.3,37.8h0M287,15.1h0M264,54.9h0M307.1,24.2h0M285,90.5h0M272.9,66.2h0M260.9,37.6h0M315.1,59.4h0M243.3,88h0M286.6,75.9h0M278.8,68.6h0M303.4,74.2h0M286.5,36.4h0M321.3,74.2h0M271.2,14.1h0M264.4,31.3h0M250.1,52.5h0M245.9,61.5h0M319.9,68.8h0M323.4,37h0M269.9,41.8h0M282.3,57.2h0M249.1,60.3h0M315.4,37.7h0M282.9,79.1h0M263.8,81.6h0M278.3,75.5h0M289.1,35.6h0M260.9,57.6h0M250.8,58.9h0M298.1,22.8h0M285.7,57.1h0M301.1,57.1h0M279.6,75.6h0M262.8,29.1h0M282.1,37.1h0M272.9,15.4h0M289.8,66.6h0M303.6,89.7h0M282.2,53.9h0M270.4,83.3h0M318.5,90.2h0M281.3,75.8h0M319.3,64.5h0M282.8,26.4h0M281.4,76.7h0M288.5,33.9h0M304.4,67.3h0M283.5,15.5h0M251.9,18.2h0M266.3,89.6h0M300.6,43h0M282,86.1h0M282.4,52.3h0M284.5,31.7h0M302.1,72.6h0M284.9,20.6h0M298,16.7h0M302,55h0M270.2,74.3h0M285.1,71.1h0M288.9,52.4h0M306.9,63.1h0M247.4,23.9h0M299.6,73.8h0M286.4,19.3h0M298,79.7h0M289,22h0M299.5,61.8h0M265.2,83.1h0M266.6,48.9h0M285.9,14.8h0M262.7,88.2h0M262.8,82.7h0M283.6,36.6h0M300,34h0M319.9,36.8h0M280.9,73.5h0M288.9,50.7h0M280.8,59.3h0M250.3,23.2h0M299.2,84.1h0M301.6,71.1h0M270.7,45.2h0M271,62.5h0M282.6,63.3h0M279.1,38.2h0M305.4,67.9h0M300.8,17.9h0M247,54.9h0M243.6,52.3h0M284.6,43.2h0M287.8,19.8h0M281.8,64.1h0M282,75h0M286,44.6h0M301.4,48h0M298.7,65.1h0M304.7,51.2h0M284.7,20.2h0M285.1,28h0M285.5,62h0M280.2,34.8h0M300,88.2h0M306.4,17h0M296.5,20.4h0M303.3,72.6h0M261.7,80.6h0M290.3,71.7h0M269.2,60.9h0M300,30.9h0M262.4,71.3h0M289,18.3h0M280.4,78.3h0M255.6,49.2h0M288.1,57.7h0M286.2,31.4h0M300.7,61.4h0M270.4,62.9h0M248.3,21.4h0M298.5,85.9h0M268.7,18.1h0M264.6,90.5h0M298.1,85.6h0M268.5,20.2h0M243.5,75.5h0M286.9,74.6h0M284.7,63.5h0M290.4,25.1h0M247.5,86h0M269.6,68.3h0M314.6,47h0M280,54.1h0M284.8,30.6h0M303.5,79.6h0M279.1,36.7h0M296.3,85.2h0M297.4,31.1h0M318.1,38.2h0M244.1,59.3h0M270.7,19.2h0M259.4,49h0M282.2,86.1h0M269.7,46.7h0M302.5,67.9h0M299.4,55.7h0M265.9,63.6h0M301.3,22.7h0M284.5,91.2h0M282.6,70.4h0M324.7,89.3h0M264,72.7h0M264.2,84.6h0M305.6,21.9h0M250.3,67.5h0M314.2,54.1h0M268.9,87.4h0M250.3,49.9h0M299.3,29.5h0M244.8,38.5h0M252.3,64.3h0M324.2,62h0M270.1,83.3h0M248.1,54.6h0M304.8,62.4h0M268.2,30.3h0M281.3,33.9h0M268.5,59h0M261.3,79.1h0M248.8,38.4h0M284.8,79.1h0M318.6,16.1h0M268.3,14.5h0M269.6,82.2h0M297,17.8h0M288.3,81.3h0M294.8,30.2h0M287.8,55h0M266.8,45.3h0M308,85.4h0M288.3,77.6h0M320.8,82.8h0M303.7,15.6h0M304.4,48.2h0M314,70.4h0M303.9,88.3h0M264.1,72.8h0M283,84.3h0M271.8,20.4h0M287.5,88h0M251.1,67.7h0M284.6,84.7h0M267.9,37.1h0M280.5,56.1h0M319.1,30.2h0M245.8,62.7h0M317.4,43.7h0M268.9,39.7h0M298.9,85.1h0M282.4,44.4h0M262.4,31.7h0M302.7,23.1h0M307.2,53.8h0M247.6,51.1h0M249.1,82.6h0M266.5,87.1h0M303.4,58.7h0M265.2,65.3h0M323.4,36.4h0M285.9,80.6h0M315.9,16.3h0M295.8,84.8h0M303.3,85.4h0M283.4,16.8h0M251.7,77.7h0M299.3,50.6h0M284.2,53.1h0M296.5,58.3h0M271.5,89h0M283.1,89.3h0M284.3,43h0M251.9,67h0M285.5,52.5h0M283.6,59.4h0M280.6,58.8h0M289.2,85.9h0M263.9,48.6h0M316,84.3h0M301,72.1h0M284.4,85.8h0M300,53.7h0M287.5,53.9h0M297.4,20.4h0M263.8,50.6h0M270.8,24.3h0M303,55.5h0M281.5,28.3h0M285.7,58.7h0M247.3,46.5h0M318.6,56.7h0M277.4,56.3h0M283.5,19.2h0M285.6,84.2h0M265,43.9h0M288.8,73.2h0M299.2,29.5h0M261.1,54.4h0M320.8,31.8h0M302.2,30.5h0M265.6,74.2h0M298.2,69h0M320.3,15.5h0M284.8,37.4h0M282.3,34.3h0M288.4,87.5h0M261.3,42.5h0M266.4,56.9h0M282.1,86.1h0M299.2,43.5h0M246.3,85.9h0M298.7,55.3h0M287.4,44.8h0M247.1,71h0M247.9,86.7h0M298.4,75.6h0M315.2,56.6h0M278.8,85.2h0M268.8,18.7h0M301.7,65.7h0M281,31h0M288.8,65.1h0M264,20.4h0M270.4,61.6h0M270.2,24.2h0M301.2,91.5h0M268.9,35.7h0M298.7,91.8h0M281.5,17.4h0M302.8,74.1h0M282.5,54.8h0M269.7,68.5h0M251.4,79.8h0M263.7,27.9h0M270.3,65.3h0M277.9,36h0M265.7,74.2h0M266.8,72.7h0M248.8,36.8h0M284.7,40h0M285.6,56.9h0M286.5,23h0M267.6,43.3h0M287.6,67.9h0M271.3,49.3h0M284.6,17h0M244.2,27.7h0M264.4,80.3h0M284.1,51.8h0M265,53.2h0M283.8,69.5h0M301.5,29.1h0M277.8,72.1h0M248.9,85.9h0M301.6,30.2h0M300.4,33.1h0M250.8,25.2h0M264,35.5h0M248.7,62.9h0M252.9,19.5h0M296.6,78.9h0M314.1,83h0M284,89.3h0M279.3,76.4h0M307.2,42h0M296.6,91.7h0M305,74.2h0M259.9,28.2h0M286.4,80.8h0M261.7,46.7h0M251.7,52.1h0M301.7,27.6h0M281.2,27.7h0M299.4,89.1h0M262,19.9h0M302.3,35.4h0M305,22.7h0M277.9,30.4h0M267.6,26.6h0M266.3,41.5h0M309.2,36.4h0M303.9,15.6h0M300.2,16.3h0M270.6,92h0M242.2,60.4h0M269.5,82.5h0M284,75.2h0M243.3,76.9h0M319.4,30h0M262.2,60h0M321.3,69.1h0M283.6,82.5h0M305.1,43.7h0M245.5,30.2h0M316.4,89.6h0M280.1,25.8h0M263,34.1h0M261.8,19.4h0M279.4,90.7h0M282.7,68.9h0M248.3,18.3h0M261.2,17.5h0M282,52.2h0M284.9,54.2h0M278.7,80.1h0M247.4,18.8h0M288.3,76.8h0M287.7,84.3h0M271.3,65.8h0M299.9,54.7h0M300.5,51.3h0M302.6,77.6h0M315.7,16.3h0M265.2,81.6h0M299.4,87.3h0M302.1,28h0M285.4,55.7h0M287.8,25.5h0M262.1,71.8h0M264.7,18.7h0M307.1,23.3h0M260.6,25.9h0M280.1,50.7h0M267,65.4h0M265.3,52.9h0M325.3,83.4h0M298.3,54.4h0M300.2,33.7h0M277.1,87.4h0M286,56.7h0M302.5,68.9h0M299.7,70.9h0M296.4,57.9h0M323.9,71.3h0M288.5,54.2h0M259.5,23.4h0M319.8,51.8h0M261.4,59.1h0M247.9,36.6h0M299.3,90.6h0M321.7,89.5h0M298.3,51h0M321.4,27.6h0M303.2,61.2h0M278.7,88.5h0M302.6,84.2h0M266.2,77.3h0M286,35.9h0M286.8,44h0M319.4,52.3h0M282.6,27.1h0M283.9,14.7h0M263.5,34.1h0M304.2,61.5h0M302.7,19.9h0M284.1,46.5h0M300.4,22.3h0M300.6,64h0M304.6,16.3h0M315,85.1h0M322.2,27.2h0M269.3,28.6h0M286.5,15.2h0M298.2,81h0M300.8,62.6h0M267.2,21.4h0M304.5,26.2h0M316.4,62.8h0M264.6,56.2h0M283.5,48.7h0M283.7,85h0M254.9,81.8h0M283.8,20.1h0M269.4,44.9h0M250.6,87.4h0M287.9,19h0M324.8,43h0M317.8,85.1h0M314.7,91.4h0M269.5,29.9h0M306.9,61h0M304.9,41.5h0M265.1,21.6h0M271.3,77.4h0M254.2,42.9h0M280.8,19.7h0M263.5,33.6h0M288.2,15.2h0M299.3,28.7h0M266.5,25.2h0M301.9,70.1h0M288.2,14.4h0M284.7,50.4h0M280.9,38.9h0M317.9,91.2h0M268.6,61.5h0M265.9,18.3h0M319.5,82.1h0M290.5,72.2h0M278.5,66.1h0M303,61.8h0M320.4,84.8h0M262.2,20.5h0M267.5,14.3h0M265,52.7h0M307.1,30.5h0M296.9,42h0M267.9,31.9h0M318.2,74.9h0M301,51.9h0M321.1,46.9h0M286.4,20.2h0M270.8,82.8h0M285.6,48.9h0M298.1,21h0M297.4,50.8h0M278,33.6h0M305.1,80h0M271.3,27.9h0M244.6,81.3h0M318.8,48.8h0M285.4,56.1h0M281.1,54h0M282.9,23.2h0M315.6,57.9h0M264.1,40.3h0M247.9,66.1h0M278.3,19.8h0M267.1,84.9h0M261.1,57.2h0M284.4,39.5h0M281.5,60.1h0M302.3,64.7h0M261.9,61.4h0M247.6,37.5h0M302.1,56.4h0M250.2,18.7h0M316.4,35.5h0M249.8,67.5h0M289,24h0M316.4,14.2h0M315.1,66.2h0M284.3,59.4h0M316.7,36h0M316.6,25.3h0M248.7,23.2h0M251.2,28.9h0M264.8,90h0M300.4,44.8h0M299,89.7h0M268.6,48.9h0M281.4,73.2h0M249.7,23.8h0M285.8,86.6h0M303.7,87.7h0M250.9,52.6h0M268.1,22.1h0M284.5,42.8h0M270.8,35.7h0M243.5,84.8h0M320.2,27.9h0M284.2,59.5h0M278.3,29h0M265.8,40.5h0M269.1,88.9h0M268,47.4h0M320.1,64.5h0M282.6,71.3h0M298.2,61h0M266,75.4h0M299.3,54.2h0M250.6,83.4h0M250.2,72.1h0M281.9,34.5h0M251,22h0M249.4,45.5h0M244.2,26.9h0M321,73.5h0M282.4,48.1h0M248.8,38.4h0M267.7,59.7h0M277.9,66.1h0M318.2,28.9h0M286.8,40h0M324,76.8h0M287.2,32.4h0M296.1,14.7h0M323.2,38.2h0M281.3,62.4h0M282.3,30.4h0M284.8,83h0M264.1,64.4h0M280.2,27.8h0M269.5,61.9h0M285.7,39.1h0M270.9,35.4h0M253.6,57.4h0M323.4,65.3h0M324.9,24.8h0M249.7,22.3h0M319.1,58.5h0M270.5,63.6h0M262.9,31.9h0M301.4,88.1h0M271.4,62.5h0M303.7,56.8h0M290,32.2h0M304.4,24.9h0M298.8,36h0M317.8,71.1h0M266.6,85.9h0M282.9,52h0M282.6,29.6h0M278.8,27.5h0M269.5,88.4h0M266.3,21.7h0M296.1,66.1h0M287.2,64.7h0M304.1,85.2h0M317.4,28.7h0M264.5,48.6h0M248.4,85.2h0M301.6,53h0M247.4,40.4h0M270.1,54.1h0M279.8,72.9h0M282.1,49.7h0M269.7,59.9h0M277.9,55.7h0M266.6,60.7h0M297.4,15.1h0M283.8,44.2h0M260.4,47.5h0M265.7,38.4h0M283.7,62.3h0M283.4,58.9h0M247.6,23h0M297,45.6h0M304.7,25.3h0M285.9,51.4h0M284.1,90.1h0"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="60" y="116">20 electrons</text><text x="172" y="116">150</text><text x="284" y="116">900</text></g></svg>
caption: Drawn by computer from the fringe rule. Each electron lands at one point, like a particle. Where it is likely to land follows a wave.
part: 60, 53 | A few electrons | The dots look scattered at random.
part: 284, 53 | Many electrons | The bright and dark fringes of a double slit.
```

```ng-video
id: watch-duality
title: Particles and waves: The central mystery of quantum mechanics - Chad Orzel
youtube: https://www.youtube.com/watch?v=Hk3fgjHNQ2Q
channel: TED-Ed
note: Then write two lists on paper: three facts that need waves, three that need particles.
```

```ng-fill
id: which-picture
title: Which picture does each need?
cols: What happens | Picture
row: Fringes behind two slits | [[wave]]
row: Electrons leaving zinc under ultraviolet light | [[photon]]
row: A lens forming an image | [[wave]]
row: X-rays losing energy as they bounce off electrons | [[photon]]
row: One grain of a photographic film turning dark | [[photon]]
```

**In one breath:** Light travels as a wave and is absorbed as photons; which picture you need depends on the experiment.

## Matter waves: the de Broglie relation

*NCERT 11.8 · Equations 11.5 to 11.7 · Example 11.3 · Exercise Q11.11*

In 1924 Louis de Broglie argued from [[symmetry]]. Nature is made of radiation and matter. If radiation is both wave and particle, matter should be too. He gave a particle of momentum $p$ a wavelength, its [[de Broglie wavelength|de-broglie-wavelength]]:

:::formula de Broglie wavelength
$\lambda=\dfrac{h}{p}=\dfrac{h}{mv}$

From kinetic energy $K$: $\lambda=\dfrac{h}{\sqrt{2mK}}$;   charge $q$ accelerated through $V$: $\lambda=\dfrac{h}{\sqrt{2mqV}}$

Electron through $V$ volts: $\lambda=\dfrac{1.227}{\sqrt V}$ nm
:::

Look at the two sides: $\lambda$ belongs to a wave, $p$ to a particle, and $h$ joins them. A photon obeys the same rule. Its momentum is $p=h\nu/c$, so

$$\frac hp=\frac{c}{\nu}=\lambda$$

The de Broglie wavelength of a photon **is** the wavelength of the light.

The charge appears only because it helps the particle gain speed. A neutron, with no charge, has a wavelength too.

:::skeleton Worked example: de Broglie wavelength of an electron
*An electron is accelerated from rest through 54 V. Find its de Broglie wavelength.*

$\lambda=\dfrac{1.227}{\sqrt V}$ nm [½]

$=\dfrac{1.227}{\sqrt{54}}=\dfrac{1.227}{7.35}=$ **0.167 nm** [½]
:::

```ng-video
id: watch-de-broglie
title: De Broglie wavelength  | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=iTRxuBxttj8
channel: Khan Academy Physics
note: Then work out on paper the de Broglie wavelength of an electron accelerated through 150 V, and of a 60 g ball at 30 m/s, and compare them with the size of an atom.
```

```ng-numerical
id: electron-wavelength
title: de Broglie wavelength of an electron
question: An electron is accelerated from rest through {{V}} V. Find its de Broglie wavelength.
var: V | 25 | 400 | 25
answer: 1.227/sqrt(V)
unit: nm
step: $\lambda=\dfrac{1.227}{\sqrt V}$ nm $=\dfrac{1.227}{\sqrt{ {{V}} }}$ nm
step: $\lambda=$ **{{1.227/sqrt(V)}} nm**
```

```ng-graph
id: de-broglie-voltage
title: Electron wavelength against accelerating voltage
x: V (volts) | 10 | 500
y: λ (nm) | 0 | 0.4
curve: λ = 1.227/√V | 1.227/sqrt(x)
note: Four times the voltage halves the wavelength. Around 100 V, λ ≈ 0.12 nm, about an atomic spacing.
```

```ng-mnemonic
id: hp-printer
title: de Broglie wavelength
trick: **"λ = h/p — remember the HP printer"**
meaning: $\lambda=\dfrac hp=\dfrac{h}{mv}=\dfrac{h}{\sqrt{2mK}}$; through a voltage $V$: $\dfrac{h}{\sqrt{2mqV}}$.
prompt: Write the de Broglie relation and its form for a charge accelerated through V.
```

**In one breath:** Every moving particle has a wavelength $\lambda=h/p$, the same rule that a photon obeys; for an electron accelerated through $V$ volts it is $1.227/\sqrt V$ nm.

## Comparing wavelengths: what is kept the same?

*NCERT 11.8 · Summary 9*

Every comparison question is $\lambda=h/p$ with $p$ written in terms of what is held constant.

- **Same momentum:** same $\lambda$, whatever the particle.
- **Same speed:** $\lambda\propto\dfrac1m$. The lighter particle has the longer wave.
- **Same [[kinetic energy|kinetic-energy]]:** $\lambda\propto\dfrac1{\sqrt m}$.
- **Same voltage from rest:** $\lambda\propto\dfrac1{\sqrt{mq}}$, so $\lambda_e>\lambda_p>\lambda_\alpha$.

```ng-figure
id: ch11-lines
title: λ against 1/√V
svg:
<svg viewBox="0 0 344 190" role="img" aria-label="de Broglie wavelength against one over root V: two straight lines through the origin, steeper for the proton than for the alpha particle" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M40,156L323,156" stroke-width="1.6" /><path d="M330,156L323,159.2L323,152.8Z" fill="currentColor" stroke="none"/><path d="M40,156L40,23" stroke-width="1.6" /><path d="M40,16L43.2,23L36.8,23Z" fill="currentColor" stroke="none"/><path class="u" d="M40,156L250,30" stroke-width="2.4"/><path stroke="#E0B400" d="M40,156L310,98.7" stroke-width="2.4"/><path d="M180,156L180,72" stroke-dasharray="3 4" stroke-width="0.9"/><circle cx="180" cy="72" r="3.4" fill="currentColor" stroke="none"/><circle cx="180" cy="126.3" r="3.4" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="30" y="20" font-size="15">λ</text><text x="326" y="176" text-anchor="end" font-size="14">1/√V</text><text x="262" y="34" text-anchor="start">proton</text><text x="300" y="84">alpha</text></g></svg>
caption: Straight lines through the origin with slope h/√(2mq). At any one voltage the proton's wavelength is 2√2 times that of the alpha particle.
part: 215, 51 | Proton | Smaller mq, steeper line.
part: 230, 115.7 | Alpha particle | 4 times the mass, twice the charge.
part: 180, 72 | Same voltage | Compare the two heights here.
```

:::tip A photon is not in this race
An electron and a photon with the same $\lambda$ have the same **momentum**, but not the same energy. For the photon $E=pc$; for the electron $K=p^2/2m$. At 0.1 nm the photon has 12&nbsp;400&nbsp;eV and the electron only 151 eV.
:::

```ng-fill
id: same-what-lambda
title: Comparing de Broglie wavelengths
cols: Particles have the same … | λ depends on | So
row: momentum | nothing else | [[equal wavelengths]]
row: kinetic energy | [[$1/\sqrt m$]] | lighter particle has larger λ
row: accelerating voltage | $1/\sqrt{mq}$ | [[$\lambda_e>\lambda_p>\lambda_\alpha$]]
```

**In one breath:** Write $p$ in terms of what is held constant: equal $p$ gives equal $\lambda$, equal $K$ gives $1/\sqrt m$, equal voltage gives $1/\sqrt{mq}$.

## Why a cricket ball never bends round a corner

*NCERT 11.8 · Example 11.3 · Exercise Q11.10*

A 0.16 kg ball at 40 m s⁻¹ has $p=6.4$ kg m s⁻¹, so

$$\lambda=\frac{6.63\times10^{-34}}{6.4}\approx10^{-34}\ \text{m}$$

```ng-figure
id: ch11-ladder
title: How small is the wave?
svg:
<svg viewBox="0 0 348 176" role="img" aria-label="A scale of lengths in powers of ten, with matter wavelengths above it and sizes below it" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M14,92L335,92" stroke-width="1.6" /><path d="M342,92L335,95.2L335,88.8Z" fill="currentColor" stroke="none"/><path d="M29.7,88L29.7,96"/><path d="M78.2,88L78.2,96"/><path d="M126.7,88L126.7,96"/><path d="M175.2,88L175.2,96"/><path d="M223.7,88L223.7,96"/><path d="M272.2,88L272.2,96"/><path d="M320.7,88L320.7,96"/><path class="u" d="M39.6,92L39.6,48" stroke-width="1.8"/><circle cx="39.6" cy="92" r="4" class="uf" fill="currentColor" stroke="none"/><path class="u" d="M173.5,92L173.5,48" stroke-width="1.8"/><circle cx="173.5" cy="92" r="4" class="uf" fill="currentColor" stroke="none"/><path class="u" d="M273.1,92L273.1,48" stroke-width="1.8"/><circle cx="273.1" cy="92" r="4" class="uf" fill="currentColor" stroke="none"/><path stroke="#E0B400" d="M225.6,92L225.6,117" stroke-width="1.8"/><circle cx="225.6" cy="92" r="4" fill="#E0B400" stroke="none"/><path stroke="#E0B400" d="M275.1,92L275.1,137" stroke-width="1.8"/><circle cx="275.1" cy="92" r="4" fill="#E0B400" stroke="none"/><path stroke="#E0B400" d="M311,92L311,117" stroke-width="1.8"/><circle cx="311" cy="92" r="4" fill="#E0B400" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="50" y="40">cricket ball</text><text x="173.5" y="40">pollen grain</text><text x="273.1" y="40">electron, 100 V</text><text x="225.6" y="130">proton</text><text x="275.1" y="150">atom</text><text x="310" y="130">bacterium</text><text x="29.7" y="112" font-size="12">10⁻³⁵ m</text><text x="126.7" y="112" font-size="12">10⁻²⁵</text><text x="8" y="16" text-anchor="start" font-weight="bold">de Broglie wavelength</text><text x="8" y="170" text-anchor="start" font-weight="bold">real sizes</text></g></svg>
caption: Each mark is 100 000 times the one before. Only the electron's wave is as large as something real: an atom.
part: 39.59400000000003, 68 | Cricket ball | About 10⁻³⁴ m, far smaller than a proton.
part: 173.45399999999998, 68 | Pollen grain | Slow and light, yet still about 10⁻²⁰ m.
part: 273.073, 68 | Electron through 100 V | 0.12 nm, the spacing of atoms in a crystal.
```

Waves show themselves only at gaps about as wide as the wavelength (Ch 10). No gap is $10^{-34}$ m wide; a single proton is $10^{19}$ times bigger. So a ball's wave can never show. An electron accelerated through 100 V has $\lambda\approx0.12$ nm, the distance between atoms in a crystal. A crystal does scatter it into a [[diffraction]] pattern, and this is how [[matter waves|matter-wave]] were confirmed in 1927 (the experiment itself is not in the board syllabus).

<aside class="side-note"><b>Side note:</b> Light cannot show detail much smaller than its own wavelength (about 500 nm), so a light microscope just sees bacteria but not most viruses, which are about 100 nm across. Electrons accelerated through tens of kilovolts have wavelengths of a few picometres; electron microscopes use them to image viruses, cell membranes and even the shapes of protein molecules.</aside>

```ng-explain
id: why-no-ball-waves
prompt: A friend says, "de Broglie must be wrong, because I have never seen a ball diffract." Answer in three lines, with one number.
lines: 3
answer: λ = h/mv, and h is tiny. For a cricket ball λ is about 10⁻³⁴ m, far smaller than a proton, so no slit is narrow enough to show it. An electron has so little mass that its λ is about 10⁻¹⁰ m, and a crystal does diffract it.
```

**In one breath:** Because $h$ is so small, only particles as light as electrons, protons or neutrons have wavelengths big enough to notice; those of everyday things are hopelessly small.
