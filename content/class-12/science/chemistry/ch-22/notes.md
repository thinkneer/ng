# Practical · Timing a reaction

How do you measure the speed of something you cannot see? Find a moment you *can* see, always at the same amount of reaction, and time it. In the first experiment a cross disappears. In the second a colourless flask turns blue in an instant.

:::tip You need from earlier
- **[[Rate of reaction|rate-of-reaction]] and [[order|order-of-reaction]]:** Ch 3.
- **[[Activation energy|activation-energy]] and the Arrhenius equation:** Ch 3.
- **What a [[sol]] is:** the practical before this one.
- **[[Oxidising agents|oxidising-agent]]:** Class 11 Chemistry.
:::

## The cross that disappears

**Aim.** To study how concentration and temperature change the rate of the reaction between sodium [[thiosulphate]] and hydrochloric acid.

$$\begin{aligned}&\ce{S2O3^2- + 2H+}\\&\quad\ce{-> S + SO2 + H2O}\end{aligned}$$

The sulphur comes out as a fine [[colloid]]. The liquid is now a sol, so it scatters light. It turns milky, then yellowish, and a cross drawn under the flask fades from view.

```ng-figure
id: fading-cross
title: Looking down through the flask
svg:
<svg viewBox="0 0 336 152" role="img" aria-label="Looking down through the flask: the cross is sharp, then dim, then hidden by sulphur" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="60" cy="62" r="46" fill="#E0B400" fill-opacity="0.03"/><path d="M44,46L76,78M76,46L44,78" stroke-width="4" stroke-opacity="1"/><text x="60" y="128" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">0 s</text><text x="60" y="145" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">cross is sharp</text><circle cx="168" cy="62" r="46" fill="#E0B400" fill-opacity="0.3"/><path d="M152,46L184,78M184,46L152,78" stroke-width="4" stroke-opacity="0.45"/><text x="168" y="128" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">12 s</text><text x="168" y="145" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">cloudy</text><circle cx="276" cy="62" r="46" fill="#E0B400" fill-opacity="0.62"/><text x="276" y="128" text-anchor="middle" font-size="14" fill="currentColor" stroke="none">22 s</text><text x="276" y="145" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">cross gone: stop</text></svg>
caption: The cross vanishes when a fixed amount of sulphur hides it. That amount is the same in every run.
part: 60, 28 | Start | Clear, cross sharp.
part: 168, 28 | On the way | Sulphur scatters the light.
part: 276, 60 | Stop the watch | The cross has just gone.
```

```ng-draw
id: draw-fading-cross
title: Draw what your eye sees
svg: ref: notes#fading-cross
time: 3
```

Here is the idea that turns a time into a rate. Every run stops at the **same** amount of sulphur. Same amount in half the time means twice the rate:

$$\text{rate}\propto\frac1t$$

:::formula Rate from a fixed end point
$$\text{rate}\propto\frac{1}{t}$$

$t$ = time for the cross to vanish. True only if the depth of liquid, the flask and the eye are the same each time. Common slip: plotting $t$ and calling it the rate.
:::

**You need:** 100 mL conical flask, burette or measuring cylinders, stopwatch, thermometer, trough of water, white paper with a cross; 0.1 M sodium thiosulphate, 1 M hydrochloric acid.

```ng-steps
id: cross-procedure
title: Changing the concentration
step: Put **50 mL** of 0.1 M thiosulphate in the flask and stand it on the cross.
step: Add **10 mL** of 1 M $\ce{HCl}$. Start the watch when **half** the acid is in. Swirl once.
step: Look straight down. Stop when the cross just vanishes.
step: Pour the mixture away at once and rinse the flask well.
step: Repeat with 40, 30, 20 and 10 mL of thiosulphate, each **made up to 50 mL with water**.
```

Why add water? So that the depth stays the same. A deeper liquid hides the cross with less sulphur per mL, and the test would no longer be fair.

:::tip Your manual may change the acid instead
NCERT's laboratory manual keeps 50 mL of thiosulphate and adds 1, 2, 4, 8 and 16 mL of the acid. The method, the reading and the precautions are the same. Follow your school's sheet.
:::

:::tip Safety
Sulphur dioxide irritates the lungs, and more so if you have asthma. Work near an open window, never sniff the flask, and empty it as soon as you have the time.
:::

