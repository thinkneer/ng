# Ch 6 · Dampers — must know

## Most-repeated board questions

No board sets this book. The problems this chapter teaches you to solve:

1. Choose blade type, seals, bearings and linkage for a damper's duty and site.
2. Predict how flow follows damper stroke from its authority.
3. Work out a closed damper's leakage at the real pressure, and the load it brings.
4. Choose and check an actuator: torque, signal, spring return, end switches.
5. Find a mixed-air state and spot stratification.

## Must-know lines and definitions

- **Three damper jobs at an AHU:** shut off, set the air mix, protect the casing.
- **Aerofoil damper blades:** stiffer, quieter, lower pressure drop than roll-formed steel.
- **Jamb seals:** flexible stainless strips between blade ends and frame.
- **Seal effect on leakage:** up to about ten to one, sealed against unsealed.
- **External damper linkage:** clear of sand and easy to adjust.
- **Parallel-blade damper:** blades turn together and steer the air.
- **Opposed-blade damper:** neighbours turn oppositely; even response for modulating control.
- **Damper authority:** open damper drop over damper plus system drop.
- **Low damper authority:** first half of the stroke barely changes the flow.
- **EN 1751 closed-blade classes at 100 Pa:** 1 < 0.2, 2 < 0.04, 3 < 0.008, 4 < 0.0015 m³/s·m².
- **AMCA 511 classes at 1 in. w.g.:** 1A 3, 1 4, 2 10, 3 40 cfm/ft².
- **Damper leakage and pressure:** grows with the square root of pressure.
- **Spring-return actuator:** drives to a safe position on power loss.
- **FAHU outdoor-air damper fail-safe:** normally closed.
- **End switch purpose:** proves the damper open before the fan starts.
- **Fan against a shut damper:** casing pulled towards fan shut-off pressure.
- **Stratification in a mixing box:** unmixed layers; one side of the coil sees outdoor air.
- **Mixed-air sensor:** averaging element across the face.

## Key formulas

:::formula Damper leakage at another pressure
$q = q_{ref}\sqrt{\Delta p/\Delta p_{ref}}$

EN 1751 at 100 Pa; only within the rated pressure.
:::

:::formula Flow through damper and system
$\dot V/\dot V_{open} = \sqrt{(K_s + K_{d,open})/(K_s + K_d)}$

Fixed fan pressure; $K$ grows as the damper closes.
:::

## Answer skeletons

:::skeleton Specifying an AHU damper
1. Duty: shut-off, two-position or modulating.
2. Blade type: opposed for modulating, parallel for mixing or open/shut.
3. Leakage class and edition, closed blade and casing.
4. Seals, bearings, linkage for the site.
5. Actuator torque, signal, spring direction, end switches.
:::

:::skeleton Is the closed damper costing us?
1. Area and class at the reference pressure.
2. Real pressure across it.
3. Leakage by the square-root rule.
4. Enthalpy difference of the leaking air.
5. Load in kW; compare classes.
:::

## Quick 1-mark facts (MCQ, A–R)

- EN 1751 tests closed-blade leakage at 100 Pa.
- 1 in. w.g. is about 250 Pa.
- Authority 0.1: resistance must rise nine-fold to cut flow to 75 %.
- 30 % outdoor at 46 °C, return 24 °C: mix about 30.6 °C.
- On stop: fan off first, then dampers close.

## Mark-losing traps

:::tip Modulating where open/shut will do
A 100 % outdoor-air FAHU damper is open or shut; modulating adds cost, not control.
:::

:::tip Spring return with no direction
State fail closed (or open) on the schedule, and test it on site.
:::

:::tip Software-only interlock
A hardware end-switch interlock stops a hand-started fan pulling against a shut damper.
:::

:::tip Mixed-air sensor at one point
A single point reads one layer; use an averaging sensor.
:::
