# Ch 1 · Units, energy and the first law

Every number on a chiller nameplate, a coil selection sheet or a site report is an energy number: kilowatts of cooling, kilopascals of pressure, kilojoules per kilogram of refrigerant. Before we can draw a refrigeration cycle or a psychrometric process, we need three tools: the units engineers actually use, a clear idea of what heat and work are, and the one law that ties them together. That law, the first law of thermodynamics, is the bookkeeping rule behind every compressor power, every coil load and every "tons of refrigeration" you will ever calculate.

:::tip You need from earlier
- Work = force × distance and kinetic energy $\tfrac12 mv^2$ (Class 11 Physics, Work, Energy and Power)
- Specific heat and $Q = mc\Delta T$ (Class 11 Physics, Thermal Properties of Matter)
- The ideal gas equation $pV = nRT$ (Class 11 Physics, Kinetic Theory; Class 11 Chemistry, States of Matter)
- Internal energy and enthalpy in chemistry (Class 11 Chemistry, Thermodynamics)
:::

## Units an HVAC engineer lives with

The SI system gives us everything we need: the kilogram, metre, second and kelvin, and from them the newton (force), the pascal (pressure, N/m²), the joule (energy, N·m) and the watt (power, J/s). In practice you will mostly write kJ, kW and kPa, because a joule and a pascal are tiny.

The trouble is that the HVAC trade grew up in feet, pounds and British thermal units, and those units are still printed on equipment all over the world. A [[BTU|british-thermal-unit]] is the heat that warms one pound of water by one degree Fahrenheit, about 1.055 kJ. The odd one out is the **[[ton of refrigeration|ton-of-refrigeration]]** (TR). It comes from the days of natural ice: one short ton (2000 lb) of ice melting over 24 hours absorbs 2000 × 144 BTU, which works out to 12 000 BTU per hour. So a "1-ton" split air conditioner removes heat at 12 000 BTU/h, which is about 3.5 kW.

:::formula Ton of refrigeration
$1\ \text{TR} = 12\,000\ \text{BTU/h}$

$1\ \text{TR} = 3.517\ \text{kW} = 211\ \text{kJ/min}$

$1\ \text{kW} = 3412\ \text{BTU/h}$
:::

A few more conversions come up every week: airflow in cubic feet per minute (1 m³/s = 2119 cfm), fan and duct pressure in inches of water gauge (1 in wg = 249 Pa), and refrigerant pressure in psi (1 psi = 6.895 kPa, 1 bar = 100 kPa).

:::skeleton Worked example: a 500 TR chiller
**Given:** a water chiller rated 500 TR.<br>
**To find:** its cooling capacity in kW and in BTU/h.<br>
**Formula:** 1 TR = 3.517 kW = 12 000 BTU/h.<br>
**Solution:** $Q = 500 \times 3.517 = 1758.5$ kW; $Q = 500 \times 12\,000 = 6\,000\,000$ BTU/h.<br>
**Answer:** $\boxed{Q \approx 1759\ \text{kW} = 6.0\times10^{6}\ \text{BTU/h}}$ (1 mark each line)
:::

:::tip On site
A chiller "kW" can mean two different things: cooling kW (kWr) or electrical input kW (kWe). A 500 TR chiller gives about 1759 kWr of cooling but may draw only about 300 kWe. Always write which one you mean.
:::

```ng-fill
id: ch01-conversions
title: Conversions you should know cold
cols: Quantity | Practical unit | SI value
row: Cooling capacity | 1 TR | [[3.517 kW]]
row: Heat rate | 1 kW | [[3412 BTU/h]]
row: Airflow | 1 m³/s | [[2119 cfm]]
row: Duct pressure | 1 in wg | [[249 Pa]]
row: Refrigerant pressure | 1 psi | [[6.895 kPa]]
row: Atmosphere | 1 atm | [[101.325 kPa]]
```

