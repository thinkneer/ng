# Practical · Frequency of the AC mains with a sonometer

The current in your wall socket changes direction a hundred times a second. You cannot see that, but you can make a stretched wire dance to it and measure the dance with a ruler. This is Experiment 6 of Section A in the 2026–27 list.

:::tip You need from earlier
- **[[Alternating current|alternating-current]]:** frequency is the number of cycles a second (Ch 7).
- **Waves on a string:** the fundamental, one loop between two fixed ends (Class 11 Physics).
- **[[Resonance|resonance]]:** largest vibration when the driving frequency matches the natural one (Ch 7).
- **Tension from a hanging load:** $T=Mg$ (Class 11 Physics).
:::

:::tip Mains safety
The mains is never connected to the wire or to the electromagnet. Use only the low-voltage side of the [[step-down transformer|step-down-transformer]] (about 6 V), and only with your teacher present.
:::

## The idea: two pulls a cycle

**Aim.** To find the frequency of the AC mains with a [[sonometer]].

A small [[electromagnet]] fed with alternating current is held just above the middle of an iron or steel wire. An electromagnet pulls iron whichever way its current flows. In one cycle the current has two peaks, one each way, so the wire is pulled **twice**.

```ng-figure
id: ac-two-pulls
title: One cycle, two pulls
svg:
<svg viewBox="0 0 330 216" role="img" aria-label="In one cycle of alternating current the current has two peaks, one each way, and the electromagnet pulls the wire twice" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M35,70L318,70"/><path class="u" stroke-width="2.4" d="M35.0,70.0L39.5,66.4L44.0,62.9L48.5,59.5L53.0,56.2L57.5,53.0L62.0,50.0L66.5,47.2L71.0,44.7L75.5,42.5L80.0,40.6L84.5,38.9L89.0,37.7L93.5,36.7L98.0,36.2L102.5,36.0L107.0,36.2L111.5,36.7L116.0,37.7L120.5,38.9L125.0,40.6L129.5,42.5L134.0,44.7L138.5,47.2L143.0,50.0L147.5,53.0L152.0,56.2L156.5,59.5L161.0,62.9L165.5,66.4L170.0,70.0L174.5,73.6L179.0,77.1L183.5,80.5L188.0,83.8L192.5,87.0L197.0,90.0L201.5,92.8L206.0,95.3L210.5,97.5L215.0,99.4L219.5,101.1L224.0,102.3L228.5,103.3L233.0,103.8L237.5,104.0L242.0,103.8L246.5,103.3L251.0,102.3L255.5,101.1L260.0,99.4L264.5,97.5L269.0,95.3L273.5,92.8L278.0,90.0L282.5,87.0L287.0,83.8L291.5,80.5L296.0,77.1L300.5,73.6L305.0,70.0"/><path d="M35,22L35,112"/><path d="M35,190L318,190"/><path d="M35,134L35,190"/><path stroke="#E0B400" stroke-width="2.6" d="M35.0,190.0L39.5,189.5L44.0,188.0L48.5,185.6L53.0,182.4L57.5,178.5L62.0,174.1L66.5,169.4L71.0,164.6L75.5,159.9L80.0,155.5L84.5,151.6L89.0,148.4L93.5,146.0L98.0,144.5L102.5,144.0L107.0,144.5L111.5,146.0L116.0,148.4L120.5,151.6L125.0,155.5L129.5,159.9L134.0,164.6L138.5,169.4L143.0,174.1L147.5,178.5L152.0,182.4L156.5,185.6L161.0,188.0L165.5,189.5L170.0,190.0L174.5,189.5L179.0,188.0L183.5,185.6L188.0,182.4L192.5,178.5L197.0,174.1L201.5,169.4L206.0,164.6L210.5,159.9L215.0,155.5L219.5,151.6L224.0,148.4L228.5,146.0L233.0,144.5L237.5,144.0L242.0,144.5L246.5,146.0L251.0,148.4L255.5,151.6L260.0,155.5L264.5,159.9L269.0,164.6L273.5,169.4L278.0,174.1L282.5,178.5L287.0,182.4L291.5,185.6L296.0,188.0L300.5,189.5L305.0,190.0"/><path stroke-dasharray="4 4" stroke-opacity="0.6" d="M102.5,36L102.5,144"/><path stroke-dasharray="4 4" stroke-opacity="0.6" d="M237.5,104L237.5,144"/><text x="42" y="20" text-anchor="start" fill="currentColor" stroke="none">current in the coil</text><text x="42" y="132" text-anchor="start" fill="currentColor" stroke="none">pull</text><text x="102.5" y="208" text-anchor="middle" fill="currentColor" stroke="none">pull 1</text><text x="237.5" y="208" text-anchor="middle" fill="currentColor" stroke="none">pull 2</text><text x="305" y="62" text-anchor="end" fill="currentColor" stroke="none">one cycle</text></svg>
caption: Top: the current changes direction in each cycle. Bottom: the pull on an iron wire does not; it peaks twice.
part: 125, 38 | Current, first half | The electromagnet attracts the wire.
part: 215, 104 | Current, second half | Reversed current, still attraction.
part: 170, 180 | No current, no pull | The wire springs back between the two pulls.
```

