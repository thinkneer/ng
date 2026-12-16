# Ch 11 · Fans, motors and drives — must know

## Most-repeated board questions

No board sets this book. The problems this chapter teaches you to solve:

1. Find the fan's operating point and how it moves as filters load.
2. Use the fan laws for speed, pressure and power.
3. Work out electrical power and specific fan power.
4. Check motor or EC limits against Gulf heat and the coil-off hours.
5. Select an array for N+1 and read octave-band sound data.

## Must-know lines and definitions

- **Forward-curved impeller:** small, cheap, power rises with flow.
- **Backward-curved impeller:** efficient, non-overloading power curve.
- **Plug fan:** open impeller, no scroll, discharges into the section.
- **Inlet cone gap:** small and even, or efficiency and noise suffer.
- **L10 bearing life:** hours when 10 % of bearings would have failed.
- **AMCA 204 HVAC fans above 3.7 kW:** category BV-3, balance G 6.3.
- **Operating point:** where fan curve meets system curve.
- **System curve shape:** pressure rises with flow squared.
- **Fan laws:** flow ∝ speed, pressure ∝ speed², power ∝ speed³.
- **Specific fan power (SFP):** fan electrical input per m³/s of air.
- **IEC 60034-30-1:** IE classes for line-operated motors.
- **EU 327/2011 backward-curved fan over 5 kW:** N 61 housed, N 62 plug.
- **EC motor:** permanent magnets, drive electronics built in.
- **Draw-through motor ambient:** air after the coil, about 12–14 °C.
- **Motor danger hours:** coil off on a hot day; blow-through units.
- **Blade-pass frequency:** blades × rpm / 60.
- **Three fan sound paths:** inlet, outlet, casing breakout.
- **N+1 fan array:** design flow with one fan out.

## Key formulas

:::formula Fan laws
$\dot V \propto n,\ \Delta p \propto n^2,\ P \propto n^3$

Same fan, same density, system through zero.
:::

:::formula Electrical power of a fan
$P_e = \dot V \Delta p_t / \eta$

W from m³/s and Pa; η = fan × motor × drive.
:::

:::formula Adding identical sources
$L_{w,N} = L_{w,1} + 10 \log_{10} N$

Two: +3 dB; four: +6 dB.
:::

## Answer skeletons

:::skeleton Checking a fan selection
1. Duty: flow at final filter pressure; power at average.
2. Fan type, efficiency, motor or EC basis.
3. Motor ambient and coil-off hours.
4. Redundancy: both duty points.
5. Octave-band sound, three paths; balance and mounts.
:::

:::skeleton Fan fault diagnosis
1. Flow and pressure against the curves.
2. Speed, filters, dampers.
3. Vibration against AMCA 204 limits.
4. Temperature at the motor or EC electronics.
5. Fix and recheck.
:::

## Quick 1-mark facts (MCQ, A–R)

- 80 % speed takes about 51 % power.
- 5.5 m³/s at 1000 Pa and 60 % takes about 9.2 kW.
- A 7-blade impeller at 1450 rpm: about 169 Hz.
- Four identical fans: +6 dB.
- Four fans N+1 for 5.5 m³/s: 1.83 m³/s each with one out.

## Mark-losing traps

:::tip Clean-filter duty
Select the flow at final filter pressure.
:::

:::tip IE class for an EC motor
Line-operated IE classes do not rate EC motors; ask for overall efficiency at duty.
:::

:::tip Only one duty point for an array
Show all running and one out.
:::

:::tip dB(A) only
Ask for octave-band sound power for inlet, outlet and casing.
:::
