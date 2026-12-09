# Ch 5 · Fluid flow: pressure, Bernoulli and friction

Air in a duct and water in a pipe are the two blood streams of every building. A fan or a pump pushes them; friction, bends, filters and coils hold them back. Get the pressure sums right and the fan delivers its design airflow quietly; get them wrong and the far rooms stay warm while the near diffusers whistle. This chapter turns the first law of Ch 1 into the energy equation for flowing fluids, and gives the tools that every duct and pipe calculation in Ch 28, 29 and 32 is built on: continuity, Bernoulli, the three pressures, and friction.

:::tip You need from earlier
- The steady-flow energy equation and flow work $pv$ (Ch 1)
- Absolute and gauge pressure; Pa, kPa and bar (Ch 1)
- The Reynolds number, laminar and turbulent flow (Ch 4)
- Ideal-gas equation $p = \rho RT$ and logarithms (Class 11–12 Physics and Maths)
:::

## Fluid properties that matter

Two properties decide almost everything here. **Density** ρ says how much mass each cubic metre carries: water about 1000 kg/m³, air about 1.2 kg/m³ at 20 °C and sea level. Air density follows the ideal-gas law, so it falls with height and with temperature; a fan at 1500 m altitude moves the same volume but less mass, and its pressure falls in the same ratio.

**[[Viscosity|viscosity]]** μ is a fluid's resistance to sliding over itself, in Pa s. Divide by density and you get the kinematic viscosity $\nu = \mu/\rho$ in m²/s. Approximate values: air $1.5$–$1.6 \times 10^{-5}$ m²/s, water at 20 °C $1.0 \times 10^{-6}$ m²/s, chilled water at 7 °C about $1.4 \times 10^{-6}$ m²/s. Liquids get thinner when warmed; gases get thicker.

In HVAC ducts the pressure changes by a few hundred pascals in 101 325, less than 1 %, so air density hardly changes along a duct. We treat both air and water as **[[incompressible|incompressible-flow]]**: constant density. That one assumption makes every equation below simple.

:::formula Density of air
$\rho = \dfrac{p}{RT}$, $R = 287$ J/kg K

T in kelvin, p absolute. Standard air: $\rho = 1.2$ kg/m³.
:::

:::tip Standard air is a label
Fan curves and duct charts assume standard air, 1.2 kg/m³. At altitude or in a hot plant room correct them: fan pressure and power scale with $\rho$.
:::

```ng-numerical
id: ch05-air-density
title: Density of air at site conditions
question: Air at {{t}} °C is at an absolute pressure of {{p}} kPa (a site above sea level). Find its density.
var: t | 10 | 45 | 1
var: p | 80 | 101 | 1
answer: p*1000/(287*(t + 273.15))
unit: kg/m³
dp: 3
step: $T = {{t}} + 273.15 = {{t+273.15}}$ K
step: $\rho = \dfrac{p}{RT} = \dfrac{ {{p*1000}} }{287 \times {{t+273.15}} } =$ **{{p*1000/(287*(t + 273.15)):3}} kg/m³**
```

**In one breath:** density and viscosity are the two fluid properties that matter. Air is about 1.2 kg/m³ and water 1000; both are treated as incompressible in HVAC because duct and pipe pressures change density by under 1 %.

## Continuity: what goes in comes out

In steady flow no mass piles up inside a duct, so the mass flow is the same at every section. This is the **[[continuity equation|continuity-equation]]**. With constant density, volume flow is constant too: a smaller section must carry the same air faster.

:::formula Continuity equation
$\dot m = \rho A_1 V_1 = \rho A_2 V_2$

Incompressible: $Q = A_1V_1 = A_2V_2$
:::

Q is in m³/s; trade units are cfm (1 m³/s = 2119 cfm) and L/s (1 L/s = 2.12 cfm). Velocity in fpm: 1 m/s = 197 fpm.

<figure class="fig">
<svg viewBox="0 0 320 90" role="img" aria-label="A duct with a wide part on the left and a narrow part on the right; the arrow in the narrow part is longer" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M10,10 H130 L170,22 H310 M10,60 H130 L170,48 H310"/>
<path d="M30,35 H80 M72,30 L80,35 L72,40 M200,35 H290 M282,30 L290,35 L282,40" class="u" stroke-width="2"/>
<g fill="currentColor" stroke="none"><text x="30" y="82">A₁, V₁</text><text x="190" y="82">A₂, V₂ (faster)</text></g>
</svg>
<figcaption>The same airflow through a smaller section: $A_1V_1 = A_2V_2$.</figcaption>
</figure>

:::skeleton Worked example: velocity after a duct reduction
**Given:** $Q = 1.2$ m³/s in a 600 × 400 mm duct reducing to 400 × 400 mm.<br>
**To find:** velocities before and after, and Q in cfm.<br>
**Formula:** $V = Q/A$ (1 mark)<br>
**Solution:** $V_1 = 1.2/0.24 = 5.0$ m/s; $V_2 = 1.2/0.16 = 7.5$ m/s (1 mark)<br>
**Answer:** $\boxed{V_2 = 7.5\ \text{m/s} \approx 1480\ \text{fpm}}$; $Q \approx 2540$ cfm (1 mark)
:::

:::tip Millimetres squared
600 × 400 mm is 0.24 m², not 240 000. Convert each side to metres before multiplying.
:::

```ng-numerical
id: ch05-duct-velocity
title: Air velocity in a rectangular duct
question: A supply duct {{a}} mm × {{b}} mm carries {{Q}} m³/s of air. Find the air velocity.
var: a | 300 | 1000 | 50
var: b | 200 | 500 | 50
var: Q | 0.5 | 3.0 | 0.1
answer: Q/(a*b/1000000)
unit: m/s
dp: 2
step: $A = {{a/1000}} \times {{b/1000}} = {{a*b/1000000:4}}$ m²
step: $V = \dfrac{Q}{A} = \dfrac{ {{Q}} }{ {{a*b/1000000:4}} } =$ **{{Q/(a*b/1000000):2}} m/s**
```

