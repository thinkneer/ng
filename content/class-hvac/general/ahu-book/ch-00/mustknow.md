# Ch 0 · Before the AHU — must know

## Most-repeated board questions

No board sets this book. The problems this chapter teaches you to solve:

1. Turn a volume flow into a mass flow at any temperature.
2. Find enthalpy and dew point of moist air.
3. Work out a coil's load and condensate.
4. Decide whether a surface will sweat.
5. Predict what a fan does when resistance or speed changes.

## Must-know lines and definitions

- **Air density at 12 °C:** about 1.24 kg/m³ at sea level.
- **Air density at 46 °C:** about 1.11 kg/m³ at sea level.
- **Mass flow of air:** density times volume flow.
- **Humidity ratio w:** kilograms of water per kilogram of dry air.
- **Relative humidity:** how near the air is to saturation, in %.
- **Dew point:** temperature at which this air becomes saturated.
- **Sweating rule:** a surface below the dew point gets wet.
- **Moist air enthalpy:** warmth of the air plus heat locked in its water.
- **Sensible heat:** the part that changes temperature.
- **Latent heat:** the part that changes water content.
- **Humid coastal night:** bigger coil load than the hot afternoon.
- **Thermal bridge:** a path where heat bypasses the insulation.
- **Velocity pressure:** half density times velocity squared.
- **System resistance and flow:** pressure drop grows as flow squared.
- **Operating point of a fan:** where fan and system curves cross.
- **Fan laws with speed:** flow 1st power, pressure 2nd, power 3rd.

## Key formulas

:::formula Enthalpy of moist air
$h = 1.006\,t + w\,(2501 + 1.86\,t)$

46 °C, w 0.0188: about 95 kJ/kg.
:::

:::formula Coil load
$\dot Q = \dot m \,(h_{on} - h_{off})$

6.3 kg/s from 95 to 33 kJ/kg: about 390 kW.
:::

:::formula Outside surface temperature
$T_s = T_{out} - U (T_{out} - T_{in}) R_{so}$

Frame U 5, 33 °C out, 12 °C in: about 22 °C.
:::

## Answer skeletons

:::skeleton Will this surface sweat?
1. Find the air's dew point.
2. Find the surface temperature from U and the films.
3. Surface below dew point: wet; above: dry.
:::

:::skeleton A coil's duty
1. Mass flow from volume and density.
2. Enthalpy and w on and off the coil.
3. Load = mass × Δh; condensate = mass × Δw.
:::

## Quick 1-mark facts (MCQ, A–R)

- **1 mm of water column:** about 9.81 Pa.
- **Latent heat of water vapour at 0 °C:** 2501 kJ/kg.
- **Gas constant of dry air:** 287 J/(kg·K).
- **Doubling flow through a coil:** about four times the drop.
- **Fan 10 % faster:** about 33 % more power.

## Mark-losing traps

:::tip Celsius in the gas law
Always add 273.15 to get kelvin.
:::

:::tip Volume instead of mass
Heat and water travel with kilograms, not cubic metres.
:::

:::tip Hotter means wetter
A hotter afternoon is often drier: check the dew point.
:::
