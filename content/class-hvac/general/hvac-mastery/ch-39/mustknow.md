# Ch 39 · District cooling — must know

## Most-repeated board questions

No board sets this book. The problems this chapter teaches you to solve:

1. Size a district plant from building peaks and a diversity factor.
2. Find make-up water from load, COP and cycles of concentration.
3. Size a network main from load, ΔT and velocity; find the heat pumping adds.
4. Lay out an ETS and size its plate heat exchanger from the approach.
5. Show why the district ΔT cannot beat the building ΔT, and price a low ΔT.
6. Work out an annual bill, the EFLH and the all-in price per RTh.
7. Commission an ETS and trace a warm-supply complaint to its cause.

## Must-know lines and definitions

- **Diversity factor:** coincident peak of the group divided by the sum of individual peaks.
- **District plant size:** diversity factor times the sum of peaks, plus a margin.
- **District design ΔT:** about 9 K or more, to shrink flow and pipes.
- **Flow at a 9 K ΔT:** about 93 L/s per 1000 TR.
- **Series chillers benefit:** the upstream machine runs at lower lift.
- **Make-up water rule:** evaporation times C over C minus 1.
- **Evaporation per running TR:** about 6 L/h at a COP near 6.
- **Pump heat in a network:** all pumping power ends up as heat in the water.
- **Indirect connection reason:** keeps network and building pressures apart.
- **Energy transfer station:** plate heat exchangers, valve and meter between network and building.
- **ETS primary control valve:** on the DC return; holds the building supply temperature.
- **Typical ETS approach:** about 1–1.5 K at each end.
- **ETS ΔT cap:** with equal approaches, district ΔT is at most the building ΔT.
- **Low building ΔT effect:** flow rises in proportion; 6 K instead of 9 K is 50 % more.
- **Dubai district cooling regulator:** RSB, under Executive Council Resolution No. 6 of 2021.
- **Capacity charge:** AED per contracted RT a year, due even with no use.
- **Consumption charge:** AED per metered RTh.
- **Refrigeration ton-hour:** one TR for one hour, 3.517 kWh.
- **Equivalent full-load hours:** yearly RTh divided by contracted RT.
- **Abu Dhabi district cooling rules:** DoE District Cooling Regulation, Decision No. 44 of 2019.

## Key formulas

:::formula Diversity factor
$\text{DF} = \dfrac{\text{coincident peak}}{\sum \text{peaks}}$
:::

:::formula Tower make-up water
$\dot m_\text{mu} = \dfrac{\dot Q(1 + 1/\text{COP})}{h_{fg}}\cdot\dfrac{C}{C-1}$
:::

:::formula Temperature rise from pumping
$\Delta T = \dfrac{P}{\dot m\,c_p}$
:::

:::formula ETS delta-T cap
$\Delta T_p \le \Delta T_s + a_\text{cold} - a_\text{hot}$
:::

:::formula Annual district cooling bill
$B = c_\text{cap}\,\text{RT} + c_\text{cons}\,E$

All-in price per RTh $= c_\text{cap}/\text{EFLH} + c_\text{cons}$.
:::

## Answer skeletons

:::skeleton Sizing an ETS
1. Load in kW and the contract temperatures.
2. Primary and secondary flows from $\dot m = \dot Q/(c_p\Delta T)$.
3. Approach at each end; check the ΔT cap.
4. $\Delta T_\text{lm}$, then $UA = \dot Q/\Delta T_\text{lm}$.
5. Split into two or more plate packs; strainer, valve, meter.
:::

:::skeleton Choosing contracted capacity
1. Peak load of the building, with its own internal diversity.
2. Compare with the capacity charge per RT a year.
3. Yearly RTh and EFLH; all-in price per RTh.
4. Cost of over-contracting vs the excess-load risk.
:::

## Quick 1-mark facts (MCQ, A–R)

- 1 RTh = 3.517 kWh = 12 000 BTU.
- Empower connected capacity: about 1.7 million RT at end 2025.
- Tabreed connected capacity: 1.57 million RT in 99 plants, 31 Dec 2025.
- Lusail network length: 123.5 km, a Guinness record.
- Abu Dhabi DC: about 600 000 RT, about 150 000 m³ of water a day.
- Dubai's resolution lists a low ΔT surcharge among approvable charges.

## Mark-losing traps

:::tip Plant sized on the sum of peaks
Use the coincident peak; the sum oversizes the plant.
:::

:::tip Forgetting pump heat
Pump power becomes chiller load; it often beats ground heat gain.
:::

:::tip Blaming the network for a warm building
Check the primary supply first; most faults are in the plates or valves.
:::

:::tip Contracting with margin on margin
Every surplus TR pays the capacity charge every year.
:::