**In one breath:** in steady flow mass in equals mass out; with constant density $Q = AV$ at every section, so velocity rises where the duct narrows. One m³/s is about 2119 cfm.

## Pressure, heads and manometers

A fluid at rest presses equally in all directions, and the pressure grows with depth: $p = \rho g h$. Turn that round and a column of liquid measures pressure. A **[[manometer|manometer]]** is a U-tube of water (or a light oil, inclined for small readings): the difference in levels h gives the pressure difference between its two legs.

:::formula Hydrostatic pressure
$\Delta p = \rho_\ell\, g\, h$

$\rho_\ell$ = manometer liquid; h = level difference in m
:::

So pressure can be written as a height of fluid, a "head". Air-side pressures are small and are quoted as mm or inches of water gauge: 1 mm wg = 9.81 Pa and 1 in wg = 249 Pa. Water-side pressures are quoted in metres of water or kPa, and in the field in psi (1 psi = 6.895 kPa; 1 ft of water = 2.99 kPa). Most of these readings are **[[gauge pressure|gauge-pressure]]**: above or below the local atmosphere.

:::skeleton Worked example: reading a filter manometer
**Given:** the manometer across a filter bank shows 12 mm of water.<br>
**To find:** the pressure drop in Pa and in wg.<br>
**Formula:** $\Delta p = \rho g h$ (1 mark)<br>
**Solution:** $\Delta p = 1000 \times 9.81 \times 0.012 = 117.7$ Pa (1 mark)<br>
**Answer:** $\boxed{\Delta p \approx 118\ \text{Pa} \approx 0.47\ \text{in wg}}$ (1 mark)
:::

:::tip On site
Filter banks carry a manometer for a reason: a clean pleated filter might read 0.3 in wg and is changed at about twice that. A reading that never rises usually means a torn filter, not a clean one.
:::

```ng-numerical
id: ch05-manometer
title: Manometer reading to pressure
question: A water manometer across a cooling coil shows a level difference of {{h}} mm. Find the pressure drop in Pa.
var: h | 5 | 40 | 1
answer: 1000*9.81*h/1000
unit: Pa
dp: 1
step: $\Delta p = \rho g h = 1000 \times 9.81 \times {{h/1000:3}}$
step: $\Delta p =$ **{{9.81*h:1}} Pa**, that is {{9.81*h/249:2}} in wg
```

**In one breath:** pressure in a fluid is $\rho g h$, so a column height measures it. Air-side pressures are read in Pa, mm wg or in wg (1 in wg = 249 Pa), water-side in m of water, kPa or psi.

## Bernoulli and the energy equation with losses

Apply the steady-flow energy equation of Ch 1 to a pipe with no heat exchange. Per kilogram, a flowing fluid carries three kinds of mechanical energy: flow work $p/\rho$, kinetic energy $V^2/2$ and potential energy $gz$. Without friction their sum stays constant along a streamline: the **[[Bernoulli equation|bernoulli-equation]]**. Divide by g and each term becomes a head in metres of the flowing fluid.

Real pipes lose head to friction ($h_L$) and gain it from a pump or fan ($H_p$). Both go into the equation:

:::formula Energy equation for a pipe or duct
$\dfrac{p_1}{\rho g} + \dfrac{V_1^2}{2g} + z_1 + H_p = \dfrac{p_2}{\rho g} + \dfrac{V_2^2}{2g} + z_2 + h_L$

Each term in metres of the flowing fluid.
:::

Rearranged for the pump, the head it must supply is the rise in static head, plus the rise in velocity head, plus the lift, plus the losses. The lost head is not destroyed energy: it becomes a tiny rise in fluid temperature, useless as pressure.

:::formula Pump and fan power
$P = \dfrac{\rho g Q H_p}{\eta} = \dfrac{Q\,\Delta p_t}{\eta}$

Q in m³/s, $\Delta p_t$ in Pa, P in W.
:::

:::skeleton Worked example: make-up water pump
**Given:** a pump lifts 5 L/s from a sump to a tank 24 m higher. Suction gauge reads +1.5 m of water; discharge is to atmosphere. $V_1 = 1.5$ m/s, $V_2 = 2.5$ m/s; losses 4.2 m; $\eta = 0.65$.<br>
**To find:** pump head and shaft power.<br>
**Formula:** $H_p = \dfrac{p_2 - p_1}{\rho g} + \dfrac{V_2^2 - V_1^2}{2g} + (z_2 - z_1) + h_L$ (1 mark)<br>
**Solution:** $H_p = (0 - 1.5) + 0.20 + 24 + 4.2 = 26.9$ m (2 marks)<br>
$P = 1000 \times 9.81 \times 0.005 \times 26.9/0.65 = 2030$ W (1 mark)<br>
**Answer:** $\boxed{H_p \approx 26.9\ \text{m},\ P \approx 2.0\ \text{kW}}$ (1 mark)
:::

```ng-derive
id: ch05-derive-energy-equation
title: Derive the energy equation for pipe flow from the SFEE
prompt: Starting from the steady-flow energy equation per kg, derive the energy equation in head form for an incompressible fluid flowing through a pipe with a pump and friction, and state each assumption.
time: 7
check: SFEE per kg: $h_1 + V_1^2/2 + gz_1 + q = h_2 + V_2^2/2 + gz_2 + w$ | 1
check: Write $h = u + p/\rho$; pump work $w = -gH_p$, no heat added | 1
check: Incompressible: friction raises u, so $(u_2 - u_1) - q = g h_L$ is the loss | 1
check: Collect terms: $p_1/\rho + V_1^2/2 + gz_1 + gH_p = p_2/\rho + V_2^2/2 + gz_2 + gh_L$ | 1
check: Divide by g to get heads in metres; with $H_p = h_L = 0$ it is Bernoulli | 1
```