So the wire is driven at $2f$. When the length between the wedges is adjusted until its own frequency $n$ matches, the wire resonates, and

$$n=2f$$

:::formula Frequency of the mains
$$\begin{aligned}n&=\frac{1}{2l}\sqrt{\frac Tm}\\[4pt]f&=\frac n2=\frac{1}{4l}\sqrt{\frac Tm}\end{aligned}$$

$l$ = length between the wedges (m), $T=Mg$ (N), $m$ = mass per unit length (kg m⁻¹). With an electromagnet and an iron or steel wire.
:::

```ng-derive
id: derive-ac-frequency
title: From the string to the mains
prompt: Obtain the formula for the frequency of the AC mains when an electromagnet drives a sonometer wire of length $l$, tension $T$ and mass per unit length $m$.
time: 4
check: Fundamental of a stretched wire: $n=\dfrac{1}{2l}\sqrt{\dfrac Tm}$ | 1
check: The electromagnet attracts the wire twice in each cycle, so at resonance $n=2f$ | 1
check: $f=\dfrac{1}{4l}\sqrt{\dfrac Tm}$ | 1
```

```ng-fill
id: ac-which-method
title: Which set-up is on your table?
cols: Set-up | Relation
row: Alternating current in an **electromagnet**, iron or steel wire | [[wire pulled twice a cycle: f = n/2]]
row: Alternating current in the **wire**, between the poles of a permanent magnet | [[force reverses once a cycle: f = n]]
```

**In one breath:** An electromagnet pulls twice in each cycle, so the wire resonates at n = 2f; hence f = (1/4l)√(T/m).

## The set-up

```ng-figure
id: ac-sonometer
title: Sonometer with an electromagnet
svg:
<svg viewBox="0 0 350 214" role="img" aria-label="Sonometer with an electromagnet over the middle of the wire between two wedges, load hanging over a pulley" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="24" y="128" width="262" height="42" rx="4"/><circle cx="60" cy="150" r="7"/><circle cx="250" cy="150" r="7"/><path d="M36,128L36,92"/><path d="M36,96L96,96"/><path d="M96,96L88,128L104,128L96,96"/><path d="M226,96L218,128L234,128L226,96"/><path d="M96,96Q161,80 226,96" stroke="#E0B400" stroke-width="2.4"/><path d="M96,96Q161,112 226,96" stroke="#E0B400" stroke-width="1.6" stroke-dasharray="4 4"/><path d="M226,96L300,96"/><circle cx="300" cy="108" r="12"/><circle cx="300" cy="108" r="2" fill="currentColor" stroke="none"/><path d="M286,132L300,108"/><path d="M312,108L312,168"/><rect x="299" y="168" width="26" height="9" class="uf" fill-opacity="0.3"/><rect x="299" y="179" width="26" height="9" class="uf" fill-opacity="0.3"/><rect x="154" y="22" width="14" height="56" class="uf" fill-opacity="0.25"/><path class="u" d="M150,30L172,34"/><path class="u" d="M150,37L172,41"/><path class="u" d="M150,44L172,48"/><path class="u" d="M150,51L172,55"/><path class="u" d="M150,58L172,62"/><path class="u" d="M150,65L172,69"/><path d="M172,69L214,69L214,54"/><path d="M150,30L140,30L140,12L214,12L214,24"/><rect x="200" y="24" width="100" height="30" rx="4"/><text x="250" y="43" text-anchor="middle" fill="currentColor" stroke="none">6 V a.c.</text><path d="M140,119L99,119"/><path d="M99,119L105.4,121.9L105.4,116.1Z" fill="currentColor" stroke="none"/><path d="M182,119L223,119"/><path d="M223,119L216.6,116.1L216.6,121.9Z" fill="currentColor" stroke="none"/><text x="161" y="123" text-anchor="middle" fill="currentColor" stroke="none">l</text><text x="312" y="206" text-anchor="middle" fill="currentColor" stroke="none">load M</text><text x="133" y="40" text-anchor="end" fill="currentColor" stroke="none">electro-</text><text x="133" y="54" text-anchor="end" fill="currentColor" stroke="none">magnet</text><text x="155" y="190" text-anchor="middle" fill="currentColor" stroke="none">sonometer box</text><text x="250" y="70" text-anchor="start" font-size="11" fill="currentColor" stroke="none">from step-down</text><text x="250" y="82" text-anchor="start" font-size="11" fill="currentColor" stroke="none">transformer</text></svg>
caption: The wire vibrates in one loop between the wedges; the electromagnet sits over its middle.
part: 161, 15 | Electromagnet | Fed with 6 V a.c.; pulls the wire twice a cycle.
part: 118, 82 | Vibrating wire | One loop: a node at each wedge, an antinode in the middle.
part: 72, 114 | Wedge | The two wedges fix the length l.
part: 330, 98 | Pulley | Smooth, so that T = Mg.
part: 280, 182 | Load M | Slotted masses and hanger.
```

