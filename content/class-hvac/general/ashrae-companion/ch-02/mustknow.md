# Ch 2 · Thermodynamics and Refrigeration Cycles — must know

## Most-repeated board questions

No board sets this book. The problems this chapter teaches you to solve:

1. Find the Carnot (or Lorenz) limit for a chiller from its temperatures.
2. Work an ideal or real vapour-compression cycle from four enthalpies: effect, work, COP, flow, heat rejected.
3. Find a compressor's isentropic efficiency and discharge state from site readings.
4. Audit a chiller's lost work component by component with entropy balances.
5. Judge the gain from subcooling, an economiser or a lower condensing temperature.
6. Bound and compare a heat-driven (absorption) chiller with an electric one.

## Must-know lines and definitions

- **Steady-flow energy equation:** heat in minus work out equals mass flow times enthalpy rise.
- **Entropy generation rule:** never negative; zero only for a reversible device.
- **Carnot COP of a refrigerator:** cold temperature over lift, both in kelvin.
- **Temperature lift of a cycle:** condensing minus evaporating temperature.
- **COP cost of one kelvin of lift:** about 3–4 % near 5 °C / 40 °C.
- **Throttling in an expansion valve:** enthalpy constant, no work, no heat.
- **Refrigerating effect:** enthalpy rise of refrigerant in the evaporator, $h_1 - h_4$.
- **Subcooling the condenser liquid:** raises refrigerating effect with no extra work.
- **Superheat at the evaporator exit:** protects the compressor; barely changes COP for R-134a.
- **Compressor isentropic efficiency:** ideal work over actual work, same inlet and outlet pressure.
- **Exergy of energy:** the useful work it could still give in the surroundings.
- **Gouy–Stodola theorem:** lost work equals sink temperature times entropy generated.
- **Second-law efficiency of a chiller:** minimum work over actual work.
- **Lorenz cycle:** reversible cycle whose temperatures follow gliding streams.
- **Zeotropic blend glide:** boiling temperature changes along the evaporator at constant pressure.
- **Flash economiser:** two-step expansion; flash gas goes to a mid-pressure compressor port.
- **Absorption chiller driver:** heat drives the vapour out of a solution; a pump replaces the compressor.
- **Absorption chiller COP, real:** about 0.7 single-stage, about 1.4 two-stage.
- **Air-cooled condensing at Gulf peaks:** about 15 K above air, near 65 °C on a 50 °C day.

## Key formulas

:::formula Carnot COP
$COP_\text{Carnot} = \dfrac{T_L}{T_H - T_L}$

Kelvin.
:::

:::formula Cycle COP from enthalpies
$COP = \dfrac{h_1 - h_4}{h_2 - h_1}$

$h_4 = h_3$.
:::

:::formula Isentropic efficiency
$\eta_s = \dfrac{h_{2s} - h_1}{h_2 - h_1}$
:::

:::formula Lost work in a device
$\dot W_\text{lost} = T_0\,\dot S_\text{gen}$
:::

:::formula Heat-driven COP ceiling
$COP_\text{max} = \left(1 - \dfrac{T_0}{T_g}\right)\dfrac{T_c}{T_0 - T_c}$
:::

## Answer skeletons

:::skeleton Any vapour-compression cycle
1. Evaporating and condensing pressures; superheat, subcooling.
2. $h_1$, $s_1$; $h_{2s}$ at $s_1$; $h_2$ from $\eta_s$; $h_3$; $h_4 = h_3$.
3. $q_e$, $w$, COP; $\dot m = \dot Q_e/q_e$.
4. Power, heat rejected, suction volume flow.
5. Check: $q_c = q_e + w$; COP below Carnot.
:::

:::skeleton Exergy audit of a chiller
1. Reservoir temperatures $T_L$, $T_0$; $\dot W_\text{min}$.
2. Entropy balance per device: $\dot S_\text{gen}$.
3. Lost work $T_0 \dot S_\text{gen}$ each.
4. Check: minimum + losses = actual power.
5. Rank the fixes by lost work.
:::

## Quick 1-mark facts (MCQ, A–R)

- Carnot COP between 5 °C and 40 °C: 7.95.
- Ideal R-134a cycle 5/40 °C: COP 6.55, quarter flashes in the valve.
- Real R-134a chiller 5/40 °C, $\eta_s$ 0.75: COP 5.17, discharge 55.5 °C.
- Heat rejected by a chiller: cooling plus compressor power.
- Absorption ceiling at 90 °C heat, 35 °C sink: COP 1.40.
- Economiser gain at 60 °C condensing (R-134a): about 17 %.

## Mark-losing traps

:::tip Celsius in a Carnot COP
Use kelvin on top: 5 °C is 278.15 K, not 5.
:::

:::tip Valve outlet enthalpy
$h_4$ equals $h_3$, not the saturated-liquid enthalpy at the evaporator.
:::

:::tip Efficiency upside down
Isentropic efficiency puts the ideal work on top; it must be below 1.
:::

:::tip Heat COP versus electric COP
A heat COP of 0.7 and an electric COP of 5 measure different kinds of energy.
:::