```ng-explain
id: why-half-acid
prompt: In two lines, say why the watch starts when half the acid has been added.
lines: 2
answer: Pouring takes a second or two, and the reaction starts with the first drop. Starting at the halfway point splits the error evenly, so the measured time is close to the true one.
```

```ng-mnemonic
id: one-over-t
title: From a time to a rate
trick: **Fast is small**: a small time means a big rate, so **flip** it
meaning: Every run ends at the same amount of sulphur, so rate goes as 1/t.
prompt: Why do we plot 1/t and not t?
```

**In one breath:** The cross vanishes at the same amount of sulphur each time, so the rate goes as 1/t.

## Reading the concentration table

**Sample readings** (made up; total volume 60 mL each time)

| Thiosulphate + water (mL) | t (s) | 1/t (s⁻¹) |
|---|---|---|
| 50 + 0 | 22 | 0.045 |
| 40 + 10 | 27 | 0.037 |
| 30 + 20 | 37 | 0.027 |
| 20 + 30 | 57 | 0.018 |
| 10 + 40 | 110 | 0.009 |

```ng-figure
id: rate-line
title: Plot 1/t, not t
svg:
<svg viewBox="0 0 336 232" role="img" aria-label="Graph of 1/t against volume of thiosulphate: five points on a straight line through the origin" font-family="sans-serif" font-size="12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M60,190H306M60,190V20"/><path d="M106,190v5" stroke-width="1"/><text x="106" y="208" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">10</text><path d="M152,190v5" stroke-width="1"/><text x="152" y="208" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">20</text><path d="M198,190v5" stroke-width="1"/><text x="198" y="208" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">30</text><path d="M244,190v5" stroke-width="1"/><text x="244" y="208" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">40</text><path d="M290,190v5" stroke-width="1"/><text x="290" y="208" text-anchor="middle" font-size="12" fill="currentColor" stroke="none">50</text><path d="M60,156h-5" stroke-width="1"/><text x="51" y="160" text-anchor="end" font-size="12" fill="currentColor" stroke="none">0.01</text><path d="M60,122h-5" stroke-width="1"/><text x="51" y="126" text-anchor="end" font-size="12" fill="currentColor" stroke="none">0.02</text><path d="M60,88h-5" stroke-width="1"/><text x="51" y="92" text-anchor="end" font-size="12" fill="currentColor" stroke="none">0.03</text><path d="M60,54h-5" stroke-width="1"/><text x="51" y="58" text-anchor="end" font-size="12" fill="currentColor" stroke="none">0.04</text><path d="M60,20h-5" stroke-width="1"/><text x="51" y="24" text-anchor="end" font-size="12" fill="currentColor" stroke="none">0.05</text><path d="M60,190L299.2,29.3" class="u" stroke-width="2.4"/><circle cx="290" cy="35.4545" r="4.5" fill="#E0B400" stroke="currentColor" stroke-width="1"/><circle cx="244" cy="64.0741" r="4.5" fill="#E0B400" stroke="currentColor" stroke-width="1"/><circle cx="198" cy="98.1081" r="4.5" fill="#E0B400" stroke="currentColor" stroke-width="1"/><circle cx="152" cy="130.351" r="4.5" fill="#E0B400" stroke="currentColor" stroke-width="1"/><circle cx="106" cy="159.091" r="4.5" fill="#E0B400" stroke="currentColor" stroke-width="1"/><text x="180" y="226" text-anchor="middle" font-size="12.5" fill="currentColor" stroke="none">thiosulphate taken (mL, made up to 50)</text><text x="66" y="14" text-anchor="start" font-size="12.5" fill="currentColor" stroke="none">1/t (s⁻¹)</text></svg>
caption: Sample readings. A straight line through the origin: double the thiosulphate, double the rate.
part: 262, 78 | Fastest run | 50 mL, 22 s.
part: 120, 118 | Slowest run | 10 mL, 110 s.
```

```ng-draw
id: draw-rate-line
title: Plot the graph on paper
svg: ref: notes#rate-line
time: 6
```

A straight line through the origin, whose [[slope]] is the rate per mL, means the rate is proportional to the first power of the concentration: under these conditions the reaction is **[[first order|first-order-reaction]] in thiosulphate**. The equation has two $\ce{H+}$ in it, but an order comes from the readings, never from the equation.