```ng-mnemonic
id: ch01-twelve-three-five
title: What is one ton of refrigeration?
trick: **12 – 3.5 – 211**: "twelve thousand, three and a half, two-eleven"
meaning: 1 TR = **12** 000 BTU/h = **3.5** kW (3.517) = **211** kJ/min.
prompt: Give 1 TR in BTU/h, kW and kJ/min.
```

```ng-numerical
id: ch01-tr-to-kw
title: Tons to kilowatts and BTU/h
question: A rooftop package unit is rated {{T}} TR. Find its cooling capacity in kW.
var: T | 5 | 60 | 5
answer: T*3.517
unit: kW
dp: 1
step: $Q = {{T}} \times 3.517$
step: $Q =$ **{{T*3.517:1}} kW** $= {{T*12}}$ thousand BTU/h
```

**In one breath:** SI units (kJ, kW, kPa) for calculation, but you must read TR, BTU/h, cfm, in wg and psi fluently. One ton of refrigeration is 12 000 BTU/h, which is 3.517 kW.

## Pressure and temperature: absolute or gauge?

A pressure gauge on a pipe compares the fluid with the air around it. It reads zero when the pipe is open to the atmosphere, even though the atmosphere itself pushes at about 101.3 kPa. That reading is the **[[gauge pressure|gauge-pressure]]**. Property tables, charts and every thermodynamic equation need the **[[absolute pressure|absolute-pressure]]**, measured from a perfect vacuum.

:::formula Absolute pressure
$p_\text{abs} = p_\text{gauge} + p_\text{atm}$

Below atmosphere: $p_\text{abs} = p_\text{atm} - p_\text{vacuum}$
:::

```ng-figure
id: ch01-pressure-levels
title: Absolute, gauge and vacuum pressure
svg:
<svg viewBox="0 0 320 200" role="img" aria-label="Pressure levels from perfect vacuum through atmospheric to a gauge reading" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M30,180 H300"/>
<path d="M30,110 H300" stroke-dasharray="5 4"/>
<path d="M60,180 V40" class="u" stroke-width="2"/><path d="M55,48 L60,38 L65,48" class="u" stroke-width="2"/>
<path d="M160,110 V40" stroke="#E0B400" stroke-width="2.5"/><path d="M155,48 L160,38 L165,48" stroke="#E0B400" stroke-width="2.5"/>
<path d="M250,110 V150"/><path d="M245,142 L250,152 L255,142"/>
<circle cx="160" cy="38" r="3" fill="currentColor"/><circle cx="250" cy="152" r="3" fill="currentColor"/>
<g fill="currentColor" stroke="none">
<text x="34" y="196">perfect vacuum (0 kPa abs)</text>
<text x="192" y="102">atmosphere ≈ 101.3 kPa</text>
<text x="20" y="28">absolute</text>
<text x="174" y="62">gauge</text>
<text x="262" y="172">vacuum</text>
</g>
</svg>
caption: Absolute pressure is measured from perfect vacuum; a gauge measures from the atmosphere, up (gauge) or down (vacuum).
part: 60, 150 | Absolute pressure | Measured from perfect vacuum; used in tables, charts and equations.
part: 160, 86 | Gauge pressure | What a manifold gauge shows: pressure above the local atmosphere.
part: 250, 130 | Vacuum reading | Pressure below atmosphere, as during evacuation of a system.
part: 110, 110 | Atmospheric line | About 101.325 kPa at sea level; lower at altitude.
```

Temperature has the same kind of trap. Equations with absolute temperature (the gas law, Carnot COP) need kelvin: $T(\text{K}) = t(^\circ\text{C}) + 273.15$. But a temperature *difference* is the same number in kelvin and in degrees Celsius, so $\Delta T = 10$ K and $\Delta t = 10\ ^\circ$C are identical. That is why coil and chiller data write "ΔT = 5.5 K".

:::tip Gauge pressure in a table
A manifold gauge on a running system reads 480 kPa. Looking up 480 kPa in a refrigerant table gives the wrong saturation temperature. Add the atmosphere first: 480 + 101.3 = 581 kPa absolute.
:::