```ng-draw
id: draw-sonometer
title: Draw the sonometer set-up
svg: ref: notes#ac-sonometer
time: 6
```

The load on the hanger gives the [[tension]]. The two wedges mark off the vibrating length $l$. One pole of the electromagnet sits close to the middle of that length, where the wire moves most, but never touches it.

```ng-fill
id: ac-why-this
title: Why is it like this?
cols: Part | Why
row: Wire of iron or steel | [[an electromagnet does not attract copper or brass]]
row: Pole near the middle | [[the fundamental has its antinode there]]
row: Sharp wedges | [[they fix the exact ends of the length l]]
row: Smooth pulley | [[friction would make the tension less than Mg]]
row: Hollow wooden box | [[it makes the sound louder]]
```

**In one breath:** Load over a pulley gives T; wedges give l; the electromagnet sits over the middle, where the fundamental moves most.

## Procedure

```ng-steps
id: ac-procedure
title: AC sonometer, step by step
step: **Load** the hanger with 0.5 kg. Include the mass of the hanger itself.
step: Fix the electromagnet over the middle of the wire, close but not touching. Connect it to the **transformer's 6 V side**.
step: Place a tiny **paper rider** (an inverted V of paper) on the wire at the middle.
step: Switch on. Start with the wedges close together and **move them apart slowly**, equally on both sides.
step: At resonance the wire vibrates strongly and the **rider jumps off**. Measure the length $l$.
step: Find $l$ again by bringing the wedges in from a longer length; take the mean.
step: Repeat for loads of 1.0, 1.5, 2.0 and 2.5 kg. Switch off between readings.
step: Weigh a known length of the same wire to find the **mass per metre**, m.
```

```ng-video
id: video-ac-sonometer
title: AC Sonometer - MeitY OLabs
youtube: https://www.youtube.com/watch?v=IF9ySGFziuQ
channel: amritacreate
note: Look for what the alternating current passes through, the wire or an electromagnet. Then decide whether f = n or f = n/2.
```

```ng-explain
id: ac-why-first-resonance
prompt: In three lines, explain why you start with the wedges close together and take the first resonance.
lines: 3
answer: A short length has a high natural frequency. As the wedges move apart the frequency falls, and the first strong vibration is the fundamental, one loop. At longer lengths the wire can resonate in two or three loops, and the formula for one loop would then be wrong.
```

**In one breath:** Low voltage, pole over the middle, wedges out slowly from a short length; the rider jumps off at the first resonance; repeat for five loads.

## Readings and calculation

The numbers are **sample readings**, made up to show the working. Mass of 1.00 m of the wire = 1.53 g, so $m=1.53\times10^{-3}$ kg m⁻¹; $g=9.8$ m s⁻².

| M (kg) | mean l (cm) | f (Hz) |
|---|---|---|
| 0.5 | 28.4 | 49.8 |
| 1.0 | 40.1 | 49.9 |
| 1.5 | 48.8 | 50.2 |
| 2.0 | 56.5 | 50.1 |
| 2.5 | 63.4 | 49.9 |

:::skeleton Worked calculation (sample readings, row 2)
**Tension:** $T=Mg=1.0\times9.8=9.8$ N

$$\begin{aligned}\sqrt{\frac Tm}&=\sqrt{\frac{9.8}{1.53\times10^{-3}}}\\&=80.0\ \text{m s}^{-1}\end{aligned}$$

**Frequency of the wire:** $l=0.401$ m

$$\begin{aligned}n&=\frac{80.0}{2\times0.401}\\&=99.8\ \text{Hz}\end{aligned}$$

**Frequency of the mains:**

$$f=\frac n2=\boxed{49.9\ \text{Hz}}$$
:::

**Mean of five rows:** 50.0 Hz.

**From a graph.** Squaring the formula gives $l^2=\dfrac{T}{16f^2m}$. A graph of $l^2$ against $T$ is a straight line through the origin, and