```ng-graph
id: time-vs-volume
title: The same readings as time
x: thiosulphate (mL) | 0 | 50
y: time (s) | 0 | 200
curve: time | min(400, k/max(1, x))
slider: k | time × volume | 600 | 1800 | 100 | 1100
preset: Sample readings | k=1100
preset: A warmer day | k=700
note: Time against volume is a curve, and a curve is hard to judge by eye. Plot 1/t and it becomes a line.
```

```ng-numerical
id: predict-time
title: Predict the next time
question: With 50 mL of thiosulphate the cross vanished in {{t}} s. If the order is one, how long will it take with {{v}} mL made up to 50 mL?
var: t | 18 | 30 | 2
var: v | 10 | 40 | 5
answer: 50*t/v
unit: s
dp: 0
tol: 3
step: Rate is proportional to volume, so $t\times V$ stays the same
step: $t=\dfrac{50\times{{t}} }{ {{v}} }=$ **{{50*t/v:0}} s**
```

**In one breath:** 1/t against volume is a straight line through the origin, so the rate is first order in thiosulphate.

## Changing the temperature

Keep the amounts fixed (50 mL of thiosulphate, 5 mL of acid). Warm **both** solutions in a water bath before mixing.

**Sample readings** (made up)

| Temperature (°C) | t (s) |
|---|---|
| 30 | 48 |
| 40 | 26 |
| 50 | 15 |
| 60 | 9 |
| 70 | 5 |

Ten degrees roughly halves the time. The [[collision frequency|collision-frequency]] does not double; that rises by only a few per cent. What nearly doubles is the share of collisions with energy above $E_a$.

Two readings are enough for an estimate of $E_a$, because the [[rate constant|rate-constant]] $k\propto\dfrac1t$:

:::skeleton Activation energy from two times (sample readings)
**Given:** $t_1=48$ s at $T_1=303$ K; $t_2=15$ s at $T_2=323$ K

**Formula:**
$$\ln\frac{t_1}{t_2}=\frac{E_a}{R}\left(\frac1{T_1}-\frac1{T_2}\right)$$

**Solution:**
$$\begin{aligned}\ln\frac{48}{15}&=1.163\\[4pt]\frac1{303}-\frac1{323}&=2.04\times10^{-4}\ \text{K}^{-1}\\[4pt]E_a&=\frac{1.163\times8.314}{2.04\times10^{-4}}\\[4pt]&=\boxed{47\ \text{kJ mol}^{-1}}\end{aligned}$$
:::

```ng-derive
id: derive-ea-times
title: Why times can replace rate constants
prompt: Start from the Arrhenius equation at two temperatures and show that $\ln\dfrac{t_1}{t_2}=\dfrac{E_a}{R}\left(\dfrac1{T_1}-\dfrac1{T_2}\right)$ for runs with the same amounts.
time: 6
check: $\ln k=\ln A-\dfrac{E_a}{RT}$ at each temperature | 1
check: Subtract: $\ln\dfrac{k_2}{k_1}=\dfrac{E_a}{R}\left(\dfrac1{T_1}-\dfrac1{T_2}\right)$ | 1
check: Same concentrations and same end point, so $k\propto\dfrac1t$ and $\dfrac{k_2}{k_1}=\dfrac{t_1}{t_2}$ | 1
```

```ng-numerical
id: ea-two-times
title: Activation energy from fresh readings
question: The cross vanishes in {{a}} s at 303 K and in {{b}} s at 323 K. Estimate the activation energy.
var: a | 40 | 60 | 4
var: b | 12 | 20 | 2
answer: 8.314*ln(a/b)/(1/303-1/323)/1000
unit: kJ mol⁻¹
dp: 1
tol: 4
step: $\ln\dfrac{ {{a}} }{ {{b}} }={{ln(a/b):3}}$
step: $\dfrac1{303}-\dfrac1{323}=2.04\times10^{-4}$ K⁻¹
step: $E_a=\dfrac{ {{ln(a/b):3}}\times8.314}{2.04\times10^{-4} }$ J
step: $=$ **{{8.314*ln(a/b)/(1/303-1/323)/1000:1}} kJ mol⁻¹**
```

<aside class="side-note"><b>Side note:</b> Reactions in the body follow the same rule. Each degree of fever raises the resting rate of the body's chemistry by roughly a tenth. In open-heart operations surgeons may cool the patient, so that the brain needs less oxygen while blood flow is low.</aside>