```ng-numerical
id: ch01-gauge-to-abs
title: Gauge to absolute
question: The suction gauge of a system reads {{pg}} kPa (gauge). Atmospheric pressure is 101.3 kPa. What absolute pressure must you use in the refrigerant table?
var: pg | 150 | 900 | 10
answer: pg+101.3
unit: kPa
dp: 1
step: $p_\text{abs} = p_\text{gauge} + p_\text{atm}$
step: $p_\text{abs} = {{pg}} + 101.3 =$ **{{pg+101.3:1}} kPa**
```

**In one breath:** gauges read pressure above the atmosphere; tables need absolute pressure, so add about 101.3 kPa. Use kelvin inside equations, but a temperature difference is the same in K and °C.

## System, surroundings, state and process

Thermodynamics always starts by drawing a boundary. Whatever is inside is the **system**; everything outside is the **surroundings**. The choice of boundary is yours, and a good choice makes a problem easy.

A **closed system** has a fixed mass: energy can cross the boundary as heat or work, but matter cannot. Refrigerant sealed in a cylinder behind a piston is a closed system. An **open system**, better called a **[[control volume|control-volume]]**, lets mass flow in and out. A compressor, a condenser, a cooling coil or a whole air-handling unit is analysed as a control volume. An **isolated system** exchanges neither mass nor energy.

```ng-figure
id: ch01-closed-open
title: Closed system and control volume
svg:
<svg viewBox="0 0 330 200" role="img" aria-label="A piston-cylinder closed system beside a compressor control volume with flow in and out" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M30,50 V160 H130 V50"/>
<rect x="32" y="72" width="96" height="12" fill="currentColor" opacity="0.25"/>
<path d="M80,72 V30"/>
<rect x="34" y="86" width="92" height="72" class="u" stroke-dasharray="4 3"/>
<path d="M4,130 H26" stroke="#E0B400" stroke-width="2"/><path d="M19,125 L27,130 L19,135" stroke="#E0B400" stroke-width="2"/>
<rect x="205" y="70" width="70" height="60" rx="8"/>
<rect x="195" y="60" width="90" height="80" class="u" stroke-dasharray="4 3"/>
<path d="M160,115 H205"/><path d="M197,110 L205,115 L197,120"/>
<path d="M275,85 H318"/><path d="M310,80 L318,85 L310,90"/>
<path d="M240,178 V130"/><path d="M235,138 L240,130 L245,138"/>
<g fill="currentColor" stroke="none">
<text x="88" y="30">work</text>
<text x="2" y="120" font-size="10">heat</text>
<text x="30" y="182" font-size="10">closed: fixed mass</text>
<text x="156" y="148" font-size="10">mass in</text>
<text x="287" y="76" font-size="10">mass out</text>
<text x="248" y="176" font-size="10">work in</text>
<text x="196" y="52" font-size="10">control volume</text>
</g>
</svg>
caption: Left, a closed system (fixed mass of gas under a piston). Right, a control volume drawn round a compressor: mass, heat and work all cross its boundary.
part: 80, 122 | Closed system | Fixed mass; heat and work can cross the boundary, matter cannot.
part: 110, 78 | Moving boundary | The piston lets the system do boundary work.
part: 240, 100 | Control volume | Mass flows in and out; used for every steady-flow device.
part: 178, 115 | Inlet stream | Brings mass and its enthalpy into the control volume.
```

A **property** is anything you can measure about the system at one instant: pressure, temperature, volume, mass, internal energy, enthalpy. **[[Intensive properties|intensive-property]]** (p, T, density) do not depend on how much matter there is; **[[extensive properties|extensive-property]]** (V, U, H) do. Divide an extensive property by mass and you get a *specific* property: v (m³/kg), u, h (kJ/kg). Refrigerant tables list specific properties.

The **state** is the set of properties at one moment. A **process** is a change from one state to another, and a **cycle** is a series of processes that returns to the starting state, so every property comes back to its first value. A refrigeration system runs a cycle: the refrigerant leaves the compressor, travels round and arrives back at the compressor in the same state.

