# Ch 16 · Factory tests to commissioning — must know

## Most-repeated board questions

No board sets this book. The problems this chapter teaches you to solve:

1. Write a factory witness test plan and judge its results.
2. Work out a casing leakage allowance.
3. Check a lift: sling tension and lifting points.
4. List installation and start-up checks in the right order.
5. Measure airflow from a k factor and balance a FAHU.

## Must-know lines and definitions

- **Factory acceptance test:** witnessed checks of the real units before shipping.
- **EN 1886:2025 casing leakage test:** at +400 Pa and −400 Pa.
- **Real unit classification:** strength, leakage and bypass classes apply to it.
- **Model box use:** gives test methods, not real-unit classes.
- **Eurovent real-unit check:** one per range, retested every three years.
- **Factory test limits:** cannot prove coil capacity or room sound.
- **Spreader bar purpose:** keeps slings to the casing vertical.
- **Lifting points of a section:** base frame lugs only.
- **Shaft turning in storage:** stops bearing marks from standing still.
- **Shipping restraints on fan mounts:** removed before the first run.
- **Flushing bypass:** keeps construction debris out of the coil.
- **Start-up order rule:** prove protections before any fan runs.
- **Inlet-ring k factor:** maker's constant linking tap pressure to flow.
- **Clean filter drop record:** baseline for the pressure gauges.

## Key formulas

:::formula Casing leakage allowance
$q_L = f \times A$

115 m² at 0.15 L/s·m²: about 17 L/s.
:::

:::formula Sling tension, two slings
$T = W / (2 \sin\theta)$

2.5 t at 60°: about 14 kN each.
:::

:::formula Flow from an inlet-ring k factor
$q = k \sqrt{\Delta p}$

k = 348, 400 Pa: 6960 m³/h.
:::

## Answer skeletons

:::skeleton A witness test plan
1. Documents and materials against the submittal.
2. Coil pressure test.
3. Casing leakage of the real unit at the edition's pressures.
4. Electrical: insulation, earth, every point.
5. Run: rotation, current, vibration, one fan out.
:::

:::skeleton A start-up record
1. Inside cleaned, filters fitted.
2. Protections proved.
3. Electrical checks; fan bump and run readings.
4. Water side flushed, filled, vented.
5. Sequence run end to end; TAB figures.
:::

## Quick 1-mark facts (MCQ, A–R)

- **EN 1886:2007 positive test pressure:** +700 Pa.
- **Sling at 30° vs 60°:** about 1.7 times the tension.
- **Running fans without filters:** dust into coil and wheel.
- **Inlet-ring flow scaling:** flow doubles when tap pressure quadruples.
- **Handover documents:** manuals, as-builts, TAB report, training.

## Mark-losing traps

:::tip Lifting by the panels
Panels and coil headers are not lifting points.
:::

:::tip Run test for capacity
A factory run proves rotation and vibration, not coil duty.
:::

:::tip k factor in the wrong units
Check whether k gives m³/h or m³/s before dividing.
:::