**In one breath:** Warm both solutions first; every 10 °C roughly halves the time, and two times give an estimate of Eₐ.

## The flask that waits, then turns blue

**Aim.** To study how the concentration of iodide changes the rate of its reaction with hydrogen peroxide.

The reaction we time is slow:

$$\begin{aligned}&\ce{H2O2 + 2I- + 2H+}\\&\quad\ce{-> I2 + 2H2O}\end{aligned}$$

Iodine turns starch blue, so the flask ought to go blue slowly from the start. It does not, because we also add a small, *measured* amount of thiosulphate. That destroys iodine as fast as it forms:

$$\begin{aligned}&\ce{I2 + 2S2O3^2-}\\&\quad\ce{-> 2I- + S4O6^2-}\end{aligned}$$

```ng-steps
id: clock-story
title: Inside the waiting flask
step: Peroxide makes a little $\ce{I2}$. Thiosulphate eats it at once. The flask is **colourless**.
step: This goes on, and on. Iodide is given back each time, so its concentration **does not fall**.
step: The last thiosulphate is used up.
step: The next trace of $\ce{I2}$ meets starch: **blue, all at once**. Stop the watch.
```

No [[catalyst]] is at work here; thiosulphate is simply the alarm setting. The same amount in every flask means the blue comes at the same amount of reaction, so again rate ∝ 1/t. A reaction that announces itself like this is a **[[clock reaction|clock-reaction]]**.

```ng-mnemonic
id: thio-guard
title: Who keeps the flask colourless?
trick: **Thio** is the **guard**: when the guard is gone, the **blue** gets in
meaning: Thiosulphate removes iodine as it forms; once it is used up, iodine reaches the starch.
prompt: What is the job of thiosulphate in the iodine clock?
```

**Solutions.** Flask A: 25 mL of 3 % $\ce{H2O2}$, 25 mL of 2.5 M $\ce{H2SO4}$, 5 mL of fresh starch, 195 mL of water. Flasks B, C, D: 10 mL of 0.04 M thiosulphate each, with 10, 20, 30 mL of 0.1 M KI, made up to 100 mL.

Mix 25 mL of A with 25 mL of B in a clean flask; start the watch when half has gone in. Do each pair twice, then C and D.

**Sample readings** (made up)

| Flask | KI (mL) | Mean time (s) |
|---|---|---|
| B | 10 | 350 |
| C | 20 | 174 |
| D | 30 | 118 |

Volume × time is 3500, 3480, 3540: nearly constant. Twice the iodide, half the time. The reaction is **first order in iodide**.

```ng-numerical
id: clock-amount
title: How much iodine before the blue?
question: The mixture holds 25 mL of flask B, in which thiosulphate is {{c}} M. How many millimoles of iodine form before the flask turns blue?
var: c | 0.002 | 0.008 | 0.001
answer: 25*c/2
unit: mmol
dp: 3
tol: 3
step: Thiosulphate $=25\times{{c}}={{25*c:3}}$ mmol
step: $\ce{I2}$ and $\ce{S2O3^2-}$ react 1 : 2
step: Iodine used $=\dfrac{ {{25*c:3}} }{2}=$ **{{25*c/2:4}} mmol**
```

:::tip Less thiosulphate than iodide, always
The guard must run out early, while the peroxide has hardly changed. Then the time measures the *starting* rate. With too much thiosulphate you may wait for ever.
:::

**The other clock.** Some schools use potassium iodate and sodium sulphite. Sulphite turns iodate slowly into iodide, then iodate and iodide make iodine:

$$\begin{aligned}&\ce{IO3- + 5I- + 6H+}\\&\quad\ce{-> 3I2 + 3H2O}\end{aligned}$$

Here sulphite is the guard. While any is left it removes the iodine; when it is gone, the flask turns blue.

```ng-fill
id: rates-errors
title: What goes wrong, and why?
cols: Slip | Effect
row: Flask not rinsed between runs | [[old acid or sulphur starts the next run early; t too small]]
row: Thiosulphate not made up to 50 mL | [[depth changes, so the end point changes]]
row: Only one solution warmed | [[mixture is cooler than you wrote]]
row: Old starch solution | [[weak or purple colour, end point unclear]]
```

**In one breath:** Thiosulphate removes iodine until it runs out; then starch turns blue at once, and 1/t gives the rate.
