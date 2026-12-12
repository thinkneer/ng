# Ch 37 · Chillers for 50 °C — must know

## Most-repeated board questions

No board sets this book. The problems this chapter teaches you to solve:

1. Read a chiller data sheet: capacity, kW/TR, conditions, IPLV.
2. Work out IPLV from four part-load points, and why it beats full-load kW/TR.
3. Compare air- and water-cooled chillers from lift, energy and water.
4. Size cooling-tower make-up and blowdown from heat rejected.
5. Explain surge, and why VSD savings are smaller in a Gulf summer.
6. Diagnose a high head-pressure trip from the condenser approach.

## Must-know lines and definitions

- **AHRI water-cooled rating:** 6.7 °C leaving chilled water, 29.4 °C entering condenser water.
- **AHRI air-cooled rating:** 35 °C ambient air; not a Gulf design condition.
- **Standard chilled-water flow:** 2.4 gpm per ton, a 5.56 K (10 °F) ΔT.
- **IPLV weights:** 1, 42, 45 and 12 % for 100, 75, 50, 25 % load.
- **Lift definition:** condensing temperature minus evaporating temperature.
- **Air-cooled condensing temperature:** roughly 14 K above the air entering the coil.
- **Water-cooled condensing temperature:** a few kelvin above leaving tower water.
- **Cooling-tower limit:** tower water can only approach the wet-bulb, never reach it.
- **Tower evaporation rate:** about 1.7 kg/s per 1000 TR at COP 6.
- **Cycles of concentration:** make-up over blowdown; higher cycles, less blowdown.
- **Empower recycled water share:** 9.22 % in 2025, up from 8.3 %.
- **Scroll chillers:** small, modular, capacity by compressor staging.
- **Screw chillers:** tolerate high lift; common in Gulf air-cooled units.
- **Centrifugal pressure rise:** grows with the square of impeller tip speed.
- **Centrifugal surge:** flow reverses at high lift and low flow; knocking and trips.
- **Magnetic-bearing chiller:** oil-free, variable-speed centrifugal; superb part-load efficiency.
- **Magnetic-bearing watch-points:** air-cooled lift envelope, harmonics, power-loss behaviour.
- **R-1234ze(E) safety class:** A2L, mildly flammable.
- **R-514A safety class:** B1, higher toxicity.
- **R-1233zd(E) refrigerant:** low-pressure HFO for centrifugals, class A1, GWP about 1.

## Key formulas

:::formula Chilled-water flow
$\dot m = \dfrac{\dot Q}{c_p\,\Delta T}$

kg/s with $\dot Q$ in kW and $c_p$ = 4.19 kJ/kg K.
:::

:::formula IPLV in kW/TR
$\text{IPLV} = \dfrac{1}{\dfrac{0.01}{A} + \dfrac{0.42}{B} + \dfrac{0.45}{C} + \dfrac{0.12}{D}}$
:::

:::formula Carnot COP from lift
$\text{COP}_\text{C} = \dfrac{T_e}{T_c - T_e}$

Kelvin. Real chillers reach roughly half to two-thirds of it.
:::

:::formula Tower make-up water
$E = \dfrac{\dot Q_\text{rej}}{h_{fg}}$, $M = E\,\dfrac{\text{CoC}}{\text{CoC}-1}$

$\dot Q_\text{rej} = \dot Q(1 + 1/\text{COP})$, $h_{fg}$ ≈ 2400 kJ/kg.
:::

## Answer skeletons

:::skeleton Air- or water-cooled for a Gulf building
1. Lift and Carnot COP for each at the design heat sink.
2. Expected kW/TR (unit or plant) and yearly energy.
3. Water use of the tower: evaporation plus blowdown.
4. Space, maintenance, water source (TSE), sound.
5. Decide, and say what would change the decision.
:::

:::skeleton Diagnosing a head-pressure trip
1. Alarm time, ambient, load.
2. Condenser approach against the selection.
3. Fans, coils, recirculation.
4. Charge: subcooling, superheat; non-condensables.
5. Fix and trend through the next hot afternoon.
:::

## Quick 1-mark facts (MCQ, A–R)

- 1 TR = 3.517 kW.
- 2.4 gpm per ton ≈ 0.151 L/s per TR.
- European rating: 12/7 °C chilled water, 30/35 °C condenser water.
- Air-cooled Carnot COP at 46 °C (4 °C evaporator, 60 °C condensing): about 4.9.
- Water-cooled Carnot COP (4 °C to 38 °C): about 8.2.
- Blowdown = evaporation / (CoC − 1).
- Burj Khalifa's plant used HCFC-123, now being phased out.

## Mark-losing traps

:::tip Averaging kW/TR for IPLV
Use the weighted harmonic mean, or convert to COP first.
:::

:::tip A 35 °C rating for a Gulf roof
Ask for capacity and power at the project's design ambient and the maximum running ambient.
:::

:::tip Crediting VSD savings in summer
Warm tower water keeps lift high; VSD gains come mostly at night and in winter.
:::

:::tip Ignoring the safety class
A2L and B-class refrigerants change plant-room ventilation and leak detection.
:::
