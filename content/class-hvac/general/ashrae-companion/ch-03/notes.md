# Ch 3 · Fluid Flow

<aside class="side-note"><b>Your Handbook:</b> <a href="#/hvac/ashrae-companion/handbook/ch-03">open Fundamentals Ch 3 on this phone</a> to read it beside these notes.</aside>

Every kilowatt of cooling travels as a moving fluid: chilled water in steel, condenser water from a tower, air in a duct, refrigerant in copper. The fan and the pump pay for that travel, and the bill is set by friction at the walls, by eddies at fittings and valves, and by what happens when a flow is stopped too quickly or boils at the pump inlet. This chapter goes one level below the pressure-drop rules of thumb, to where they come from. Every number below we computed ourselves from open property data.

:::tip Three big ideas
1. **Friction is viscosity at the wall.** The fluid touching a pipe sticks to it; in laminar flow the loss follows from that alone ($f = 64/Re$), and in turbulent flow a thin viscous layer at the wall decides whether roughness counts.
2. **Every local loss is lost velocity.** A sudden expansion destroys the kinetic energy of the speed difference, $(V_1 - V_2)^2/2$; valves, meters and fittings are all variations on that eddy.
3. **Stopping or boiling a flow is the danger, not moving it.** Shut a valve faster than $2L/a$ and the pressure jumps by $\rho a \Delta V$; let the inlet pressure fall to the vapour pressure and the pump cavitates.
:::