```ng-numerical
id: ch05-pump-head
title: Pump head and power for a lift
question: A pump delivers {{Q}} L/s of water to a tank {{z}} m above it. Suction and discharge are both at atmospheric pressure, velocity changes are negligible, and friction losses are {{hl}} m. Pump efficiency is {{eta}}. Find the shaft power.
var: Q | 2 | 20 | 1
var: z | 10 | 40 | 1
var: hl | 2 | 8 | 0.5
var: eta | 0.55 | 0.80 | 0.05
let: H = z + hl
answer: 1000*9.81*Q/1000*H/eta/1000
unit: kW
dp: 2
step: $H_p = z + h_L = {{z}} + {{hl}} = {{H}}$ m
step: $P = \dfrac{\rho g Q H_p}{\eta} = \dfrac{1000 \times 9.81 \times {{Q/1000:3}} \times {{H}}}{ {{eta}} } =$ **{{9.81*Q*H/eta/1000:2}} kW**
```

**In one breath:** per kilogram, pressure, kinetic and potential energy plus pump head equal the same three downstream plus losses. Without pump or friction it is Bernoulli; the pump head pays for lift, pressure rise, velocity rise and friction.

## Static, velocity and total pressure

For air in a duct, elevation hardly matters, and engineers write Bernoulli in pascals. The pressure the air exerts sideways on the duct wall is its **[[static pressure|static-pressure]]** $p_s$. The pressure you would feel if you stopped the air dead, $\rho V^2/2$, is its **[[velocity pressure|velocity-pressure]]** $p_v$. Their sum is the **[[total pressure|total-pressure]]**, the air's whole mechanical energy per cubic metre.

:::formula Total, static and velocity pressure
$p_t = p_s + p_v$, $p_v = \dfrac{\rho V^2}{2}$

Standard air: $p_v = 0.6\,V^2$ Pa (V in m/s)
:::

Easy use first. Air at 10 m/s has $p_v = 0.6 \times 100 = 60$ Pa. Turn it round and a measured velocity pressure gives the velocity: $V = \sqrt{2p_v/\rho}$, or in trade units $V(\text{fpm}) = 4005\sqrt{p_v(\text{in wg})}$.

The **[[pitot tube|pitot-tube]]** does exactly that. Its nose faces the flow and reads total pressure; holes round its side read static pressure; a manometer across the two reads the difference, the velocity pressure.

```ng-figure
id: ch05-pitot
title: Pitot-static tube and manometer
svg:
<svg viewBox="0 0 340 220" role="img" aria-label="A pitot-static tube in a duct facing the airflow; its total-pressure lead goes to the right leg and its static lead to the left leg of a U-tube manometer, whose level difference is the velocity pressure" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M10,120 H330 M10,200 H330" stroke-width="2"/>
<path d="M20,160 H70 M62,155 L70,160 L62,165" class="u" stroke-width="2"/>
<path d="M100,153 H200 V50 M100,167 H214 V50 M200,50 H214"/>
<path d="M100,153 V157 M100,163 V167"/>
<path d="M104,160 H207 V30" stroke-dasharray="3 3"/>
<circle cx="140" cy="153" r="2" fill="currentColor"/><circle cx="140" cy="167" r="2" fill="currentColor"/>
<path d="M207,30 V24 H310 V80"/>
<path d="M214,70 H270 V80"/>
<path d="M264,80 V110 H316 V80 M276,80 V100 H304 V80"/>
<path d="M264,86 H276 V100 H304 V98 H316 V110 H264 Z" class="uf" opacity="0.45" stroke="none"/>
<path d="M284,86 H296 M284,98 H296 M290,86 V98" stroke="#E0B400" stroke-width="2"/>
<g fill="currentColor" stroke="none">
<text x="20" y="150">airflow</text>
<text x="232" y="16">total</text>
<text x="222" y="86">static</text>
<text x="20" y="214">duct</text>
</g>
</svg>
caption: The nose hole faces the flow and reads total pressure; the side holes read static pressure. The manometer level difference is $p_t - p_s = p_v = \rho V^2/2$.
part: 100, 160 | Nose (impact) hole | Faces upstream; the air is stopped here, so it reads total pressure $p_t$.
part: 140, 167 | Static holes | Round the side, parallel to the flow; they read static pressure $p_s$.
part: 310, 55 | Total-pressure lead | Carries $p_t$ to the manometer's right leg, pushing its liquid down.
part: 290, 92 | Manometer reading | The level difference is the velocity pressure: $V = \sqrt{2p_v/\rho}$.
```

```ng-draw
id: ch05-draw-pitot
title: Draw the pitot-static tube and its manometer
svg: ref: notes#ch05-pitot
time: 4
```

```ng-mnemonic
id: ch05-face-side-difference
title: What does each hole of a pitot tube read?
trick: "**Face = Full, Side = Static, Difference = Dynamic**"
meaning: The hole facing the flow reads total pressure; the side holes read static.
meaning: Total minus static is velocity pressure, $\rho V^2/2$.
prompt: Which pitot hole reads total pressure?
```

:::skeleton Worked example: velocity from a pitot reading
**Given:** pitot-static tube reads 9 mm of water; air density 1.2 kg/m³.<br>
**To find:** air velocity.<br>
**Formula:** $p_v = \rho_w g h$; $V = \sqrt{2p_v/\rho}$ (1 mark)<br>
**Solution:** $p_v = 1000 \times 9.81 \times 0.009 = 88.3$ Pa; $V = \sqrt{2 \times 88.3/1.2}$ (1 mark)<br>
**Answer:** $\boxed{V \approx 12.1\ \text{m/s}}$ (1 mark)
:::

:::tip On site
Velocity varies across a duct, slowest near the walls. A balancer takes a traverse, a grid of pitot readings, and averages the velocities (the square roots), not the pressures. Average the pressures and the airflow comes out high.
:::