A **[[quasi-static|quasi-static]]** process is carried out so slowly that the system passes through a chain of equilibrium states. Real processes are not like that, but the idealisation lets us draw the path on a p–V or p–h chart and calculate work.

```ng-compare
id: ch01-closed-vs-open
title: Closed system vs control volume
cols: Closed system | Control volume
row: Mass crosses the boundary? | No (fixed mass) | Yes (flows in and out)
row: Energy crosses as | Heat and work | Heat, work and energy carried by the flow
row: Energy equation | $Q - W = \Delta U$ | Steady-flow equation with enthalpy
row: HVAC example | Gas in a sealed cylinder, a charged system at rest | Compressor, coil, valve, fan, AHU
```

```ng-explain
id: ch01-why-control-volume
prompt: In three lines, explain why a cooling coil is analysed as a control volume and not as a closed system.
lines: 3
```

**In one breath:** draw a boundary: a closed system keeps its mass, a control volume lets mass flow through. Properties describe a state; processes change it; a cycle comes back to where it began.

## Energy, work and heat

A system stores energy as **kinetic energy** (motion), **potential energy** (height) and **[[internal energy|internal-energy]]** U, the energy of its molecules. In HVAC problems the kinetic and potential terms are usually tiny; internal energy and enthalpy do almost all the work.

**Heat** and **work** are not stored. They are energy *crossing the boundary*. Heat crosses because of a temperature difference; work is any other energy transfer, such as a turning shaft or a moving piston. Both depend on the path the process takes, so they are **[[path functions|path-function]]**, while properties like p, T and U depend only on the state.

We use the engine-builder's sign convention: **heat into the system is positive, work done by the system is positive.** A compressor needs work done *on* the refrigerant, so its work is negative in this convention; most HVAC engineers simply write "work input" and keep the magnitude positive.

```ng-mnemonic
id: ch01-sign-convention
title: Signs of heat and work
trick: "**Heat In, Work Out: both are wins**"
meaning: Heat **into** the system is **+**; work done **by** the system is **+**.
meaning: So heat rejected and work put in (a compressor) are negative.
prompt: In the usual sign convention, is work done on a gas positive or negative?
```

When gas expands against a piston, it does **[[boundary work|boundary-work]]**. For a small movement the work is pressure × change in volume, and for the whole process it is the area under the path on a p–V diagram.

:::formula Boundary work
$W = \displaystyle\int_1^2 p\,dV$

Area under the process line on a p–V diagram
:::

```ng-figure
id: ch01-pv-work
title: Boundary work is the area under the p–V curve
svg:
<svg viewBox="0 0 300 200" role="img" aria-label="Expansion from state 1 to state 2 on a p-V diagram with the area underneath shaded" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<path d="M40,20 V170 H285"/><path d="M36,28 L40,20 L44,28"/><path d="M277,166 L285,170 L277,174"/>
<path d="M70,40 C110,100 170,130 250,140 L250,170 L70,170 Z" fill="#E0B400" opacity="0.25" stroke="none"/>
<path d="M70,40 C110,100 170,130 250,140" class="u" stroke-width="2.5"/>
<circle cx="70" cy="40" r="3.5" fill="currentColor"/><circle cx="250" cy="140" r="3.5" fill="currentColor"/>
<path d="M70,40 V170" stroke-dasharray="3 3"/><path d="M250,140 V170" stroke-dasharray="3 3"/>
<g fill="currentColor" stroke="none">
<text x="18" y="22">p</text><text x="276" y="190">V</text>
<text x="78" y="36">1</text><text x="256" y="134">2</text>
<text x="66" y="186">V₁</text><text x="244" y="186">V₂</text>
<text x="132" y="160" font-size="10">W = area</text>
</g>
</svg>
caption: For expansion from 1 to 2 the gas does work equal to the shaded area; compression from 2 to 1 needs the same area of work input.
part: 160, 118 | Process path | The path is drawn because the process is assumed quasi-static.
part: 110, 150 | Area under the curve | Equals the boundary work done in the process.
part: 70, 60 | State 1 | High pressure, small volume, before expansion.
```

