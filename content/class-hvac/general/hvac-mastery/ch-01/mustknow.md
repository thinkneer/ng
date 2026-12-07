# Ch 1 · Units, energy and the first law — must know

## Most-repeated board questions

No board sets this paper: stars are our estimate of how often the idea turns up in engineering exams and on the job. ★★★ almost always · ★★ often · ★ sometimes. Marks in square brackets.

1. ★★★ Steady-flow energy equation applied to a compressor, condenser, valve or coil; find power or heat from enthalpies. [3–5]
2. ★★★ Convert capacities between TR, kW and BTU/h; gauge to absolute pressure. [1–2]
3. ★★★ Work and heat in a polytropic process; derive $W = (p_1V_1 - p_2V_2)/(n-1)$. [5]
4. ★★ First law for a closed system and for a cycle; sign conventions. [2–3]
5. ★★ Define system, control volume, property, state, process, cycle, quasi-static. [1–2]
6. ★ Why throttling is isenthalpic but not isothermal. [2]

## Must-know lines and definitions

- **Ton of refrigeration:** cooling at 12 000 BTU/h, which is 3.517 kW or 211 kJ/min.
- **British thermal unit:** heat to warm one pound of water by 1 °F, about 1.055 kJ.
- **Absolute pressure:** pressure measured from a perfect vacuum.
- **Gauge pressure:** pressure above the local atmosphere, as read on a gauge.
- **Closed system:** fixed mass; heat and work cross the boundary, matter does not.
- **Control volume:** region in space that mass flows into and out of.
- **Isolated system:** exchanges neither mass nor energy with its surroundings.
- **Intensive property:** independent of the amount of matter, such as p, T, density.
- **Extensive property:** proportional to the amount of matter, such as V, U, H.
- **Specific property:** an extensive property divided by mass, such as v, u, h.
- **Thermodynamic cycle:** a series of processes returning the system to its first state.
- **Quasi-static process:** so slow that the system passes through equilibrium states.
- **Heat and work:** energy crossing a boundary; path functions, not properties.
- **Sign convention for heat:** heat added to the system is positive.
- **Sign convention for work:** work done by the system is positive.
- **Enthalpy definition:** h = u + pv, the energy a flowing fluid carries.
- **First law, closed system:** heat added minus work done equals the rise in internal energy.
- **First law for a cycle:** net heat transfer equals net work.
- **Steady flow:** conditions at every point stay constant with time.
- **Throttling process:** enthalpy stays constant; pressure and temperature fall.

## Key formulas

:::formula Ton of refrigeration
$1\ \text{TR} = 3.517\ \text{kW} = 12\,000\ \text{BTU/h}$

Use: converting nameplate capacity. Slip: mixing cooling kW with electrical kW.
:::

:::formula Absolute pressure
$p_\text{abs} = p_\text{gauge} + p_\text{atm}$

$p_\text{atm} = 101.325$ kPa at sea level. Slip: table looked up with the gauge reading.
:::

:::formula First law for a closed system
$Q - W = \Delta U$

Q into the system +, W by the system +. Units kJ.
:::

:::formula Steady-flow energy equation
$\dot Q - \dot W = \dot m\,(h_2 - h_1)$

Kinetic and potential terms dropped. $\dot m$ in kg/s, h in kJ/kg gives kW.
:::

:::formula Sensible heat to a gas stream
$\dot Q = \dot m\,c_p\,\Delta t$

Air: $c_p = 1.005$ kJ/kg K. ΔT in K or °C (same number).
:::

:::formula Polytropic work
$W = \dfrac{p_1V_1 - p_2V_2}{n-1}$

Negative answer = work done on the gas. Not for $n = 1$.
:::

:::formula Isothermal work of an ideal gas
$W = p_1V_1\ln\dfrac{V_2}{V_1}$

The polytropic case $n = 1$.
:::

:::formula Ideal gas constants for air
$R = c_p - c_v = 0.287$ kJ/kg K

$\gamma = c_p/c_v = 1.4$
:::

## Answer skeletons

:::skeleton SFEE on one device (3 marks)
1. Sketch the device with inlet 1, outlet 2, and arrows for $\dot Q$, $\dot W$ (½)
2. State assumptions: steady flow, KE and PE negligible; adiabatic or no work as fits (½)
3. Write $\dot Q - \dot W = \dot m(h_2 - h_1)$ and reduce it for the device (1)
4. Substitute with units; box the answer in kW (1)
:::

:::skeleton Polytropic process numerical (5 marks)
1. Given / To find; convert to kPa and m³ (½)
2. $p_2 = p_1(V_1/V_2)^n$ or $T_2/T_1 = (V_1/V_2)^{n-1}$ (1)
3. $W = (p_1V_1 - p_2V_2)/(n-1)$ with sign comment (1½)
4. $\Delta U = mc_v(T_2 - T_1)$ (1)
5. $Q = W + \Delta U$; boxed answers with units (1)
:::

## Quick 1-mark facts (MCQ, A–R)

- Heat and work are path functions; p, T, U, H are point functions.
- A temperature difference is the same number in K and °C.
- Across an expansion valve $h_4 = h_3$.
- In a cycle the change of every property is zero.
- Condenser heat = evaporator heat + compressor work.
- Polytropic n = 0 and n = 1: constant pressure and isothermal.
- Polytropic n = γ and n = ∞: adiabatic and constant volume.
- For an ideal gas u and h depend only on temperature.
- Airflow conversion: 1 m³/s = 2119 cfm.
- Pressure conversions: 1 in wg = 249 Pa; 1 psi = 6.895 kPa.
- Boundary work is the area under the p–V curve.
- A PMM of the first kind breaks the first law.

## Mark-losing traps

:::tip Gauge pressure in tables
Convert to absolute before using any refrigerant table or the gas law.
:::

:::tip Celsius in the gas law
pV = mRT and Carnot COP need kelvin; differences may stay in °C.
:::

:::tip Throttling is not isothermal
Across a valve h is constant; temperature drops with pressure.
:::

:::tip Cooling kW versus electrical kW
State kWr or kWe; 1 TR is 3.517 kW of cooling, not of electricity.
:::

:::tip Sign of compressor work
Work done on the refrigerant is negative in the Q − W convention; say "input" if you keep it positive.
:::