```ng-numerical
id: ch05-pitot-velocity
title: Air velocity from a pitot reading
question: A pitot-static tube in a duct shows a velocity pressure of {{pv}} Pa. The air density is {{rho}} kg/m³. Find the air velocity.
var: pv | 10 | 200 | 5
var: rho | 1.10 | 1.25 | 0.01
answer: sqrt(2*pv/rho)
unit: m/s
dp: 2
step: $V = \sqrt{\dfrac{2p_v}{\rho}} = \sqrt{\dfrac{2 \times {{pv}}}{ {{rho}} }}$
step: $V =$ **{{sqrt(2*pv/rho):2}} m/s**, about {{197*sqrt(2*pv/rho):0}} fpm
```

**In one breath:** total pressure is static plus velocity pressure, with $p_v = \rho V^2/2 \approx 0.6V^2$ Pa for standard air. A pitot tube reads total at its nose and static at its side; the difference gives the velocity.

## Static regain

Bernoulli says that if velocity falls, static pressure must rise. In a gradually widening duct, velocity pressure turns back into static pressure: **[[static regain|static-regain]]**. Total pressure still falls a little to friction, but the static gauge downstream reads *higher* than upstream.

```ng-figure
id: ch05-diverging-duct
title: A diverging duct: velocity falls, static pressure rises
svg:
<svg viewBox="0 0 340 200" role="img" aria-label="A narrow duct widening gradually into a wide duct; long velocity arrow in the narrow part, short arrow in the wide part" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M20,85 H120 L200,60 H320 M20,135 H120 L200,160 H320" stroke-width="2"/>
<path d="M70,80 V140 M260,55 V165" stroke-dasharray="4 3"/>
<path d="M30,110 H105 M97,105 L105,110 L97,115" class="u" stroke-width="2.5"/>
<path d="M225,110 H255 M247,105 L255,110 L247,115" class="u" stroke-width="2.5"/>
<g fill="currentColor" stroke="none">
<text x="66" y="74">1</text><text x="256" y="48">2</text>
<text x="30" y="156">A₁ small, V₁ fast</text>
<text x="200" y="184">A₂ large, V₂ slow</text>
<text x="110" y="30">static pressure rises 1 → 2</text>
</g>
</svg>
caption: Continuity makes the air slow down as the duct widens; Bernoulli turns the lost velocity pressure into static pressure (regain), less a small friction loss.
part: 60, 110 | Narrow section 1 | High velocity, high velocity pressure, lower static pressure.
part: 160, 110 | Diverging transition | Gentle angle (about 7–15° each side) so the flow does not separate.
part: 280, 110 | Wide section 2 | Low velocity; static pressure higher than at 1.
```

```ng-draw
id: ch05-draw-diverging-duct
title: Draw the diverging duct and mark where static pressure rises
svg: ref: notes#ch05-diverging-duct
time: 3
```

:::formula Static regain
Ideal: $p_{s2} - p_{s1} = \dfrac{\rho}{2}(V_1^2 - V_2^2)$

Real: multiply by the regain efficiency (about 0.5–0.9).
:::

Regain is why the far end of a long supply duct can have more static pressure than the middle, and why the *static regain method* of duct design (Ch 29) slows the air after each branch so the static pressure stays nearly even.

:::skeleton Worked example: regain at a duct enlargement
**Given:** air slows from 8 m/s to 5 m/s in a gradual enlargement; $\rho = 1.2$ kg/m³; regain efficiency 70 %.<br>
**To find:** the static pressure rise.<br>
**Formula:** $\Delta p_s = \eta_R\,\dfrac{\rho}{2}(V_1^2 - V_2^2)$ (1 mark)<br>
**Solution:** ideal $= 0.6(64 - 25) = 23.4$ Pa; real $= 0.7 \times 23.4$ (1 mark)<br>
**Answer:** $\boxed{\Delta p_s \approx 16.4\ \text{Pa}}$ (1 mark)
:::

```ng-numerical
id: ch05-static-regain
title: Static regain in a gradual enlargement
question: Air ($\rho = 1.2$ kg/m³) slows from {{v1}} m/s to {{v2}} m/s in a gradual duct enlargement with a regain efficiency of {{eff}} %. Find the rise in static pressure.
var: v1 | 8 | 14 | 0.5
var: v2 | 3 | 7 | 0.5
var: eff | 50 | 90 | 5
answer: eff/100*0.6*(v1^2 - v2^2)
unit: Pa
dp: 1
step: Ideal regain $= 0.6({{v1}}^2 - {{v2}}^2) = {{0.6*(v1^2 - v2^2):1}}$ Pa
step: $\Delta p_s = {{eff/100}} \times {{0.6*(v1^2 - v2^2):1}} =$ **{{eff/100*0.6*(v1^2 - v2^2):1}} Pa**
```

**In one breath:** when a duct widens gently the air slows and velocity pressure turns into static pressure, static regain. Total pressure still falls to friction; regain efficiency is about 0.5 to 0.9.

## Laminar and turbulent flow

Slow, thick flow slides in smooth layers: **[[laminar flow|laminar-flow]]**. Fast, thin flow churns into eddies: **[[turbulent flow|turbulent-flow]]**. The **[[Reynolds number|reynolds-number]]** of Ch 4 decides which.

:::formula Reynolds number for a pipe or duct
$Re = \dfrac{\rho VD}{\mu} = \dfrac{VD}{\nu}$

Laminar below about 2300; turbulent above about 4000.
:::

Between 2300 and 4000 the flow flips between the two. Almost every HVAC duct and pipe is turbulent: air at 6 m/s in a 400 mm duct has $Re = 6 \times 0.4/(1.6 \times 10^{-5}) = 150\,000$; water at 2 m/s in a 50 mm pipe has $Re = 100\,000$. Laminar flow turns up in oil films, capillary tubes at low flow and very viscous glycol on a cold start.

