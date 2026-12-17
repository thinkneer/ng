# Ch 0 · Before the chiller — must know

## Most-repeated board questions

No board sets this book. The problems this chapter teaches you to solve:

1. Turn a load and a temperature difference into a water flow.
2. Read a refrigerant pressure as a temperature, gauge or absolute.
3. Find superheat and subcooling from a pressure and a pipe temperature.
4. Find heat rejected, COP, kW per ton and the ideal COP.
5. Find the condenser airflow, and what hotter air does to the machine.

## Must-know lines and definitions

- **Heat carried by water:** mass flow × specific heat × temperature difference.
- **Specific heat of water:** about 4.19 kJ/(kg·K).
- **Water flow for 1200 kW at 7 K:** about 41 L/s.
- **One ton of refrigeration:** about 3.517 kW.
- **Small water temperature difference:** starves the chiller of load.
- **Saturation temperature:** the boiling temperature at a given pressure.
- **Gauge pressure:** absolute pressure minus about 1 bar.
- **R-134a at 4 °C:** about 3.4 bar absolute.
- **R-134a at 60 °C:** about 16.8 bar absolute.
- **Superheat of the suction vapour:** vapour temperature above saturation; proves no liquid reaches the compressor.
- **Subcooling of the liquid:** liquid temperature below saturation; proves a full liquid line.
- **Heat rejected by a chiller:** cooling plus compressor power.
- **Lift of a chiller:** condensing minus evaporating temperature.
- **Hotter outdoor air:** more lift, less capacity, more power.
- **Recirculated hot air:** acts exactly like a hotter day.
- **Stopped chiller pressure:** saturation pressure at its own temperature.

## Key formulas

:::formula Heat carried by water
$\dot Q = \dot m \, c_p \, \Delta T$

1200 kW at 7 K: about 41 kg/s.
:::

:::formula Ideal (Carnot) COP
$\text{COP}_{ideal} = T_{evap}/(T_{cond} - T_{evap})$

4 °C and 60 °C: about 4.9. Kelvin on top.
:::

:::formula Heat rejected
$\dot Q_{rej} = \dot Q_{evap} + P_{comp}$

1200 kW at COP 2.6: about 1660 kW.
:::

## Answer skeletons

:::skeleton Is this pressure normal?
1. Add about 1 bar to the gauge reading.
2. Look up its saturation temperature.
3. Compare with the temperature the refrigerant should be at.
:::

:::skeleton A chiller's balance
1. Water flow from load and ΔT.
2. Power from load and COP.
3. Heat rejected = load + power; airflow from its ΔT.
:::

## Quick 1-mark facts (MCQ, A–R)

- **Part of the cycle that takes power:** the compressor.
- **Where the refrigerant boils:** the evaporator, at low pressure.
- **Where the refrigerant condenses:** the condenser coil, at high pressure.
- **kW per ton from COP:** 3.517 divided by the COP.
- **Real COP against ideal:** roughly half, for a good machine.

## Mark-losing traps

:::tip Gauge or absolute
Saturation tables use absolute pressure: add about 1 bar.
:::

:::tip Heat rejected is not capacity
The condenser also throws out the compressor's power.
:::

:::tip Standing pressure is not charge
A stopped chiller reads the saturation pressure of its temperature.
:::
