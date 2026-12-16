# Ch 14 · Electrical, controls and BMS — must know

## Most-repeated board questions

No board sets this book. The problems this chapter teaches you to solve:

1. Work out motor currents and check power-side requirements.
2. Judge harmonics against the limit the spec applies.
3. Find a dew point and the effect of sensor error.
4. Write a FAHU points list and sequence.
5. Specify BACnet integration that can be checked.

## Must-know lines and definitions

- **Unit-mounted control panel:** factory-wired and tested; hot roof risk.
- **DEWA installation power factor:** 0.9 lagging to unity, 0.95 recommended.
- **VFD and EC harmonics:** pulsed rectifier current distorts the supply.
- **IEEE 519 TDD limit, weak supply:** 5 % when Isc/IL is under 20.
- **FAHU controlled variable:** off-coil dew point, not only dry-bulb.
- **Humidity sensor near saturation:** least accurate; needs a calibration plan.
- **Analogue input (AI):** a measurement into the controller.
- **Analogue output (AO):** a modulating command out.
- **Digital input (DI):** a status or alarm in.
- **Digital output (DO):** an on/off command out.
- **Start rule for dampers:** prove open before any fan starts.
- **Coil-off fan protection:** low speed until the coil is cooling.
- **Minimum valve position:** keeps coil water turbulent at part load.
- **Restart after fire alarm:** automatic or manual, as the strategy says.
- **BACnet B-ASC:** serves and accepts values; no alarms or schedules.
- **BACnet B-AAC:** adds alarms and its own schedules.
- **BTL listing:** independent check of a claimed BACnet profile.

## Key formulas

:::formula Three-phase motor current
$I = P_{out} / (\sqrt 3 V \text{PF} \eta)$

11 kW at 400 V, PF 0.9, η 0.93: about 19 A.
:::

:::formula Dew point (Magnus)
$T_{dp} = 243.04 \gamma / (17.625 - \gamma)$

γ = ln RH + 17.625 T / (243.04 + T).
:::

## Answer skeletons

:::skeleton Writing a FAHU sequence
1. Enable: safety and fire checks.
2. Dampers open and proved; fans low.
3. Coil cooling; ramp to duty.
4. Dew-point control, minimum valve, wheel logic, alarms.
5. Fire stop and restart rule.
:::

:::skeleton Checking a controls offer
1. Profile and BTL listing.
2. Network: IP or MS/TP.
3. Points list complete (per fan).
4. Sequence agreed in words.
5. Panel enclosure, cooling, sun shield.
:::

## Quick 1-mark facts (MCQ, A–R)

- 12 °C and 95 % RH give a dew point of about 11.2 °C.
- ±2 % RH at 12 °C moves the dew point about ±0.3 K.
- 30 A of harmonics on a 400 A load is a TDD of 7.5 %.
- A 4-fan array needs four run or fault inputs.
- MS/TP runs over a two-wire RS-485 trunk.

## Mark-losing traps

:::tip BACnet compatible
Name the profile and ask for BTL listing.
:::

:::tip Temperature-only control
A FAHU controls moisture: use the off-coil dew point.
:::

:::tip One status for an array
Give each fan its own status and an N+1 alarm.
:::

:::tip Restart left unstated
Write whether the unit restarts by itself after an alarm.
:::