```ng-compare
id: ch05-laminar-vs-turbulent
title: Laminar vs turbulent pipe flow
cols: Laminar | Turbulent
row: Reynolds number | below about 2300 | above about 4000
row: Motion | smooth layers | eddies, mixing
row: Velocity profile | parabola; peak = 2 × mean | flat; peak ≈ 1.2 × mean
row: Friction factor | $64/Re$; roughness irrelevant | depends on Re and roughness
row: Pressure drop ∝ | $V$ | about $V^{1.8}$ to $V^2$
row: In HVAC | rare (oil films, capillaries) | almost every duct and pipe
```

```ng-mnemonic
id: ch05-sixty-four
title: Laminar friction factor
trick: "**Slow and steady scores sixty-four**"
meaning: Laminar flow: $f = 64/Re$, whatever the roughness.
meaning: Turbulent flow needs Re *and* roughness (Moody chart or Swamee–Jain).
prompt: What is the Darcy friction factor in laminar flow?
```

```ng-numerical
id: ch05-reynolds
title: Is the flow laminar or turbulent?
question: Water ($\nu = {{nu}} \times 10^{-6}$ m²/s) flows at {{V}} m/s in a pipe of bore {{D}} mm. Find the Reynolds number.
var: V | 0.5 | 3 | 0.1
var: D | 15 | 150 | 5
var: nu | 0.8 | 1.5 | 0.1
answer: V*D/1000/(nu/1000000)
unit: (no unit)
dp: 0
step: $Re = \dfrac{VD}{\nu} = \dfrac{ {{V}} \times {{D/1000:3}} }{ {{nu}} \times 10^{-6} }$
step: $Re =$ **{{V*D/1000/(nu/1000000):0}}**: turbulent, since it is above 4000
```

**In one breath:** below Re ≈ 2300 flow is laminar, above about 4000 turbulent. HVAC air and water flows are almost always turbulent, with Re of order $10^5$.

## Friction loss: Darcy–Weisbach

Friction between the fluid and the wall steadily eats total pressure along a straight run. The loss grows with length and with velocity pressure, and falls with diameter. The **[[Darcy–Weisbach equation|darcy-weisbach-equation]]** puts this into one line, with a dimensionless **[[friction factor|friction-factor]]** f:

:::formula Darcy–Weisbach equation
$\Delta p_f = f\,\dfrac{L}{D}\,\dfrac{\rho V^2}{2}$

Head form: $h_f = f\,\dfrac{L}{D}\,\dfrac{V^2}{2g}$
:::

For turbulent flow f depends on Re and on the **[[relative roughness|relative-roughness]]** $\varepsilon/D$ (absolute roughness ε: drawn copper about 0.0015 mm, galvanised steel duct about 0.09 mm, commercial steel pipe about 0.045 mm). Smooth tubes follow Blasius, $f = 0.3164/Re^{0.25}$, up to Re ≈ $10^5$. The general answer is the Colebrook equation, plotted as the **[[Moody chart|moody-chart]]**; Swamee and Jain gave an explicit version accurate to about 1 %:

:::formula Swamee–Jain friction factor
$f = \dfrac{0.25}{\left[\log_{10}\left(\dfrac{\varepsilon/D}{3.7} + \dfrac{5.74}{Re^{0.9}}\right)\right]^2}$

Turbulent, $5000 < Re < 10^8$.
:::

```ng-graph
id: ch05-friction-factor-graph
title: Friction factor against Reynolds number
x: log10 Re | 3 | 8
y: Darcy friction factor f | 0 | 0.08
curve: laminar | 64/pow(10, x) + 100*max(0, x - 3.36)
curve: turbulent | 0.25/pow(log(r/3.7 + 5.74/pow(10, 0.9*x)), 2) + 100*max(0, 3.6 - x)
slider: r | relative roughness ε/D | 0 | 0.01 | 0.0001 | 0.0002
preset: Smooth copper tube | r=0
preset: Galvanised duct | r=0.0002
preset: Rough old pipe | r=0.005
note: The laminar line $64/Re$ ends near Re = 2300 (log Re ≈ 3.4). In turbulent flow f falls with Re and then levels off at a value set by roughness alone.
```

:::skeleton Worked example: friction in a round supply duct
**Given:** galvanised duct, $D = 500$ mm, $L = 30$ m, $V = 7$ m/s, $\nu = 1.6 \times 10^{-5}$ m²/s, $\varepsilon = 0.09$ mm, $\rho = 1.2$ kg/m³.<br>
**To find:** friction loss.<br>
**Formula:** Re, then f by Swamee–Jain, then $\Delta p_f = f(L/D)\rho V^2/2$ (1 mark)<br>
**Solution:** $Re = 7 \times 0.5/1.6\times10^{-5} = 218\,750$; $\varepsilon/D = 0.00018$; $f = 0.0168$ (1 mark)<br>
$\Delta p_f = 0.0168 \times 60 \times 0.6 \times 49 = 29.6$ Pa (1 mark)<br>
**Answer:** $\boxed{\Delta p_f \approx 30\ \text{Pa},\ \text{about } 1\ \text{Pa/m}}$
:::

That 1 Pa/m (0.12 in wg per 100 ft) is close to the classic duct-sizing rule: low-pressure supply ducts are often sized for about 0.8–1 Pa/m.

:::tip Darcy or Fanning?
Some books use the Fanning factor, a quarter of Darcy's: $f_D = 4f_F$, so $\Delta p = 4f_F(L/D)\rho V^2/2$. Check which one a chart or question uses; mixing them gives a loss four times wrong.
:::

```ng-mnemonic
id: ch05-darcy-four-fanning
title: Darcy vs Fanning
trick: "**Darcy is the big brother: four times Fanning**"
meaning: $f_\text{Darcy} = 4f_\text{Fanning}$. Laminar: $64/Re$ (Darcy) $= 16/Re$ (Fanning).
prompt: How is the Darcy friction factor related to the Fanning factor?
```

