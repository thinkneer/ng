# Ch 3 · Current Electricity

Chapters 1 and 2 dealt with charges at rest. Now the charges move. This chapter explains what an electric current really is inside a wire, why a wire resists it, what a cell does to keep it going, and the two rules (Kirchhoff's) that let you solve any circuit made of cells and resistors.

:::tip You need from earlier
- **Charge and electric field** (Ch 1): force on a charge is $qE$.
- **Potential difference** (Ch 2): work per unit charge.
- **Ohm's law and series/parallel resistors** (Class 10, Electricity).
:::

*Read alongside NCERT Physics Part I, Chapter 3 (in your textbook, or [ncert.nic.in/textbook/pdf/leph103.pdf](https://ncert.nic.in/textbook/pdf/leph103.pdf)). Each section below names the NCERT sections, figures, examples and exercise questions it explains.*

## Electric current and drift velocity

*NCERT 3.1–3.3, 3.5, 3.5.1 · Figures 3.1, 3.3, 3.4*

[[Current|electric-current]] is the rate at which charge flows through a cross-section. If a net charge $\Delta q$ crosses in time $\Delta t$:

:::formula Electric current
$I=\dfrac{\Delta q}{\Delta t}$ (or $I=\dfrac{dq}{dt}$); unit ampere, 1 A = 1 C s⁻¹

Direction: that of positive charge flow, so opposite to the electrons' motion. Current is a scalar.
:::

Inside a copper wire there are about $10^{29}$ free [[electrons|electron]] per cubic metre, rushing about at random with speeds near $10^5$ m s⁻¹. With no battery, their random velocities average to zero and no current flows. Put charge on the two ends and a field $\vec E$ appears along the wire. The electrons would cancel those charges in an instant and the current would die, so something must keep topping up the ends. That is the job of a cell.

With the cell in place the field is steady. Each electron is now accelerated opposite to $\vec E$ at $a=eE/m$, but only until it collides with a vibrating [[ion]] and loses its extra velocity. On average it gains velocity for the **[[relaxation time|relaxation-time]]** $\tau$ between collisions (around $10^{-14}$ s), so the whole electron cloud picks up a small average velocity, the **[[drift velocity|drift-velocity]]**.

:::formula Drift velocity and mobility
$\vec v_d=-\dfrac{e\vec E}{m}\tau$, so $v_d=\dfrac{eE\tau}{m}$ (opposite to $\vec E$ for electrons)

[[Mobility|mobility]] $\mu=\dfrac{v_d}{E}=\dfrac{e\tau}{m}$; unit m² V⁻¹ s⁻¹
:::

Now count how much charge crosses a section. In time $\Delta t$, every free electron within a length $v_d\Delta t$ of the section gets across.

```ng-figure
id: ch03-drift
title: Drift of electrons through a wire
svg:
<svg viewBox="0 0 340 130" role="img" aria-label="Electrons drifting through a conductor of cross-section A" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="60" cy="65" rx="12" ry="30" fill="none"/><path d="M60,35L300,35"/><path d="M60,95L300,95"/><path d="M300,35 A12,30 0 0 1 300,95"/><ellipse class="u" cx="170" cy="65" rx="12" ry="30" fill="none"/><ellipse class="u" cx="250" cy="65" rx="12" ry="30" fill="none" stroke-dasharray="4 3"/><circle cx="195" cy="50" r="2.4" fill="currentColor"/><circle cx="215" cy="75" r="2.4" fill="currentColor"/><circle cx="235" cy="58" r="2.4" fill="currentColor"/><circle cx="205" cy="85" r="2.4" fill="currentColor"/><circle cx="225" cy="45" r="2.4" fill="currentColor"/><circle cx="240" cy="80" r="2.4" fill="currentColor"/><path d="M150,65L120,65"/><path d="M120,65L124.6,63L124.6,67Z" fill="currentColor" stroke="none"/><path d="M170,112L250,112"/><path d="M250,112L246.3,113.6L246.3,110.4Z" fill="currentColor" stroke="none"/><path d="M170,112L173.7,110.4L173.7,113.6Z" fill="currentColor" stroke="none"/><path d="M260,18L310,18" stroke="#E0B400" stroke-width="2"/><path d="M310,18L304.5,20.4L304.5,15.6Z" fill="#E0B400" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="135" y="58" font-size="11">e⁻ drift</text><text x="210" y="126" font-style="italic">v<tspan font-size="8" dy="3">d</tspan><tspan dy="-3"> Δt</tspan></text><text x="170" y="27">area A</text><text x="315" y="22" text-anchor="start" font-style="italic">E, I</text></g></svg>
caption: In time Δt every free electron within a length $v_{d}$ Δt of the shaded section crosses it. Electrons drift opposite to E; conventional current I is along E.
part: 170, 65 | Cross-section A | Count the electrons crossing it in time Δt.
part: 210, 112 | Length $v_{d}$ Δt | Every electron within it crosses the section in Δt.
part: 215, 75 | Free electrons | n per m³; they drift opposite to E.
part: 290, 18 | Field and current | Conventional current flows along E.
```

That cylinder has volume $Av_d\Delta t$ and holds $nAv_d\Delta t$ electrons, so the charge crossing is $neAv_d\Delta t$.

:::formula Current and drift velocity
$I=neAv_d$; current density $j=\dfrac{I}{A}=nev_d$
:::

:::skeleton Worked example: drift speed
*A copper wire of cross-section $2.0\times10^{-6}$ m² carries 3.4 A; $n=8.5\times10^{28}$ m⁻³. Find the drift speed.*

$v_d=\dfrac{I}{neA}$ [½]

$=\dfrac{3.4}{8.5\times10^{28}\times1.6\times10^{-19}\times2\times10^{-6}}=$ **$1.25\times10^{-4}$ m s⁻¹** [½]
:::

```ng-video
id: watch-drift-velocity
title: Drift velocity (concept & intuition) | Electricity | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=v-En7qY5vzY
channel: Khan Academy India - English
note: Then derive $I=neAv_d$ on paper with a labelled sketch of the wire segment of length $v_d\,\Delta t$.
```

```ng-numerical
id: drift-speed
title: Drift speed with fresh numbers
question: A copper wire of cross-section {{A}} mm² carries {{I}} A. Copper has $8.5\times10^{28}$ free electrons per m³. Find the drift speed.
var: A | 1 | 5 | 0.5
var: I | 1 | 10 | 1
answer: I/(8.5e28*1.6e-19*A*1e-6)*1000
unit: mm/s
step: $v_d=\dfrac{I}{neA}=\dfrac{ {{I}} }{8.5\times10^{28}\times1.6\times10^{-19}\times{{A}}\times10^{-6}}$ m/s
step: $v_d=$ **{{I/(8.5e28*1.6e-19*A*1e-6)*1000}} mm/s**: tiny, as expected
```

```ng-draw
id: draw-drift
title: Draw the figure for $I=neAv_d$
svg: ref: notes#ch03-drift
time: 2
```

**In one breath:** A field makes free electrons drift slowly against it, $v_d=eE\tau/m$; the current is $I=neAv_d$, and the signal travels fast even though the electrons don't.

## Slow electrons, large currents

*NCERT 3.5 · Figure 3.3 · Examples 3.1, 3.2 · Exercise Q3.9 · Points to Ponder 1, 4, 5*

How many [[free electrons|free-electron]] does a metal have? Count its atoms. Silver has density $10.5\times10^3$ kg m⁻³ and molar mass 108 g, and each atom frees about one electron.

:::skeleton Worked example: counting free electrons
*A silver wire of cross-section 1.0 mm² carries 2.0 A. Find $n$ and the drift speed.*

Mass of 1 m³ $=10.5\times10^6$ g, so

$n=\dfrac{10.5\times10^6}{108}\times6.02\times10^{23}$ [1]

$n=$ **$5.9\times10^{28}$ m⁻³** [½]

$v_d=\dfrac{I}{neA}=$ **$2.1\times10^{-4}$ m s⁻¹** [½]
:::

At that speed an electron needs nearly four hours to cover 3 m. Now set this drift beside the other speeds in the wire.

```ng-figure
id: ch03-speeds
title: Four speeds in one wire
svg:
<svg viewBox="0 0 340 155" role="img" aria-label="A scale of speeds from the slow drift of electrons to the speed of the field" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20,100L328,100"/><path d="M328,100L321.9,103.5L321.9,96.5Z" fill="currentColor" stroke="none"/><path d="M50,96L50,104"/><path d="M130,96L130,104"/><path d="M210,96L210,104"/><path d="M290,96L290,104"/><circle cx="51.9" cy="100" r="6" fill="#E0B400" stroke="none"/><path d="M51.9,58L51.9,90" stroke-dasharray="3 3"/><circle cx="176" cy="100" r="5" class="uf"/><path d="M176,58L176,90" stroke-dasharray="3 3"/><circle cx="231.6" cy="100" r="5" class="uf"/><path d="M231.6,58L231.6,90" stroke-dasharray="3 3"/><circle cx="299.5" cy="100" r="5" class="uf"/><path d="M299.5,58L299.5,90" stroke-dasharray="3 3"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="50" y="124">10⁻⁴</text><text x="130" y="124">1</text><text x="210" y="124">10⁴</text><text x="290" y="124">10⁸</text><text x="175" y="146" font-size="12">speed in m/s (each step is ten times)</text><text x="51.9" y="34">electron</text><text x="51.9" y="49">drift</text><text x="176" y="34">copper</text><text x="176" y="49">atoms</text><text x="231.6" y="34">random</text><text x="231.6" y="49">electrons</text><text x="299.5" y="34">the</text><text x="299.5" y="49">field</text></g></svg>
caption: The drift is about a thousand million times slower than the electrons' own random motion, and slower still compared with the field.
part: 52, 78 | Drift of the electrons | About 10⁻⁴ m/s: slower than a snail.
part: 176, 78 | Copper atoms shaking | About 200 m/s at room temperature.
part: 231.6, 78 | Random motion of free electrons | About 10⁵ m/s, in every direction at once.
part: 299.5, 78 | The electric field | Close to 3 × 10⁸ m/s along the wire.
```

Four questions follow, and examiners ask all of them.

**Why does a bulb light at once?** The field is set up along the whole wire almost at the speed of light, so electrons everywhere start drifting together. Nobody waits for the electrons from the switch to arrive.

**How can such a slow drift carry amperes?** Because $n$ is enormous. Each electron does little; $10^{29}$ of them in every cubic metre do a lot.

**The force on an electron is steady, so why is its drift not getting faster?** It does speed up, but only until the next collision, which throws it off in a random direction. Averaged over all the electrons, the gain is always $eE\tau/m$.

**Do all the electrons move the same way?** No. The drift is a small push added to a fast random motion.

```ng-figure
id: ch03-path
title: One electron, with and without a field
svg:
<svg viewBox="105 0 240 178" role="img" aria-label="Zigzag path of one electron without a field, and the same path shifted by a field" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M250,95L295.8,125.7L239,146.1L200.7,118.7L167.6,96.6L174.9,58.1L223,56.5L274.3,43.2L307.4,69.7" stroke-opacity="0.6"/><path d="M250,95Q272.9,110.4 286,125.7Q257.7,135.9 217.7,146.1Q198.5,132.4 172.2,118.7Q155.6,107.7 134,96.6Q137.7,77.4 136.5,58.1Q160.5,57.3 177.1,56.5Q202.8,49.8 219.5,43.2Q236,56.4 246.8,69.7" class="u" stroke-width="2" stroke-dasharray="5 3"/><circle cx="295.8" cy="125.7" r="2.5" fill="currentColor" stroke="none"/><circle cx="239" cy="146.1" r="2.5" fill="currentColor" stroke="none"/><circle cx="200.7" cy="118.7" r="2.5" fill="currentColor" stroke="none"/><circle cx="167.6" cy="96.6" r="2.5" fill="currentColor" stroke="none"/><circle cx="174.9" cy="58.1" r="2.5" fill="currentColor" stroke="none"/><circle cx="223" cy="56.5" r="2.5" fill="currentColor" stroke="none"/><circle cx="274.3" cy="43.2" r="2.5" fill="currentColor" stroke="none"/><circle cx="250" cy="95" r="4.5" fill="currentColor" stroke="none"/><circle cx="307.4" cy="69.7" r="4.5" fill="currentColor" stroke="none"/><circle cx="246.8" cy="69.7" r="4.5" class="uf" stroke="none"/><path d="M120,18L200,18" stroke="#E0B400" stroke-width="2"/><path d="M200,18L193.9,21.5L193.9,14.5Z" fill="#E0B400" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="212" y="23" text-anchor="start" font-style="italic">E</text><text x="262" y="99" text-anchor="start">A</text><text x="319.4" y="73.7" text-anchor="start">B</text><text x="232.8" y="73.7">B′</text></g></svg>
caption: Full line: eight straight flights between collisions, from A to B. Dashed line: the same flights with a field to the right. Each one bends a little to the left, so the electron ends at B′.
part: 167, 97 | A collision | The electron leaves in a random direction.
part: 159, 30 | Field E | It pushes the electron the other way, to the left.
part: 219, 43 | A curved flight | Between collisions the path is no longer straight.
part: 267, 64 | End point B′ | The shift from B to B′ is the drift.
```

A wire with a current in it is still neutral: for every drifting electron there is a fixed positive ion. And current is a scalar although we draw it with an arrow. Two currents meeting at a junction simply add, whatever the angle between the wires.

<aside class="side-note"><b>Side note:</b> Not every current is made of electrons. In salt water, and in the body, positive and negative ions both move and both add to the current. The currents in a nerve are only microamperes, and they are carried by sodium and potassium ions.</aside>

```ng-explain
id: why-drift-is-steady
prompt: A classmate says: "The field pushes each electron all the time, so the current in a wire should keep growing." In three lines, explain why it does not.
lines: 3
answer: Each electron does gain speed between collisions. A collision sends it off in a random direction, so the gain is lost and starts again. Averaged over all electrons the gain is always $eE\tau/m$, so the drift speed and the current stay steady.
```

**In one breath:** The drift is a slow crawl on top of a fast random dance; the current is large because $n$ is huge, and it starts at once because the field, not the electron, runs along the wire.

## Ohm's law, resistance and resistivity

*NCERT 3.4, 3.5 · Figure 3.2 · Exercise Q3.4 · Points to Ponder 2*

Start with the shape of the wire. Join two equal slabs end to end: the same current needs twice the voltage, so the [[resistance]] doubles. Cut one slab in half lengthwise: at the same voltage each half carries half the current, so its resistance is double. Hence $R\propto l$ and $R\propto\dfrac1A$.

```ng-figure
id: ch03-slabs
title: Why R = ρl/A
svg:
<svg viewBox="0 0 340 182" role="img" aria-label="A slab of metal, two slabs end to end, and half a slab, with their resistances" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M16,24h80v30h-80Z" class="uf" fill-opacity="0.15"/><path d="M16,24l12,-12h80l-12,12M96,54l12,-12v-30"/><path d="M16,84h80v30h-80Z" class="uf" fill-opacity="0.15"/><path d="M16,84l12,-12h80l-12,12M96,114l12,-12v-30"/><path d="M96,84h80v30h-80Z" class="uf" fill-opacity="0.15"/><path d="M96,84l12,-12h80l-12,12M176,114l12,-12v-30"/><path d="M16,154h80v15h-80Z" class="uf" fill-opacity="0.15"/><path d="M16,154l12,-12h80l-12,12M96,169l12,-12v-15"/><path d="M4,39L14,39"/><path d="M14,39L7.9,42.5L7.9,35.5Z" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="214" y="34" text-anchor="start">length l, area A</text><text x="214" y="51" text-anchor="start" font-weight="700">resistance R</text><text x="214" y="94" text-anchor="start">length 2l, area A</text><text x="214" y="111" text-anchor="start" font-weight="700">resistance 2R</text><text x="214" y="154" text-anchor="start">length l, area A/2</text><text x="214" y="171" text-anchor="start" font-weight="700">resistance 2R</text></g></svg>
caption: Twice the length or half the area: either way the resistance doubles.
part: 58, 39 | One slab | Voltage V drives current I: R = V/I.
part: 96, 99 | Two slabs in a row | Same current, voltages add: 2V/I = 2R.
part: 58, 162 | Half a slab | Same voltage, half the current: 2R.
```

The constant left over belongs to the material. The drift picture shows where it comes from.

Combine the two results above: $I=neAv_d=neA\dfrac{eE\tau}{m}$. Along a wire of length $l$ the field is *V/l*, so

$I=\dfrac{ne^2\tau A}{ml}V$, which is **[[Ohm's law|ohms-law]]**: $V=IR$, with $R=\dfrac{m}{ne^2\tau}\dfrac{l}{A}$.

So Ohm's law follows from the drift picture, and the resistance splits into a part set by the material and a part set by the shape.

:::formula Resistance and resistivity
$V=IR$;   $R=\rho\dfrac{l}{A}$;   $\rho=\dfrac{m}{ne^2\tau}$ (Ω m);   conductivity $\sigma=\dfrac1\rho$

Vector form: $\vec j=\sigma\vec E$, where the [[current density|current-density]] $j=I/A$ (A m⁻²)
:::

[[Resistivity|resistivity]] depends only on the material (through $n$ and $\tau$) and its temperature, not on the length or thickness of the sample.

:::tip Stretching a wire
If a wire is stretched to $n$ times its length, its volume stays the same, so $A$ drops to $A/n$ and $R$ becomes $n^2R$. Resistivity does not change at all.
:::

```ng-mnemonic
id: virat
title: Ohm's law
trick: **"V = IR — think VIRat"**
meaning: $V=IR$, with $R=\rho\dfrac lA$ and $\rho=\dfrac{m}{ne^2\tau}$.
prompt: Write Ohm's law and the expression for resistivity from the drift model.
```

```ng-derive
id: derive-resistivity
title: Derive ρ = m/ne²τ from drift velocity
prompt: Starting from the drift velocity of free electrons, show that the resistivity of a conductor is $\rho=\dfrac{m}{ne^2\tau}$.
time: 5
check: $a=\dfrac{eE}{m}$, so $v_d=\dfrac{eE\tau}{m}$ | 1
check: $I=neAv_d=\dfrac{ne^2A\tau}{m}E$ with $E=V/l$ | 0.5
check: $R=\dfrac{V}{I}=\dfrac{m}{ne^2\tau}\dfrac{l}{A}$ | 0.5
check: Compare with $R=\rho l/A$: $\rho=\dfrac{m}{ne^2\tau}$ | 0.5
check: Metals: $\tau$ falls as $T$ rises, so $\rho$ rises | 0.5
```

<aside class="side-note"><b>Side note:</b> In an electric shock, skin is the body's main resistor. As rough figures, dry skin can give about 100 kΩ hand to hand and wet skin about 1 kΩ. At 230 V, Ohm's law turns that into about 2 mA (a tingle) or about 230 mA, and a few tens of milliamperes across the chest can upset the heart's rhythm. That is why wet hands and switches never mix.</aside>

```ng-numerical
id: stretched-wire
title: Stretch a wire, find its new resistance
question: A wire of resistance {{R}} Ω is drawn out to {{n}} times its length (its volume stays the same). Find its new resistance.
var: R | 2 | 10 | 1
var: n | 2 | 4 | 1
answer: n^2*R
unit: Ω
dp: 0
tol: 1
step: Volume fixed: $l\to nl$ and $A\to A/n$
step: $R'=\rho\dfrac{nl}{A/n}=n^2R={{n}}^2\times{{R}}=$ **{{n^2*R:0}} Ω**
```

**In one breath:** Ohm's law $V=IR$ comes out of the drift model with $R=\rho l/A$ and $\rho=m/ne^2\tau$; resistivity belongs to the material and its temperature, not to the shape.

## Where Ohm's law fails

*NCERT 3.6, 3.7 · Figures 3.5–3.7 · Points to Ponder 2, 3*

$V=IR$ is only the definition of resistance: divide $V$ by $I$ for any device and you have its $R$. **Ohm's law says more:** that $R$ stays the same whatever $V$ is, so the graph is a straight line through the origin. Many useful devices break it, in three ways.

```ng-figure
id: ch03-limits
title: Three ways to break Ohm's law
svg:
<svg viewBox="0 0 342 160" role="img" aria-label="Current against voltage for a lamp filament, a diode and gallium arsenide" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M14,115L104,115"/><path d="M104,115L98.8,118L98.8,112Z" fill="currentColor" stroke="none"/><path d="M14,115L14,18"/><path d="M14,18L17,23.2L11,23.2Z" fill="currentColor" stroke="none"/><path d="M14,115L78,28" stroke-dasharray="4 3"/><path d="M14,115L18,109.8L22,104.9L26,100.4L30,96.2L34,92.2L38,88.6L42,85.2L46,82.1L50,79.2L54,76.5L58,74L62,71.6L66,69.5L70,67.5L74,65.6L78,63.8L82,62.2L86,60.7L90,59.3L94,58" class="u" stroke-width="2"/><path d="M122,85L218,85"/><path d="M218,85L212.8,88L212.8,82Z" fill="currentColor" stroke="none"/><path d="M160,125L160,18"/><path d="M160,18L163,23.2L157,23.2Z" fill="currentColor" stroke="none"/><path d="M160,85L163,84.8L166,84.5L169,84L172,83.4L175,82.6L178,81.5L181,80L184,77.9L187,75L190,71L193,65.6L196,58.2L199,48L202,34L205,14.9" class="u" stroke-width="2"/><path d="M160,85L156,88L126,89" class="u" stroke-width="2"/><path d="M238,115L332,115"/><path d="M332,115L326.8,118L326.8,112Z" fill="currentColor" stroke="none"/><path d="M238,115L238,18"/><path d="M238,18L241,23.2L235,23.2Z" fill="currentColor" stroke="none"/><path d="M238,115L241,95.5L244,80.9L247,70.2L250,62.6L253,57.4L256,54.2L259,52.4L262,51.8L265,52L268,52.7L271,53.9L274,55.3L277,56.8L280,58.3L283,59.7L286,61L289,62.2L292,63.1L295,63.8L298,64.3L301,64.5L304,64.5L307,64.2L310,63.7L313,62.9L316,61.8L319,60.5L322,59L325,57.2" class="u" stroke-width="2"/><path d="M238,60L326,60" stroke="#E0B400" stroke-width="1.6" stroke-dasharray="4 3"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="98" y="130" font-style="italic">V</text><text x="24" y="24" font-style="italic">I</text><text x="214" y="99" font-style="italic">V</text><text x="150" y="24" font-style="italic">I</text><text x="328" y="130" font-style="italic">V</text><text x="248" y="24" font-style="italic">I</text><text x="56" y="152">filament</text><text x="170" y="152">diode</text><text x="285" y="152">GaAs</text></g></svg>
caption: Current I against voltage V. The dashed gold line meets the GaAs curve three times: one current, three voltages. (The diode is not to scale.)
part: 52, 88 | Filament | It heats up, R grows, and the curve bends below the straight line.
part: 192, 72 | Diode, forward | A large current one way; almost none when V is reversed.
part: 308, 84 | Gallium arsenide | For a while a larger V gives a smaller I.
```

- **Not a straight line:** a bulb filament, whose resistance grows as it heats.
- **Direction matters:** a [[diode]] conducts one way and hardly at all the other way.
- **Not unique:** in gallium arsenide (GaAs) one current can go with more than one voltage.

Even a good metal departs from Ohm's law if the field is strong enough.

[[Conductors|conductor]], [[semiconductors|semiconductor]] and [[insulators|insulator]] are told apart by resistivity. Metals lie between $10^{-8}$ and $10^{-6}$ Ω m. Insulators such as rubber and ceramic are at least $10^{18}$ times higher. Semiconductors sit between, and theirs can be lowered on purpose with a trace of impurity, which is how electronic parts are made.

```ng-fill
id: which-limit
title: Which rule does it break?
cols: Rule broken | What you measure
row: [[not a straight line]] | 2 V gives 1 A; 4 V gives 1.6 A
row: [[direction matters]] | 0.7 V gives 20 mA; −0.7 V gives almost nothing
row: [[not unique]] | 3 mA flows at 1 V and again at 4 V
row: [[none: law obeyed]] | 2 V gives 1 A; −4 V gives −2 A
```

**In one breath:** $R=V/I$ can be found for anything; Ohm's law holds only when that $R$ does not depend on the size or direction of $V$.

## How resistivity changes with temperature

*NCERT 3.8 · Figures 3.8–3.10 · Exercise Q3.5*

For most metals resistivity rises steadily with temperature over a wide range.

:::formula Temperature dependence
$\rho_T=\rho_0\left[1+\alpha(T-T_0)\right]$, $\alpha$ = temperature coefficient of resistivity (K⁻¹)
:::

This straight line is an approximation for a limited range about $T_0$. Far below 0 °C the curve of a metal like copper flattens and stops at a small value instead of reaching zero.

```ng-figure
id: ch03-rho-t
title: Resistivity against temperature
svg:
<svg viewBox="0 0 400 135" role="img" aria-label="Resistivity against temperature for a metal and a semiconductor" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M30,120L190,120"/><path d="M190,120L185.4,122L185.4,118Z" fill="currentColor" stroke="none"/><path d="M30,120L30,20"/><path d="M30,20L32,24.6L28,24.6Z" fill="currentColor" stroke="none"/><path class="u" d="M30,102L36,99.7L42.1,97.3L48.1,94.9L54.2,92.4L60.2,89.9L66.2,87.3L72.3,84.7L78.3,82L84.4,79.3L90.4,76.5L96.5,73.6L102.5,70.8L108.5,67.8L114.6,64.8L120.6,61.8L126.7,58.7L132.7,55.5L138.8,52.3L144.8,49.1L150.8,45.8L156.9,42.4L162.9,39L169,35.5L175,32" stroke-width="2"/><path d="M225,120L385,120"/><path d="M385,120L380.4,122L380.4,118Z" fill="currentColor" stroke="none"/><path d="M225,120L225,20"/><path d="M225,20L227,24.6L223,24.6Z" fill="currentColor" stroke="none"/><path class="u" d="M225,27L231,40L237.1,51.1L243.1,60.4L249.2,68.4L255.2,75.1L261.2,80.7L267.3,85.5L273.3,89.6L279.4,93L285.4,95.9L291.5,98.4L297.5,100.5L303.5,102.3L309.6,103.8L315.6,105L321.7,106.1L327.7,107L333.8,107.8L339.8,108.4L345.8,109L351.9,109.4L357.9,109.8L364,110.2L370,110.4" stroke-width="2"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="190" y="133" text-anchor="end" font-style="italic">T</text><text x="26" y="24" text-anchor="end" font-style="italic">ρ</text><text x="100" y="45" text-anchor="start" font-size="14">metal</text><text x="385" y="133" text-anchor="end" font-style="italic">T</text><text x="221" y="24" text-anchor="end" font-style="italic">ρ</text><text x="285" y="80" text-anchor="start" font-size="14">semiconductor</text></g></svg>
caption: Metal: ρ rises with T (shorter relaxation time) and stays non-zero near 0 K. Semiconductor: ρ falls steeply because the number of carriers rises.
part: 102, 71 | Metal | ρ rises with T because the relaxation time falls.
part: 254, 74 | Semiconductor | ρ falls steeply because the number of carriers rises.
```

The reason is in $\rho=m/ne^2\tau$. In a metal $n$ hardly changes with temperature, but the ions vibrate more strongly, collisions become more frequent and $\tau$ falls, so $\rho$ rises. In a semiconductor $\tau$ also falls, but far more carriers are freed as temperature rises, so $n$ increases sharply and $\rho$ falls: semiconductors have a negative [[temperature coefficient|temperature-coefficient-of-resistivity]]. A [[thermistor]], a tiny bead of semiconductor whose resistance falls sharply as it warms, is the sensor inside most digital clinical thermometers.

[[Alloys|alloy]] such as nichrome, manganin and constantan have very small $\alpha$, so their resistance barely changes with temperature. That makes manganin and constantan good for standard resistors. Nichrome is used for heater elements because of its high resistivity and its high melting point.

```ng-graph
id: rho-temperature
title: Resistivity of a metal against temperature
x: T (°C) | 0 | 500
y: ρ (×10⁻⁸ Ω m) | 0 | 6
curve: ρ = ρ₀[1 + α(T − 0)] | r0*(1 + a*0.001*x)
slider: r0 | $\rho_0$ at 0 °C (×10⁻⁸ Ω m) | 1 | 3 | 0.1 | 1.7
slider: a | $\alpha$ (×10⁻³ K⁻¹) | 0.1 | 6 | 0.1 | 4.3
preset: Copper | r0=1.7, a=4.3
preset: Nichrome-like | r0=3, a=0.4
note: A small α (nichrome, manganin) gives an almost flat line: resistance hardly changes with temperature.
```

```ng-numerical
id: copper-coil-hot
title: A copper coil warms up
question: A copper coil has a resistance of {{R}} Ω at 0 °C. Find its resistance at {{T}} °C. ($\alpha=4.3\times10^{-3}$ K⁻¹)
var: R | 10 | 50 | 5
var: T | 50 | 200 | 25
answer: R*(1+0.0043*T)
unit: Ω
dp: 2
tol: 2
step: $R_T=R_0\left[1+\alpha(T-T_0)\right]$
step: $R_T={{R}}\times\left[1+4.3\times10^{-3}\times{{T}}\right]$
step: $R_T=$ **{{R*(1+0.0043*T):2}} Ω**
```

**In one breath:** Metals: $\tau$ falls with temperature, so $\rho$ rises. Semiconductors: $n$ rises much faster, so $\rho$ falls. Low-$\alpha$ alloys make stable standard resistors.

## Why a heater settles at one temperature

*NCERT 3.8 · Examples 3.3, 3.4 · Exercise Q3.3, Q3.6*

Switch on a room heater. The current is largest in the first instant and then falls a little, before it settles. Follow the reasons in order, because this is a favourite "explain in words" question.

1. The cold coil has its lowest resistance, so the first current is the largest.
2. The current heats the coil. Its resistance rises, so the current falls slightly.
3. A hotter coil also loses heat to the room faster.
4. When **heat lost each second equals heat made each second**, the temperature stops rising. Resistance and current are then steady.

```ng-graph
id: heater-settles
title: Where the two curves cross, the heater settles
x: coil temperature (°C) | 25 | 1200
y: power (W) | 0 | 1500
curve: heat made each second | V^2/(50*(1+0.00017*(x-25)))
curve: heat lost each second | min(1500, c*(((x+273)/1000)^4-0.0079))
slider: V | voltage (V) | 110 | 250 | 5 | 230
slider: c | how fast it cools | 200 | 1000 | 4 | 476
preset: Still air | V=230, c=476
preset: Fan blowing | V=230, c=900
preset: Low voltage | V=160, c=476
note: A model of a nichrome coil, 50 Ω when cold. Left of the crossing it warms, right of it it cools. Blow air over it and it settles at a lower temperature.
```

The change in current tells you the temperature, with no thermometer.

:::skeleton Worked example: how hot is the coil?
*A nichrome heater on 230 V takes 4.6 A at first (coil at 25 °C) and 4.0 A when steady. $\alpha=1.7\times10^{-4}$ °C⁻¹. Find its steady temperature.*

$R_1=\dfrac{230}{4.6}=50\ \Omega$, $R_2=\dfrac{230}{4.0}=57.5\ \Omega$ [1]

$R_2=R_1[1+\alpha(T_2-T_1)]$ [½]

$T_2-T_1=\dfrac{57.5-50}{50\times1.7\times10^{-4}}=882$ °C [1]

$T_2=$ **907 °C** [½]
:::

The same idea turned round makes a thermometer. In a **platinum resistance thermometer**, measure $R$ in melting ice ($R_0$), in steam ($R_{100}$) and in the hot place ($R_t$):

:::formula Platinum resistance thermometer
$t=\dfrac{R_t-R_0}{R_{100}-R_0}\times100$ °C
:::

With $R_0=100.0$ Ω and $R_{100}=138.5$ Ω, a reading of 151.6 Ω means

$t=\dfrac{51.6}{38.5}\times100=134$ °C.

That is the temperature inside a hospital steam steriliser.

```ng-numerical
id: heater-temperature
title: Read the temperature from two currents
question: A nichrome heater on a fixed voltage takes {{a}} A at first, when the coil is at 27 °C, and {{b}} A when steady. Find its steady temperature. ($\alpha=1.7\times10^{-4}$ °C⁻¹)
var: a | 4.4 | 4.6 | 0.1
var: b | 3.9 | 4.1 | 0.1
answer: 27+(a/b-1)/0.00017
unit: °C
dp: 0
tol: 2
step: Same voltage, so $\dfrac{R_2}{R_1}=\dfrac{I_1}{I_2}=\dfrac{ {{a}} }{ {{b}} }={{a/b:4}}$
step: $\dfrac{R_2}{R_1}=1+\alpha(T_2-T_1)$, so $T_2-T_1=\dfrac{ {{a/b-1:4}} }{1.7\times10^{-4}}$
step: $T_2=$ **{{27+(a/b-1)/0.00017:0}} °C**
```

**In one breath:** A heater warms until heat lost each second equals heat made each second; its resistance then tells you its temperature, which is also how a platinum thermometer works.

## Power and resistors in combination

*NCERT 3.9 · Figure 3.11*

When charge $q$ falls through potential difference $V$ it gives up energy $qV$. Free charges in empty space would turn all of it into speed. In a wire they keep only their steady drift, so at every collision the extra energy is handed to the ions, which shake harder: the wire warms up. This is **[[Joule heating|joule-heating]]**, and in a time $t$ it is $VIt$. The energy comes from the cell, out of its chemicals.

:::formula Electrical power
$P=VI=I^2R=\dfrac{V^2}{R}$; heat in time $t$: $H=I^2Rt$
:::

Resistors combine the opposite way to capacitors:

:::formula Resistors in series and parallel
Series: $R=R_1+R_2+\dots$ (same current)

Parallel: $\dfrac1R=\dfrac1{R_1}+\dfrac1{R_2}+\dots$ (same voltage)
:::

A bulb's rating gives its resistance, *R = V²/P*, so at the same rated voltage the **lower-watt bulb has the higher resistance**. That decides everything when bulbs share a circuit. In parallel both get the full voltage and each gives its rated power. In series they share one current, so $P=I^2R$ favours the larger resistance.

```ng-figure
id: ch03-bulbs
title: A 25 W and a 100 W bulb on 220 V
svg:
<svg viewBox="0 0 340 232" role="img" aria-label="A 25 watt and a 100 watt bulb in series and in parallel" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20,40L67,40"/><circle cx="80" cy="40" r="13" fill="#E0B400" fill-opacity="0.4" stroke="currentColor"/><path d="M70.8,30.8l18.4,18.4M89.2,30.8l-18.4,18.4"/><path d="M95.7,46.5L99.7,48.2" stroke="#E0B400" stroke-width="2"/><path d="M86.5,55.7L88.2,59.7" stroke="#E0B400" stroke-width="2"/><path d="M73.5,55.7L71.8,59.7" stroke="#E0B400" stroke-width="2"/><path d="M64.3,46.5L60.3,48.2" stroke="#E0B400" stroke-width="2"/><path d="M64.3,33.5L60.3,31.8" stroke="#E0B400" stroke-width="2"/><path d="M73.5,24.3L71.8,20.3" stroke="#E0B400" stroke-width="2"/><path d="M86.5,24.3L88.2,20.3" stroke="#E0B400" stroke-width="2"/><path d="M95.7,33.5L99.7,31.8" stroke="#E0B400" stroke-width="2"/><path d="M93,40L157,40"/><circle cx="170" cy="40" r="13" fill="#E0B400" fill-opacity="0.2" stroke="currentColor"/><path d="M160.8,30.8l18.4,18.4M179.2,30.8l-18.4,18.4"/><path d="M183,40L230,40"/><path d="M230,40L230,98L142,98"/><path d="M20,40L20,98L108,98"/><circle cx="111" cy="98" r="3"/><circle cx="139" cy="98" r="3"/><path d="M20,155L170,155"/><path d="M80,155L80,177"/><circle cx="80" cy="190" r="13" fill="#E0B400" fill-opacity="0.5" stroke="currentColor"/><path d="M70.8,180.8l18.4,18.4M89.2,180.8l-18.4,18.4"/><path d="M95.7,196.5L100.9,198.7" stroke="#E0B400" stroke-width="2"/><path d="M86.5,205.7L88.7,210.9" stroke="#E0B400" stroke-width="2"/><path d="M73.5,205.7L71.3,210.9" stroke="#E0B400" stroke-width="2"/><path d="M64.3,196.5L59.1,198.7" stroke="#E0B400" stroke-width="2"/><path d="M64.3,183.5L59.1,181.3" stroke="#E0B400" stroke-width="2"/><path d="M73.5,174.3L71.3,169.1" stroke="#E0B400" stroke-width="2"/><path d="M86.5,174.3L88.7,169.1" stroke="#E0B400" stroke-width="2"/><path d="M95.7,183.5L100.9,181.3" stroke="#E0B400" stroke-width="2"/><path d="M80,203L80,225"/><path d="M170,155L170,177"/><circle cx="170" cy="190" r="13" fill="#E0B400" fill-opacity="1" stroke="currentColor"/><path d="M160.8,180.8l18.4,18.4M179.2,180.8l-18.4,18.4"/><path d="M185.7,196.5L197.7,201.5" stroke="#E0B400" stroke-width="2"/><path d="M176.5,205.7L181.5,217.7" stroke="#E0B400" stroke-width="2"/><path d="M163.5,205.7L158.5,217.7" stroke="#E0B400" stroke-width="2"/><path d="M154.3,196.5L142.3,201.5" stroke="#E0B400" stroke-width="2"/><path d="M154.3,183.5L142.3,178.5" stroke="#E0B400" stroke-width="2"/><path d="M163.5,174.3L158.5,162.3" stroke="#E0B400" stroke-width="2"/><path d="M176.5,174.3L181.5,162.3" stroke="#E0B400" stroke-width="2"/><path d="M185.7,183.5L197.7,178.5" stroke="#E0B400" stroke-width="2"/><path d="M170,203L170,225"/><path d="M20,225L170,225"/><path d="M20,155L20,175"/><path d="M20,205L20,225"/><circle cx="20" cy="178" r="3"/><circle cx="20" cy="202" r="3"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="80" y="82" font-weight="700">16 W</text><text x="170" y="82" font-weight="700">4 W</text><text x="125" y="117" font-size="12">220 V</text><text x="244" y="45" text-anchor="start">in series:</text><text x="244" y="62" text-anchor="start">20 W in all</text><text x="108" y="220" text-anchor="start" font-weight="700">25 W</text><text x="205" y="220" text-anchor="start" font-weight="700">100 W</text><text x="28" y="194" text-anchor="start" font-size="11">220 V</text><text x="244" y="180" text-anchor="start">in parallel:</text><text x="244" y="197" text-anchor="start">125 W in all</text></g></svg>
caption: Left bulb 25 W, 220 V (1936 Ω); right bulb 100 W, 220 V (484 Ω). In series the 25 W bulb is the brighter one.
part: 80, 40 | 25 W bulb in series | Larger R, same current: more of the power.
part: 170, 40 | 100 W bulb in series | Only 4 W: it hardly glows.
part: 80, 190 | 25 W bulb in parallel | Full 220 V, so its rated 25 W.
part: 170, 190 | 100 W bulb in parallel | Full 220 V, so its rated 100 W.
```

For bulbs of the same rated voltage, the total in parallel is $P_1+P_2$ and in series $\dfrac{P_1P_2}{P_1+P_2}$, here $\dfrac{25\times100}{125}=20$ W (taking the resistances as constant).

The same $I^2R$ explains high-voltage lines. To deliver [[power]] $P$ at voltage $V$ through a cable of resistance $R_c$, the current is $P/V$, so

:::formula Power lost in a cable
$P_c=I^2R_c=\dfrac{P^2R_c}{V^2}$
:::

Send 22 kW through a 0.5 Ω cable. At 220 V the current is 100 A and 5 kW is lost. At 11 kV it is 2 A and only 2 W is lost: 50 times the voltage, 2500 times less waste. A [[transformer]] then brings the voltage down for safe use.

```ng-fill
id: series-parallel-resistors
title: Series vs parallel resistors
cols: Feature | Series | Parallel
row: What is common | [[current]] | [[voltage]]
row: Equivalent resistance | $R_1+R_2+\dots$ | [[$\frac1R=\frac1{R_1}+\frac1{R_2}+\dots$]]
row: Equivalent compared with each | [[larger than the largest]] | smaller than the smallest
```

```ng-numerical
id: bulbs-in-series
title: Two bulbs in series
question: Bulbs rated {{a}} W and {{b}} W, both for 220 V, are joined in series across 220 V. Taking their resistances as constant, find the total power.
var: a | 20 | 60 | 10
var: b | 80 | 200 | 20
answer: a*b/(a+b)
unit: W
dp: 1
tol: 2
step: $R=\dfrac{V^2}{P}$ for each, and in series $R_1+R_2=V^2\left(\dfrac1{P_1}+\dfrac1{P_2}\right)$
step: Total $P=\dfrac{V^2}{R_1+R_2}=\dfrac{P_1P_2}{P_1+P_2}=\dfrac{ {{a}}\times{{b}} }{ {{a+b}} }=$ **{{a*b/(a+b):1}} W**
step: The {{a}} W bulb has the larger resistance, so it is the brighter one
```

**In one breath:** Power is *VI*, which is also *I²R* or *V²/R*; series resistors add, parallel resistors add as reciprocals.

## EMF, internal resistance and cells

*NCERT 3.10 · Figure 3.12 · Exercise Q3.1, Q3.2, Q3.8*

A cell keeps a current going by pushing charge "uphill" inside itself, from its negative to its positive terminal, using chemical energy. The **[[emf]]** $\varepsilon$ is the potential difference between its terminals when no current flows (open circuit). But a real cell's electrolyte has resistance too, its **[[internal resistance|internal-resistance]]** $r$.

```ng-figure
id: ch03-cell
title: Cell with internal resistance
svg:
<svg viewBox="0 0 300 118" role="img" aria-label="Cell of emf epsilon and internal resistance r driving current through R" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M48,12L172,12L172,50L48,50Z" stroke-dasharray="4 3"/><g transform="translate(82.5,30) rotate(0)"><path d="M-22.5,0L-3,0"/><path d="M-3,-5L-3,5" stroke-width="2.6"/><path d="M3,-11L3,11"/><path d="M3,0L22.5,0"/></g><g transform="translate(132.5,30) rotate(0)"><path d="M-27.5,0L-13,0"/><path d="M-13,0L-10.8,-5L-6.5,5L-2.2,-5L2.2,5L6.5,-5L10.8,5L13,0"/><path d="M13,0L27.5,0"/></g><path d="M160,30L250,30"/><path d="M250,30L250,105"/><g transform="translate(155,105) rotate(180)"><path d="M-95,0L-13,0"/><path d="M-13,0L-10.8,-5L-6.5,5L-2.2,-5L2.2,5L6.5,-5L10.8,5L13,0"/><path d="M13,0L95,0"/></g><path d="M60,105L60,30"/><path d="M250,60L250,75" stroke="#E0B400" stroke-width="2"/><path d="M250,75L247.6,69.5L252.4,69.5Z" fill="#E0B400" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="110" y="64" font-size="11">cell (ε, r)</text><text x="82" y="20" font-style="italic">ε</text><text x="132" y="22" font-style="italic">r</text><text x="155" y="98" font-style="italic">R</text><text x="258" y="72" text-anchor="start" font-style="italic">I</text></g></svg>
caption: Inside the cell some voltage, Ir, is used up by the internal resistance, so the terminal voltage is V = ε − Ir.
part: 82, 30 | emf ε | Open-circuit voltage of the cell.
part: 132, 30 | Internal resistance r | Uses up a voltage Ir inside the cell.
part: 155, 105 | External resistor R | I = ε/(R + r).
part: 250, 68 | Current I | Terminal voltage V = ε − Ir.
```

With an external resistor $R$, the total resistance is $R+r$. Part of the emf is used up driving current through $r$, so the voltage at the terminals is less than $\varepsilon$.

:::formula Terminal voltage
$I=\dfrac{\varepsilon}{R+r}$;   discharging: $V=\varepsilon-Ir$;   charging: $V=\varepsilon+Ir$

$r=R\left(\dfrac{\varepsilon}{V}-1\right)$
:::

Walk once round the circuit with a 6 V cell of internal resistance 1 Ω and a 5 Ω resistor, and write down the potential as you go. The current is 1 A.

```ng-figure
id: ch03-profile
title: The potential, all the way round
svg:
<svg viewBox="0 0 340 192" role="img" aria-label="Potential round a circuit with a 6 volt cell of internal resistance 1 ohm and a 5 ohm resistor" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M34,155L325,155"/><path d="M325,155L318.9,158.5L318.9,151.5Z" fill="currentColor" stroke="none"/><path d="M34,155L34,14"/><path d="M34,14L37.5,20.1L30.5,20.1Z" fill="currentColor" stroke="none"/><path d="M62,155L70,115L150,135L158,55L200,55L290,155" class="u" stroke-width="2.4"/><path d="M34,35L310,35" stroke="#E0B400" stroke-width="1.6" stroke-dasharray="5 3"/><path d="M158,55L158,35" stroke-dasharray="2 3"/><path d="M62,155L62,166"/><path d="M158,155L158,166"/><path d="M200,155L200,166"/><path d="M290,155L290,166"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="28" y="39" text-anchor="end">6</text><text x="28" y="59" text-anchor="end">5</text><text x="28" y="159" text-anchor="end">0</text><text x="44" y="14" text-anchor="start">potential (V)</text><text x="110" y="182">inside the cell</text><text x="245" y="182">through R</text><text x="62" y="180">−</text><text x="166" y="181" text-anchor="start">+</text></g></svg>
caption: The cell lifts the charge in two steps, one at each electrode. Between them 1 V is lost in the electrolyte. The 5 V left over is spent in R, and you are back at zero.
part: 66, 135 | Step at the − plate | The chemistry lifts the potential here.
part: 110, 125 | Drop inside the cell | Ir = 1 V, lost in the electrolyte.
part: 154, 92 | Step at the + plate | The two steps together are the emf, 6 V.
part: 245, 105 | Drop across R | IR = 5 V, the terminal voltage.
```

The largest current a cell can give is $\varepsilon/r$, when its terminals are shorted. A car battery has a very small $r$, so it can deliver the large current a starter motor needs.

:::skeleton Worked example: emf from two readings
*A battery reads 11.6 V while giving 2.0 A and 10.4 V while giving 8.0 A. Find $\varepsilon$ and $r$.*

$11.6=\varepsilon-2r$ and $10.4=\varepsilon-8r$ [1]

Subtract: $1.2=6r$, so $r=$ **0.20 Ω** [½]

$\varepsilon=11.6+2\times0.20=$ **12.0 V** [½]
:::

On a graph of $V$ against $I$, those are the two things to read: the intercept on the $V$-axis is $\varepsilon$ and the slope is $-r$.

**Charging a battery** means pushing current into its + terminal, so now *V = ε + Ir*. A 12 V battery with $r=0.4$ Ω on a 60 V dc supply through an 11.6 Ω resistor takes $\dfrac{60-12}{12}=4$ A, and its terminals show 13.6 V. Without the series resistor the current would be $48/0.4=120$ A, enough to wreck the battery. That is what the resistor is for.

:::tip emf is not a force
Despite the name, emf is a potential difference (in volts), not a force. And the terminal voltage equals the emf only when no current is drawn.
:::

```ng-graph
id: terminal-voltage
title: Terminal voltage falls as you draw more current
x: I (A) | 0 | 5
y: V (volts) | 0 | 12
curve: V = ε − Ir | E0 - r*x
slider: E0 | $\varepsilon$ (V) | 1 | 12 | 0.5 | 6
slider: r | $r$ (Ω) | 0.1 | 3 | 0.1 | 1
note: The line cuts the V-axis at $\varepsilon$ (no current) and its slope is $-r$.
```

```ng-graph
id: power-in-load
title: Power delivered to a load resistor
x: R (Ω) | 0 | 10
y: P (W) | 0 | 40
curve: P = ε²R/(R + r)² | E0^2*x/(x + r)^2
slider: E0 | $\varepsilon$ (V) | 2 | 12 | 1 | 6
slider: r | $r$ (Ω) | 0.5 | 4 | 0.5 | 1
note: The power peaks when $R=r$; that is why matching the load to the source matters.
```

```ng-compare
id: emf-vs-terminal
title: emf vs terminal voltage
cols: emf (ε) | Terminal voltage (V)
row: Meaning | p.d. across the terminals when no current flows | p.d. across the terminals when current flows
row: Depends on the external circuit | no | yes: $V=\varepsilon-Ir$
row: Comparison | the larger (when discharging) | less than ε while discharging
```

```ng-video
id: watch-emf-internal
title: Cells, EMF, terminal voltage & internal resistance | Electric current | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=gwSbQBo55QI
channel: Khan Academy India - English
note: Then draw a cell with its $r$ and an outer $R$, and write $V=\varepsilon-Ir$ with one line on where the missing volts went.
```

```ng-numerical
id: charging-battery
title: Terminal voltage while charging
question: A 12 V battery of internal resistance 0.4 Ω is charged from a {{S}} V dc supply through a series resistor of {{R}} Ω. Find the terminal voltage of the battery during charging.
var: S | 40 | 90 | 10
var: R | 7.6 | 15.6 | 2
answer: 12+0.4*(S-12)/(R+0.4)
unit: V
dp: 2
tol: 1
step: The battery's emf opposes the supply: $I=\dfrac{ {{S}}-12 }{ {{R}}+0.4 }={{(S-12)/(R+0.4):2}}$ A
step: Charging: $V=\varepsilon+Ir=12+{{(S-12)/(R+0.4):2}}\times0.4=$ **{{12+0.4*(S-12)/(R+0.4):2}} V**
```

**In one breath:** A cell's emf is its open-circuit voltage; giving current it shows *Ir* less, and while being charged it shows *Ir* more.

## Cells in series and in parallel

*NCERT 3.11 · Figures 3.13, 3.14*

A group of cells can be replaced, on paper, by one cell. Write the voltage across the group in the form $V=\varepsilon_\text{eq}-Ir_\text{eq}$ and read off the two numbers.

**In series** the same current passes through both cells, so the voltages add:

$V=(\varepsilon_1+\varepsilon_2)-I(r_1+r_2)$.

If one cell is turned round, its emf is subtracted, but its resistance still adds.

**In parallel** both cells have the same voltage $V$, and their currents add.

```ng-figure
id: ch03-parallel
title: Two cells in parallel
svg:
<svg viewBox="0 0 330 155" role="img" aria-label="Two cells in parallel, positive to positive, driving a current through R" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M70,40L70,90"/><path d="M250,40L250,90"/><g transform="translate(110,40) rotate(0)"><path d="M-40,0L-3,0"/><path d="M-3,-5L-3,5" stroke-width="2.6"/><path d="M3,-11L3,11"/><path d="M3,0L40,0"/></g><g transform="translate(200,40) rotate(0)"><path d="M-50,0L-13,0L-10.8,-5L-6.5,5L-2.2,-5L2.2,5L6.5,-5L10.8,5L13,0L50,0"/></g><g transform="translate(110,90) rotate(0)"><path d="M-40,0L-3,0"/><path d="M-3,-5L-3,5" stroke-width="2.6"/><path d="M3,-11L3,11"/><path d="M3,0L40,0"/></g><g transform="translate(200,90) rotate(0)"><path d="M-50,0L-13,0L-10.8,-5L-6.5,5L-2.2,-5L2.2,5L6.5,-5L10.8,5L13,0L50,0"/></g><path d="M214,28L240,28" stroke="#E0B400" stroke-width="2"/><path d="M240,28L233.9,31.5L233.9,24.5Z" fill="#E0B400" stroke="none"/><path d="M214,78L240,78" stroke="#E0B400" stroke-width="2"/><path d="M240,78L233.9,81.5L233.9,74.5Z" fill="#E0B400" stroke="none"/><path d="M250,65L300,65L300,140L200,140"/><g transform="translate(160,140) rotate(0)"><path d="M-40,0L-13,0L-10.8,-5L-6.5,5L-2.2,-5L2.2,5L6.5,-5L10.8,5L13,0L40,0"/></g><path d="M120,140L25,140L25,65L70,65"/><path d="M300,85L300,112" stroke="#E0B400" stroke-width="2"/><path d="M300,112L296.5,105.9L303.5,105.9Z" fill="#E0B400" stroke="none"/><circle cx="70" cy="65" r="4" fill="currentColor" stroke="none"/><circle cx="250" cy="65" r="4" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="110" y="22" font-style="italic">ε₁</text><text x="200" y="22" font-style="italic">r₁</text><text x="110" y="72" font-style="italic">ε₂</text><text x="200" y="72" font-style="italic">r₂</text><text x="230" y="20" font-style="italic">I₁</text><text x="230" y="70" font-style="italic">I₂</text><text x="290" y="104" text-anchor="end" font-style="italic">I</text><text x="160" y="126" font-style="italic">R</text><text x="262" y="56" text-anchor="start">P</text><text x="58" y="56" text-anchor="end">N</text></g></svg>
caption: Both + terminals meet at P. Each cell has the same terminal voltage V, and I = I₁ + I₂.
part: 110, 40 | First cell | V = ε₁ − I₁r₁.
part: 110, 90 | Second cell | V = ε₂ − I₂r₂.
part: 250, 65 | Junction P | The currents add: I = I₁ + I₂.
part: 160, 140 | Outer resistor | V = IR.
```

```ng-derive
id: derive-parallel-cells
title: Derive the equivalent of two cells in parallel
prompt: Two cells ($\varepsilon_1$, $r_1$ and $\varepsilon_2$, $r_2$) are joined in parallel, positive to positive. Find the emf and internal resistance of the one cell that can replace them.
time: 6
check: Same $V$ across both: $I_1=\dfrac{\varepsilon_1-V}{r_1}$, $I_2=\dfrac{\varepsilon_2-V}{r_2}$ | 1
check: $I=I_1+I_2=\left(\dfrac{\varepsilon_1}{r_1}+\dfrac{\varepsilon_2}{r_2}\right)-V\left(\dfrac1{r_1}+\dfrac1{r_2}\right)$ | 0.5
check: Solve for $V$ and compare with $V=\varepsilon_\text{eq}-Ir_\text{eq}$ | 0.5
check: $\varepsilon_\text{eq}=\dfrac{\varepsilon_1r_2+\varepsilon_2r_1}{r_1+r_2}$ | 0.5
check: $r_\text{eq}=\dfrac{r_1r_2}{r_1+r_2}$ | 0.5
```

:::formula Combination of cells
Series: $\varepsilon_\text{eq}=\varepsilon_1+\varepsilon_2$, $r_\text{eq}=r_1+r_2$ (subtract an emf that is reversed)

Parallel: $\varepsilon_\text{eq}=\dfrac{\varepsilon_1r_2+\varepsilon_2r_1}{r_1+r_2}$, $\dfrac1{r_\text{eq}}=\dfrac1{r_1}+\dfrac1{r_2}$
:::

:::skeleton Worked example: cells in parallel
*Cells of 1.5 V (1 Ω) and 2.0 V (2 Ω) are joined in parallel, positive to positive. Find the equivalent emf and internal resistance.*

$\varepsilon_\text{eq}=\dfrac{\varepsilon_1r_2+\varepsilon_2r_1}{r_1+r_2}$, $r_\text{eq}=\dfrac{r_1r_2}{r_1+r_2}$ [1]

$\varepsilon_\text{eq}=\dfrac{1.5\times2+2\times1}{3}=$ **1.67 V** [½];   $r_\text{eq}=$ **0.67 Ω** [½]
:::

The equivalent emf in parallel lies **between** the two emfs. Equal cells in parallel give no extra voltage at all, only a smaller internal resistance. So: series for more voltage, parallel for more current.

<aside class="side-note"><b>Side note:</b> An electric eel uses both. Each of its electric cells gives only about 0.15 V. Thousands stand in series in a row, which builds up hundreds of volts, and many rows lie in parallel, which cuts the internal resistance so that a stunning current can flow.</aside>

```ng-video
id: watch-cells-parallel
title: Cells connected in parallel | Electric current | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=HWaNf1utfto
channel: Khan Academy India - English
note: Then close the video and write the derivation above from memory, starting from "same V across both cells".
```

```ng-numerical
id: cells-parallel
title: Two cells in parallel
question: Cells of emf {{E1}} V (internal resistance {{r1}} Ω) and {{E2}} V (internal resistance {{r2}} Ω) are joined in parallel, positive to positive. Find the emf of the equivalent cell.
var: E1 | 1 | 3 | 0.5
var: E2 | 1 | 3 | 0.5
var: r1 | 1 | 4 | 1
var: r2 | 1 | 4 | 1
answer: (E1*r2 + E2*r1)/(r1 + r2)
unit: V
dp: 2
step: $\varepsilon_\text{eq}=\dfrac{\varepsilon_1r_2+\varepsilon_2r_1}{r_1+r_2}=\dfrac{ {{E1}}\times{{r2}}+{{E2}}\times{{r1}} }{ {{r1}}+{{r2}} }$
step: $\varepsilon_\text{eq}=$ **{{(E1*r2 + E2*r1)/(r1 + r2):2}} V**, $r_\text{eq}={{r1*r2/(r1 + r2):2}}$ Ω
```

**In one breath:** In series, emfs and internal resistances add; in parallel, the emf is an average weighted by the other cell's resistance and $r_\text{eq}$ is smaller than either.

## Kirchhoff's rules

*NCERT 3.12 · Figures 3.15, 3.17 · Example 3.6 · Exercise Q3.7 · Points to Ponder 6*

Series and parallel formulas are not enough for circuits with several loops and several cells. [[Kirchhoff's rules|kirchhoffs-rules]] work for any circuit.

**Junction rule.** At any junction, the total current entering equals the total current leaving. Charge cannot pile up at a point in a steady current: this is conservation of charge. Bending the wires changes nothing.

**Loop rule.** Round any closed loop, the algebraic sum of the changes in potential is zero. A charge that goes round and comes back has the same potential energy it started with: this is [[conservation of energy|conservation-of-energy]].

Sign convention for the loop rule: going through a resistor in the direction of the current, the potential falls by $IR$ (write $-IR$); going through a cell from $-$ to $+$, it rises by $\varepsilon$ (write $+\varepsilon$).

```ng-figure
id: ch03-kirchhoff
title: Two-loop circuit for Kirchhoff
svg:
<svg viewBox="0 0 300 188" role="img" aria-label="Two-loop circuit with 12 volt and 6 volt cells" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M50,30L250,30"/><path d="M50,168L250,168"/><path d="M50,168L50,145"/><g transform="translate(50,130) rotate(-90)"><path d="M-15,0L-3,0"/><path d="M-3,-5L-3,5" stroke-width="2.6"/><path d="M3,-11L3,11"/><path d="M3,0L15,0"/></g><path d="M50,115L50,100"/><g transform="translate(50,77.5) rotate(-90)"><path d="M-22.5,0L-13,0"/><path d="M-13,0L-10.8,-5L-6.5,5L-2.2,-5L2.2,5L6.5,-5L10.8,5L13,0"/><path d="M13,0L22.5,0"/></g><path d="M50,55L50,30"/><g transform="translate(150,99) rotate(90)"><path d="M-69,0L-13,0"/><path d="M-13,0L-10.8,-5L-6.5,5L-2.2,-5L2.2,5L6.5,-5L10.8,5L13,0"/><path d="M13,0L69,0"/></g><path d="M250,30L250,50"/><g transform="translate(250,72.5) rotate(90)"><path d="M-22.5,0L-13,0"/><path d="M-13,0L-10.8,-5L-6.5,5L-2.2,-5L2.2,5L6.5,-5L10.8,5L13,0"/><path d="M13,0L22.5,0"/></g><path d="M250,95L250,115"/><g transform="translate(250,130) rotate(-90)"><path d="M-15,0L-3,0"/><path d="M-3,-5L-3,5" stroke-width="2.6"/><path d="M3,-11L3,11"/><path d="M3,0L15,0"/></g><path d="M250,145L250,168"/><path d="M68,120L68,98" stroke="#E0B400" stroke-width="2"/><path d="M68,98L70.4,103.5L65.6,103.5Z" fill="#E0B400" stroke="none"/><path d="M132,60L132,82" stroke="#E0B400" stroke-width="2"/><path d="M132,82L129.6,76.5L134.4,76.5Z" fill="#E0B400" stroke="none"/><path d="M232,120L232,98" stroke="#E0B400" stroke-width="2"/><path d="M232,98L234.4,103.5L229.6,103.5Z" fill="#E0B400" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="38" y="134" text-anchor="end">12 V</text><text x="38" y="81" text-anchor="end">2 Ω</text><text x="162" y="103" text-anchor="start">4 Ω</text><text x="262" y="76" text-anchor="start">2 Ω</text><text x="262" y="134" text-anchor="start">6 V</text><text x="150" y="22">A</text><text x="150" y="182">B</text><text x="74" y="112" text-anchor="start">I₁</text><text x="127" y="72" text-anchor="end">I₂</text><text x="227" y="112" text-anchor="end">I₃</text></g></svg>
caption: Both cells have their positive terminal (long plate) towards junction A. Current directions are guesses; a negative answer just means the real current is the other way.
part: 65, 138 | 12 V cell | Positive terminal towards junction A.
part: 150, 130 | 4 Ω middle branch | Carries I₂ = I₁ + I₃.
part: 235, 138 | 6 V cell | The answer shows it is being charged.
part: 178, 30 | Junction A | Currents in = currents out.
```

:::skeleton Worked example: a two-loop circuit
*Use the circuit in the figure (12 V with 2 Ω on the left, 4 Ω in the middle, 6 V with 2 Ω on the right). Find the current in each branch.*

Junction A: $I_2=I_1+I_3$ [½]

Left loop: $12-2I_1-4I_2=0$; right loop: $6-2I_3-4I_2=0$ [1]

Solving: **$I_1=2.4$ A, $I_2=1.8$ A, $I_3=-0.6$ A** [1]

$I_3$ is negative, so 0.6 A actually flows down through the 6 V cell: that cell is being charged [½]
:::

How many equations do you need? As many as there are unknown currents. Use the junction rule first, while you label the figure, so that three branches need only two letters. Then write one loop equation per letter, and see that each new loop contains a branch that no earlier loop had. A loop made by joining two old ones gives nothing new; use it as a check.

:::tip A negative current is not an error
Guess any direction for each current. If the answer comes out negative, the current simply flows the other way; don't go back and change your equations.
:::

```ng-steps
id: kirchhoff-method
title: Solving any circuit with Kirchhoff's rules
step: **Mark a current** in every branch with a guessed direction.
step: **Junction rule** at the junctions: currents in = currents out. This cuts down the unknowns.
step: **Loop rule** for each independent loop: along the current through a resistor write $-IR$; through a cell from − to + write $+\varepsilon$.
step: **Solve** the equations together.
step: **Read the signs**: a negative current just flows opposite to your guess. Never redraw and start again.
```

```ng-mnemonic
id: kirchhoff-hooks
title: What each Kirchhoff rule conserves
trick: **"Junction pe charge, loop pe energy"**
meaning: **Junction rule** = conservation of **charge**: no charge piles up at a point.
meaning: **Loop rule** = conservation of **energy**: back at the start, back to the same potential.
prompt: Which conservation law does each of Kirchhoff's rules express?
```

```ng-video
id: watch-kirchhoff-loop
title: Kirchhoff's voltage law (conceptual) | Electricity | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=lsqIyTAGJnA
channel: Khan Academy India - English
note: Then draw a single loop with two cells and two resistors, walk round it once and write the loop equation with every sign.
```

```ng-numerical
id: two-cells-one-loop
title: Loop rule with two opposing cells
question: Cells of emf {{E1}} V and {{E2}} V are joined in one loop, positive terminal facing positive terminal, with resistors of {{R1}} Ω and {{R2}} Ω (internal resistances included). Find the current.
var: E1 | 8 | 12 | 1
var: E2 | 2 | 6 | 1
var: R1 | 1 | 5 | 1
var: R2 | 1 | 5 | 1
answer: (E1-E2)/(R1+R2)
unit: A
dp: 2
tol: 2
step: Go round in the direction the larger cell drives: $+{{E1}}-{{E2}}-I({{R1}}+{{R2}})=0$
step: $I=\dfrac{ {{E1}}-{{E2}} }{ {{R1}}+{{R2}} }=$ **{{(E1-E2)/(R1+R2):2}} A**, out of the + terminal of the {{E1}} V cell
```

**In one breath:** Junction rule (charge conservation): currents in equal currents out. Loop rule (energy conservation): potential changes round a loop add to zero. Guess directions and let the signs decide.

## Using symmetry in a network

*NCERT 3.12 · Figure 3.16 · Example 3.5*

Twelve equal wires, each of resistance $R$, form the edges of a cube. A battery is joined across two opposite corners. No pair of wires is in series or in parallel, and Kirchhoff's rules would seem to need many letters. **Symmetry leaves only one.**

```ng-figure
id: ch03-cube
title: Current in a cube of wires
svg:
<svg viewBox="0 0 330 228" role="img" aria-label="Cube of twelve equal wires with the current entering at one corner and leaving at the opposite corner" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M70,200L190,200" class="u" stroke-width="3"/><path d="M144.4,200L136.6,204.5L136.6,195.5Z" class="uf" stroke="none"/><path d="M70,200L70,90" class="u" stroke-width="3"/><path d="M70,131.8L74.5,139.6L65.5,139.6Z" class="uf" stroke="none"/><path d="M70,200L140,148" class="u" stroke-width="3"/><path d="M113.4,167.8L109.8,176L104.5,168.8Z" class="uf" stroke="none"/><path d="M190,200L260,148" stroke-width="1.5"/><path d="M233.4,167.8L229.8,176L224.5,168.8Z" fill="currentColor" stroke="none"/><path d="M190,200L190,90" stroke-width="1.5"/><path d="M190,131.8L194.5,139.6L185.5,139.6Z" fill="currentColor" stroke="none"/><path d="M70,90L190,90" stroke-width="1.5"/><path d="M144.4,90L136.6,94.5L136.6,85.5Z" fill="currentColor" stroke="none"/><path d="M70,90L140,38" stroke-width="1.5"/><path d="M113.4,57.8L109.8,66L104.5,58.8Z" fill="currentColor" stroke="none"/><path d="M140,148L260,148" stroke-width="1.5"/><path d="M214.4,148L206.6,152.5L206.6,143.5Z" fill="currentColor" stroke="none"/><path d="M140,148L140,38" stroke-width="1.5"/><path d="M140,79.8L144.5,87.6L135.5,87.6Z" fill="currentColor" stroke="none"/><path d="M260,148L260,38" class="u" stroke-width="3"/><path d="M260,79.8L264.5,87.6L255.5,87.6Z" class="uf" stroke="none"/><path d="M190,90L260,38" class="u" stroke-width="3"/><path d="M233.4,57.8L229.8,66L224.5,58.8Z" class="uf" stroke="none"/><path d="M140,38L260,38" class="u" stroke-width="3"/><path d="M214.4,38L206.6,42.5L206.6,33.5Z" class="uf" stroke="none"/><path d="M28,200L62,200"/><path d="M62,200L55.9,203.5L55.9,196.5Z" fill="currentColor" stroke="none"/><path d="M268,38L304,38"/><path d="M304,38L297.9,41.5L297.9,34.5Z" fill="currentColor" stroke="none"/><circle cx="190" cy="200" r="6" fill="#E0B400" stroke="currentColor"/><circle cx="70" cy="90" r="6" fill="#E0B400" stroke="currentColor"/><circle cx="140" cy="148" r="6" fill="#E0B400" stroke="currentColor"/><circle cx="70" cy="200" r="4" fill="currentColor" stroke="none"/><circle cx="260" cy="148" r="4" fill="currentColor" stroke="none"/><circle cx="190" cy="90" r="4" fill="currentColor" stroke="none"/><circle cx="140" cy="38" r="4" fill="currentColor" stroke="none"/><circle cx="260" cy="38" r="4" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="26" y="192" font-style="italic">3I</text><text x="300" y="28" font-style="italic">3I</text><text x="66" y="219">A</text><text x="130" y="219" font-style="italic">I</text><text x="58" y="150" font-style="italic">I</text><text x="232" y="184" text-anchor="start" font-style="italic">I/2</text><text x="104" y="84" font-style="italic">I/2</text><text x="248" y="18">C′</text><text x="200" y="28" font-style="italic">I</text><text x="272" y="98" text-anchor="start" font-style="italic">I</text></g></svg>
caption: The current 3I splits into three equal parts, each part splits into two, and they join again. The three gold corners are at the same potential.
part: 110, 200 | First edge, current I | Three equal ways to go, so 3I splits equally.
part: 168, 90 | Middle edge, current I/2 | At each gold corner I splits into two equal halves.
part: 260, 64 | Last edge, current I | Two halves join on each of the last three edges.
part: 160, 168 | A gold corner | All three are one step from A, so they share one potential.
```

Walk along any path from A to C′. It has one first edge, one middle edge and one last edge:

$V=IR+\dfrac I2R+IR=\dfrac52IR$.

The whole current is $3I$, so

:::formula Cube of equal wires, corner to opposite corner
$R_\text{eq}=\dfrac{V}{3I}=\dfrac56R$
:::

With 12 Ω wires and 30 V: $R_\text{eq}=10$ Ω, the total current is 3 A, and the edges carry 1 A, 0.5 A and 1 A.

A second use of symmetry: **points at the same potential can be joined, or a wire between them removed,** and no current changes. The next section is built on this.

```ng-numerical
id: cube-middle-edge
title: Current in a middle edge of the cube
question: Twelve wires of {{R}} Ω each form a cube. A {{V}} V battery of negligible internal resistance is joined across opposite corners. Find the current in an edge that touches neither of those two corners.
var: R | 2 | 10 | 1
var: V | 10 | 30 | 5
answer: V/(5*R)
unit: A
dp: 2
tol: 2
step: $R_\text{eq}=\dfrac56R={{5*R/6:2}}\ \Omega$, so the total current is $\dfrac{ {{V}} }{ {{5*R/6:2}} }={{6*V/(5*R):2}}$ A
step: It splits into three, then each part into two: divide by 6
step: $I=$ **{{V/(5*R):2}} A**
```

**In one breath:** When a network looks the same along several paths, the current splits equally among them, and one path from end to end gives the answer.

## The Wheatstone bridge

*NCERT 3.13 · Figure 3.18*

Four resistors $P$, $Q$, $R$, $S$ form a diamond, with a cell across one diagonal and a [[galvanometer]] across the other.

```ng-figure
id: ch03-wheatstone
title: Wheatstone bridge
svg:
<svg viewBox="0 0 300 208" role="img" aria-label="Wheatstone bridge with resistances P, Q, R, S and galvanometer G" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><g transform="translate(100,60) rotate(-35)"><path d="M-61,0L-13,0"/><path d="M-13,0L-10.8,-5L-6.5,5L-2.2,-5L2.2,5L6.5,-5L10.8,5L13,0"/><path d="M13,0L61,0"/></g><g transform="translate(200,60) rotate(35)"><path d="M-61,0L-13,0"/><path d="M-13,0L-10.8,-5L-6.5,5L-2.2,-5L2.2,5L6.5,-5L10.8,5L13,0"/><path d="M13,0L61,0"/></g><g transform="translate(100,130) rotate(35)"><path d="M-61,0L-13,0"/><path d="M-13,0L-10.8,-5L-6.5,5L-2.2,-5L2.2,5L6.5,-5L10.8,5L13,0"/><path d="M13,0L61,0"/></g><g transform="translate(200,130) rotate(-35)"><path d="M-61,0L-13,0"/><path d="M-13,0L-10.8,-5L-6.5,5L-2.2,-5L2.2,5L6.5,-5L10.8,5L13,0"/><path d="M13,0L61,0"/></g><g transform="translate(150,95) rotate(90)"><path d="M-70,0L-10,0"/><circle cx="0" cy="0" r="10"/><path d="M10,0L70,0"/></g><path d="M50,95L18,95"/><path d="M18,95L18,192"/><path d="M18,192L60,192"/><g transform="translate(77.5,192) rotate(0)"><path d="M-17.5,0L-3,0"/><path d="M-3,-5L-3,5" stroke-width="2.6"/><path d="M3,-11L3,11"/><path d="M3,0L17.5,0"/></g><path d="M95,192L282,192"/><path d="M282,192L282,95"/><path d="M282,95L250,95"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="150" y="99" font-size="11">G</text><text x="42" y="88" text-anchor="end">A</text><text x="150" y="16">B</text><text x="258" y="88" text-anchor="start">C</text><text x="160" y="178" text-anchor="start">D</text><text x="88" y="52" text-anchor="end" font-style="italic">P</text><text x="212" y="52" text-anchor="start" font-style="italic">Q</text><text x="88" y="144" text-anchor="end" font-style="italic">R</text><text x="212" y="144" text-anchor="start" font-style="italic">S</text></g></svg>
caption: Wheatstone bridge: P and Q on the upper side, R and S on the lower side, galvanometer between B and D, cell across A and C.
part: 100, 60 | P (arm AB) | Balance: P/Q = R/S.
part: 200, 60 | Q (arm BC) | Same current as P when balanced.
part: 100, 130 | R (arm AD) | Same current as S when balanced.
part: 200, 130 | S (arm DC) | Unknown resistance S = RQ/P.
part: 150, 95 | Galvanometer G | Reads zero at balance: B and D at the same potential.
```

The [[Wheatstone bridge|wheatstone-bridge]] is **balanced** when the galvanometer shows no current. Then B and D are at the same potential, the current $I_1$ through $P$ also flows through $Q$, and $I_2$ through $R$ also flows through $S$.

:::skeleton Answer skeleton: balance condition (3 marks)
Diagram with $P$ (AB), $Q$ (BC), $R$ (AD), $S$ (DC), G across BD, cell across AC [½]

Balanced: $I_g=0$, so $I_1$ flows through $P$ and $Q$, $I_2$ through $R$ and $S$ [½]

Loop ABDA: $-I_1P+I_2R=0$; loop BCDB: $-I_1Q+I_2S=0$ [1]

Divide: **$\dfrac PQ=\dfrac RS$** [1]
:::

:::formula Wheatstone bridge balance
$\dfrac{P}{Q}=\dfrac{R}{S}$, so an unknown resistance $S=R\dfrac{Q}{P}$
:::

The balance condition does not involve the cell or the galvanometer resistance, which is why the bridge measures resistance accurately. Swap the cell and the galvanometer and it stays balanced: the condition becomes $P/R=Q/S$, which is the same equation. A measurement that looks for *zero* like this is called a [[null method|null-method]]. The metre bridge used in the practical lab is a Wheatstone bridge in which a uniform wire supplies the ratio $P/Q=l/(100-l)$.

```ng-video
id: watch-wheatstone
title: Wheatstone Bridge & its Logic | Current Electricity | Class 12 | Physics | Khan Academy
youtube: https://www.youtube.com/watch?v=-gcBVaCIKhE
channel: Khan Academy India - English
note: Then draw the bridge and write the balance condition $P/Q=R/S$ with one line on why no current flows through the galvanometer.
```

```ng-numerical
id: wheatstone-unknown
title: Balancing a Wheatstone bridge
question: A Wheatstone bridge is balanced with $P={{P}}\ \Omega$, $Q={{Q}}\ \Omega$ and $R={{R}}\ \Omega$. Find the unknown resistance $S$.
var: P | 2 | 20 | 2
var: Q | 2 | 20 | 2
var: R | 1 | 30 | 1
answer: R*Q/P
unit: Ω
dp: 2
step: Balance: $\dfrac PQ=\dfrac RS$, so $S=R\dfrac QP$
step: $S={{R}}\times\dfrac{ {{Q}} }{ {{P}} }=$ **{{R*Q/P:2}} Ω**
```

```ng-derive
id: derive-wheatstone
title: Derive the balance condition of a Wheatstone bridge
prompt: Using Kirchhoff's rules, derive the condition for a Wheatstone bridge to be balanced.
time: 5
check: Labelled bridge: P (AB), Q (BC), R (AD), S (DC), galvanometer BD, cell AC | 0.5
check: At balance $I_g=0$: $I_1$ flows through P and Q, $I_2$ through R and S | 0.5
check: Loop ABDA: $-I_1P+I_2R=0$; loop BCDB: $-I_1Q+I_2S=0$ | 1
check: Divide: $\dfrac PQ=\dfrac RS$ | 1
```

```ng-draw
id: draw-wheatstone
title: Draw the Wheatstone bridge
svg: ref: notes#ch03-wheatstone
time: 3
```

**In one breath:** At balance no current flows in the galvanometer, B and D are at the same potential, and $P/Q=R/S$; it is a null method, so it is accurate.

## A bridge that is not balanced

*NCERT 3.13 · Figure 3.19 · Example 3.7 · Exercise Q3.7*

If $P/Q\ne R/S$, a current flows through the galvanometer and its resistance now matters. No short cut is left: use Kirchhoff's rules.

```ng-figure
id: ch03-unbalanced
title: A bridge out of balance
svg:
<svg viewBox="0 0 320 242" role="img" aria-label="Wheatstone bridge that is not balanced, with resistances 2, 4, 10 and 5 ohm" font-family="sans-serif" font-size="13" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><g transform="translate(105,61) rotate(-35.3)"><path d="M-67.4,0L-13,0L-10.8,-5L-6.5,5L-2.2,-5L2.2,5L6.5,-5L10.8,5L13,0L67.4,0"/></g><g transform="translate(215,61) rotate(35.3)"><path d="M-67.4,0L-13,0L-10.8,-5L-6.5,5L-2.2,-5L2.2,5L6.5,-5L10.8,5L13,0L67.4,0"/></g><g transform="translate(105,139) rotate(35.3)"><path d="M-67.4,0L-13,0L-10.8,-5L-6.5,5L-2.2,-5L2.2,5L6.5,-5L10.8,5L13,0L67.4,0"/></g><g transform="translate(215,139) rotate(-35.3)"><path d="M-67.4,0L-13,0L-10.8,-5L-6.5,5L-2.2,-5L2.2,5L6.5,-5L10.8,5L13,0L67.4,0"/></g><path d="M160,22L160,88"/><circle cx="160" cy="100" r="12"/><path d="M160,112L160,178"/><path d="M172,40L172,72" stroke="#E0B400" stroke-width="2"/><path d="M172,72L168.5,65.9L175.5,65.9Z" fill="#E0B400" stroke="none"/><path d="M50,100L16,100L16,212L130,212"/><g transform="translate(160,212) rotate(180)"><path d="M-30,0L-3,0"/><path d="M-3,-5L-3,5" stroke-width="2.6"/><path d="M3,-11L3,11"/><path d="M3,0L30,0"/></g><path d="M190,212L304,212L304,100L270,100"/><path d="M69,98.8L89.9,84" stroke="#E0B400" stroke-width="2"/><path d="M89.9,84L87,90.3L82.9,84.6Z" fill="#E0B400" stroke="none"/><path d="M69,101.2L89.9,116" stroke="#E0B400" stroke-width="2"/><path d="M89.9,116L82.9,115.4L87,109.7Z" fill="#E0B400" stroke="none"/><g fill="currentColor" stroke="none" text-anchor="middle"><text x="92" y="48" text-anchor="end">2 Ω</text><text x="228" y="48" text-anchor="start">4 Ω</text><text x="92" y="160" text-anchor="end">10 Ω</text><text x="228" y="160" text-anchor="start">5 Ω</text><text x="160" y="105">G</text><text x="178" y="105" text-anchor="start">2 Ω</text><text x="180" y="62" text-anchor="start" font-style="italic">I₃</text><text x="160" y="14">B</text><text x="160" y="196">D</text><text x="42" y="92" text-anchor="end">A</text><text x="278" y="92" text-anchor="start">C</text><text x="160" y="236">10 V</text><text x="94" y="92" text-anchor="start" font-style="italic">I₁</text><text x="94" y="118" text-anchor="start" font-style="italic">I₂</text></g></svg>
caption: P/Q = 1/2 but R/S = 2, so B and D are at different potentials and a current I₃ crosses the bridge.
part: 105, 61 | Arm AB | Carries I₁.
part: 105, 139 | Arm AD | Carries I₂.
part: 215, 61 | Arm BC | Carries I₁ − I₃ by the junction rule at B.
part: 215, 139 | Arm DC | Carries I₂ + I₃ by the junction rule at D.
part: 160, 130 | Galvanometer branch | I₃ from B to D: a guess, checked by its sign.
```

:::skeleton Worked example: current in the galvanometer
*Find the current through the galvanometer in the figure.*

Junctions: BC carries $I_1-I_3$, DC carries $I_2+I_3$ [½]

Loop ABDA: $2I_1+2I_3-10I_2=0$ [½]

Loop BCDB: $4(I_1-I_3)-5(I_2+I_3)-2I_3=0$ [½]

Through ADC: $10I_2+5(I_2+I_3)=10$ [½]

Solving: $I_1=2.0$ A, $I_2=0.5$ A, **$I_3=0.5$ A from B to D** [1]
:::

Which way will the current go? Imagine the galvanometer taken out. Each side is then a simple divider, and the point with the smaller share of the resistance before it is at the higher potential. Here $P$ takes 2 parts of 6, $R$ takes 10 parts of 15, so B is higher.

```ng-graph
id: bridge-out-of-balance
title: The bridge current passes through zero
x: S (Ω) | 1 | 40
y: bridge current (A) | -0.5 | 1.5
curve: current from B to D | 10*(Q/(P+Q)-x/(R+x))/(P*Q/(P+Q)+R*x/(R+x)+2)
slider: P | $P$ (Ω) | 1 | 10 | 1 | 2
slider: Q | $Q$ (Ω) | 1 | 10 | 1 | 4
slider: R | $R$ (Ω) | 5 | 20 | 1 | 10
note: The curve cuts the axis at $S=RQ/P$, here 20 Ω. On one side the needle swings one way, on the other side the other way.
```

A bridge just off balance is also a fine detector: the smallest change in one arm gives a small current where there was none.

<aside class="side-note"><b>Side note:</b> Beside an operating table, blood pressure is often followed beat by beat with a Wheatstone bridge. The pressure bends a thin film that carries the four resistors. Two stretch and two shorten, the balance is lost, and the tiny voltage across the bridge draws the pressure wave on the screen.</aside>

```ng-fill
id: which-way-the-needle
title: A is joined to +. Which point is higher, B or D?
cols: P, Q, R, S in ohms | Higher potential
row: 1, 3, 2, 2 | [[B]]
row: 5, 10, 8, 16 | [[neither: it is balanced]]
row: 6, 2, 3, 3 | [[D]]
row: 4, 4, 9, 1 | [[B]]
```

**In one breath:** Off balance, label the arms $I_1$, $I_2$ and the bridge $I_3$, write three loop equations, and let the sign of $I_3$ give its direction.
