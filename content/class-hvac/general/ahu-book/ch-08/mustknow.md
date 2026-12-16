# Ch 8 · Heat recovery — must know

## Most-repeated board questions

No board sets this book. The problems this chapter teaches you to solve:

1. Find the air state leaving a recovery device from its effectiveness.
2. Correct a balanced-flow selection for the real, unbalanced flows.
3. Judge wheel leakage from EATR and OACF, and set the pressures right.
4. Choose wheel, plate, heat pipe or run-around for a project.
5. Decide when the wheel should slow, stop or be bypassed.

## Must-know lines and definitions

- **Effectiveness of a recovery device:** share of the outdoor-to-exhaust gap it closes.
- **Sensible effectiveness:** measured with dry-bulb temperatures.
- **Latent effectiveness:** measured with humidity ratios.
- **Total effectiveness:** measured with enthalpy.
- **AHRI 1061:** rates wheels, plates and heat pipes; excludes run-around loops.
- **Enthalpy wheel media:** aluminium foil with a desiccant coating.
- **Molecular sieve 3 Å coating:** takes water, keeps larger odour molecules out.
- **Purge sector:** outdoor air flushes channels before they enter the supply side.
- **Wheel carryover:** exhaust trapped in channels carried into the supply.
- **Exhaust air transfer ratio (EATR):** share of leaving supply air that came from the exhaust.
- **Outdoor air correction factor (OACF):** entering outdoor air over leaving supply air.
- **Wheel pressure rule:** supply side higher than exhaust side at the wheel.
- **Purge direction rule:** rotor turns exhaust side → purge → supply side.
- **Heat pipe recovery:** sensible only, no moving parts, no leakage path.
- **Run-around coils:** streams apart, no cross-contamination, lower effectiveness.
- **Unbalanced flow effect:** recovery limited by the smaller flow.
- **Wheel slow-down or stop:** when outdoor air is better than the exhaust.
- **Exhausts never through a wheel:** as infection-control rules say, e.g. isolation rooms.

## Key formulas

:::formula Supply leaving a wheel
$h_{s,out} = h_o - \varepsilon\,r\,(h_o - h_e)$

$r$ = exhaust/supply ratio; $r$ = 1 when balanced.
:::

:::formula Outdoor air with OACF
$\dot V_{oa} = \text{OACF} \times \dot V_s$

OACF above 1 means air lost to the exhaust side.
:::

## Answer skeletons

:::skeleton Checking a wheel offer
1. Which effectiveness, at which flows and conditions.
2. Real exhaust/supply ratio; re-select.
3. EATR and OACF at the design pressure difference.
4. Purge sector, rotation, fan pressures.
5. Filters on both inlets; access to seals and drive.
:::

:::skeleton Choosing a recovery device
1. Which exhausts may touch the supply?
2. Latent share of the load.
3. Space: side by side or apart.
4. Effectiveness and pressure drop.
5. Maintenance and risk.
:::

## Quick 1-mark facts (MCQ, A–R)

- 75 % of a 47 kJ/kg gap is about 35 kJ/kg.
- With exhaust at 80 % of supply, it drops to about 28 kJ/kg.
- OACF 1.05 at 5.5 m³/s means 5.8 m³/s of outdoor air.
- A heat pipe recovers no moisture.
- A wheel turned backwards makes its purge useless.

## Mark-losing traps

:::tip Efficiency with no basis
"70 %" means nothing without which effectiveness, flows and conditions.
:::

:::tip Balanced-flow selection
Hospital FAHUs rarely exhaust as much as they supply; re-select at real flows.
:::

:::tip Exhaust side at higher pressure
Leakage then carries exhaust into the supply; reset fans or dampers.
:::

:::tip No exhaust-side filter
Dust and lint load the media from the exhaust side too.
:::