```ng-numerical
id: ch05-darcy-loss
title: Friction loss in a straight duct
question: Air ($\rho = 1.2$ kg/m³) flows at {{V}} m/s through {{L}} m of round duct of diameter {{D}} mm. Taking $f = {{f}}$, find the friction loss.
var: V | 3 | 12 | 0.5
var: L | 10 | 80 | 5
var: D | 200 | 800 | 50
var: f | 0.015 | 0.025 | 0.001
answer: f*L/(D/1000)*0.6*V^2
unit: Pa
dp: 1
step: $p_v = 0.6V^2 = {{0.6*V^2:1}}$ Pa; $L/D = {{L/(D/1000):1}}$
step: $\Delta p_f = f\dfrac{L}{D}p_v = {{f}} \times {{L/(D/1000):1}} \times {{0.6*V^2:1}} =$ **{{f*L/(D/1000)*0.6*V^2:1}} Pa**
```

**In one breath:** friction loss is $f(L/D)\rho V^2/2$; f is $64/Re$ in laminar flow and depends on Re and roughness in turbulent flow (Moody chart, Swamee–Jain). Low-pressure ducts lose about 1 Pa per metre.

## Rectangular ducts and equivalent diameter

Most ducts are rectangular, to fit above ceilings, so we need the round duct that behaves the same. The **[[hydraulic diameter|hydraulic-diameter]]** $D_h = 4A/P$ (four times area over wetted perimeter) is the diameter to use in Re and Darcy–Weisbach: for a rectangle $a \times b$ it is $2ab/(a+b)$. A round duct of diameter $D_h$ has the same velocity and the same friction per metre, but a smaller area, so it carries less air.

The duct-sizing question is different: which round duct carries the *same airflow* with the *same friction per metre*? That is the **[[equivalent diameter|equivalent-diameter]]** used on duct charts and ductulators.

:::formula Equivalent diameters of a rectangular duct
Same velocity and friction: $D_h = \dfrac{2ab}{a+b}$

Same flow and friction: $D_e = 1.30\,\dfrac{(ab)^{0.625}}{(a+b)^{0.25}}$
:::

The second is the Huebscher form found on duct calculators. With f taken as the same in both ducts, Darcy–Weisbach gives a close cousin, $D_e = 1.265\,[(ab)^3/(a+b)]^{1/5}$; for a 600 × 300 mm duct the two give 457 and 462 mm. Keep the aspect ratio $a/b$ below about 4: a flat duct needs more sheet metal and has more friction for the same airflow.

```ng-derive
id: ch05-derive-equivalent-diameter
title: Derive the equivalent diameter for equal flow and equal friction
prompt: Using $\Delta p/L = f\,(P/4A)\,\rho V^2/2$ with $V = Q/A$ and the same f, show that a rectangular duct $a \times b$ and a round duct of diameter D carry the same Q at the same friction per metre when $D = 1.265\,[(ab)^3/(a+b)]^{1/5}$.
time: 8
check: Hydraulic diameter $4A/P$ in Darcy: $\Delta p/L = f\,\dfrac{P}{4A}\,\dfrac{\rho Q^2}{2A^2}$ | 1
check: Same Q, f and $\Delta p/L$, so $A^3/P$ must be equal for both ducts | 1
check: Round: $A^3/P = (\pi D^2/4)^3/(\pi D) = \pi^2D^5/64$ | 1
check: Rectangle: $A^3/P = (ab)^3/[2(a+b)]$ | 1
check: Equate: $D^5 = \dfrac{32}{\pi^2}\dfrac{(ab)^3}{a+b}$, so $D = 1.265\,[(ab)^3/(a+b)]^{1/5}$ | 1
```

:::skeleton Worked example: a 600 × 300 mm duct
**Given:** $a = 0.6$ m, $b = 0.3$ m.<br>
**To find:** $D_h$ and $D_e$.<br>
**Formula:** $D_h = 2ab/(a+b)$; $D_e = 1.30(ab)^{0.625}/(a+b)^{0.25}$ (1 mark)<br>
**Solution:** $D_h = 0.36/0.9 = 0.400$ m; $D_e = 1.30 \times 0.1800^{0.625}/0.9^{0.25} = 0.457$ m (1 mark)<br>
**Answer:** $\boxed{D_h = 400\ \text{mm},\ D_e \approx 457\ \text{mm}}$ (1 mark)
:::

:::tip Which diameter where?
Use $D_h$ inside Re and Darcy–Weisbach with the rectangle's own velocity. Use $D_e$ when reading a round-duct friction chart for the same airflow. Swapping them misreads the friction.
:::

```ng-numerical
id: ch05-equivalent-diameter
title: Equivalent round duct for a rectangular duct
question: Find the equivalent diameter (same airflow, same friction) of a rectangular duct {{a}} mm × {{b}} mm.
var: a | 300 | 1200 | 50
var: b | 150 | 600 | 50
answer: 1.30*(a*b)^0.625/(a + b)^0.25
unit: mm
dp: 0
step: $ab = {{a*b}}$ mm², $a + b = {{a+b}}$ mm
step: $D_e = 1.30\,\dfrac{({{a*b}})^{0.625}}{({{a+b}})^{0.25}} =$ **{{1.30*(a*b)^0.625/(a + b)^0.25:0}} mm**
```

**In one breath:** $D_h = 4A/P$ goes into Re and Darcy–Weisbach; the equivalent diameter $1.30(ab)^{0.625}/(a+b)^{0.25}$ is the round duct with the same airflow and friction. Keep aspect ratios below about 4.

## Fitting losses: K and equivalent length