:::formula Frequency from the graph
$$f=\frac14\sqrt{\frac{1}{m\times\text{slope}}}$$

Slope of $l^2$ (m²) against $T$ (N).
:::

```ng-graph
id: ac-l-t-graph
title: Heavier load, longer loop
x: T (N) | 0 | 25
y: l (cm) | 0 | 100
curve: l | 100*sqrt(x/(m*0.001))/(4*f)
slider: f | $f$ (Hz) | 40 | 60 | 1 | 50
slider: m | $m$ (g/m) | 0.8 | 3 | 0.1 | 1.5
preset: Indian mains | f=50, m=1.5
preset: 60 Hz mains | f=60, m=1.5
preset: Thicker wire | f=50, m=3
note: Four times the tension only doubles the length. That is why the graph drawn in the record uses the square of l: it gives a straight line.
```

**Result.** The frequency of the AC mains is 50 Hz: 50.0 Hz from the calculations and 49.9 Hz from the graph *(sample readings)*. The standard value in India is 50 Hz.

```ng-numerical
id: ac-frequency
title: Frequency with fresh numbers
question: A sonometer wire of mass {{m:1}} g per metre carries a load of {{M:1}} kg. An electromagnet fed by a small AC generator makes it resonate at {{l}} cm. Find the frequency of the supply. (g = 9.8 m s⁻²)
var: m | 1.4 | 1.8 | 0.1
var: M | 1.0 | 2.0 | 0.5
var: l | 38 | 58 | 2
let: v = sqrt(M*9.8/(m*0.001))
answer: v/(4*l*0.01)
unit: Hz
dp: 1
tol: 2
step: $T={{M:1}}\times9.8={{M*9.8:1}}$ N
step: $\sqrt{\dfrac Tm}={{v:1}}$ m s⁻¹
step: $f=\dfrac{ {{v:1}} }{4\times{{l/100:2}} }=$ **{{v/(4*l*0.01):1}} Hz**
```

**In one breath:** T = Mg, m from weighing the wire, l from the wedges; f = (1/4l)√(T/m) for each load, then the mean; or the slope of l² against T.

## Precautions and sources of error

1. Use the low-voltage side only; switch off between readings.
2. The pole must be near the middle and must not touch the wire.
3. Count the hanger's mass in the load, and do not load the wire near its breaking point.
4. Keep the wire free of kinks and the pulley free to turn.

**Sources of error.** Friction at the pulley makes the real tension less than $Mg$, so the calculated frequency comes out too high. The wire may not be uniform. The frequency of the supply itself wanders a little around 50 Hz.

```ng-numerical
id: ac-friction
title: What pulley friction does
question: Friction makes the real tension {{p}} % less than Mg. By about what percentage is the calculated frequency too high?
var: p | 2 | 10 | 1
answer: (1/sqrt(1-p/100)-1)*100
unit: %
dp: 1
tol: 4
step: $f\propto\sqrt T$, and we use $Mg$ when the real tension is ${{1-p/100:2}}\,Mg$.
step: $\dfrac{f_\text{calculated}}{f_\text{true}}=\dfrac{1}{\sqrt{ {{1-p/100:2}} }}={{1/sqrt(1-p/100):3}}$
step: The result is about **{{(1/sqrt(1-p/100)-1)*100:1}} %** too high, roughly half of {{p}} %
```

<aside class="side-note"><b>Side note:</b> Your inner ear sorts sound by resonance too. The basilar membrane is narrow and stiff at one end and wide and loose at the other. High notes shake the stiff end most and low notes the loose end, so the place that moves tells the brain the pitch.</aside>

```ng-mnemonic
id: ac-encore
title: Electromagnet or magnet?
trick: **Electromagnet: Each cycle, Encore**
meaning: The pull comes twice (an encore) in each cycle, so $n=2f$ and $f=n/2$.
prompt: With an electromagnet and an iron wire, how are n and f related, and why?
```

```ng-mnemonic
id: ac-tlm
title: What the wire's frequency depends on
trick: **Tight, light, short: high**
meaning: More tension, less mass per metre and a shorter length each raise the frequency.
prompt: Name three changes that raise the frequency of a sonometer wire.
```

```ng-fill
id: ac-fault-finder
title: Find the fault
cols: What you see | Likely fault
row: No resonance at any length | [[a brass or copper wire, or the pole is too far away]]
row: f comes out near 100 Hz | [[you forgot n = 2f]]
row: f comes out near 25 Hz | [[a longer length was used: the wire was vibrating in two loops]]
row: The wire clicks against the pole | [[the electromagnet is too close]]
```

**In one breath:** Low voltage, pole close but not touching, hanger counted in M; pulley friction makes f come out too high.