Two more properties appear constantly. **[[Specific heat|specific-heat]]** is the energy to warm 1 kg by 1 K: $c_v$ at constant volume and $c_p$ at constant pressure. For air, $c_p \approx 1.005$ kJ/kg K and $c_v \approx 0.718$ kJ/kg K. Their difference is the gas constant, $R = c_p - c_v = 0.287$ kJ/kg K, and their ratio is $\gamma = c_p/c_v = 1.4$.

**[[Enthalpy|enthalpy]]** is defined as $h = u + pv$. It looks artificial, but it is the property that comes out naturally whenever fluid flows: the $pv$ part is the work needed to push each kilogram into and out of a device. That is why refrigerant and moist-air charts are drawn in enthalpy, not internal energy.

:::formula Sensible heat to a flowing gas
$Q = \dot m\, c_p\, (t_2 - t_1)$

$\dot m$ in kg/s gives Q in kW
:::

```ng-numerical
id: ch01-sensible-air
title: Heating an airstream
question: An air-handling unit heats {{m}} kg/s of air from {{t1}} °C to 32 °C. Take $c_p = 1.005$ kJ/kg K. Find the heating load.
var: m | 0.5 | 4 | 0.5
var: t1 | 10 | 22 | 2
answer: m*1.005*(32-t1)
unit: kW
dp: 1
step: $Q = \dot m\,c_p\,(t_2 - t_1)$
step: $Q = {{m}} \times 1.005 \times (32 - {{t1}})$
step: $Q =$ **{{m*1.005*(32-t1):1}} kW**
```

**In one breath:** energy is stored as U (and KE, PE) but crosses boundaries only as heat or work, which depend on the path. Boundary work is the area under the p–V curve, and flowing fluids carry enthalpy $h = u + pv$.

## The first law for a closed system

Joule stirred water with falling weights and found that a fixed amount of work always produced the same temperature rise. Energy can change its form, but it cannot be created or destroyed. For a closed system this is the **first law of thermodynamics**:

:::formula First law, closed system
$Q - W = \Delta U$

For a cycle: $\oint \delta Q = \oint \delta W$
:::

Read it as a bank statement. Heat paid in, minus work paid out, equals the change in the balance (internal energy). Over a complete cycle the system returns to its starting state, so $\Delta U = 0$ and the net heat equals the net work. In a refrigerator that means: heat rejected − heat absorbed = work put in.

The first law also rules out a [[perpetual motion machine of the first kind|perpetual-motion-machine]]: a device that produces work in a cycle without any heat input.

:::skeleton Worked example: gas in a cylinder
**Given:** a gas receives 50 kJ of heat and does 20 kJ of work on a piston.<br>
**To find:** the change in internal energy.<br>
**Formula:** $Q - W = \Delta U$ (½ mark)<br>
**Solution:** $\Delta U = 50 - 20$ (½ mark)<br>
**Answer:** $\boxed{\Delta U = +30\ \text{kJ}}$, so the gas gets warmer. (1 mark)
:::

:::tip Signs in the first law
If 20 kJ of work is done *on* the gas, W = −20 kJ, and $\Delta U = Q + 20$. Write the sign first, then substitute.
:::

```ng-numerical
id: ch01-first-law-closed
title: First law with fresh numbers
question: A gas in a closed tank loses {{Q}} kJ of heat while a stirrer does {{W}} kJ of work on it. Find the change in internal energy.
var: Q | 5 | 40 | 5
var: W | 10 | 60 | 5
answer: W-Q
unit: kJ
dp: 0
step: Heat lost: $Q = -{{Q}}$ kJ; work done on the gas: $W = -{{W}}$ kJ
step: $\Delta U = Q - W = -{{Q}} - (-{{W}})$
step: $\Delta U =$ **{{W-Q}} kJ** (positive means the gas warms)
```

**In one breath:** for a closed system $Q - W = \Delta U$; over a full cycle net heat equals net work. No machine can give work out of nothing.

## Ideal-gas processes