Every elbow, tee, damper, transition, grille and coil adds a **dynamic loss** on top of straight-duct friction: the flow separates, eddies form and mechanical energy turns into heat. Each fitting gets a **[[loss coefficient|loss-coefficient]]** K (also written C) that multiplies the velocity pressure.

:::formula Fitting loss
$\Delta p = K\,\dfrac{\rho V^2}{2}$

Equivalent length: $L_e = \dfrac{KD}{f}$
:::

The **[[equivalent length|equivalent-length]]** is the straight duct that would lose the same: add it to the real length and use one friction rate. A K of 0.3 in a 400 mm duct with $f = 0.02$ is worth 6 m of straight duct.

Two cases come from theory. In a **sudden enlargement** the fast jet hits slow air and its extra velocity is lost in eddies: $K = (1 - A_1/A_2)^2$ on the upstream velocity. At a **duct exit** into a room the whole velocity pressure is lost, K = 1. A sudden **contraction** loses less, because the loss happens where the jet re-expands after the vena contracta.

```ng-fill
id: ch05-k-values
title: Loss coefficients worth knowing (approximate)
cols: Fitting | K (on duct velocity)
row: Exit into a room | [[1.0]]
row: Sudden enlargement | [[$(1 - A_1/A_2)^2$ on $V_1$]]
row: Smooth round elbow, $r/D = 1.5$ | [[about 0.2]]
row: Square elbow without vanes | [[about 1.2]]
row: Square elbow with turning vanes | [[about 0.2–0.3]]
row: Bell-mouth entry | [[about 0.05]]
```

:::skeleton Worked example: a sudden enlargement
**Given:** a 300 mm round duct opens suddenly into 450 mm; $V_1 = 10$ m/s; $\rho = 1.2$ kg/m³.<br>
**To find:** the dynamic loss.<br>
**Formula:** $K = (1 - A_1/A_2)^2$, $\Delta p = K\rho V_1^2/2$ (1 mark)<br>
**Solution:** $A_1/A_2 = (300/450)^2 = 0.444$; $K = 0.309$ (1 mark)<br>
**Answer:** $\boxed{\Delta p = 0.309 \times 60 \approx 18.5\ \text{Pa}}$ (1 mark)
:::

:::tip Area ratio, not diameter ratio
$A_1/A_2 = (D_1/D_2)^2$. Using $D_1/D_2$ directly gives K = 0.11 here instead of 0.31.
:::

```ng-numerical
id: ch05-sudden-enlargement
title: Loss at a sudden enlargement
question: Air ($\rho = 1.2$ kg/m³) at {{V}} m/s in a {{d1}} mm round duct enters a {{d2}} mm duct through a sudden enlargement. Find the pressure loss.
var: V | 5 | 15 | 0.5
var: d1 | 150 | 400 | 25
var: d2 | 450 | 800 | 50
let: K = (1 - (d1/d2)^2)^2
answer: K*0.6*V^2
unit: Pa
dp: 1
step: $A_1/A_2 = ({{d1}}/{{d2}})^2 = {{(d1/d2)^2:3}}$; $K = (1 - {{(d1/d2)^2:3}})^2 = {{K:3}}$
step: $\Delta p = K \times 0.6V^2 = {{K:3}} \times {{0.6*V^2:1}} =$ **{{K*0.6*V^2:1}} Pa**
```

**In one breath:** each fitting loses $K\rho V^2/2$; its equivalent length is $KD/f$. A sudden enlargement has $K = (1 - A_1/A_2)^2$, a free exit K = 1, and turning vanes cut a square elbow's loss to a fraction.

## The system curve, fans and pumps

Add the friction of every straight run and the dynamic loss of every fitting along the longest path (the *index run*), plus the coil, filter and grille drops, and you have the pressure the fan must supply at design flow. Every one of those terms is a multiple of $V^2$, so the whole **[[system curve|system-curve]]** is a parabola through the origin:

:::formula System curve
$\Delta p = kQ^2$, so $\dfrac{\Delta p_2}{\Delta p_1} = \left(\dfrac{Q_2}{Q_1}\right)^2$

Air power $= Q\,\Delta p_t$; shaft power $= Q\,\Delta p_t/\eta$
:::

```ng-steps
id: ch05-pressure-line
title: Total and static pressure along an air system
svg:
<svg viewBox="0 0 340 220" role="img" aria-label="Pressure against position along an air path: total pressure falls below zero through the return grille and filter, jumps up at the fan, then falls along the supply duct, drops at an elbow, static rises at an enlargement, and total falls to zero at the outlet" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M20,10 V200 H330" stroke-width="1"/>
<path d="M20,120 H330" stroke-dasharray="2 3" stroke-width="0.8"/>
<path d="M232,22 H252" stroke="#E0B400" stroke-width="2.5"/><path d="M232,38 H252" class="u" stroke-width="2" stroke-dasharray="5 3"/>
<g fill="currentColor" stroke="none"><text x="24" y="20">p</text><text x="4" y="124">0</text><text x="258" y="26">total</text><text x="258" y="42">static</text><text x="90" y="214">position along the air path</text></g>
<g data-step="1"><path d="M20,120 L40,126 L60,130 L70,145 L105,150" stroke="#E0B400" stroke-width="2.5"/><path d="M20,120 L40,132 L60,136 L70,151 L105,156" class="u" stroke-width="2" stroke-dasharray="5 3"/><text x="52" y="172" fill="currentColor" stroke="none">filter</text></g>
<g data-step="2"><path d="M105,150 L110,50" stroke="#E0B400" stroke-width="2.5"/><path d="M105,156 L110,62" class="u" stroke-width="2" stroke-dasharray="5 3"/><text x="96" y="42" fill="currentColor" stroke="none">fan</text></g>
<g data-step="3"><path d="M110,50 L170,64" stroke="#E0B400" stroke-width="2.5"/><path d="M110,62 L170,76" class="u" stroke-width="2" stroke-dasharray="5 3"/></g>
<g data-step="4"><path d="M170,64 L176,74 L220,84" stroke="#E0B400" stroke-width="2.5"/><path d="M170,76 L176,86 L220,96" class="u" stroke-width="2" stroke-dasharray="5 3"/><text x="160" y="110" fill="currentColor" stroke="none">elbow</text></g>
<g data-step="5"><path d="M220,84 L230,88 L300,110" stroke="#E0B400" stroke-width="2.5"/><path d="M220,96 L230,92 L300,118" class="u" stroke-width="2" stroke-dasharray="5 3"/><text x="222" y="70" fill="currentColor" stroke="none">regain</text></g>
<g data-step="6"><path d="M300,110 L312,120" stroke="#E0B400" stroke-width="2.5"/><text x="262" y="146" fill="currentColor" stroke="none">exit loss</text></g>
</svg>
step: **Return side.** Air leaves the room (0 Pa gauge) and loses pressure through the return grille, duct and filter, so the fan inlet is below atmosphere.
step: **The fan** adds total pressure: the jump equals the fan total pressure, which pays for every loss in the system.
step: **Straight supply duct.** Total pressure falls steadily to friction; static sits below total by the velocity pressure.
step: **An elbow** adds a sudden dynamic loss, $K\rho V^2/2$, on top of the friction.
step: **A gradual enlargement.** Velocity falls, so static pressure *rises* (regain) even though total pressure keeps falling.
step: **The outlet.** Static is near zero at a free outlet; the remaining velocity pressure is lost as the jet mixes into the room (K = 1).
```