:::tip You need from earlier
- Continuity, Bernoulli, static, velocity and total pressure, Darcy–Weisbach ([HVAC Mastery Ch 5](#/hvac/hvac-mastery/ch-05))
- The steady-flow energy equation ([Companion Ch 2](#/hvac/ashrae-companion/ch-02))
- System curves and pumps in a chilled-water plant ([HVAC Mastery Ch 38](#/hvac/hvac-mastery/ch-38))
- The IIT Kharagpur [fluid flow lesson](#/hvac/rac-iitkgp/ch-06), if you want a second telling
:::

## Viscosity, the wall and laminar flow

A fluid at a solid wall does not slip: the layer touching the pipe has the pipe's speed, zero. Further in, each layer slides over the next, and the fluid resists that sliding. For water, air and refrigerants the resistance is proportional to how fast the speed changes across the flow. Such fluids are called **Newtonian**, and the constant is the **[[viscosity]]** $\mu$.

:::formula Newton's law of viscosity
$\tau = \mu\,\dfrac{du}{dy}$

$\tau$ shear stress (Pa), $\mu$ dynamic viscosity (Pa·s), $du/dy$ the speed gradient (1/s). Kinematic viscosity $\nu = \mu/\rho$ (m²/s). Slip: mixing $\mu$ and $\nu$ in a Reynolds number.
:::

Viscosity changes a lot with temperature, and in opposite directions for liquids and gases. Water at 7 °C has $\nu = 1.43$ mm²/s; at 35 °C it is half that, 0.72 mm²/s. Air goes the other way: 15.1 mm²/s at 20 °C, 18.0 at 50 °C. A 40 % propylene-glycol mix at −5 °C has $\nu = 15.4$ mm²/s, eleven times chilled water.

When the flow is slow, or the fluid thick, the layers slide smoothly: **[[laminar flow|laminar-flow]]**. Balance the pressure force on a cylinder of fluid against the shear on its surface and the speed profile comes out a parabola, fastest at the centre (twice the mean speed) and zero at the wall. Integrate it over the pipe and the pressure drop follows.

:::formula Hagen–Poiseuille, laminar pipe flow
$\Delta p = \dfrac{32\,\mu L V}{D^2}$

$\Rightarrow\; f = \dfrac{64}{Re}$

$V$ mean speed, $Re = \rho V D/\mu$. Valid below about $Re$ = 2300. Slip: using the centre-line speed for $V$.
:::

Laminar loss is proportional to speed, not speed squared, and roughness does not enter at all.

```ng-derive
id: ch03-derive-poiseuille
title: Derive the laminar friction factor
prompt: For steady, fully developed flow in a round pipe, balance forces on a cylinder of fluid of radius $r$ and length $L$, use $\tau = -\mu\,du/dr$, and derive $u(r)$, the mean speed, $\Delta p$ and $f = 64/Re$.
time: 10
check: Force balance: $\Delta p\,\pi r^2 = \tau\,2\pi r L$, so $\tau = \Delta p\,r/(2L)$ | 1
check: Integrate with $u(R) = 0$: $u = \dfrac{\Delta p}{4\mu L}(R^2 - r^2)$ | 1
check: Mean speed $V = u_\text{max}/2 = \Delta p R^2/(8\mu L)$, so $\Delta p = 32\mu L V/D^2$ | 1
check: Set equal to $f (L/D)\rho V^2/2$: $f = 64\mu/(\rho V D) = 64/Re$ | 1
```

<figure class="fig" id="ch03-profiles">
<svg viewBox="0 0 340 200" role="img" aria-label="Our sketch of two pipes side by side. Left: laminar flow, a parabolic speed profile with arrows longest at the centre and zero at the walls. Right: turbulent flow, a nearly flat profile with a very thin layer near the wall where the speed drops to zero, and small roughness bumps on the wall" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M20,40 H160 M20,160 H160 M180,40 H320 M180,160 H320"/>
<path d="M60,40 Q140,100 60,160" class="u" stroke-width="2"/>
<path d="M60,70 H90 M60,100 H120 M60,130 H90" stroke-width="1.2"/>
<path d="M200,40 C206,44 250,46 260,52 L262,100 L260,148 C250,154 206,156 200,160" class="u" stroke-width="2"/>
<path d="M200,70 H258 M200,100 H262 M200,130 H258" stroke-width="1.2"/>
<path d="M180,160 l4,-4 l4,4 l4,-4 l4,4 l4,-4 l4,4 l4,-4 l4,4" stroke="#E0B400" stroke-width="1.5"/>
<path d="M200,45 H230" stroke="#E0B400" stroke-dasharray="2 2"/>
<g fill="currentColor" stroke="none">
<text x="40" y="22">Laminar</text>
<text x="200" y="22">Turbulent</text>
<text x="40" y="186">u = 0 at the wall</text>
<text x="200" y="186">rough wall, thin sublayer</text>
</g>
</svg>
<figcaption>Our sketch. Laminar flow is a parabola; turbulent flow is nearly flat across the core and drops to zero inside a thin viscous sublayer (yellow) at the wall.</figcaption>
</figure>

```ng-figure
id: ch03-profiles-parts
title: Two kinds of pipe flow
svg: ref: notes#ch03-profiles
caption: Tap each part: what sets the friction there?
part: 60, 58 | No-slip wall | The fluid touching the pipe does not move; shear starts here.
part: 120, 100 | Laminar centre | Twice the mean speed; the profile is a parabola.
part: 262, 74 | Turbulent core | Eddies mix momentum, so the profile is nearly flat.
part: 236, 52 | Viscous sublayer | A thin layer where viscosity still rules; about 0.1 mm thick in a chilled-water main.
part: 200, 150 | Wall roughness | Counts only when the bumps poke through the sublayer.
```

```ng-draw
id: ch03-draw-profiles
title: Draw laminar and turbulent speed profiles from memory
svg: ref: notes#ch03-profiles
time: 4
```

:::skeleton Worked example: glycol in a coil tube
1. **Given:** 40 % propylene glycol at −5 °C ($\rho$ = 1044 kg/m³, $\mu$ = 16.1 mPa·s), 15 mm tube, 0.8 m/s. **To find:** flow regime and friction loss per metre.
2. $Re = \dfrac{1044 \times 0.8 \times 0.015}{0.0161} = 780$: laminar.
3. $f = 64/780 = 0.082$
4. $\Delta p/L = \dfrac{f}{D}\,\dfrac{\rho V^2}{2} = $ **1830 Pa/m**
5. **Check:** water at 7 °C in the same tube is turbulent ($Re$ = 8400) and loses 690 Pa/m. The glycol costs 2.6 times the pumping and, being laminar, carries heat far worse (Ch 4).
:::

```ng-numerical
id: ch03-laminar-dp
title: Laminar loss per metre
question: Glycol with $\mu$ = {{mu}} mPa·s and $\rho$ = 1044 kg/m³ flows at {{v}} m/s in a 15 mm tube. Assuming laminar flow, find the friction loss per metre.
var: mu | 8 | 20 | 1
var: v | 0.3 | 1.0 | 0.1
let: dp = 32*mu/1000*v/0.015^2
answer: dp
unit: Pa/m
dp: 0
tol: 2
step: $\dfrac{\Delta p}{L} = \dfrac{32\mu V}{D^2} = \dfrac{32 \times {{mu/1000:3}} \times {{v}}}{0.015^2}$
step: $\dfrac{\Delta p}{L} =$ **{{dp:0}} Pa/m**
```

**In one breath:** fluid sticks to the wall, and viscosity resists the sliding of each layer over the next. In laminar flow that alone gives a parabolic profile and $f = 64/Re$, with loss proportional to speed and no part for roughness; cold glycol in small tubes is where HVAC meets it.

## Turbulence and the Colebrook equation

Above $Re$ of about 4000 the flow is **[[turbulent|turbulent-flow]]**: eddies carry fast fluid towards the wall and slow fluid away, which flattens the profile and steepens the speed gradient at the wall. Almost every HVAC water and air flow is turbulent. There is no clean derivation of turbulent friction. What we have is a careful fit to experiments, the **[[Colebrook equation|colebrook-equation]]** (1939), which joins the smooth-pipe and the fully rough results.

:::formula Colebrook equation
$\dfrac{1}{\sqrt f} = -2\log_{10}\!\left(\dfrac{\varepsilon/D}{3.7} + \dfrac{2.51}{Re\sqrt f}\right)$

$\varepsilon$ roughness height, $\varepsilon/D$ the [[relative roughness|relative-roughness]]. Solve by iteration (start at $f$ = 0.02). Slip: $\varepsilon$ in mm and $D$ in m.
:::

:::formula Swamee–Jain, explicit form
$f = \dfrac{0.25}{\left[\log_{10}\!\left(\dfrac{\varepsilon/D}{3.7} + \dfrac{5.74}{Re^{0.9}}\right)\right]^2}$

Within about 1 % of Colebrook for $5000 < Re < 10^8$. Haaland's form is as close.
:::

The [[Moody chart|moody-chart]] is just Colebrook drawn. Slide the roughness below and watch two regimes appear. At low $Re$ every curve hugs the smooth line. At high $Re$ each curve goes flat: friction no longer depends on $Re$, so loss goes with $V^2$.

```ng-graph
id: ch03-moody
title: Friction factor against Reynolds number
x: log10 Re | 3 | 8
y: friction factor f | 0.006 | 0.08
curve: turbulent | 0.25/pow(log(r/3.7 + 5.74/pow(10^x, 0.9)), 2)
curve: smooth | 0.25/pow(log(5.74/pow(10^x, 0.9)), 2)
curve: laminar | 64/10^x
slider: r | $\varepsilon/D$ | 0 | 0.01 | 0.0001 | 0.0002
preset: New steel DN200 | r=0.0002
preset: Old corroded DN200 | r=0.0025
note: Read the laminar line only below log Re of about 3.4, and the turbulent lines only above 3.7.
```

Why does roughness sometimes not matter? Next to the wall sits the **[[viscous sublayer|viscous-sublayer]]**, a film where eddies die out and viscosity rules again. Its thickness is about $5\nu/u^*$, where $u^* = V\sqrt{f/8}$ is the friction velocity. Bumps buried in that film do nothing; bumps that poke through shed eddies and add loss.

:::skeleton Worked example: a chilled-water main, new and old
1. **Given:** 1000 kW at 5.5 K ΔT, water at 7 °C ($\rho$ = 999.9 kg/m³, $\nu$ = 1.427 mm²/s, $c_p$ = 4.195 kJ/kg K), steel DN200, inside diameter 202.7 mm. New steel $\varepsilon$ = 0.045 mm; old corroded pipe $\varepsilon$ = 0.5 mm (our assumed value). **To find:** loss per metre, both cases.
2. $\dot m = 1000/(4.195 \times 5.5) = 43.3$ kg/s, so $Q$ = 43.3 L/s and $V = Q/A$ = 1.34 m/s.
3. $Re = 1.34 \times 0.2027/1.427\times10^{-6} = 1.91\times10^5$
4. Colebrook, new: $f$ = 0.0174, $\Delta p/L$ = **77 Pa/m**. Old: $f$ = 0.0256, **114 Pa/m**.
5. **Check:** a smooth pipe would give $f$ = 0.0158. The sublayer is about 0.11 mm thick: new steel bumps (0.045 mm) mostly hide in it, corroded ones do not. Ageing alone adds 48 % to the friction loss.
:::

```ng-numerical
id: ch03-swamee-jain
title: Friction loss in a DN200 chilled-water pipe
question: Water at 7 °C ($\nu$ = 1.427 mm²/s, $\rho$ = 999.9 kg/m³) flows at {{v}} m/s in new steel pipe of 202.7 mm bore ($\varepsilon$ = 0.045 mm). Use Swamee–Jain to find the loss per metre.
var: v | 0.6 | 2.4 | 0.1
let: re = v*0.2027/1.427e-6
let: f = 0.25/pow(log(0.045/202.7/3.7 + 5.74/pow(re, 0.9)), 2)
answer: f/0.2027*999.9*v^2/2
unit: Pa/m
dp: 1
tol: 2
step: $Re = \dfrac{VD}{\nu} = {{re:0}}$
step: $f = {{f:4}}$ (Swamee–Jain)
step: $\dfrac{\Delta p}{L} = \dfrac{f}{D}\dfrac{\rho V^2}{2} =$ **{{f/0.2027*999.9*v^2/2:1}} Pa/m**
```

```ng-mnemonic
id: ch03-sixty-four
title: Laminar friction factor
trick: **Laminar is a sixty-four: f = 64 over Re**
meaning: Only in laminar flow; above $Re$ ≈ 4000 use **Colebrook** (or Swamee–Jain), where roughness joins in.
prompt: What is the friction factor in laminar pipe flow?
```

**In one breath:** turbulent friction comes from a fitted law, Colebrook, which the Moody chart draws. Roughness counts only when it pokes through the viscous sublayer; at high $Re$ in rough pipe $f$ is constant and loss grows as $V^2$, and an old corroded main can lose half as much again as a new one.

## Local losses: what an eddy costs

Bends, tees, valves, strainers and sudden changes of section each add a loss, written as a **[[loss coefficient|loss-coefficient]]** times the velocity pressure: $\Delta p = K\rho V^2/2$. Most $K$ values are measured, but one can be worked out from first principles, and it explains the rest.

<figure class="fig" id="ch03-expansion">
<svg viewBox="0 0 340 180" role="img" aria-label="Our sketch of a sudden expansion: a narrow pipe opens abruptly into a wide pipe. A jet leaves the narrow pipe, with circulating eddies in the corners of the wide pipe. A dashed control volume runs from the step face to a section downstream where the flow fills the pipe again" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M20,70 H120 V30 H320 M20,110 H120 V150 H320" stroke-width="2"/>
<path d="M30,90 H110" class="u" stroke-width="2"/>
<path d="M104,85 L110,90 L104,95" class="u"/>
<path d="M120,70 C170,72 200,80 240,90 M120,110 C170,108 200,100 240,90" class="u" stroke-dasharray="4 3"/>
<path d="M140,48 a12,10 0 1,1 0.1,0 M140,132 a12,10 0 1,0 0.1,0" stroke="#E0B400"/>
<path d="M124,26 V154 H280 V26 Z" stroke-dasharray="3 3" stroke-width="1"/>
<path d="M260,90 H310" class="u" stroke-width="2"/>
<path d="M304,85 L310,90 L304,95" class="u"/>
<g fill="currentColor" stroke="none">
<text x="30" y="62">1: p₁, V₁, A₁</text>
<text x="246" y="174">2: p₂, V₂, A₂</text>
<text x="160" y="16">control volume</text>
</g>
</svg>
<figcaption>Our sketch. The jet leaves the small pipe, eddies (yellow) fill the corners, and pressure $p_1$ still acts on the whole step face.</figcaption>
</figure>

Take the dashed control volume. The pressure on the step face is still about $p_1$, because the jet has not yet spread. Momentum: $(p_1 - p_2)A_2 = \rho Q(V_2 - V_1)$. Energy with a loss: $p_1 + \rho V_1^2/2 = p_2 + \rho V_2^2/2 + \Delta p_\text{loss}$. Eliminate $p_1 - p_2$ and continuity does the rest.

:::formula Borda–Carnot loss, sudden expansion
$\Delta p_\text{loss} = \dfrac{\rho (V_1 - V_2)^2}{2}$

$K_1 = \left(1 - \dfrac{A_1}{A_2}\right)^2$ on $V_1$. A pipe discharging into a tank: $K = 1$. Slip: applying $K$ to the wrong velocity.
:::

```ng-derive
id: ch03-derive-borda
title: Derive the sudden-expansion loss
prompt: Using a control volume from the step face to where the flow fills the wide pipe, derive $\Delta p_\text{loss} = \rho(V_1 - V_2)^2/2$.
time: 8
check: Momentum: $(p_1 - p_2)A_2 = \rho Q (V_2 - V_1)$, with $p_1$ on the whole step face | 1
check: Energy: $p_1 - p_2 = \rho(V_2^2 - V_1^2)/2 + \Delta p_\text{loss}$ | 1
check: Use $Q = V_2 A_2$ and eliminate $p_1 - p_2$ | 1
check: Simplify to $\rho(V_1 - V_2)^2/2$ and $K_1 = (1 - A_1/A_2)^2$ | 1
```

```ng-draw
id: ch03-draw-expansion
title: Draw the sudden expansion with its control volume
svg: ref: notes#ch03-expansion
time: 4
```

A contraction loses less, because accelerating flow is stable. The jet still necks to a **[[vena contracta|vena-contracta]]** just past the edge, and the loss is the re-expansion from that neck. A rounded entry removes the neck. A valve, a strainer and an orifice are all a contraction followed by a sudden expansion, which is why their loss goes with $V^2$. In design work fittings are often turned into an [[equivalent length|equivalent-length]] of straight pipe, $L_e = KD/f$.

:::skeleton Worked example: a branch into a header
1. **Given:** a 100 mm pipe at 2.0 m/s discharges into a 300 mm header; water at 7 °C. **To find:** the loss.
2. $A_1/A_2 = (100/300)^2 = 0.111$
3. $K = (1 - 0.111)^2 = 0.790$
4. $\Delta p = 0.790 \times 999.9 \times 2.0^2/2 = $ **1.58 kPa**
5. **Check:** into an open tank ($K$ = 1) it would be 2.0 kPa, the whole velocity pressure.
:::

```ng-numerical
id: ch03-borda
title: Loss at a sudden enlargement
question: Water ($\rho$ = 1000 kg/m³) at {{v}} m/s in a {{d1}} mm pipe enters a {{d2}} mm pipe. Find the loss.
var: v | 1.0 | 3.0 | 0.5
var: d1 | 50 | 150 | 25
var: d2 | 200 | 400 | 50
let: k = (1 - (d1/d2)^2)^2
answer: k*1000*v^2/2
unit: Pa
dp: 0
tol: 2
step: $K = \left(1 - \dfrac{A_1}{A_2}\right)^2 = {{k:3}}$
step: $\Delta p = K\dfrac{\rho V_1^2}{2} =$ **{{k*1000*v^2/2:0}} Pa**
```

**In one breath:** a local loss is the kinetic energy an eddy destroys. Momentum on a sudden expansion gives $\rho(V_1 - V_2)^2/2$ exactly; valves, strainers and orifices are a neck and a re-expansion, so their loss also goes with $V^2$.

## Valves and meters: flow from a pressure drop

If a device's loss goes with $V^2$, its pressure drop measures its flow. Valve makers turn $K$ into a **[[flow coefficient|flow-coefficient]]**: $K_v$ is the water flow in m³/h that gives a 1 bar drop (the US $C_v$ is in US gal/min at 1 psi; $C_v \approx 1.16 K_v$).

:::formula Flow coefficient of a valve
$Q = K_v\sqrt{\dfrac{\Delta p}{1\ \text{bar}}}$

$Q$ in m³/h, water. Link to $K$: $K \approx 1.6\times10^9\,D^4/K_v^2$, $D$ in m. Slip: $\Delta p$ in kPa, not bar.
:::

A control valve with $K_{vs}$ = 40 passing 30 m³/h drops $(30/40)^2 = 0.56$ bar, 56 kPa. A DN65 valve body with $K_v$ = 63 is the same as $K$ = 7.2.

Flow meters use the same idea on purpose. A **[[Venturi meter|venturi-meter]]** narrows smoothly to a throat and opens slowly again, recovering most of the pressure. An **[[orifice plate|orifice-plate]]** is a sharp-edged hole: a cheap, strong signal, but most of it is lost. With diameter ratio $\beta = d/D$:

:::formula Differential-pressure flow meter
$Q = C A_t\sqrt{\dfrac{2\Delta p}{\rho(1 - \beta^4)}}$

$C$ about 0.98 for a Venturi, about 0.61 for an orifice. Slip: forgetting $1 - \beta^4$.
:::

A Venturi with a 90 mm throat in a 150 mm pipe ($\beta$ = 0.6) reading 20 kPa passes 152 m³/h. An orifice of the same size and signal passes only 95 m³/h, and keeps about $(1 - \beta^{1.9})$ of the signal as permanent loss (ISO 5167-2), here 62 %, 12 kPa. A **double-regulating balancing valve** used in [[testing and balancing|testing-adjusting-and-balancing]] is a fixed orifice with a set $K_v$ in series with a regulating valve: read the drop across the orifice, and $Q = K_v\sqrt{\Delta p}$.

```ng-compare
id: ch03-meters
title: Three ways to read flow from a pressure drop
cols: Venturi | Orifice plate
row: Coefficient | $C$ ≈ 0.98 | $C$ ≈ 0.61
row: Permanent loss | small; the cone recovers | large; most of the signal
row: Cost and size | high, long | low, a thin plate
row: Where in HVAC | large mains, plant meters | test rigs; inside balancing valves
```

```ng-numerical
id: ch03-kv
title: Pressure drop across a valve
question: A valve with $K_v$ = {{kv}} passes {{q}} m³/h of water. Find its pressure drop in kPa.
var: kv | 10 | 100 | 5
var: q | 5 | 80 | 5
answer: 100*(q/kv)^2
unit: kPa
dp: 1
tol: 2
step: $\Delta p = \left(\dfrac{Q}{K_v}\right)^2$ bar $= \left(\dfrac{ {{q}} }{ {{kv}} }\right)^2$ bar
step: $\Delta p =$ **{{100*(q/kv)^2:1}} kPa**
```

**In one breath:** a loss that grows as $V^2$ doubles as a flow meter. Valves are rated by $K_v$ (m³/h at 1 bar); Venturis recover most of their signal, orifices lose most of it, and balancing valves read flow through a fixed orifice of known $K_v$.

## Pipe networks: series, parallel and balance

Turbulent losses go with $Q^2$, so any path through a network can be written $\Delta p = RQ^2$, with $R$ a resistance. Two rules follow, much like electric circuits but with a square.

:::formula Resistances in series and in parallel
Series: $R = R_1 + R_2 + \dots$

Parallel: $\dfrac{1}{\sqrt R} = \dfrac{1}{\sqrt{R_1}} + \dfrac{1}{\sqrt{R_2}} + \dots$

Branches in parallel share one $\Delta p$; flow splits as $Q_i \propto 1/\sqrt{R_i}$.
:::

That last line is the whole balancing problem. In a direct-return riser the near coil has a short path and the far coil a long one. Say the far path needs 100 kPa at its design 10 L/s and the near path only 60 kPa. The pump must give 100 kPa for the far coil, and the near coil then sees 100 kPa too: its flow rises to $10\sqrt{100/60}$ = 12.9 L/s, 29 % over. To fix it, add 40 kPa of fixed resistance to the near branch at 10 L/s (36 m³/h): a balancing valve set to $K_v = 36/\sqrt{0.4}$ = 57. A **[[reverse-return|reverse-return]]** layout does it with pipe instead: the first coil supplied is the last returned, so every path is about the same length.

Large networks with loops have no closed answer. The **Hardy Cross** method (1936) guesses the flows, corrects each loop until the pressure drops round it sum to zero, and repeats. Every pipe-network program still does a version of that.

```ng-fill
id: ch03-network
title: Two coils on one pump
cols: Quantity | Near coil | Far coil
row: Path drop at 10 L/s | 60 kPa | [[100 kPa]]
row: Flow with no balancing, 100 kPa available | [[12.9 L/s]] | 10 L/s
row: Balancing valve drop to add | [[40 kPa]] | 0
row: Valve $K_v$ (m³/h at 1 bar) | [[57]] | none
```

**In one breath:** write each path as $\Delta p = RQ^2$; resistances add in series, and in parallel the branches share one pressure drop and split the flow as $1/\sqrt R$. A near branch overflows unless a balancing valve or a reverse-return layout gives it the far branch's resistance.

## Water hammer: stopping a flow

So far the flow has been steady. Shut a valve and the water arriving at it must stop. It cannot stop all at once along the whole pipe; it stops layer by layer, and the news travels upstream as a pressure wave at the speed of sound in the pipe, $a$. This is **[[water hammer|water-hammer]]**. A momentum balance on the slice stopped in time $dt$ gives the jump, first found by Joukowsky in 1898.

:::formula Joukowsky pressure rise
$\Delta p = \rho\,a\,\Delta V$

$a = \dfrac{\sqrt{K/\rho}}{\sqrt{1 + K D/(E e)}}$

$K$ = 2.2 GPa for water, $E$ pipe modulus, $e$ wall thickness. Full rise if the valve shuts in less than $2L/a$.
:::

A stiff pipe keeps $a$ near the 1480 m/s of free water; a soft one stretches and slows the wave. For the DN200 main at 1.34 m/s:

- **Steel** ($E$ = 200 GPa, 8.2 mm wall): $a$ = 1315 m/s, $\Delta p$ = **1770 kPa** (17.7 bar).
- **HDPE SDR 11** ($E$ ≈ 0.9 GPa): $a$ = 280 m/s, $\Delta p$ = 380 kPa.

```ng-steps
id: ch03-hammer-steps
title: One cycle of water hammer after a valve shuts
svg:
<svg viewBox="0 0 340 120" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11"><path d="M10,20 V100 H40 M40,40 H300 M40,80 H300 M300,30 V90" stroke-width="2"/><g fill="currentColor" stroke="none"><text x="12" y="14">tank</text><text x="284" y="112">valve</text></g><g data-step="1"><rect x="250" y="41" width="49" height="38" fill="#E0B400" stroke="none" opacity="0.6"/><path d="M246,60 H200 M206,55 L200,60 L206,65" class="u"/></g><g data-step="2"><rect x="41" y="41" width="258" height="38" fill="#E0B400" stroke="none" opacity="0.6"/></g><g data-step="3"><path d="M60,60 H120 M114,55 L120,60 L114,65" class="u"/></g><g data-step="4"><rect x="230" y="41" width="69" height="38" class="uf" stroke="none" opacity="0.3"/></g></svg>
step: **The valve shuts.** Water at the valve stops and is squeezed: pressure jumps by $\rho a V$ and the high-pressure front runs upstream at $a$.
step: **At time $L/a$ the whole pipe is stopped and compressed.** The tank end is still at tank pressure, so this cannot last.
step: **The pipe unloads from the tank end.** Water flows back towards the tank and a relief wave runs down to the valve.
step: **At $2L/a$ the relief reaches the valve.** Pressure now drops below normal by the same $\rho a V$; if that reaches the vapour pressure, the column separates and slams back.
```

The rule for designers is in the round trip. A 500 m steel main has $2L/a$ = 0.76 s: any closure faster than that gives the full 17.7 bar. A closure much slower than $2L/a$ gives roughly $2\rho L V/t$: 134 kPa over 10 s. Slow-closing actuators, check valves that close before the flow reverses, and soft starts on pumps are all ways of stretching $t$.

```ng-numerical
id: ch03-joukowsky
title: Water hammer in a main
question: Water flows at {{v}} m/s in a pipe whose wave speed is {{a}} m/s. A valve shuts instantly. Find the pressure rise (ρ = 1000 kg/m³).
var: v | 0.5 | 3.0 | 0.25
var: a | 300 | 1300 | 100
answer: 1000*a*v/1000
unit: kPa
dp: 0
tol: 1
step: $\Delta p = \rho a \Delta V = 1000 \times {{a}} \times {{v}}$ Pa
step: $\Delta p =$ **{{a*v:0}} kPa**
```

```ng-mnemonic
id: ch03-rho-a-v
title: Size of a water-hammer surge
trick: **Hammer = rho, a, V** ("rav")
meaning: Instant closure raises pressure by $\rho\,a\,\Delta V$; it is instant if shorter than the **round trip** $2L/a$.
prompt: What is the pressure rise when a valve shuts faster than 2L/a?
```

**In one breath:** stopping a flow sends a pressure wave up the pipe at the speed of sound; closure faster than $2L/a$ gives the full Joukowsky rise $\rho a \Delta V$, about 18 bar in a steel chilled-water main. Slow valves, soft pump stops and softer pipe cut it down.

## Cavitation and NPSH: boiling at the pump inlet

Where flow speeds up, pressure falls. At a pump's impeller eye the pressure is the lowest in the circuit. If it falls to the water's **[[vapour pressure|vapour-pressure]]**, bubbles form and then collapse as the pressure rises inside the impeller: **[[cavitation]]**. It sounds like gravel, eats the impeller and cuts the head.

The pump maker measures how much head above vapour pressure the inlet needs, **NPSH3** (the head at which the pump's head has fallen 3 %). The site must offer more: the **[[net positive suction head|net-positive-suction-head]] available**.

:::formula NPSH available
$NPSH_a = \dfrac{p_s - p_v}{\rho g} + z_s - h_{f,s}$

$p_s$ pressure on the free surface (absolute), $p_v$ vapour pressure, $z_s$ surface height above the pump centre line, $h_{f,s}$ suction losses (m). Slip: using gauge pressure.
:::

<figure class="fig" id="ch03-npsh">
<svg viewBox="0 0 340 190" role="img" aria-label="Our sketch of a cooling-tower basin with its water surface open to the atmosphere, a suction pipe running down and across through a strainer to a pump, and the height from the water surface down to the pump centre line marked" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M20,40 V110 H130 V40" stroke-width="2"/>
<path d="M22,60 H128" class="u" stroke-dasharray="5 3"/>
<path d="M130,95 H200 M130,105 H200" stroke-width="2"/>
<rect x="160" y="88" width="20" height="24" stroke="#E0B400"/>
<circle cx="250" cy="130" r="26" stroke-width="2"/>
<path d="M200,95 C220,95 230,110 236,114 M200,105 C214,105 222,118 228,124" stroke-width="2"/>
<path d="M276,126 H320 M276,134 H320" stroke-width="2"/>
<path d="M300,60 V130" stroke-dasharray="2 2"/>
<path d="M296,64 L300,58 L304,64 M296,126 L300,132 L304,126"/>
<path d="M60,30 V52" class="u"/>
<path d="M56,46 L60,52 L64,46" class="u"/>
<g fill="currentColor" stroke="none">
<text x="40" y="24">p_atm on surface</text>
<text x="306" y="98">zs</text>
<text x="148" y="80">strainer</text>
<text x="226" y="176">pump eye</text>
</g>
</svg>
<figcaption>Our sketch. Atmosphere pushes the water from the basin; the height of water helps, the suction line and strainer take some away, and vapour pressure is the floor.</figcaption>
</figure>

```ng-figure
id: ch03-npsh-parts
title: What sets NPSH available
svg: ref: notes#ch03-npsh
caption: Tap each part: does it add to or take from NPSH available?
part: 75, 72 | Free surface | Atmospheric pressure pushes the water: about 10 m of head at sea level.
part: 300, 95 | Static height $z_s$ | Water above the pump centre line adds head; a suction lift takes it away.
part: 170, 122 | Strainer | Suction loss; doubles or worse as it clogs with sand and scale.
part: 250, 150 | Pump eye | Lowest pressure in the circuit; it must stay above vapour pressure.
```

:::skeleton Worked example: a cooling-tower pump in summer
1. **Given:** basin water at 36 °C ($p_v$ = 5.95 kPa, $\rho$ = 993.7 kg/m³), barometer 99.5 kPa, surface 0.5 m above the pump centre line, suction loss 0.8 m with a clean strainer and 4.0 m with a clogged one. Pump NPSH3 = 4.5 m. **To find:** NPSH available, both cases.
2. $\dfrac{p_s - p_v}{\rho g} = \dfrac{99500 - 5950}{993.7 \times 9.807} = 9.60$ m
3. Clean: $9.60 + 0.5 - 0.8 = $ **9.3 m** (2.1 × NPSH3)
4. Clogged: $9.60 + 0.5 - 4.0 = $ **6.1 m** (1.36 × NPSH3)
5. **Check:** warming the water from 25 °C to 36 °C costs only 0.25 m of head. Vapour pressure dominates only in hot water: at 80 °C it is 47 kPa, 5 m of head.
:::

The Hydraulic Institute's guideline ANSI/HI 9.6.1 sets the margin above NPSH3 by application; ask the pump maker for the NPSH3 curve at the duty flow, not only at best efficiency, because NPSH3 rises steeply at high flow.

```ng-numerical
id: ch03-npsha
title: NPSH available from a basin
question: Water at 36 °C ($p_v$ = 5.95 kPa, $\rho$ = 994 kg/m³) is drawn from a basin open to {{pa}} kPa. The surface is {{z}} m above the pump and suction losses are {{h}} m. Find NPSH available.
var: pa | 98 | 102 | 0.5
var: z | -1.0 | 2.0 | 0.5
var: h | 0.5 | 4.0 | 0.5
answer: (pa*1000 - 5950)/(994*9.807) + z - h
unit: m
dp: 2
tol: 1
step: $\dfrac{p_s - p_v}{\rho g} = {{(pa*1000-5950)/(994*9.807):2}}$ m
step: $NPSH_a = {{(pa*1000-5950)/(994*9.807):2}} + ({{z}}) - {{h}} =$ **{{(pa*1000 - 5950)/(994*9.807) + z - h:2}} m**
```

**In one breath:** cavitation is the water boiling at the pump eye. Keep NPSH available, $(p_s - p_v)/\rho g + z_s - h_{f,s}$, well above the pump's NPSH3 at the real duty; in an open cooling-tower circuit the clogged strainer is the usual thief, not the warm water.

## In the Gulf

**District cooling is fluid flow at city scale.** Dubai's largest provider reported 1.7 million RT of connected capacity from 90 plants through more than 430 km of buried pipe in 2026 ([Dubai Media Office, 14 May 2026](https://mediaoffice.ae/en/news/2026/may/14-05/empower-continues-expanding-dubais-future-ready-district-cooling-infrastructure)). At that scale the pump bill is set by this chapter. Take a 10,000 RT (35.2 MW) plant at a 9 K design ΔT (our assumption) feeding a 900 mm steel main: 0.93 m³/s at 1.46 m/s, $f$ = 0.0128, 15.2 kPa per km, about 19 kW of pumping per km at 75 % efficiency.

**Low ΔT multiplies the pumping.** If buildings return the water too cold and ΔT falls from 9 K to 6 K, the same cooling needs 1.5 times the flow. Friction grows about as $Q^2$, so pumping power grows about as $Q^3$: our main goes to 32.7 kPa per km and **3.2 times** the power. That is the fluid-flow half of [[low ΔT syndrome|low-delta-t-syndrome]] ([HVAC Mastery Ch 38](#/hvac/hvac-mastery/ch-38)).

**Big mains hammer hard.** The same 900 mm main (12.7 mm wall, our assumption) has $a$ ≈ 1110 m/s, so an instant stop from 1.46 m/s gives about 16 bar. A pump trip on a power dip is the usual cause; surge vessels and slow-closing check valves are part of every large plant.

**Hot air is thinner.** At 50 °C air is 9 % less dense than at 20 °C (1.093 against 1.205 kg/m³). A duct system that drops 800 Pa at 20 °C drops about 726 Pa at the same volume flow, but the fan also moves 9 % less mass, so 9 % less cooling for the same supply-air ΔT. Size on mass flow, not on volume.

**Warm sea, warm towers.** Average summer sea temperatures in the Gulf range from below 28 °C to above 35 °C ([Lachkar et al., *Ocean Science* 21, 2025](https://os.copernicus.org/articles/21/3241/2025/)). Seawater and tower water at 35–36 °C cost a little NPSH through vapour pressure; dust and scale in strainers cost far more. Check strainer drops after every sandstorm.

```ng-numerical
id: ch03-low-dt
title: Pumping power when ΔT falls
question: A chilled-water network is designed for a {{d1}} K ΔT and its pumps draw {{p}} kW. If ΔT falls to {{d2}} K for the same cooling, roughly what pumping power is needed (friction only, same efficiency)?
var: d1 | 8 | 10 | 0.5
var: d2 | 4 | 7 | 0.5
var: p | 100 | 500 | 50
let: r = d1/d2
answer: p*r^3
unit: kW
dp: 0
tol: 3
step: Flow ratio $= {{d1}}/{{d2}} = {{r:3}}$
step: Power ratio $\approx r^3 = {{r^3:2}}$, so **{{p*r^3:0}} kW**
```

**In one breath:** at city scale every pumping kilowatt follows from friction and $Q^3$; a falling ΔT is the most expensive fault in a district network. Big mains need surge protection, hot air carries 9 % less mass per cubic metre, and clogged strainers, not warm water, starve Gulf tower pumps.

## Sources for this chapter

- S.N. Sapali, *Refrigeration and Air Conditioning*, the fluid-flow review (Drive → HVAC → *Sapali chapters (for ng)*): topic order and depth.
- IIT Kharagpur NPTEL course, in this app as [Lesson 6: Fluid flow](#/hvac/rac-iitkgp/ch-06) (CC BY-SA): the friction-factor and loss-coefficient background.
- Y.A. Çengel and J.M. Cimbala, *Fluid Mechanics: Fundamentals and Applications*, and F.M. White, *Fluid Mechanics*: Hagen–Poiseuille, the sublayer, the sudden-expansion loss, water hammer.
- C.F. Colebrook, "Turbulent flow in pipes…", *J. Inst. Civil Engineers* 11 (1939); L.F. Moody, "Friction factors for pipe flow", *Trans. ASME* 66 (1944); P.K. Swamee and A.K. Jain, *J. Hydraulics Division* 102 (1976): the friction laws, with new commercial steel at $\varepsilon$ = 0.045 mm.
- H. Cross, *Analysis of flow in networks of conduits or conductors*, Univ. of Illinois Bulletin 286 (1936): the loop method.
- N. Joukowsky (1898), as presented in Çengel and White: the water-hammer rise.
- ISO 5167-2: orifice plates and the permanent pressure loss approximation.
- [Hydraulic Institute, ANSI/HI 9.6.1 contents](https://pumps.org/wp-content/uploads/2025/01/ANSIHI-9.6.1-C118-TOC-2024.pdf): NPSH margin by application (the margins themselves are in the standard).
- [CoolProp](https://coolprop.org) (version 8.1, I.H. Bell et al.): water, air and propylene-glycol properties, computed by us.
- [Dubai Media Office, Empower, 14 May 2026](https://mediaoffice.ae/en/news/2026/may/14-05/empower-continues-expanding-dubais-future-ready-district-cooling-infrastructure): capacity, plants, network length.
- [Z. Lachkar et al., *Ocean Science* 21 (2025)](https://os.copernicus.org/articles/21/3241/2025/): Gulf summer sea surface temperatures.
- Every number in this chapter was computed by us in python3; none is taken from the ASHRAE Handbook.