Air and many gases at ordinary pressures behave as an **[[ideal gas|ideal-gas]]**: $pv = RT$, and their internal energy and enthalpy depend only on temperature: $\Delta u = c_v\Delta T$ and $\Delta h = c_p\Delta T$.

Almost every compression or expansion can be described by one family of paths, the **[[polytropic|polytropic]]** process $pV^n = \text{constant}$. Choosing $n$ picks the process:

- $n = 0$: constant pressure ([[isobaric]]); $W = p(V_2 - V_1)$
- $n = 1$: constant temperature ([[isothermal]]); $W = p_1V_1\ln(V_2/V_1)$
- $n = \gamma$: no heat transfer, reversible ([[adiabatic]], also called isentropic); $pV^\gamma = $ constant
- $n \to \infty$: constant volume; $W = 0$

```ng-mnemonic
id: ch01-polytropic-n
title: Which process for which n?
trick: "**0-1-γ-∞ → P-T-Q-V**: *Please Take Quick Vacations*"
meaning: n = **0** constant **P**ressure; n = **1** constant **T**emperature.
meaning: n = **γ** no heat (**Q** = 0); n = **∞** constant **V**olume.
prompt: What process does pVⁿ = constant describe when n = γ?
```

For an easy use first: air at 100 kPa is compressed polytropically from 0.10 m³ to 0.02 m³ with $n = 1.3$. Then $p_2 = 100 \times (0.10/0.02)^{1.3} = 100 \times 5^{1.3} \approx 810$ kPa. The curve is steeper than the isothermal one, because the gas heats up as it is squeezed.

```ng-graph
id: ch01-polytropic-curves
title: How the exponent n shapes a compression curve
x: v (m³/kg) | 0.2 | 1
y: p (kPa) | 0 | 1000
curve: polytropic | 100*(1/x)^n
curve: isothermal | 100/x
slider: n | exponent $n$ | 0 | 1.6 | 0.1 | 1.3
preset: constant pressure | n=0
preset: isothermal | n=1
preset: adiabatic air | n=1.4
note: Start at 100 kPa when $v = 1$ m³/kg. The higher the exponent, the steeper the curve and the more work a compressor needs.
```

Now the general work formula. Since $p = C/V^n$, integrating $\int p\,dV$ from state 1 to 2 gives:

:::formula Polytropic work
$W = \dfrac{p_1V_1 - p_2V_2}{n - 1}$

$W = \dfrac{mR(T_1 - T_2)}{n-1}$ (for $n \ne 1$)
:::

For our example, $W = (100 \times 0.10 - 810.3 \times 0.02)/0.3 = -20.7$ kJ. The minus sign says work was done *on* the air, as expected in compression.

```ng-derive
id: ch01-derive-polytropic-work
title: Derive the polytropic work
prompt: For a quasi-static process $pV^n = C$ ($n \ne 1$), show that the work done is $W = (p_1V_1 - p_2V_2)/(n-1)$.
time: 6
check: Start from $W = \int_1^2 p\,dV$ and write $p = C\,V^{-n}$ | 1
check: Integrate: $W = C\,\dfrac{V_2^{1-n} - V_1^{1-n}}{1-n}$ | 1
check: Use $C = p_1V_1^n = p_2V_2^n$ to get $\dfrac{p_2V_2 - p_1V_1}{1-n}$ | 2
check: Rearrange to $\dfrac{p_1V_1 - p_2V_2}{n-1}$ and state the sign meaning | 1
```

```ng-numerical
id: ch01-polytropic-work
title: Polytropic compression work
question: Air at 100 kPa and 0.10 m³ is compressed to {{V2}} m³ following $pV^{1.3} = $ constant. Find the final pressure and the work done.
var: V2 | 0.02 | 0.06 | 0.01
let: p2 = 100*(0.10/V2)^1.3
answer: (100*0.10 - p2*V2)/0.3
unit: kJ
dp: 1
step: $p_2 = 100 \times (0.10/{{V2}})^{1.3} = {{p2:1}}$ kPa
step: $W = \dfrac{p_1V_1 - p_2V_2}{n-1} = \dfrac{10 - {{p2*V2:3}}}{0.3}$
step: $W =$ **{{(100*0.10 - p2*V2)/0.3:1}} kJ** (negative: work done on the air)
```

