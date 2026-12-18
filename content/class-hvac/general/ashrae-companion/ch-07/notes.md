# Ch 7 · Fundamentals of Control

<aside class="side-note"><b>Your Handbook:</b> <a href="#/hvac/ashrae-companion/handbook/ch-07">open Fundamentals Ch 7 on this phone</a> to read it beside these notes.</aside>

Every HVAC system is sized for one design day and spends the rest of its life at part load. Controls close that gap: they measure what the plant is doing, compare it with what we want and move a valve, a damper or a fan until the two agree. This chapter builds the loop from first principles: how a coil or a room responds to a push, what on/off, proportional and PI action each do, how to tune a loop from one bump test, and why the valve, not the controller, decides whether a loop can ever work. Every number below we computed ourselves.

:::tip Three big ideas
1. **A loop can only be as good as the process lets it.** Gain, time constant and dead time, read from one step test, set how fast any controller can safely go.
2. **Proportional action leaves an offset; integral action removes it.** PI is the workhorse of HVAC; derivative is rarely worth its noise.
3. **The valve and coil are part of the controller.** An equal-percentage valve with good authority makes a coil's output roughly linear in stroke; a poor valve makes the best tuning useless and spoils the chilled-water ΔT.
:::

:::tip You need from earlier
- Coil effectiveness and NTU ([Companion Ch 4](#/hvac/ashrae-companion/ch-04))
- Pressure drop and the loss coefficient ([Companion Ch 3](#/hvac/ashrae-companion/ch-03))
- Chilled-water ΔT and low-ΔT syndrome ([HVAC Mastery Ch 38](#/hvac/hvac-mastery/ch-38))
- Sensors, points lists and sequences on an AHU ([AHU book Ch 14](#/hvac/ahu-book/ch-14))
:::

## The loop and the process it controls

A **[[feedback loop|feedback-loop]]** has four parts. A sensor measures the **controlled variable** (say supply-air temperature). The controller compares it with the **[[setpoint|setpoint]]** and works out a signal. An actuator turns that signal into a valve or damper position, the **manipulated variable**. The process (the coil and the air) responds, and the sensor closes the circle. Anything else that moves the controlled variable, such as the entering-air temperature or the room load, is a **disturbance**. Without the sensor the loop is open: a timer or a fixed valve position, which cannot correct for a disturbance it never sees.

<figure class="fig" id="ch07-loop">
<svg viewBox="0 0 340 176" role="img" aria-label="Our block diagram of a feedback loop: setpoint into a summing junction, then controller, valve and coil in a row, the supply air temperature leaving on the right, a sensor feeding it back underneath to the junction, and a load disturbance arrow entering the coil from above" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<circle cx="40" cy="65" r="10"/>
<path d="M4,65 H30 M24,61 L30,65 L24,69"/>
<rect x="66" y="40" width="70" height="50" rx="4"/>
<rect x="156" y="40" width="50" height="50" rx="4"/>
<rect x="226" y="40" width="70" height="50" rx="4" class="u"/>
<rect x="156" y="118" width="50" height="48" rx="4"/>
<path d="M50,65 H66 M60,61 L66,65 L60,69 M136,65 H156 M150,61 L156,65 L150,69 M206,65 H226 M220,61 L226,65 L220,69 M296,65 H336 M330,61 L336,65 L330,69"/>
<path d="M316,65 V142 H206 M156,142 H40 V75 M36,81 L40,75 L44,81" stroke="#E0B400" stroke-width="2.5"/>
<path d="M261,8 V40 M257,34 L261,40 L265,34" class="u"/>
<g fill="currentColor" stroke="none">
<text x="2" y="52">setpoint</text>
<text x="46" y="90">−</text>
<text x="74" y="56">controller</text>
<text x="168" y="56">valve</text>
<text x="250" y="56">coil</text>
<text x="166" y="132">sensor</text>
<text x="268" y="20">load</text>
<text x="300" y="56">T_sa</text>
</g>
</svg>
<figcaption>Our sketch. The feedback path (yellow) is what makes it a closed loop; the load enters the process, not the controller.</figcaption>
</figure>

```ng-figure
id: ch07-loop-parts
title: The parts of a feedback loop
svg: ref: notes#ch07-loop
caption: Tap each block: what does it do?
part: 101, 80 | Controller | Turns the error into a signal: on/off, P, PI or PID.
part: 181, 80 | Valve and actuator | The manipulated variable; its characteristic is part of the loop gain.
part: 261, 80 | Process (coil) | Responds with a gain, a time constant and a dead time.
part: 181, 156 | Sensor | Measures the controlled variable; its lag and error enter the loop.
part: 40, 112 | Comparison | Error = setpoint minus measurement (or the reverse for direct action).
```

```ng-draw
id: ch07-draw-loop
title: Draw a feedback loop for a chilled-water coil
svg: ref: notes#ch07-loop
time: 3
```

Most HVAC processes, stepped once, respond the same way: nothing happens for a while, then the output rises along an exponential and settles. Three numbers capture it, the **first-order-plus-dead-time** model:

:::formula First order plus dead time (FOPDT)
$y(t) = y_0 + K\,\Delta u\left(1 - e^{-(t-\theta)/\tau}\right)$, for $t > \theta$

$K$ = process gain (change in output per change in input), $\tau$ = **[[time constant|time-constant]]**, $\theta$ = **[[dead time|dead-time]]** (transport delay plus sensor and actuator lags).
:::

The gain comes from the final change, the dead time from the delay before anything moves, and the time constant from the extra time to reach 63 % of the final change. Dead time is the enemy: a controller cannot correct what it cannot yet see, so the ratio $\theta/\tau$ says how hard a loop is.

:::skeleton Worked example: reading a bump test on a supply-air loop
1. **Given:** an AHU in steady state with its chilled-water valve at 40 % and supply air at 15.0 °C. The valve is stepped to 60 %. The supply air starts to fall after 25 s and settles at 13.2 °C; it passes 13.86 °C (63 % of the fall) at 145 s.
2. **Gain:** $K = (13.2 - 15.0)/(60 - 40) = -0.09$ K per % of stroke. Negative: opening the valve cools.
3. **Dead time:** $\theta$ = 25 s.
4. **Time constant:** $\tau = 145 - 25 = 120$ s.
5. **Check:** at $t = \theta + 3\tau$ = 385 s the model gives 13.29 °C, 95 % of the way. $\theta/\tau$ = 0.21: an easy loop.
:::

```ng-graph
id: ch07-fopdt-graph
title: Step response of a coil: gain, dead time and time constant
x: time (s) | 0 | 600
y: change in supply air (K) | -2 | 0.2
curve: response | -1.8*(1 - exp(-max(x - theta, 0)/tau))
slider: tau | time constant τ (s) | 30 | 300 | 10 | 120
slider: theta | dead time θ (s) | 0 | 120 | 5 | 25
preset: Our AHU | tau=120, theta=25
preset: Long pipe run | tau=120, theta=90
note: Dead time slides the curve right without changing its shape; the time constant stretches it. The controller can only be as fast as θ allows.
```

```ng-numerical
id: ch07-fopdt
title: Where is the output after a step?
question: A coil loop has $K$ = −0.09 K/%, $\theta$ = {{th}} s and $\tau$ = {{tau}} s. The valve steps by +20 % at $t$ = 0. Find the change in supply-air temperature at $t$ = {{t}} s.
var: th | 10 | 40 | 5
var: tau | 60 | 240 | 20
var: t | 100 | 400 | 50
let: dy = -1.8*(1 - exp(-max(t - th, 0)/tau))
answer: dy
unit: K
dp: 2
tol: 2
step: $K\Delta u = -0.09\times20 = -1.8$ K
step: $\Delta y = -1.8\left(1 - e^{-({{t}}-{{th}})/{{tau}}}\right) =$ **{{dy:2}} K**
```

**In one breath:** a loop is sensor, controller, actuator and process, and the feedback is what lets it reject disturbances. One step test gives the process gain, dead time and time constant, and $\theta/\tau$ says how hard the loop will be to control.

## On/off, proportional and the offset

The simplest controller is **[[two-position control|two-position-control]]**: a thermostat switches a compressor on at the top of a differential and off at the bottom. The room then swings in a sawtooth. Treat the room as a lumped thermal capacitance $C$ with a heat gain $Q$ and a cooling capacity $Q_c$: it warms at $Q/C$ when off and cools at $(Q_c - Q)/C$ when on.

<figure class="fig" id="ch07-sawtooth">
<svg viewBox="0 0 340 170" role="img" aria-label="Our sketch of a room temperature sawtooth between an upper and a lower switching line, with the compressor on and off bars below it" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M40,20 V150 M40,150 H330"/>
<path d="M40,40 H330 M40,90 H330" stroke-dasharray="3 4" stroke-width="1"/>
<path d="M40,90 L90,40 L115,90 L165,40 L190,90 L240,40 L265,90 L315,40" class="u" stroke-width="2.5"/>
<path d="M90,132 H115 M165,132 H190 M240,132 H265" stroke="#E0B400" stroke-width="6"/>
<path d="M40,132 H90 M115,132 H165 M190,132 H240 M265,132 H315" stroke-width="1"/>
<g fill="currentColor" stroke="none">
<text x="2" y="44">on at</text>
<text x="2" y="94">off at</text>
<text x="44" y="118">compressor: on (yellow) / off</text>
<text x="250" y="164">time</text>
<text x="44" y="70">ΔT</text>
</g>
<path d="M60,44 V86" stroke-width="1"/>
</svg>
<figcaption>Our sketch. Warming while off is slow at low load; cooling while on is slow at high load. Cycling is fastest in between.</figcaption>
</figure>

:::formula Two-position cycling rate
$N = \dfrac{Q\,(Q_c - Q)}{Q_c\,C\,\Delta T}$ cycles per second; fastest at $Q = Q_c/2$: $N_\text{max} = \dfrac{Q_c}{4C\Delta T}$
:::

Take a 7 kW split unit in an office whose air and furnishings act like $C$ = 500 kJ/K, with a 1 K differential. At half load it cycles 12.6 times an hour, on for 143 s and off for 143 s. Many compressor makers ask for no more than about six starts an hour; the differential would have to widen to 2.1 K, which occupants feel. This is why fixed-speed units **[[short-cycle|short-cycling]]** at mid load and why inverter compressors, which modulate, replaced them.

**Proportional (P) control** moves the output in proportion to the error: $u = u_0 + K_c e$. HVAC people often quote the **[[proportional band|proportional-band]]** instead, the error span that drives the output from 0 to 100 %: a 5 K band is $K_c$ = 20 %/K. Its flaw is built in. To hold a new load the valve needs a new position, and P can only give a new position if there is an error to multiply. So P settles with an **[[offset|control-offset]]**.

:::formula Offset of a proportional loop
$e_\text{ss} = \dfrac{d}{1 + K_c\,|K|}$

$d$ = how far the disturbance would move the output with the valve held still.
:::

:::skeleton Worked example: the offset left by P control
1. **Given:** the coil loop above ($|K|$ = 0.09 K/%), a 5 K proportional band. A warmer entering air would raise the supply air by 3 K with the valve held. **To find:** the offset.
2. $K_c = 100/5 = 20$ %/K; loop gain $K_c|K| = 1.8$.
3. $e_\text{ss} = 3/(1 + 1.8) =$ **1.07 K**: the supply air settles about 1 K warm.
4. **Check:** narrowing the band to 3.75 K raises the loop gain to 2.4 and cuts the offset only to 0.88 K, while bringing the loop closer to oscillation. Gain alone cannot remove offset.
:::

```ng-numerical
id: ch07-offset
title: Offset of a P loop
question: A loop has process gain $|K|$ = {{k}} K/% and a proportional band of {{pb}} K. A disturbance would shift the output by {{d}} K with the valve fixed. Find the steady offset.
var: k | 0.05 | 0.2 | 0.01
var: pb | 2 | 10 | 1
var: d | 1 | 5 | 0.5
let: L = 100/pb*k
answer: d/(1 + L)
unit: K
dp: 2
tol: 2
step: $K_c = 100/{{pb}} = {{100/pb:1}}$ %/K, loop gain $= {{L:2}}$
step: $e_\text{ss} = {{d}}/(1 + {{L:2}}) =$ **{{d/(1+L):2}} K**
```

**In one breath:** on/off control cycles fastest at half load, at $Q_c/(4C\Delta T)$, which is why fixed-speed compressors short-cycle. Proportional control is smooth but leaves an offset of $d/(1 + K_c|K|)$, and more gain only shrinks it while risking oscillation.

## PI control and tuning from one test

Add **integral action** and the controller keeps moving the output as long as any error remains, so the only place it can rest is zero error. That is the **[[PI controller|pid-controller]]**:

:::formula PI and PID control laws
$u = K_c\left(e + \dfrac{1}{\tau_I}\displaystyle\int e\,dt\right)$

$\tau_I$ = integral (reset) time, s. PID adds $K_c\tau_D\,de/dt$.
:::

Derivative action anticipates by the slope of the error, but HVAC sensors are noisy and most loops have small $\theta/\tau$, so PID is seldom worth it; PI is the default. Sign matters too: our coil has negative gain, so the controller must be **direct-acting** (valve opens as the temperature rises above setpoint). A wrong action runs the valve to one end and stays there.

Tuning turns the bump test into $K_c$ and $\tau_I$. Two families are worth knowing. Ziegler and Nichols (1942) aimed for fast recovery with a quarter decay ratio; their rules are aggressive. Skogestad's SIMC rules (2003) choose a closed-loop time constant $\tau_c$, with $\tau_c = \theta$ as a safe, fast default.

:::formula SIMC PI tuning (from FOPDT)
$K_c = \dfrac{1}{|K|}\cdot\dfrac{\tau}{\tau_c + \theta}$, $\quad \tau_I = \min\left[\tau,\ 4(\tau_c + \theta)\right]$
:::

:::formula Ziegler–Nichols reaction-curve PI
$K_c = \dfrac{0.9\,\tau}{|K|\,\theta}$, $\quad \tau_I = 3.33\,\theta$
:::

:::skeleton Worked example: tuning the supply-air loop two ways
1. **Given:** $|K|$ = 0.09 K/%, $\tau$ = 120 s, $\theta$ = 25 s. **To find:** PI settings and the response to a 1 K setpoint step (we simulated both).
2. **SIMC** with $\tau_c = \theta$: $K_c = (1/0.09)(120/50) = 26.7$ %/K, a 3.75 K proportional band; $\tau_I = \min(120, 200) = 120$ s.
3. **Ziegler–Nichols:** $K_c = 0.9\times120/(0.09\times25) = 48$ %/K, a 2.1 K band; $\tau_I = 83$ s.
4. **Result:** SIMC overshoots 4 % and is within 5 % after 84 s. Ziegler–Nichols overshoots 53 % and takes 231 s.
5. **Check:** ZN's gain is 1.8 times SIMC's; a loop that rings on a setpoint step will ring every time the load changes.
:::

```ng-steps
id: ch07-tune-steps
title: From bump test to tuned loop
step: Put the loop in **manual** at a steady, typical load.
step: Step the output by **10–20 %** and log the measurement every second or two.
step: Read **$K$, $\theta$ and $\tau$** from the curve (63 % point).
step: Compute PI settings (SIMC with $\tau_c = \theta$), and set the **action** by the sign of $K$.
step: Return to **auto**, step the setpoint by a small amount and watch for overshoot; repeat the test at low load, where the gain is often higher.
```

Two practical traps wreck good tuning. **[[Integral windup|integral-windup]]**: during a morning pull-down the valve sits at 100 % with, say, a 3 K error for 10 minutes. The integral term keeps adding $K_c e\,t/\tau_I = 26.7\times3\times600/120 = 400$ % of output it cannot use, and must unwind before the valve closes, so the supply air overshoots far below setpoint. Every DDC controller needs anti-windup (stop integrating at the limits). **Sampling**: a digital controller that scans every $T_s$ seconds adds about $T_s/2$ of dead time. With a 10 s scan the effective $\theta$ is 30 s and SIMC drops $K_c$ to 22.2 %/K. A 1 s scan costs nothing; a slow network-polled loop can.

```ng-numerical
id: ch07-simc
title: SIMC PI settings
question: A bump test gives $|K|$ = {{k}} K/%, $\theta$ = {{th}} s, $\tau$ = {{tau}} s. With $\tau_c = \theta$, find the SIMC controller gain in %/K.
var: k | 0.04 | 0.2 | 0.01
var: th | 10 | 60 | 5
var: tau | 60 | 300 | 20
answer: tau/(k*2*th)
unit: %/K
dp: 1
tol: 2
step: $K_c = \dfrac{1}{ {{k}} }\cdot\dfrac{ {{tau}} }{2\times{{th}}} =$ **{{tau/(k*2*th):1}} %/K**
step: $\tau_I = \min({{tau}},\ {{8*th}})$ s
```

**In one breath:** integral action removes the offset, so PI is HVAC's default and derivative rarely earns its noise. Tune from the bump test: SIMC with $\tau_c = \theta$ gives a calm loop, Ziegler–Nichols a ringing one; add anti-windup and keep the scan short against the dead time.

## Valves and dampers: the part of the controller you buy

The controller's output passes through the valve before it reaches the process, so the valve's behaviour multiplies the loop gain. Size first. A control valve's **[[flow coefficient|flow-coefficient]]** $K_v$ is its flow in m³/h at a 1 bar drop.

:::formula Valve sizing
$Q = K_v\sqrt{\dfrac{\Delta p}{100\ \text{kPa}}}$

$Q$ m³/h of water. US $C_v \approx 1.16\,K_v$.
:::

How flow follows stroke when the pressure drop across the valve is constant is the valve's **inherent characteristic**: linear ($f = x$) or **[[equal percentage|equal-percentage]]** ($f = R^{x-1}$, rangeability $R$ about 50, so each 10 % of stroke multiplies the flow by 1.48). In a real circuit the drop is not constant: as the valve opens, the coil and pipes take more of the pump's head. **[[Valve authority|valve-authority]]** $N$ measures how much of the circuit's drop the fully open valve keeps.

:::formula Authority and installed characteristic
$N = \dfrac{\Delta p_\text{valve, open}}{\Delta p_\text{valve, open} + \Delta p_\text{rest of branch}}$

$\dfrac{q}{q_{100}} = \dfrac{f}{\sqrt{N + (1 - N)f^2}}$
:::

Why equal percentage? Because a coil is the opposite shape. At fixed air flow, our ε-NTU model of a coil (Ch 4) designed for 300 kW at a 6 K water ΔT gives 67 % of its output at 25 % water flow and 88 % at 50 %. A linear valve on that coil gives almost all the cooling in the first third of the stroke and nothing useful after: the loop gain is huge near closed and tiny near open, and no single tuning fits both. The equal-percentage curve bends the other way and the two cancel.

```ng-graph
id: ch07-installed-graph
title: Installed characteristic: flow against stroke
x: stroke | 0 | 1
y: flow fraction | 0 | 1
curve: equal percentage | pow(50, x - 1)/sqrt(N + (1 - N)*pow(50, 2*x - 2))
curve: linear | x/sqrt(N + (1 - N)*x^2)
slider: N | authority N | 0.1 | 1 | 0.05 | 0.57
preset: Good authority | N=0.57
preset: Undersized drop | N=0.15
note: Lower authority bends both curves up. A linear valve with low authority is nearly on/off; an equal-percentage valve with N about 0.5 stays close to the coil's mirror image.
```

:::skeleton Worked example: sizing a coil valve and checking its authority
1. **Given:** a 300 kW chilled-water coil, 6 K ΔT; the coil and its branch piping drop 35 kPa at design. **To find:** $K_v$, authority, and the coil output along the stroke.
2. Flow $= 300/(4.19\times6) = 11.93$ kg/s $\approx$ 43.0 m³/h.
3. For a 40 kPa valve drop, $K_v = 43.0/\sqrt{0.4} = 68$. Choose the standard 63: it drops $(43.0/63)^2\times100 = 46.5$ kPa.
4. $N = 46.5/(46.5 + 35) =$ **0.57**.
5. Equal-percentage valve, $R$ = 50, through the coil model: 19 % of the cooling at 20 % stroke, 41 % at 40 %, 70 % at 60 %, 91 % at 80 %. **Nearly linear.**
6. **Check:** a linear valve here gives 69 % of the cooling at 20 % stroke and 95 % at 60 %: most of the stroke does nothing.
:::

Dampers follow the same logic with **[[damper authority|damper-authority]]** and blade type (AHU book). A **[[pressure-independent control valve|pressure-independent-control-valve]]** holds its own authority near 1 by regulating the drop across its throttling part, which is why it is common on large variable-flow systems.

```ng-fill
id: ch07-valve-fill
title: Which choice fits?
cols: Situation | Good choice
row: Water coil, modulating | [[equal percentage, N about 0.5]]
row: Three-way mixing or bypass duty | [[linear]]
row: Large variable-flow chilled-water system | [[pressure-independent valve]]
row: Outdoor-air damper, low drop | [[opposed blades or a smaller damper]]
```

**In one breath:** size a valve by $K_v$, then check authority: the open valve should keep about half the branch's drop. An equal-percentage valve cancels a coil's concave curve, so cooling follows stroke almost linearly and one tuning fits all loads.

## Cascades, resets and networks

Real buildings stack loops. In **[[cascade control|cascade-control]]** an outer (master) loop sets the setpoint of an inner (slave) loop: the room-temperature loop on a VAV system decides the supply-air setpoint, say between 13 and 18 °C, and the supply-air loop of the coil holds it. The inner loop catches disturbances such as a jump in chilled-water temperature before the room ever sees them. The rule is speed: tune the inner loop first and make it at least three to five times faster than the outer one. A room with a time constant of 20 minutes and a coil loop that settles in under 2 minutes is comfortably apart.

Setpoints themselves move. A **reset** ties one setpoint to another variable (supply air to outdoor air or to zone demand). **[[Trim and respond|trim-and-respond]]** resets a plant setpoint from the requests of the zones: with no valves near wide open it trims the chilled-water or static-pressure setpoint toward saving energy; each request pushes it back. ASHRAE Guideline 36 publishes such sequences for air and water systems (HVAC Mastery Ch 38).

Today the loops run in direct digital controllers joined by a network. **[[BACnet|bacnet]]** (ASHRAE Standard 135, also ISO 16484-5) describes each point as an object, such as an analogue input or a binary output, so controllers from different makers can share values and schedules. A loop should close inside one controller where it can: a loop whose sensor value travels across a busy network to another controller picks up dead time that tuning cannot recover.

```ng-explain
id: ch07-why-cascade
prompt: In three lines, explain why a cascade with a fast supply-air loop handles a sudden rise in chilled-water temperature better than a single room loop driving the valve.
lines: 3
```

**In one breath:** cascades put a fast inner loop under a slow outer one, tuned inside-out and kept several times apart. Resets such as trim and respond move setpoints with demand, and BACnet lets the controllers share points, but a loop should close in one controller.

## In the Gulf

**Valves decide the ΔT, and the ΔT is billed.** Our coil shows why: a valve held wide open by an unreachable setpoint, or an oversized one near the plant, pushes 1.5 times design flow through the coil for only 4 % more cooling, and the water ΔT falls from 6 K to 4.2 K. Multiply by a building and you have low-ΔT syndrome (HVAC Mastery Ch 38). Dubai's district-cooling regulation lists a low ΔT surcharge among the charges that may be approved ([Executive Council Resolution No. 6 of 2021, Art. 12](https://dlp.dubai.gov.ae/Legislation%20Reference/2021/Executive%20Council%20Resolution%20No.%20(6)%20of%202021%20Regulating%20the%20Provision%20of%20District.html)). So two-way valves sized for authority, or pressure-independent valves, reachable setpoints and stable tuning are a money matter on a district-cooled building.

**Fresh-air units change gain with the weather.** A 100 % outdoor-air unit on the coast removes mostly moisture (Ch 6), so its coil's response to the valve is very different on a humid August afternoon and a dry January morning. Tune at the low-load end, where the loop is usually twitchiest, and control the leaving dew point or humidity ratio when the room needs dry air, not the dry bulb alone.

**On/off kit cycles in the shoulder season.** Fixed-speed packaged units are sized for 46–50 °C days, so for much of the year they run near half load, where the cycling formula peaks. Variable-speed compressors and fans, or staged capacity, keep humidity under control as well as temperature.

```ng-explain
id: ch07-gulf-dt
prompt: In three lines, explain how one coil valve stuck wide open lowers the chilled-water ΔT of the whole building and why a district-cooling customer pays for it.
lines: 3
```

**In one breath:** in the Gulf, poor valve control shows up as low ΔT, which Dubai's district-cooling rules allow providers to surcharge. Tune humid fresh-air loops at low load and control the dew point, and prefer modulating capacity over on/off kit sized for 50 °C.

## Sources for this chapter

- K.J. Åström and R.M. Murray, [*Feedback Systems: An Introduction for Scientists and Engineers*, 2nd ed.](https://www.cds.caltech.edu/~murray/amwiki/Second_Edition.html) (Princeton, 2021; free online): feedback, PI and PID, windup, sampling.
- S. Skogestad, "Simple analytic rules for model reduction and PID controller tuning", *J. Process Control* 13 (2003) 291–309: the SIMC rules.
- J.G. Ziegler and N.B. Nichols, "Optimum settings for automatic controllers", *Trans. ASME* 64 (1942) 759–768: the reaction-curve rules.
- C.P. Arora, *Refrigeration and Air Conditioning* (Tata McGraw-Hill), the controls chapter: HVAC loops, valves and dampers; S.N. Sapali (Drive → HVAC → *Sapali chapters (for ng)*): topic order.
- IEC 60534 (industrial-process control valves), public summaries: the definition of $K_v$ and inherent characteristics.
- [About BACnet](https://bacnet.org/about/) (ASHRAE SSPC 135) and the [ANSI blog on ANSI/ASHRAE 135](https://blog.ansi.org/2020/12/bacnet-building-automation-ansi-ashrae-135/): BACnet objects, the standard and its ISO 16484-5 twin.
- ASHRAE Guideline 36 and trim and respond, as cited in [HVAC Mastery Ch 38](#/hvac/hvac-mastery/ch-38).
- [Dubai Executive Council Resolution No. 6 of 2021](https://dlp.dubai.gov.ae/Legislation%20Reference/2021/Executive%20Council%20Resolution%20No.%20(6)%20of%202021%20Regulating%20the%20Provision%20of%20District.html): the low ΔT surcharge.
- Every number in this chapter (bump test, cycling, offsets, the simulated step responses, the valve and coil curves) was computed by us in python3; none is taken from the ASHRAE Handbook.
