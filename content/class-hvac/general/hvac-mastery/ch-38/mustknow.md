# Ch 38 · Chilled-water plants — must know

## Most-repeated board questions

No board sets this book. The problems this chapter teaches you to solve:

1. Find chilled-water flow from load and ΔT, and whole-plant kW/TR from four meters.
2. Read a decoupler: surplus or deficit, and the supply temperature after mixing.
3. Lay out primary–secondary and variable primary flow, with the VPF duties.
4. Size pump power at part flow with a control head, not the cube law.
5. Trace low ΔT syndrome from flow arithmetic to its causes in the building.
6. Size chilled-water or ice storage and a load-levelling chiller plant.
7. Judge a supply reset, condenser-water setpoint or staging change by total plant power.

## Must-know lines and definitions

- **Chilled-water energy balance:** cooling equals mass flow times $c_p$ times ΔT.
- **Flow at an 8 K ΔT:** about 105 L/s per 1000 TR.
- **Whole-plant kW/TR:** chillers plus CHW pumps, CW pumps and tower fans, over cooling.
- **Primary–secondary pumping:** constant primary pumps per chiller, variable secondary pumps for the building.
- **Decoupler role:** carries the difference between primary and secondary flow.
- **Decoupler flow supply to return:** surplus; only wasted pumping.
- **Decoupler flow return to supply:** deficit; warm water mixes into the coils' supply.
- **Variable primary flow:** one set of variable-speed pumps through chillers and building.
- **Minimum-flow bypass:** keeps running chillers above their minimum evaporator flow at low load.
- **VPF staging risk:** opening a second chiller's valve halves the first chiller's flow.
- **Affinity laws:** flow with speed, head with speed squared, power with speed cubed.
- **Control head:** the DP setpoint the pump must hold even at low flow.
- **DP sensor location:** near the most remote coil, so the control head stays small.
- **ASHRAE 90.1 pump limit:** at most 30 % of design power at 50 % flow.
- **Low ΔT syndrome:** building returns water too little warmer than supply; more flow, more machines.
- **Pressure-independent control valve:** holds a coil's set flow whatever the pressure around it.
- **Chilled-water storage density:** about 34 kJ/kg at an 8 K ΔT.
- **Ice storage density:** about 334 kJ/kg, roughly ten times chilled water.
- **Tank thermocline:** thin mixed layer between warm and cold water in a stratified tank.
- **Load-levelling chiller size:** daily TR-h divided by 24 hours.
- **Trim and respond:** resets a setpoint from the number of zones requesting more.

## Key formulas

:::formula Cooling carried by chilled water
$\dot Q = \dot m\,c_p\,\Delta T$

kW, kg/s, $c_p$ = 4.19 kJ/kg K, K.
:::

:::formula Mixed supply with deficit flow
$T_s = \dfrac{\dot m_p T_\text{ch} + (\dot m_s - \dot m_p)T_r}{\dot m_s}$
:::

:::formula Pump shaft power
$P = \dfrac{\rho g H Q}{\eta}$

W, with $H$ in m and $Q$ in m³/s.
:::

:::formula Part-flow pump power with control head
$\dfrac{P}{P_d} = x\,[h_0 + (1-h_0)x^2]$

$x = Q/Q_d$, $h_0 = H_0/H_d$, constant efficiency.
:::

:::formula Chilled-water storage mass
$m = \dfrac{E}{c_p\,\Delta T\,\varepsilon}$

1 TR-h = 12 660 kJ; ε = usable fraction.
:::

## Answer skeletons

:::skeleton Diagnosing a low ΔT
1. Trend supply, return, flow and load; check sensors.
2. Flow needed at the real ΔT; chillers by load vs by flow.
3. Find bypasses and three-way valves.
4. Rank coils by return temperature; check valves, setpoints, fouling.
5. Fix, then trend the ΔT again.
:::

:::skeleton Load-levelling storage design
1. Daily TR-h from the load profile.
2. Chiller size = daily TR-h / 24.
3. Store = energy above the level over the peak hours.
4. Check the night spare refills it.
5. Tank volume or ice mass.
:::

## Quick 1-mark facts (MCQ, A–R)

- 1 TR-h = 3.517 kWh = 12 660 kJ.
- 1 m of water ≈ 9.81 kPa.
- Half speed, pure friction: one eighth of the power.
- Deficit of 30 L/s at 11 °C into 150 L/s at 5.5 °C: supply 6.4 °C.
- ASHRAE 90.1 DP setpoint: at most 110 % of what design flow needs.
- ASHRAE 90.1 supply reset: plants above 300 000 Btu/h, with exceptions.
- Guideline 36 added chilled-water plant sequences in 2021; current edition 2024.
- Guideline 22 covers chilled-water plant efficiency monitoring; current edition 2025.

## Mark-losing traps

:::tip Quoting chiller kW/TR as plant kW/TR
Add pumps and towers; they are often a fifth of the total.
:::

:::tip Cube law with a DP setpoint
The control head keeps part-flow power well above $x^3$.
:::

:::tip Colder water for a low ΔT
Over-cold supply usually lowers ΔT further; fix the coils and valves.
:::

:::tip Storage saves energy
Storage shifts the peak; ice charging often uses more energy.
:::