**In one breath:** an ideal gas obeys $pv = RT$ and its u and h depend only on T. One family, $pV^n = C$, covers every process; its work is $(p_1V_1 - p_2V_2)/(n - 1)$.

## The steady-flow energy equation: the HVAC workhorse

Most HVAC equipment runs for hours with nothing changing at any point: the same flow, the same temperatures, the same pressures. That is **[[steady flow|steady-flow]]**. For a control volume in steady flow, mass in equals mass out, and the first law becomes the **steady-flow energy equation** (SFEE). The flowing fluid carries enthalpy (internal energy plus the flow work $pv$), kinetic energy and potential energy.

:::formula Steady-flow energy equation
$\dot Q - \dot W = \dot m\left[(h_2 - h_1) + \dfrac{V_2^2 - V_1^2}{2} + g(z_2 - z_1)\right]$

Usually: $\dot Q - \dot W = \dot m\,(h_2 - h_1)$
:::

In nearly every HVAC device the velocity and height terms are negligible, so the equation shrinks to "heat minus work equals mass flow times change in enthalpy". Then each device needs only one line:

- **Compressor** (adiabatic): $\dot W_\text{in} = \dot m\,(h_2 - h_1)$
- **Condenser, evaporator, cooling coil** (no work): $\dot Q = \dot m\,(h_\text{out} - h_\text{in})$
- **Expansion valve** (no heat, no work): $h_\text{out} = h_\text{in}$, the **[[throttling]]** process
- **Fan** (pressure rise, tiny temperature rise): $\dot W = \dot m\,(h_2 - h_1)$

```ng-steps
id: ch01-sfee-loop
title: One kilogram of refrigerant through four control volumes
svg:
<svg viewBox="0 0 320 210" role="img" aria-label="Refrigeration loop: compressor, condenser, expansion valve and evaporator with energy arrows" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">
<rect x="110" y="20" width="100" height="30" rx="4"/>
<rect x="110" y="160" width="100" height="30" rx="4"/>
<circle cx="270" cy="105" r="22"/>
<path d="M40,95 L60,105 L40,115 Z M80,95 L60,105 L80,115 Z"/>
<path d="M210,175 H270 V127"/><path d="M270,83 V35 H210"/><path d="M110,35 H60 V95"/><path d="M60,115 V175 H110"/>
<g fill="currentColor" stroke="none"><text x="160" y="40" text-anchor="middle">condenser</text><text x="160" y="180" text-anchor="middle">evaporator</text><text x="270" y="109" text-anchor="middle" font-size="10">comp</text><text x="18" y="92" font-size="10">valve</text></g>
<g data-step="1"><path d="M305,105 H292" stroke="#E0B400" stroke-width="2.5"/><path d="M299,100 L292,105 L299,110" stroke="#E0B400" stroke-width="2.5"/><text x="290" y="140" fill="currentColor" stroke="none" font-size="10">W in</text></g>
<g data-step="2"><path d="M160,20 V4" class="u" stroke-width="2.5"/><path d="M155,10 L160,3 L165,10" class="u" stroke-width="2.5"/><text x="168" y="12" fill="currentColor" stroke="none" font-size="10">Q out</text></g>
<g data-step="3"><path class="flow u" d="M60,40 V95"/><text x="2" y="140" fill="currentColor" stroke="none" font-size="10">h stays same</text></g>
<g data-step="4"><path d="M160,206 V192" class="u" stroke-width="2.5"/><path d="M155,198 L160,191 L165,198" class="u" stroke-width="2.5"/><text x="168" y="206" fill="currentColor" stroke="none" font-size="10">Q in</text></g>
</svg>
step: **Compressor:** work goes in and the enthalpy rises, $\dot W_\text{in} = \dot m(h_2 - h_1)$.
step: **Condenser:** heat leaves to the outdoor air or water, $\dot Q_\text{out} = \dot m(h_2 - h_3)$.
step: **Expansion valve:** no heat, no work, so $h_4 = h_3$ while pressure and temperature fall.
step: **Evaporator:** heat comes in from the space, $\dot Q_\text{in} = \dot m(h_1 - h_4)$: this is the cooling we pay for.
```