Easy use first. A system needs 250 Pa at 2 m³/s. At 2.4 m³/s (20 % more air) it needs $250 \times 1.2^2 = 360$ Pa, 44 % more. Air power at design: $2 \times 250 = 500$ W; with a fan efficiency of 0.6 the shaft needs 833 W. The fan runs where its own curve crosses the system curve (Ch 28).

```ng-graph
id: ch05-system-curve
title: System curve: pressure needed against airflow
x: airflow Q (m³/s) | 0 | 4
y: pressure needed Δp (Pa) | 0 | 800
curve: clean system | dp0*(x/q0)^2
curve: filters loaded (+40 %) | 1.4*dp0*(x/q0)^2
slider: dp0 | design pressure (Pa) | 100 | 500 | 10 | 250
slider: q0 | design airflow (m³/s) | 1 | 3 | 0.1 | 2
preset: Small AHU | dp0=250, q0=2
preset: Ducted split | dp0=120, q0=1
note: Doubling the airflow needs four times the pressure. Dirty filters make the parabola steeper, so the same fan delivers less air.
```

:::tip On site
When an AHU delivers less air than designed, measure before blaming the fan: the total static across it, the filter manometer, belt slip and closed dampers. A system with more resistance than calculated pushes the operating point up the fan curve to lower airflow.
:::

```ng-numerical
id: ch05-system-scaling
title: New pressure and fan power at a new airflow
question: A duct system needs {{dp}} Pa at {{q1}} m³/s. The airflow is raised to {{q2}} m³/s. Find the new pressure needed and the new shaft power with a fan efficiency of {{eta}}.
var: dp | 150 | 500 | 10
var: q1 | 1 | 3 | 0.1
var: q2 | 1.2 | 4 | 0.1
var: eta | 0.5 | 0.8 | 0.05
let: dp2 = dp*(q2/q1)^2
answer: q2*dp2/eta
unit: W
dp: 0
step: $\Delta p_2 = {{dp}}\left(\dfrac{ {{q2}} }{ {{q1}} }\right)^2 = {{dp2:1}}$ Pa
step: $P = \dfrac{Q\Delta p}{\eta} = \dfrac{ {{q2}} \times {{dp2:1}} }{ {{eta}} } =$ **{{q2*dp2/eta:0}} W**
```

**In one breath:** the losses along the index run, coil, filter and grilles add to the fan pressure; since each scales with $V^2$, the system curve is $\Delta p = kQ^2$. Air power is $Q\Delta p$, and shaft power divides by the fan efficiency.

## Two-phase flow, velocity limits and noise

Refrigerant lines carry liquid, vapour, or both at once. **[[Two-phase flow|two-phase-flow]]** sorts itself into patterns as the vapour fraction rises: bubbles in liquid, slugs of vapour, an annular liquid film round a vapour core, then mist. Its pressure drop is larger than that of the liquid alone at the same mass flow, because the vapour is fast and churns the liquid. In an evaporator this pressure drop lowers the saturation temperature along the circuit; in a suction riser the vapour must move fast enough (very roughly 4 m/s or more, depending on size and refrigerant) to drag oil back to the compressor. Ch 14, 15 and 17 use these ideas.

Velocity also sets noise and wear. Air noise rises steeply with velocity, roughly with its fifth or sixth power at grilles, so ducts near rooms are kept slow. Water above about 3 m/s erodes copper and hammers; below about 0.5 m/s air and dirt settle. A pump whose suction pressure falls below the water's vapour pressure boils it locally: **[[cavitation|cavitation]]**, heard as gravel in the pump and seen as pitted impellers.

```ng-fill
id: ch05-velocity-limits
title: Typical design velocities (approximate)
cols: Where | Velocity
row: Main supply duct, offices | [[about 5–8 m/s (1000–1600 fpm)]]
row: Branch duct near rooms | [[about 3–5 m/s]]
row: Chilled-water pipe | [[about 1–3 m/s]]
row: Refrigerant suction riser | [[fast enough to lift oil]]
```

```ng-explain
id: ch05-explain-velocity
prompt: In three lines, explain why HVAC designers neither make ducts and pipes very small (high velocity) nor very large (low velocity).
lines: 3
```

**In one breath:** two-phase refrigerant flow loses more pressure than liquid alone and must move fast enough in risers to return oil. Velocity limits balance noise, erosion and fan or pump energy against the cost and space of bigger ducts and pipes.