Put numbers on it. Suppose 0.1 kg/s of refrigerant enters the compressor at $h_1 = 400$ kJ/kg and leaves at $h_2 = 430$ kJ/kg, leaves the condenser at $h_3 = 250$ kJ/kg, and passes the valve with $h_4 = 250$ kJ/kg.

:::skeleton Worked example: energy balance of a small system
**Given:** $\dot m = 0.1$ kg/s; $h_1 = 400$, $h_2 = 430$, $h_3 = h_4 = 250$ kJ/kg.<br>
**To find:** compressor power, heat rejected, cooling capacity (kW and TR).<br>
**Formula:** $\dot Q - \dot W = \dot m\,\Delta h$ for each device. (1 mark)<br>
**Solution:** $\dot W_\text{in} = 0.1(430 - 400) = 3$ kW (1 mark)<br>
$\dot Q_\text{cond} = 0.1(430 - 250) = 18$ kW (1 mark)<br>
$\dot Q_\text{evap} = 0.1(400 - 250) = 15$ kW $= 15/3.517 = 4.27$ TR (1 mark)<br>
**Check:** $\dot Q_\text{cond} = \dot Q_\text{evap} + \dot W_\text{in}$: $18 = 15 + 3$ ✓<br>
**Answer:** $\boxed{3\ \text{kW},\ 18\ \text{kW},\ 15\ \text{kW} \approx 4.3\ \text{TR}}$ (1 mark)
:::

The check line is the first law for the whole cycle: everything the condenser throws out is what the evaporator picked up plus what the compressor put in. Engineers call $\dot Q_\text{cond}/\dot Q_\text{evap}$ the heat rejection ratio; here it is 1.2.

:::tip Throttling is not isothermal
Across an expansion valve the *enthalpy* stays the same, but the temperature falls sharply as the pressure drops. Never write $T_4 = T_3$.
:::

:::tip On site
A cooling-tower or dry-cooler is always sized for the condenser heat, not the cooling capacity. For a typical chiller that is about 1.2 to 1.25 times the cooling load.
:::

```ng-numerical
id: ch01-sfee-compressor
title: Compressor power and cooling from enthalpies
question: In a refrigeration system {{m}} kg/s of refrigerant enters the compressor at 395 kJ/kg and leaves at {{h2}} kJ/kg. It leaves the condenser at 245 kJ/kg. Find the cooling capacity in kW.
var: m | 0.05 | 0.5 | 0.05
var: h2 | 420 | 445 | 5
answer: m*(395-245)
unit: kW
dp: 2
step: Valve: $h_4 = h_3 = 245$ kJ/kg
step: $\dot Q_\text{evap} = \dot m(h_1 - h_4) = {{m}} \times (395 - 245)$
step: $\dot Q_\text{evap} =$ **{{m*150:2}} kW**; compressor power $= {{m*(h2-395):2}}$ kW
```

**In one breath:** in steady flow the first law becomes $\dot Q - \dot W = \dot m\,\Delta h$. One line each gives compressor power, coil and condenser loads, and $h$ = constant across the valve.

## Where the first law stops

The first law is a perfect accountant: it tells us that 18 kW leaves the condenser if 15 kW enters the evaporator and 3 kW enters the compressor. What it cannot tell us is *direction*. It would be equally happy with heat flowing on its own from the cold room to the hot outdoors, or with all of a motor's heat turning back into shaft work. Neither happens. A refrigerator needs work precisely because heat will not flow uphill by itself, and how *little* work is possible is a question for the second law (Chapter 3).

```ng-explain
id: ch01-first-law-limits
prompt: In three lines, say what the first law can tell you about a refrigerator, and one thing it cannot.
lines: 3
```

**In one breath:** the first law balances energy but says nothing about which way a process goes or how efficient it can be. That is the job of the second law.
